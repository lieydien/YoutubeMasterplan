"""Scene list for "Who Killed the Painter?" (no-reveal whodunit, scene-first frame 0) -> painter_scenes.json.

Audit 2026-12-05: the Skier's scene-first frame 0 held 39.9% (Millionaire's face grid: 15.5%) and kept getting
pushed (1.2k views in 48 h). Same format, new clue type: frame 0 is the studio with the painter face down beside a
spilled can of a brand-new green he mixed today; the suspects sit along the bottom as chest-up tokens, and ONE shirt carries
that green. Each suspect then gets a full-screen card, and the end cuts back to frame 0 so the Short loops.
The answer is never shown.
"""

import json
import math
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
from anim import blink, loop_bob  # noqa: E402
from characters import character  # noqa: E402
from timing import audio_len, word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000014"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD = "#ffd23f"
GREEN = "#19e6a0"  # the painter's one-of-a-kind green: the spill and B's shirt, nothing else
SHIRT = "#f4f1ea"

# letter, role, (word, nth) that cues the card, colour, character, full alibi
SUS = [
    ("A", "GALLERY OWNER", ("gallery", 1), "#ffb35a",
     dict(skin="light", hair="slick", hair_color="#3a2a1a", brows="flat", beard="none", jacket="#1a1a2e", shirt=SHIRT,
          stain=None), "I was at the gallery all night."),
    ("B", "NEIGHBOUR", ("neighbour", 1), "#c79bff",
     dict(skin="tan", hair="buzz", hair_color="#2a1c16", brows="raised", beard="stubble", jacket="#7a4a2a", shirt=SHIRT,
          stain=GREEN), "I haven't been here in weeks."),
    ("C", "STUDENT", ("student", 1), "#7ab8ff",
     dict(skin="brown", hair="curly", hair_color="#1a120e", brows="raised", beard="none", earring=True, jacket="#c23b6b",
          shirt=SHIRT, stain="#2f6bff"), "I was painting the sky in my room."),
    ("D", "BROTHER", ("brother", 1), "#ff8a5a",
     dict(skin="dark", hair="cap", brows="flat", beard="full", hair_color="#111", jacket="#2a3f7a", shirt=SHIRT,
          stain="#d8322a"), "I was cooking pasta."),
]

THEME = {"bg1": "#1c1230", "bg2": "#2a1a46", "blob1": "#5a2e8a", "blob2": "#c79bff", "blob3": "#3a1f66",
         "accent": "#ff5a5a", "accent2": "#c79bff", "accent3": GOLD, "box": "#140c24"}

CSS = """
.inner { left:0; right:0; top:0; height:1920px; display:block; text-align:left; }
#bar { display:none; }
#caps .cap { top:1125px; }
.view { position:absolute; inset:0; }
#scene { position:absolute; left:0; top:0; }
#ttl { position:absolute; left:90px; right:220px; top:150px; text-align:left; font-size:64px; line-height:1.04; color:#fff;
  text-shadow:0 6px 0 #000; }
#ttl b { color:%(g)s; }
#clock { position:absolute; right:110px; top:150px; width:110px; height:110px; border-radius:50%%; background:%(g)s; color:#111;
  font-size:72px; display:flex; align-items:center; justify-content:center; box-shadow:0 8px 0 #000, 0 0 0 8px #140c24; }
#clock span { position:absolute; }
#stamp { position:absolute; left:90px; top:300px; transform:rotate(-2deg); white-space:nowrap; padding:6px 20px; font-size:38px;
  border:6px solid #ff5a5a; color:#ff5a5a; background:rgba(20,12,36,.92); border-radius:10px; }
#stamp b { color:%(gr)s; }
.toks { position:absolute; left:90px; top:1370px; display:flex; gap:18px; }
.tk { position:relative; width:190px; text-align:center; }
.tk .face { width:190px; height:210px; border-radius:22px; overflow:hidden; border:6px solid #fff; box-sizing:border-box;
  background:#2a1a46; box-shadow:0 6px 0 #000; display:flex; align-items:flex-end; justify-content:center; }
.tk .face svg { flex:none; }
.tk i { position:absolute; left:-8px; top:-12px; width:54px; height:54px; border-radius:50%%; border:4px solid #fff; color:#111;
  font-style:normal; font-size:34px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 0 #000; z-index:2; }
.tk span { display:inline-block; margin-top:8px; padding:2px 10px; border-radius:10px; background:#140c24; font-size:24px;
  letter-spacing:1px; color:#fff; white-space:nowrap; }
.cardw { position:absolute; left:90px; right:90px; top:170px; height:980px; }
.hd { position:absolute; left:0; right:0; top:0; display:flex; align-items:center; justify-content:center; gap:22px;
  font-size:66px; color:#fff; text-shadow:0 8px 0 #000; white-space:nowrap; }
.hd i { font-style:normal; width:110px; height:110px; flex:none; border-radius:50%%; border:6px solid #fff; color:#111;
  display:flex; align-items:center; justify-content:center; font-size:70px; text-shadow:none; box-shadow:0 8px 0 #000; }
.fbust { position:absolute; left:50%%; top:150px; width:540px; margin-left:-270px; }
.say { position:absolute; left:10px; right:10px; top:770px; background:#fff; color:#111; font-size:52px; line-height:1.15;
  text-align:center; padding:18px 24px; border-radius:26px; border:6px solid #111; box-shadow:0 10px 0 #000; }
""" % {"g": GOLD, "gr": GREEN}


