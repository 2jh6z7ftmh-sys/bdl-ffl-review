# FFL Review Week 15 "Fight Night" (playoffs, Minor Circuit). Run: python3 build15.py
import base64, html, csv, sys
A = "../../site/assets"
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
FONTS = [("Anton", "anton.woff2", 400, "normal"), ("BC", "barc-600.woff2", 600, "normal"), ("BC", "barc-700.woff2", 700, "normal"),
         ("BC", "barc-800.woff2", 800, "normal"), ("Barlow", "barlow-400.woff2", 400, "normal"), ("Barlow", "barlow-400i.woff2", 400, "italic"),
         ("Barlow", "barlow-600.woff2", 600, "normal"), ("Barlow", "barlow-700.woff2", 700, "normal"), ("PS2", "pressstart2p.woff2", 400, "normal")]
ff = "".join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(A+'/fonts/'+f)}) format('woff2');font-weight:{w};font-style:{s}}}" for n, f, w, s in FONTS)
OWN = ["Derek", "Tom", "Schwanz", "Giff", "Craig", "Frenches", "Ricer", "Chad", "Rusty", "Abeln"]
# Week 15 only: Derek's fight-night team logos (logos15/), supplied 12/15/26
LOGO = {o: f"data:image/png;base64,{b64('logos15/'+o.lower()+'.png')}" for o in OWN}

# ---- data (Week 14 finals from CBS; games_2026.csv is the source) ----
G = list(csv.DictReader(open("../../shared/season2026/games_2026.csv")))
W14 = {(r['away'], r['home']): (float(r['away_pts']), float(r['home_pts'])) for r in G if r['week'] == '14'}
def sc(a, h): return W14[(a, h)]
REC = {"Ricer": "10-4", "Derek": "9-5", "Rusty": "7-7", "Chad": "5-9", "Tom": "5-9",
       "Schwanz": "11-3", "Giff": "10-4", "Frenches": "7-7", "Craig": "5-9", "Abeln": "1-13"}
PF = {}
for r in G:
    PF[r['away']] = PF.get(r['away'], 0) + float(r['away_pts']); PF[r['home']] = PF.get(r['home'], 0) + float(r['home_pts'])
FIGHTER = {"Schwanz": "Mike Tyson", "Ricer": "Super Macho Man", "Giff": "Mr. Sandman", "Derek": "Great Tiger", "Frenches": "Don Flamenco",
           "Rusty": "King Hippo", "Chad": "Bald Bull", "Tom": "Piston Honda", "Craig": "Von Kaiser", "Abeln": "Glass Joe"}
NAME = {"Derek": "Ferries"}
def nm(o): return NAME.get(o, o)
tom, der = sc("Tom", "Derek"); sch, gif = sc("Schwanz", "Giff"); cra, fre = sc("Craig", "Frenches")
ric, cha = sc("Ricer", "Chad"); rus, abe = sc("Rusty", "Abeln")
f1 = lambda x: f"{x:.1f}"

WK14 = [
 ("Ferries", der, "Tom", tom, "Ferries", True,
  "Jaxon Smith-Njigba 43.1 with three touchdowns, Herbert 34.5. Tom started Jayden Daniels (14.6) and benched Sam Darnold, who spent the afternoon throwing those three touchdowns to the Ferries."),
 ("Giff", gif, "Schwanz", sch, "Giff", True,
  "Bryce Young 30.4, Tony Pollard 24.8. Schwanz's $30 keeper, Jahmyr Gibbs, sat on the bench with a zero, and the ten-game streak went with him."),
 ("Craig", cra, "Frenches", fre, "Frenches", False,
  "Amon-Ra St. Brown 25.2 and a lineup with no hole in it. The Frenches started D'Andre Swift for nothing and the Bills defense for minus four, with Jared Goff's 25.8 on the bench."),
 ("Ricer", ric, "Chad", cha, "Ricer", True,
  "Chris Olave 27.6, Matthew Golden 25.4. Ricer also left Chase Brown (21.0) and Ladd McConkey (18.0) on his bench, out of habit. Jameson Williams gave Chad 31.5."),
 ("Rusty", rus, "Abeln", abe, "Rusty", True,
  "Chuba Hubbard 39.5, Jordan Love 29.2. Josh Allen put up 35.1 for Abeln, which used to be enough."),
]

