# FFL Review Week 16 "5 and 13" (playoffs, Major Circuit). Run: python3 build16.py
import base64, html, csv, sys
A = "../../site/assets"
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
FONTS = [("Anton", "anton.woff2", 400, "normal"), ("BC", "barc-600.woff2", 600, "normal"), ("BC", "barc-700.woff2", 700, "normal"),
         ("BC", "barc-800.woff2", 800, "normal"), ("Barlow", "barlow-400.woff2", 400, "normal"), ("Barlow", "barlow-400i.woff2", 400, "italic"),
         ("Barlow", "barlow-600.woff2", 600, "normal"), ("Barlow", "barlow-700.woff2", 700, "normal"), ("PS2", "pressstart2p.woff2", 400, "normal")]
ff = "".join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(A+'/fonts/'+f)}) format('woff2');font-weight:{w};font-style:{s}}}" for n, f, w, s in FONTS)
OWN = ["Derek", "Tom", "Schwanz", "Giff", "Craig", "Frenches", "Ricer", "Chad", "Rusty", "Abeln"]
# Derek's fight-night team logos, carried over from Week 15
LOGO = {o: f"data:image/png;base64,{b64('logos16/'+o.lower()+'.png')}" for o in OWN}


# ---- Round 1 (CBS). FINAL flips to True only once Monday night is in. ----
FINAL = True
SC = {"Rusty": 147.9, "Derek": 109.1, "Frenches": 146.1, "Giff": 145.5}   # CBS finals, read 12/21/26 after NE 23, KC 20
RICE = 2.7        # Rashee Rice final
REC = {"Ricer": "10-4", "Derek": "9-5", "Rusty": "7-7", "Schwanz": "11-3", "Giff": "10-4", "Frenches": "7-7"}
FIGHTER = {"Schwanz": "Mike Tyson", "Ricer": "Super Macho Man", "Giff": "Mr. Sandman", "Derek": "Great Tiger", "Frenches": "Don Flamenco", "Rusty": "King Hippo"}
def nm(o): return "Ferries" if o == "Derek" else o
f1 = lambda x: f"{x:.1f}"
assert SC["Rusty"] > SC["Derek"], "Right side is written for a Rusty win"
LEFT = "Frenches" if SC["Frenches"] > SC["Giff"] else "Giff"
LOSER = "Giff" if LEFT == "Frenches" else "Frenches"
gap = round(abs(SC["Frenches"] - SC["Giff"]), 1)
rgap = round(SC["Rusty"] - SC["Derek"], 1)

if LEFT == "Frenches":
    lead = f"The Frenches went the distance with Giff and took the decision, {f1(SC['Frenches'])} to {f1(SC['Giff'])}, after spending Monday night watching the Chiefs defense decide whether they had a season. One more sack and they didn't."
    note = f"Ja'Marr Chase 27.1, Brock Purdy 24.5. Giff started Breece Hall, his $24 keeper, for 5.9 and slept on Rhamondre Stevenson (16.4) and Travis Etienne (14.4)."
    bout = dict(seeds=("3", "1"), series="Schwanz leads 21-19 since 2009 · 3-1 in the playoffs",
      body=["The Frenches are in their eighteenth season and still looking for the first title. They have lost four semifinals since 2018, and the three times they did get through, they lost the final by 50, 52 and 34. Ricer did it all three times, and he is standing on the other side of the bracket again.",
            "Schwanz put up 130.2 on his week off, with 35.1 from Tetairoa McMillan and 32.2 from Jahmyr Gibbs. C.J. Stroud gave him 8.9 and Tyler Higbee gave him 1.4, so the search for a tight end has been called off on account of not finding one.",
            "They split this year. The Frenches won Week 3, 158.2 to 123.1, and Schwanz won Week 9, 133.9 to 133.7. The playoffs have been less delicate: Schwanz took the 2014 semifinal 94 to 41 and the 2018 semifinal 118 to 88."],
      doc="Doc says the first ninety seconds are the worst of it. The Frenches usually save the worst for the final.",
      pick="Schwanz. The Frenches are saving themselves for a fourth runner-up check.")
