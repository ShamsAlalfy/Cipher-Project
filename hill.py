# hill.py - Hill Cipher written from scratch (works modulo 26).
#
# Rules used by this program:
#   * Only letters A-Z are encrypted. Everything else (spaces, digits,
#     punctuation) is REMOVED, and lowercase is turned into uppercase.
#   * If the text does not fill the last block, the letter X is added (padding).
#   * Decryption keeps any padding X at the end - the program cannot know
#     whether an X was padding or part of the message.

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PAD_LETTER = "X"


# ---------------------------------------------------------------- text <-> numbers
def clean_text(text):
    """Keep only letters, uppercase."""
    return "".join(ch.upper() for ch in text if ch.isascii() and ch.upper() in ALPHABET)


def text_to_numbers(text):
    return [ALPHABET.index(ch) for ch in text]


def numbers_to_text(numbers):
    return "".join(ALPHABET[n] for n in numbers)


def pad_text(text, block_size):
    """Add X until the length is a multiple of block_size. Returns (text, count)."""
    remainder = len(text) % block_size
    if remainder == 0:
        return text, 0
    count = block_size - remainder
    return text + PAD_LETTER * count, count


def split_blocks(numbers, block_size):
    return [numbers[i:i + block_size] for i in range(0, len(numbers), block_size)]


# ---------------------------------------------------------------- modular arithmetic
def mod26(value):
    return value % 26


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)


def mod_inverse(value, modulus=26):
    """Find x with (value * x) % modulus == 1. Returns None if it does not exist."""
    for x in range(1, modulus):
        if (value * x) % modulus == 1:
            return x
    return None


# ---------------------------------------------------------------- matrix helpers
def matrix_times_vector(matrix, vector):
    """Plain matrix x vector multiplication (no modulo yet)."""
    result = []
    for row in matrix:
        total = 0
        for i in range(len(vector)):
            total += row[i] * vector[i]
        result.append(total)
    return result


def matrix_times_matrix(a, b):
    size = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(size)) for j in range(size)] for i in range(size)]


def minor_matrix(matrix, row, col):
    """The matrix with one row and one column removed."""
    return [[matrix[i][j] for j in range(len(matrix)) if j != col]
            for i in range(len(matrix)) if i != row]


def determinant(matrix):
    size = len(matrix)
    if size == 1:
        return matrix[0][0]
    if size == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    total = 0
    for col in range(size):  # expand along the first row
        sign = 1 if col % 2 == 0 else -1
        total += sign * matrix[0][col] * determinant(minor_matrix(matrix, 0, col))
    return total


def cofactor_matrix(matrix):
    size = len(matrix)
    result = []
    for i in range(size):
        row = []
        for j in range(size):
            sign = 1 if (i + j) % 2 == 0 else -1
            row.append(sign * determinant(minor_matrix(matrix, i, j)))
        result.append(row)
    return result


def transpose(matrix):
    return [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix))]


def inverse_matrix_mod26(matrix):
    """Return all the pieces of K^-1 mod 26 (or raise ValueError if it does not exist)."""
    det = determinant(matrix)
    det_mod = mod26(det)
    det_inverse = mod_inverse(det_mod)
    if det_inverse is None:
        raise ValueError("The key matrix is not invertible modulo 26: det = %d, det mod 26 = %d, "
                         "and gcd(%d, 26) = %d (it must be 1). Choose a different key matrix."
                         % (det, det_mod, det_mod, gcd(det_mod, 26)))
    cofactors = cofactor_matrix(matrix)
    adjugate = transpose(cofactors)
    inverse = [[mod26(det_inverse * adjugate[i][j]) for j in range(len(matrix))]
               for i in range(len(matrix))]
    check = [[mod26(v) for v in row] for row in matrix_times_matrix(matrix, inverse)]
    return {"det": det, "det_mod": det_mod, "det_inverse": det_inverse, "cofactors": cofactors,
            "adjugate": adjugate, "inverse": inverse, "check": check}


# ---------------------------------------------------------------- validation
def validate_matrix(raw_matrix):
    """Check shape and values. Returns the matrix as a list of lists of ints."""
    size = len(raw_matrix)
    if size < 2 or size > 4:
        raise ValueError("Invalid matrix size: use 2x2, 3x3 or 4x4.")
    matrix = []
    for row in raw_matrix:
        if len(row) != size:
            raise ValueError("The key matrix must be square (same number of rows and columns).")
        clean_row = []
        for value in row:
            try:
                if int(value) != value:
                    raise ValueError
                clean_row.append(int(value))
            except (ValueError, TypeError):
                raise ValueError("Invalid matrix value '%s': use whole numbers only." % value)
        matrix.append(clean_row)
    return matrix


def prepare_text(text, block_size):
    """Clean the text and make sure something is left."""
    if text.strip() == "":
        raise ValueError("The input is empty. Enter some text.")
    cleaned = clean_text(text)
    if cleaned == "":
        raise ValueError("The input has no letters A-Z. Hill cipher only works with letters.")
    return cleaned


# ---------------------------------------------------------------- one block
def process_block(matrix, vector):
    """Multiply matrix x vector, then reduce modulo 26. Keeps every calculation for display."""
    row_texts = []
    raw = matrix_times_vector(matrix, vector)
    for i, row in enumerate(matrix):
        parts = " + ".join("%d×%d" % (row[j], vector[j]) for j in range(len(vector)))
        row_texts.append("%s = %d  →  %d mod 26 = %d" % (parts, raw[i], raw[i], mod26(raw[i])))
    result = [mod26(v) for v in raw]
    return {"vector": vector, "raw": raw, "result": result, "row_texts": row_texts,
            "letters_in": numbers_to_text(vector), "letters_out": numbers_to_text(result)}


def process_all_blocks(matrix, numbers):
    return [process_block(matrix, block) for block in split_blocks(numbers, len(matrix))]


# ---------------------------------------------------------------- whole messages
def encrypt(text, raw_matrix):
    matrix = validate_matrix(raw_matrix)
    size = len(matrix)
    cleaned = prepare_text(text, size)
    inverse_info = inverse_matrix_mod26(matrix)  # make sure the message can be decrypted later
    padded, pad_count = pad_text(cleaned, size)
    numbers = text_to_numbers(padded)
    blocks = process_all_blocks(matrix, numbers)
    result_numbers = [n for b in blocks for n in b["result"]]
    return {"mode": "encrypt", "matrix": matrix, "size": size, "original": text,
            "cleaned": cleaned, "removed": len(text) - len(cleaned),
            "padded": padded, "pad_count": pad_count, "numbers": numbers,
            "blocks": blocks, "result_numbers": result_numbers,
            "output": numbers_to_text(result_numbers), "key_info": inverse_info}


def decrypt(text, raw_matrix):
    matrix = validate_matrix(raw_matrix)
    size = len(matrix)
    cleaned = prepare_text(text, size)
    if len(cleaned) % size != 0:
        raise ValueError("Invalid ciphertext length: %d letters. For a %dx%d key the length must be "
                         "a multiple of %d." % (len(cleaned), size, size, size))
    key_info = inverse_matrix_mod26(matrix)
    numbers = text_to_numbers(cleaned)
    blocks = process_all_blocks(key_info["inverse"], numbers)
    result_numbers = [n for b in blocks for n in b["result"]]
    return {"mode": "decrypt", "matrix": matrix, "size": size, "original": text,
            "cleaned": cleaned, "removed": len(text) - len(cleaned),
            "numbers": numbers, "blocks": blocks, "result_numbers": result_numbers,
            "output": numbers_to_text(result_numbers), "key_info": key_info}
