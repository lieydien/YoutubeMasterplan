"""Scene list for "Who Killed the Millionaire?" (no-reveal whodunit, one big thing at a time) -> millionaire_scenes.json.

Audit 2026-12-02: the Chef Short's dense floor-plan frame lost the feed (34% stayed); the Liar Short's four big faces
held 47%, and LeauFilms' top Short cuts one full-screen character per beat. So: frame 0 is four big faces with short
alibis (the clue is visible, YOU find it), each alibi then gets the whole screen, and the end snaps back to frame 0
so the Short loops. Clue = guilty knowledge: the study is soundproof, yet one suspect "heard him scream".
The answer is never shown.
"""

import json
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
from anim import blink, loop_bob  # noqa: E402
from characters import character  # noqa: E402
from timing import audio_len, word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000012"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD = "#ffd23f"

# letter, role, word that cues the card, colour, character, short alibi (grid), full alibi (card)
SUS = [
    ("A", "CHEF", "chef", "#7ab8ff",
     dict(skin="light", hair="buzz", hair_color="#6b4a2a", brows="flat", beard="none", jacket="#f4f1ea", shirt="#d23a3a"),
     "Baking bread.", "I was baking bread."),
    ("B", "DRIVER", "driver", "#5be38c",
     dict(skin="tan", hair="cap", brows="flat", beard="stubble", mustache=True, jacket="#1a1a1a", shirt="#f4f1ea"),
     "Ran in at the scream.", "I ran in when I heard him scream."),
    ("C", "DAUGHTER", "daughter", "#c79bff",
     dict(skin="brown", hair="curly", hair_color="#2a1c16", brows="raised", beard="none", earring=True, jacket="#7a3fd1"),
     "Video call upstairs.", "I was on a video call upstairs."),
    ("D", "DOCTOR", "doctor", "#ff8fb1",
     dict(skin="dark", hair="slick", hair_color="#111", brows="flat", beard="none", jacket="#e8eef5", shirt="#7ab8ff"),
     "Asleep in guest room.", "I was asleep in the guest room."),
]

THEME = {"bg1": "#0a2c5e", "bg2": "#0d3b7a", "blob1": "#1f6fd1", "blob2": "#18e0ff", "blob3": "#0a4fa8",
         "accent": "#ff5a5a", "accent2": "#7ab8ff", "accent3": GOLD, "box": "#08214a"}

CSS = """
.inner { left:90px; right:170px; top:170px; height:980px; display:block; text-align:left; }
#grid { opacity:.13; background-size:60px 60px; }
#bar { display:none; }
#caps .cap { top:1158px; }
.view { position:absolute; inset:0; }
#ttl { position:absolute; left:0; right:130px; top:0; text-align:center; font-size:62px; line-height:1.04; color:#fff;
  text-shadow:0 8px 0 #000; }
#ttl b { color:%(g)s; }
#clock { position:absolute; right:6px; top:12px; width:110px; height:110px; border-radius:50%%; background:%(g)s; color:#111;
  font-size:72px; display:flex; align-items:center; justify-content:center; box-shadow:0 8px 0 #000, 0 0 0 8px #08214a; }
#clock span { position:absolute; }
.stamp { position:absolute; left:50%%; transform:translateX(-50%%) rotate(-2deg); white-space:nowrap; padding:6px 20px;
  border:6px solid #ff5a5a; color:#ff5a5a; background:rgba(8,20,50,.92); border-radius:10px; }
#gs { top:146px; font-size:30px; }
.cells { position:absolute; left:0; top:212px; display:grid; grid-template-columns:400px 400px; gap:20px; }
.cell { position:relative; height:365px; border-radius:22px; overflow:hidden; border:6px solid rgba(232,241,255,.85);
  background:rgba(8,33,74,.6); display:flex; align-items:flex-end; justify-content:center; }
.cell .bust { width:290px; margin-bottom:-8px; }
.tok { position:absolute; left:12px; top:12px; width:66px; height:66px; border-radius:50%%; border:4px solid #fff; color:#111;
  font-size:40px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 0 #000; z-index:3; }
.bub { position:absolute; left:90px; right:12px; top:14px; background:#fff; color:#111; font-size:28px; line-height:1.15;
  padding:8px 12px; border-radius:16px; border:4px solid #111; z-index:2; }
.vt { position:absolute; left:0; right:0; top:10px; text-align:center; font-size:76px; color:#fff; text-shadow:0 8px 0 #000; }
#chalk { position:absolute; left:50%%; top:150px; margin-left:-170px; }
#vs { top:640px; font-size:56px; }
#nh { position:absolute; left:0; right:0; top:770px; text-align:center; font-size:54px; color:%(g)s; text-shadow:0 8px 0 #000; }
.hd { position:absolute; left:0; right:0; top:0; display:flex; align-items:center; justify-content:center; gap:26px;
  font-size:80px; color:#fff; text-shadow:0 8px 0 #000; }
.hd i { font-style:normal; width:120px; height:120px; border-radius:50%%; border:6px solid #fff; color:#111;
  display:flex; align-items:center; justify-content:center; font-size:76px; text-shadow:none; box-shadow:0 8px 0 #000; }
.fbust { position:absolute; left:50%%; top:150px; width:540px; margin-left:-270px; }
.say { position:absolute; left:10px; right:10px; top:770px; background:#fff; color:#111; font-size:52px; line-height:1.15;
  text-align:center; padding:18px 24px; border-radius:26px; border:6px solid #111; box-shadow:0 10px 0 #000; }
""" % {"g": GOLD}