else:
    lead = f"Giff beat the Frenches {f1(SC['Giff'])} to {f1(SC['Frenches'])}, a gap of {f1(gap)}. The Frenches were done playing on Sunday and got to spend Monday night watching the Chiefs defense take it from them."
    note = (f"Bryce Young 32.5, DJ Moore 29.3. The Frenches' kicker, Brandon McManus, missed an extra point on Sunday. That is a three-point swing in this league, and they lost by {f1(gap)}." if gap < 3 else
            "Bryce Young 32.5, DJ Moore 29.3, and just enough from the Chiefs defense on Monday night. The Frenches got 27.1 from Ja'Marr Chase and a missed extra point from Brandon McManus.")
    bout = dict(seeds=("2", "1"), series="Schwanz leads 29-20 since 1996 · Giff 3-0 in the playoffs",
      body=["Schwanz has beaten Giff 29 times and not one of them was in the playoffs. Giff took the 1997 quarterfinal, the 2010 semifinal and the 2011 quarterfinal, and he was the one who ended the ten-game streak in Week 14, 123.0 to 93.9.",
            f"Giff has scored fewer points than anybody left and is now 6-1 in games decided by fewer than ten. He also lost the last two finals he reached, the second of them 92 to 90 to Tom, so there is a ceiling on this sort of thing.",
            "Schwanz put up 130.2 on his week off, with 35.1 from Tetairoa McMillan and 32.2 from Jahmyr Gibbs. C.J. Stroud gave him 8.9 and Tyler Higbee gave him 1.4, so the search for a tight end has been called off on account of not finding one."],
      doc="Doc says watch the eyes. With Giff it's hard to tell when he's awake, and that has worked out fine for him.",
      pick="Schwanz, who is due one of these after 29 years.")

WK15 = [("Rusty", SC["Rusty"], "Ferries", SC["Derek"], "Ferries", False,
         "Jordan Love 27.3, Chuba Hubbard 26.0, Kenneth Walker 24.8. The Ferries got 29.2 from Christian McCaffrey, knew exactly where Rusty's soft spot was, and swung at it with Dalton Kincaid (1.6) while Khalil Shakir (25.0) held the spit bucket."),
        (LEFT, SC[LEFT], LOSER, SC[LOSER], "Frenches", LEFT == "Frenches", note)]
hits = sum(r[5] for r in WK15)

FIGHTS = [
 dict(circuit="Major Circuit · Bout 1", side="On the Right", away="Rusty", home="Ricer", seeds=("3", "1"),
  series="Ricer leads 43-39-4 since 1991 · 8-6 in the playoffs",
  body=["This is their eleventh semifinal against each other, and seven of the first ten were decided by three points or fewer. Rusty has won four of them, in 2001, 2008, 2010 and 2019, and then lost the final all four times. The last time, he squeezed by Ricer 107 to 105 and lost to Giff by 47.",
        "Rusty had the most points in the league this year and went 0-3 in games decided by fewer than ten, which is hard to do by accident. He has lost fourteen semifinals. He would like you to know how good this team is.",
        "Ricer beat him twice this fall, 156.9 to 145.3 and 157.8 to 124.3, then warmed up for this with a 96.0 on his week off, the lowest score of the six teams in the playoffs. He has lost seven finals, more than anyone in the history of the league, and one of those was by a point with Tim Tebow starting.",
        "The Packers and Bears play on Christmas. Rusty has been starting Jordan Love and Rome Odunze, so he will have a Bear in his lineup that day and will not be bringing it up."],
  doc="Doc says a big man only goes down if you know where to hit him. Ricer has found it twice this year.",
  pick="Rusty, which gets him to the final and then to 1-7."),
 dict(circuit="Major Circuit · Bout 2", side="On the Left", away=LEFT, home="Schwanz", **bout),
]