def _stars(n: int) -> str:
    """n stars inside the studio window (x 640-960, y 440-700)."""
    return "".join(f'<circle cx="{650 + (i * 113) % 300}" cy="{450 + (i * 71) % 240}" r="{3 + i % 3}"/>' for i in range(n))


def scene_svg() -> str:
    W, H = 1080, 1920
    O = "#1a1020"
    p = [f'<svg id="scene" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         # back wall + wainscot + floorboards
         f'<rect width="{W}" height="{H}" fill="#3a2a52"/>',
         '<rect y="0" width="1080" height="420" fill="#2a1d3e"/>',
         '<rect y="800" width="1080" height="70" fill="#4a3566"/>',
         f'<rect y="860" width="1080" height="{H - 860}" fill="#8a5a36"/>',
         *[f'<path d="M0 {y} H1080" stroke="#6e4528" stroke-width="5"/>' for y in (940, 1040, 1160, 1300, 1460, 1640)],
         # window with night sky and moon
         '<rect x="630" y="430" width="340" height="290" fill="#0b1433" stroke="#f4f1ea" stroke-width="14"/>',
         '<circle cx="900" cy="500" r="40" fill="#f4f1ea" opacity=".9"/>',
         '<g class="star1" fill="#fff">' + _stars(9) + '</g>',
         '<path d="M800 430 V720 M630 575 H970" stroke="#f4f1ea" stroke-width="10"/>',
         # framed paintings on the wall
         '<rect x="440" y="470" width="130" height="100" fill="#ffd23f" stroke="#5e3820" stroke-width="10"/>',
         '<circle cx="505" cy="520" r="28" fill="#ff5a5a"/>',
         # easel with an unfinished green canvas
         f'<path d="M150 900 L250 430 L350 900 M250 430 V930" stroke="#6e4528" stroke-width="14" fill="none"/>',
         f'<rect x="120" y="470" width="260" height="300" fill="#f4f1ea" stroke="{O}" stroke-width="7"/>',
         f'<path d="M140 720 Q200 600 260 680 T360 620 L360 750 L140 750 Z" fill="{GREEN}"/>',
         '<circle cx="320" cy="530" r="30" fill="#ffd23f"/>',
         '<rect x="120" y="770" width="260" height="22" fill="#6e4528"/>',
         ]
    # the spill: tipped can + a pool of the one-of-a-kind green
    p.append('<g id="spill">'
             f'<path d="M210 1015 C150 1060 230 1110 330 1100 C430 1095 520 1120 560 1085 C600 1050 520 1010 440 1020 '
             f'C360 1030 300 990 210 1015 Z" fill="{GREEN}" stroke="#0e8a5f" stroke-width="5"/>'
             f'<g transform="translate(205 990) rotate(-75)"><rect x="-55" y="-70" width="110" height="130" rx="10" fill="#c8ccd4" '
             f'stroke="{O}" stroke-width="7"/><rect x="-55" y="-30" width="110" height="44" fill="{GREEN}"/>'
             f'<ellipse cx="0" cy="-70" rx="55" ry="16" fill="{GREEN}" stroke="{O}" stroke-width="6"/></g>'
             f'<path d="M600 1150 L700 1120" stroke="#6e4528" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M700 1120 L730 1110" stroke="{GREEN}" stroke-width="16" stroke-linecap="round"/></g>')
    # the painter, face down (cartoon, no blood): beret, smock, one hand in the green
    p.append('<g id="body" transform="translate(760 1050) rotate(-6)">'
             '<ellipse cx="20" cy="56" rx="230" ry="30" fill="#5e3820" opacity=".45"/>'
             f'<rect x="40" y="-6" width="170" height="34" rx="16" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>'
             f'<rect x="40" y="24" width="170" height="30" rx="15" fill="#2a2a3e" stroke="{O}" stroke-width="6"/>'
             f'<rect x="-110" y="-22" width="170" height="84" rx="34" fill="#8a8f9a" stroke="{O}" stroke-width="7"/>'
             f'<path d="M-90 -16 L-200 40" stroke="#8a8f9a" stroke-width="30" stroke-linecap="round"/>'
             f'<circle cx="-208" cy="44" r="18" fill="#f0c4a0" stroke="{O}" stroke-width="5"/>'
             f'<path d="M-90 56 L-150 100" stroke="#8a8f9a" stroke-width="30" stroke-linecap="round"/>'
             f'<circle cx="-150" cy="18" r="46" fill="#5a3a22" stroke="{O}" stroke-width="7"/>'
             f'<ellipse cx="-162" cy="-20" rx="50" ry="16" fill="#111" stroke="{O}" stroke-width="5"/>'
             '<circle cx="-162" cy="-36" r="7" fill="#111"/>'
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
        f'<span>{role.split()[-1]}</span></div>' for L, role, _w, col, ch, _a in SUS)
    return ('<div class="view" id="S">' + scene_svg()
            + '<div id="ttl">WHO KILLED THE <b>PAINTER?</b></div>' + clock
            + '<div id="stamp"><b>NEW GREEN MIXED TODAY</b> &middot; SPILLED TONIGHT</div>'
            + f'<div class="toks">{toks}</div></div>')


