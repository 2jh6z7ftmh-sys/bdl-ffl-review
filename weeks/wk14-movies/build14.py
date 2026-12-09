# FFL Review Week 14 "Now Showing" — draft builder. Week 13 slots marked PENDING until MNF finals.
import base64, os, html
A="../../../Website/assets"
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
FONTS={"Anton":("anton.woff2",400,"normal"),"BarC6":("barc-600.woff2",600,"normal"),"BarC":("barc-800.woff2",800,"normal"),"BarC7":("barc-700.woff2",700,"normal"),
       "Barlow":("barlow-400.woff2",400,"normal"),"BarlowI":("barlow-400i.woff2",400,"italic"),"Barlow6":("barlow-600.woff2",600,"normal"),"Barlow7":("barlow-700.woff2",700,"normal")}
fam={"Anton":"Anton","BarC6":"BC","BarC":"BC","BarC7":"BC","Barlow":"Barlow","BarlowI":"Barlow","Barlow6":"Barlow","Barlow7":"Barlow"}
ff="".join(f"@font-face{{font-family:{fam[k]};src:url(data:font/woff2;base64,{b64(A+'/fonts/'+f)}) format('woff2');font-weight:{w};font-style:{s}}}" for k,(f,w,s) in FONTS.items())
SWEEP="data:image/jpeg;base64,"+b64("sweep_web.jpg")
LOGO={o:f"data:image/jpeg;base64,{b64(A+'/logos/'+o.lower()+'.jpg')}" for o in ["Derek","Tom","Schwanz","Giff","Craig","Frenches","Ricer","Chad","Rusty","Abeln"]}
TEAM={"Derek":"Ferries","Tom":"Tomcats","Schwanz":"Night Putters","Giff":"Iguanas","Craig":"House of Pain","Frenches":"Legion of Doom","Ricer":"Loungers","Chad":"Chad","Rusty":"Junkyard Dog","Abeln":"Syndicate"}
REC12={"Ricer":"9-4","Derek":"8-5","Rusty":"6-7","Chad":"5-8","Tom":"5-8","Schwanz":"11-2","Giff":"9-4","Frenches":"7-6","Craig":"4-9","Abeln":"1-12"}
def P(t): return f'<span class="pend">PENDING · {t}</span>'

