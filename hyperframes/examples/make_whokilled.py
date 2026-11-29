"""Scene list for "Who Killed the Chef?" (no-reveal whodunit, blueprint floor plan) -> whokilled_scenes.json.

Spec: docs/superpowers/specs/2026-11-29-who-killed-chef-design.md. Every clue and alibi is on screen from
frame 0 and stays there; the narration lights each room in turn. One persistent scene with hold_end, so
the last frame matches frame 0 and the Short loops. The answer is never shown.
Timings come from the narration's subtitle.srt by word, so they follow the TTS.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
sys.path.insert(0, str(HF / "examples"))
from characters import character  # noqa: E402
from anim import blink, loop_bob  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000011"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD = "#ffd23f"

# letter, role, room id, token colour, character, alibi
SUS = [
    ("A", "MAID", "library", "#7ab8ff",
     dict(skin="light", hair="buzz", hair_color="#6b4a2a", brows="flat", beard="none", jacket="#2a3d66"),
     "Reading by candlelight."),
    ("B", "GARDENER", "garden", "#5be38c",
     dict(skin="brown", hair="cap", brows="flat", beard="stubble", jacket="#2f8f5b", shirt="#e8e0c8"),
     "Checking the roses in the rain."),
    ("C", "NEPHEW", "bedroom", "#c79bff",
     dict(skin="tan", hair="curly", hair_color="#3a2a1e", brows="raised", beard="none", jacket="#7a3fd1"),
     "I slept through the thunder."),
    ("D", "BUTLER", "hall", "#ff8fb1",
     dict(skin="dark", hair="slick", hair_color="#111", brows="flat", beard="none", mustache=True,
          jacket="#1a1a1a", shirt="#f4f1ea"),
     "I answered the doorbell at 9:30."),
]
SAID = {"A": "maid", "B": "gardener", "C": "nephew", "D": "butler"}

# room boxes inside the plan (inner size 808 x 508)
ROOMS = {"kitchen": (0, 0, 539, 254), "library": (539, 0, 269, 254),
         "garden": (0, 254, 269, 254), "bedroom": (269, 254, 270, 254), "hall": (539, 254, 269, 254)}

THEME = {"bg1": "#0a2c5e", "bg2": "#0d3b7a", "blob1": "#1f6fd1", "blob2": "#18e0ff", "blob3": "#0a4fa8",
         "accent": "#ff5a5a", "accent2": "#7ab8ff", "accent3": GOLD, "box": "#08214a"}

CSS = """
.inner { left:90px; right:170px; top:170px; height:980px; display:block; text-align:left; }
#grid { opacity:.13; background-size:60px 60px; }
#caps .cap { top:1158px; }
#bar { display:none; }
#ttl { position:absolute; left:0; right:130px; top:10px; text-align:center; font-size:70px; line-height:1.02; color:#fff;
  text-shadow:0 8px 0 #000; }
#ttl b { color:%(g)s; }
#sub { position:absolute; left:0; right:0; top:162px; text-align:center; font-size:30px; color:#cfe1ff; letter-spacing:1px; }
#clock { position:absolute; right:6px; top:24px; width:110px; height:110px; border-radius:50%%; background:%(g)s; color:#111;
  font-size:76px; display:flex; align-items:center; justify-content:center; box-shadow:0 8px 0 #000, 0 0 0 8px #08214a; }
#clock span { position:absolute; }
#plan { position:absolute; left:0; top:212px; width:820px; height:520px; border:6px solid #e8f1ff;
  background:rgba(8,33,74,.55); }
.room { position:absolute; border:4px solid rgba(232,241,255,.85); overflow:hidden; }
.room > i { position:absolute; left:18px; top:8px; font-style:normal; font-size:28px; color:#9cc3ff; letter-spacing:2px; }
.bust { position:absolute; left:50%%; bottom:-6px; margin-left:-75px; width:150px; }
.tok { position:absolute; right:12px; top:10px; width:62px; height:62px; border-radius:50%%; border:4px solid #fff;
  color:#111; font-size:38px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 0 #000; }
#chalk { position:absolute; left:50px; top:40px; }
#tod { position:absolute; right:16px; top:14px; background:#ff5a5a; color:#fff; font-size:30px; padding:6px 16px;
  border-radius:10px; }
#stamp { position:absolute; left:200px; top:392px; padding:6px 18px; border:6px solid #ff5a5a; color:#ff5a5a;
  background:rgba(8,20,50,.92); font-size:34px; border-radius:10px; transform:rotate(-5deg); z-index:3; }
