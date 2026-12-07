# aes.py - AES-128 (10 rounds) written from scratch for learning.
# Mode: ECB with PKCS#7 padding (ECB is used ONLY because it is the simplest
# way to show one block at a time. Never use ECB for real data).
#
# The state is a 4x4 matrix: state[row][column].
# A 16-byte block fills the matrix COLUMN by COLUMN (byte i -> row i%4, column i//4).

RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]
STAGE_NAMES = ["Initial"] + ["Round " + str(i) for i in range(1, 11)]

MIX_MATRIX = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]
INV_MIX_MATRIX = [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]]


# ---------------------------------------------------------------- S-box
def gf_multiply(a, b):
    """Multiply two bytes in the Galois field GF(2^8) (AES polynomial 0x11B)."""
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        high_bit = a & 0x80
        a = (a << 1) & 0xFF
        if high_bit:
            a ^= 0x1B
        b >>= 1
    return result


def gf_inverse(a):
    """Multiplicative inverse in GF(2^8) (0 maps to 0)."""
    if a == 0:
        return 0
    for candidate in range(1, 256):
        if gf_multiply(a, candidate) == 1:
            return candidate


def rotate_left_byte(value, shift):
    return ((value << shift) | (value >> (8 - shift))) & 0xFF


def affine_transform(b):
    """The affine step of the S-box."""
    return (b ^ rotate_left_byte(b, 1) ^ rotate_left_byte(b, 2)
            ^ rotate_left_byte(b, 3) ^ rotate_left_byte(b, 4) ^ 0x63)


def build_sbox():
    return [affine_transform(gf_inverse(x)) for x in range(256)]


def build_inverse_sbox(sbox):
    inverse = [0] * 256
    for index in range(256):
        inverse[sbox[index]] = index
    return inverse


SBOX = build_sbox()
INV_SBOX = build_inverse_sbox(SBOX)


# ---------------------------------------------------------------- formatting helpers
def bytes_to_state(block):
    return [[block[row + 4 * col] for col in range(4)] for row in range(4)]


def state_to_bytes(state):
    return [state[row][col] for col in range(4) for row in range(4)]


def copy_state(state):
    return [row[:] for row in state]


def bytes_to_hex(byte_list):
    return "".join("%02x" % b for b in byte_list)


def word_to_hex(word):
    return " ".join("%02x" % b for b in word)


# ---------------------------------------------------------------- the 4 round operations (+ inverses)
def sub_bytes(state):
    """Replace every byte using the S-box."""
    return [[SBOX[state[r][c]] for c in range(4)] for r in range(4)]


def inv_sub_bytes(state):
    return [[INV_SBOX[state[r][c]] for c in range(4)] for r in range(4)]


def shift_rows(state):
    """Row r is rotated left by r positions."""
    new_state = []
    for r in range(4):
        new_state.append(state[r][r:] + state[r][:r])
    return new_state


def inv_shift_rows(state):
    """Row r is rotated right by r positions."""
    new_state = []
    for r in range(4):
        new_state.append(state[r][4 - r:] + state[r][:4 - r])
    return new_state


def mix_single_column(column, matrix):
    """Multiply one 4-byte column by a 4x4 matrix in GF(2^8)."""
    result = []
    for row in range(4):
        value = 0
        for i in range(4):
            value ^= gf_multiply(matrix[row][i], column[i])
        result.append(value)
    return result


def mix_columns(state):
    return mix_all_columns(state, MIX_MATRIX)


def inv_mix_columns(state):
    return mix_all_columns(state, INV_MIX_MATRIX)


def mix_all_columns(state, matrix):
    new_state = [[0] * 4 for _ in range(4)]
    for col in range(4):
        column = [state[r][col] for r in range(4)]
        mixed = mix_single_column(column, matrix)
        for r in range(4):
            new_state[r][col] = mixed[r]
    return new_state


def add_round_key(state, round_key):
    """XOR the state with a 16-byte round key."""
    return [[state[r][c] ^ round_key[r + 4 * c] for c in range(4)] for r in range(4)]


# ---------------------------------------------------------------- key expansion
def rot_word(word):
    return word[1:] + word[:1]


def sub_word(word):
    return [SBOX[b] for b in word]


