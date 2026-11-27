"""Scene list for "One of Them Is Lying" (whodunit, visible clue; Bond & DePaulo 2006) -> liar_scenes.json.

Timings are read off storage/tasks/11111111-5770-4000-8000-000000000010/subtitle.srt.
Formula from the 2026-11-24 swipe: the answer is visible from frame 0 (no memorising), the viewer is
the detective, a countdown makes it a race, and the reveal points at a physical clue.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from characters import character  # noqa: E402
from make_lineup import CSS as BASE_CSS, blink, bob  # noqa: E402

STAIN = "#e09a1a"
SUS = [
    (dict(skin="light", hair="buzz", hair_color="#6b4a2a", brows="flat", beard="none", jacket="#2f8f5b"),
     "I was at the gym all day."),
    (dict(skin="dark", hair="slick", hair_color="#111", brows="raised", beard="stubble", jacket="#2a3d66"),
     "I was in a meeting."),
    (dict(skin="tan", hair="curly", hair_color="#3a2a1e", brows="flat", beard="stubble", jacket="#7a3fd1", stain=STAIN),
     "I hate curry."),
    (dict(skin="brown", hair="cap", shirt="#d23a3a", brows="angry", beard="none", mustache=True, jacket="#d23a3a"),
     "I just got here."),
]

CSS = BASE_CSS + """
.inner { top:200px; height:940px; gap:24px; }
#caps .cap { top:1150px; }
.grid { grid-template-columns:400px 400px; }
.cell { height:395px; background:repeating-linear-gradient(180deg,#e8e2d4 0 2px,#cfc6b4 2px 60px); }
.bub { position:absolute; left:96px; right:12px; top:14px; background:#fff; color:#111; font-size:30px; line-height:1.15;
  padding:10px 14px; border-radius:18px; border:4px solid #111; text-align:left; z-index:2; }
.bub::after { content:""; position:absolute; left:60px; bottom:-16px; border:12px solid transparent; border-top-color:#111; }
.clock { position:relative; width:100px; height:100px; border-radius:50%; flex-shrink:0;
  background:var(--accent3); color:#111; font-size:72px; letter-spacing:0; text-shadow:none; display:flex; align-items:center; justify-content:center;
  box-shadow:0 8px 0 #000, 0 0 0 8px #111; }
.ok { top:auto; bottom:16px; z-index:3; }
.ring { position:absolute; border:8px solid #2bd46b; border-radius:50%; opacity:0; box-shadow:0 0 30px #2bd46b; z-index:5; }
.pill.top { top:118px; bottom:auto; width:320px; margin-left:-160px; }
.bars { display:flex; flex-direction:column; gap:26px; width:780px; }
.barrow { display:flex; align-items:center; gap:20px; font-size:40px; color:#fff; text-align:left; }
.barrow b { width:230px; flex-shrink:0; }
.track { flex:1; height:70px; border-radius:14px; background:rgba(255,255,255,.12); overflow:hidden; }
.fill { height:100%; transform-origin:left center; display:flex; align-items:center; justify-content:flex-end;
  padding-right:16px; font-size:40px; color:#111; }
.pct { font-size:230px; line-height:1; color:var(--accent2); text-shadow:0 14px 0 #000, 0 0 60px var(--accent2); }
.hero { position:relative; width:520px; height:624px; }
.xx { position:absolute; left:120px; top:120px; width:280px; height:280px; color:#ff3040; font-size:300px; line-height:280px;
  text-align:center; opacity:0; text-shadow:0 10px 0 #000; }
.tag2 { position:absolute; left:0; right:0; bottom:-70px; text-align:center; opacity:0; }
.tag2 span { background:#2bd46b; color:#05210f; font-size:48px; padding:10px 30px; border-radius:999px; }
"""


def grid(pre, extra=""):
    cells = []
    for i, (c, line) in enumerate(SUS, 1):
        cells.append(f'<div class="cell" id="{pre}c{i}"><div class="num" id="{pre}n{i}">{i}</div>'
                     f'<div class="bub" id="{pre}b{i}">&ldquo;{line}&rdquo;</div>'
                     f'{character(f"{pre}k{i}", width=320, **c)}'
                     f'<div class="ok" id="{pre}ok{i}">&#10003;</div></div>')
    return f'<div class="grid" id="{pre}g">{"".join(cells)}{extra}</div>'


scenes = []

# 0.0 the case: all four suspects and their alibis on screen at frame 0, countdown 5-4-3-2-1
clock = ('<div class="clock" id="clk">' + "".join(
    f'<span id="d{n}" style="position:absolute{";opacity:0" if n != 5 else ""}">{n}</span>' for n in (5, 4, 3, 2, 1)) + '</div>')
js = [[0.0, 'tl.set("#clk",{scale:1},0);']]
for i in range(1, 5):
    js += blink(f"Lk{i}", [0.8 + i * 0.5, 4.2 + i * 0.6]) + bob(f"Lk{i}", 0.1 * i, 7.8, 4)
ticks = [(4.55, 5), (5.35, 4), (6.05, 3), (6.76, 2), (7.40, 1)]
for j, (t, n) in enumerate(ticks):
    if j:
        js.append([t, f'tl.set("#d{ticks[j - 1][1]}",{{opacity:0}},@);'])
        js.append([t, f'tl.set("#d{n}",{{opacity:1}},@);'])
    js.append([t, 'tl.fromTo("#clk",{scale:1.45},{scale:1,duration:.22,ease:"back.out(3)",immediateRender:false},@);'])
scenes.append({"at": 0.0, "kind": "custom", "sfx": "none", "js": js, "html":
    '<div class="label" style="display:flex;align-items:center;gap:22px;font-size:54px">WHO STOLE THE CURRY?'
    + clock + '</div>' + grid("L")})

# 8.1 reveal: number 3, then the stain
t0 = 8.1
js = [[0.0, 'tl.to("#Rc1,#Rc2,#Rc4",{opacity:.25,duration:.25},@);'],
      [0.0, 'tl.to("#Rc3",{borderColor:"#2bd46b",boxShadow:"0 0 50px #2bd46b",duration:.3},@);'],
      [0.1, 'tl.fromTo("#Rok3",{scale:0,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(3)"},@);'],
      [9.5 - t0, 'tl.to("#Rb3",{scale:1.08,duration:.15,yoyo:true,repeat:1},@);'],
      [10.85 - t0, 'tl.fromTo("#sring",{scale:2.2,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2)"},@);'],
      [10.95 - t0, 'tl.fromTo("#Rp3",{y:-30,opacity:0},{y:0,opacity:1,duration:.25,ease:"back.out(2)"},@);']]
js += blink("Rk3", [0.9, 2.2])
scenes.append({"at": t0, "kind": "custom", "sfx": "pop", "js": js, "html":
    '<div class="label">IT\'S NUMBER 3</div>'
    + grid("R", '<div class="ring" id="sring" style="left:135px;top:677px;width:130px;height:130px"></div>')
    .replace('<div class="ok" id="Rok3">', '<div class="pill top" id="Rp3">CURRY STAIN</div><div class="ok" id="Rok3">')})

scenes.append({"at": 11.6, "kind": "punch", "text": "MISSED IT?", "sub": "YOU'RE NORMAL"})

# 13.15 the research: 54% across 200+ studies, vs a coin flip
t0 = 13.15
js = [[0.0, 'tl.fromTo("#pc",{scale:.3,opacity:0},{scale:1,opacity:1,duration:.4,ease:"back.out(2.2)"},@);'],
      [16.6 - t0, 'tl.fromTo("#pn",{innerText:0},{innerText:54,duration:1.0,snap:{innerText:1},ease:"power2.out"},@);'],
      [18.7 - t0, 'tl.fromTo("#f1",{scaleX:0},{scaleX:1,duration:.45,ease:"power3.out"},@);'],
      [19.4 - t0, 'tl.fromTo("#f2",{scaleX:0},{scaleX:1,duration:.45,ease:"power3.out"},@);']]
scenes.append({"at": t0, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">200+ STUDIES</div>'
    '<div class="pct" id="pc"><span id="pn">0</span>%</div><div class="sub">OF LIARS CAUGHT</div>'
    '<div class="bars"><div class="barrow"><b>PEOPLE</b><div class="track"><div class="fill" id="f1" '
    'style="width:54%;background:var(--accent2)">54%</div></div></div>'
    '<div class="barrow"><b>COIN FLIP</b><div class="track"><div class="fill" id="f2" '
    'style="width:50%;background:var(--accent3)">50%</div></div></div></div>'})

# 20.4 stop reading faces, read the clues
t0 = 20.4
js = [[0.0, 'tl.fromTo("#hero",{y:120,opacity:0},{y:0,opacity:1,duration:.35,ease:"back.out(1.6)"},@);'],
      [20.85 - t0, 'tl.fromTo("#xx",{scale:2.5,opacity:0},{scale:1,opacity:1,duration:.2,ease:"power4.in"},@);'],
      [21.05 - t0, 'shake(@);'],
      [22.0 - t0, 'tl.to("#xx",{opacity:0,duration:.15},@);'],
      [22.0 - t0, 'tl.fromTo("#mring",{scale:2.2,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(2)"},@);'],
      [22.1 - t0, 'tl.fromTo("#tg",{y:40,opacity:0},{y:0,opacity:1,duration:.25,ease:"back.out(2)"},@);']]
js += blink("Hk", [0.6, 2.3])
scenes.append({"at": t0, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">STOP READING FACES</div>'
    f'<div class="hero" id="hero">{character("Hk", width=520, **SUS[2][0])}'
    '<div class="xx" id="xx">&#10005;</div>'
    '<div class="ring" id="mring" style="left:180px;top:440px;width:160px;height:160px"></div>'
    '<div class="tag2" id="tg"><span>READ THE CLUES</span></div></div>'})

scenes.append({"at": 23.2, "kind": "follow", "text": "A NEW CASE EVERY WEEK"})
scenes.append({"at": 25.0, "kind": "cta", "text": "COMMENT", "sub": "THE NUMBER YOU PICKED"})

out = Path(__file__).with_name("liar_scenes.json")
out.write_text(json.dumps({"bgm_volume": 0.12, "css": CSS, "scenes": scenes}, indent=1), encoding="utf-8")
print(out)