#alibis { position:absolute; left:0; right:0; top:748px; display:flex; flex-direction:column; gap:6px; }
.ali { display:flex; align-items:center; gap:12px; height:52px; padding:0 14px; border-radius:14px; background:rgba(8,33,74,.8);
  font-size:28px; color:#fff; white-space:nowrap; }
.ali b { width:44px; height:44px; flex-shrink:0; border-radius:50%%; color:#111; display:flex; align-items:center;
  justify-content:center; font-size:28px; }
#flash { position:absolute; left:-90px; top:-170px; width:1080px; height:1920px; background:#eaf2ff; opacity:0; z-index:9; }
""" % {"g": GOLD}

CHALK = ('<svg id="chalk" width="128" height="150" viewBox="0 0 90 100"><g fill="none" stroke="#ff5a5a" stroke-width="3.2" '
         'stroke-dasharray="5 3" stroke-linecap="round"><circle cx="45" cy="14" r="11"/>'
         '<path d="M45 25 L45 62 M45 34 L18 48 M45 34 L74 26 M45 62 L28 94 M45 62 L66 92"/></g></svg>')


def word_time(srt_path: Path, word: str, nth: int = 1) -> float:
    """Start time (s) of the nth subtitle entry whose word, lower-cased without punctuation, equals `word`."""
    seen = 0
    for block in re.split(r"\n\s*\n", Path(srt_path).read_text(encoding="utf-8").strip()):
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        if re.sub(r"[^a-z0-9']", "", " ".join(lines[2:]).lower()) == word:
            seen += 1
            if seen == nth:
                h, m, rest = lines[1].split("-->")[0].strip().split(":")
                s, ms = rest.split(",")
                return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
    raise KeyError(f"{word!r} #{nth} not in {srt_path}")


def audio_len(srt: Path) -> float:
    """Length (s) of the narration audio.mp3 that sits next to `srt`."""
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(Path(srt).parent / "audio.mp3")], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def tick_times(srt: Path) -> list[float]:
    """5-4-3-2-1 from "butler", then "?" on "comment"."""
    t = word_time(srt, "butler")
    return [round(t + 0.75 * i, 3) for i in range(5)] + [word_time(srt, "comment")]


def plan_html() -> str:
    rooms = []
    for name, (x, y, w, h) in ROOMS.items():
        body = ""
        if name == "kitchen":
            body = CHALK + '<div id="tod">9:40 PM</div>'
        for L, role, room, col, ch, _ in SUS:
            if room == name:
                body += (f'<div class="bust" id="bu{L}">{character(f"k{L}", width=150, **ch)}</div>'
                         f'<div class="tok" style="background:{col}">{L}</div>')
        rid = "rk" if name == "kitchen" else "r" + next(L for L, _, r, *_ in SUS if r == name)
        rooms.append(f'<div class="room" id="{rid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
                     f'<i>{name.upper()}</i>{body}</div>')
    return '<div id="plan">' + "".join(rooms) + "</div>"


def build(srt: Path, out: Path) -> Path:
    T = lambda w, n=1: word_time(srt, w, n)  # noqa: E731
    ticks = tick_times(srt)
    end = audio_len(srt) + 0.5  # mpt_hf: total = audio + 0.5
    rows = "".join(f'<div class="ali" id="a{L}"><b style="background:{col}">{L}</b>{role}: '
                   f'&ldquo;{alibi}&rdquo;</div>' for L, role, _room, col, _, alibi in SUS)
    clock = '<div id="clock">' + "".join(
        f'<span id="d{i}" style="opacity:{1 if i == 5 else 0}">{v}</span>'
        for i, v in enumerate(["5", "4", "3", "2", "1", "?"])) + "</div>"
    html = ('<div id="flash"></div><div id="ttl">WHO KILLED<br><b>THE CHEF?</b></div>' + clock
            + '<div id="sub">ONLY A GENIUS SOLVES IT IN 10 SECONDS</div>'
            + plan_html() + '<div id="stamp">POWER OFF 9&ndash;10 PM</div>'
            + f'<div id="alibis">{rows}</div>')

    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    add(0, 'tl.set("#clock",{scale:1},@);')
    # hook: title pulse
    add(0.5, 'tl.to("#ttl",{scale:1.06,duration:.35,yoyo:true,repeat:1,ease:"sine.inOut"},@);')
    # storm: double lightning flash, shake, stamp slams
    ts = T("storm")
    add(ts, 'tl.fromTo("#flash",{opacity:.9},{opacity:0,duration:.18,immediateRender:false},@);')
    add(ts + .28, 'tl.fromTo("#flash",{opacity:.7},{opacity:0,duration:.3,immediateRender:false},@);')
    add(ts, 'shake(@);')
    add(T("power"), 'tl.fromTo("#stamp",{scale:1.5},{scale:1,duration:.25,ease:"back.out(3)",immediateRender:false},@);')
    # body: kitchen glows, outline + time pulse
    tc = T("chef")
    add(tc, 'tl.to("#rk",{borderColor:"%s",boxShadow:"inset 0 0 50px rgba(255,90,90,.45)",duration:.2},@);' % GOLD)
    add(tc, 'tl.to("#chalk",{scale:1.12,duration:.3,yoyo:true,repeat:3,transformOrigin:"50% 50%"},@);')
    add(T("forty"), 'tl.fromTo("#tod",{scale:1.4},{scale:1,duration:.25,ease:"back.out(3)",immediateRender:false},@);')
    # each alibi: its room and row light up, the rest dim
    starts = [T(SAID[L]) for L, *_ in SUS]
    add(starts[0], 'tl.to("#rk",{borderColor:"rgba(232,241,255,.85)",boxShadow:"none",duration:.2},@);')
    for i, (L, *_rest) in enumerate(SUS):
        t0 = starts[i]
        others = ",".join(f"#r{o},#a{o}" for o, *_ in SUS if o != L) + ",#rk"
        add(t0, f'tl.to("{others}",{{opacity:.4,duration:.2}},@);')
        add(t0, f'tl.to("#r{L},#a{L}",{{opacity:1,duration:.2}},@);')
        add(t0, f'tl.to("#r{L}",{{borderColor:"{GOLD}",boxShadow:"inset 0 0 40px rgba(255,210,63,.5)",duration:.2}},@);')
        add(t0, f'tl.to("#a{L}",{{backgroundColor:"{GOLD}",color:"#111",duration:.2}},@);')
        add(t0, f'tl.fromTo("#bu{L}",{{scale:1}},{{scale:1.12,duration:.25,yoyo:true,repeat:1,transformOrigin:"50% 100%",immediateRender:false}},@);')
        js.extend([[round(t0 + o, 3), l] for o, l in blink(f"k{L}", [0.6])])
        t1 = starts[i + 1] if i + 1 < len(SUS) else T("who")
        add(t1, f'tl.to("#r{L}",{{borderColor:"rgba(232,241,255,.85)",boxShadow:"none",duration:.2}},@);')
        add(t1, f'tl.to("#a{L}",{{backgroundColor:"rgba(8,33,74,.8)",color:"#fff",duration:.2}},@);')
    # who killed the chef: everything back, as in frame 0
    tw = T("who")
    add(tw, 'tl.to("#rA,#rB,#rC,#rD,#rk,#aA,#aB,#aC,#aD",{opacity:1,duration:.25},@);')
    add(tw, 'tl.to("#ttl",{scale:1.08,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"},@);')
    # countdown: "?" at frame 0 and at the end, 5..1 in between
    add(0, 'tl.set("#d0",{opacity:0},@);tl.set("#d5",{opacity:1},@);')
    prev = 5
    for i, t in enumerate(ticks):
        add(t, f'tl.set("#d{prev}",{{opacity:0}},@);tl.set("#d{i}",{{opacity:1}},@);')
        add(t, 'tl.fromTo("#clock",{scale:1.35},{scale:1,duration:.22,ease:"back.out(3)",immediateRender:false},@);')
        prev = i
    for L, *_ in SUS:
        js.extend(loop_bob(f"bu{L}", 0.2 + 0.3 * "ABCD".index(L), end - 0.1, amp=5))

    spec = {"bgm_volume": 0.12, "theme": THEME, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js, "html": html}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("whokilled_scenes.json")))