def xor_words(a, b):
    return [a[i] ^ b[i] for i in range(4)]


def key_expansion(key_bytes):
    """Expand 16 key bytes into 11 round keys (16 bytes each).
    Also returns a trace describing how the first word of each round key is made."""
    words = [key_bytes[4 * i:4 * i + 4] for i in range(4)]
    trace = []
    for i in range(4, 44):
        previous = words[i - 1][:]
        if i % 4 == 0:
            rotated = rot_word(previous)
            substituted = sub_word(rotated)
            rcon_value = RCON[i // 4 - 1]
            with_rcon = [substituted[0] ^ rcon_value] + substituted[1:]
            new_word = xor_words(words[i - 4], with_rcon)
            trace.append({"round": i // 4, "previous": previous, "rotated": rotated,
                          "substituted": substituted, "rcon": rcon_value,
                          "with_rcon": with_rcon, "four_back": words[i - 4], "new": new_word})
        else:
            new_word = xor_words(words[i - 4], previous)
        words.append(new_word)
    round_keys = []
    for k in range(11):
        key = []
        for w in range(4):
            key += words[4 * k + w]
        round_keys.append(key)
    return round_keys, trace


# ---------------------------------------------------------------- input validation / padding
def parse_key(key_text):
    """Accept 16 text characters OR 32 hex digits. Returns 16 key bytes."""
    if key_text.strip() == "":
        raise ValueError("The key is empty. Enter 16 characters or 32 hex digits.")
    hex_candidate = key_text.strip()
    is_hex = all(ch in "0123456789abcdefABCDEF" for ch in hex_candidate)
    if len(hex_candidate) == 32 and is_hex:
        return list(bytes.fromhex(hex_candidate))
    # A text key is used exactly as typed (spaces at the ends are real key bytes).
    key_bytes = list(key_text.encode("utf-8"))
    if len(key_bytes) != 16:
        raise ValueError("Invalid AES-128 key: it has %d bytes. Use exactly 16 characters "
                         "(16 bytes) or 32 hexadecimal digits." % len(key_bytes))
    return key_bytes


def pad_pkcs7(data):
    """Add N bytes, each with the value N, so the length becomes a multiple of 16 (N is 1..16)."""
    pad_length = 16 - (len(data) % 16)
    return data + [pad_length] * pad_length, pad_length


def unpad_pkcs7(data):
    if len(data) == 0:
        raise ValueError("Nothing to unpad.")
    pad_length = data[-1]
    if pad_length < 1 or pad_length > 16 or data[-pad_length:] != [pad_length] * pad_length:
        raise ValueError("Invalid padding after decryption. The key is probably wrong "
                         "or the ciphertext was changed.")
    return data[:-pad_length]


def parse_ciphertext_hex(text):
    text = "".join(text.split())
    if text == "":
        raise ValueError("The ciphertext is empty. Paste the hex ciphertext to decrypt.")
    if not all(ch in "0123456789abcdefABCDEF" for ch in text):
        raise ValueError("Invalid ciphertext: it may only contain hexadecimal digits (0-9, a-f).")
    if len(text) % 32 != 0:
        raise ValueError("Invalid ciphertext length: %d hex digits. It must be a multiple of 32 "
                         "(one 16-byte block = 32 hex digits)." % len(text))
    return list(bytes.fromhex(text))


def split_into_blocks(data):
    return [data[i:i + 16] for i in range(0, len(data), 16)]


# ---------------------------------------------------------------- step recording
def add_step(steps, stage, name, state, previous, note, key=None):
    """Save a snapshot of the state. 'changed' lists the bytes that differ from 'previous'."""
    changed = []
    if previous is not None:
        for r in range(4):
            for c in range(4):
                if state[r][c] != previous[r][c]:
                    changed.append((r, c))
    steps.append({"stage": stage, "name": name, "state": copy_state(state),
                  "changed": changed, "note": note, "key": key})


# ---------------------------------------------------------------- one block
def encrypt_block(block, round_keys):
    """Encrypt 16 bytes. Returns (cipher_bytes, steps)."""
    steps = []
    state = bytes_to_state(block)
    add_step(steps, "Initial", "Input block", state, None, "The 16 input bytes are written into the matrix column by column.")
    new = add_round_key(state, round_keys[0])
    add_step(steps, "Initial", "AddRoundKey (round key 0)", new, state,
             "Every byte is XORed with the matching byte of round key 0 (the original key).", round_keys[0])
    state = new
    for rnd in range(1, 11):
        stage = "Round " + str(rnd)
        new = sub_bytes(state)
        add_step(steps, stage, "SubBytes", new, state, "Each byte is replaced by its S-box value.")
        state = new
        new = shift_rows(state)
        add_step(steps, stage, "ShiftRows", new, state, "Row 1 moves 1 left, row 2 moves 2 left, row 3 moves 3 left.")
        state = new
        if rnd < 10:
            new = mix_columns(state)
            add_step(steps, stage, "MixColumns", new, state, "Each column is multiplied by a fixed matrix in GF(2^8).")
            state = new
        new = add_round_key(state, round_keys[rnd])
        add_step(steps, stage, "AddRoundKey (round key %d)" % rnd, new, state,
                 "XOR with round key %d." % rnd, round_keys[rnd])
        state = new
    return state_to_bytes(state), steps


def decrypt_block(block, round_keys):
    """Decrypt 16 bytes. Returns (plain_bytes, steps). Round keys are used in reverse order."""
    steps = []
    state = bytes_to_state(block)
    add_step(steps, "Initial", "Input block", state, None, "The 16 ciphertext bytes are written into the matrix column by column.")
    new = add_round_key(state, round_keys[10])
    add_step(steps, "Initial", "AddRoundKey (round key 10)", new, state,
             "Undo the last encryption step: XOR with the LAST round key.", round_keys[10])
    state = new
    for rnd in range(1, 11):
        stage = "Round " + str(rnd)
        key_index = 10 - rnd
        new = inv_shift_rows(state)
        add_step(steps, stage, "InvShiftRows", new, state, "Row 1 moves 1 right, row 2 moves 2 right, row 3 moves 3 right.")
        state = new
        new = inv_sub_bytes(state)
        add_step(steps, stage, "InvSubBytes", new, state, "Each byte is replaced using the inverse S-box.")
        state = new
        new = add_round_key(state, round_keys[key_index])
        add_step(steps, stage, "AddRoundKey (round key %d)" % key_index, new, state,
                 "XOR with round key %d." % key_index, round_keys[key_index])
        state = new
        if rnd < 10:
            new = inv_mix_columns(state)
            add_step(steps, stage, "InvMixColumns", new, state, "Each column is multiplied by the inverse matrix in GF(2^8).")
            state = new
    return state_to_bytes(state), steps


# ---------------------------------------------------------------- whole messages
def encrypt_text(plaintext, key_text):
    if plaintext == "":
        raise ValueError("The plaintext is empty. Enter some text to encrypt.")
    key_bytes = parse_key(key_text)
    round_keys, trace = key_expansion(key_bytes)
    data = list(plaintext.encode("utf-8"))
    padded, pad_length = pad_pkcs7(data)
    blocks = []
    cipher_bytes = []
    for block in split_into_blocks(padded):
        output, steps = encrypt_block(block, round_keys)
        blocks.append({"input": block, "output": output, "steps": steps})
        cipher_bytes += output
    return {"output": bytes_to_hex(cipher_bytes), "blocks": blocks, "round_keys": round_keys,
            "trace": trace, "key_bytes": key_bytes, "pad_length": pad_length,
            "data_length": len(data)}


def decrypt_text(cipher_hex, key_text):
    key_bytes = parse_key(key_text)
    data = parse_ciphertext_hex(cipher_hex)
    round_keys, trace = key_expansion(key_bytes)
    blocks = []
    plain_bytes = []
    for block in split_into_blocks(data):
        output, steps = decrypt_block(block, round_keys)
        blocks.append({"input": block, "output": output, "steps": steps})
        plain_bytes += output
    plain_bytes = unpad_pkcs7(plain_bytes)
    try:
        text = bytes(plain_bytes).decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("The decrypted bytes are not valid text. The key is probably wrong.")
    return {"output": text, "blocks": blocks, "round_keys": round_keys, "trace": trace,
            "key_bytes": key_bytes, "pad_length": len(data) - len(plain_bytes),
            "data_length": len(plain_bytes)}
