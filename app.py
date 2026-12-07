# app.py - Streamlit interface for the AES and Hill cipher learning lab.
# Run with:  streamlit run app.py     (aes.py and hill.py must be in the same folder)
import base64
import html
import streamlit as st
import streamlit.components.v1 as components
import aes
import hill

st.set_page_config(page_title="Cipher Lab", page_icon="🔐", layout="wide")

# ---------------------------------------------------------------- style (no blank lines inside!)
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Manrope:wght@400;500;700&family=Fira+Code:wght@400;500&display=swap');
:root{--bg:#0B0D1C;--glass:rgba(255,255,255,.04);--edge:rgba(255,255,255,.1);--violet:#8A6CFF;--aqua:#3BE8D0;--amber:#FFC463;--text:#ECEEFF;--muted:#A9AFDB;--mono:'Fira Code',ui-monospace,Consolas,monospace;}
.stApp{background:radial-gradient(900px 500px at 8% -5%,rgba(138,108,255,.22),transparent 60%),radial-gradient(800px 460px at 100% 8%,rgba(59,232,208,.13),transparent 60%),var(--bg);color:var(--text);font-family:'Manrope',system-ui,sans-serif;}
[data-testid="stHeader"]{background:transparent;}
.block-container{max-width:1100px;padding-top:1.2rem;padding-bottom:5rem;}
html,body,.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{color-scheme:dark;background-color:#0B0D1C;}
.stMarkdown,[data-testid="stMarkdownContainer"],.stMarkdown p,.stMarkdown li,[data-testid="stWidgetLabel"],[data-testid="stWidgetLabel"] *,label,label *{color:var(--text)!important;}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] *{color:var(--muted)!important;}
[data-testid="stAlert"]{background:rgba(255,122,168,.12)!important;border:1px solid rgba(255,122,168,.55);border-radius:14px;}
[data-testid="stAlert"] *{color:#FFD3E1!important;}
.sec{display:flex;align-items:center;gap:.7rem;font-family:'Unbounded',sans-serif;font-weight:500;font-size:.98rem;margin:1.6rem 0 .7rem;}
.sec b{width:1.7rem;height:1.7rem;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:.78rem;color:var(--bg);background:linear-gradient(135deg,var(--aqua),var(--violet));}
div[role="radiogroup"]{gap:.5rem;flex-wrap:wrap;}
div[role="radiogroup"] label{background:var(--glass);border:1px solid var(--edge);border-radius:14px;padding:.6rem 1.1rem;cursor:pointer;transition:all .2s;}
div[role="radiogroup"] label:hover{border-color:var(--violet);}
div[role="radiogroup"] label:has(input:checked){border-color:var(--aqua);background:linear-gradient(135deg,rgba(138,108,255,.3),rgba(59,232,208,.16));box-shadow:0 0 22px rgba(138,108,255,.35);}
div[role="radiogroup"] label > div:first-child{display:none;}
[data-baseweb="input"],[data-baseweb="base-input"],[data-baseweb="textarea"]{background:#151834!important;border-color:var(--edge)!important;border-radius:13px!important;}
[data-baseweb="input"]:focus-within,[data-baseweb="textarea"]:focus-within{border-color:var(--violet)!important;box-shadow:0 0 0 3px rgba(138,108,255,.3)!important;}
input,textarea{background:transparent!important;color:#ECEEFF!important;-webkit-text-fill-color:#ECEEFF!important;caret-color:var(--aqua)!important;font-family:var(--mono)!important;}
input::placeholder,textarea::placeholder{color:#7b82b5!important;-webkit-text-fill-color:#7b82b5!important;opacity:1!important;}
div[data-baseweb="select"]>div{background:#151834!important;border-radius:13px;border:1px solid var(--edge)!important;}
div[data-baseweb="select"] *{color:#ECEEFF!important;-webkit-text-fill-color:#ECEEFF!important;}
div[data-baseweb="select"] svg{fill:#ECEEFF!important;}
div[data-baseweb="popover"],div[data-baseweb="popover"] > div,div[data-baseweb="popover"] ul{background:#151834!important;}
div[data-baseweb="popover"] li,div[data-baseweb="popover"] li *{background:#151834!important;color:#ECEEFF!important;}
div[data-baseweb="popover"] li:hover,div[data-baseweb="popover"] li[aria-selected="true"]{background:#232857!important;}
[data-testid="stNumberInput"] button{background:#1d2142!important;color:#ECEEFF!important;border-color:var(--edge)!important;}
[data-testid="stNumberInput"] button svg{fill:#ECEEFF!important;}
.stButton>button,[data-testid="stFormSubmitButton"]>button{background:linear-gradient(120deg,var(--violet),var(--aqua));border:none;border-radius:999px;padding:.65rem 2.4rem;transition:all .2s;box-shadow:0 0 24px rgba(138,108,255,.4);}
.stButton>button:hover,[data-testid="stFormSubmitButton"]>button:hover{transform:translateY(-2px);box-shadow:0 0 36px rgba(59,232,208,.5);}
.stButton>button *,[data-testid="stFormSubmitButton"]>button *{color:#0B0D1C!important;font-weight:700;}
[data-testid="stCode"] pre{background:var(--glass)!important;border:1px solid rgba(59,232,208,.45);border-radius:14px;}
[data-testid="stCode"] code,[data-testid="stCode"] code *{color:var(--aqua)!important;font-family:var(--mono)!important;background:transparent!important;}
[data-testid="stForm"]{border:none!important;padding:0!important;background:transparent!important;}
.chip.ok{background:rgba(59,232,208,.12);border-color:rgba(59,232,208,.55);color:var(--aqua);}
.result{background:var(--glass);border:1px solid var(--edge);border-left:3px solid var(--aqua);border-radius:20px;padding:1.2rem 1.4rem;box-shadow:0 0 40px rgba(138,108,255,.18);}
.chip{display:inline-block;margin:.5rem .4rem .3rem 0;background:rgba(138,108,255,.14);border:1px solid rgba(138,108,255,.45);color:#CFC4FF;border-radius:999px;padding:.15rem .75rem;font-family:var(--mono);font-size:.8rem;}
.cap{font-size:.8rem;color:var(--muted);margin-bottom:.3rem;}
.mono{font-family:var(--mono);overflow-wrap:anywhere;}
.mod{color:var(--amber);}
.timeline{margin:1rem 0 1rem 1rem;padding-left:2.2rem;border-left:2px solid var(--violet);}
.node{position:relative;margin-bottom:1.1rem;}
.badge{position:absolute;left:-3.3rem;top:.5rem;width:2.1rem;height:2.1rem;border-radius:50%;background:var(--bg);border:2px solid var(--violet);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:.8rem;box-shadow:0 0 14px rgba(138,108,255,.5);}
.card{background:var(--glass);border:1px solid var(--edge);border-radius:16px;padding:.95rem 1.15rem;}
.card:hover{border-color:rgba(138,108,255,.7);}
.ttl{font-weight:700;}
.note{color:var(--muted);font-size:.9rem;margin:.15rem 0 .75rem;}
.round{display:inline-block;margin-top:1.4rem;background:linear-gradient(120deg,var(--violet),#6d8bff);color:#0B0D1C!important;font-weight:700;border-radius:999px;padding:.35rem 1.1rem;}
.round.final{background:linear-gradient(120deg,var(--aqua),#7CF3A8);}
.row{display:flex;gap:1.5rem;flex-wrap:wrap;align-items:flex-start;}
.grid{display:inline-grid;grid-template-columns:repeat(4,2.6rem);gap:.35rem;}
.cell{height:2.4rem;border-radius:10px;background:#10132b;border:1px solid var(--edge);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:.9rem;}
.cell.changed{background:linear-gradient(135deg,var(--amber),#FF9F6B);color:#0B0D1C!important;border-color:transparent;box-shadow:0 0 14px rgba(255,196,99,.4);animation:pop .5s ease both;}
.cell.keycell{border-color:rgba(138,108,255,.7);color:#CFC4FF;}
@keyframes pop{0%{transform:scale(.6);}60%{transform:scale(1.15);}100%{transform:scale(1);}}
table.keys{border-collapse:collapse;width:100%;font-family:var(--mono);font-size:.82rem;}
table.keys th,table.keys td{border-bottom:1px solid var(--edge);padding:.4rem .55rem;text-align:left;white-space:nowrap;}
table.keys th{color:var(--aqua);}
.eq{display:flex;align-items:center;gap:.7rem;flex-wrap:wrap;font-family:var(--mono);margin:.4rem 0;}
table.bm{border-collapse:separate;border-spacing:.5rem .15rem;border-left:2px solid var(--violet);border-right:2px solid var(--violet);border-radius:8px;font-family:var(--mono);}
table.bm td{text-align:center;min-width:1.6rem;}
table.bm.res td{color:var(--aqua);}
@media (max-width:640px){.grid{grid-template-columns:repeat(4,2.2rem);}.cell{height:2.1rem;font-size:.75rem;}.timeline{margin-left:.6rem;padding-left:1.8rem;}.badge{left:-2.9rem;}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;}}
</style>
"""

# Animated banner (runs in its own small iframe): a real AES block "decodes" itself.
HERO = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@700&family=Manrope&family=Fira+Code&display=swap');
body{margin:0;background:transparent;font-family:'Manrope',sans-serif;overflow:hidden}
.w{display:flex;align-items:center;justify-content:space-between;gap:1.5rem;flex-wrap:wrap}
h1{font-family:'Unbounded',sans-serif;font-size:clamp(2rem,6vw,3.5rem);margin:0 0 .6rem;white-space:nowrap;background:linear-gradient(100deg,#ECEEFF,#B7A6FF 55%,#3BE8D0);-webkit-background-clip:text;background-clip:text;color:transparent}
p{margin:0;max-width:29rem;color:#A9AFDB;line-height:1.55}
#g{display:grid;grid-template-columns:repeat(4,3rem);gap:.4rem;padding:.9rem;border-radius:20px;cursor:pointer;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);box-shadow:0 0 60px rgba(138,108,255,.25)}
#g div{height:3rem;border-radius:11px;display:flex;align-items:center;justify-content:center;font:.92rem 'Fira Code',monospace;background:#10132b;color:#FFC463}
#g div.ok{color:#0B0D1C;background:linear-gradient(135deg,#3BE8D0,#8A6CFF);box-shadow:0 0 16px rgba(59,232,208,.35)}
small{display:block;text-align:center;margin-top:.5rem;color:#7b82b5;font-size:.75rem}
@media (max-width:560px){p{display:none}#g{grid-template-columns:repeat(4,2.4rem)}#g div{height:2.4rem;font-size:.78rem}}
</style>
<div class="w"><div><h1 id="t">Cipher Lab</h1><p>Encrypt with AES-128 or the Hill cipher, then follow every byte and every matrix on its way to the result.</p></div>
<div><div id="g"></div><small>a real AES block · click to replay</small></div></div>
<script>
var F="29c3505f571420f6402299b31a02d73a".match(/../g), g=document.getElementById('g'), t=document.getElementById('t'), cells=[], T="Cipher Lab", G="0123456789abcdef#%&@";
for(var i=0;i<16;i++){var d=document.createElement('div');g.appendChild(d);cells.push(d);}
var still=window.matchMedia('(prefers-reduced-motion: reduce)').matches, raf;
function show(i){cells[i].textContent=F[(i>>2)+4*(i&3)];cells[i].className='ok';}
function play(){
  cancelAnimationFrame(raf);
  if(still){for(var i=0;i<16;i++)show(i);t.textContent=T;return;}
  var s=performance.now();
  (function f(now){var e=now-s,txt='';
    for(var i=0;i<16;i++){if(e>400+i*70)show(i);else{cells[i].textContent=('0'+(Math.random()*256|0).toString(16)).slice(-2);cells[i].className='';}}
    for(var j=0;j<T.length;j++)txt+=(T[j]==' '||j<e/1400*T.length)?T[j]:G[Math.random()*G.length|0];
    t.textContent=e>1600?T:txt;
    if(e<1700)raf=requestAnimationFrame(f);})(s);
}
g.onclick=play;play();
</script>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------- tiny HTML helpers
def esc(x):
    return html.escape(str(x))


def show(h):
    st.markdown(h, unsafe_allow_html=True)


def section(n, title):
    show('<div class="sec"><b>%s</b>%s</div>' % (n, esc(title)))


def grid(state, changed=(), key=False):
    cells = ""
    for r in range(4):
        for c in range(4):
            css = "cell" + (" changed" if (r, c) in changed else "") + (" keycell" if key else "")
            cells += '<div class="%s">%02X</div>' % (css, state[r][c])
    return '<div class="grid">' + cells + '</div>'


def bracket(rows, res=False):
    body = "".join("<tr>" + "".join("<td>%s</td>" % esc(v) for v in row) + "</tr>" for row in rows)
    return '<table class="bm%s">%s</table>' % (" res" if res else "", body)


def col(values):
    return [[v] for v in values]


def node(number, title, note, body):
    return ('<div class="node"><div class="badge">%s</div><div class="card"><div class="ttl">%s</div>'
            '<div class="note">%s</div>%s</div></div>' % (number, esc(title), note, body))


def timeline(nodes):
    return '<div class="timeline">' + "".join(nodes) + '</div>'


# ---------------------------------------------------------------- AES explanation
def aes_nodes(block, stages, is_encrypt):
    out, count = "", 0
    for stage in stages:
        label = "Initial transformation" if stage == "Initial" else stage
        if stage == "Round 10":
            label += " · final round (no %sMixColumns)" % ("" if is_encrypt else "Inv")
        out += '<div class="round%s">%s</div>' % (" final" if stage == "Round 10" else "", esc(label))
        nodes = []
        for s in [s for s in block["steps"] if s["stage"] == stage]:
            count += 1
            body = '<div class="row"><div><div class="cap">State after this step</div>%s</div>' % grid(s["state"], s["changed"])
            if s["key"] is not None:
                body += '<div><div class="cap">Round key used (XOR)</div>%s</div>' % grid(aes.bytes_to_state(s["key"]), (), True)
            note = esc(s["note"]) + (" · %d of 16 bytes changed" % len(s["changed"]) if s["changed"] else "")
            nodes.append(node(count, s["name"], note, body + "</div>"))
        out += timeline(nodes)
    return out


def aes_key_nodes(result):
    rows = "".join("<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%02x</td><td>%s</td><td>%s</td></tr>" % (
        t["round"], aes.word_to_hex(t["previous"]), aes.word_to_hex(t["rotated"]), aes.word_to_hex(t["substituted"]),
        t["rcon"], aes.word_to_hex(t["four_back"]), aes.word_to_hex(t["new"])) for t in result["trace"])
    table = ('<div style="overflow-x:auto"><table class="keys"><tr><th>Round</th><th>Last word</th><th>RotWord</th><th>SubWord</th>'
             '<th>Rcon</th><th>Word 4 back</th><th>New first word</th></tr>' + rows + '</table></div>')
    keys = '<div class="row">' + "".join('<div><div class="cap">Round key %d</div>%s</div>' % (i, grid(aes.bytes_to_state(k), (), True))
                                         for i, k in enumerate(result["round_keys"])) + "</div>"
    intro = ("The 16-byte key is split into 4 words. Each new round key starts with a word made by <b>RotWord</b>, "
             "<b>SubWord</b> (S-box), XOR <b>Rcon</b> into the first byte, then XOR with the word 4 positions back. "
             "The other 3 words are simple XORs.")
    return [node("K", "Key expansion: first word of each round key", intro, table),
            node("K", "All 11 round keys", "Round key 0 is the original key. The next 10 are derived from it.", keys)]


def explain_aes(result, is_encrypt):
    section("↳", "Step-by-step timeline")
    index = 0
    if len(result["blocks"]) > 1:
        labels = ["Block %d (%s…)" % (i + 1, aes.bytes_to_hex(b["input"])[:12]) for i, b in enumerate(result["blocks"])]
        index = labels.index(st.selectbox("Choose which 16-byte block to explain", labels))
    block = result["blocks"][index]
    choice = st.radio("Stage", ["Key Expansion"] + aes.STAGE_NAMES + ["Show all"], horizontal=True,
                      label_visibility="collapsed", key="stage_" + ("e" if is_encrypt else "d"))
    show('<div class="note">Amber cells = bytes changed by that operation. Pick a stage to move through the algorithm.</div>')
    if choice == "Key Expansion":
        show(timeline(aes_key_nodes(result)))
        return
    show(aes_nodes(block, aes.STAGE_NAMES if choice == "Show all" else [choice], is_encrypt))
    if choice in ("Round 10", "Show all"):
        show('<div class="result"><div class="cap">Output of this block</div><div class="mono" style="color:#3BE8D0">%s</div></div>'
             % aes.bytes_to_hex(block["output"]))


# ---------------------------------------------------------------- Hill explanation
def explain_hill(res):
    section("↳", "Step-by-step timeline")
    size, matrix, info = res["size"], res["matrix"], res["key_info"]
    encrypt = res["mode"] == "encrypt"
    chips = lambda text, nums: "".join('<span class="chip">%s=%d</span>' % (esc(c), n) for c, n in zip(text, nums))
    vectors = '<div class="eq">' + "".join(bracket(col(b["vector"])) for b in res["blocks"]) + "</div>"
    steps = [("Clean the text", "Hill works on letters only: spaces, digits and punctuation are <b>removed</b>; letters become uppercase.",
              '<div class="mono">input : %s<br>cleaned: %s<br>removed: %d character(s)</div>' % (esc(res["original"]), esc(res["cleaned"]), res["removed"])),
             ("Letters → numbers", "A=0, B=1, …, Z=25.", chips(res["cleaned"], res["numbers"]))]
    if encrypt:
        pad = ("%d letter(s) '%s' added so the length fits blocks of %d." % (res["pad_count"], hill.PAD_LETTER, size)
               if res["pad_count"] else "No padding needed.")
        steps.append(("Padding", pad, '<div class="mono">padded text: %s</div>' % esc(res["padded"])))
    steps.append(("Split into blocks of %d" % size, "Each block becomes a column vector.", vectors))
    steps.append(("Key matrix K (%dx%d)" % (size, size),
                  "Ciphertext block = K × plaintext block (mod 26)." if encrypt else "Decryption needs the inverse of K modulo 26.",
                  bracket(matrix)))
    used, name = matrix, "K × P"
    if not encrypt:
        d, dm, di = info["det"], info["det_mod"], info["det_inverse"]
        steps.append(("Determinant", "det(K) with whole numbers, then reduced mod 26.",
                      '<div class="mono">det(K) = %d<br>det(K) mod 26 = <span class="mod">%d</span><br>gcd(%d, 26) = %d → invertible</div>'
                      % (d, dm, dm, hill.gcd(dm, 26))))
        steps.append(("Modular inverse of the determinant", "Find d⁻¹ so that d × d⁻¹ ≡ 1 (mod 26).",
                      '<div class="mono">%d × %d = %d → mod 26 = <span class="mod">1</span><br>d⁻¹ = %d</div>' % (dm, di, dm * di, di)))
        steps.append(("Cofactors and adjugate", "Cofactor(i,j) = (−1)^(i+j) × determinant of the matrix without row i and column j.",
                      '<div class="row"><div><div class="cap">Cofactor matrix</div>%s</div><div><div class="cap">Adjugate (transpose)</div>%s</div></div>'
                      % (bracket(info["cofactors"]), bracket(info["adjugate"]))))
        steps.append(("Inverse key matrix K⁻¹ (mod 26)", "K⁻¹ = d⁻¹ × adjugate(K) (mod 26). Check: K × K⁻¹ = identity.",
                      '<div class="eq">%s<span>=</span><span>%d ×</span>%s<span class="mod">mod 26</span></div><div class="eq">%s</div>'
                      % (bracket(info["inverse"], True), di, bracket(info["adjugate"]), bracket(info["check"]))))
        used, name = info["inverse"], "K⁻¹ × C"
    for i, b in enumerate(res["blocks"]):
        calcs = "".join('<div class="mono">row %d: %s</div>' % (r + 1, esc(t)) for r, t in enumerate(b["row_texts"]))
        eq = ('<div class="eq">%s<span>×</span>%s<span>=</span>%s<span class="mod">mod 26 →</span>%s</div>'
              % (bracket(used), bracket(col(b["vector"])), bracket(col(b["raw"])), bracket(col(b["result"]), True)))
        steps.append(("Block %d: %s → %s" % (i + 1, b["letters_in"], b["letters_out"]), "Result = %s (mod 26)" % name, eq + calcs))
    steps.append(("Numbers → letters", "Each number is turned back into a letter.",
                  chips(res["output"], res["result_numbers"]) + '<div class="mono" style="margin-top:.6rem">Result: <span style="color:#3BE8D0">%s</span></div>' % esc(res["output"])))
    show(timeline([node(i + 1, t, n, b) for i, (t, n, b) in enumerate(steps)]))


def verify(algo, op, text, key_text, matrix, result):
    """Run the opposite operation and check we get back exactly what we started from."""
    try:
        if algo.startswith("AES"):
            if op == "Encrypt":
                return aes.decrypt_text(result["output"], key_text)["output"] == text
            return aes.encrypt_text(result["output"], key_text)["output"] == "".join(text.split()).lower()
        if op == "Encrypt":
            return hill.decrypt(result["output"], matrix)["output"] == result["padded"]
        return hill.encrypt(result["output"], matrix)["output"] == result["cleaned"]
    except ValueError:
        return False


# ---------------------------------------------------------------- result
def render_result(saved):
    res, algo, op = saved["result"], saved["algo"], saved["op"]
    chips = ["<span class='chip'>%s</span>" % esc(algo), "<span class='chip'>%s</span>" % op]
    if algo.startswith("AES"):
        chips.append("<span class='chip'>ECB · PKCS#7</span><span class='chip'>%d block(s)</span>" % len(res["blocks"]))
        if op == "Encrypt":
            chips.append("<span class='chip'>padding: %d byte(s)</span>" % res["pad_length"])
    else:
        chips.append("<span class='chip'>%dx%d key</span>" % (res["size"], res["size"]))
        if op == "Encrypt" and res["pad_count"]:
            chips.append("<span class='chip'>padding: %d × X</span>" % res["pad_count"])
    chips.append("<span class='chip ok'>✓ verified by the reverse operation</span>" if saved["verified"]
                 else "<span class='chip'>⚠ reverse check failed</span>")
    section("✓", "Result")
    show('<div class="result"><div class="cap">Original input</div><div class="mono">%s</div>%s'
         '<div class="cap" style="margin-top:.6rem">%s (use the copy icon below)</div></div>'
         % (esc(saved["input"]), "".join(chips), "Ciphertext" if op == "Encrypt" else "Decrypted plaintext"))
    st.code(res["output"], language=None)
    if algo.startswith("AES") and op == "Encrypt":
        st.caption("The same ciphertext in Base64:")
        st.code(base64.b64encode(bytes.fromhex(res["output"])).decode(), language=None)
    if algo.startswith("AES"):
        explain_aes(res, op == "Encrypt")
    else:
        if op == "Decrypt":
            st.caption("Any X at the end may be padding added during encryption; Hill cannot tell it apart from a real X.")
        explain_hill(res)


# ---------------------------------------------------------------- page
def main():
    components.html(HERO, height=290)
    a, b = st.columns(2)
    with a:
        section(1, "Algorithm")
        algo = st.radio("Algorithm", ["AES (10 Rounds)", "Hill Cipher"], horizontal=True, label_visibility="collapsed")
    with b:
        section(2, "Operation")
        op = st.radio("Operation", ["Encrypt", "Decrypt"], horizontal=True, label_visibility="collapsed")

    section(3, "Input")
    is_aes = algo.startswith("AES")
    label = "Plaintext" if op == "Encrypt" else "Ciphertext"
    size = 2
    if not is_aes:  # outside the form, because changing the size changes the form itself
        size = st.selectbox("Key matrix size", [2, 3, 4], format_func=lambda s: "%dx%d" % (s, s), key="hill_size")

    # Everything inside the form is sent together when the button is pressed. This avoids the classic
    # Streamlit problem where a click right after typing is lost because the field had not committed yet.
    with st.form("cipher_form"):
        key_text, matrix = "", None
        if is_aes:
            text = st.text_area(label, value="Two One Nine Two" if op == "Encrypt" else "", key="aes_" + op, height=100,
                                placeholder="Type your message" if op == "Encrypt" else "Paste hex ciphertext (32 hex digits per block)")
            key_text = st.text_input("Key (exactly 16 characters, or 32 hex digits)", value="Thats my Kung Fu", key="aes_key")
            st.caption("Mode: ECB with PKCS#7 padding (to show one block at a time; not secure for real data).")
        else:
            text = st.text_area(label + " (letters only)", value="HELP" if op == "Encrypt" else "", key="hill_" + op, height=100,
                                placeholder="Letters A-Z. Spaces and punctuation are removed.")
            defaults = {2: [[3, 3], [2, 5]], 3: [[6, 24, 1], [13, 16, 10], [20, 17, 15]],
                        4: [[2, 1, 0, 0], [1, 1, 0, 0], [0, 0, 3, 2], [0, 0, 1, 1]]}
            st.markdown("**Key matrix** (whole numbers; must be invertible modulo 26)")
            matrix = []
            for i in range(size):
                cols = st.columns(size + 2)
                matrix.append([cols[j].number_input("k%d%d" % (i, j), value=defaults[size][i][j], step=1, format="%d",
                                                    key="hill_%d_%d_%d" % (size, i, j), label_visibility="collapsed")
                               for j in range(size)])
        submitted = st.form_submit_button("🔐 " + op, type="primary")

    if submitted:
        try:
            if is_aes:
                result = (aes.encrypt_text if op == "Encrypt" else aes.decrypt_text)(text, key_text)
            else:
                result = (hill.encrypt if op == "Encrypt" else hill.decrypt)(text, matrix)
            st.session_state["saved"] = {"algo": algo, "op": op, "input": text, "result": result,
                                         "verified": verify(algo, op, text, key_text, matrix, result)}
        except ValueError as error:
            st.session_state.pop("saved", None)
            st.error(str(error))

    # Show a stored result only while it belongs to the selected algorithm and operation.
    saved = st.session_state.get("saved")
    if saved and saved["algo"] == algo and saved["op"] == op:
        render_result(saved)


main()