FIGHTS = [
 dict(circuit="Minor Circuit · Bout 1", side="On the Left", away="Frenches", home="Giff", seeds=("3", "2"),
  series="Giff leads 21-17 since 2009 · 2-0 in the playoffs",
  body=[f"Giff went 10-4 while scoring {PF['Giff']:,.1f} points, the fewest of anyone still in the bracket, and he got there by going 5-1 in games decided by fewer than ten. It is not much to look at, and it has put a lot of people to sleep.",
        f"The Frenches scored {f1(PF['Frenches']-PF['Giff'])} more points and finished three games worse, then clinched with a {f1(fre)} on Sunday against Craig, which is the long way into the ring. They split this year: the Frenches won Week 6, 121.7 to 77.9, and Giff took Week 11, 119.3 to 96.7.",
        "Giff has the two meetings that mattered, semifinals in 2019 (98-91) and 2020 (106-79). The Frenches have won three of the last five, and they come in as the lowest seed left on the card, with somebody's phone number in their pocket."],
  doc="Doc says the quiet ones hit harder than they look, and Giff has been quiet since September.",
  pick="Frenches, by a little more than Giff usually loses by."),
 dict(circuit="Minor Circuit · Bout 2", side="On the Right", away="Rusty", home="Derek", seeds=("3", "2"),
  series="Rusty leads 43-34 since 1991 · Ferries 4-2 in the playoffs",
  body=[f"Rusty scored {PF['Rusty']:,.1f} points, the most in the league, collected the $300 for it and still went 7-7, which takes a special kind of build. He is big, he is hard to knock down, and he spent most of the fall leaving his belly open in close games.",
        f"The Ferries went 9-5 on {PF['Derek']:,.1f} points, finished second On the Right and closed with {f1(der)} on Sunday. Rusty has won the regular-season series in every decade since 1991, but the Ferries have won four of the last five, including Week 11 this year, 134.6 to 126.7.",
        "In the playoffs it isn't close. The Ferries are 4-2 against him, and the 2018 meeting ended 107 to 29, which is still the lowest score anyone has put up in this league since 2011."],
  doc="Doc says find the soft spot and keep hitting it. The Ferries have the map.",
  pick="Ferries. Six titles don't happen by accident."),
]

BYES = [
 ("Schwanz", "11-3 · top seed · On the Left",
  f"Schwanz had the best record, ten straight wins and the top of the card until Giff caught him on Sunday. He also lost Tucker Kraft, who is expected to miss the rest of the season with a torn MCL, so he spends his week off looking for a tight end. Whoever comes out of Giff and the Frenches has to go through him."),
 ("Ricer", "10-4 · On the Right",
  f"Ricer won the Right and posted {f1(ric)} on Sunday with 39 points on his bench, which is how he flexes. He gets the winner of the Ferries and Rusty."),
]

OUT = [
 ("Chad", "5-9", "The defending champion came out charging with 168.3 in Week 4 and spent most of the rest of the year getting up off the mat. Doc has a chocolate bar for him and suggests he skip it."),
 ("Tom", "5-9", "Tom gave up 1,819.7 points, the most in the league, and kept firing at the same steady pace the whole way. Steady was never the problem; everybody he fought seemed to be having their best night."),
 ("Craig", "5-9", "Craig opened with 166.2, then went 1-9 before winning his last three, the last of them knocking the Frenches around on Sunday. Von Kaiser always did look better once class was dismissed. Menasha High just won T-Mobile's million-dollar contest to rebuild Calder Stadium, and the new ticket office should be named after Sandy."),
 ("Abeln", "1-13", "Twelve straight losses, a new league record, one past Giff (2014-15) and Chad (2018-19). Abeln opens the undercard, as he did all season, and gets the first chocolate bar."),
]

TAB = [(1, "Craig", 166.2), (2, "Ferries", 164.0), (3, "Frenches", 158.2), (4, "Schwanz", 182.6), (5, "Ricer", 156.9), (6, "Schwanz", 141.5), (7, "Ferries", 141.7),
       (8, "Frenches", 133.6), (9, "Ricer", 157.8), (10, "Rusty", 174.5), (11, "Schwanz", 153.5), (12, "Tom", 149.5), (13, "Frenches", 152.4), (14, "Rusty", rus)]
PTS = sorted(((nm(o), v) for o, v in PF.items()), key=lambda x: -x[1])

