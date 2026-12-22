# Three header options for Week 16. Each entry is (css, html); build16.py uses the chosen one.
def headers(L, LEFT="Frenches"):
    img = lambda o, c="": f'<img class="{c}" src="{L[o]}" alt="{o}">'
    A = ('''
.hA{background:#0b0b10;color:#fff;border-bottom:8px solid var(--red);overflow:hidden}
.hA .hud{max-width:760px;margin:0 auto;padding:14px 18px 10px;display:grid;grid-template-columns:1fr auto 1fr;grid-column-gap:14px;align-items:end;font:400 11px/1.3 PS2,monospace}
.hA .hp{height:14px;border:2px solid #fff;margin-top:6px;background:#3a0508;display:flex}.hA .hp i{display:block;background:var(--gold)}
.hA .r{text-align:right}.hA .r .hp{justify-content:flex-end}.hA .rd2{text-align:center;color:var(--gold);line-height:1.7}
.hA .ring2{position:relative;background:linear-gradient(#1b2a6b 0 62%,#2f7fc4 62% 100%)}
.hA .ring2:before{content:"";position:absolute;left:0;right:0;top:20%;height:44%;background:linear-gradient(var(--red),var(--red)) 0 0/100% 7px no-repeat,linear-gradient(#fff,#fff) 0 50%/100% 7px no-repeat,linear-gradient(var(--red),var(--red)) 0 100%/100% 7px no-repeat}
.hA .in{position:relative;max-width:760px;margin:0 auto;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:24px 18px 20px;grid-column-gap:14px}
.hA .in img{width:100%;aspect-ratio:120/101;object-fit:cover;image-rendering:pixelated;border:5px solid #fff;display:block;box-shadow:0 0 0 3px #0b0b10}
.flip{transform:scaleX(-1)}
.hA .in h1{background:#0b0b10;border:4px solid #fff;padding:.45em .4em .3em;font:400 clamp(20px,5.6vw,42px)/1.25 PS2,monospace;color:#fff;margin:0;text-align:center;letter-spacing:0;text-shadow:.1em .1em 0 var(--red);white-space:normal}
.hA .txt{background:#0b0b10;text-align:center;padding:13px 14px 15px;font:400 11px/1.8 PS2,monospace}.hA .txt b{color:var(--gold);font-weight:400}.hA .txt span{display:inline-block;margin:0 10px}
@media(max-width:600px){.hA .hud{grid-column-gap:8px;font-size:9px;padding:12px 10px 9px}.hA .in{grid-column-gap:8px;padding:18px 10px 16px}.hA .in img{border-width:3px}.hA .in h1{border-width:3px}}''',
    f'''<header class="hA"><div class="hud"><div>RUSTY 1-6<div class="hp"><i style="width:14.3%"></i></div></div><div class="rd2">FFL REVIEW<br>WEEK 16</div><div class="r">RICER 4-7<div class="hp"><i style="width:36.4%"></i></div></div></div>
<div class="ring2"><div class="in">{img("Rusty","flip")}<h1>5<br>AND<br>13</h1>{img("Ricer")}</div></div>
<div class="txt"><b>MAJOR CIRCUIT</b><br><span>RUSTY AT RICER</span> <span>{LEFT.upper()} AT SCHWANZ</span></div></header>''')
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
    f'''<header class="hB"><div class="in"><div class="top">FFL Review · Week 16 · Major Circuit</div><h1>5 and 13</h1><div class="tag">Somebody has to lose the final</div>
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
    f'''<header class="hC"><div style="position:relative"><div class="wall">{cells}</div><div class="band"><div>FFL REVIEW · WEEK 16 · MAJOR CIRCUIT</div><h1>5 and 13</h1></div></div>
<div class="ft">Rusty at Ricer<em>/</em>{LEFT} at Schwanz</div></header>''')
    return {"A": A, "B": B, "C": C}
