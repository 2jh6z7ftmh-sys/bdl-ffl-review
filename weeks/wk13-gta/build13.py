# Week 13, "GTA Bullwinkles". Writes site/issues/2026-wk13.html.
# The look is GTA VI loading screens all the way down (duotone photo panels, sunset bands, heavy outlined italic type).
# The old games are call-outs only: marquee chips, the Tetris board, Golden Tee holes, the broken cabinet, Continue?.
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'site')
prev = open(os.path.join(HERE, '_prev.html')).read()
head = prev[:prev.index('<style>')]
cover = prev[prev.index('<section class="cover"'):prev.index('</section>', prev.index('<section class="cover"')) + 10]
IMG = 'issues/img/2026-wk13/'
NAME = {'Derek': 'Ferries'}
nm = lambda o: NAME.get(o, o)

CSS = r'''
@font-face{font-family:'Press Start 2P';src:url(assets/fonts/pressstart2p.woff2) format('woff2');font-display:swap}
@font-face{font-family:VT323;src:url(assets/fonts/vt323.woff2) format('woff2');font-display:swap}
.ix{--i-bg:#120826;--i-card:#1c0f38;--i-ink:#fbf2ff;--i-mute:#c9b6e2;--i-hot:#ff3f8e;--i-cool:#2fe0d4;--i-line:#000;--sun:#ffb14e;--lime:#c6ff4a;
  background:linear-gradient(180deg,#120826 0,#1d0b36 30%,#2a0d3f 60%,#120826 100%)}
.ix p{font-size:17px}
.ix-in{max-width:960px}
.p8{font-family:'Press Start 2P',monospace;text-transform:uppercase;letter-spacing:0}
.lbl{font:700 13px/1.2 'Barlow Condensed',sans-serif;letter-spacing:.14em;text-transform:uppercase}
/* the GTA type: heavy italic, white fill, black outline, hard shadow */
.gt{font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:uppercase;font-style:normal;transform:skewX(-7deg);color:#fff;
  -webkit-text-stroke:2px #000;paint-order:stroke fill;text-shadow:4px 4px 0 #000;letter-spacing:.005em}
.grad{background:linear-gradient(180deg,#fff4c9 0%,#ffb14e 40%,#ff4fa3 75%,#b02bd6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:0;filter:drop-shadow(3px 3px 0 #000);text-shadow:none}

/* cover (unchanged from the approved top) */
.cover{background:#000;padding:8px;margin:0}
.panels{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;max-width:1400px;margin:0 auto}
.pn{position:relative;overflow:hidden;aspect-ratio:4/5;background:#20103d}
.pn img{width:100%;height:100%;object-fit:cover;display:block}
.pn .tag{position:absolute;left:0;right:0;bottom:0;padding:22px 8px 7px;background:linear-gradient(0deg,rgba(0,0,0,.85),transparent);
  font:400 clamp(15px,2.4vw,24px)/1 Anton,sans-serif;text-transform:uppercase;letter-spacing:.02em;color:#fff}
.pn .tag small{display:block;font:700 10px/1.3 'Barlow Condensed',sans-serif;letter-spacing:.16em;color:var(--sun);margin-top:3px}
.logo-pn{grid-column:3 / span 2;grid-row:1;aspect-ratio:auto;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:18px 10px;
  background:radial-gradient(120% 90% at 50% 110%,#ff9a4d 0,#ff3f8e 32%,#6b1f9c 62%,#140a33 100%)}
.logo-pn .sunset,.band::after{position:absolute;inset:0;background:repeating-linear-gradient(180deg,transparent 0 9px,rgba(20,10,51,.2) 9px 12px);pointer-events:none}
.gta{position:relative;font:400 clamp(70px,11vw,150px)/.8 Anton,Impact,sans-serif;color:#fff;transform:skewX(-6deg);-webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:6px 6px 0 #000}
.bwk{position:relative;margin-top:6px;font:400 clamp(30px,5vw,64px)/.95 Anton,Impact,sans-serif;text-transform:uppercase;transform:skewX(-6deg);
  background:linear-gradient(180deg,#fff4c9 0%,#ffb14e 38%,#ff4fa3 72%,#b02bd6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(4px 4px 0 #000)}
.logo-pn .kick{position:relative;margin-top:12px;font:700 13px/1.3 'Barlow Condensed',sans-serif;letter-spacing:.26em;text-transform:uppercase;color:#fff;text-shadow:0 1px 3px #000}
@media(max-width:1000px) and (min-width:701px){.panels{grid-template-columns:repeat(4,1fr)}.logo-pn{grid-column:2 / span 2}}
@media(max-width:700px){.panels{grid-template-columns:repeat(2,1fr);gap:6px}.logo-pn{grid-column:1 / span 2;grid-row:1;padding:26px 10px}.pn .tag{font-size:19px}}

/* section header: a loading-screen band */
.ix section{margin-top:56px}
.band{position:relative;border:4px solid #000;box-shadow:7px 7px 0 #000;padding:22px 16px 18px;margin-bottom:22px;overflow:hidden}
.band::after{content:""}
.band .kk{position:relative;z-index:1;display:inline-block;background:#000;color:#fff;padding:5px 8px;margin-bottom:10px}
.band h2{position:relative;z-index:1;margin:0;font-size:clamp(36px,9.5vw,64px);line-height:.92}
.band .sub{position:relative;z-index:1;margin:10px 0 0;color:#fff;font:700 15px/1.3 'Barlow Condensed',sans-serif;letter-spacing:.1em;text-transform:uppercase;text-shadow:0 1px 3px rgba(0,0,0,.8)}
.s1{background:linear-gradient(160deg,#ff4f8b 0,#ff9a4d 60%,#ffd27a 100%)}
.s2{background:linear-gradient(160deg,#2a0d5c 0,#b0287f 55%,#ff8a5c 100%)}
.s3{background:linear-gradient(160deg,#1bc9c0 0,#6a3cd6 55%,#ff4f8b 100%)}
.s4{background:linear-gradient(160deg,#ff8a3d 0,#ff3f8e 50%,#5b1aa0 100%)}
.s5{background:linear-gradient(160deg,#0f5a68 0,#1e9e6e 55%,#ffd27a 100%)}

/* panes */
.pts{margin:4px 0 0;padding-left:20px}.pts li{font-size:17px;line-height:1.5;margin:0 0 8px}.pts li::marker{color:var(--sun)}
.pane{background:#1c0f38;border:4px solid #000;box-shadow:7px 7px 0 #000;padding:18px 16px}
.pane + .pane{margin-top:18px}
.lede{font:400 clamp(28px,7.4vw,44px)/1.02 Anton,sans-serif;text-transform:uppercase;transform:skewX(-6deg);color:#fff;margin:0 0 16px;-webkit-text-stroke:1.5px #000;paint-order:stroke fill;text-shadow:3px 3px 0 #000}
.lede em{font-style:normal;color:var(--sun)}

/* old-game call-out chip */
.chip{display:inline-flex;align-items:center;flex-wrap:wrap;gap:6px 12px;background:#000;border:3px solid var(--c,#ff3f8e);padding:12px 14px;margin:0 0 14px;box-shadow:4px 4px 0 #000}
.chip b{font-size:clamp(16px,4.4vw,24px);color:var(--c,#ff3f8e);text-shadow:3px 3px 0 #2a0d3f}
.chip span{font:400 22px/1 VT323,monospace;letter-spacing:.05em;color:#fff}

/* box scores: two portrait panels, scores overprinted */
.bxs{display:grid;grid-template-columns:1fr;gap:18px}
@media(min-width:760px){.bxs{grid-template-columns:1fr 1fr}}
.bx{background:#1c0f38;border:4px solid #000;box-shadow:7px 7px 0 #000}
.bx .duo{display:grid;grid-template-columns:1fr 1fr;gap:4px;background:#000}
.bx .side{position:relative;aspect-ratio:1/1;overflow:hidden}
.bx .side img{width:100%;height:100%;object-fit:cover;display:block}
.bx .side.l img{filter:grayscale(.7) brightness(.55)}
.bx .side .nm{position:absolute;left:8px;top:8px;background:#000;color:#fff;padding:4px 7px;font:700 13px/1 'Barlow Condensed',sans-serif;letter-spacing:.12em;text-transform:uppercase}
.bx .side .sc{position:absolute;right:8px;bottom:4px;font-size:clamp(34px,10vw,52px);line-height:1}
.bx .side.w .sc{color:#fff}.bx .side.l .sc{color:#c9b6e2}
.bx .side.w::after{content:"W";position:absolute;left:8px;bottom:8px;background:var(--lime);color:#000;font:400 14px/1 Anton,sans-serif;padding:4px 6px;border:2px solid #000}
.bx .tx{padding:12px 14px 14px}
.bx .tx p{font-size:15px!important;line-height:1.5!important;margin:0 0 8px!important}
.bx .pk{font:500 12px/1.2 Barlow,sans-serif;color:#8f80ad}
.bx .pk b,.bx .pk i{font-weight:500;font-style:normal;color:#8f80ad}
.p1{font-size:8px;color:#fff;position:absolute;right:8px;top:9px;text-shadow:2px 2px 0 #000}

/* standings */
.divs2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
@media(max-width:720px){.divs2{grid-template-columns:1fr}}
.stand h3{margin:0 0 10px;font-size:28px}
.row{display:grid;grid-template-columns:28px 44px 1fr auto auto;gap:10px;align-items:center;padding:7px 0;border-bottom:2px solid #000}
.row .rk{font:400 22px/1 Anton,sans-serif;color:var(--sun)}
.row img{width:44px;height:44px;object-fit:cover;border:2px solid #000}
.row .n{font:700 18px/1 'Barlow Condensed',sans-serif;letter-spacing:.06em;text-transform:uppercase}
.row .wl{font:400 24px/1 Anton,sans-serif}
.row .pf{font:400 18px/1 VT323,monospace;color:var(--i-mute);min-width:62px;text-align:right}
.row.cut{border-bottom:3px dashed var(--i-hot)}
.row.out{opacity:.55}

/* tetris: two wells, one row per team */
.cnt{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0 0 16px}
.cnt div{background:#000;border:3px solid #000;padding:10px 4px 8px;text-align:center}
.cnt b{display:block;font:400 clamp(34px,9vw,48px)/1 VT323,monospace}
.cnt span{font-size:8px;color:var(--i-mute)}
.cnt .k1 b{color:#b6ff3b}.cnt .k2 b{color:#ffa94d}.cnt .k3 b{color:#8c84a8}.cnt .k4 b{color:#fff}
.wells{margin-bottom:16px;display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:700px){.wells{grid-template-columns:1fr}}
.well{background:#05040d;border:4px solid #8f86c4;border-top:0;padding:10px 8px 8px}
.well h3{margin:0 0 8px;font-size:24px}
.ln{display:grid;grid-template-columns:104px minmax(0,1fr);gap:8px;align-items:center;margin-bottom:5px}
.ln .nm{font:700 15px/1.05 'Barlow Condensed',sans-serif;letter-spacing:.05em;text-transform:uppercase;color:#fff;text-align:right}
.ln .nm small{display:block;font:600 11px/1.25 Barlow,sans-serif;letter-spacing:0;text-transform:none;color:var(--i-mute)}
.cells{display:grid;grid-template-columns:repeat(10,1fr);gap:2px}
.cells i{display:block;height:24px;background:var(--b);box-shadow:inset -3px -3px 0 rgba(0,0,0,.35),inset 3px 3px 0 rgba(255,255,255,.35)}
.cells i.gap{background:transparent;box-shadow:none;outline:2px dashed var(--b);outline-offset:-3px}
.ln.clr .cells i{animation:fl 1.4s steps(2) infinite}
@keyframes fl{50%{filter:brightness(1.7) saturate(.4)}}
.ln.out .nm{color:#8c84a8}

/* high score machines */
.hsm{display:grid;grid-template-columns:1fr;gap:16px}
@media(min-width:860px){.hsm{grid-template-columns:repeat(3,1fr)}}
.hs{background:#000;border:4px solid #000;box-shadow:7px 7px 0 var(--c,#ff3f8e);padding:14px 12px 10px}
.hs .t{font-size:11px;color:var(--c,#ff3f8e);text-align:center;margin-bottom:4px}
.hs .yr{text-align:center;font:700 12px/1 'Barlow Condensed',sans-serif;letter-spacing:.18em;color:var(--i-mute);margin-bottom:10px}
.hsr{display:grid;grid-template-columns:34px minmax(0,1fr) auto;gap:8px;align-items:baseline;padding:6px 0;border-top:1px dashed #2c2346}
.hsr .hk{font-size:9px;color:var(--i-mute)}
.hsr .hn{font:700 17px/1.1 'Barlow Condensed',sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff}
.hsr .hn small{display:block;font:500 12px/1.3 Barlow,sans-serif;letter-spacing:0;text-transform:none;color:#8f80ad}
.hsr .hn small em{font-style:normal;color:var(--i-hot)}
.hsr .hv{font:400 30px/1 VT323,monospace;color:var(--sun)}
.hsr.now .hn::after{content:" now";font:400 9px 'Press Start 2P',monospace;color:var(--lime);animation:blink 1.1s steps(2,start) infinite;margin-left:4px}
.sb{display:grid;grid-template-columns:1fr;gap:16px;margin-bottom:18px}
@media(min-width:760px){.sb{grid-template-columns:1fr 1fr}}
/* tickets */
.tix{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}
.tk{background:#ffcf4a;color:#2a1600;padding:8px 14px 8px 12px;font:700 14px/1.1 'Barlow Condensed',sans-serif;text-transform:uppercase;letter-spacing:.06em;
  -webkit-mask:radial-gradient(circle 6px at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 6px at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat;
  mask:radial-gradient(circle 6px at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 6px at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat}
.tk small{display:block;font:400 22px/1 VT323,monospace;margin-top:2px}
.tk.new{background:#3cff9a}
.lows{display:flex;gap:10px;margin:12px 0 0}
.lows div{flex:1;text-align:center;background:#000;border:3px solid #000;padding:10px 4px;box-shadow:4px 4px 0 #ff3f8e}
.lows b{display:block;font-size:30px;color:#fff}.lows span{font:700 12px/1 'Barlow Condensed',sans-serif;letter-spacing:.12em;color:var(--i-mute)}

/* matchups: the game is the header */
.mtch{background:#1c0f38;border:4px solid #000;box-shadow:7px 7px 0 #000;margin-bottom:30px}
.gh{background:#000;border-bottom:4px solid var(--c);padding:22px 14px 16px;text-align:center}
.gn{font-size:clamp(22px,6.4vw,44px);line-height:1.15;color:var(--c);text-shadow:4px 4px 0 #2a0d3f,0 0 18px color-mix(in srgb,var(--c) 55%,transparent)}
.gq{margin-top:10px;font:400 clamp(24px,6vw,34px)/1 VT323,monospace;color:#fff;letter-spacing:.06em}
.feat .gn{font-size:clamp(26px,8vw,58px)}
.who{display:grid;grid-template-columns:64px minmax(0,1fr) 64px;gap:12px;align-items:center;padding:14px 16px;border-bottom:2px solid #000;background:linear-gradient(90deg,#2a0d5c,#1c0f38 50%,#2a0d5c)}
.who img{width:64px;height:64px;object-fit:cover;border:3px solid #000;display:block}
.who .vt{text-align:center;font-size:clamp(20px,5vw,30px);line-height:1.05}
.who .vt small{font:700 14px/1 'Barlow Condensed',sans-serif;letter-spacing:.08em;color:var(--sun);-webkit-text-stroke:0;text-shadow:none}
.who .vt span{color:var(--c)}
.mtch .bd{padding:16px}
.mtch .meta{font:700 14px/1.3 'Barlow Condensed',sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--i-cool);margin:0 0 12px}
figure.fl{float:right;width:40%;max-width:340px;margin:4px 0 12px 18px!important;border:3px solid #000;box-shadow:5px 5px 0 var(--c,#000)}
figure.fl img{display:block;width:100%;height:auto}
figure.fl figcaption{font:500 13px/1.35 Barlow,sans-serif;color:var(--i-mute);padding:6px 8px;background:#000}
@media(max-width:600px){figure.fl{width:48%;margin-left:12px!important}figure.fl figcaption{font-size:11px}}
.clr{clear:both}
.pick{display:block;margin-top:6px;font:600 13px/1.3 Barlow,sans-serif;color:var(--i-mute);letter-spacing:0;text-transform:none}

/* golden tee call-out */
.tee{background:#0a2a19;border:4px solid #000;box-shadow:7px 7px 0 #000;padding:16px}

.tee figcaption{font:500 14px/1.4 Barlow,sans-serif;color:#cfe9d7;padding:8px 10px;background:#000}
.holes{display:grid;grid-template-columns:1fr;gap:12px}
@media(min-width:760px){.holes{grid-template-columns:1fr 1fr}}
.hole{display:grid;grid-template-columns:84px minmax(0,1fr);gap:12px;background:#06180e;border:2px solid #1f6b3a;padding:10px}
.hole svg{width:84px;height:118px;display:block;background:#0c3b20}
.hole .hh{font:700 13px/1.3 'Barlow Condensed',sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#b6ffcf}
.hole .q{font:400 20px/1.1 Anton,sans-serif;text-transform:uppercase;color:#fff;margin:4px 0 6px}
.hole p{font-size:15px!important;line-height:1.45!important;margin:0 0 6px!important;color:#e2f3e7}
.hole .res{font:700 12px/1 'Barlow Condensed',sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#0b0820;background:#3cff7a;display:inline-block;padding:5px 7px}
.hole .res.t{background:#ffe14d}.hole .res.h{background:#cfd6d0}
.hole .ms{display:block;font:400 21px/1 VT323,monospace;color:#ffe14d;margin-top:6px}
.final{margin-top:14px;text-align:center;background:#000;border:3px solid #3cff7a;padding:16px 10px}
.final b{display:block;font-size:clamp(26px,7vw,40px);color:#3cff7a}
.final>span{display:block;margin-top:8px;font:500 16px/1.4 Barlow,sans-serif;color:#e2f3e7}

/* out of order call-out */
.ooo{max-width:460px;margin:0 auto 18px}
.ooo .scr{background:radial-gradient(ellipse at center,#16301b 0,#050d07 70%);border:4px solid #000;box-shadow:7px 7px 0 #000;padding:58px 10px 26px;text-align:center;position:relative;overflow:hidden}
.ooo .go{font-size:clamp(22px,7vw,34px);color:#ff4d4d;text-shadow:0 0 14px rgba(255,77,77,.7);line-height:1.2}
.ooo .ps{display:flex;justify-content:center;gap:22px;margin-top:14px;font:700 13px/1 'Barlow Condensed',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#7dff9b;flex-wrap:wrap}
.ooo .crack{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.ooo .sign{position:absolute;top:10px;left:50%;transform:translateX(-50%) rotate(-4deg);background:#fffbe6;color:#222;font:700 italic 19px/1.1 'Barlow Condensed',sans-serif;padding:9px 14px;box-shadow:0 4px 10px rgba(0,0,0,.5);z-index:3;white-space:nowrap}
.rail{display:flex;gap:14px;align-items:center;margin:16px 0 0;padding:14px;border:3px solid #000;background:linear-gradient(135deg,#ff9a4d,#ff3f8e);box-shadow:5px 5px 0 #000}
.rail svg{flex:none;width:64px;height:76px}
.rail p{margin:0!important;color:#1a0526;font-weight:600}

/* luck */
.tilt{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:6px}
.tilt li{display:grid;grid-template-columns:84px 1fr;align-items:center;gap:8px;font:700 15px/1 'Barlow Condensed',sans-serif;letter-spacing:.06em;text-transform:uppercase}
.tilt .bar{position:relative;height:22px;background:#0e0620}
.tilt .bar::before{content:"";position:absolute;left:50%;top:-3px;bottom:-3px;width:2px;background:#5a4f86}
.tilt .bar b{position:absolute;top:3px;bottom:3px}
.tilt .bar span{position:absolute;top:3px;font:400 18px/1 VT323,monospace;color:#fff}
.strk{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.strk span{font:700 14px/1 'Barlow Condensed',sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:8px 9px;background:#000;border:2px solid #000}
.strk .W{color:#6bff7a}.strk .L{color:#ff6b6b}

/* continue call-out */
.cont{text-align:center;background:#000;border:4px solid #000;box-shadow:7px 7px 0 #ff3f8e;padding:26px 12px;position:relative}
.cont .q{font-size:clamp(22px,7vw,40px);color:#fff;line-height:1.2}
.cont .d{font:400 clamp(120px,34vw,200px)/1 VT323,monospace;color:var(--sun);text-shadow:0 0 26px rgba(255,169,77,.6)}
.cont .ins{font-size:10px;color:var(--i-cool)}
.blink{animation:blink 1.1s steps(2,start) infinite}@keyframes blink{to{visibility:hidden}}
.roster{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;text-align:left}
.roster li{display:flex;gap:10px;align-items:center;background:#1c0f38;border:2px solid #000;padding:6px 10px 6px 6px}
.roster img{width:40px;height:40px;object-fit:cover;flex:none;border:2px solid #000}
.roster b{display:block;font:700 17px/1.1 'Barlow Condensed',sans-serif;letter-spacing:.06em;text-transform:uppercase}
.roster small{display:block;font:700 12px/1.3 'Barlow Condensed',sans-serif;letter-spacing:.1em;text-transform:uppercase;margin-top:2px}
.roster .in small{color:var(--lime)}.roster .cn small{color:var(--sun)}.roster .go small{color:#ff6b6b}.roster .go{opacity:.6}
.coverlines{list-style:none;padding:0;margin:20px auto 0;display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:700px){.coverlines{grid-template-columns:1fr}}
.coverlines li{font:400 19px/1.1 Anton,sans-serif;text-transform:uppercase;color:#fff;background:#000;border:3px solid #000;box-shadow:5px 5px 0 #ff3f8e;padding:10px 12px;transform:skewX(-5deg)}
.coverlines b{color:var(--sun);font-weight:400}
@media (prefers-reduced-motion:reduce){.blink,.cells i.gap,.ln.clr .cells i{animation:none}}
'''

