"""Scene list for "Case #5: Who Killed the Lighthouse Keeper?" -> lighthouse_scenes.json.

Same scene-first whodunit as the Skier/Painter (frame 0 = the crime scene with the clue drawn in, suspect tokens,
a card per suspect, back to frame 0), plus the follow hook from spec 2026-12-05:
- a "CASE #5 · NEW CASE DAILY" tag on frame 0;
- after "Comment A, B, C or D" a "CASE #4 SOLVED" card with yesterday's culprit (the Painter's neighbour),
  then back to frame 0 on "follow", so today's answer only arrives in tomorrow's case.
Clue: the whole island lost power at 8 and the keeper was killed at 9; one alibi needs electricity.
The answer is never shown.
"""

import json
import math
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_painter  # noqa: E402
from anim import blink, loop_bob  # noqa: E402
from characters import character  # noqa: E402
from series import SERIES_CSS, case_tag, reveal_card, reveal_js  # noqa: E402
from timing import audio_len, word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000015"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
CASE_NO = 5
GOLD = "#ffd23f"
SHIRT = "#f4f1ea"

# letter, role, (word, nth) that cues the card, colour, character, full alibi
SUS = [
    ("A", "SAILOR", ("sailor", 1), "#7ab8ff",
     dict(skin="light", hair="buzz", hair_color="#8a6a3a", brows="flat", beard="full", jacket="#1f3a6b", shirt=SHIRT),
     "I was fixing my boat by torchlight."),
    ("B", "FISHERMAN", ("fisherman", 1), "#ffb35a",
     dict(skin="tan", hair="cap", hair_color="#2a1c16", brows="raised", beard="stubble", jacket="#c8962a", shirt=SHIRT),
     "I was asleep in my cabin."),
    ("C", "COOK", ("cook", 1), "#ff6b8a",
     dict(skin="brown", hair="slick", hair_color="#1a120e", brows="flat", beard="none", mustache=True, jacket="#dcd6ca",
          shirt=SHIRT), "I was watching the football on my big TV from eight till nine."),
    ("D", "COUSIN", ("cousin", 1), "#5be3c8",
     dict(skin="dark", hair="curly", hair_color="#111", brows="raised", beard="none", earring=True, jacket="#6b3a8a",
          shirt=SHIRT), "I was reading by candlelight."),
]

