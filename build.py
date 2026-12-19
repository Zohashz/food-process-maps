"""Builds the process-map poster from the CSV files in data/."""
import csv, html
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent
def read(name):
    with open(ROOT / "data" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))
e = html.escape

def check_raci(rows):
    for r in rows:
        codes = [v for k, v in r.items() if k != "activity"]
        a = sum("A" in c.split("/") for c in codes)
        resp = sum("R" in c.split("/") for c in codes)
        if a != 1 or resp < 1:
            raise ValueError(f"{r['activity']}: needs exactly one A and at least one R")

steps, raci, sipoc = read("process_steps.csv"), read("raci.csv"), read("sipoc.csv")
check_raci(raci)
import json
kpi = json.loads((ROOT / "data" / "kpi.json").read_text(encoding="utf-8"))

flow = "".join(
    f'<div class="step {s["control"][:3].lower()}"><b>{s["step"]}</b><span>{e(s["name"])}<small>{e(s["limit"])}</small>{'<strong>' + e(kpi['steps'][s['step']]) + '</strong>' if s['step'] in kpi['steps'] else ''}</span>'
    f'<em>{s["control"]}</em></div>' + ('<div class="arr">▼</div>' if i < len(steps) - 1 else "")
    for i, s in enumerate(steps))

def table(rows, cls, cell):
    heads = list(rows[0])
    h = "".join(f"<th>{e(k.title() if k == 'activity' else k)}</th>" for k in heads)
    b = "".join("<tr>" + "".join(cell(k, r[k]) for k in heads) + "</tr>" for r in rows)
    return f'<table class="{cls}"><tr>{h}</tr>{b}</table>'

raci_t = table(raci, "raci", lambda k, v: f"<td>{e(v)}</td>" if k == "activity" else
               f'<td><i class="{v[:1]}">{v or "–"}</i></td>')
sipoc_t = table(sipoc, "sipoc", lambda k, v: f"<td>{e(v)}</td>")

