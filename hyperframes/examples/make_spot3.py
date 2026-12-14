"""Crime Scene: Spot the 3 Differences #1 -> spot3_scenes.json.

Built after the 13 Dec audit. Stayed-to-watch predicts views on this channel. The Shorts that open on a task
the viewer plays with their eyes kept the most: Spot the Suspect 74.6% / 1.5k / +3 subs, Say the Color 62.1%.
The talking-character openers kept 19-31%. In the niche, "spot the difference: can you find all 3?" Shorts
hit 47-62k this month. So frame 0 is the whole game: the challenge on top, both scenes, and a 7 s timer.

Layout: header 0-250, scene A at y=250, timer ring between, scene B at y=990, captions under it.
Differences (B vs A): the clock (9:00 -> 3:00), the window (closed -> open), a third muddy footprint on the rug.
Loop: on "follow", the circles hide and the timer resets to 7, so the last frame matches frame 0.
"""

import json
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
sys.path.insert(0, str(HF / "examples"))
from make_ep2 import CSS, GOLD, O, RED, THEME  # noqa: E402
from timing import word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000021"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
SECS = 7
PANEL_X, PANEL_A, PANEL_B, PW, PH = 40, 250, 990, 1000, 720
# difference -> (cx, cy, r) in scene coords, and the word that reveals it
HITS = {"clock": (470, 150, 100), "window": (185, 205, 150), "footprint": (520, 628, 72)}

CSS_S = CSS + """
.ttl { top:34px; left:20px; right:20px; }
.ttl h1 { font-size:84px; letter-spacing:0; white-space:nowrap; }
.ttl h2 { font-size:44px; margin-top:10px; white-space:nowrap; }
.panel { position:absolute; left:%(x)dpx; width:%(w)dpx; height:%(h)dpx; border:8px solid #111; border-radius:18px;
  overflow:hidden; box-shadow:0 10px 0 #000; box-sizing:content-box; margin-left:-8px; }
.hit { position:absolute; border:12px solid %(r)s; border-radius:50%%; box-shadow:0 0 0 5px #fff; opacity:0; }
#timer { position:absolute; left:50%%; margin-left:-80px; top:905px; width:160px; height:160px; border-radius:50%%;
  background:%(g)s; color:#111; font-size:104px; display:flex; align-items:center; justify-content:center;
  border:8px solid #111; box-shadow:0 8px 0 #000; box-sizing:border-box; }
#timer span { position:absolute; }
#tbar { position:absolute; left:140px; right:140px; top:226px; height:12px; border-radius:7px; background:%(g)s;
  transform-origin:0 50%%; }
#caps .cap { top:1735px; font-size:72px; }
""" % {"x": PANEL_X, "w": PW, "h": PH, "r": RED, "g": GOLD}


def foot(x: int, y: int, rot: int) -> str:
    return (f'<g transform="rotate({rot} {x} {y})"><ellipse cx="{x}" cy="{y - 14}" rx="22" ry="32" fill="#4a2e1a"/>'
            f'<ellipse cx="{x}" cy="{y + 30}" rx="17" ry="17" fill="#4a2e1a"/></g>')


def scene(b: bool) -> str:
    """The robbed study. b=True is the changed copy."""
    s = [f'<svg width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}">',
         '<rect width="1000" height="720" fill="#3b3352"/>',
         '<rect y="510" width="1000" height="210" fill="#6b4630"/>',
         *[f'<path d="M0 {y} H1000" stroke="#573826" stroke-width="5"/>' for y in (560, 620, 690)],
         f'<path d="M0 510 H1000" stroke="{O}" stroke-width="6"/>']
    # window (left): closed in A, the left sash swung open in B
    s += [f'<rect x="60" y="70" width="250" height="270" fill="#0b1433" stroke="{O}" stroke-width="10"/>',
          '<circle cx="250" cy="125" r="26" fill="#ffe9a8"/>']
    if b:
        s += [f'<polygon points="60,70 10,95 10,315 60,340" fill="#6d84b8" stroke="{O}" stroke-width="8"/>',
              f'<path d="M185 70 V340" stroke="{O}" stroke-width="8"/>',
              f'<rect x="185" y="70" width="125" height="270" fill="#6d84b8" opacity=".55"/>']
    else:
        s += [f'<rect x="60" y="70" width="250" height="270" fill="#6d84b8" opacity=".55"/>',
              f'<path d="M185 70 V340 M60 205 H310" stroke="{O}" stroke-width="8"/>']
    s += [f'<rect x="40" y="55" width="290" height="22" fill="#8a2f45" stroke="{O}" stroke-width="5"/>']
    # wall clock (centre): 9:00 in A, 3:00 in B
    hx = 420 if not b else 520
    s += [f'<circle cx="470" cy="150" r="72" fill="#f4f1ea" stroke="{O}" stroke-width="9"/>',
          *[f'<circle cx="{470 + 58 * dx}" cy="{150 + 58 * dy}" r="6" fill="#111"/>'
            for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))],
          f'<path d="M470 150 V92" stroke="#111" stroke-width="9" stroke-linecap="round"/>',
          f'<path d="M470 150 H{hx}" stroke="{RED}" stroke-width="13" stroke-linecap="round"/>',
          '<circle cx="470" cy="150" r="9" fill="#111"/>']
    # painting (right), same in both
    s += [f'<rect x="640" y="70" width="290" height="210" fill="#7ab8ff" stroke="#c8a03a" stroke-width="18"/>',
          '<polygon points="660,262 740,150 800,220 850,170 912,262" fill="#2f6b4a"/>',
          '<circle cx="870" cy="120" r="22" fill="#ffd23f"/>']
    # desk and lamp (left), open safe (right), knocked-over vase
    s += [f'<rect x="70" y="400" width="300" height="30" fill="#8a5a3a" stroke="{O}" stroke-width="6"/>',
          f'<rect x="90" y="430" width="24" height="110" fill="#8a5a3a" stroke="{O}" stroke-width="5"/>',
          f'<rect x="326" y="430" width="24" height="110" fill="#8a5a3a" stroke="{O}" stroke-width="5"/>',
          f'<path d="M335 400 V330 M305 330 L365 330 L350 290 L320 290 Z" stroke="{O}" stroke-width="6" fill="#ffd23f"/>',
          f'<rect x="700" y="340" width="230" height="250" rx="12" fill="#5c6270" stroke="{O}" stroke-width="8"/>',
          f'<rect x="725" y="365" width="180" height="200" fill="#1a1a22"/>',
          f'<polygon points="700,340 620,370 620,610 700,590" fill="#7d8494" stroke="{O}" stroke-width="7"/>',
          '<circle cx="650" cy="480" r="16" fill="#c8a03a"/>',
          *[f'<circle cx="{x}" cy="{y}" r="15" fill="#ffd23f" stroke="{O}" stroke-width="4"/>'
            for x, y in ((760, 640), (800, 660), (845, 645))],
          f'<g transform="rotate(80 260 600)"><path d="M240 560 Q220 610 245 650 H285 Q310 610 290 560 Z" '
          f'fill="#4fa3a5" stroke="{O}" stroke-width="6"/></g>']
    # rug with muddy footprints: two in A, three in B
    s += [f'<ellipse cx="450" cy="630" rx="210" ry="62" fill="#9c2f3f" stroke="{O}" stroke-width="6"/>',
          foot(310, 640, 70), foot(410, 615, 70)] + ([foot(520, 632, 70)] if b else [])
    # police tape across the bottom-right corner
    s += ['<g transform="rotate(-10 800 660)"><rect x="590" y="636" width="430" height="50" fill="#ffd23f" '
          f'stroke="{O}" stroke-width="5"/><text x="790" y="672" text-anchor="middle" font-size="28" font-weight="900" '
          'fill="#111">DO NOT CROSS</text></g>']
    return "".join(s) + "</svg>"