THEME = {"bg1": "#0b1226", "bg2": "#14203f", "blob1": "#1f3a6b", "blob2": "#2a4f8a", "blob3": "#16294f",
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


def _stars(n: int) -> str:
    """n stars in the night sky band (x 40-1040, y 500-860)."""
    return "".join(f'<circle cx="{40 + (i * 157) % 1000}" cy="{500 + (i * 89) % 360}" r="{3 + i % 3}"/>' for i in range(n))


def scene_svg() -> str:
    W, H = 1080, 1920
    O = "#0a0f1e"
    p = [f'<svg id="scene" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#0b1433"/>',
         '<rect y="0" width="1080" height="480" fill="#0a1020"/>',
         '<circle cx="960" cy="560" r="44" fill="#f4f1ea" opacity=".9"/>',
         '<g class="star1" fill="#fff">' + _stars(14) + '</g>',
         # sea, then the rocky island in front
         '<rect y="900" width="1080" height="200" fill="#16294f"/>',
         *[f'<path d="M{x} {y} q30 -14 60 0" stroke="#2a4f8a" stroke-width="6" fill="none"/>'
           for x, y in ((520, 950), (760, 1000), (900, 940), (600, 1060))],
         f'<path d="M0 1080 C200 1040 420 1050 600 1090 C780 1120 940 1090 1080 1100 V{H} H0 Z" fill="#3a4a3a"/>',
         f'<path d="M0 1240 H1080 V{H} H0 Z" fill="#2f3d30"/>',
         # lighthouse: striped tower, DARK lamp room, door at the bottom
         f'<path d="M170 1120 L205 600 L335 600 L370 1120 Z" fill="#f4f1ea" stroke="{O}" stroke-width="8"/>',
         *[f'<path d="M{176 + i * 4} {y} L{364 - i * 4} {y} L{360 - i * 4} {y - 70} L{180 + i * 4} {y - 70} Z" fill="#d8322a"/>'
           for i, y in ((0, 1060), (4, 880), (8, 700))],
         f'<rect x="190" y="580" width="160" height="26" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>',
         f'<rect id="lamp" x="210" y="490" width="120" height="92" fill="#1d2440" stroke="#f4f1ea" stroke-width="8"/>',
         f'<path d="M230 500 L230 572 M270 500 L270 572 M310 500 L310 572" stroke="#3a456e" stroke-width="5"/>',
         f'<path d="M196 492 L270 430 L344 492 Z" fill="#2a2a3e" stroke="{O}" stroke-width="7"/>',
         f'<rect x="240" y="1010" width="60" height="110" rx="28" fill="#5e3820" stroke="{O}" stroke-width="7"/>',
         # cottage with dark windows, one lit by a candle
         f'<rect x="660" y="900" width="300" height="190" fill="#4a3a5a" stroke="{O}" stroke-width="8"/>',
         f'<path d="M640 905 L810 800 L980 905 Z" fill="#2a1d3e" stroke="{O}" stroke-width="8"/>',
         f'<rect x="690" y="950" width="80" height="70" fill="#0b1433" stroke="#f4f1ea" stroke-width="6"/>',
         f'<rect x="850" y="950" width="80" height="70" fill="#5a4320" stroke="#f4f1ea" stroke-width="6"/>',
         '<circle cx="890" cy="985" r="26" fill="#ffd23f" opacity=".35"/>',
         f'<rect x="884" y="988" width="12" height="24" fill="#f4f1ea"/><path d="M890 988 q-7 -12 0 -22 q7 10 0 22" fill="#ffb35a"/>',
         ]
    # the keeper, face down on the grass outside the lighthouse door (cartoon, no blood)
    p.append('<g id="body" transform="translate(560 1180) rotate(-4)">'
             '<ellipse cx="0" cy="56" rx="230" ry="28" fill="#1e281f" opacity=".6"/>'
             f'<rect x="40" y="-6" width="170" height="34" rx="16" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>'
             f'<rect x="40" y="24" width="170" height="30" rx="15" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>'
             f'<rect x="-110" y="-22" width="170" height="84" rx="34" fill="#f5c542" stroke="{O}" stroke-width="7"/>'
             f'<path d="M-90 -16 L-200 30" stroke="#f5c542" stroke-width="30" stroke-linecap="round"/>'
             f'<circle cx="-208" cy="34" r="18" fill="#f0c4a0" stroke="{O}" stroke-width="5"/>'
             f'<circle cx="-150" cy="18" r="46" fill="#f0c4a0" stroke="{O}" stroke-width="7"/>'
             f'<path d="M-196 6 Q-150 -40 -104 6 Z" fill="#9a9aa6" stroke="{O}" stroke-width="5"/>'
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
            + '<div id="ttl">WHO KILLED THE <b>LIGHTHOUSE KEEPER?</b></div>' + clock
            + '<div id="stamp">POWER CUT 8 PM &middot; KILLED 9 PM</div>' + case_tag(CASE_NO)
            + f'<div class="toks">{toks}</div></div>')


def cards() -> str:
    out = ""
    for L, role, _w, col, ch, full in SUS:
        out += (f'<div class="view" id="F{L}" style="opacity:0"><div class="cardw"><div class="hd"><i style="background:{col}">{L}</i>THE {role}</div>'
                f'<div class="fbust" id="fb{L}">{character(f"f{L}", width=540, **ch)}</div>'
                f'<div class="say" id="sy{L}">&ldquo;{full}&rdquo;</div></div></div>')
    return out


def previous_case() -> str:
    """Case #4 (Painter): the answer was B, the neighbour."""
    _L, role, _w, col, ch, _a = make_painter.SUS[1]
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
    add(T("power"), pop % "stamp")
    prev = "S"
    for L, _r, (word, nth), *_ in SUS:
        t = T(word, nth)
        cut(t, prev, f"F{L}")
        add(t, pop % f"fb{L}")
        add(t + 0.12, 'tl.fromTo("#sy%s",{y:60,opacity:0},{y:0,opacity:1,duration:.22,ease:"back.out(2)",immediateRender:false},@);' % L)
        js.extend([[round(t + 0.7, 3), l] for _o, l in blink(f"f{L}", [0])])
        prev = f"F{L}"
    # back to the scene on "who's": the stamp pulses (not the lamp: a flashing lamp looks like power), then the countdown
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
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("lighthouse_scenes.json")))
