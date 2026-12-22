# Three header options for Week 16. Each entry is (css, html); build16.py uses the chosen one.
def headers(L, LEFT="Frenches", FIGHTER={}):
    img = lambda o, c="": f'<img class="{c}" src="{L[o]}" alt="{o}">'
    FIN = {"Rusty": (1, 6), "Ricer": (4, 7), "Frenches": (0, 3), "Schwanz": (2, 2), "Giff": (5, 3)}   # finals W-L; bars show the win share
    def bout(a, h):
        bar = lambda o: f'<div class="hp"><i style="width:{100*FIN[o][0]/sum(FIN[o]):.1f}%"></i></div>'
        lab = lambda o: o.upper()
        rec = lambda o: f'<small>{FIN[o][0]}-{FIN[o][1]} IN FINALS</small>'
        face = lambda o, c='': f'<div class="fc">{img(o, c)}<span>{FIGHTER[o]}</span></div>'
        return f'''<div class="bt"><div class="hud"><div>{lab(a)}{bar(a)}{rec(a)}</div><div class="r">{lab(h)}{bar(h)}{rec(h)}</div></div>
<div class="ring2"><div class="in">{face(a, "flip")}<b>AT</b>{face(h)}</div></div></div>'''
    A = ('''
.hA{background:#0b0b10;color:#fff;border-bottom:8px solid var(--red);text-align:center;font:400 11px/1.6 PS2,monospace;overflow:hidden}
.hA .tp{padding:16px 12px 14px;color:var(--gold)}
.hA h1{font:400 clamp(24px,7.8vw,72px)/1.1 PS2,monospace;letter-spacing:-.02em;color:#fff;margin:10px 0 0;text-shadow:.09em .09em 0 var(--red)}
.hA .bts{max-width:980px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;grid-gap:14px;padding:0 14px 18px}
.hA .bt{border:4px solid #fff;background:#0b0b10}
.hA .hud{display:grid;grid-template-columns:1fr 1fr;grid-column-gap:14px;padding:9px 10px 10px;text-align:left;font-size:10px}
.hA .hp{height:12px;border:2px solid #fff;margin-top:4px;background:#3a0508;display:flex}.hA .hp i{display:block;background:var(--gold)}
.hA .r{text-align:right}.hA .r .hp{justify-content:flex-end}
.hA .ring2{position:relative;background:linear-gradient(#1b2a6b 0 62%,#2f7fc4 62% 100%)}
.hA .ring2:before{content:"";position:absolute;left:0;right:0;top:24%;height:40%;background:linear-gradient(var(--red),var(--red)) 0 0/100% 5px no-repeat,linear-gradient(#fff,#fff) 0 50%/100% 5px no-repeat,linear-gradient(var(--red),var(--red)) 0 100%/100% 5px no-repeat}
.hA .in{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;grid-column-gap:8px;padding:14px 12px}
.hA .in img{width:100%;aspect-ratio:120/101;object-fit:cover;object-position:50% 20%;image-rendering:pixelated;border:4px solid #fff;display:block;box-shadow:0 0 0 3px #0b0b10}
.hA .hud small{display:block;font-size:8px;color:var(--gold);margin-top:5px}
.hA .fc span{display:block;background:#fff;color:#0b0b10;border:0;box-shadow:0 0 0 3px #0b0b10;font:400 16px/1 Anton,sans-serif;letter-spacing:.04em;text-transform:uppercase;padding:6px 2px 7px;white-space:nowrap}
.hA .in b{font:400 13px/1 PS2,monospace;background:#0b0b10;border:3px solid #fff;padding:8px 6px 7px;color:var(--gold)}
.flip{transform:scaleX(-1)}
@media(max-width:600px){.hA{font-size:10px}.hA .bts{grid-template-columns:1fr;grid-gap:10px;padding:0 12px 14px}.hA .in{padding:12px 14px}.hA .tp{padding:13px 8px 12px}}''',
    f'''<header class="hA"><div class="tp">FFL REVIEW · WEEK 16 · MAJOR CIRCUIT<h1>ON THE ROPES</h1></div>
<div class="bts">{bout("Rusty", "Ricer")}{bout(LEFT, "Schwanz")}</div></header>''')
    B = ('''
.hB{background:#f2c230;color:#0d0d12;border-bottom:8px solid #0d0d12;text-align:center;padding:16px 14px 0;overflow:hidden}
.hB .in{max-width:724px;margin:0 auto}
.hB .top{font:700 15px/1.3 BC,sans-serif;letter-spacing:.16em;text-transform:uppercase;border-top:4px solid;border-bottom:4px solid;padding:6px 0}
.hB h1{font:400 clamp(74px,21vw,164px)/.94 Anton,sans-serif;color:var(--red);margin:12px 0 6px;letter-spacing:.01em}
.hB .tag{font:800 clamp(17px,4.4vw,30px)/1.05 BC,sans-serif;text-transform:uppercase;margin-bottom:12px}
.hB .f{display:grid;grid-template-columns:1fr auto 1fr;align-items:end}
.hB .f img{width:100%;aspect-ratio:120/101;object-fit:cover;image-rendering:pixelated;display:block;border:5px solid #0d0d12;border-bottom:0}
.hB .f b{display:block;font:400 clamp(28px,8vw,58px)/1 Anton,sans-serif;text-transform:uppercase}
.hB .f span{display:block;font:700 15px/1.3 BC,sans-serif;letter-spacing:.08em;margin-bottom:6px}
.hB .at{font:400 34px/1 Anton,sans-serif;color:var(--red);padding:0 12px 60px}
.hB .un{background:#0d0d12;color:#f2c230;margin:0 -14px;padding:10px;font:700 16px/1.2 BC,sans-serif;letter-spacing:.12em;text-transform:uppercase}''',
    f'''<header class="hB"><div class="in"><div class="top">FFL Review · Week 16 · Major Circuit</div><h1>On the Ropes</h1><div class="tag">Somebody has to lose the final</div>
<div class="f"><div><b>Rusty</b><span>1-6 in finals</span>{img("Rusty","flip")}</div><div class="at">AT</div><div><b>Ricer</b><span>4-7 in finals</span>{img("Ricer")}</div></div></div>
<div class="un">Also on the card: {LEFT} at Schwanz</div></header>''')
    cells = "".join(f'<i class="{"w" if w else ""}">{img(o)}</i>' for o, w in
        [("Ricer",0),("Rusty",0),("Ricer",0),("Ricer",0),("Rusty",0),("Ricer",0),("Rusty",0),("Rusty",1),("Ricer",1),("Rusty",0),("Rusty",0),("Ricer",0),("Ricer",1),("Ricer",0),("Ricer",0),("Ricer",1),("Ricer",1),("Rusty",0)])
    C = ('''
.hC{position:relative;background:#0d0d12;border-bottom:8px solid var(--red);overflow:hidden}
.hC .wall{display:grid;grid-template-columns:repeat(6,1fr);grid-gap:3px;max-width:900px;margin:0 auto}
.hC .wall i{display:block;position:relative;border-bottom:4px solid var(--red)}.hC .wall i.w{border-bottom-color:var(--gold)}
.hC .wall img{display:block;width:100%;aspect-ratio:120/101;object-fit:cover;image-rendering:pixelated;filter:grayscale(1) brightness(.6)}.hC .wall i.w img{filter:none}
.hC .band{position:absolute;left:-4%;right:-4%;top:50%;transform:translateY(-50%) rotate(-3deg);background:var(--red);color:#fff;text-align:center;padding:12px 6% 14px;border-top:5px solid #fff;border-bottom:5px solid #fff}
.hC .band h1{font:400 clamp(58px,15.5vw,124px)/.95 Anton,sans-serif;margin:0;letter-spacing:.03em}
.hC .band div{font:400 clamp(8px,2.1vw,12px)/1.5 PS2,monospace}
.hC .ft{color:#fff;text-align:center;padding:12px;font:400 17px/1.2 Anton,sans-serif;letter-spacing:.06em;text-transform:uppercase}.hC .ft em{color:var(--gold);font-style:normal;margin:0 10px}''',
    f'''<header class="hC"><div style="position:relative"><div class="wall">{cells}</div><div class="band"><div>FFL REVIEW · WEEK 16 · MAJOR CIRCUIT</div><h1>On the Ropes</h1></div></div>
<div class="ft">Rusty at Ricer<em>/</em>{LEFT} at Schwanz</div></header>''')
    return {"A": A, "B": B, "C": C}
