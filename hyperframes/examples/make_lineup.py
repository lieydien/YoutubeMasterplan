"""Scene list for "Which One Was It?" (eyewitness lineup test, Buckhout 1980) -> lineup_scenes.json.

Timings are read off storage/tasks/11111111-5770-4000-8000-000000000008/subtitle.srt.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from characters import CROWD, LINEUP, SUSPECT, character  # noqa: E402

CSS = """
.cctv { position:relative; width:660px; height:680px; border-radius:28px; overflow:hidden;
  background:radial-gradient(circle at 50% 40%, #3a4a5c 0%, #141b26 75%); border:8px solid #18e0ff;
  box-shadow:0 0 50px rgba(24,224,255,.6); display:flex; align-items:flex-end; justify-content:center; }
.cctv::after { content:""; position:absolute; inset:0; opacity:.18;
  background:repeating-linear-gradient(0deg,#fff 0 2px,transparent 2px 6px); }
.rec { position:absolute; left:26px; top:22px; font-size:38px; color:#fff; display:flex; align-items:center; gap:12px; z-index:2; }
.rec i { width:24px; height:24px; border-radius:50%; background:#ff3040; display:inline-block; }
.ts { position:absolute; right:26px; top:26px; font-size:30px; color:#cfe; z-index:2; }
.timer { width:660px; height:18px; border-radius:9px; background:rgba(255,255,255,.15); overflow:hidden; }
.timer i { display:block; height:100%; background:var(--accent3); transform-origin:left center; }
.grid { position:relative; display:grid; grid-template-columns:390px 390px; gap:20px; }
.cell { position:relative; height:330px; border-radius:22px; overflow:hidden; display:flex; align-items:flex-end;
  justify-content:center; border:6px solid rgba(255,255,255,.25);
  background:repeating-linear-gradient(180deg,#5d6f86 0 2px,#3a4658 2px 52px); }
.num { position:absolute; left:16px; top:14px; width:74px; height:74px; border-radius:16px; background:#fff;
  color:#111; font-size:56px; display:flex; align-items:center; justify-content:center; box-shadow:0 6px 0 #000; }
.stamp { position:absolute; left:50%; top:50%; margin:-70px 0 0 -260px; width:520px; height:140px; border:12px solid var(--accent);
  color:var(--accent); font-size:88px; display:flex; align-items:center; justify-content:center; border-radius:18px;
  background:rgba(11,4,24,.75); opacity:0; }
.ok { position:absolute; right:16px; top:14px; width:84px; height:84px; border-radius:50%; background:#2bd46b; color:#fff;
  font-size:60px; display:flex; align-items:center; justify-content:center; opacity:0; }
.pill { position:absolute; left:50%; bottom:14px; margin-left:-150px; width:300px; padding:10px 0; border-radius:999px;
  background:var(--accent3); color:#111; font-size:36px; opacity:0; }
.vs { display:flex; align-items:center; gap:24px; }
.card { width:330px; border-radius:24px; overflow:hidden; background:#3a4658; border:6px solid #fff; text-align:center; }
.card b { display:block; font-size:38px; padding:14px 0; background:#0b0418; }
.neq { font-size:170px; color:var(--accent3); text-shadow:0 10px 0 #000; }
.tv { width:800px; height:600px; border-radius:46px; background:#6b3f22; border:10px solid #2a160a; padding:36px;
  box-shadow:0 18px 0 #000; position:relative; }
.screen { position:relative; width:100%; height:100%; border-radius:36px; overflow:hidden;
  background:radial-gradient(circle,#3d6b6b 0%,#163030 80%); }
.screen::after { content:""; position:absolute; inset:0; opacity:.22;
  background:repeating-linear-gradient(0deg,#000 0 3px,transparent 3px 7px); }
.live { position:absolute; right:22px; top:18px; background:#e0262f; color:#fff; font-size:34px; padding:4px 16px; border-radius:8px; z-index:3; }
.cap1 { position:absolute; left:0; right:0; top:40px; font-size:46px; color:#fff; text-shadow:0 4px 0 #000; z-index:3; }
.runner { position:absolute; left:0; bottom:0; }
.six { position:absolute; left:0; right:0; bottom:0; display:flex; justify-content:center; gap:4px; opacity:0; }
.six div { position:relative; }
.six span { position:absolute; left:50%; top:4px; margin-left:-18px; width:36px; height:36px; background:#fff; color:#111;
  font-size:26px; border-radius:6px; display:flex; align-items:center; justify-content:center; }
.city { position:relative; width:820px; height:640px; border-radius:30px; overflow:hidden; border:6px solid #ff2e93;
  background:linear-gradient(180deg,#2a0b45 0%,#b8336a 52%,#ff8a1f 78%,#ffd36b 100%); }
.sun { position:absolute; left:290px; top:150px; width:240px; height:240px; border-radius:50%;
  background:linear-gradient(180deg,#ffe27a,#ff5e7e); }
.sky { position:absolute; left:0; right:0; bottom:180px; height:200px; }
.ground { position:absolute; left:0; right:0; bottom:0; height:200px; background:#24113a; }
.who { position:absolute; }
.reticle { position:absolute; width:180px; height:180px; border:8px solid #2bd46b; border-radius:50%; opacity:0;
  box-shadow:0 0 30px #2bd46b; }
.reticle::before, .reticle::after { content:""; position:absolute; background:#2bd46b; }
.reticle::before { left:50%; top:-30px; bottom:-30px; width:8px; margin-left:-4px; }
.reticle::after { top:50%; left:-30px; right:-30px; height:8px; margin-top:-4px; }
.tag { position:absolute; left:0; right:0; bottom:22px; text-align:center; opacity:0; }
.tag span { background:#2bd46b; color:#05210f; font-size:44px; padding:10px 28px; border-radius:999px; }
"""


def blink(cid, offs):
    return [[o, f'tl.to("#{cid}-eyes",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},@);'] for o in offs]


def bob(cid, off, dur, amp=8):
    reps = max(1, int(dur / 1.1))
    return [[off, f'tl.to("#{cid}",{{y:-{amp},duration:1.1,yoyo:true,repeat:{reps},ease:"sine.inOut"}},@);']]


def lineup_grid(pre, extra=""):
    cells = []
    for i, c in enumerate(LINEUP, 1):
        cells.append(f'<div class="cell" id="{pre}c{i}"><div class="num" id="{pre}n{i}">{i}</div>'
                     f'{character(f"{pre}k{i}", width=290, **c)}'
                     f'<div class="ok" id="{pre}ok{i}">&#10003;</div><div class="pill" id="{pre}p{i}">NEW JACKET</div></div>')
    return f'<div class="grid" id="{pre}g">{"".join(cells)}{extra}</div>'


scenes = []

# 0.0 suspect on CCTV - already on screen at frame 0 (thumbnail + hook)
js = blink("sus", [0.9, 2.1]) + bob("sus", 0.0, 2.8, 6) + [
    [0.0, 'tl.to("#tbar",{scaleX:0,duration:2.7,ease:"none"},@);'],
    [0.0, 'tl.to("#recdot",{opacity:.15,duration:.4,yoyo:true,repeat:5},@);'],
    [0.0, 'tl.to("#ccz",{scale:1.08,duration:2.8,ease:"sine.inOut",transformOrigin:"50% 80%"},@);'],
]
scenes.append({"at": 0.0, "kind": "custom", "sfx": "none", "js": js, "html":
    '<div class="label">MEMORIZE HIS FACE</div>'
    f'<div class="cctv"><div class="rec"><i id="recdot"></i>REC</div><div class="ts">CAM 04 &#183; 23:41</div>'
    f'<div id="ccz">{character("sus", width=560, **SUSPECT)}</div></div>'
    '<div class="timer"><i id="tbar"></i></div>'})

# 2.8 the lineup
js = [[0.0, 'tl.fromTo("#Lg .cell",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.3,stagger:.08,ease:"back.out(2)"},@);']]
for i, t in enumerate([3.75, 4.0, 4.44, 4.89], 1):
    js.append([t - 2.8, f'tl.to("#Ln{i}",{{scale:1.35,duration:.12,yoyo:true,repeat:1}},@);'])
for i in range(1, 5):
    js += blink(f"Lk{i}", [0.6 + i * 0.4, 2.95 - i * 0.1])
js.append([2.97, 'tl.fromTo("#stamp",{scale:2.4,opacity:0,rotation:-14},{scale:1,opacity:1,rotation:-8,duration:.2,ease:"power4.in"},@);'])
js.append([3.17, 'shake(@);'])
scenes.append({"at": 2.8, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label" id="Llab">WHICH ONE WAS IT?</div>' + lineup_grid("L", '<div class="stamp" id="stamp">LOCKED IN</div>')})

# 6.6 reveal: number 3
js = [[0.05, 'tl.to("#Rc1,#Rc2,#Rc4",{opacity:.25,duration:.25},@);'],
      [0.05, 'tl.to("#Rc3",{scale:1.06,borderColor:"#2bd46b",boxShadow:"0 0 50px #2bd46b",duration:.3,ease:"back.out(2)"},@);'],
      [0.15, 'tl.fromTo("#Rok3",{scale:0,opacity:0},{scale:1,opacity:1,duration:.3,ease:"back.out(3)"},@);'],
      [1.2, 'tl.fromTo("#Rp3",{y:40,opacity:0},{y:0,opacity:1,duration:.25,ease:"back.out(2)"},@);']]
js += blink("Rk3", [0.8, 2.3])
scenes.append({"at": 6.6, "kind": "custom", "sfx": "pop", "js": js, "html":
    '<div class="label">IT WAS NUMBER 3</div>' + lineup_grid("R")})

# 9.7 the jacket trap
js = [[0.0, 'tl.fromTo("#J1",{x:-500},{x:0,duration:.35,ease:"power3.out"},@);'],
      [0.0, 'tl.fromTo("#J2",{x:500},{x:0,duration:.35,ease:"power3.out"},@);'],
      [1.3, 'tl.fromTo("#Jneq",{scale:3,opacity:0},{scale:1,opacity:1,duration:.22,ease:"power4.in"},@);'],
      [1.52, 'shake(@);']] + blink("Jk1", [0.9, 2.6]) + blink("Jk2", [1.6])
scenes.append({"at": 9.7, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">YOU MATCHED THE JACKET</div><div class="vs">'
    f'<div class="card" id="J1">{character("Jk1", width=318, **SUSPECT)}<b>WITNESS SAW</b></div>'
    '<div class="neq" id="Jneq">&#8800;</div>'
    f'<div class="card" id="J2">{character("Jk2", width=318, **LINEUP[1])}<b>NUMBER 2</b></div></div>'})

scenes.append({"at": 13.1, "kind": "follow", "text": "ONE TEST LIKE THIS EVERY WEEK"})

# 15.6 the 1974 newscast on a retro TV
six = "".join(f'<div>{character(f"Tk{i}", width=118, grey=True, **c)}<span data-layout-ignore>{i + 1}</span></div>'
              for i, c in enumerate(LINEUP + CROWD[:2]))
js = [[0.0, 'tl.fromTo("#tv",{scale:.5,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:0,duration:.4,ease:"back.out(1.8)"},@);'],
      [0.0, 'tl.to("#live",{opacity:.2,duration:.35,yoyo:true,repeat:15},@);'],
      [2.8, 'tl.fromTo("#runner",{x:-260},{x:760,duration:1.9,ease:"none"},@);'],
      [2.8, 'tl.fromTo("#cap1",{opacity:0},{opacity:1,duration:.2},@);'],
      [4.7, 'tl.to("#runner,#cap1",{opacity:0,duration:.15},@);'],
      [4.8, 'tl.fromTo("#six",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},@);'],
      [4.8, 'tl.fromTo("#cap2",{opacity:0},{opacity:1,duration:.2},@);']]
scenes.append({"at": 15.6, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">1974 &#183; NEW YORK NEWSCAST</div>'
    '<div class="tv" id="tv"><div class="screen"><div class="live" id="live">LIVE</div>'
    '<div class="cap1" id="cap1">STAGED PURSE SNATCHING</div><div class="cap1" id="cap2" style="opacity:0">LINEUP OF SIX</div>'
    f'<div class="runner" id="runner">{character("Trun", width=220, grey=True, **CROWD[5])}</div>'
    f'<div class="six" id="six">{six}</div></div></div>'})

scenes.append({"at": 22.0, "kind": "counter", "from": 0, "to": 2000, "caption": "VIEWERS PHONED IN"})
scenes.append({"at": 24.2, "kind": "punch", "text": "WRONG", "sub": "MOST PICKED THE WRONG MAN"})

# 26.8 GTA-style crowd: spot the target
pos = [(90, 200, 180), (330, 200, 180), (570, 200, 180), (20, 380, 200), (310, 380, 200), (600, 380, 200)]
order = [0, 1, 2, 3, 4, 5]
who = "".join(f'<div class="who" id="W{i}" style="left:{x}px;top:{y}px">{character(f"Wk{i}", width=w, **CROWD[i])}</div>'
              for i, (x, y, w) in ((i, pos[i]) for i in order) if True)
palms = ('<svg class="sky" viewBox="0 0 820 200" preserveAspectRatio="none">'
         '<path d="M0 200 L0 120 L60 120 L60 70 L120 70 L120 140 L170 140 L170 40 L230 40 L230 110 L300 110 L300 150 '
         'L520 150 L520 60 L580 60 L580 100 L640 100 L640 30 L700 30 L700 120 L820 120 L820 200 Z" fill="#3a1252"/>'
         '<path d="M380 200 Q392 110 400 60 M400 60 Q350 40 320 70 M400 60 Q450 35 480 66 M400 60 Q370 70 350 110 '
         'M400 60 Q440 74 456 112" stroke="#1d0a2e" stroke-width="12" fill="none" stroke-linecap="round"/></svg>')
js = [[0.0, 'tl.fromTo("#city .who",{y:80,opacity:0},{y:0,opacity:1,duration:.3,stagger:.06,ease:"back.out(1.6)"},@);'],
      [2.85, 'tl.to("#W0,#W1,#W2,#W4,#W5",{opacity:.3,duration:.25},@);'],
      [2.85, 'tl.fromTo("#ret",{scale:2.2,opacity:0,rotation:90},{scale:1,opacity:1,rotation:0,duration:.35,ease:"power3.out"},@);'],
      [3.9, 'tl.fromTo("#tag",{y:40,opacity:0},{y:0,opacity:1,duration:.25,ease:"back.out(2)"},@);']]
for i in range(6):
    js += bob(f"W{i}", 0.4 + i * 0.13, 4.4, 5) + blink(f"Wk{i}", [1.0 + i * 0.4])
scenes.append({"at": 26.8, "kind": "custom", "sfx": "whoosh", "js": js, "html":
    '<div class="label">SPOT THE TARGET</div>'
    f'<div class="city" id="city"><div class="sun"></div>{palms}<div class="ground"></div>{who}'
    '<div class="reticle" id="ret" style="left:30px;top:397px"></div>'
    '<div class="tag" id="tag"><span>FACE, NOT JACKET</span></div></div>'})

scenes.append({"at": 31.8, "kind": "cta", "text": "SEND THIS", "sub": "TO THE FRIEND WHO NEVER FORGETS A FACE"})

out = Path(__file__).with_name("lineup_scenes.json")
out.write_text(json.dumps({"bgm_volume": 0.12, "css": CSS, "scenes": scenes}, indent=1), encoding="utf-8")
print(out)