FEATURES=[
 dict(screen=1,film="Top Gun",away="Schwanz",home="Giff",tag="Feature presentation · On the Left",
  series="Schwanz leads 29-19",
  body=["Schwanz has spent most of the last thirty years flying inverted over Giff, 29-19 since 1996, but Giff has the two meetings that counted, the 2010 semifinal and the 2011 quarterfinal, and Iceman has a long memory for that sort of thing.",
        "Schwanz took Week 5 this year, 147.4 to 124.1, and his 182.84 against Giff in 2024 still sits on the high-score board, which is about as close to buzzing the tower as anyone in this league has come."],
  stake="Nothing in the standings moves, with Schwanz holding the Left and the bye and Giff second either way, so the only thing left in the danger zone is the streak. Ten straight puts Schwanz one win from sitting alone behind the league record of 16, and that record happens to belong to the guy across the field.",
  line="Ten straight is a lot of checks to write, and Giff has been holding the bank's paper since 2021.",
  pick="Giff, with apologies to Goose."),
 dict(screen=2,film="Groundhog Day",away="Rusty",home="Abeln",tag="On the Right vs On the Left",
  series="Abeln leads 25-14-2",
  body=["Abeln has one win this season and a 25-14-2 record against Rusty, the best mark he has against anyone in the league, which is the kind of thing Rusty keeps waking up to.",
        "The last three meetings went to Abeln, with Rusty putting up 79.64, 83.62 and 101.4, and every one of those Sundays started with the same song on the clock radio."],
  stake="A win puts Rusty in the playoffs, and the series suggests he'll have to live this day a few more times before he gets it right.",
  line="Rusty has been stuck on the same Sunday against Abeln since 2023.",
  pick="Rusty, on roughly the forty-second try."),
 dict(screen=3,film="Singles",away="Ricer",home="Chad",tag="On the Right",
  series="Ricer leads 35-31-2",
  body=["Ricer has the Right and the bye locked up, which leaves him a week of sitting around in flannel making lineup decisions that have never needed a reason.",
        "Chad has won three straight in the series, the last of them a 2025 semifinal on his way to the title, and the defending champion is now 5-8, which is about as Seattle as it gets: one big record, then a lot of nights at the coffee shop wondering what happened."],
  stake="Chad has to win this one and then sit by the phone waiting on everybody else.",
  line="Ricer is the guy in the band who stopped coming to practice once the record came out.",
  pick="Ricer, reluctantly."),
 dict(screen=4,film="The Blues Brothers",away="Craig",home="Frenches",tag="On the Left",
  series="Frenches lead 21-15-2",
  body=["The Frenches are locked into third on the Left and already have the band back together for next week, while Craig is out and has nothing on the line, which in this series has never stopped anybody from playing it like a mission.",
        "Two of their 38 meetings ended in ties, Craig won by 0.4 last year, and his 185.26 against them in the 2024 quarterfinal is still the highest playoff score the league has seen.",
        "The Frenches won Week 8, 133.6 to 90.4, and Craig has spent most of the season since playing behind the chicken wire."],
  stake="For the Frenches this is a dress rehearsal, and Craig would like to be the reason it runs long.",
  line="Two brothers on a mission nobody assigned them.",
  pick="Frenches."),
 dict(screen=5,film="Armageddon",away="Tom",home="Derek",tag="On the Right",
  series="Derek leads 37-34-3",
  body=["This series opened with the first title game in league history, in 1990, and Tom won it, though nobody kept the score, which is how Tom prefers to remember most of the years since.",
        "Since then the Ferries have built a 37-34-3 lead and dropped the highest score in league history on him, 200.32 in 2023, a rock roughly the size of Texas that Tom's crew has been drilling at ever since. Week 10 this year was 173.9 to 114.4, and the Ferries have won the last two.",
        "Tom's season ended Sunday at Rusty's, so this is a one-way trip: he goes up, tries to plant something under the Ferries, and stays behind."],
  stake="The Ferries are in and second on the Right no matter what, so the only thing riding on this one is Chad's season, which is a strange thing to leave with the Ferries.",
  line="Tom's crew gets paid to go in when nobody else wants the job, and he has done the Ferries for free before.",
  pick="Ferries, obviously."),
]

TAB=[(1,"Craig",166.2),(2,"Ferries",164.0),(3,"Frenches",158.2),(4,"Schwanz",182.6),(5,"Ricer",156.9),(6,"Schwanz",141.5),(7,"Ferries",141.7),(8,"Frenches",133.6),(9,"Ricer",157.8),(10,"Rusty",174.5),(11,"Schwanz",153.5),(12,"Tom",149.5),(13,"Frenches",152.4)]
PTS=[("Schwanz",1730.1),("Rusty",1726.1),("Frenches",1686.9),("Ferries",1643.3),("Ricer",1602.0),("Tom",1588.4),("Giff",1479.7),("Craig",1457.4),("Chad",1387.5),("Abeln",1283.1)]
WK13=[("Ferries","117.3","Chad","75.1","Ferries",1,"Charbonnet 26.5, McCaffrey 24.8. Dak and Jaxon Smith-Njigba combined for 15 on Monday night, which turned out to be plenty."),("Schwanz","129.3","Abeln","94.2","Schwanz",1,"Tate 31.7, Gibbs 23.5 on the $30 keeper. Ten straight one way, eleven straight the other."),("Rusty","120.2","Tom","108.6","Rusty",1,"Odunze 31.9, Jordan Love 25.7. Tom's quarterback, Jayden Daniels, scored 0.4. Rusty has won two in a row for the first time this season."),("Craig","118.9","Giff","111.0","Craig",1,"Christian Watson 21.3 and a kicker with 18. Giff started the Bears defense again and got 5.5. Spoiler duty, completed."),("Frenches","152.4","Ricer","112.4","Ricer",0,"Justin Jefferson 41.9, Purdy 29.3, Chase 29.2. Ricer's Chris Olave scored 1.9. One team was playing for something.")]

