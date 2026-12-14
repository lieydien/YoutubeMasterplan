"""Spot the Suspect #3: "Memorize His Face" -> suspect3_scenes.json.

Built after the 13 Dec audit. The best Short on the channel, the first Spot the Suspect (VoGL3elHsjQ, make_lineup.py),
kept 74.6% of viewers, got 1.5k views and the channel's only new subscribers. This one keeps its shape and pace:
frame 0 is "MEMORIZE HIS FACE" over a CCTV still, then a 4-man line-up, "lock it in", and the reveal with a trap.
Trap: number 3 wears the suspect's gold chain, earring and blue jacket but has a different face (clean-shaven, narrow
jaw, close eyes). Number 4 is the suspect: same face (full beard, moustache, wide jaw, wide-set eyes), new grey
jacket, no chain, no earring. Loop: on "follow" it cuts back to V0, which matches frame 0.
"""

import json
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
from characters import character  # noqa: E402
from timing import word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000022"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD, GREEN = "#ffd23f", "#2bd46b"

FACE = dict(skin="light", hair="buzz", hair_color="#3a2418", brows="angry", beard="full", mustache=True,
            jaw=1.12, eye_gap=7)
SUSPECT = dict(FACE, earring=True, chain=True, jacket="#2d6cdf")
LINEUP = [
    dict(skin="light", hair="slick", hair_color="#3a2418", brows="flat", beard="stubble", jacket="#2f8f5b", jaw=1.0),
    dict(skin="light", hair="buzz", hair_color="#3a2418", brows="raised", beard="full", jacket="#d23a3a",
         jaw=0.95, eye_gap=-3),
    dict(skin="light", hair="buzz", hair_color="#3a2418", brows="angry", beard="none", earring=True, chain=True,
         jacket="#2d6cdf", jaw=0.92, eye_gap=-4),                                    # 3 = the trap: his chain + jacket
    dict(FACE, jacket="#6b6f7a", shirt="#222831"),                                   # 4 = the suspect
]
ANSWER, TRAP = 4, 3

CSS = """
.inner { left:0; right:0; top:0; height:1920px; display:block; text-align:left; }
#bar { display:none; }
#caps .cap { top:1560px; }
.view { position:absolute; inset:0; }
.lab { position:absolute; left:0; right:0; top:150px; text-align:center; font-size:96px; color:%(g)s;
  text-shadow:0 8px 0 #000; white-space:nowrap; }
.cctv { position:absolute; left:110px; top:300px; width:860px; height:920px; border-radius:30px; overflow:hidden;
  background:radial-gradient(circle at 50%% 40%%, #3a4a5c 0%%, #141b26 75%%); border:8px solid #18e0ff;
  box-shadow:0 0 50px rgba(24,224,255,.6); display:flex; align-items:flex-end; justify-content:center; }
.cctv::after { content:""; position:absolute; inset:0; opacity:.18;
  background:repeating-linear-gradient(0deg,#fff 0 2px,transparent 2px 6px); }
.rec { position:absolute; left:28px; top:24px; font-size:40px; color:#fff; display:flex; align-items:center; gap:12px; z-index:2; }
.rec i { width:26px; height:26px; border-radius:50%%; background:#ff3040; display:inline-block; }
.ts { position:absolute; right:28px; top:28px; font-size:32px; color:#cfe; z-index:2; }
.tmr { position:absolute; left:110px; top:1250px; width:876px; height:20px; border-radius:10px;
  background:rgba(255,255,255,.15); overflow:hidden; }
.tmr i { display:block; height:100%%; background:%(g)s; transform-origin:left center; }
.cell { position:absolute; width:480px; height:590px; border-radius:24px; overflow:hidden; display:flex;
  align-items:flex-end; justify-content:center; border:7px solid rgba(255,255,255,.3); box-sizing:border-box;
  background:repeating-linear-gradient(180deg,#5d6f86 0 2px,#3a4658 2px 56px); }
.num { position:absolute; left:16px; top:14px; width:84px; height:84px; border-radius:18px; background:#fff;
  color:#111; font-size:64px; display:flex; align-items:center; justify-content:center; box-shadow:0 6px 0 #000; z-index:2; }
.ok { position:absolute; right:16px; top:14px; width:96px; height:96px; border-radius:50%%; background:%(gr)s; color:#fff;
  font-size:68px; display:flex; align-items:center; justify-content:center; opacity:0; z-index:2; }
.lock { position:absolute; left:50%%; top:660px; margin-left:-290px; width:580px; height:150px; border:12px solid #ff4d6d;
  color:#ff4d6d; font-size:96px; display:flex; align-items:center; justify-content:center; border-radius:20px;
  background:rgba(11,4,24,.85); opacity:0; transform:rotate(-8deg); box-sizing:border-box; z-index:3; }
.card { position:absolute; top:330px; width:480px; border-radius:26px; overflow:hidden; background:#3a4658;
  border:7px solid #fff; text-align:center; }
.card b { display:block; font-size:42px; color:#fff; padding:16px 0; background:#0b0418; }
.neq { position:absolute; left:0; right:0; top:600px; text-align:center; font-size:170px; color:%(g)s;
  text-shadow:0 10px 0 #000; }
.tip { position:absolute; left:0; right:0; top:1110px; text-align:center; }
.tip span { display:inline-block; padding:14px 34px; border-radius:999px; background:%(gr)s; color:#05210f;
  font-size:54px; border:6px solid #111; box-shadow:0 8px 0 #000; }
""" % {"g": GOLD, "gr": GREEN}

