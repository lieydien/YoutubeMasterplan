"""Scene list for "Case #6: Who Killed the Ice Cream Man?" -> icecream_scenes.json.

Same numbered whodunit with the follow hook (series.py): frame 0 is a sunny park in a heatwave with the ice cream
man face down by his van, a lake with ducks swimming on it, four suspect tokens and the "CASE #6" tag; one card per
suspect; after "Comment A, B, C or D" the "CASE #5 SOLVED" card shows yesterday's culprit, then back to frame 0 on
"follow". The answer is never shown.
"""

import json
import math
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_lighthouse  # noqa: E402
from anim import blink, loop_bob  # noqa: E402
from characters import character  # noqa: E402
from series import SERIES_CSS, case_tag, reveal_card, reveal_js  # noqa: E402
from timing import audio_len, word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000016"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
CASE_NO = 6
GOLD = "#ffd23f"
SHIRT = "#f4f1ea"

# letter, role, (word, nth) that cues the card, colour, character, full alibi
SUS = [
    ("A", "LIFEGUARD", ("lifeguard", 1), "#ff7a59",
     dict(skin="tan", hair="buzz", hair_color="#5a3a1a", brows="flat", beard="none", shades=True, jacket="#d8322a",
          shirt=SHIRT), "I was at the beach all day."),
    ("B", "GARDENER", ("gardener", 1), "#8fe07a",
     dict(skin="light", hair="cap", hair_color="#3a2a1a", brows="raised", beard="full", jacket="#4a7a3a", shirt=SHIRT),
     "I was watering my roses at home."),
    ("C", "POSTMAN", ("postman", 1), "#7ab8ff",
     dict(skin="dark", hair="slick", hair_color="#111", brows="flat", beard="stubble", jacket="#2a4f8a", shirt=SHIRT),
     "I was delivering letters."),
    ("D", "NEPHEW", ("nephew", 1), "#c79bff",
     dict(skin="brown", hair="curly", hair_color="#1a120e", brows="raised", beard="none", jacket="#e07a2a", shirt=SHIRT),
     "I was ice skating on the park lake all afternoon."),
]

THEME = {"bg1": "#0e2240", "bg2": "#163259", "blob1": "#1f4f8a", "blob2": "#2a6fae", "blob3": "#183d6b",
         "accent": "#ff5a5a", "accent2": "#7ab8ff", "accent3": GOLD, "box": "#0a1020"}

CSS = """
.inner { left:0; right:0; top:0; height:1920px; display:block; text-align:left; }
#bar { display:none; }
#caps .cap { top:1125px; }
.view { position:absolute; inset:0; }
#scene { position:absolute; left:0; top:0; }
#ttl { position:absolute; left:90px; right:220px; top:150px; text-align:left; font-size:60px; line-height:1.04; color:#fff;
  text-shadow:0 6px 0 #000; }
#ttl b { color:%(g)s; }
#clock { position:absolute; right:110px; top:150px; width:110px; height:110px; border-radius:50%%; background:%(g)s; color:#111;
  font-size:72px; display:flex; align-items:center; justify-content:center; box-shadow:0 8px 0 #000, 0 0 0 8px #0a1020; }
#clock span { position:absolute; }
#stamp { position:absolute; left:90px; top:300px; transform:rotate(-2deg); white-space:nowrap; padding:6px 20px; font-size:38px;
  border:6px solid #ff5a5a; color:#ff5a5a; background:rgba(10,16,32,.92); border-radius:10px; }
.toks { position:absolute; left:90px; top:1370px; display:flex; gap:18px; }
.tk { position:relative; width:190px; text-align:center; }
.tk .face { width:190px; height:210px; border-radius:22px; overflow:hidden; border:6px solid #fff; box-sizing:border-box;
  background:#14203f; box-shadow:0 6px 0 #000; display:flex; align-items:flex-end; justify-content:center; }
.tk .face svg { flex:none; }
.tk i { position:absolute; left:-8px; top:-12px; width:54px; height:54px; border-radius:50%%; border:4px solid #fff; color:#111;
  font-style:normal; font-size:34px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 0 #000; z-index:2; }
.tk span { display:inline-block; margin-top:8px; padding:2px 10px; border-radius:10px; background:#0a1020; font-size:24px;
  letter-spacing:1px; color:#fff; white-space:nowrap; }
.cardw { position:absolute; left:90px; right:90px; top:170px; height:980px; }
.hd { position:absolute; left:0; right:0; top:0; display:flex; align-items:center; justify-content:center; gap:22px;
  font-size:66px; color:#fff; text-shadow:0 8px 0 #000; white-space:nowrap; }
.hd i { font-style:normal; width:110px; height:110px; flex:none; border-radius:50%%; border:6px solid #fff; color:#111;
  display:flex; align-items:center; justify-content:center; font-size:70px; text-shadow:none; box-shadow:0 8px 0 #000; }
.fbust { position:absolute; left:50%%; top:150px; width:540px; margin-left:-270px; }
.say { position:absolute; left:10px; right:10px; top:770px; background:#fff; color:#111; font-size:50px; line-height:1.15;
  text-align:center; padding:18px 24px; border-radius:26px; border:6px solid #111; box-shadow:0 10px 0 #000; }
""" % {"g": GOLD} + SERIES_CSS