def band(k, title, sub, cls, gradtitle=False):
    t = f'<span class="grad">{title}</span>' if gradtitle else title
    return f'<header class="band {cls}"><div class="kk lbl">{k}</div><h2 class="gt">{t}</h2>{f"<p class=sub>{sub}</p>" if sub else ""}</header>'

def chip(game, note, color):
    return f'<div class="chip" style="--c:{color}"><b class="p8">{game}</b><span>{note}</span></div>'

def box(a, sa, b, sb, recap, pick, hit):
    wa = sa > sb
    side = lambda o, s, w, p: f'<div class="side {"w" if w else "l"}"><img src="{IMG}sq-{o.lower()}.jpg" alt=""><span class="nm">{nm(o)}</span><span class="p1 p8">{p}</span><span class="sc gt">{s:.1f}</span></div>'
    g = '<b>Hit</b>' if hit else '<i>Miss</i>'
    return f'''<div class="bx"><div class="duo">{side(a,sa,wa,'1P')}{side(b,sb,not wa,'2P')}</div><div class="tx"><p>{recap}</p><div class="pk">Our pick: {nm(pick)}, {g.replace('<b>','').replace('</b>','').replace('<i>','').replace('</i>','').lower()}</div></div></div>'''

def mu(a, ra, b, rb, sep, meta, game, gnote, color, body, pick, photo=None, cap=None, feat=False):
    fig = f'<figure class="fl"><img src="{IMG}{photo}" alt=""><figcaption>{cap}</figcaption></figure>' if photo else ''
    pk = f'<span class="pick">Our pick: {pick}</span>' if pick else ''
    return f'''<article class="mtch{' feat' if feat else ''}" style="--c:{color}">
  <header class="gh"><div class="gn p8">{game}</div><div class="gq">{gnote}</div></header>
  <div class="who"><img src="{IMG}sq-{a.lower()}.jpg" alt=""><div class="vt gt">{nm(a)} <small>{ra}</small> <span>{sep}</span> {nm(b)} <small>{rb}</small></div><img src="{IMG}sq-{b.lower()}.jpg" alt=""></div>
  <div class="bd"><p class="meta">{meta}</p>{fig}{body}{pk}<div class="clr"></div></div>
</article>'''