def feat(f):
  a,h=f['away'],f['home']
  body="".join(f"<p>{x}</p>" for x in f['body'])
  return f'''<article class="feat">
<div class="reel"><span class="scr">Screen {f['screen']} · Now showing</span><span class="film">{html.escape(f['film'])}</span></div>
<div class="bill"><div class="t"><img src="{LOGO[a]}" alt=""><b>{a}</b><i>{REC12[a]}</i></div><div class="at">at</div><div class="t"><img src="{LOGO[h]}" alt=""><b>{h}</b><i>{REC12[h]}</i></div></div>
<div class="meta">{f['tag']} · <strong>{f['series']}</strong></div>
{body}
<p class="stake">{f['stake']}</p>
<p class="line">{f['line']}</p>
<div class="stub"><span>Our pick</span>{f['pick']}</div>
</article>'''

css=ff+'''
:root{--ink:#16121a;--paper:#f6efe2;--velvet:#6d0f1c;--velvet2:#4a0912;--bulb:#f2b84b;--mute:#6b6260;--rule:#d9cdb8;--teal:#0b6f78}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.55 Barlow,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:0 18px 56px}
header.mq{background:radial-gradient(ellipse at 50% 0,#8a1424 0,var(--velvet) 45%,var(--velvet2) 100%);color:#fff;text-align:center;padding:26px 14px 22px;border-bottom:6px solid var(--bulb)}
.bulbs{height:10px;margin:0 auto 14px;max-width:620px;background:radial-gradient(circle,var(--bulb) 0 3px,transparent 4px) 0 0/18px 10px repeat-x;opacity:.95}
.bulbs.b{margin:14px auto 0}
.kick{font:700 13px/1 BC,sans-serif;letter-spacing:.32em;text-transform:uppercase;color:var(--bulb)}
h1{font:400 clamp(54px,14vw,104px)/.9 Anton,sans-serif;letter-spacing:.04em;margin:10px 0 6px;text-transform:uppercase;text-shadow:0 0 18px rgba(242,184,75,.35)}
.sub{font:600 15px/1.3 BC,sans-serif;letter-spacing:.16em;text-transform:uppercase;opacity:.9}
.letters{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:16px}
.letters span{background:#fff;color:var(--ink);font:400 15px/1 Anton,sans-serif;letter-spacing:.06em;padding:6px 8px;text-transform:uppercase}
section{margin-top:40px}
.sh{display:flex;align-items:baseline;gap:10px;border-bottom:3px solid var(--ink);padding-bottom:6px;margin-bottom:14px}
.sh .tab{background:var(--velvet);color:#fff;font:700 12px/1 BC,sans-serif;letter-spacing:.18em;text-transform:uppercase;padding:6px 10px}
.sh h2{font:400 30px/1 Anton,sans-serif;text-transform:uppercase;letter-spacing:.03em;margin:0}
.pend{display:inline-block;background:#fff3c4;border:1px dashed #b08400;color:#6b5200;font:700 12px/1.3 BC,sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:3px 7px}
table{width:100%;border-collapse:collapse;font-size:15px}
td,th{padding:7px 6px;border-bottom:1px solid var(--rule);text-align:left}
th{font:700 12px/1 BC,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
td.n{text-align:right;font-variant-numeric:tabular-nums}
.two{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.two h3{font:800 17px/1 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;color:var(--velvet)}
.feat{background:#fff;border:1px solid var(--rule);border-top:6px solid var(--velvet);padding:16px 18px 18px;margin:0 0 22px}
.reel{text-align:center;background:var(--ink);margin:-16px -18px 14px;padding:12px 10px 14px;border-bottom:4px solid var(--bulb)}
.scr{display:block;font:700 12px/1 BC,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--bulb);margin-bottom:8px}
.film{display:block;font:400 clamp(30px,8vw,44px)/1 Anton,sans-serif;text-transform:uppercase;letter-spacing:.04em;color:#fff;text-shadow:0 0 14px rgba(242,184,75,.45)}
.bill{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;text-align:center}
.bill .t img{width:56px;height:56px;object-fit:contain;border:1px solid var(--rule);background:#fff}
.bill b{display:block;font:800 24px/1.05 BC,sans-serif;text-transform:uppercase;margin-top:4px}
.bill i{font:600 14px/1 BC,sans-serif;color:var(--mute);font-style:normal;letter-spacing:.08em}
.at{font:400 18px/1 Anton,sans-serif;color:var(--bulb);text-transform:uppercase}
.meta{text-align:center;font:600 14px/1.3 BC,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin:10px 0 6px}
.meta strong{color:var(--ink)}
.line{font:italic 400 17px/1.45 Barlow,sans-serif;border-left:4px solid var(--bulb);padding-left:12px}
.stub{display:flex;gap:12px;align-items:center;border:2px dashed var(--velvet);padding:10px 12px;margin-top:12px;background:#fbf6ec}
.stub span{font:700 12px/1 BC,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--velvet)}
.tick{display:grid;grid-template-columns:repeat(6,1fr);gap:6px}
.tick>div{border:1px solid var(--rule);background:#fff;text-align:center;padding:7px 2px;border-top:3px solid var(--bulb)}
.tick>div.open{border:2px dashed var(--velvet);border-top-width:2px;background:transparent}
.tick .w{font:700 11px/1 BC,sans-serif;letter-spacing:.12em;color:var(--mute)}
.tick .o{font:700 14px/1.2 Barlow,sans-serif;margin:3px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tick .p{font:600 12px/1 Barlow,sans-serif;color:var(--mute)}
.race{display:grid;grid-template-columns:90px 1fr 64px;gap:8px;align-items:center;margin:4px 0}
.race .bar{height:14px;background:var(--rule)}.race .bar i{display:block;height:100%;background:var(--velvet)}
.race b{font:700 15px/1 BC,sans-serif;text-align:right}
.sweep{display:grid;grid-template-columns:200px 1fr;gap:18px;align-items:center;background:#fff;border:1px solid var(--rule);border-left:6px solid var(--bulb);padding:14px 16px;margin:18px 0}
.sweep img{width:100%;height:auto}
.sweep h3{font:400 24px/1 Anton,sans-serif;text-transform:uppercase;margin:0 0 8px;color:var(--velvet)}
.sweep .cap{font:600 12px/1 BC,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--mute);text-align:center;margin-top:4px}
@media(max-width:560px){.sweep{grid-template-columns:1fr}.sweep img{max-width:240px;margin:0 auto;display:block}}
.res td{vertical-align:top}.res td:first-child{white-space:nowrap}.bx{font-size:14px;color:#3b3437}
.rc{display:inline-block;font:700 11px/1 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:3px 6px;margin-left:4px}.rc.hit{background:#d9efe6;color:#0b6f4a}.rc.miss{background:#f6dada;color:#8a1424}
.stake{font-weight:600}
footer{background:var(--ink);color:#d8cfc0;text-align:center;padding:26px 16px;margin-top:48px;font:600 13px/1.5 BC,sans-serif;letter-spacing:.14em;text-transform:uppercase}
footer .big{font:400 26px/1 Anton,sans-serif;color:var(--bulb);letter-spacing:.06em;margin-bottom:8px}
@media(max-width:560px){.two{grid-template-columns:1fr}.tick{grid-template-columns:repeat(4,1fr)}.bill b{font-size:19px}.bill .t img{width:44px;height:44px}.feat{padding:14px 13px}.reel{margin:-14px -13px 14px}}
'''