def logo(o): return f'<img src="{LOGO[o]}" alt="">'
def fight(f):
    a, h = f['away'], f['home']
    body = "".join(f"<p>{x}</p>" for x in f['body'])
    return f'''<article class="bout">
<div class="ring"><span class="circ">{f['circuit']}</span><span class="side">{f['side']}</span></div>
<div class="card"><div class="t">{logo(a)}<b>{nm(a)}</b><em>{FIGHTER[a]}</em><i>No. {f['seeds'][0]} · {REC[a]}</i></div><div class="vs">VS</div>
<div class="t">{logo(h)}<b>{nm(h)}</b><em>{FIGHTER[h]}</em><i>No. {f['seeds'][1]} · {REC[h]}</i></div></div>
<div class="meta">{f['series']}</div>
{body}
<p class="doc"><span>Corner</span>{f['doc']}</p>
<div class="pick"><span>Our pick</span>{f['pick']}</div>
</article>'''

css = ff + '''
:root{--ink:#0d0d12;--paper:#f3efe6;--red:#c5050c;--gold:#f2c230;--green:#1f9d55;--mute:#6b6670;--rule:#d8d0c2;--navy:#121a3a}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.55 Barlow,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:0 18px 40px}
header.mq{background:linear-gradient(180deg,#05050a 0,var(--navy) 100%);color:#fff;text-align:center;padding:24px 14px 22px;border-bottom:8px solid var(--red)}
.ropes{height:14px;max-width:640px;margin:0 auto 14px;background:linear-gradient(var(--red),var(--red)) 0 1px/100% 3px no-repeat,linear-gradient(#fff,#fff) 0 6px/100% 3px no-repeat,linear-gradient(var(--red),var(--red)) 0 11px/100% 3px no-repeat}
.ropes.b{margin:16px auto 0}
.kick{font:400 11px/1.4 PS2,monospace;letter-spacing:.08em;color:var(--gold)}
h1{font:400 clamp(58px,15vw,112px)/.9 Anton,sans-serif;letter-spacing:.04em;margin:12px 0 6px;text-transform:uppercase}
.sub{font:700 15px/1.3 BC,sans-serif;letter-spacing:.16em;text-transform:uppercase;opacity:.92}
.chips{display:flex;flex-wrap:wrap;justify-content:center;margin-top:16px}
.chips span{background:#fff;color:var(--ink);font:400 15px/1 Anton,sans-serif;letter-spacing:.06em;padding:6px 9px;text-transform:uppercase;margin:3px}
.chips span.bye{background:var(--gold)}
section{margin-top:38px}
.sh{display:flex;align-items:baseline;border-bottom:3px solid var(--ink);padding-bottom:6px;margin-bottom:14px}
.sh .tab{background:var(--red);color:#fff;font:400 10px/1 PS2,monospace;letter-spacing:.04em;padding:7px 9px;margin-right:10px;transform:skew(-8deg)}
.sh h2{font:400 30px/1 Anton,sans-serif;text-transform:uppercase;letter-spacing:.03em;margin:0}
table{width:100%;border-collapse:collapse;font-size:15px}
td,th{padding:7px 6px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}
th{font:700 12px/1 BC,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.res td:first-child{white-space:nowrap}.bx{font-size:14.5px;color:#34313a}
.rc{display:inline-block;font:700 11px/1 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:3px 6px;margin-left:4px}.rc.hit{background:#d9efe2;color:#0b6f3a}.rc.miss{background:#f6dada;color:#8a0a10}
.two{display:grid;grid-template-columns:1fr 1fr;grid-column-gap:22px}
.two h3,.h3{font:800 17px/1 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:var(--red)}
.seed{display:inline-block;width:22px;height:22px;line-height:22px;text-align:center;background:var(--ink);color:#fff;font:700 12px/22px BC,sans-serif;margin-right:6px}
.seed.x{background:transparent;color:var(--mute);border:1px solid var(--rule)}
.bracket{display:grid;grid-template-columns:1fr 1fr 1fr;grid-column-gap:12px;align-items:center;background:var(--navy);color:#fff;padding:16px 14px;border-bottom:6px solid var(--red)}
.bracket .col h4{font:400 9px/1.4 PS2,monospace;color:var(--gold);margin:0 0 10px;text-align:center}
.bracket .m{background:#fff;color:var(--ink);margin:0 0 10px;border-left:5px solid var(--red)}
.bracket .m div{padding:5px 8px;font:700 15px/1.2 BC,sans-serif;text-transform:uppercase;letter-spacing:.04em;border-bottom:1px solid var(--rule)}
.bracket .m div:last-child{border-bottom:0}
.bracket .m small{font:600 12px/1 Barlow,sans-serif;color:var(--mute);text-transform:none;letter-spacing:0;margin-left:4px}
.bracket .m.tbd div{color:var(--mute)}
.bracket .belt{text-align:center;font:400 30px/1 Anton,sans-serif;color:var(--gold);text-transform:uppercase}
.bracket .belt small{display:block;font:600 12px/1.3 BC,sans-serif;letter-spacing:.14em;color:#cfd3e6;margin-top:6px}
.bout{background:#fff;border:1px solid var(--rule);border-top:6px solid var(--red);padding:16px 18px 18px;margin:0 0 24px}
.ring{display:flex;justify-content:space-between;align-items:center;background:var(--ink);margin:-16px -18px 14px;padding:10px 14px}
.circ{font:400 10px/1.4 PS2,monospace;color:var(--gold)}.side{font:700 13px/1 BC,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#fff}
.card{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;text-align:center;grid-column-gap:10px}
.card img{width:120px;height:101px;object-fit:cover;border:3px solid var(--ink);background:#fff;image-rendering:pixelated}
.card b{display:block;font:800 25px/1.05 BC,sans-serif;text-transform:uppercase;margin-top:4px}
.card em{display:block;font:italic 600 14px/1.2 Barlow,sans-serif;color:var(--red)}
.card i{font:600 13px/1 BC,sans-serif;color:var(--mute);font-style:normal;letter-spacing:.08em}
.vs{font:400 26px/1 Anton,sans-serif;color:var(--red)}
.meta{text-align:center;font:700 14px/1.3 BC,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--ink);margin:12px 0 6px;padding:6px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.doc{font:italic 400 16.5px/1.45 Barlow,sans-serif;border-left:4px solid var(--green);padding-left:12px}
.doc span{display:block;font:400 9px/1.4 PS2,monospace;font-style:normal;color:var(--green);margin-bottom:4px}
.pick{display:flex;align-items:center;border:2px solid var(--ink);padding:10px 12px;margin-top:12px;background:#fbf8f1;font-weight:600}
.pick span{font:400 9px/1.4 PS2,monospace;color:var(--red);margin-right:12px;white-space:nowrap}
.byes{display:grid;grid-template-columns:1fr 1fr;grid-column-gap:18px}.bye{display:grid;grid-template-columns:48px 1fr;grid-column-gap:14px;align-items:start;padding:12px 0;border-bottom:1px solid var(--rule)}
.bye img{width:48px;height:48px;object-fit:cover;image-rendering:pixelated;border:1px solid var(--rule);background:#fff}
.bye b{font:800 21px/1 BC,sans-serif;text-transform:uppercase}.bye em{font:italic 600 14px/1 Barlow,sans-serif;color:var(--red);margin-left:8px}
.bye .s{font:600 12px/1 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);margin:4px 0 6px}
.bye p{margin:0;font-size:15.5px}
.ko{display:grid;grid-template-columns:1fr 1fr;grid-column-gap:16px}
.ko>div{border-top:3px solid var(--ink);padding:8px 0 12px;display:grid;grid-template-columns:56px 1fr;grid-column-gap:10px;align-items:start}.ko img{width:56px;height:47px;object-fit:cover;border:2px solid var(--ink);margin-top:2px;image-rendering:pixelated}
.ko b{font:800 19px/1 BC,sans-serif;text-transform:uppercase}.ko em{font:italic 600 13.5px/1 Barlow,sans-serif;color:var(--red);margin-left:6px}
.ko .s{font:600 12px/1 BC,sans-serif;letter-spacing:.12em;color:var(--mute);margin:3px 0 4px}
.ko p{margin:0;font-size:15.5px}
.tick{display:grid;grid-template-columns:repeat(7,1fr);grid-gap:6px}
.tick>div{border:1px solid var(--rule);background:#fff;text-align:center;padding:7px 2px;border-top:3px solid var(--gold)}
.tick .w{font:700 11px/1 BC,sans-serif;letter-spacing:.12em;color:var(--mute)}
.tick .o{font:700 14px/1.2 Barlow,sans-serif;margin:3px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tick .p{font:600 12px/1 Barlow,sans-serif;color:var(--mute)}
.race{display:grid;grid-template-columns:92px 1fr 70px;grid-column-gap:8px;align-items:center;margin:4px 0;font-size:15px}
.race .bar{height:13px;background:#e9e2d4}.race .bar i{display:block;height:100%;background:var(--navy)}
.race.top .bar i{background:var(--red)}
.race b{font:700 15px/1 BC,sans-serif;text-align:right}
footer{background:var(--ink);color:#d8d3c8;text-align:center;padding:24px 16px;margin-top:40px;font:600 13px/1.5 BC,sans-serif;letter-spacing:.14em;text-transform:uppercase;border-top:8px solid var(--red)}
footer .big{font:400 26px/1 Anton,sans-serif;color:var(--gold);letter-spacing:.06em;margin-bottom:8px}
@media(max-width:600px){.two,.ko,.byes{grid-template-columns:1fr}.tick{grid-template-columns:repeat(4,1fr)}.card b{font-size:19px}.card img{width:96px;height:81px}
.bout{padding:14px 13px}.ring{margin:-14px -13px 14px}.bracket{grid-template-columns:1fr;}.bracket .belt{margin:6px 0 4px}}
@media print{body{font-size:15.5px}section{margin-top:22px}.sh{break-after:avoid}section.pb{break-before:page}.race{margin:1px 0}.ko p{font-size:14.5px}.ko>div{padding:6px 0 8px}footer{margin-top:16px;padding:12px}footer .big{font-size:20px;margin-bottom:4px}.tick>div{padding:5px 2px}.bout,.bye,.ko>div,.bracket,tr{break-inside:avoid}}
'''