def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)

# ---------- copy ----------
news = '''<div class="pane"><p class="lede">Ricer lost by 53.2 <em>and clinched the Right.</em></p>''' + P(
 "Tom beat him 149.5 to 96.3, the week's high score and Tom's first $20 of the season. The Ferries lost too, 140.5 to 111.0 at Schwanz's place, and Ricer beat the Ferries twice this year, so the tiebreaker is his. The Right and its bye belong to Ricer with two weeks to play.") + '''<ul class="pts">
<li>On the Left, the field is set: Schwanz (10-2), Giff (9-3) and the Frenches (6-6) are in. Craig and Abeln are out.</li>
<li>On the Right, the Ferries are 7-5 and one win from a spot. Chad, Rusty and Tom are all 5-7, playing for what's left.</li>
<li>Rusty scored 148.4, missed the $20 by 1.1, and took the lead for the season's points, 1,605.9 to Schwanz's 1,600.8.</li>
<li>Schwanz has won nine straight. Abeln has lost ten. They play each other Sunday.</li>
</ul></div>'''

dd = mu('Abeln','1-11','Schwanz','10-2','vs','On the Left · Schwanz leads the series 27-24',
  'Double Dragon','Same side, until the last level','#ff3f8e',
  P("Roommates on Broom Street, same side of the screen for years. Sunday is the last level, where the two brothers turn on each other.",
    "Schwanz won the Week 8 meeting 112.2 to 80.0, and the 2025 semifinal before that. Ten straight losses meets nine straight wins, and one of them ends Sunday. Abeln keeps waking up to the same Sunday."),
  'Schwanz')

