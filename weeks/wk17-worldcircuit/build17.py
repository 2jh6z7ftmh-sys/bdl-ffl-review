# FFL Review Week 17 "Title Fight" (the final, World Circuit). Run: python3 build17.py
import base64, html
A = "../../site/assets"
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
FONTS = [("Anton", "anton.woff2", 400, "normal"), ("BC", "barc-600.woff2", 600, "normal"), ("BC", "barc-700.woff2", 700, "normal"),
         ("BC", "barc-800.woff2", 800, "normal"), ("Barlow", "barlow-400.woff2", 400, "normal"), ("Barlow", "barlow-400i.woff2", 400, "italic"),
         ("Barlow", "barlow-600.woff2", 600, "normal"), ("Barlow", "barlow-700.woff2", 700, "normal"), ("PS2", "pressstart2p.woff2", 400, "normal")]
ff = "".join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(A+'/fonts/'+f)}) format('woff2');font-weight:{w};font-style:{s}}}" for n, f, w, s in FONTS)
OWN = ["Derek", "Tom", "Schwanz", "Giff", "Craig", "Frenches", "Ricer", "Chad", "Rusty", "Abeln"]
# Derek's fight-night team logos, carried over from Week 15
LOGO = {o: f"data:image/png;base64,{b64('logos17/'+o.lower()+'.png')}" for o in OWN}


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

# ---- Semifinals (CBS finals, read 12/28/26 after DET 17, NYG 10) ----
SC = {"Rusty": 141.4, "Ricer": 114.6, "Frenches": 108.3, "Schwanz": 111.1}
FIGHTER = {"Schwanz": "Mike Tyson", "Ricer": "Super Macho Man", "Giff": "Mr. Sandman", "Derek": "Great Tiger", "Frenches": "Don Flamenco", "Rusty": "King Hippo"}
def nm(o): return "Ferries" if o == "Derek" else o
f1 = lambda x: f"{x:.1f}"
def logo(o): return f'<img src="{LOGO[o]}" alt="">'
def mini(o): return f'<img class="mini" src="{LOGO[o]}" alt="">'

WK16 = [("Rusty", "Ricer", "TKO", "George Pickens 31.3, Brock Bowers 19.0, Chuba Hubbard 17.7. The Packers lost to the Bears on Christmas while Rusty was collecting a touchdown from Rome Odunze, and he still hasn't brought it up."),
        ("Schwanz", "Frenches", "Decision", "The Frenches were up 28.2 going into Monday night. Jahmyr Gibbs had 24.4, Malik Nabers had 6.6, and Pat Bryant's 27.1 was on the Frenches' bench keeping an eye on Justin Jefferson's 11.9.")]
def result(w, l, how, n):
    tag = "K.O." if how == "TKO" else "By " + f1(SC[w] - SC[l])
    return f"""<article class="rd"><div class="face win">{logo(w)}<b>{w}</b><em>{FIGHTER[w]}</em><strong>{f1(SC[w])}</strong></div>
<div class="how"><span>{how}</span></div>
<div class="face lose"><div class="ph">{logo(l)}<u>{tag}</u></div><b>{l}</b><em>{FIGHTER[l]}</em><strong>{f1(SC[l])}</strong></div>
<p>{n}</p><div class="pk">Our pick: {w} <span class="rc hit">hit</span></div></article>"""
res = "".join(result(*x) for x in WK16)

# Tale of the tape: regular season from games_2026.csv, finals from recent.csv
TAPE = [("11-3", "Record", "7-7"), ("130.3", "Points a game", "134.0"), ("182.6", "Best week", "174.5"), ("93.9", "Worst week", "109.8"),
        ("Gibbs, $30", "Keeper", "Bowers, $13"), ("2-2", "Finals", "1-6"), ("2024", "Last title", "2005")]
tape = "".join(f'<tr><td class="l">{b}</td><th>{m}</th><td class="r">{a}</td></tr>' for a, m, b in TAPE)

# Last ten meetings: year, winner, margin
LAST = [(2017, "Schwanz", 67.0), (2018, "Schwanz", 48.0), (2019, "Rusty", 40.0), (2020, "Rusty", 7.0), (2021, "Schwanz", 83.0),
        (2022, "Rusty", 57.0), (2023, "Rusty", 49.5), (2024, "Schwanz", 50.3), (2025, "Schwanz", 46.5), (2026, "Schwanz", 7.8)]
last = "".join(f'<div class="{w.lower()}"><span>{y}</span><b>{w}</b><i>by {m:g}</i></div>' for y, w, m in LAST)