FERRY = ("Derek", "9-5", f"The Ferries picked themselves, brought up being 4-2 against Rusty in the playoffs, and lost by {f1(rgap)}. Rashee Rice, the ten-dollar keeper, needed a big Monday night and finished with {f1(RICE)}. Rusty will be discussing this one until the draft, and probably during it. Schwanz is happy the Ferries won't be there.")
OUTL = {"Giff": ("Giff", "10-4", f"Ten wins, seventh in the league in points, and out by {f1(gap)}. He made a whole season out of winning games like this one, so it was thoughtful of him to share. He never won a weekly $20 either."),
        "Frenches": ("Frenches", "7-7", f"They scored {f1(SC['Frenches'])}, " + ("the most of anybody in the playoffs except the one team they were playing" if SC["Frenches"] > SC["Rusty"] else "enough to beat Ricer, Schwanz or the Ferries this week") + f", and lost by {f1(gap)}. " + "Eighteen seasons, no titles, and now a new way to do it. The Bills defense they benched had been the problem the week before, so at least the Frenches are fixing things one at a time.")}
OUT = [FERRY, OUTL[LOSER]]

SEATS = [("Chad", "Scored 75.2, 76.4, 74.7 and 75.1 in consecutive weeks from Week 10 to Week 13. Craig is the one they call The Metronome."),
         ("Tom", "Beat Ricer by 53.2 in Week 12 and gets to watch Ricer in the semifinals."),
         ("Abeln", "His one win was in Week 2, by 40.6."),
         ("Craig", "He was the one.")]

HOW = {"Rusty": "TKO", "Frenches": "Decision", "Giff": "Decision"}
# finals ledger: year, who, opponent, won
LED = [(1991,"Ricer","Ferries",0),(1994,"Rusty","Abeln",0),(1999,"Ricer","Giff",0),(2000,"Ricer","Giff",0),(2001,"Rusty","Marv",0),(2003,"Ricer","Woody",0),
       (2004,"Rusty","Woody",0),(2005,"Rusty","Woody",1),(2006,"Ricer","Abeln",1),(2008,"Rusty","Giff",0),(2010,"Rusty","Giff",0),(2011,"Ricer","Craig",0),
       (2013,"Ricer","Frenches",1),(2014,"Ricer","Schwanz",0),(2015,"Ricer","Abeln",0),(2016,"Ricer","Frenches",1),(2017,"Ricer","Frenches",1),(2019,"Rusty","Giff",0)]
assert len(LED) == 18 and sum(x[3] for x in LED) == 5
RESUME = {"Schwanz": ("4-5", "2-2", "2024"), "Ricer": ("11-6", "4-7", "2017"), "Rusty": ("7-14", "1-6", "2005"), "Frenches": ("3-5", "0-3", "Never"), "Giff": ("8-5", "5-3", "2019")}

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