boxes = ''.join([
 box('Derek',111.0,'Schwanz',140.5,"Jahmyr Gibbs ran for 205 yards and three touchdowns, 50.2 points, Bo Jackson numbers on a $30 keeper. Jaxon Smith-Njigba (27.8) and Dak (25.5) kept the Ferries close. Then the Bears tight end over the middle caught one ball for five yards, fumbled, and finished at -0.5. Nine straight for Schwanz.",'Schwanz',True),
 box('Giff',100.7,'Rusty',148.4,"Chuba Hubbard ran for 198 yards and three scores (44.0) and Jonathan Taylor added 32.9. Mahomes scored 7.1, and it didn't matter. The Bears defense gave up 33 and scored Giff one point. Rusty has been informed.",'Rusty',True),
 box('Tom',149.5,'Ricer',96.3,"DeVonta Smith, Tom's $13 keeper, caught for 45.0. Javonte Williams added 33.3 and Bucky Irving 31.7. Tom's best score since 2023 and his first $20 of the season. Enter your initials.",'Ricer',False),
 box('Frenches',131.9,'Abeln',87.3,"D'Andre Swift (29.2) and Bijan Robinson (26.3) did the work. Ja'Marr Chase scored 2.5 and nobody noticed. Josh Allen, the $40 keeper, scored 3.5 for the Syndicate. Ten straight. Somewhere in a New Mexico landfill there's room for one more cartridge.",'Frenches',True),
 box('Craig',132.5,'Chad',74.7,"Player select: Craig took Caleb Williams over Jared Goff for the second straight week. Last week that cost him. This week Williams scored 27.3 to Goff's 15.8. Chad started Bo Nix at Pittsburgh and got 1.4, for his third straight low score.",'Chad',False)])