res = "".join(f'<tr><td><b>{w}</b> {f1(ws)}<br>{l} {f1(ls)}</td><td>{pk} <span class="rc {"hit" if h else "miss"}">{"hit" if h else "miss"}</span></td><td class="bx">{note}</td></tr>' for w, ws, l, ls, pk, h, note in WK14)
def stand(rows):
    return "".join(f'<tr><td><span class="seed{" x" if not s else ""}">{s or "–"}</span>{nm(o)}</td><td class="n">{REC[o]}</td><td class="n">{PF[o]:,.1f}</td><td>{note}</td></tr>' for s, o, note in rows)
R = [("1", "Ricer", "Bye"), ("2", "Derek", "Hosts Rusty"), ("3", "Rusty", "At the Ferries"), ("", "Chad", "Out"), ("", "Tom", "Out")]
L = [("1", "Schwanz", "Bye"), ("2", "Giff", "Hosts the Frenches"), ("3", "Frenches", "At Giff"), ("", "Craig", "Out"), ("", "Abeln", "Out")]
tick = "".join(f'<div><div class="w">WK {w}</div><div class="o">{o}</div><div class="p">{f1(p)}</div></div>' for w, o, p in TAB)
cnt = {}
for _, o, _ in TAB: cnt[o] = cnt.get(o, 0) + 1
mx = PTS[0][1]
race = "".join(f'<div class="race{" top" if i == 0 else ""}"><span>{o}</span><div class="bar"><i style="width:{v/mx*100:.1f}%"></i></div><b>{v:,.1f}</b></div>' for i, (o, v) in enumerate(PTS))
byes = "".join(f'<div class="bye">{logo(o)}<div><b>{nm(o)}</b><em>{FIGHTER[o]}</em><div class="s">{s}</div><p>{t}</p></div></div>' for o, s, t in BYES)
ko = "".join(f'<div>{logo(o)}<div><b>{nm(o)}</b><em>{FIGHTER[o]}</em><div class="s">{r}</div><p>{t}</p></div></div>' for o, r, t in OUT)

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Fight Night · FFL Review Week 15 · Bullwinkle's Dance League</title>
<meta name="claude:search" content="A fantasy football league newsletter issue for the first week of the playoffs, styled like a boxing fight night. It recaps the final regular-season week, shows final standings and a three-round bracket, previews two first-round matchups with series history and picks, and closes with the season's prize money.">
<meta name="theme-color" content="#121a3a"><style>{css}</style></head><body>
<header class="mq"><div class="ropes"></div><div class="kick">FFL REVIEW · WEEK 15 · MINOR CIRCUIT</div><h1>Fight Night</h1>
<div class="sub">The playoffs · Bullwinkle's Dance League</div>
<div class="chips"><span>Frenches at Giff</span><span>Rusty at Ferries</span><span class="bye">Schwanz · bye</span><span class="bye">Ricer · bye</span></div><div class="ropes b"></div></header>
<div class="wrap">

