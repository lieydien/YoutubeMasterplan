"""Scene list for "Who Killed the Skier?" (no-reveal whodunit, scene-first frame 0) -> skier_scenes.json.

Audit 2026-12-03: the Millionaire's busy four-face opening kept 15% (those who stayed rewatched); LeauFilms'
"Who Killed the Actress?" opens on the body, full screen, one small caption. So frame 0 is one striking picture:
a snowy night, a cabin, the skier face down, and ONE trail of boot prints from the cabin door to the body and
back. The four suspects sit as small tokens along the bottom; each then gets a full-screen card, and the end cuts
back to frame 0 so the Short loops. The answer is never shown.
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

TASK_ID = "11111111-5770-4000-8000-000000000013"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD = "#ffd23f"
SNOW = "#e8f1ff"

# letter, role, word that cues the card, colour, character, full alibi
SUS = [
    ("A", "NEIGHBOUR", "neighbour", "#5be38c",
     dict(skin="light", hair="buzz", hair_color="#8a6a4a", brows="flat", beard="full", jacket="#2f8f5b"),
     "I was home across the valley."),
    ("B", "WIFE", "wife", "#c79bff",
     dict(skin="tan", hair="curly", hair_color="#5a2e1a", brows="raised", beard="none", earring=True, jacket="#7a3fd1"),
     "I was asleep in the cabin."),
    ("C", "GUIDE", "guide", "#ffb35a",
     dict(skin="brown", hair="cap", brows="flat", beard="stubble", jacket="#ff8a2a"),
     "I was at the lodge with 20 people."),
    ("D", "PILOT", "pilot", "#7ab8ff",
     dict(skin="dark", hair="slick", hair_color="#111", brows="flat", beard="none", shades=True, jacket="#1d2f5e"),
     "I was flying back from the city."),
]

THEME = {"bg1": "#07142e", "bg2": "#0c2350", "blob1": "#1f4fa8", "blob2": "#5fb8ff", "blob3": "#0a2f6e",
         "accent": "#ff5a5a", "accent2": "#7ab8ff", "accent3": GOLD, "box": "#061633"}


CSS = """
.inner { left:0; right:0; top:0; height:1920px; display:block; text-align:left; }
#bar { display:none; }
#caps .cap { top:1158px; }
.view { position:absolute; inset:0; }
#scene { position:absolute; left:0; top:0; }
#ttl { position:absolute; left:90px; right:220px; top:150px; text-align:left; font-size:64px; line-height:1.04; color:#fff;
  text-shadow:0 6px 0 #000; }
#ttl b { color:%(g)s; }
#clock { position:absolute; right:110px; top:150px; width:110px; height:110px; border-radius:50%%; background:%(g)s; color:#111;
  font-size:72px; display:flex; align-items:center; justify-content:center; box-shadow:0 8px 0 #000, 0 0 0 8px #061633; }
#clock span { position:absolute; }
#stamp { position:absolute; left:90px; top:300px; transform:rotate(-2deg); white-space:nowrap; padding:6px 20px; font-size:38px;
  border:6px solid #ff5a5a; color:#ff5a5a; background:rgba(6,22,51,.9); border-radius:10px; }