prev="".join(f"<tr><td><b>{w}</b> {ws}<br>{l} {ls}</td><td>{pk} <span class=\"rc {'hit' if h else 'miss'}\">{'hit' if h else 'miss'}</span></td><td class=\"bx\">{note}</td></tr>" for w,ws,l,ls,pk,h,note in WK13)
tick="".join(f'<div><div class="w">WK {w}</div><div class="o">{o}</div><div class="p">{p}</div></div>' for w,o,p in TAB)+'<div class="open"><div class="w">WK 14</div><div class="o">Last one</div><div class="p">$20</div></div>'
mx=PTS[0][1]
race="".join(f'<div class="race"><span>{o}</span><div class="bar"><i style="width:{v/mx*100:.1f}%"></i></div><b>{v:,.1f}</b></div>' for o,v in PTS[:4])

doc=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Now Showing · FFL Review Week 14 · Bullwinkle's Dance League (DRAFT)</title>
<meta name="theme-color" content="#6d0f1c"><style>{css}</style></head><body>
<header class="mq"><div class="bulbs"></div><div class="kick">FFL Review · Week 14 · Season 37</div><h1>Now Showing</h1>
<div class="sub">Five screens · one week left · Bullwinkle's Dance League</div>
<div class="letters"><span>Schwanz at Giff</span><span>Rusty at Abeln</span><span>Ricer at Chad</span><span>Craig at Frenches</span><span>Tom at Derek</span></div><div class="bulbs b"></div></header>
<div class="wrap">