def stand(title, rows):
    out = ''
    for i,(o,wl,pf) in enumerate(rows):
        cls = 'cut' if i == 2 else ''
        out += f'<div class="row {cls}"><span class="rk">{i+1}</span><img src="{IMG}sq-{o.lower()}.jpg" alt=""><span class="n">{nm(o)}</span><span class="wl">{wl}</span><span class="pf">{pf}</span></div>'
    return f'<div class="pane stand"><h3 class="gt">{title}</h3>{out}</div>'
standings = '<div class="divs2">' + stand('On the Right',[('Ricer','9-3','1489.6'),('Derek','7-5','1526.0'),('Chad','5-7','1312.4'),('Rusty','5-7','1605.9'),('Tom','5-7','1479.8')]) + \
  stand('On the Left',[('Schwanz','10-2','1600.8'),('Giff','9-3','1368.7'),('Frenches','6-6','1534.5'),('Craig','3-9','1338.5'),('Abeln','1-11','1188.9')]) + '</div>' + \
  '<p class="fine" style="margin-top:12px">The dashed line is the playoff cut. Points on the right. Rusty has the most in the league and sits fourth on the Right.</p>'

def well(title, rows):
    out = ''
    for o, rec, st, note in rows:
        col = {'in':'#b6ff3b','alive':'#ffa94d','one':'#29e0d6','out':'#4a4366'}[st]
        filled = {'in':10,'one':9,'alive':7,'out':10}[st]
        cells = ''.join('<i></i>' if i < filled else '<i class="gap"></i>' for i in range(10))
        out += f'<div class="ln{" clr" if st=="in" else ""}{" out" if st=="out" else ""}" style="--b:{col}"><div class="nm">{nm(o)} {rec}<small>{note}</small></div><div class="cells">{cells}</div></div>'
    return f'<div><h3 class="gt">{title}</h3><div class="well">{out}</div></div>'