def scene_svg() -> str:
    W, H = 1080, 1920
    O = "#1a1a2a"
    rays = "".join(f'<path d="M900 580 L{900 + 110 * math.cos(a / 8 * math.tau):.0f} {580 + 110 * math.sin(a / 8 * math.tau):.0f}" '
                   f'stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/>' for a in range(8))
    p = [f'<svg id="scene" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#8fd3f4"/>',
         '<rect y="0" width="1080" height="480" fill="#12305a"/>',
         # blazing sun (rays shimmer in whole cycles)
         f'<g class="star1">{rays}</g>',
         f'<circle id="sun" cx="900" cy="580" r="62" fill="#ffd23f" stroke="#f5a623" stroke-width="8"/>',
         # grass, path
         f'<path d="M0 860 C300 830 700 840 1080 870 V{H} H0 Z" fill="#6cbf4f"/>',
         f'<path d="M0 1250 H1080 V{H} H0 Z" fill="#5aa840"/>',
         # big thermometer on a post, nearly full
         f'<rect x="96" y="560" width="14" height="330" fill="#6e4528"/>',
         f'<rect x="70" y="520" width="66" height="250" rx="33" fill="#f4f1ea" stroke="{O}" stroke-width="7"/>',
         '<rect x="92" y="548" width="22" height="200" rx="11" fill="#e8322a"/>',
         f'<circle cx="103" cy="770" r="40" fill="#e8322a" stroke="{O}" stroke-width="7"/>',
         # the lake: open water with ripples and swimming ducks (plainly not frozen)
         f'<ellipse id="lake" cx="330" cy="985" rx="200" ry="62" fill="#3fa7d6" stroke="#2a7fae" stroke-width="7"/>',
         *[f'<path d="M{x} {y} q18 -9 36 0" stroke="#bfe8f8" stroke-width="5" fill="none"/>'
           for x, y in ((210, 980), (300, 1010), (400, 965))],
         '<g id="ducks">'
         + "".join(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="26" ry="15" fill="#ffd23f" stroke="{O}" '
                   f'stroke-width="4"/><circle cx="20" cy="-16" r="11" fill="#ffd23f" stroke="{O}" stroke-width="4"/>'
                   f'<path d="M30 -16 l12 4 l-12 4 Z" fill="#ff8a2a"/></g>' for x, y in ((280, 960), (380, 990)))
         + '</g>',
         # ice cream van
         f'<rect x="620" y="880" width="380" height="200" rx="26" fill="#f4f1ea" stroke="{O}" stroke-width="8"/>',
         '<rect x="620" y="1010" width="380" height="26" fill="#ff7ab0"/>',
         f'<rect x="660" y="910" width="170" height="80" rx="10" fill="#8fd3f4" stroke="{O}" stroke-width="6"/>',
         f'<path d="M800 880 L820 800 L860 800 L880 880 Z" fill="#f5c58a" stroke="{O}" stroke-width="6"/>',
         f'<circle cx="840" cy="790" r="36" fill="#ff7ab0" stroke="{O}" stroke-width="6"/>',
         *[f'<circle cx="{x}" cy="1084" r="36" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>' for x in (700, 920)],
         ]
    # the ice cream man, face down on the grass (cartoon, no blood), a dropped cone melting by his hand
    p.append('<g id="body" transform="translate(560 1180) rotate(-4)">'
             '<ellipse cx="0" cy="56" rx="230" ry="28" fill="#3e7a2e" opacity=".55"/>'
             f'<rect x="40" y="-6" width="170" height="34" rx="16" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>'
             f'<rect x="40" y="24" width="170" height="30" rx="15" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>'
             f'<rect x="-110" y="-22" width="170" height="84" rx="34" fill="#f4f1ea" stroke="{O}" stroke-width="7"/>'
             f'<path d="M-90 -16 L-200 30" stroke="#f4f1ea" stroke-width="30" stroke-linecap="round"/>'
             f'<circle cx="-208" cy="34" r="18" fill="#f0c4a0" stroke="{O}" stroke-width="5"/>'
             f'<circle cx="-150" cy="18" r="46" fill="#7a4a2a" stroke="{O}" stroke-width="7"/>'
             f'<path d="M-196 6 Q-150 -40 -104 6 Z" fill="#ff7ab0" stroke="{O}" stroke-width="5"/>'
             f'<path d="M-262 70 L-240 20 L-218 70 Z" fill="#f5c58a" stroke="{O}" stroke-width="5"/>'
             '<ellipse cx="-240" cy="80" rx="40" ry="12" fill="#ffd0e4"/>'
             '</g>')
    p.append("</svg>")
    return "".join(p)


