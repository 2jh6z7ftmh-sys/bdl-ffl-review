# Puts the Week 15 issue on the site: issue page (with menu bar and link-preview tags), thumbs,
# issues.js entry, _redirects line, menu link, and data.js through Week 14 with Round 1 as this week's games.
# Run after build15.py and render15.py (it screenshots ffl_wk15.html for the thumbs).
import json, os, re, asyncio
from playwright.async_api import async_playwright
from render15 import EXE
S = "../../site"
URL = "https://bullwinkles.kosiorek.com"
desc = "Rusty takes the $300, Abeln sets a record nobody wants, and the playoffs open with Frenches at Giff and Rusty at the Ferries."
html = open("ffl_wk15.html").read()
meta = f'''<meta property="og:type" content="article">
<meta property="og:site_name" content="Bullwinkle's Dance League">
<meta property="og:title" content="FFL Review · Week 15 · Fight Night">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}/review/2026/week-15">
<meta property="og:image" content="{URL}/thumbs/2026-wk15-og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="FFL Review Week 15 cover: Fight Night">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="FFL Review · Week 15 · Fight Night">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{URL}/thumbs/2026-wk15-og.jpg">
'''
bar_css = ('.sitebar{background:#05050a;border-bottom:1px solid #2a2f4a}.sitebar div{max-width:760px;margin:0 auto;padding:8px 18px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center}'
           '.sitebar a{color:#f3efe6;text-decoration:none;font:700 13px/1.6 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-right:14px}.sitebar a:last-child{margin-right:0}.sitebar a:hover{color:#f2c230}.sitebar b{color:#f2c230;font:700 13px/1.6 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-right:14px}'
           '@media print{.sitebar{display:none}}')
bar = ('<nav class="sitebar"><div><span><b>BDL</b></span><span><a href="/index.html">Home</a><a href="/review.html">FFL Review</a>'
       '<a href="/records.html">Records</a><a href="/owners.html">Owners</a><a href="/rules.html">Rules</a></span></div></nav>')
page = html.replace('<meta name="theme-color"', meta + '<meta name="theme-color"', 1).replace('</style>', bar_css + '</style>', 1).replace('<body>', '<body>' + bar, 1)
page = page.replace('<meta name="robots" content="noindex,nofollow">', '<meta name="robots" content="noindex,nofollow">\n<link rel="icon" href="/assets/favicon.svg">', 1) if os.path.exists(S + '/assets/favicon.svg') else page
open(S + "/issues/2026-wk15.html", "w").write(page)

async def shots():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE)
        pg = await b.new_page(viewport={"width": 760, "height": 984}, device_scale_factor=1)
        await pg.goto("file://" + os.path.abspath("ffl_wk15.html")); await pg.wait_for_timeout(600)
        await pg.screenshot(path="/tmp/wk15_cover.png")
        og = await b.new_page(viewport={"width": 1200, "height": 630})
        await og.goto("file://" + os.path.abspath("ffl_wk15.html")); await og.wait_for_timeout(600)
        await og.screenshot(path="/tmp/wk15_og.png")
        await b.close()
asyncio.run(shots())
from PIL import Image
Image.open("/tmp/wk15_cover.png").convert("RGB").resize((340, 440), Image.LANCZOS).save(S + "/thumbs/2026-wk15-1.jpg", quality=85)
Image.open("/tmp/wk15_og.png").convert("RGB").save(S + "/thumbs/2026-wk15-og.jpg", quality=85)

# issues.js: Week 15 at the top of current
js = open(S + "/assets/issues.js").read()
if '"2026-wk15"' not in js:
    entry = ' {\n   "id": "2026-wk15",\n   "wk": 15,\n   "title": "Fight Night",\n   "web": "issues/2026-wk15.html",\n   "native": true,\n   "thumb": "thumbs/2026-wk15-1.jpg"\n  },\n  '
    js = js.replace('"current": [\n  ', '"current": [\n  ' + entry, 1)
    assert '"2026-wk15"' in js
    open(S + "/assets/issues.js", "w").write(js)

# _redirects: clean link, target without .html (Cloudflare Pages)
r = open(S + "/_redirects").read()
if "week-15" not in r:
    r = r.replace("/review/2026/week-14", "/review/2026/week-15  /issues/2026-wk15  200\n/review/2026/week-14", 1)
    open(S + "/_redirects", "w").write(r)

# menu: individual link to this week's issue
c = open(S + "/assets/common.js").read()
if "week-15" not in c:
    c = c.replace("['index.html','Home'],", "['index.html','Home'],['/review/2026/week-15','Week 15'],", 1)
    assert "week-15" in c
    open(S + "/assets/common.js", "w").write(c)

# data.js: Week 14 finals, 2026 standings, careers, and Round 1 as this week's games
s = open(S + "/assets/data.js").read()
D = json.loads(s[len("window.BDL="):].rstrip().rstrip(";"))
W14 = [("Tom", 118.3, "Derek", 133.0), ("Schwanz", 93.9, "Giff", 123.0), ("Craig", 130.8, "Frenches", 90.0), ("Ricer", 143.4, "Chad", 115.8), ("Rusty", 150.2, "Abeln", 117.9)]
if not any(g[0] == 2026 and g[1] == 14 for g in D["games"]):
    for a, sa, h, sh in W14:
        D["games"].append([2026, 14, "reg", a, sa, h, sh, 0])
        for o, x, y in ((a, sa, sh), (h, sh, sa)):
            D["career"][o]["reg"][0 if x > y else 1 if x < y else 2] += 1
RIGHT = D["right"]
s26 = {o: dict(W=0, L=0, T=0, PF=0, PA=0, dw=0, dl=0, res="") for o in D["cur"]}
for y, w, t, a, sa, b, sb, p in sorted(D["games"], key=lambda g: (g[0], g[1])):
    if y != 2026: continue
    for o, x, yy, opp in ((a, sa, sb, b), (b, sb, sa, a)):
        q = s26[o]; q["PF"] += x; q["PA"] += yy; res = "W" if x > yy else "L" if x < yy else "T"; q[res] += 1; q["res"] += res
        if (o in RIGHT) == (opp in RIGHT): q["dw"] += res == "W"; q["dl"] += res == "L"
for q in s26.values(): q["PF"] = round(q["PF"], 1); q["PA"] = round(q["PA"], 1)
D["s26"] = s26
for se in D["seasons"]:
    if se["y"] == 2026 and se["o"] in s26:
        x = s26[se["o"]]; se.update(W=x["W"], L=x["L"], T=x["T"], PF=x["PF"], PA=x["PA"])
D["week11"] = [["Frenches", "Giff"], ["Rusty", "Derek"]]
D["updated"] = "Through 2026 Week 14"
open(S + "/assets/data.js", "w").write("window.BDL=" + json.dumps(D, separators=(",", ":")) + ";\n")
print("site updated", {o: f"{v['W']}-{v['L']} {v['PF']}" for o, v in s26.items()})