tetris = '<div class="pane">' + chip('Tetris','Two weeks left','#8f86c4') + \
 '<div class="cnt"><div class="k1"><b>4</b><span class="p8">In</span></div><div class="k2"><b>4</b><span class="p8">Alive</span></div><div class="k3"><b>2</b><span class="p8">Out</span></div><div class="k4"><b>2</b><span class="p8">Spots left</span></div></div>' + \
 '<div class="wells">' + well('On the Right',[('Ricer','9-3','in','Clinched the Right and the bye'),('Derek','7-5','one','In with one more win'),('Chad','5-7','alive','Alive'),('Rusty','5-7','alive','Alive'),('Tom','5-7','alive','Alive')]) + \
 well('On the Left',[('Schwanz','10-2','in','In · bye still open'),('Giff','9-3','in','In · bye still open'),('Frenches','6-6','in','In · locked into third'),('Craig','3-9','out','Out'),('Abeln','1-11','out','Out')]) + '</div>' + \
 P("Four teams are in, two are out, and four are playing for the last two spots, all of them On the Right. Tom and Rusty play each other Sunday, and the loser is out.",
   "On the Left, the only thing left is the bye, and it comes down to Schwanz and Giff.") + '</div>'

# ---- high scores
def hsrow(rk, o, line, sc, now=False):
    return f'<div class="hsr{" now" if now else ""}"><span class="hk p8">{rk}</span><span class="hn">{o}<small>{line}</small></span><span class="hv">{sc}</span></div>'
def machine(t, yrs, color, rows):
    return f'<div class="hs" style="--c:{color}"><div class="t p8">{t}</div><div class="yr">{yrs}</div>' + ''.join(hsrow(*r) for r in rows) + '</div>'
VA = '<em>vs Abeln</em>'
hiscores = '<div class="pane">' + P("Scores jumped in 2011 and again in 2023, so one board would just be the last four seasons. Three machines instead, top five on each, regular season and playoffs.") + \
 '<div class="hsm">' + \
 machine('High Scores','1991-2010','#2fe0d4',[('1st','Woody','2007 · Wk 6 · '+VA,'103'),('2nd','Abeln','2001 · Wk 9 · vs Woody','102'),('3rd','Chad','2008 · Wk 8 · vs Ricer','91'),('4th','Frenches','2010 · Wk 5 · vs Craig','89'),('4th','Chad','2010 · Wk 3 · vs Ferries','89')]) + \
 machine('High Scores','2011-2022','#ffb14e',[('1st','Ferries','2022 · Wk 8 · '+VA,'153'),('2nd','Schwanz','2018 · Wk 1 · vs Ricer','150'),('3rd','Ferries','2022 · Playoffs · vs Ricer','148'),('3rd','Schwanz','2014 · Wk 8 · '+VA,'148'),('5th','Tom','2021 · Wk 5 · '+VA,'145')]) + \
 machine('High Scores','2023-2026','#ff3f8e',[('1st','Ferries','2023 · Wk 5 · vs Tom','200.32'),('2nd','Ferries','2023 · Wk 3 · vs Chad','193.84'),('3rd','Schwanz','2025 · Wk 5 · '+VA,'187.30'),('4th','Craig','2024 · Playoffs · vs Frenches','185.26'),('5th','Schwanz','2024 · Wk 10 · vs Giff','182.84')]) + '</div>' + \
 P("Abeln is on the wrong end of five of the fifteen. He's also on the board himself, with 102 in 2001, the second-best score of the first twenty years. Woody, who is no longer in the league, beat that by one point six years later, against Abeln.",
   "Schwanz is on the boards four times. Sunday he plays Abeln. His 182.6 in Week 4 missed the newest machine by a quarter of a point, and the score it couldn't pass is also his.",
   "Rusty has 59 weekly high scores, second only to Ricer's 60. Neither one is on any of these boards. Giff isn't either.",
   "The Ferries are on them four times. That has been noted, by the Ferries.") + '</div>'

# ---- streaks
streaks = '<div class="sb">' + \
 machine('Losing Streaks','Since 1993 · regular season','#ff6b6b',[('1st','Giff','2014 Wk 8 to 2015 Wk 4','11'),('1st','Chad','2018 Wk 4 to 2019 Wk 1','11'),('3rd','Abeln','2026 Wk 3 to Wk 12','10',True),('3rd','Rusty','2023 Wk 14 to 2024 Wk 9','10'),('3rd','Tom','2016 Wk 12 to 2017 Wk 8','10')]) + \
 machine('Winning Streaks','Since 1993 · regular season','#b6ff3b',[('1st','Giff','2020 Wk 9 to 2021 Wk 11','16'),('2nd','Schwanz','2011 Wk 8 to 2012 Wk 3','10'),('2nd','Rusty','2020 Wk 5 to 2021 Wk 1','10'),('2nd','Woody','2005 Wk 1 to Wk 10','10'),('2nd','Downs','2001 Wk 13 to 2002 Wk 8','10'),('6th','Schwanz','2026 Wk 4 to Wk 12','9',True)]) + '</div>' + \
 '<div class="pane">' + P("Streaks carry across seasons, and playoff games don't count either way.",
   "Giff has the longest winning streak in league history and a share of the longest losing streak. Nobody else is at the top of both.",
   "Abeln's ten is the worst of his career. His old mark was nine, from 2013 into 2014. One more and he's next to Giff and Chad. Schwanz is at nine, and one more ties his own best. It's the same game.",
   "Rusty hasn't won two in a row all season. Tom has. He's won his last two. Rodgers has been cut twice in two years. Everybody's dealing with something.") + \
 '<div class="strk" id="strk"></div></div>'
tickets = '<div class="pane">' + P("Tom cashed his first ticket of the season with 149.5. Schwanz still has the most, three. The Ferries, the Frenches and Ricer have two each, and Craig, Rusty and Tom one. Giff, Chad and Abeln haven't been to the counter.",
  "Rusty finished 1.1 behind Tom. The $300 for the season's most points is his to lose: Rusty 1,605.9, Schwanz 1,600.8, two weeks to go.") + '<div class="tix">' + ''.join(
  f'<div class="tk{" new" if w==12 else ""}">Wk {w} {nm(o)}<small>{s}</small></div>' for w,o,s in [(1,'Craig','166.2'),(2,'Derek','164.0'),(3,'Frenches','158.2'),(4,'Schwanz','182.6'),(5,'Ricer','156.9'),(6,'Schwanz','141.5'),(7,'Derek','141.7'),(8,'Frenches','133.6'),(9,'Ricer','157.8'),(10,'Rusty','174.5'),(11,'Schwanz','153.5'),(12,'Tom','149.5')]) + '</div></div>' + \
  '<div class="pane">' + chip('Pac-Man','Level 256','#ffe14d') + P("Low score: Chad again. Three weeks, 1.7 points apart. The machine isn't broken. That's just where Chad's game ends. Chad and Abeln are tied with four low scores each.") + \
  '<div class="lows"><div><b class="gt">75.2</b><span>Wk 10</span></div><div><b class="gt">76.4</b><span>Wk 11</span></div><div><b class="gt">74.7</b><span>Wk 12</span></div></div></div>'