def cards() -> str:
    out = ""
    for L, role, _w, col, ch, full in SUS:
        out += (f'<div class="view" id="F{L}" style="opacity:0"><div class="cardw"><div class="hd"><i style="background:{col}">{L}</i>THE {role}</div>'
                f'<div class="fbust" id="fb{L}">{character(f"f{L}", width=540, **ch)}</div>'
                f'<div class="say" id="sy{L}">&ldquo;{full}&rdquo;</div></div></div>')
    return out


def build(srt: Path, out: Path) -> Path:
    T = lambda w, n=1: word_time(srt, w, n)  # noqa: E731
    end = audio_len(srt) + 0.5  # mpt_hf: total = audio + 0.5
    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    pop = 'tl.fromTo("#%s",{scale:1.25},{scale:1,duration:.22,ease:"back.out(2.5)",immediateRender:false},@);'

    def cut(t, hide, show):
        add(t, f'tl.set("#{hide}",{{opacity:0}},@);')
        add(t, f'tl.set("#{show}",{{opacity:1}},@);')

    # stars in the window twinkle in whole dim-bright cycles ending at `end` (odd repeat -> back to full)
    n = max(2, round(end / 1.1) // 2 * 2)
    add(0, f'tl.to(".star1",{{opacity:.3,duration:{math.floor(end / n * 1e4) / 1e4},yoyo:true,repeat:{n - 1},ease:"sine.inOut"}},@);')
    add(T("spilled"), pop % "stamp")
    # one full-screen card per suspect, cut on their word
    prev = "S"
    for L, _r, (word, nth), *_ in SUS:
        t = T(word, nth)
        cut(t, prev, f"F{L}")
        add(t, pop % f"fb{L}")
        add(t + 0.12, 'tl.fromTo("#sy%s",{y:60,opacity:0},{y:0,opacity:1,duration:.22,ease:"back.out(2)",immediateRender:false},@);' % L)
        js.extend([[round(t + 0.7, 3), l] for _o, l in blink(f"f{L}", [0])])
        prev = f"F{L}"
    # back to the scene (= frame 0) on "shirts": the spill pulses, then the countdown
    ts = T("shirts")
    cut(ts, prev, "S")
    add(ts, pop % "S")
    add(ts + 0.1, 'tl.to("#spill",{opacity:.35,duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"},@);')
    last = 3  # "?" at frame 0, then 3-2-1, then "?" again
    for i, t in enumerate(tick_times(srt)):
        add(t, f'tl.set("#d{last}",{{opacity:0}},@);tl.set("#d{i}",{{opacity:1}},@);')
        add(t, pop % "clock")
        last = i
    for i, (L, *_r) in enumerate(SUS):
        js.extend(loop_bob(f"tk{L}", 0.2 + 0.25 * i, end - 0.1, amp=5))
        js.extend([[round(1.0 + 0.6 * i + o, 3), l] for o, l in blink(f"t{L}", [0])])

    js.sort(key=lambda x: x[0])
    spec = {"bgm_volume": 0.12, "theme": THEME, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js,
                        "html": scene_view() + cards()}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("painter_scenes.json")))