def hit_divs(hits: dict) -> str:
    h = ""
    for name, (cx, cy, r) in hits.items():
        for tag, top in (("a", PANEL_A), ("b", PANEL_B)):
            h += (f'<div class="hit" id="h{name}{tag}" style="left:{PANEL_X + cx - r}px;top:{top + cy - r}px;'
                  f'width:{2 * r}px;height:{2 * r}px;box-sizing:border-box"></div>')
    return h


def build(task: Path, out: Path, scene_fn=None, hits: dict | None = None) -> Path:
    """Shared by later Spot the Difference Shorts: pass their own scene(b) and {word: (cx, cy, r)}."""
    scene_fn, hits = scene_fn or scene, hits or HITS
    lines = json.loads((task / "lines.json").read_text(encoding="utf-8"))
    assert len(lines) == 6, len(lines)
    srt = task / "subtitle.srt"
    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    pop = 'tl.fromTo("%s",{scale:1.25},{scale:1,duration:.3,ease:"back.out(3)",immediateRender:false},@);'

    t_go = lines[1]["end"]
    assert lines[2]["start"] >= t_go + SECS, "pause after 'Go' must cover the countdown"
    for n in range(SECS - 1, -1, -1):
        t = t_go + (SECS - n)
        add(t, f'tl.set("#tm{n + 1}",{{opacity:0}},@);tl.set("#tm{n}",{{opacity:1}},@);')
        add(t, pop % "#timer")
    add(t_go, f'tl.fromTo("#tbar",{{scaleX:1}},{{scaleX:0,duration:{SECS},ease:"none",immediateRender:false}},@);')

    for name in hits:
        t = word_time(srt, name)
        for tag in "ab":
            add(t, f'tl.set("#h{name}{tag}",{{opacity:1}},@);')
            add(t, pop % f"#h{name}{tag}")

    t_back = word_time(srt, "follow")  # reset to the frame-0 look so the loop is seamless
    for name in hits:
        for tag in "ab":
            add(t_back, f'tl.set("#h{name}{tag}",{{opacity:0}},@);')
    add(t_back, 'tl.set("#tm0",{opacity:0},@);tl.set("#tm7",{opacity:1},@);tl.set("#tbar",{scaleX:1},@);')
    add(t_back, pop % "#timer")

    js.sort(key=lambda x: x[0])
    html = ('<div class="view" id="V0"><svg class="bg" width="1080" height="1920"><rect width="1080" height="1920" '
            'fill="#1b1530"/></svg>'
            '<div class="ttl"><h1>SPOT 3 DIFFERENCES</h1><h2>CAN YOU FIND ALL 3 IN 7 SECONDS?</h2></div>'
            '<div id="tbar"></div>'
            f'<div class="panel" style="top:{PANEL_A}px">{scene_fn(False)}</div>'
            f'<div class="panel" style="top:{PANEL_B}px">{scene_fn(True)}</div>'
            + hit_divs(hits)
            + '<div id="timer">' + "".join(f'<span id="tm{n}" style="opacity:{int(n == SECS)}">{n}</span>'
                                           for n in range(SECS, -1, -1)) + "</div></div>")
    spec = {"bgm_volume": 0.10, "theme": THEME, "css": CSS_S,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js, "html": html}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK, Path(__file__).with_name("spot3_scenes.json")))