games = dd + ''.join([
 mu('Derek','7-5','Chad','5-7','at','On the Right · Chad leads the series 39-27-2',"Winner Stays On",'Quarter on the glass','#ff7a1a',
    P("The Ferries won game one, 141.7 to 130.3 in Week 7, and they're still on the stick. Chad's quarter is on the glass. The usual wager, except it's $200: a sweep means he covers the Ferries' entry fee next year. That's the rule. Chad would like it on the record that he knows.",
      "One more win and the Ferries are in. A win puts Chad at 6-6 and back in it. A loss and he has to beat Ricer in Week 14 and then wait on everybody else."),
    'Ferries','duo-jam-1997.jpg','Tom, Marv, Rusty, Schwanz, Woody, Abeln and Derek, 1997.'),
 mu('Giff','9-3','Craig','3-9','vs','On the Left · Giff leads the series 21-16','Mortal Kombat','Finish him','#e8312b',
    P("Craig is out, which leaves him the best job in the league: spoiler. Pain don't hurt. Giff is still alive for the bye, and a loss here all but hands it to Schwanz before Week 14 starts.",
      "Rusty beat him by 47.7 last week, and luck runs out eventually. McCarthy got thirteen years out of Rodgers in Green Bay, and look how that ended. Craig finally started Caleb Williams on the right Sunday and scored 132.5. Giff won in Week 3, 112.9 to 105.3."),
    'Craig','duo-kombat-2002.jpg','Giff and Chewy, 2002.'),
 mu('Ricer','9-3','Frenches','6-6','vs','Nothing on the line · Ricer leads the series 17-6','Contra','Up, up, down, down...','#2fc4e0',
    P("The one game on the board with no stakes. Ricer has the Right and the bye. The Frenches are locked into third on the Left.",
      "Somebody punched in the code for Ricer. He lost the last level by 53 and cleared it anyway. Thirty lives will do that. He finally has a good reason to leave his best players on the bench, which has never stopped him before. Life moves pretty fast. Ricer can take the day off. Ja'Marr Chase scored 2.5 for the Frenches last week, so they may already be resting theirs. Ricer won the last one, 149.4 to 105.6 in 2025."),
    'Ricer'),
 mu('Schwanz','10-2','Giff','9-3','vs','Next week · Week 14 · the Left and the bye','Spectre','Flag Rally','#7dff9b',
    P("Schwanz is carrying the flags. He has the bye if he wins out.",
      "In Flag Rally, the only way to take another player's flags is to blow up the tank carrying them. If Schwanz beats Abeln Sunday, Giff has to blow him up in Week 14 by more than 232 points across the two weeks. Welcome to the party, pal."),
    '')])


tee = '<div class="tee">' + chip('Golden Tee','Match play, nine holes','#3cff7a') + f'''
      <figure class="fl" style="--c:#3cff7a"><img src="{IMG}duo-tee-2001.jpg" alt="Golf carts on the course, 2001"><figcaption>Golden Tee never made you wait on the group ahead.</figcaption></figure>
      <p style="color:#e2f3e7">Both are 5-7, and Sunday there can be only one. Rusty has had Brindley's number for 35 years: twelve sweeps to Tom's three, and Tom's last one was 2015. They even tied once, 31-31, twenty years ago this week. Lately it's been dead even, a split every season since 2022. Rusty took the first one in Week 2. Tom needs the split. Rusty wants sweep number thirteen.</p><div class="clr"></div><div class="holes" id="holes"></div>
      <div class="final"><b class="gt">Rusty 1 up after nine</b><span>The back nine is Sunday. Rusty would like it noted that he is the only Packers fan in this matchup and has not once blamed the coach. Rusty needs an Olazabal Sunday. The loser goes home.</span><span class="pick" style="color:#9fd8b0">Our pick: Rusty</span></div>
    </div>'''

corner = '<div class="pane">' + P(
 "Thirteen years in Green Bay to get sick of each other. In Pittsburgh they didn't make it to Thanksgiving.",
 "Green Bay spent most of two decades listening to Rodgers explain what was wrong with Green Bay. Pittsburgh got the director's cut, live on McAfee, in one sitting. Then they each blamed the other on camera, and every Packer fan in this league agreed with both of them.",
 "If McCarthy really broke a Steelers huddle with \"1-2-3 Packers,\" it's the most honest thing anybody in Pittsburgh has said all year.",
 "Green Bay traded him. The Jets cut him. Pittsburgh cut him faster. At some point you look at who was in the room every time.",
 "Chad started Bo Nix against that same Pittsburgh defense and got 1.4. Nobody's talking about that one either.") + '''<div class="rail"><svg viewBox="0 0 64 76" aria-hidden="true"><path d="M10 26 L54 26 L48 74 L16 74 Z" fill="#fff" stroke="#000" stroke-width="2"/><path d="M14 26 L18 74 M24 26 L26 74 M34 26 L34 74 M44 26 L42 74 M52 26 L48 74" stroke="#e8312b" stroke-width="4"/><g fill="#fff4c9" stroke="#000" stroke-width="1.5"><circle cx="16" cy="22" r="7"/><circle cx="27" cy="16" r="8"/><circle cx="39" cy="18" r="8"/><circle cx="49" cy="22" r="7"/><circle cx="32" cy="8" r="6"/><circle cx="22" cy="26" r="5"/><circle cx="43" cy="27" r="5"/></g></svg><p>Up at the rail, every Packers fan in the league is eating popcorn like it's a music video, with not one shit to give. R-E-L-A-X. It's Pittsburgh's problem now.</p></div></div>'''