# Every final either of them has played. 1994 has no surviving score.
LED = [(1994, "Rusty", "Abeln", 0, ""), (2001, "Rusty", "Marv", 0, "47-49"), (2004, "Rusty", "Woody", 0, "32-46"), (2005, "Rusty", "Woody", 1, "42-34"),
       (2008, "Rusty", "Giff", 0, "26-60"), (2010, "Rusty", "Giff", 0, "39-61"), (2014, "Schwanz", "Ricer", 1, "93-77"), (2018, "Schwanz", "Ferries", 0, "74-113"),
       (2019, "Rusty", "Giff", 0, "82-129"), (2024, "Schwanz", "Ferries", 1, "113-109"), (2025, "Schwanz", "Chad", 0, "123-173")]
led = "".join(f'<div class="{"w" if w else "l"}"><div class="y">{y}</div>{logo(o)}<div class="o">{o}</div><div class="p">{"beat" if w else "lost to"} {p}<br>{s or "&nbsp;"}</div></div>' for y, o, p, w, s in LED)
led += '<div class="next"><div class="y">2026</div><div class="q">?</div></div>'

FINAL = ["Rusty and Schwanz have played 28 times since 1996 and never in the playoffs. Rusty leads <span style=white-space:nowrap>15-13</span>, but Schwanz has won the last three, including 119.2 to 111.4 in Week 7.",
         "They don't do close. Eight of the last ten were decided by 40 or more, so there's a good chance one of them will have Sunday night free.",
         "This is Schwanz's third straight final, and only Woody, Ricer and Giff have ever done that. He got here on 93.9 in Week 14, a week off and 111.1 on Monday, which is one way to pace yourself.",
         "Rusty has gone 150.2, 147.9 and 141.4 the last three weeks and led the league in points. His one title came in 2005, when Schwanz was taking a few years off from the league.",
         "CeeDee Lamb is in the concussion protocol, which matters to Schwanz. Rusty has George Pickens, the other Cowboys receiver, and is said to be very concerned."]
final = "".join(f"<p>{x}</p>" for x in FINAL)

OUT = [("Ricer", "10-4", "He won the Right, beat Rusty twice this fall and lost the semifinal with Chase Brown in the lineup and not in uniform. Brown was questionable going into Saturday and ruled out ninety minutes before kickoff, which Ricer describes as last minute. Samaje Perine had 31.6 on his bench, and that wins it 146.2 to 141.4. Rusty has yet to send a thank-you note."),
       ("Frenches", "7-7", "That's five straight semifinal losses since they last got through in 2017. The first four were by 30, 7, 27 and 15 and this one was by 2.8, so they are closing in on it.")]
ko = "".join(f'<div>{logo(o)}<div><b>{nm(o)}</b><em>{FIGHTER[o]}</em><div class="s">{r}</div><p>{t}</p></div></div>' for o, r, t in OUT)

SEATS = [("Ferries", "Beat Rusty 144.9 to 110.7 and 134.6 to 126.7 this year. Lost the one he talks about."),
         ("Giff", "Beat Schwanz by 29.1 in Week 14 and lost to the Frenches by 0.6 in Week 15. He can work out the rest from there."),
         ("Chad", "Won the belt last year by 49.6 and is handing it back at 5-9."),
         ("Craig", "Lost to Schwanz by 61.7 in Week 6 and by 61.3 in Week 11. The Metronome keeps good time."),
         ("Tom", "Lost to Rusty by 34.2 in Week 2 and by 11.6 in Week 13. At that pace he has him next year."),
         ("Abeln", "Lost to Schwanz by 32.2 and 35.1 and to Rusty by 32.3, so he can enjoy this one as a neutral.")]
seats = "".join(f"<tr><td>{o}</td><td>{t}</td></tr>" for o, t in SEATS)
def slot(o, s, k=False): return f'<div{" style=opacity:.45" if k else ""}>{mini(o)}{nm(o)} <small>{s}</small></div>'