CELLS = [(45, 290), (555, 290), (45, 900), (555, 900)]


def views() -> str:
    v0 = ('<div class="view" id="V0"><div class="lab">MEMORIZE HIS FACE</div>'
          '<div class="cctv"><div class="rec"><i id="recdot"></i>REC</div><div class="ts">CAM 07 &#183; 02:13</div>'
          f'{character("sus", width=760, **SUSPECT)}</div><div class="tmr"><i id="tbar"></i></div></div>')
    cells = "".join(
        f'<div class="cell" id="cell{i}" style="left:{x}px;top:{y}px"><div class="num">{i}</div>'
        f'{character(f"L{i}", width=460, **c)}<div class="ok" id="ok{i}">&#10003;</div></div>'
        for i, ((x, y), c) in enumerate(zip(CELLS, LINEUP), 1))
    v1 = ('<div class="view" id="V1" style="opacity:0"><div class="lab" id="q1">WHICH ONE WAS IT?</div>'
          f'<div class="lab" id="q2" style="opacity:0">IT WAS NUMBER {ANSWER}</div>{cells}'
          '<div class="lock" id="lock">LOCKED IN</div></div>')
    v2 = ('<div class="view" id="V2" style="opacity:0"><div class="lab" style="font-size:80px">YOU MATCHED THE CHAIN</div>'
          f'<div class="card" style="left:40px">{character("Js", width=466, **SUSPECT)}<b>WITNESS SAW</b></div>'
          f'<div class="card" style="left:560px">{character("Jt", width=466, **LINEUP[TRAP - 1])}<b>NUMBER {TRAP}</b></div>'
          '<div class="neq">&#8800;</div><div class="tip"><span>WATCH THE FACE, NOT THE BLING</span></div></div>')
    return v0 + v1 + v2


def build(task: Path, out: Path) -> Path:
    lines = json.loads((task / "lines.json").read_text(encoding="utf-8"))
    assert len(lines) == 6, len(lines)
    srt = task / "subtitle.srt"
    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    pop = 'tl.fromTo("%s",{scale:1.25},{scale:1,duration:.3,ease:"back.out(3)",immediateRender:false},@);'
    cut = lambda t, a, b: (add(t, f'tl.set("#{a}",{{opacity:0}},@);tl.set("#{b}",{{opacity:1}},@);'),  # noqa: E731
                           add(t, pop % f"#{b}"))

    t_line = lines[1]["start"]
    add(0.0, f'tl.to("#tbar",{{scaleX:0,duration:{t_line - 0.1:.2f},ease:"none"}},@);')
    add(0.0, 'tl.to("#recdot",{opacity:.15,duration:.4,yoyo:true,repeat:5},@);')
    for t in (0.9, 2.2):
        add(t, 'tl.to("#sus-eyes",{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1},@);')

    cut(t_line, "V0", "V1")
    for n, (word, nth) in enumerate((("one", 2), ("two", 1), ("three", 1), ("four", 1)), 1):
        t = word_time(srt, word, nth)
        assert lines[1]["start"] <= t <= lines[1]["end"], (word, t)
        add(t, f'tl.fromTo("#cell{n}",{{scale:1.08}},{{scale:1,duration:.25,ease:"power3.out",immediateRender:false}},@);')
        add(t, f'tl.to("#L{n}-eyes",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1}},@);')
    t_lock = lines[2]["start"] + 0.25
    add(t_lock, 'tl.set("#lock",{opacity:1},@);')
    add(t_lock, 'tl.fromTo("#lock",{scale:2.2,rotation:-14},{scale:1,rotation:-8,duration:.2,ease:"power4.in",'
                'immediateRender:false},@);')

    t_rev = word_time(srt, "four", 2)
    assert lines[3]["start"] <= t_rev <= lines[3]["end"]
    add(t_rev, 'tl.set("#lock",{opacity:0},@);tl.set("#q1",{opacity:0},@);tl.set("#q2",{opacity:1},@);')
    others = ",".join(f"#cell{i}" for i in range(1, 5) if i != ANSWER)
    add(t_rev, f'tl.to("{others}",{{opacity:.25,duration:.25}},@);')
    add(t_rev, f'tl.to("#cell{ANSWER}",{{borderColor:"{GREEN}",boxShadow:"0 0 60px {GREEN}",duration:.25}},@);')
    add(t_rev, f'tl.set("#ok{ANSWER}",{{opacity:1}},@);')
    add(t_rev, pop % f"#ok{ANSWER}")

    cut(lines[4]["start"], "V1", "V2")
    for t in (lines[4]["start"] + 0.8, lines[4]["start"] + 2.0):
        add(t, 'tl.to("#Js-eyes,#Jt-eyes",{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,repeat:1},@);')

    t_back = word_time(srt, "follow")
    add(t_back, 'tl.set("#tbar",{scaleX:1},@);')
    cut(t_back, "V2", "V0")

    js.sort(key=lambda x: x[0])
    spec = {"bgm_volume": 0.10, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js, "html": views()}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK, Path(__file__).with_name("suspect3_scenes.json")))