luck = '<div class="pane">' + P('"Against the league" is the record each owner would have if he played all nine others every week. The meter is the gap between that and the real record.',
 "Rusty and Schwanz are both 74-34 against the league. Schwanz is 10-2. Rusty is 5-7. Giff is 50-58 against the league and 9-3, and Rusty finally shook the machine last week.") + '<ul class="tilt" id="tilt"></ul></div>'

roster = [('in','Ricer','Division · bye'),('in','Schwanz','In · bye on the line'),('in','Giff','In · bye on the line'),('in','Frenches','In · third on the Left'),
 ('cn','Derek','One win'),('cn','Chad','Alive'),('cn','Rusty','Alive'),('cn','Tom','Alive'),
 ('go','Craig','Out · spoiler'),('go','Abeln','Out · one from the record')]
cont = '<div class="cont"><div class="q p8">Continue?</div><div class="d" id="cd">9</div><div class="ins p8 blink">Insert coin</div><ul class="roster">' + ''.join(
 f'<li class="{c}"><img src="{IMG}sq-{o.lower()}.jpg" alt=""><div><b>{nm(o)}</b><small>{t}</small></div></li>' for c,o,t in roster) + '</ul></div>'

JS = prev[prev.index('// Golden Tee:'):prev.index('// Continue?')]
JS = JS.replace('<div class="hh px">','<div class="hh">').replace('<span class="res px">','<span class="res">').replace('<span class="res t px">','<span class="res t">').replace('<span class="res h px">','<span class="res h">')
JS = JS[:JS.index('const holes=[')] + r'''const holes=[
 [4,'Wentworth','The series','25 wins','47 wins','R','Ernie Els won seven World Match Plays here. Rusty has run this one about the same way since 1991, 47-25-1. Tom won the first one, 37-14, and has been chasing it ever since.'],
 [5,'Valderrama','Season points','1,479.8','1,605.9','R','Most points in the league, and 5-7. Monty won eight European money titles and zero majors. Rusty can relate.'],
 [4,'The Belfry, 10th','Last week','149.5','148.4','T','Tom went for the green and took the $20 by 1.1. Rusty laid up.'],
 [4,'Crans-sur-Sierre','The $20','1 ticket','1 ticket','H','One apiece this year. Seve once chipped over a wall here to win. Nobody is chipping over anything for twenty bucks.'],
 [4,'Carnoustie, 18th','The keeper, $13 each','DeVonta Smith','Brock Bowers','T','Smith went for 45.0. Bowers went on IR. Somewhere Jean van de Velde is rolling up his pant legs.'],
 [3,'Medinah','Playoff meetings','1 win','3 wins','R','Rusty is 3-1 against Tom in the playoffs. Tom\'s one was the 2021 semi, 109-64. Everybody gets one Medinah. That was Tom\'s.'],
 [5,'Royal Lytham, 16th','Best score in the series','161.1','141.0','T','Tom hung 161.1 on Rusty in 2023. Seve out of the car park. Cinderella story. He hasn\'t been close since. Rusty\'s best against Tom is the 141.0 from Week 2.'],
 [4,'St Andrews, Road Hole','The record','5-7','5-7','H','5-7 and 5-7. That\'s how you end up here. Nobody wins the Road Hole. You just get off it.'],
 [4,'Le Golf National, 18th','Week 14','at the Ferries','vs. Abeln','R','Tom gets the Ferries in Week 14. Rusty gets Abeln, who hasn\'t won since September. Water down the left, and it\'s still a gimme.']];''' + JS[JS.index('const shapes='):]
JS = JS.replace('holes.forEach(([par,q,t,r,wn,txt],k)=>','holes.forEach(([par,crs,q,t,r,wn,txt],k)=>').replace('Hole ${k+1} · Par ${par}','Hole ${k+1} · ${crs} · Par ${par}')
JS = JS.replace("const col=r.d>=0?'#b6ff3b':'#ff6b6b'","const col=r.d>=0?'#ffb14e':'#ff3f8e'")
TET = ''
CD = "const cd=document.getElementById('cd');let n=9;const t=setInterval(()=>{n--;cd.textContent=n;if(n<=1)clearInterval(t);},900);"

html = head + '<style>' + CSS + '</style>\n<script src="assets/data.js"></script><script src="assets/issues.js"></script><script src="assets/common.js"></script>\n<script>window.WEEK={id:\'2026-wk13\',wk:13,last:[],games:[]};</script>\n<script src="assets/review.js"></script>\n</head><body>\n<div class="ix">\n' + cover + f'''
<div class="ix-in">
  <ul class="coverlines">
    <li><b>Ricer</b> clinches the Right by losing by 53</li>
    <li><b>Game of the Week:</b> Rusty vs. Tom, nine holes</li>
        <li><b>High scores:</b> fifteen of them, five against Abeln</li>
  </ul>
  <div class="ix-nav" data-live="nav"></div>

  <section id="news">{band('Week 12','Previously','','s1')}{news}</section>
  <section id="tetris">{band('Two weeks left','The Playoff Picture','4 in · 2 out · 4 alive for 2 spots','s4')}{tetris}</section>
  <section id="scores">{band('Week 12','Box Scores','','s3')}<div class="bxs">{boxes}</div></section>
  <section id="hiscores">{band('1991 to now','High Scores','Three machines, fifteen names','s2',True)}{hiscores}</section>
  <section id="streaks">{band('1993 to now','Streaks','The longest runs, both directions','s5')}{streaks}</section>
  <section id="tickets">{band('The weekly $20','Tom Cashes In','','s1')}{tickets}</section>
  <section id="tee">{band('Game of the Week','Rusty vs. Tom','On the Right · both 5-7','s5')}{tee}</section>
  <section id="floor">{band('Week 13','The Rest of the Week','','s3')}{games}</section>
  <section id="luck">{band('Luck','The Luck Meter','','s2')}{luck}</section>
  <section id="continue">{cont}</section>
  <div class="ix-nav" data-live="nav"></div>
</div>
<a class="ix-top" href="#cover">Top ↑</a>
</div>
<script>
{{
{TET}
{JS}
{CD}
}}
</script>
</body></html>
'''
open(os.path.join(SITE, 'issues', '2026-wk13.html'), 'w').write(html)
print('wrote', len(html))