from headers import header
HCSS, HEAD = header(LOGO, FIGHTER)
css += HCSS + """
.tape td,.tape th{text-align:center;width:33.3%;padding:8px 6px}.tape td{font:400 23px/1.1 Anton,sans-serif;letter-spacing:.02em}
.tape th{vertical-align:middle}
.last{display:grid;grid-template-columns:repeat(10,1fr);grid-gap:4px;margin:6px 0 18px}
.last>div{color:#fff;background:var(--navy);text-align:center;padding:8px 1px 7px}.last>div.rusty{background:var(--red)}
.last span{display:block;font:600 11px/1 BC,sans-serif;letter-spacing:.08em;opacity:.85}.last b{display:block;font:700 14px/1 BC,sans-serif;text-transform:uppercase;margin:6px 0 4px}.last i{display:block;font:600 12.5px/1 BC,sans-serif;font-style:normal}
.led .next{border:3px dashed var(--ink);background:transparent;color:var(--ink)}.led .q{font:400 60px/1.3 Anton,sans-serif;color:var(--red)}
.bout .h3{margin-top:20px}
.last,.tape,.led{break-inside:avoid}.tape td{white-space:nowrap}.h3{break-after:avoid}
@media print{body{font-size:14.5px;line-height:1.45}.ko p,.seats td{font-size:13.5px}footer{padding:8px;margin-top:8px}.bout{break-inside:auto;margin-bottom:12px}.hA .bts{max-width:470px}.hA h1{font-size:52px}.rd p{font-size:14.5px;margin:8px 0 6px}section{margin-top:16px}.tape td{font-size:18px;padding:4px}.tape th{padding:4px}.bout p{margin:9px 0}.bout .h3{margin-top:12px}.wrap{padding-bottom:0}.led{margin-bottom:8px}.seats td{padding:4px 6px}}
@media(max-width:600px){.last{grid-template-columns:repeat(5,1fr)}.tape td{font-size:18px}}
"""
doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Title Fight · FFL Review Week 17 · Bullwinkle's Dance League</title>
<meta name="theme-color" content="#121a3a"><style>{css}</style></head><body>
{HEAD}
<div class="wrap">

<section><div class="sh"><span class="tab">WK 16</span><h2>Round 2</h2></div>
<p>Rusty beat Ricer {f1(SC["Rusty"])} to {f1(SC["Ricer"])} and is one win from a title, which gives the rest of the league until Monday to change their numbers.</p>
<p>Schwanz beat the Frenches {f1(SC["Schwanz"])} to {f1(SC["Frenches"])}. Monday night saved the Frenches' season in Round 1, and this time it wanted something back.</p>
<div class="rds">{res}</div>
<p>Two for two, and we would have been fine missing one of them.</p></section>

<section><div class="sh"><span class="tab">CARD</span><h2>The Fight Card</h2></div>
<div class="bracket">
<div class="col"><h4>MINOR · WK 15</h4>
<div class="m">{slot("Giff", "145.5", True)}{slot("Frenches", "146.1")}</div>
<div class="m">{slot("Derek", "109.1", True)}{slot("Rusty", "147.9")}</div></div>
<div class="col"><h4>MAJOR · WK 16</h4>
<div class="m">{slot("Schwanz", "111.1")}{slot("Frenches", "108.3", True)}</div>
<div class="m">{slot("Ricer", "114.6", True)}{slot("Rusty", "141.4")}</div></div>
<div class="col"><h4>WORLD · WK 17</h4><div class="m">{slot("Schwanz", "No. 1 Left")}{slot("Rusty", "No. 3 Right")}</div><div class="belt">$550<small>$450 for second</small></div></div>
</div></section>

<section><div class="sh"><span class="tab">FINAL</span><h2>The Main Event</h2></div>
<article class="bout">
<div class="ring"><span class="circ">World Circuit</span><span class="side">For the belt</span></div>
<div class="card"><div class="t">{logo("Rusty")}<b>Rusty</b><em>King Hippo</em></div><div class="vs">VS</div><div class="t">{logo("Schwanz")}<b>Schwanz</b><em>Mike Tyson</em></div></div>
<table class="tape" style="margin-top:14px">{tape}</table>
{final}
<div class="h3">The last ten</div><div class="last">{last}</div>
<div class="h3">Been here before</div><div class="led">{led}</div>
<p class="doc"><span>Corner</span>Doc says to wait for King Hippo to open his mouth. With Rusty that shouldn't take long.</p>
<div class="pick"><span>Our pick</span>Schwanz. We had Rusty going to 1-7 last week and have only warmed to it since.</div>
</article></section>

<section><div class="sh"><span class="tab">K.O.</span><h2>Hit the Showers</h2></div><div class="ko">{ko}</div></section>

<section><div class="sh"><span class="tab">ROW Z</span><h2>The Cheap Seats</h2></div><table class="seats">{seats}</table></section>

</div>
<footer><div class="big">One fight left</div>Bullwinkle's Dance League · FFL Review · Week 17</footer>
</body></html>"""
open("ffl_wk17.html", "w").write(doc); print("ffl_wk17.html", len(doc))