.toks { position:absolute; left:90px; top:1345px; display:flex; gap:26px; }
.tk { position:relative; width:170px; text-align:center; }
.tk .face { width:150px; height:150px; margin:0 auto; border-radius:50%%; overflow:hidden; border:6px solid #fff;
  background:#0c2350; box-shadow:0 6px 0 #000; display:flex; align-items:flex-end; justify-content:center; }
.tk .face svg { margin-bottom:-14px; }
.tk i { position:absolute; left:4px; top:-6px; width:54px; height:54px; border-radius:50%%; border:4px solid #fff; color:#111;
  font-style:normal; font-size:34px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 0 #000; }
.tk span { display:inline-block; margin-top:8px; padding:2px 10px; border-radius:10px; background:#061633; font-size:28px; letter-spacing:1px; color:#fff; }
.cardw { position:absolute; left:90px; right:90px; top:170px; height:980px; }
.hd { position:absolute; left:0; right:0; top:0; display:flex; align-items:center; justify-content:center; gap:26px;
  font-size:80px; color:#fff; text-shadow:0 8px 0 #000; }
.hd i { font-style:normal; width:120px; height:120px; border-radius:50%%; border:6px solid #fff; color:#111;
  display:flex; align-items:center; justify-content:center; font-size:76px; text-shadow:none; box-shadow:0 8px 0 #000; }
.fbust { position:absolute; left:50%%; top:150px; width:540px; margin-left:-270px; }
.say { position:absolute; left:10px; right:10px; top:770px; background:#fff; color:#111; font-size:52px; line-height:1.15;
  text-align:center; padding:18px 24px; border-radius:26px; border:6px solid #111; box-shadow:0 10px 0 #000; }
""" % {"g": GOLD}


def _stars(k: int, n: int) -> str:
    """n stars (group k) scattered over the night sky above the hills."""
    return "".join(f'<circle cx="{(k * 131 + i * 223) % 1060 + 10}" cy="{(k * 71 + i * 157) % 430 + 30}" r="{3 + (i + k) % 3}"/>'
                   for i in range(n))


def scene_svg() -> str:
    W, H = 1080, 1920
    p = [f'<svg id="scene" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040b1f"/>'
         '<stop offset="1" stop-color="#16336b"/></linearGradient>'
         '<radialGradient id="glow"><stop offset="0" stop-color="#ffd57a" stop-opacity=".55"/>'
         '<stop offset="1" stop-color="#ffd57a" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
         '<circle cx="900" cy="470" r="70" fill="#f4f1ea" opacity=".92"/>',
         # far hills + snow ground
         '<path d="M0 640 L180 520 L330 610 L520 470 L720 600 L900 520 L1080 600 L1080 760 L0 760 Z" fill="#a9c4ec"/>',
         f'<path d="M0 700 Q540 650 1080 700 L1080 {H} L0 {H} Z" fill="{SNOW}"/>',
         # pines
         *[f'<path d="M{x} {y} l-38 90 h22 l-30 70 h92 l-30 -70 h22 Z" fill="#123a3a" stroke="#0a2222" stroke-width="4"/>'
           f'<rect x="{x - 7}" y="{y + 160}" width="14" height="22" fill="#4a2e1a"/>'
           for x, y in ((520, 560), (610, 590), (1000, 580))],
         '<g transform="translate(0 -80)">',
         # cabin
         '<ellipse cx="270" cy="972" rx="140" ry="150" fill="url(#glow)"/>',
         '<rect x="80" y="760" width="360" height="230" fill="#7a4a2a" stroke="#1a1020" stroke-width="7"/>',
         *[f'<path d="M80 {y} H440" stroke="#5e3820" stroke-width="5"/>' for y in (800, 840, 880, 920, 960)],
         '<path d="M50 775 L260 610 L470 775 Z" fill="#f4f8ff" stroke="#1a1020" stroke-width="7"/>',
         '<rect x="110" y="820" width="100" height="80" fill="#ffd57a" stroke="#1a1020" stroke-width="6"/>',
         '<path d="M160 820 V900 M110 860 H210" stroke="#1a1020" stroke-width="5"/>',
         '<rect id="door" x="300" y="850" width="80" height="140" fill="#3a2214" stroke="#1a1020" stroke-width="6"/>',
         '<circle cx="366" cy="922" r="6" fill="#ffd23f"/>',
         '<path d="M70 1000 Q260 975 460 1000" stroke="#c8d8f0" stroke-width="14" fill="none"/>',
         ]
    # his own ski tracks, down the slope from the right to where he fell (not boot prints)
    p.append('<g id="skis">' + "".join(f'<path d="M{1060 + dx} 740 C{1040 + dx} 870 {1010 + dx} 990 {975 + dx} 1080" fill="none" '
                                       f'stroke="#7a95c4" stroke-width="8" stroke-linecap="round"/>' for dx in (0, 22)) + '</g>')
    # ONE trail of boot prints: door -> body and back (two lines of prints, side by side)
    go = "M325 1000 C380 1060 520 1040 600 1050 S700 1090 735 1100"
    back = "M760 1080 C700 1060 600 1020 520 1015 S400 1010 355 995"
    p.append('<g id="prints">' + "".join(
        f'<path d="{d}" fill="none" stroke="#5b7bb0" stroke-width="16" stroke-linecap="round" stroke-dasharray="1 34"/>'
        for d in (go, back)) + '</g>')
    # the skier, face down in the snow (cartoon, no blood)
    p.append('<g id="body" transform="translate(800 1095) rotate(-12)">'
             '<ellipse cx="20" cy="60" rx="200" ry="34" fill="#a9c4ec" opacity=".7"/>'
             '<path d="M-170 30 L190 60" stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/>'
             '<path d="M-150 66 L200 20" stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/>'
             '<path d="M150 -40 L240 30" stroke="#1a1020" stroke-width="7" stroke-linecap="round"/>'
             '<rect x="40" y="-6" width="130" height="34" rx="16" fill="#1a1a2e" stroke="#1a1020" stroke-width="6"/>'
             '<rect x="40" y="22" width="130" height="30" rx="15" fill="#1a1a2e" stroke="#1a1020" stroke-width="6"/>'
             '<rect x="-80" y="-20" width="140" height="80" rx="34" fill="#e23b3b" stroke="#1a1020" stroke-width="7"/>'
             '<path d="M-60 -16 L-120 -60" stroke="#e23b3b" stroke-width="30" stroke-linecap="round"/>'
             '<path d="M-60 54 L-110 96" stroke="#e23b3b" stroke-width="30" stroke-linecap="round"/>'
             '<circle cx="-118" cy="20" r="44" fill="#f4f8ff" stroke="#1a1020" stroke-width="7"/>'
             '<path d="M-150 4 Q-118 -14 -86 4" stroke="#2a6fd1" stroke-width="10" fill="none"/>'
             '</g></g>')
    # NO falling snow: it stopped at 9 PM (falling snow would hide other trails = a loophole). Stars twinkle instead.
    for k in (1, 2):
        p.append(f'<g class="star{k}" fill="#fff">{_stars(k, 14)}</g>')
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
        f'<div class="tk" id="tk{L}"><i style="background:{col}">{L}</i><div class="face">{character(f"t{L}", width=150, **ch)}</div>'
        f'<span>{role}</span></div>' for L, role, _w, col, ch, _a in SUS)
    return ('<div class="view" id="S">' + scene_svg()
            + '<div id="ttl">WHO KILLED THE <b>SKIER?</b></div>' + clock
            + '<div id="stamp">SNOW STOPPED 9 PM &middot; KILLED 10 PM</div>'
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

    # stars twinkle in whole dim-bright cycles that end at `end` (even halves -> odd repeat, back to full opacity)
    for k, half in ((1, 0.9), (2, 1.3)):
        n = max(2, round(end / half) // 2 * 2)
        add(0, f'tl.to(".star{k}",{{opacity:.3,duration:{math.floor(end / n * 1e4) / 1e4},yoyo:true,repeat:{n - 1},ease:"sine.inOut"}},@);')
    add(T("stopped"), pop % "stamp")
    # one full-screen card per suspect, cut on their word
    prev = "S"
    for L, _r, word, *_ in SUS:
        t = T(word)
        cut(t, prev, f"F{L}")
        add(t, pop % f"fb{L}")
        add(t + 0.12, 'tl.fromTo("#sy%s",{y:60,opacity:0},{y:0,opacity:1,duration:.22,ease:"back.out(2)",immediateRender:false},@);' % L)
        js.extend([[round(t + 0.7, 3), l] for _o, l in blink(f"f{L}", [0])])
        prev = f"F{L}"
    # back to the scene (= frame 0): the prints pulse, then the countdown
    tf = T("footprints")
    cut(tf, prev, "S")
    add(tf, pop % "S")
    add(tf + 0.1, 'tl.to("#prints",{opacity:.25,duration:.2,yoyo:true,repeat:3,ease:"sine.inOut"},@);')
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
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("skier_scenes.json")))