def node(x, y, w, h, text, kind="box"):
    lines = text.split("|")
    shape = (f'<polygon points="{x},{y+h/2} {x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h}" class="dia"/>'
             if kind == "dia" else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="{kind}"/>')
    ty = y + h/2 - (len(lines)-1)*9 + 5
    return shape + "".join(f'<text x="{x+w/2}" y="{ty+i*18}" class="t {kind}t">{e(l)}</text>' for i, l in enumerate(lines))
def line(pts): return f'<polyline points="{pts}" class="ln" marker-end="url(#a)"/>'

lanes = "".join(f'<rect x="0" y="{i*100}" width="940" height="100" class="lane{i%2}"/><text x="14" y="{i*100+55}" class="lbl">{n}</text>'
                for i, n in enumerate(['Reception', 'QC Lab', 'QA Manager']))
swim = ('<svg viewBox="0 0 940 300"><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M0 0L10 5L0 10z" fill="#24506b"/></marker></defs>' + lanes
    + node(125,22,155,56,"Screening test|positive") + node(320,22,155,56,"Hold tanker,|do not unload")
    + node(320,122,155,56,"Confirm with|retained sample") + node(515,205,160,90,"Result|negative?","dia")
    + node(740,122,170,56,"Release|to unload","ok") + node(740,222,170,56,"Reject &|inform supplier","bad")
    + line("280,50 318,50") + line("397,78 397,120") + line("475,150 595,150 595,203")
    + line("675,250 738,250") + line("635,227 635,150 738,150")
    + '<text x="688" y="243" class="yn">No</text><text x="685" y="142" class="yn">Yes</text></svg>')

page = f'''<!doctype html><meta charset="utf-8"><style>
body{{margin:0;width:1600px;background:#eef3f6;color:#132c3d;font:17px/1.3 Inter,"DejaVu Sans",sans-serif}}
header{{background:#12384f;color:#fff;padding:34px 44px}}h1{{margin:0;font-size:42px}}header p{{margin:8px 0 0;color:#a9dbe8;font-size:20px}}
main{{display:grid;grid-template-columns:480px 1fr;gap:24px;padding:24px}}
section{{background:#fff;border-radius:16px;padding:22px;box-shadow:0 2px 10px #0001}}h2{{margin:0 0 16px;font-size:23px;color:#12384f}}
.col{{display:flex;flex-direction:column;gap:24px;min-width:0}}
.step{{display:flex;align-items:center;gap:14px;border:2px solid #cbdbe4;border-radius:12px;padding:11px 14px;min-height:50px}}
.step>b{{width:30px;height:30px;border-radius:50%;background:#12384f;color:#fff;display:grid;place-items:center;flex:none}}
.step span{{flex:1;font-weight:600}}strong{{display:block;margin-top:3px;font-size:14px;color:#0b6e80}}.head{{font-weight:700;color:#fff!important}}small{{display:block;font-weight:400;color:#557083;font-size:14px}}
em{{font:700 13px sans-serif;border-radius:20px;padding:5px 10px;background:#e8eef2}}
.ccp{{border-color:#c8412f;background:#fdf0ee}}.ccp em{{background:#c8412f;color:#fff}}.opr{{border-color:#d99413;background:#fff8ea}}.opr em{{background:#f2b33d}}
.arr{{text-align:center;color:#7d9aab;font-size:13px;line-height:26px}}
table{{width:100%;border-collapse:collapse;text-align:center}}th{{background:#12384f;color:#fff;padding:10px;font-size:15px}}
td{{border-bottom:1px solid #dbe6ec;padding:9px}}.raci td:first-child{{text-align:left;font-weight:600}}
i{{font:700 15px sans-serif;display:inline-block;min-width:44px;padding:4px 0;border-radius:7px}}
i.A{{background:#12384f;color:#fff}}i.R{{background:#2b8a9e;color:#fff}}i.C{{background:#cdeaf0}}i.I{{background:#edf1f3}}
.key{{font-size:14px;color:#557083;margin:12px 0 0}}svg{{width:100%;display:block}}
.lane0{{fill:#f2f7f9}}.lane1{{fill:#e6eff4}}.lbl{{font-weight:700;font-size:15px;fill:#12384f}}
.box{{fill:#fff;stroke:#24506b;stroke-width:2}}.ok{{fill:#dcf1e4;stroke:#2e8b57;stroke-width:2}}.bad{{fill:#fdf0ee;stroke:#c8412f;stroke-width:2}}
.dia{{fill:#fff1cc;stroke:#d99413;stroke-width:2}}.t{{text-anchor:middle;font-size:15px;font-weight:600;fill:#132c3d}}
.ln{{fill:none;stroke:#24506b;stroke-width:2}}.yn{{font-size:14px;fill:#24506b;text-anchor:middle}}
footer{{padding:0 44px 26px;color:#557083;font-size:14px}}
</style><header><h1>Raw Milk Reception — Process Map</h1><p>Process flow · SIPOC · RACI · Deviation swimlane</p><p class="head">{e(kpi["headline"])}</p></header>
<main><section><h2>1. Process flow & food safety controls</h2>{flow}<p class="key">CCP = critical control point · OPRP = operational prerequisite programme · PRP = prerequisite programme</p></section>
<div class="col"><section><h2>2. SIPOC</h2>{sipoc_t}</section>
<section><h2>3. RACI matrix</h2>{raci_t}<p class="key">R = Responsible · A = Accountable · C = Consulted · I = Informed</p></section>
<section><h2>4. Deviation swimlane</h2>{swim}</section></div></main>
<footer>Illustrative example for portfolio use. Control points and limits must come from each plant's own hazard analysis.</footer>'''

(ROOT / "poster.html").write_text(page, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=2)
    pg.goto((ROOT / "poster.html").as_uri())
    pg.screenshot(path=str(ROOT / "images" / "process_map.png"), full_page=True)
    b.close()
