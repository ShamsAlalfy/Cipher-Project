# app.py - Streamlit interface ("Ember Lab" theme) for the AES and Hill cipher learning lab.
# The algorithms live in aes.py and hill.py. This file only collects input and draws results.

import html
import streamlit as st
import aes
import hill

st.set_page_config(page_title="Ember Lab · Cryptography", page_icon="🔥", layout="wide")

# ====================================================================== STYLE
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Inter:wght@400;500;700&display=swap');
:root{--bg:#1C1B1A;--card:#262422;--orange:#FF7A2F;--coral:#FF9E8A;--text:#F5EBDD;--mint:#7FE3C2;--line:#3a3733;
      --mono:'JetBrains Mono',ui-monospace,Consolas,monospace;}
.stApp{background:var(--bg);color:var(--text);font-family:'Inter',system-ui,sans-serif;}
[data-testid="stHeader"]{background:transparent;}
.block-container{max-width:1100px;padding-top:2rem;}
h1,h2,h3,p,label,span,li{color:var(--text);}
.hero{display:flex;align-items:center;gap:.9rem;margin-bottom:.2rem;}
.dot{width:14px;height:14px;border-radius:50%;background:var(--orange);box-shadow:0 0 16px 4px rgba(255,122,47,.6);animation:glow 2.4s ease-in-out infinite;}
.hero h1{margin:0;font-size:2rem;font-weight:700;}
.sub{opacity:.7;margin-bottom:1.4rem;}
@keyframes glow{50%{box-shadow:0 0 6px 1px rgba(255,122,47,.3);}}
.section{font-weight:700;margin:1.4rem 0 .5rem;font-size:1.05rem;}
/* pill-style radios */
div[role="radiogroup"]{gap:.5rem;flex-wrap:wrap;}
div[role="radiogroup"] label{background:var(--card);border:1.5px solid var(--line);border-radius:14px;padding:.55rem 1.1rem;cursor:pointer;transition:all .2s ease;}
div[role="radiogroup"] label:hover{border-color:var(--coral);}
div[role="radiogroup"] label:has(input:checked){border-color:var(--orange);background:rgba(255,122,47,.14);box-shadow:0 0 18px rgba(255,122,47,.35);}
div[role="radiogroup"] label > div:first-child{display:none;}
/* inputs */
.stTextInput input,.stTextArea textarea,.stNumberInput input{background:var(--card)!important;color:var(--text)!important;border:1.5px solid var(--line)!important;border-radius:12px!important;font-family:var(--mono)!important;}
.stTextInput input:focus,.stTextArea textarea:focus,.stNumberInput input:focus{border-color:var(--orange)!important;box-shadow:0 0 0 3px rgba(255,122,47,.25)!important;}
div[data-baseweb="select"]>div{background:var(--card);border-radius:12px;border:1.5px solid var(--line);}
.stNumberInput button{background:var(--card);color:var(--text);}
.stButton>button{background:var(--orange);color:#1C1B1A;font-weight:700;border:none;border-radius:999px;padding:.6rem 2rem;transition:all .2s ease;box-shadow:0 0 18px rgba(255,122,47,.35);}
.stButton>button:hover{transform:translateY(-2px);box-shadow:0 0 28px rgba(255,122,47,.6);color:#1C1B1A;}
.stButton>button p{color:#1C1B1A;}
[data-testid="stCode"] pre,.stCode pre{background:var(--card)!important;border:1.5px solid var(--mint);border-radius:14px;}
[data-testid="stCode"] code{color:var(--mint)!important;font-family:var(--mono)!important;}
/* result card */
.result{background:var(--card);border:1.5px solid var(--mint);border-radius:18px;padding:1.1rem 1.3rem;box-shadow:0 0 24px rgba(127,227,194,.18);animation:rise .4s ease;}
.result .big{font-family:var(--mono);color:var(--mint);font-size:1.15rem;word-break:break-all;margin-top:.4rem;}
.chips{display:flex;gap:.5rem;flex-wrap:wrap;margin:.6rem 0 1rem;}
.chip{background:rgba(255,158,138,.12);border:1px solid rgba(255,158,138,.4);color:var(--coral);border-radius:999px;padding:.15rem .7rem;font-family:var(--mono);font-size:.82rem;}
.mono{font-family:var(--mono);}
.small{font-size:.9rem;opacity:.8;}
@keyframes rise{from{opacity:0;transform:translateY(8px);}to{opacity:1;transform:none;}}
/* timeline */
.timeline{position:relative;margin:1rem 0 1rem 1rem;padding-left:2.2rem;border-left:2px solid var(--line);}
.node{position:relative;margin-bottom:1.1rem;animation:rise .35s ease both;}
.badge{position:absolute;left:-3.25rem;top:.5rem;width:2.1rem;height:2.1rem;border-radius:50%;background:var(--bg);border:2px solid var(--orange);color:var(--orange);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-weight:700;font-size:.8rem;box-shadow:0 0 12px rgba(255,122,47,.4);}
.node .card{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:.9rem 1.1rem;transition:border-color .25s ease,box-shadow .25s ease;}
.node .card:hover{border-color:var(--orange);box-shadow:0 0 18px rgba(255,122,47,.2);}
.ttl{font-weight:700;font-size:1.02rem;}
.note{opacity:.75;font-size:.9rem;margin:.15rem 0 .7rem;}
.round{margin:1.6rem 0 .6rem -1rem;display:inline-block;background:var(--orange);color:#1C1B1A;font-weight:700;border-radius:999px;padding:.3rem 1rem;box-shadow:0 0 16px rgba(255,122,47,.45);}
.round.final{background:var(--mint);box-shadow:0 0 16px rgba(127,227,194,.45);}
/* matrices */
.row{display:flex;gap:1.4rem;flex-wrap:wrap;align-items:flex-start;}
.cap{font-size:.78rem;opacity:.7;margin-bottom:.3rem;}
.grid{display:inline-grid;grid-template-columns:repeat(4,2.7rem);gap:.35rem;}
.cell{height:2.5rem;border-radius:10px;background:var(--bg);border:1px solid var(--line);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:.95rem;animation:fade .4s ease both;}
.cell.changed{background:var(--coral);color:#1C1B1A;font-weight:700;border-color:var(--coral);animation:pop .55s ease both;}
.cell.keycell{border-color:var(--orange);color:var(--orange);}
@keyframes fade{from{opacity:0;}to{opacity:1;}}
@keyframes pop{0%{transform:scale(.6);opacity:0;}60%{transform:scale(1.15);}100%{transform:scale(1);opacity:1;}}
.legend{display:inline-block;width:.8rem;height:.8rem;border-radius:3px;background:var(--coral);margin-right:.4rem;vertical-align:middle;}
table.keys{border-collapse:collapse;width:100%;font-family:var(--mono);font-size:.82rem;}
table.keys th,table.keys td{border-bottom:1px solid var(--line);padding:.35rem .5rem;text-align:left;}
table.keys th{color:var(--orange);}
/* hill math */
.eq{display:flex;align-items:center;gap:.7rem;flex-wrap:wrap;font-family:var(--mono);margin:.4rem 0;}
table.bm{border-collapse:separate;border-spacing:.45rem .15rem;border-left:2px solid var(--orange);border-right:2px solid var(--orange);border-radius:8px;padding:.2rem .1rem;font-family:var(--mono);}
table.bm td{text-align:center;min-width:1.6rem;}
table.bm.res td{color:var(--mint);font-weight:700;}
.calc{font-family:var(--mono);font-size:.85rem;margin:.15rem 0;}
.mod{color:var(--coral);}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ====================================================================== HTML HELPERS
def esc(text):
    return html.escape(str(text))


def matrix_html(state, changed=(), is_key=False):
    """A 4x4 grid of hex bytes. Changed bytes are coral."""
    cells = ""
    for r in range(4):
        for c in range(4):
            css = "cell"
            if (r, c) in changed:
                css += " changed"
            if is_key:
                css += " keycell"
            delay = (r * 4 + c) * 25
            cells += '<div class="%s" style="animation-delay:%dms">%02X</div>' % (css, delay, state[r][c])
    return '<div class="grid">' + cells + '</div>'


def key_as_state(key_bytes):
    return aes.bytes_to_state(key_bytes)


def bracket_matrix(rows, result=False):
    """Matrix / column vector with brackets. rows = list of lists."""
    body = ""
    for row in rows:
        body += "<tr>" + "".join("<td>%s</td>" % esc(v) for v in row) + "</tr>"
    return '<table class="bm%s">%s</table>' % (" res" if result else "", body)


def column(values):
    return [[v] for v in values]


def node(number, title, note, body):
    return ('<div class="node"><div class="badge">%s</div><div class="card"><div class="ttl">%s</div>'
            '<div class="note">%s</div>%s</div></div>' % (number, esc(title), note, body))


def timeline(nodes_html):
    return '<div class="timeline">' + "".join(nodes_html) + '</div>'


def show(html_text):
    st.markdown(html_text, unsafe_allow_html=True)


# ====================================================================== AES EXPLANATION
def aes_step_node(number, step):
    body = '<div class="row"><div><div class="cap">State after this step</div>%s</div>' % matrix_html(step["state"], step["changed"])
    if step["key"] is not None:
        body += '<div><div class="cap">Round key used (XOR)</div>%s</div>' % matrix_html(key_as_state(step["key"]), (), True)
    body += "</div>"
    changed_text = "%d of 16 bytes changed" % len(step["changed"]) if step["changed"] else ""
    note = esc(step["note"]) + ((" · " + changed_text) if changed_text else "")
    return node(number, step["name"], note, body)


def aes_key_stage(result):
    rows = ""
    for t in result["trace"]:
        rows += ("<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%02x</td><td>%s</td><td>%s</td></tr>" % (
            t["round"], aes.word_to_hex(t["previous"]), aes.word_to_hex(t["rotated"]),
            aes.word_to_hex(t["substituted"]), t["rcon"], aes.word_to_hex(t["four_back"]),
            aes.word_to_hex(t["new"])))
    table = ('<div style="overflow-x:auto"><table class="keys"><tr><th>Round</th><th>Last word</th><th>RotWord</th>'
             '<th>SubWord</th><th>Rcon</th><th>Word 4 back</th><th>New first word</th></tr>' + rows + '</table></div>')
    keys = '<div class="row">'
    for i, rk in enumerate(result["round_keys"]):
        keys += '<div><div class="cap">Round key %d</div>%s</div>' % (i, matrix_html(key_as_state(rk), (), True))
    keys += "</div>"
    intro = ("The 16-byte key is split into 4 words. Each new round key starts with a word made by: "
             "<b>RotWord</b> (rotate the previous word), <b>SubWord</b> (S-box on each byte), "
             "XOR <b>Rcon</b> into the first byte, then XOR with the word 4 positions back. "
             "The other 3 words are simple XORs.")
    return [node("K", "Key expansion: first word of each round key", intro, table),
            node("K", "All 11 round keys", "Round key 0 is the original key. The next 10 are derived from it.", keys)]


def render_aes_explanation(result, is_encrypt):
    st.markdown('<div class="section">🔍 Step-by-step timeline</div>', unsafe_allow_html=True)
    block_index = 0
    if len(result["blocks"]) > 1:
        labels = ["Block %d  (%s…)" % (i + 1, aes.bytes_to_hex(b["input"])[:12]) for i, b in enumerate(result["blocks"])]
        block_index = labels.index(st.selectbox("Choose which 16-byte block to explain", labels))
    block = result["blocks"][block_index]

    options = ["Key Expansion"] + aes.STAGE_NAMES + ["Show all"]
    choice = st.radio("Stage", options, horizontal=True, label_visibility="collapsed", key="aes_stage_" + ("e" if is_encrypt else "d"))
    show('<div class="small"><span class="legend"></span>Coral cells = bytes changed by that operation. '
         'Pick a stage above to move through the algorithm.</div>')

    if choice == "Key Expansion":
        show(timeline(aes_key_stage(result)))
        return
    stages = aes.STAGE_NAMES if choice == "Show all" else [choice]
    output = ""
    count = 0
    for stage in stages:
        steps = [s for s in block["steps"] if s["stage"] == stage]
        if stage == "Initial":
            label = "Initial transformation"
        elif stage == "Round 10":
            label = "Round 10 · final round (%s)" % ("no MixColumns" if is_encrypt else "no InvMixColumns")
        else:
            label = stage
        css = "round final" if stage == "Round 10" else "round"
        output += '<div class="%s">%s</div>' % (css, esc(label))
        nodes = []
        for s in steps:
            count += 1
            nodes.append(aes_step_node(count, s))
        output += timeline(nodes)
    show(output)
    if choice in ("Round 10", "Show all"):
        out_hex = aes.bytes_to_hex(block["output"])
        show('<div class="result"><div class="cap">Output of this block (state read column by column)</div>'
             '<div class="big">%s</div></div>' % out_hex)


# ====================================================================== HILL EXPLANATION
def equation_html(matrix, b):
    return ('<div class="eq">%s<span>×</span>%s<span>=</span>%s<span class="mod">mod 26 →</span>%s</div>' % (
        bracket_matrix(matrix), bracket_matrix(column(b["vector"])),
        bracket_matrix(column(b["raw"])), bracket_matrix(column(b["result"]), True)))


def block_nodes(start_number, blocks, matrix, matrix_name):
    nodes = []
    for i, b in enumerate(blocks):
        calcs = "".join('<div class="calc">row %d: %s</div>' % (r + 1, esc(t)) for r, t in enumerate(b["row_texts"]))
        body = equation_html(matrix, b) + calcs
        title = "Block %d: %s → %s" % (i + 1, b["letters_in"], b["letters_out"])
        nodes.append(node(start_number + i, title, "Result = %s · block (mod 26)" % matrix_name, body))
    return nodes


def render_hill_explanation(res):
    st.markdown('<div class="section">🔍 Step-by-step timeline</div>', unsafe_allow_html=True)
    show('<div class="small"><span class="legend"></span>All numbers below are the real values computed by the algorithm.</div>')
    size = res["size"]
    matrix = res["matrix"]
    info = res["key_info"]
    letter_chips = lambda text, nums: "".join('<span class="chip">%s=%d</span> ' % (esc(ch), n) for ch, n in zip(text, nums))
    nodes = []
    n = 1

    removed_note = "Hill works on letters only: spaces, digits and punctuation are <b>removed</b> and letters become uppercase."
    nodes.append(node(n, "Clean the text", removed_note,
                      '<div class="calc">input &nbsp;: %s</div><div class="calc">cleaned: %s</div><div class="calc">removed: %d character(s)</div>'
                      % (esc(res["original"]), esc(res["cleaned"]), max(res["removed"], 0))))
    n += 1
    nodes.append(node(n, "Letters → numbers", "A=0, B=1, …, Z=25.", letter_chips(res["cleaned"], res["numbers"][:len(res["cleaned"])])))
    n += 1

    if res["mode"] == "encrypt":
        pad_text = ("%d letter(s) '%s' added so the length fits blocks of %d." % (res["pad_count"], hill.PAD_LETTER, size)
                    if res["pad_count"] else "No padding needed: the length already fits blocks of %d." % size)
        nodes.append(node(n, "Padding", pad_text, '<div class="calc">padded text: %s</div>' % esc(res["padded"])))
        n += 1
        nodes.append(node(n, "Split into blocks of %d" % size, "Each block becomes a column vector.",
                          '<div class="eq">' + "".join(bracket_matrix(column(b["vector"])) for b in res["blocks"]) + "</div>"))
        n += 1
        nodes.append(node(n, "Key matrix K (%dx%d)" % (size, size), "Ciphertext block = K × plaintext block (mod 26).", bracket_matrix(matrix)))
        n += 1
        nodes += block_nodes(n, res["blocks"], matrix, "K × P")
        n += len(res["blocks"])
    else:
        nodes.append(node(n, "Split into blocks of %d" % size, "Each block becomes a column vector.",
                          '<div class="eq">' + "".join(bracket_matrix(column(b["vector"])) for b in res["blocks"]) + "</div>"))
        n += 1
        nodes.append(node(n, "Key matrix K (%dx%d)" % (size, size), "Decryption needs the inverse of K modulo 26.", bracket_matrix(matrix)))
        n += 1
        nodes.append(node(n, "Determinant", "det(K) computed with whole numbers, then reduced mod 26.",
                          '<div class="calc">det(K) = %d</div><div class="calc">det(K) mod 26 = <span class="mod">%d</span></div>'
                          '<div class="calc">gcd(%d, 26) = %d → invertible</div>' % (info["det"], info["det_mod"], info["det_mod"], hill.gcd(info["det_mod"], 26))))
        n += 1
        nodes.append(node(n, "Modular inverse of the determinant", "Find d⁻¹ so that d × d⁻¹ ≡ 1 (mod 26).",
                          '<div class="calc">%d × %d = %d → %d mod 26 = <span class="mod">1</span></div><div class="calc">d⁻¹ = %d</div>' % (
                              info["det_mod"], info["det_inverse"], info["det_mod"] * info["det_inverse"],
                              info["det_mod"] * info["det_inverse"], info["det_inverse"])))
        n += 1
        body = ('<div class="row"><div><div class="cap">Cofactor matrix</div>%s</div><div><div class="cap">Adjugate (transpose)</div>%s</div></div>'
                % (bracket_matrix(info["cofactors"]), bracket_matrix(info["adjugate"])))
        nodes.append(node(n, "Cofactors and adjugate", "Cofactor(i,j) = (−1)^(i+j) × determinant of the matrix without row i and column j.", body))
        n += 1
        body = ('<div class="eq">%s<span>=</span><span>%d ×</span>%s<span class="mod">mod 26</span></div>'
                '<div class="calc">Check: K × K⁻¹ mod 26 = identity matrix</div><div class="eq">%s</div>'
                % (bracket_matrix(info["inverse"], True), info["det_inverse"], bracket_matrix(info["adjugate"]), bracket_matrix(info["check"])))
        nodes.append(node(n, "Inverse key matrix K⁻¹ (mod 26)", "K⁻¹ = d⁻¹ × adjugate(K) (mod 26).", body))
        n += 1
        nodes += block_nodes(n, res["blocks"], info["inverse"], "K⁻¹ × C")
        n += len(res["blocks"])

    final_chips = letter_chips(res["output"], res["result_numbers"])
    nodes.append(node(n, "Numbers → letters", "Each number is turned back into a letter.",
                      final_chips + '<div class="calc" style="margin-top:.6rem">Result: <span style="color:#7FE3C2">%s</span></div>' % esc(res["output"])))
    show(timeline(nodes))


# ====================================================================== RESULT DISPLAY
def render_result(saved):
    res = saved["result"]
    op_name = "Encrypt" if saved["op"] == "Encrypt" else "Decrypt"
    chips = '<div class="chips"><span class="chip">%s</span><span class="chip">%s</span>' % (esc(saved["algo"]), op_name)
    label = "Ciphertext" if saved["op"] == "Encrypt" else "Decrypted plaintext"
    if saved["algo"].startswith("AES"):
        chips += '<span class="chip">ECB · PKCS#7</span><span class="chip">%d block(s)</span>' % len(res["blocks"])
        if saved["op"] == "Encrypt":
            chips += '<span class="chip">padding: %d byte(s)</span>' % res["pad_length"]
    else:
        chips += '<span class="chip">%dx%d key</span>' % (res["size"], res["size"])
        if saved["op"] == "Encrypt" and res["pad_count"]:
            chips += '<span class="chip">padding: %d × X</span>' % res["pad_count"]
    chips += "</div>"
    show('<div class="section">✨ Result</div><div class="result"><div class="cap">Original input</div>'
         '<div class="mono">%s</div>%s<div class="cap">%s (use the copy icon below)</div></div>'
         % (esc(saved["input"]), chips, label))
    st.code(res["output"], language=None)
    if saved["algo"].startswith("Hill") and saved["op"] == "Decrypt":
        st.caption("Any X at the end may be padding added during encryption; Hill cannot tell it apart from a real X.")
    if saved["algo"].startswith("AES"):
        render_aes_explanation(res, saved["op"] == "Encrypt")
    else:
        render_hill_explanation(res)


# ====================================================================== PAGE
show('<div class="hero"><div class="dot"></div><h1>Ember Lab · Cryptography Learning Lab</h1></div>'
     '<div class="sub">Run AES-128 and the Hill cipher, then follow every internal step on a timeline.</div>')

col_a, col_b = st.columns(2)
with col_a:
    show('<div class="section">1 · Algorithm</div>')
    algo = st.radio("Algorithm", ["AES (10 Rounds)", "Hill Cipher"], horizontal=True, label_visibility="collapsed")
with col_b:
    show('<div class="section">2 · Operation</div>')
    op = st.radio("Operation", ["Encrypt", "Decrypt"], horizontal=True, label_visibility="collapsed")

show('<div class="section">3 · Input</div>')
prefix = ("aes" if algo.startswith("AES") else "hill") + "_" + op.lower()
input_label = "Plaintext" if op == "Encrypt" else "Ciphertext"
if algo.startswith("AES"):
    placeholder = "Type your message" if op == "Encrypt" else "Paste hex ciphertext (32 hex digits per block)"
    default = "Two One Nine Two" if op == "Encrypt" else ""
    user_input = st.text_area(input_label, value=default, placeholder=placeholder, key=prefix + "_text", height=100)
    key_text = st.text_input("Key (exactly 16 characters, or 32 hex digits)", value="Thats my Kung Fu", key="aes_key")
    st.caption("Mode: ECB with PKCS#7 padding (to show one block at a time; not secure for real data).")
else:
    default = "HELP" if op == "Encrypt" else ""
    user_input = st.text_area(input_label + " (letters only)", value=default, key=prefix + "_text", height=100,
                              placeholder="Letters A-Z. Spaces and punctuation are removed.")
    size = st.selectbox("Key matrix size", [2, 3, 4], format_func=lambda s: "%dx%d" % (s, s), key="hill_size")
    defaults = {2: [[3, 3], [2, 5]], 3: [[6, 24, 1], [13, 16, 10], [20, 17, 15]],
                4: [[2, 1, 0, 0], [1, 1, 0, 0], [0, 0, 3, 2], [0, 0, 1, 1]]}
    st.markdown("**Key matrix** (whole numbers; the matrix must be invertible modulo 26)")
    raw_matrix = []
    for i in range(size):
        cols = st.columns(size + 2)
        row = []
        for j in range(size):
            row.append(cols[j].number_input("k%d%d" % (i, j), value=defaults[size][i][j], step=1, format="%d",
                                            key="hill_%d_%d_%d" % (size, i, j), label_visibility="collapsed"))
        raw_matrix.append(row)

if st.button("🔥 " + op, type="primary"):
    try:
        if algo.startswith("AES"):
            result = aes.encrypt_text(user_input, key_text) if op == "Encrypt" else aes.decrypt_text(user_input, key_text)
        else:
            result = hill.encrypt(user_input, raw_matrix) if op == "Encrypt" else hill.decrypt(user_input, raw_matrix)
        st.session_state["saved"] = {"algo": algo, "op": op, "input": user_input, "result": result}
    except ValueError as error:
        st.session_state.pop("saved", None)
        st.error(str(error))
    except Exception:
        st.session_state.pop("saved", None)
        st.error("Something unexpected went wrong. Please check your input and try again.")

# Results stay on screen while the user clicks through stages
saved = st.session_state.get("saved")
if saved:
    render_result(saved)