<section><div class="sh"><span class="tab">Week 13</span><h2>The Reviews Are In</h2></div>
<p>Schwanz won his tenth straight and clinched the Left along with the bye. Abeln lost his eleventh straight, which ties the longest losing streak in league history. Two streaks, both still going. No surprise there.</p>\n<p>On the Right, the Ferries dropped Chad, locked up a playoff spot and got a free ride next year. Rusty beat Tom, which puts him in control of the last spot and knocks Tom out.</p>\n<p>The Frenches scored 152.4, the week's high.</p>
<table class="res"><tr><th>Final</th><th>Our pick</th><th>Box score</th></tr>{prev}</table>
<p>Last week's picks went 4 for 5. The miss was Ricer over the Frenches, which looked fine until Justin Jefferson got involved.</p>

</section>

<section><div class="sh"><span class="tab">The playoffs</span><h2>Coming Attractions</h2></div>
<div class="two"><div><h3>On the Right</h3><table>
<tr><td>Ricer</td><td>9-4</td><td>The Right and the bye</td></tr>
<tr><td>Ferries</td><td>8-5</td><td>In · second</td></tr>
<tr><td>Rusty</td><td>6-7</td><td>In with a win</td></tr>
<tr><td>Chad</td><td>5-8</td><td>Needs three things</td></tr>
<tr><td>Tom</td><td>5-8</td><td>Out</td></tr></table></div>
<div><h3>On the Left</h3><table>
<tr><td>Schwanz</td><td>11-2</td><td>The Left and the bye</td></tr>
<tr><td>Giff</td><td>9-4</td><td>In · second</td></tr>
<tr><td>Frenches</td><td>7-6</td><td>In · third</td></tr>
<tr><td>Craig</td><td>4-9</td><td>Out</td></tr>
<tr><td>Abeln</td><td>1-12</td><td>Out</td></tr></table></div></div>
<p>Five of the six spots are set, and so are both byes. Rusty is in with a win at Abeln. If he loses, Chad gets the last spot only by beating Ricer while the Ferries beat Tom (duh). Any other mix and Rusty is in anyway.</p>\n<p>Week 15: Giff against the Frenches On the Left, and the Ferries against Rusty or Chad On the Right.</p></section>

<section><div class="sh"><span class="tab">The weekly $20</span><h2>Box Office</h2></div>
<p>The Frenches took Week 13 with 152.4. Thirteen weeks, seven different winners. Schwanz and the Frenches have three tickets each, the Ferries and Ricer two, and Craig, Rusty and Tom one. Giff, Chad and Abeln are still in line, with one week left to get to the window.</p>
<div class="tick">{tick}</div>
<h3 style="font:800 17px/1 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin:22px 0 8px;color:var(--velvet)">The $300 for the season's most points</h3>
{race}
<p>Schwanz passed Rusty on Sunday and leads by 4.0 with one week to go. Schwanz plays Giff. Rusty plays Abeln, which is not ideal. The Frenches are 43.2 back and would need a very big week and two very small ones.</p></section>

<section><div class="sh"><span class="tab">Week 14</span><h2>The Features</h2></div>
{''.join(feat(f) for f in FEATURES)}</section>

</div>
<footer><div class="big">Coming Soon</div>Three rounds · one title · Weeks 15 to 17<br>Bullwinkle's Dance League · FFL Review · Week 14</footer>
</body></html>'''
out="FFL Review 2026 Wk14 - Now Showing (DRAFT).html"
open(out,"w").write(doc); print(out, len(doc))