CHALK = ('<svg id="chalk" width="340" height="440" viewBox="0 0 90 100"><g fill="none" stroke="#ff5a5a" stroke-width="2.6" '
         'stroke-dasharray="5 3" stroke-linecap="round"><circle cx="45" cy="14" r="11"/>'
         '<path d="M45 25 L45 62 M45 34 L18 48 M45 34 L74 26 M45 62 L28 94 M45 62 L66 92"/></g></svg>')


def tick_times(srt: Path) -> list[float]:
    """3-2-1 from "who's", then "?" just after "comment" (frame 0 shows "?" too, so the loop matches)."""
    t = word_time(srt, "who's")
    return [round(t, 3), round(t + 0.5, 3), round(t + 1.0, 3), round(word_time(srt, "comment") + 0.55, 3)]


def grid_view() -> str:
    cells = "".join(
        f'<div class="cell"><div class="tok" style="background:{col}">{L}</div><div class="bub">&ldquo;{short}&rdquo;</div>'
        f'<div class="bust" id="gb{L}">{character(f"g{L}", width=290, **ch)}</div></div>'
        for L, _r, _w, col, ch, short, _f in SUS)
    clock = '<div id="clock">' + "".join(
        f'<span id="d{i}" style="opacity:{1 if i == 3 else 0}">{v}</span>' for i, v in enumerate(["3", "2", "1", "?"])) + "</div>"
    return ('<div class="view" id="G"><div id="ttl">WHO KILLED THE<br><b>MILLIONAIRE?</b></div>' + clock
            + '<div class="stamp" id="gs">SOUNDPROOF STUDY &middot; NOBODY HEARD A THING</div>'
            + f'<div class="cells">{cells}</div></div>')


def cards() -> str:
    out = ('<div class="view" id="F0" style="opacity:0"><div class="vt">THE MILLIONAIRE</div>' + CHALK
           + '<div class="stamp" id="vs">SOUNDPROOF STUDY</div><div id="nh" style="opacity:0">NOBODY HEARD A THING</div></div>')
    for L, role, _w, col, ch, _s, full in SUS:
        out += (f'<div class="view" id="F{L}" style="opacity:0"><div class="hd"><i style="background:{col}">{L}</i>THE {role}</div>'
                f'<div class="fbust" id="fb{L}">{character(f"f{L}", width=540, **ch)}</div>'
                f'<div class="say" id="sy{L}">&ldquo;{full}&rdquo;</div></div>')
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

    add(0.6, 'tl.to("#ttl",{scale:1.06,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"},@);')
    # the victim card
    t0 = T("millionaire")
    cut(t0, "G", "F0")
    add(t0, pop % "chalk")
    add(T("soundproof"), pop % "vs")
    add(T("nobody"), 'tl.set("#nh",{opacity:1},@);')
    add(T("nobody"), pop % "nh")
    # one full-screen card per suspect, cut on their word
    prev = "F0"
    for L, _r, word, *_ in SUS:
        t = T(word)
        cut(t, prev, f"F{L}")
        add(t, pop % f"fb{L}")
        add(t + 0.12, 'tl.fromTo("#sy%s",{y:60,opacity:0},{y:0,opacity:1,duration:.22,ease:"back.out(2)",immediateRender:false},@);' % L)
        js.extend([[round(t + 0.7, 3), l] for _o, l in blink(f"f{L}", [0])])
        prev = f"F{L}"
    # back to the grid (= frame 0) and count down
    tw = T("who's")
    cut(tw, prev, "G")
    add(tw, pop % "G")
    ticks = tick_times(srt)
    last = 3  # "?" at frame 0, then 3-2-1, then "?" again
    for i, t in enumerate(ticks):
        add(t, f'tl.set("#d{last}",{{opacity:0}},@);tl.set("#d{i}",{{opacity:1}},@);')
        add(t, pop % "clock")
        last = i
    for i, (L, *_r) in enumerate(SUS):
        js.extend(loop_bob(f"gb{L}", 0.2 + 0.25 * i, end - 0.1, amp=5))
        js.extend([[round(1.0 + 0.6 * i + o, 3), l] for o, l in blink(f"g{L}", [0])])

    js.sort(key=lambda x: x[0])
    spec = {"bgm_volume": 0.12, "theme": THEME, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js,
                        "html": grid_view() + cards()}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("millionaire_scenes.json")))
