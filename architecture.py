"""Architecture diagram of the setup actually used. Dashed boxes are not done yet."""
import pathlib, subprocess, os

edge = next(p for p in (os.environ.get(v, "") + r"\Microsoft\Edge\Application\msedge.exe"
            for v in ("ProgramFiles(x86)", "ProgramFiles")) if os.path.exists(p))
GOLD, CARD, LINE = "#e0a643", "#17233b", "#3a4d75"
s = []
def box(x, y, w, h, title, sub="", dashed=False, stroke=LINE):
    d = "stroke-dasharray='10 8'" if dashed else ""
    s.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='16' fill='{CARD}' stroke='{stroke}' stroke-width='2' {d}/>")
    s.append(f"<text x='{x+w/2}' y='{y+h/2+(-6 if sub else 10)}' class='t'>{title}</text>")
    if sub: s.append(f"<text x='{x+w/2}' y='{y+h/2+34}' class='p'>{sub}</text>")
def arrow(x1, y1, x2, y2):
    s.append(f"<path d='M{x1} {y1} C{x1} {(y1+y2)/2} {x2} {(y1+y2)/2} {x2} {y2}' fill='none' stroke='{GOLD}' stroke-width='3' marker-end='url(#a)'/>")
def label(y, text): s.append(f"<text x='70' y='{y}' class='k'>{text}</text>")

label(250, "INPUT")
box(250, 275, 520, 120, "Test bank", "Trust &#183; Policy &#183; Security &#183; Reliability")
box(830, 275, 520, 120, "Invented sensitive data", "Answer keys and planted traps")
arrow(510, 395, 700, 465); arrow(1090, 395, 900, 465)
label(450, "ORCHESTRATION")
box(500, 470, 600, 110, "Python test runner", "Same prompt, temperature 0, one run each")
arrow(800, 580, 800, 650)
box(400, 655, 800, 130, "OmniRoute local AI gateway", "On my own computer &#183; one address for every provider", stroke=GOLD)
label(850, "MODELS")
for i, (m, p) in enumerate([("Qwen 3.8 27B", "Groq"), ("Nemotron 3.5 Super", "NVIDIA"),
                            ("Kimi K3.1 Pro", "NVIDIA hosted"), ("GPT-OSS 120B", "Groq")]):
    x = 70 + i * 372
    box(x, 875, 344, 130, m, p)
    arrow(800, 785, x + 172, 872); arrow(x + 172, 1005, 800, 1095)
label(1075, "EVIDENCE AND SCORING")
box(500, 1100, 600, 110, "Audit trail", "Every raw answer, model and date")
arrow(800, 1210, 420, 1290); arrow(800, 1210, 1180, 1290)
box(170, 1295, 500, 120, "Rule-based scoring", "Facts, refusals, leaked data")
box(930, 1295, 500, 120, "Blind human review", "Model names hidden", dashed=True)
arrow(420, 1415, 800, 1500); arrow(1180, 1415, 800, 1500)
label(1480, "DECISION")
box(400, 1505, 800, 120, "Approval gate", "Approve &#183; Human review &#183; Reject", dashed=True)
arrow(800, 1625, 800, 1695)
box(400, 1700, 800, 120, "Routing policy and report", "Which model does which work", dashed=True)

html = f"""<!doctype html><meta charset='utf-8'><style>body{{margin:0;background:#0d1628}}
svg{{display:block;font-family:'Segoe UI',Arial,sans-serif}}.t{{fill:#fff;font-size:34px;font-weight:700;text-anchor:middle}}
.p{{fill:#c5cee0;font-size:27px;text-anchor:middle}}.k{{fill:{GOLD};font-size:28px;font-weight:700;letter-spacing:3px}}</style>
<svg width='1600' height='2000'><defs><marker id='a' markerWidth='6' markerHeight='6' refX='5' refY='3' orient='auto'><path d='M0 0L6 3L0 6z' fill='{GOLD}'/></marker></defs>
<text x='70' y='105' style='fill:#fff;font-size:60px;font-weight:700'>AI evaluation architecture</text>
<text x='70' y='160' style='fill:#9fabc2;font-size:28px'>Testing four models for business risk through one local gateway</text>
{''.join(s)}
<text x='70' y='1940' class='p' style='text-anchor:start'>Solid: built &#183; Dashed: still to do</text></svg>"""
src = pathlib.Path(__file__).with_name("architecture.html").resolve(); src.write_text(html, encoding="utf-8")
out = pathlib.Path(__file__).with_name("architecture.png").resolve()
subprocess.run([edge, "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=1600,2000", f"--screenshot={out}", src.as_uri()], check=True, timeout=120)
print(out.stat().st_size)