<section><div class="sh"><span class="tab">WK 14</span><h2>The Weigh-In</h2></div>
<p>Giff ended Schwanz's ten-game win streak on Sunday, {f1(gif)} to {f1(sch)}, and the regular season ended with it. Schwanz keeps the Left and the top seed anyway, and Ricer took the Right after putting up {f1(ric)} on Chad.</p>
<p>Rusty beat Abeln {f1(rus)} to {f1(abe)} to take the last spot On the Right, the week's $20 and the $300 for the season's most points, which is a lot to carry for a 7-7 team. Abeln's loss was his twelfth straight, a new league record.</p>
<p>The Ferries handled Tom, {f1(der)} to {f1(tom)}, and Craig beat the Frenches {f1(cra)} to {f1(fre)}, which cost our picks a clean week. The undercard is over.</p>
<table class="res"><tr><th>Final</th><th>Our pick</th><th>How it went</th></tr>{res}</table>
<p>The picks went 4 for 5 for the second week running. The miss was the Frenches, who picked a strange week to start a zero at running back.</p>
</section>

<section><div class="sh"><span class="tab">FINAL</span><h2>The Rankings</h2></div>
<div class="two"><div><h3>On the Right</h3><table><tr><th>Team</th><th class="n">W-L</th><th class="n">Pts</th><th></th></tr>{stand(R)}</table></div>
<div><h3>On the Left</h3><table><tr><th>Team</th><th class="n">W-L</th><th class="n">Pts</th><th></th></tr>{stand(L)}</table></div></div>
</section>

