"""Scene list for "Spot the Suspect #2: disguise" (Bruce et al. 1999 face matching) -> disguise_scenes.json.

Timings are read off storage/tasks/11111111-5770-4000-8000-000000000009/subtitle.srt.
Audit fixes vs #1: frame 0 is a full-height CCTV shot with a giant countdown digit (instant task, no empty
lower half), and the stakes are in the first line ("He just robbed a bank").
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from characters import CROWD, LINEUP, SUSPECT as _SUS, character  # noqa: E402
SUSPECT = dict(_SUS, scar_dy=44)  # scar on the cheek so the cap brim cannot hide it
from make_lineup import CSS as BASE_CSS, blink, bob  # noqa: E402

DISG = [
    dict(skin="tan", hair="slick", brows="angry", beard="stubble", chain=True, jacket="#d23a3a", jaw=1.1, eye_gap=5),  # 1 decoy
    dict(skin="tan", hair="cap", shirt="#2f8f5b", brows="flat", beard="full", shades=True, jacket="#2f8f5b"),            # 2
    dict(skin="tan", hair="buzz", brows="raised", beard="stubble", mustache=True, earring=True, shades=True,
         jacket="#7a3fd1", jaw=0.95),                                                                                   # 3
    dict(SUSPECT, hair="cap", shirt="#222831", shades=True, chain=False, jacket="#6b6f7a"),                            # 4 = suspect
]

CSS = BASE_CSS + """
.inner { top:230px; height:880px; gap:24px; }
#caps .cap { top:1140px; }
.cctv.tall { width:820px; height:740px; flex-shrink:0; }
.timer { width:820px; flex-shrink:0; }
.grid { grid-template-columns:400px 400px; }
.cell { height:375px; }
.digit { position:absolute; right:30px; bottom:26px; width:190px; height:190px; border-radius:50%; z-index:3;
  background:var(--accent3); color:#111; font-size:150px; display:flex; align-items:center; justify-content:center;
  box-shadow:0 10px 0 #000; }
.robbed { position:absolute; left:26px; bottom:34px; z-index:3; background:#ff3040; color:#fff; font-size:44px;
  padding:8px 20px; border-radius:12px; transform:rotate(-4deg); }
.scarring { position:absolute; width:120px; height:150px; border:8px solid var(--accent3); border-radius:50%; opacity:0;
  box-shadow:0 0 24px var(--accent3); }
.study { display:flex; flex-direction:column; align-items:center; gap:18px; position:relative; }
.still { position:relative; width:380px; height:300px; border-radius:20px; overflow:hidden; border:6px solid #18e0ff;
  background:radial-gradient(circle,#3a4a5c,#141b26); display:flex; align-items:flex-end; justify-content:center; }
.still b { position:absolute; left:12px; top:8px; font-size:28px; color:#cfe; z-index:2; }
.ten { display:grid; grid-template-columns:repeat(5,156px); gap:10px; }
.ten div { height:170px; border-radius:14px; overflow:hidden; background:#3a4658; display:flex; align-items:flex-end;
  justify-content:center; border:4px solid rgba(255,255,255,.25); }
.big { position:absolute; left:50%; top:50%; margin:-90px 0 0 -330px; width:660px; height:180px; border:14px solid var(--accent);
  color:#fff; background:rgba(11,4,24,.85); font-size:104px; display:flex; align-items:center; justify-content:center;
  border-radius:22px; opacity:0; }
"""


def grid(pre, extra=""):
    cells = []
    for i, c in enumerate(DISG, 1):
        cells.append(f'<div class="cell" id="{pre}c{i}"><div class="num" id="{pre}n{i}">{i}</div>'
                     f'{character(f"{pre}k{i}", width=320, **c)}'
                     f'<div class="ok" id="{pre}ok{i}">&#10003;</div><div class="pill" id="{pre}p{i}">SAME SCAR</div></div>')
    return f'<div class="grid" id="{pre}g">{"".join(cells)}{extra}</div>'


scenes = []

# 0.0 suspect on CCTV, already on screen at frame 0, countdown 3-2-1 on the narration
js = blink("sus", [1.0, 2.4, 4.0]) + bob("sus", 0.0, 4.9, 6) + [
    [0.0, 'tl.set("#dg",{scale:1},0);'],
    [0.0, 'tl.to("#tbar",{scaleX:0,duration:4.9,ease:"none"},@);'],
    [0.0, 'tl.to("#recdot",{opacity:.15,duration:.4,yoyo:true,repeat:11},@);'],
    [0.0, 'tl.to("#ccz",{scale:1.1,duration:4.9,ease:"sine.inOut",transformOrigin:"50% 80%"},@);'],
    [2.95, 'tl.fromTo("#dg",{scale:1.5},{scale:1,duration:.2,ease:"back.out(3)"},@);'],
    [3.65, 'tl.set("#d3",{opacity:0},@);'], [3.65, 'tl.set("#d2",{opacity:1},@);'],
    [3.65, 'tl.fromTo("#dg",{scale:1.5},{scale:1,duration:.2,ease:"back.out(3)"},@);'],
    [4.29, 'tl.set("#d2",{opacity:0},@);'], [4.29, 'tl.set("#d1",{opacity:1},@);'],
    [4.29, 'tl.fromTo("#dg",{scale:1.5},{scale:1,duration:.2,ease:"back.out(3)"},@);'],
]
scenes.append({"at": 0.0, "kind": "custom", "sfx": "none", "js": js, "html":
    '<div class="label">MEMORIZE HIM</div>'
    '<div class="cctv tall"><div class="rec"><i id="recdot"></i>REC</div><div class="ts">BANK CAM 02</div>'
    f'<div id="ccz">{character("sus", width=660, **SUSPECT)}</div>'
    '<div class="robbed">WANTED</div>'
    '<div class="digit" id="dg"><span id="d3" style="position:absolute">3</span>'
    '<span id="d2" style="position:absolute;opacity:0">2</span><span id="d1" style="position:absolute;opacity:0">1</span></div></div>'
    '<div class="timer"><i id="tbar"></i></div>'})

# 4.95 the disguised lineup
t0 = 4.95
js = [[0.0, 'tl.fromTo("#Lg .cell",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.3,stagger:.08,ease:"back.out(2)"},@);']]
for i, t in enumerate([7.34, 7.55, 8.10, 8.63], 1):
    js.append([t - t0, f'tl.to("#Ln{i}",{{scale:1.35,duration:.12,yoyo:true,repeat:1}},@);'])
for i in range(1, 5):
    js += blink(f"Lk{i}", [0.7 + i * 0.45])
js.append([9.37 - t0, 'tl.fromTo("#stamp",{scale:2.4,opacity:0,rotation:-14},{scale:1,opacity:1,rotation:-8,duration:.2,ease:"power4.in"},@);'])
js.append([9.57 - t0, 'shake(@);'])
scenes.append({"at": t0, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">HE\'S IN DISGUISE</div>' + grid("L", '<div class="stamp" id="stamp">LOCKED IN</div>')})

# 10.1 reveal: number 4, scar circled
t0 = 10.1
js = [[0.05, 'tl.to("#Rc1,#Rc2,#Rc3",{opacity:.25,duration:.25},@);'],
      [0.05, 'tl.to("#Rc4",{scale:1.06,borderColor:"#2bd46b",boxShadow:"0 0 50px #2bd46b",duration:.3,ease:"back.out(2)"},@);'],
      [0.15, 'tl.fromTo("#Rok4",{scale:0,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(3)"},@);'],
      [12.5 - t0, 'tl.fromTo("#scr",{scale:2,opacity:0},{scale:1,opacity:1,duration:.25,ease:"back.out(2)"},@);'],
      [12.5 - t0, 'tl.fromTo("#Rp4",{y:40,opacity:0},{y:0,opacity:1,duration:.25,ease:"back.out(2)"},@);']]
# scar sits at ~x 0.38, y 0.43 of the 290px bust inside cell 4 (right column, bottom row)
scenes.append({"at": t0, "kind": "custom", "sfx": "pop", "js": js, "html":
    '<div class="label">IT\'S NUMBER 4</div>'
    + grid("R", '<div class="scarring" id="scr" style="left:529px;top:503px"></div>')})

# 13.55 the jacket trap again
t0 = 13.55
js = [[0.0, 'tl.fromTo("#J1",{x:-500},{x:0,duration:.35,ease:"power3.out"},@);'],
      [0.0, 'tl.fromTo("#J2",{x:500},{x:0,duration:.35,ease:"power3.out"},@);'],
      [1.1, 'tl.fromTo("#Jneq",{scale:3,opacity:0},{scale:1,opacity:1,duration:.22,ease:"power4.in"},@);'],
      [1.32, 'shake(@);']] + blink("Jk1", [0.9]) + blink("Jk2", [1.7])
scenes.append({"at": t0, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">THE JACKET FOOLED YOU</div><div class="vs">'
    f'<div class="card" id="J1">{character("Jk1", width=318, **SUSPECT)}<b>WITNESS SAW</b></div>'
    '<div class="neq" id="Jneq">&#8800;</div>'
    f'<div class="card" id="J2">{character("Jk2", width=318, **DISG[0])}<b>NUMBER 1</b></div></div>'})

# 16.4 the 1999 study: one video still vs ten faces, side by side
t0 = 16.4
ten = "".join(f'<div id="T{i}">{character(f"Tk{i}", width=150, **c)}</div>' for i, c in enumerate(LINEUP + CROWD))
js = [[0.0, 'tl.fromTo("#still",{scale:.5,opacity:0},{scale:1,opacity:1,duration:.35,ease:"back.out(2)"},@);'],
      [18.5 - t0, 'tl.fromTo(".ten div",{y:50,opacity:0},{y:0,opacity:1,duration:.25,stagger:.06,ease:"back.out(1.6)"},@);'],
      [20.6 - t0, 'tl.to(".ten div",{borderColor:"#18e0ff",duration:.2,stagger:.04},@);'],
      [23.45 - t0, 'tl.fromTo("#big",{scale:2.4,opacity:0,rotation:-10},{scale:1,opacity:1,rotation:-4,duration:.2,ease:"power4.in"},@);'],
      [23.65 - t0, 'shake(@);']] + blink("Sk", [1.2, 3.4])
scenes.append({"at": t0, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">1999 STUDY</div><div class="study">'
    f'<div class="still" id="still"><b>VIDEO STILL</b>{character("Sk", width=280, grey=True, **SUSPECT)}</div>'
    f'<div class="ten">{ten}</div><div class="big" id="big">1 IN 3 WRONG</div></div>'})

scenes.append({"at": 25.15, "kind": "follow", "text": "A NEW SUSPECT EVERY WEEK"})
scenes.append({"at": 27.45, "kind": "cta", "text": "SEND THIS", "sub": "TO THE FRIEND WHO'D MAKE A TERRIBLE WITNESS"})

out = Path(__file__).with_name("disguise_scenes.json")
out.write_text(json.dumps({"bgm_volume": 0.12, "css": CSS, "scenes": scenes}, indent=1), encoding="utf-8")
print(out)