css += '''
h1,.sh .tab{white-space:nowrap}
.led{break-inside:avoid}
.led{display:grid;grid-template-columns:repeat(6,1fr);grid-gap:6px;margin-bottom:14px}
.led>div{background:var(--ink);color:#fff;text-align:center;padding:9px 2px 8px;border-bottom:5px solid var(--red)}
.led>div.w{background:var(--gold);color:var(--ink);border-bottom-color:var(--ink)}
.led .y{font:400 10px/1 PS2,monospace;opacity:.8}.led .o{font:400 21px/1.1 Anton,sans-serif;text-transform:uppercase;letter-spacing:.03em;margin:7px 0 3px}
.led .p{font:600 12.5px/1.15 BC,sans-serif;letter-spacing:.04em}
td.c,th.c{text-align:center}
.seats td:first-child{font:800 17px/1.4 BC,sans-serif;text-transform:uppercase;width:80px}
.draft{background:var(--gold);text-align:center;font-weight:700;padding:8px}
@media(max-width:600px){header .kick{font-size:9px;letter-spacing:0}.led{grid-template-columns:repeat(3,1fr)}}
@media print{.led>div,.rd{break-inside:avoid}}
.cvs{display:grid;grid-template-columns:1fr 1fr;grid-column-gap:22px;max-width:640px;margin:18px auto 0}
.cv{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;grid-column-gap:8px}
.cv img{display:block;width:100%;aspect-ratio:120/101;object-fit:cover;image-rendering:pixelated;border:3px solid #fff}
.cv b{display:block;background:#fff;color:var(--ink);font:400 17px/1 Anton,sans-serif;letter-spacing:.05em;text-transform:uppercase;padding:5px 2px 6px}
.cv i{font:400 20px/1 Anton,sans-serif;color:var(--gold)}
.rds{display:grid;grid-template-columns:1fr 1fr;grid-column-gap:18px}
.rd{background:#fff;border:1px solid var(--rule);border-top:6px solid var(--red);padding:14px;display:grid;grid-template-columns:1fr auto 1fr;grid-column-gap:8px;align-content:start;text-align:center;margin-bottom:16px}
.face img{display:block;width:100%;aspect-ratio:120/101;object-fit:cover;image-rendering:pixelated;border:3px solid var(--ink)}
.face b{display:block;font:800 21px/1.05 BC,sans-serif;text-transform:uppercase;margin-top:6px}
.face em{display:block;font:italic 600 13px/1.2 Barlow,sans-serif;color:var(--red)}
.face strong{display:block;font:400 28px/1.1 Anton,sans-serif;margin-top:4px}
.lose img{filter:grayscale(1);opacity:.55}.lose strong{color:var(--mute)}
.ph{position:relative}.ph u{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-12deg);background:var(--red);color:#fff;font:400 13px/1 PS2,monospace;text-decoration:none;padding:6px 7px;white-space:nowrap}
.how{align-self:center;font:400 8px/1.3 PS2,monospace;color:var(--red)}
.rd p{grid-column:1/-1;text-align:left;font-size:15.5px;margin:12px 0 8px}.pk{grid-column:1/-1;text-align:left;font:700 14px/1.3 BC,sans-serif;letter-spacing:.06em}
.led img{display:block;width:62%;margin:7px auto 0;aspect-ratio:120/101;object-fit:cover;image-rendering:pixelated}
.led .l img{filter:grayscale(1);opacity:.6}
.mini{width:30px;height:25px;object-fit:cover;image-rendering:pixelated;vertical-align:middle;margin-right:7px;border:1px solid var(--ink)}
@media(max-width:600px){.rds{grid-template-columns:1fr}.cvs{grid-column-gap:14px}.cv{grid-column-gap:4px}.cv b{font-size:13px}.cv i{font-size:14px}.cv img{border-width:2px}}
'''
key = lambda n: "Derek" if n == "Ferries" else n
def mini(o): return f'<img class="mini" src="{LOGO[key(o)]}" alt="">'
def result(w, ws, l, ls, pk, h, n):
    W, L = key(w), key(l)
    return f'''<article class="rd"><div class="face win">{logo(W)}<b>{w}</b><em>{FIGHTER[W]}</em><strong>{f1(ws)}</strong></div>
<div class="how"><span>{HOW[w]}</span></div>
<div class="face lose"><div class="ph">{logo(L)}<u>{"K.O." if HOW[w] == "TKO" else "By " + f1(round(ws - ls, 1))}</u></div><b>{l}</b><em>{FIGHTER[L]}</em><strong>{f1(ls)}</strong></div>
<p>{n}</p><div class="pk">Our pick: {pk} <span class="rc {"hit" if h else "miss"}">{"hit" if h else "miss"}</span></div></article>'''
res = "".join(result(*x) for x in WK15)
cover = "".join(f'<div class="cv"><div>{logo(a)}<b>{a}</b></div><i>VS</i><div>{logo(h)}<b>{h}</b></div></div>' for a, h in (("Rusty", "Ricer"), (LEFT, "Schwanz")))
ko = "".join(f'<div>{logo(o)}<div><b>{nm(o)}</b><em>{FIGHTER[o]}</em><div class="s">{r}</div><p>{t}</p></div></div>' for o, r, t in OUT)
led = "".join(f'<div class="{"w" if w else "l"}"><div class="y">{y}</div>{logo(o)}<div class="o">{o}</div><div class="p">{"beat" if w else "lost to"} {p}</div></div>' for y, o, p, w in LED)
resume = "".join(f'<tr><td>{mini(o)}<b>{o}</b></td><td class="c">{RESUME[o][0]}</td><td class="c">{RESUME[o][1]}</td><td class="c">{RESUME[o][2]}</td></tr>' for o in ("Schwanz", LEFT, "Ricer", "Rusty"))
seats = "".join(f"<tr><td>{o}</td><td>{t}</td></tr>" for o, t in SEATS)
def slot(o, s, k=False): return f'<div{" style=opacity:.45" if k else ""}>{mini(o)}{nm(o)} <small>{s}</small></div>'
seedL = {"Giff": "No. 2 Left", "Frenches": "No. 3 Left"}
draft = "" if FINAL else '<div class="draft">DRAFT: Monday night not final</div>'
gradeline = "One for two." if hits == 1 else "Nothing for two. We'd like to thank the Ferries for their leadership."

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>5 and 13 · FFL Review Week 16 · Bullwinkle's Dance League</title>
<meta name="theme-color" content="#121a3a"><style>{css}</style></head><body>{draft}
<header class="mq"><div class="ropes"></div><div class="kick">FFL REVIEW · WEEK 16 · MAJOR CIRCUIT</div><h1>5 and 13</h1>
<div class="sub">The semifinals · Bullwinkle's Dance League</div>
<div class="cvs">{cover}</div><div class="ropes b"></div></header>
<div class="wrap">