<section><div class="sh"><span class="tab">CARD</span><h2>The Fight Card</h2></div>
<div class="bracket">
<div class="col"><h4>MINOR · WK 15</h4>
<div class="m"><div>Giff <small>No. 2 Left</small></div><div>Frenches <small>No. 3 Left</small></div></div>
<div class="m"><div>Ferries <small>No. 2 Right</small></div><div>Rusty <small>No. 3 Right</small></div></div></div>
<div class="col"><h4>MAJOR · WK 16</h4>
<div class="m"><div>Schwanz <small>No. 1 Left</small></div><div class="tbd">Giff or Frenches</div></div>
<div class="m"><div>Ricer <small>No. 1 Right</small></div><div class="tbd">Ferries or Rusty</div></div></div>
<div class="col"><h4>WORLD · WK 17</h4><div class="belt">The Title<small>Dec 29 to Jan 4</small></div></div>
</div>
<p>Round 1 runs December 15 to 21. The division winners sit this one out and get the survivors in the semifinals, and the two that are left fight for the belt the week after Christmas.</p>
</section>

<section><div class="sh"><span class="tab">BYES</span><h2>Waiting in the Locker Room</h2></div><div class="byes">{byes}</div></section>

<section><div class="sh"><span class="tab">ROUND 1</span><h2>Ringside</h2></div>
{"".join(fight(f) for f in FIGHTS)}</section>

<section class="pb"><div class="sh"><span class="tab">K.O.</span><h2>Hit the Showers</h2></div><div class="ko">{ko}</div></section>

<section class="pb"><div class="sh"><span class="tab">PURSE</span><h2>The Purse</h2></div>
<p class="h3">The weekly $20, final</p>
<div class="tick">{tick}</div>
<p>Fourteen weeks, seven different winners. Schwanz and the Frenches took three each, the Ferries, Ricer and Rusty two each, and Craig and Tom one each. Giff, Chad and Abeln never got to the window.</p>
<p class="h3" style="margin-top:22px">The $300 for the season's most points</p>
{race}
<p>Rusty won it by {f1(PTS[0][1]-PTS[1][1])} over Schwanz, passing him on the last Sunday. The division titles go to Schwanz On the Left and Ricer On the Right.</p>
</section>

</div>
<footer><div class="big">Next: the Major Circuit</div>Two fights this week · two byes waiting · one belt<br>Bullwinkle's Dance League · FFL Review · Week 15</footer>
</body></html>'''
out = "ffl_wk15.html"
open(out, "w").write(doc); print(out, len(doc))
