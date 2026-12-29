# Puts the Week 17 issue on the site: issue page (with menu bar and link-preview tags), thumbs,
# issues.js entry, _redirects line, menu link, and data.js through the semifinals with the final as this week's game.
# Run after build17.py and render17.py (it screenshots ffl_wk17.html for the thumbs).
import json, os, re, asyncio
from playwright.async_api import async_playwright
from render17 import EXE
S = "../../site"
URL = "https://bullwinkles.kosiorek.com"
desc = "Rusty and Schwanz have played 28 times, and never for the belt until now."
html = open("ffl_wk17.html").read()
meta = f'''<meta property="og:type" content="article">
<meta property="og:site_name" content="Bullwinkle's Dance League">
<meta property="og:title" content="FFL Review · Week 17 · Title Fight">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}/review/2026/week-17">
<meta property="og:image" content="{URL}/thumbs/2026-wk17-og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="FFL Review Week 17 cover: Title Fight">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="FFL Review · Week 17 · Title Fight">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{URL}/thumbs/2026-wk17-og.jpg">
'''
bar_css = ('.sitebar{background:#05050a;border-bottom:1px solid #2a2f4a}.sitebar div{max-width:760px;margin:0 auto;padding:8px 18px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center}'
           '.sitebar a{color:#f3efe6;text-decoration:none;font:700 13px/1.6 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-right:14px}.sitebar a:last-child{margin-right:0}.sitebar a:hover{color:#f2c230}.sitebar b{color:#f2c230;font:700 13px/1.6 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-right:14px}'
           '@media print{.sitebar{display:none}}')
bar = ('<nav class="sitebar"><div><span><b>BDL</b></span><span><a href="/index.html">Home</a><a href="/review.html">FFL Review</a>'
       '<a href="/records.html">Records</a><a href="/owners.html">Owners</a><a href="/rules.html">Rules</a></span></div></nav>')
page = html.replace('<meta name="theme-color"', meta + '<meta name="theme-color"', 1).replace('</style>', bar_css + '</style>', 1).replace('<body>', '<body>' + bar, 1)
page = page.replace('<meta name="robots" content="noindex,nofollow">', '<meta name="robots" content="noindex,nofollow">\n<link rel="icon" href="/assets/favicon.svg">', 1) if os.path.exists(S + '/assets/favicon.svg') else page
# logos repeat many times on the page, so the site copy links image files instead of embedding each one
# img/ is git-ignored, so commit these with: git add -f site/issues/img/wk17
import base64, shutil
os.makedirs(S + "/issues/img/wk17", exist_ok=True)
for f in sorted(os.listdir("logos17")):
    uri = "data:image/png;base64," + base64.b64encode(open("logos17/" + f, "rb").read()).decode()
    if uri in page:
        page = page.replace(uri, "/issues/img/wk17/" + f); shutil.copy("logos17/" + f, S + "/issues/img/wk17/" + f)
open(S + "/issues/2026-wk17.html", "w").write(page)

async def shots():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE)
        pg = await b.new_page(viewport={"width": 760, "height": 984}, device_scale_factor=1)
        await pg.goto("file://" + os.path.abspath("ffl_wk17.html")); await pg.wait_for_timeout(600)
        await pg.screenshot(path="/tmp/wk17_cover.png")
        og = await b.new_page(viewport={"width": 1200, "height": 630})
        await og.goto("file://" + os.path.abspath("ffl_wk17.html")); await og.wait_for_timeout(600)
        await og.screenshot(path="/tmp/wk17_og.png")
        await b.close()
asyncio.run(shots())
from PIL import Image
Image.open("/tmp/wk17_cover.png").convert("RGB").resize((340, 440), Image.LANCZOS).save(S + "/thumbs/2026-wk17-1.jpg", quality=85)
Image.open("/tmp/wk17_og.png").convert("RGB").save(S + "/thumbs/2026-wk17-og.jpg", quality=85)

# issues.js: Week 17 at the top of current
js = open(S + "/assets/issues.js").read()
if '"2026-wk17"' not in js:
    entry = ' {\n   "id": "2026-wk17",\n   "wk": 17,\n   "title": "Title Fight",\n   "web": "issues/2026-wk17.html",\n   "native": true,\n   "thumb": "thumbs/2026-wk17-1.jpg"\n  },\n  '
    js = js.replace('"current": [\n  ', '"current": [\n  ' + entry, 1)
    assert '"2026-wk17"' in js
    open(S + "/assets/issues.js", "w").write(js)

# _redirects: clean link, target without .html (Cloudflare Pages)
r = open(S + "/_redirects").read()
if "week-17" not in r:
    r = r.replace("/review/2026/week-16", "/review/2026/week-17  /issues/2026-wk17  200\n/review/2026/week-16", 1)
    open(S + "/_redirects", "w").write(r)

# menu: individual link to this week's issue
c = open(S + "/assets/common.js").read()
if "week-17" not in c:
    c = c.replace("['/review/2026/week-16','Week 16']", "['/review/2026/week-17','Week 17']", 1)
    assert "week-17" in c
    open(S + "/assets/common.js", "w").write(c)

# data.js: Semifinal results (playoff records only; s26 stays regular season) and the final as this week's game
import csv
s = open(S + "/assets/data.js").read()
D = json.loads(s[len("window.BDL="):].rstrip().rstrip(";"))
for r in csv.DictReader(open("../../shared/season2026/playoffs_2026.csv")):
    wk = int(r["week"])
    if wk != 16 or any(g[0] == 2026 and g[1] == wk and {g[3], g[5]} == {r["away"], r["home"]} for g in D["games"]): continue
    D["games"].append([2026, wk, r["round"], r["away"], float(r["away_pts"]), r["home"], float(r["home_pts"]), 0])
    for o in (r["away"], r["home"]): D["career"][o]["po"][0 if o == r["winner"] else 1] += 1
D["week11"] = [["Rusty", "Schwanz"]]
D["updated"] = "Through 2026 Week 16"
open(S + "/assets/data.js", "w").write("window.BDL=" + json.dumps(D, separators=(",", ":")) + ";\n")
