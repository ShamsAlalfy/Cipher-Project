# app.py - Streamlit interface for the AES and Hill cipher learning lab.
# Run with:  streamlit run app.py     (aes.py and hill.py must be in the same folder)
import base64
import html
import streamlit as st
import streamlit.components.v1 as components
import aes
import hill

st.set_page_config(page_title="Cipher Lab", layout="wide")

# ---------------------------------------------------------------- style (no blank lines inside!)
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Manrope:wght@400;500;600;700&family=Fira+Code:wght@400;500&display=swap');
:root{--bg:#0B0D1C;--glass:rgba(255,255,255,.04);--edge:rgba(255,255,255,.1);--violet:#8A6CFF;--aqua:#3BE8D0;--amber:#FFC463;--text:#ECEEFF;--muted:#A9AFDB;--mono:'Fira Code',ui-monospace,Consolas,monospace;}
.stApp{background:var(--bg);color:var(--text);font-family:'Manrope',system-ui,sans-serif;line-height:1.55;}
[data-testid="stHeader"]{background:transparent;}
.block-container{max-width:1080px;padding-top:2rem;padding-bottom:5rem;}
html,body,.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{color-scheme:dark;background-color:#0B0D1C;}
.stMarkdown,[data-testid="stMarkdownContainer"],.stMarkdown p,.stMarkdown li,[data-testid="stWidgetLabel"],[data-testid="stWidgetLabel"] *,label,label *{color:var(--text)!important;}
[data-testid="stWidgetLabel"] p{font-size:.88rem;font-weight:600;}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] *{color:var(--muted)!important;}
[data-testid="stAlert"]{background:rgba(255,122,168,.12)!important;border:1px solid rgba(255,122,168,.55);border-radius:6px;}
[data-testid="stAlert"] *{color:#FFD3E1!important;background:transparent!important;}
.sec{font-weight:700;font-size:1.1rem;margin:2.4rem 0 1rem;padding-top:1.1rem;border-top:1px solid var(--edge);}
.lbl{font-size:.8rem;font-weight:600;color:var(--muted);margin:1.6rem 0 .5rem;}
div[role="radiogroup"]{gap:10px;flex-wrap:wrap;}
div[role="radiogroup"] label{background:transparent;border:1px solid var(--edge);margin:0;border-radius:12px!important;padding:.65rem 1.3rem;cursor:pointer;transition:background .3s ease,border-color .3s ease,color .3s ease,transform .25s ease,box-shadow .3s ease;}
div[role="radiogroup"] label:first-of-type{border-radius:12px!important;}
div[role="radiogroup"] label:last-of-type{border-radius:12px!important;}
div[role="radiogroup"] label:hover{background:var(--glass);border-color:var(--aqua);transform:translateY(-2px);}
div[role="radiogroup"] label:has(input:checked){background:linear-gradient(135deg,#00F5FF,#A855F7);border-color:transparent;box-shadow:0 0 18px rgba(168,85,247,.25);transform:translateY(-1px);}
div[role="radiogroup"] label:has(input:checked) *{color:#0B0D1C!important;font-weight:700;}
div[role="radiogroup"] label > div:first-child{display:none;}
div[role="radiogroup"] label:has(input:focus-visible){outline:2px solid var(--aqua);outline-offset:3px;}
[class*="st-key-stage_"] div[role="radiogroup"]{gap:.1rem 1rem;}
[class*="st-key-stage_"] div[role="radiogroup"] label{border:none;border-bottom:2px solid transparent;border-radius:0!important;margin:0;padding:.4rem .1rem;}
[class*="st-key-stage_"] div[role="radiogroup"] label *{color:var(--muted)!important;font-size:.88rem;}
[class*="st-key-stage_"] div[role="radiogroup"] label:hover{background:transparent;border-bottom-color:var(--edge);}
[class*="st-key-stage_"] div[role="radiogroup"] label:has(input:checked){background:transparent;border-bottom-color:var(--violet);}
[class*="st-key-stage_"] div[role="radiogroup"] label:has(input:checked) *{color:var(--text)!important;font-weight:700;}
[data-baseweb="input"],[data-baseweb="base-input"],[data-baseweb="textarea"]{background:#151834!important;border-color:var(--edge)!important;border-radius:6px!important;}
[data-baseweb="input"]:focus-within,[data-baseweb="textarea"]:focus-within{border-color:var(--violet)!important;box-shadow:0 0 0 1px var(--violet)!important;}
input,textarea{background:transparent!important;color:#ECEEFF!important;-webkit-text-fill-color:#ECEEFF!important;caret-color:var(--aqua)!important;font-family:var(--mono)!important;}
textarea{font-size:.92rem!important;line-height:1.55!important;}
[data-testid="stNumberInput"] input{text-align:center;}
input::placeholder,textarea::placeholder{color:#7b82b5!important;-webkit-text-fill-color:#7b82b5!important;opacity:1!important;}
div[data-baseweb="select"]>div{background:#151834!important;border-radius:6px;border:1px solid var(--edge)!important;}
div[data-baseweb="select"] *{color:#ECEEFF!important;-webkit-text-fill-color:#ECEEFF!important;}
div[data-baseweb="select"] svg{fill:#ECEEFF!important;}
div[data-baseweb="popover"],div[data-baseweb="popover"] > div,div[data-baseweb="popover"] ul{background:#151834!important;}
div[data-baseweb="popover"] li,div[data-baseweb="popover"] li *{background:#151834!important;color:#ECEEFF!important;}
div[data-baseweb="popover"] li:hover,div[data-baseweb="popover"] li[aria-selected="true"]{background:#232857!important;}
[data-testid="stNumberInput"] button{background:#1d2142!important;color:#ECEEFF!important;border-color:var(--edge)!important;}
[data-testid="stNumberInput"] button svg{fill:#ECEEFF!important;}
.stButton>button,[data-testid="stFormSubmitButton"]>button{background:var(--violet);border:1px solid var(--violet);border-radius:6px;padding:.6rem 2rem;transition:background .15s,border-color .15s;box-shadow:none;}
.stButton>button:hover,[data-testid="stFormSubmitButton"]>button:hover{background:var(--aqua);border-color:var(--aqua);}
.stButton>button:focus-visible,[data-testid="stFormSubmitButton"]>button:focus-visible{outline:2px solid var(--aqua);outline-offset:2px;}
.stButton>button *,[data-testid="stFormSubmitButton"]>button *{color:#0B0D1C!important;font-weight:700;}
[data-testid="stCode"] pre{background:var(--glass)!important;border:1px solid rgba(59,232,208,.45);border-radius:6px;}
[data-testid="stCode"] code,[data-testid="stCode"] code *{color:var(--aqua)!important;font-family:var(--mono)!important;background:transparent!important;}
[data-testid="stForm"]{border:none!important;padding:0!important;background:transparent!important;}
label[data-testid="stRadioOption"] > div > div:first-child{display:none;}
[data-testid="stTextAreaRootElement"],[data-testid="stTextInputRootElement"],[data-testid="stNumberInputContainer"],.react-aria-ComboBox [role="group"]{background:#151834!important;border:1px solid var(--edge)!important;border-radius:6px!important;}
[data-testid="stTextAreaRootElement"]:focus-within,[data-testid="stTextInputRootElement"]:focus-within,[data-testid="stNumberInputContainer"]:focus-within,.react-aria-ComboBox [role="group"]:focus-within{border-color:var(--violet)!important;box-shadow:0 0 0 1px var(--violet)!important;}
[data-testid="stNumberInputContainer"] button{background:#1d2142!important;color:#ECEEFF!important;border-color:var(--edge)!important;}
[role="listbox"],[role="listbox"] [role="option"]{background:#151834!important;color:#ECEEFF!important;}
[role="listbox"] [role="option"]:hover,[role="listbox"] [role="option"][aria-selected="true"],[role="listbox"] [role="option"][data-focused="true"]{background:#232857!important;}
.result{background:var(--glass);border:1px solid var(--edge);border-left:3px solid var(--aqua);border-radius:6px;padding:1.1rem 1.3rem;margin-bottom:.4rem;}
.meta{display:flex;flex-wrap:wrap;gap:.3rem 1.6rem;margin:0 0 1rem;font-family:var(--mono);font-size:.78rem;color:var(--muted);}
.meta .ok{color:var(--aqua);}
.meta .bad{color:var(--amber);}
.chip{display:inline-block;margin:0 .3rem .35rem 0;border:1px solid var(--edge);color:#CFC4FF;border-radius:4px;padding:.1rem .5rem;font-family:var(--mono);font-size:.8rem;}
.cap{font-size:.78rem;color:var(--muted);margin-bottom:.35rem;}
.mono{font-family:var(--mono);font-size:.9rem;overflow-wrap:anywhere;}
.mod{color:var(--amber);}
.round{display:flex;align-items:baseline;flex-wrap:wrap;gap:.2rem 1.1rem;margin:2.2rem 0 .3rem;padding-bottom:.55rem;border-bottom:1px solid var(--edge);font-weight:700;font-size:1.1rem;color:var(--violet);}
.round em{font-style:normal;font-weight:500;font-size:.78rem;color:var(--muted);font-family:var(--mono);}
.round.final{color:var(--aqua);}
.timeline{margin:.9rem 0 1rem .9rem;padding-left:2.4rem;border-left:1px solid var(--violet);}
.node{position:relative;padding:.1rem 0 1.6rem;}
.badge{position:absolute;left:-3.35rem;top:0;width:1.9rem;height:1.9rem;border-radius:6px;background:var(--bg);border:1px solid var(--violet);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:.75rem;color:#CFC4FF;}
.card{padding:0;}
.ttl{font-weight:700;font-size:1rem;}
.note{color:var(--muted);font-size:.88rem;margin:.15rem 0 .85rem;max-width:46rem;}
.row{display:flex;gap:2rem;flex-wrap:wrap;align-items:flex-start;}
.grid{display:inline-grid;grid-template-columns:repeat(4,2.6rem);gap:.3rem;}
.cell{height:2.4rem;border-radius:4px;background:#10132b;border:1px solid var(--edge);display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:.9rem;}
.cell.changed{background:var(--amber);color:#0B0D1C!important;border-color:var(--amber);animation:pop .35s ease both;}
.cell.keycell{border-color:var(--violet);color:#CFC4FF;}
@keyframes pop{0%{transform:scale(.85);}100%{transform:scale(1);}}
table.keys{border-collapse:collapse;border:none!important;width:100%;font-family:var(--mono);font-size:.82rem;}
table.keys th,table.keys td{border:none!important;border-bottom:1px solid var(--edge)!important;background:transparent!important;padding:.45rem .7rem .45rem 0;text-align:left;white-space:nowrap;}
table.keys th{color:var(--aqua);font-weight:500;}
.eq{display:flex;align-items:center;gap:.8rem;flex-wrap:wrap;font-family:var(--mono);margin:.45rem 0;}
table.bm{border-collapse:separate;border-spacing:.5rem .15rem;border-left:2px solid var(--violet);border-right:2px solid var(--violet);border-radius:4px;font-family:var(--mono);}
table.bm td,table.bm tr{border:none!important;background:transparent!important;}
table.bm td{text-align:center;min-width:1.6rem;padding:.1rem .3rem;}
table.bm.res td{color:var(--aqua);}
@media (max-width:640px){.grid{grid-template-columns:repeat(4,2.2rem);}.cell{height:2.1rem;font-size:.75rem;}.timeline{margin-left:.6rem;padding-left:1.8rem;}.badge{left:-2.75rem;}.row{gap:1.2rem;}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;}}
</style>
"""

# Animated banner (runs in its own small iframe): a real AES block "decodes" itself.
HERO = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@700&family=Manrope&family=Fira+Code&display=swap');
body{margin:0;background:transparent;font-family:'Manrope',sans-serif;overflow:hidden}
.w{display:flex;align-items:flex-end;justify-content:space-between;gap:2rem;flex-wrap:wrap;padding:.4rem 0 1.6rem;border-bottom:1px solid rgba(255,255,255,.1);}
h1{font-family:'Unbounded',sans-serif;font-weight:700;font-size:clamp(1.9rem,5vw,3rem);line-height:1.05;margin:0 0 1rem;white-space:nowrap; color:linear-gradient(to bottom, #00F5FF 0%, #A855F7 100%)}
h1#t {font-family: 'Unbounded', sans-serif; font-weight: 700; font-size: clamp(1.9rem, 5vw, 3rem); line-height: 1.05; margin: 0 0 1rem; white-space: nowrap; background-image: linear-gradient(180deg,#00F5FF 0%,#A855F7 100%); color: transparent !important; -webkit-text-fill-color: transparent !important; -webkit-background-clip: text !important; background-clip: text !important; display: inline-block;}
p{margin:0;max-width:28rem;color:#A9AFDB;line-height:1.6;font-size:.98rem}
#g{display:grid;grid-template-columns:repeat(4,2.8rem);gap:.3rem;cursor:pointer}
#g div{height:2.8rem;border-radius:4px;display:flex;align-items:center;justify-content:center;font:.88rem 'Fira Code',monospace;background:#10132b;color:#FFC463;border:1px solid rgba(255,255,255,.1)}
#g div.ok{color:#3BE8D0;border-color:rgba(59,232,208,.45)}
small{display:block;margin-top:.55rem;color:#7b82b5;font:.75rem 'Fira Code',monospace}
@media (max-width:560px){p{display:none}#g{grid-template-columns:repeat(4,2.4rem)}#g div{height:2.4rem;font-size:.78rem}}
</style>
<div class="w"><div><h1 id="t">Cipher Lab</h1><p>Encrypt with AES-128 or the Hill cipher, then follow every byte and every matrix on its way to the result.</p></div>
<div><div id="g"></div><small>A real AES block. Click to replay.</small></div></div>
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


def section(title):
    show('<div class="sec">%s</div>' % esc(title))


def control_label(text):
    show('<div class="lbl">%s</div>' % esc(text))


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
        stage_steps = [s for s in block["steps"] if s["stage"] == stage]
        operations = ", ".join(s["name"].split(" (")[0] for s in stage_steps)
        out += '<div class="round%s">%s<em>%s</em></div>' % (" final" if stage == "Round 10" else "", esc(label), esc(operations))
        nodes = []
        for s in stage_steps:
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
    section("Step-by-step timeline")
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
    section("Step-by-step timeline")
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
    meta = ["<span>%s</span>" % esc(algo), "<span>%s</span>" % op]
    if algo.startswith("AES"):
        meta.append("<span>ECB, PKCS#7</span><span>%d block(s)</span>" % len(res["blocks"]))
        if op == "Encrypt":
            meta.append("<span>padding: %d byte(s)</span>" % res["pad_length"])
    else:
        meta.append("<span>%dx%d key</span>" % (res["size"], res["size"]))
        if op == "Encrypt" and res["pad_count"]:
            meta.append("<span>padding: %d x X</span>" % res["pad_count"])
    meta.append("<span class='ok'>Verified by the reverse operation</span>" if saved["verified"]
                else "<span class='bad'>Reverse check failed</span>")
    section("Result")
    show('<div class="result"><div class="meta">%s</div><div class="cap">Original input</div><div class="mono">%s</div>'
         '<div class="cap" style="margin-top:.9rem">%s (copy it with the icon in the box below)</div></div>'
         % ("".join(meta), esc(saved["input"]), "Ciphertext" if op == "Encrypt" else "Decrypted plaintext"))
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
    components.html(HERO, height=268)
    a, b = st.columns(2)
    with a:
        control_label("Algorithm")
        algo = st.radio("Algorithm", ["AES (10 Rounds)", "Hill Cipher"], horizontal=True, label_visibility="collapsed")
    with b:
        control_label("Operation")
        op = st.radio("Operation", ["Encrypt", "Decrypt"], horizontal=True, label_visibility="collapsed")

    section("Input")
    is_aes = algo.startswith("AES")
    label = "Plaintext" if op == "Encrypt" else "Ciphertext"
    size = 2
    if not is_aes:  # outside the form, because changing the size changes the form itself
        size = st.selectbox("Key matrix size", [2, 3], format_func=lambda s: "%dx%d" % (s, s), key="hill_size")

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
            defaults = {2: [[3, 3], [2, 5]], 3: [[6, 24, 1], [13, 16, 10], [20, 17, 15]]}
            st.markdown("**Key matrix** (whole numbers; must be invertible modulo 26)")
            matrix = []
            for i in range(size):
                cols = st.columns(size + 2)
                matrix.append([cols[j].number_input("k%d%d" % (i, j), value=defaults[size][i][j], step=1, format="%d",
                                                    key="hill_%d_%d_%d" % (size, i, j), label_visibility="collapsed")
                               for j in range(size)])
        submitted = st.form_submit_button(op, type="primary")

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