<section><div class="sh"><span class="tab">WK 15</span><h2>Round 1</h2></div>
<p>Rusty beat the Ferries {f1(SC["Rusty"])} to {f1(SC["Derek"])}, and most of the league heard about it from Rusty before the ref got to ten. It is his first playoff win since 2019, so he may be out of practice, but it hasn't slowed him down.</p>
<p>{lead}</p>
<div class="rds">{res}</div>
<p>{gradeline}</p></section>

<section style="break-inside:avoid"><div class="sh"><span class="tab">5-13</span><h2>On the Right, in the Final</h2></div>
<div class="led">{led}</div>
<p>Five wins, and three of them were against the Frenches. Ricer or Rusty gets a nineteenth try after Monday.</p></section>

<section><div class="sh"><span class="tab">CARD</span><h2>The Fight Card</h2></div>
<div class="bracket">
<div class="col"><h4>MINOR · WK 15</h4>
<div class="m">{slot("Giff", f1(SC["Giff"]), LOSER == "Giff")}{slot("Frenches", f1(SC["Frenches"]), LOSER == "Frenches")}</div>
<div class="m">{slot("Derek", f1(SC["Derek"]), True)}{slot("Rusty", f1(SC["Rusty"]))}</div></div>
<div class="col"><h4>MAJOR · WK 16</h4>
<div class="m">{slot("Schwanz", "No. 1 Left")}{slot(LEFT, seedL[LEFT])}</div>
<div class="m">{slot("Ricer", "No. 1 Right")}{slot("Rusty", "No. 3 Right")}</div></div>
<div class="col"><h4>WORLD · WK 17</h4><div class="belt">$550<small>and $450 for second,<br>which Ricer can tell you about</small></div></div>
</div>
<table style="margin-top:14px"><tr><th>Still standing</th><th class="c">Semifinals</th><th class="c">Finals</th><th class="c">Last title</th></tr>{resume}</table></section>

<section class="pb"><div class="sh"><span class="tab">ROUND 2</span><h2>Ringside</h2></div>
{"".join(fight(f) for f in FIGHTS)}</section>

<section><div class="sh"><span class="tab">K.O.</span><h2>Hit the Showers</h2></div><div class="ko">{ko}</div></section>

<section><div class="sh"><span class="tab">ROW Z</span><h2>The Cheap Seats</h2></div><table class="seats">{seats}</table></section>

</div>
<footer><div class="big">Next: the World Circuit</div>Two fights this week · one belt<br>Bullwinkle's Dance League · FFL Review · Week 16</footer>
</body></html>'''
open("ffl_wk16.html", "w").write(doc); print("ffl_wk16.html", len(doc), "LEFT =", LEFT, "FINAL =", FINAL)
