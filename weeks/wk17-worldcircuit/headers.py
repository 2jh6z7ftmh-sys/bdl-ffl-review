# Week 17 header: the arcade screen Derek picked for Week 16, with one bout.
def header(L, FIGHTER):
    FIN = {"Rusty": (1, 6), "Schwanz": (2, 2)}   # finals W-L; bars show the win share
    a, h = "Rusty", "Schwanz"
    bar = lambda o: f'<div class="hp"><i style="width:{100*FIN[o][0]/sum(FIN[o]):.1f}%"></i></div>'
    rec = lambda o: f'<small>{FIN[o][0]}-{FIN[o][1]} IN FINALS</small>'
    face = lambda o, c="": f'<div class="fc"><img class="{c}" src="{L[o]}" alt="{o}"><span>{FIGHTER[o]}</span></div>'
    css = '''
.hA{background:#0b0b10;color:#fff;border-bottom:8px solid var(--red);text-align:center;font:400 11px/1.6 PS2,monospace;overflow:hidden}
.hA .tp{padding:16px 12px 14px;color:var(--gold)}
.hA h1{font:400 clamp(24px,7.8vw,72px)/1.1 PS2,monospace;letter-spacing:-.02em;color:#fff;margin:10px 0 0;text-shadow:.09em .09em 0 var(--red)}
.hA .bts{max-width:724px;margin:0 auto;padding:0 14px 18px}
.hA .bt{border:4px solid #fff;background:#0b0b10}
.hA .hud{display:grid;grid-template-columns:1fr 1fr;grid-column-gap:18px;padding:12px 14px;text-align:left;font-size:14px}
.hA .hp{height:16px;border:2px solid #fff;margin-top:4px;background:#3a0508;display:flex}.hA .hp i{display:block;background:var(--gold)}
.hA .r{text-align:right}.hA .r .hp{justify-content:flex-end}
.hA .ring2{position:relative;background:linear-gradient(#1b2a6b 0 62%,#2f7fc4 62% 100%)}
.hA .ring2:before{content:"";position:absolute;left:0;right:0;top:24%;height:40%;background:linear-gradient(var(--red),var(--red)) 0 0/100% 6px no-repeat,linear-gradient(#fff,#fff) 0 50%/100% 6px no-repeat,linear-gradient(var(--red),var(--red)) 0 100%/100% 6px no-repeat}
.hA .in{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;grid-column-gap:14px;padding:22px 24px}
.hA .in img{width:100%;aspect-ratio:120/101;object-fit:cover;object-position:50% 20%;image-rendering:pixelated;border:4px solid #fff;display:block;box-shadow:0 0 0 3px #0b0b10}
.hA .hud small{display:block;font-size:9px;color:var(--gold);margin-top:6px}
.hA .fc span{display:block;background:#fff;color:#0b0b10;box-shadow:0 0 0 3px #0b0b10;font:400 24px/1 Anton,sans-serif;letter-spacing:.04em;text-transform:uppercase;padding:8px 2px 9px;white-space:nowrap}
.hA .in b{font:400 18px/1 PS2,monospace;background:#0b0b10;border:3px solid #fff;padding:11px 8px 10px;color:var(--gold)}
.flip{transform:scaleX(-1)}
@media(max-width:600px){.hA{font-size:10px}.hA .hud{font-size:11px;grid-column-gap:12px;padding:10px}.hA .hud small{font-size:8px}.hA .bts{padding:0 12px 14px}.hA .in{padding:14px 12px;grid-column-gap:9px}.hA .fc span{font-size:17px}.hA .in b{font-size:12px;padding:8px 5px 7px}.hA .tp{padding:13px 8px 12px}}'''
    html = f'''<header class="hA"><div class="tp">FFL REVIEW · WEEK 17 · WORLD CIRCUIT<h1>TITLE FIGHT</h1></div>
<div class="bts"><div class="bt"><div class="hud"><div>RUSTY{bar(a)}{rec(a)}</div><div class="r">SCHWANZ{bar(h)}{rec(h)}</div></div>
<div class="ring2"><div class="in">{face(a, "flip")}<b>VS</b>{face(h)}</div></div></div></div></header>'''
    return css, html