def tick_times(srt: Path) -> list[float]:
    """3-2-1 from "who's", then "?" just after "comment" (frame 0 shows "?" too, so the loop matches)."""
    t = word_time(srt, "who's")
    return [round(t, 3), round(t + 0.5, 3), round(t + 1.0, 3), round(word_time(srt, "comment") + 0.55, 3)]


def scene_view() -> str:
    clock = '<div id="clock">' + "".join(
        f'<span id="d{i}" style="opacity:{1 if i == 3 else 0}">{v}</span>' for i, v in enumerate(["3", "2", "1", "?"])) + "</div>"
    toks = "".join(
        f'<div class="tk" id="tk{L}"><i style="background:{col}">{L}</i><div class="face">{character(f"t{L}", width=250, **ch)}</div>'
        f'<span>{role}</span></div>' for L, role, _w, col, ch, _a in SUS)
    return ('<div class="view" id="S">' + scene_svg()
            + '<div id="ttl">WHO KILLED THE <b>ICE CREAM MAN?</b></div>' + clock
            + '<div id="stamp">HEATWAVE 34&deg;C &middot; KILLED 3 PM</div>' + case_tag(CASE_NO)
            + f'<div class="toks">{toks}</div></div>')


def cards() -> str:
    out = ""
    for L, role, _w, col, ch, full in SUS:
        out += (f'<div class="view" id="F{L}" style="opacity:0"><div class="cardw"><div class="hd"><i style="background:{col}">{L}</i>THE {role}</div>'
                f'<div class="fbust" id="fb{L}">{character(f"f{L}", width=540, **ch)}</div>'
                f'<div class="say" id="sy{L}">&ldquo;{full}&rdquo;</div></div></div>')
    return out


def previous_case() -> str:
    """Case #5 (Lighthouse): the answer was C, the cook."""
    _L, role, _w, col, ch, _a = make_lighthouse.SUS[2]
    return reveal_card(CASE_NO - 1, role, col, ch)


def build(srt: Path, out: Path) -> Path:
    T = lambda w, n=1: word_time(srt, w, n)  # noqa: E731
    end = audio_len(srt) + 0.5  # mpt_hf: total = audio + 0.5
    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    pop = 'tl.fromTo("#%s",{scale:1.25},{scale:1,duration:.22,ease:"back.out(2.5)",immediateRender:false},@);'

    def cut(t, hide, show):
        add(t, f'tl.set("#{hide}",{{opacity:0}},@);')
        add(t, f'tl.set("#{show}",{{opacity:1}},@);')

    # stars twinkle in whole dim-bright cycles ending at `end` (odd repeat -> back to full)
    n = max(2, round(end / 1.1) // 2 * 2)
    add(0, f'tl.to(".star1",{{opacity:.3,duration:{math.floor(end / n * 1e4) / 1e4},yoyo:true,repeat:{n - 1},ease:"sine.inOut"}},@);')
    add(T("hottest"), pop % "stamp")
    prev = "S"
    for L, _r, (word, nth), *_ in SUS:
        t = T(word, nth)
        cut(t, prev, f"F{L}")
        add(t, pop % f"fb{L}")
        add(t + 0.12, 'tl.fromTo("#sy%s",{y:60,opacity:0},{y:0,opacity:1,duration:.22,ease:"back.out(2)",immediateRender:false},@);' % L)
        js.extend([[round(t + 0.7, 3), l] for _o, l in blink(f"f{L}", [0])])
        prev = f"F{L}"
    # back to the scene on "who's": the stamp pulses then the countdown
    tw = T("who's")
    cut(tw, prev, "S")
    add(tw, pop % "S")
    add(tw + 0.1, 'tl.to("#stamp",{opacity:.35,duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"},@);')
    last = 3
    for i, t in enumerate(tick_times(srt)):
        add(t, f'tl.set("#d{last}",{{opacity:0}},@);tl.set("#d{i}",{{opacity:1}},@);')
        add(t, pop % "clock")
        last = i
    # follow hook: yesterday's answer, then back to frame 0 on "follow"
    js.extend(reveal_js(T("yesterday's"), T("follow"), "S"))
    js.extend([[round(T("yesterday's") + 0.6, 3), l] for _o, l in blink("rv", [0])])
    for i, (L, *_r) in enumerate(SUS):
        js.extend(loop_bob(f"tk{L}", 0.2 + 0.25 * i, end - 0.1, amp=5))
        js.extend([[round(1.0 + 0.6 * i + o, 3), l] for o, l in blink(f"t{L}", [0])])

    js.sort(key=lambda x: x[0])
    spec = {"bgm_volume": 0.12, "theme": THEME, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js,
                        "html": scene_view() + cards() + previous_case()}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("icecream_scenes.json")))
