"""Detective Rafi, episode 3 "Not One Drop": motion comic -> ep3_scenes.json.

Changed after the 10 Dec audit. Ep1 (58 s) had 19.8% stayed-to-watch and 112 views; Ep2 (75 s) got 30 views.
The 20-30 s challenge Shorts got 1.1-1.5k views. So this episode:
  - runs about 40 s, not 60-75 s;
  - opens with the challenge as the first spoken words and as the biggest text on frame 0 ("SPOT THE LIE");
  - plants the clue visually from frame 0: rain on the gallery window, and Rafi drawn wet.
Clue: it has been raining hard all evening. Marcus says he walked ten minutes in the rain with no umbrella and
no coat, but he is bone dry, unlike Dev (soaked) and Rafi (wet). Clara was inside all night, so dry is fine for her.
Cast and shots follow make_ep2.py (one shot per voiced line, mouth flaps, name plates, reaction shot, loop to V0).
"""

import json
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
sys.path.insert(0, str(HF / "examples"))
from anime import cast  # noqa: E402
from make_ep2 import CSS, GOLD, O, THEME, _nth_one, speed  # noqa: E402
from timing import word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000020"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
PLATE = {"RAFI": "#c9a46a", "CLARA": "#c79bff", "DEV": "#6fdc8c", "MARCUS": "#ffb347", "NAR": GOLD}
COUNT, REVEAL, STAMP = 4, 5, 6  # line indices: "Three. Two. One.", Rafi's reveal, "not one drop on you"

CSS3 = CSS + """
.ttl h1 { font-size:120px; }
.ttl h2 { font-size:40px; }
"""


# ---------------------------------------------------------------- background (1080x1920)
def gallery() -> str:
    rain = "".join(f'<path d="M{x} {y} l-14 46" stroke="#9fd0ff" stroke-width="4" stroke-linecap="round" opacity=".55"/>'
                   for x, y in [(80 + (k * 97) % 430, 440 + (k * 151) % 700) for k in range(70)])
    return ('<svg class="bg" width="1080" height="1920" viewBox="0 0 1080 1920">'
            '<rect width="1080" height="1920" fill="#2a2440"/><rect y="0" width="1080" height="330" fill="#0e0a1c"/>'
            '<rect y="330" width="1080" height="50" fill="#3a3258"/>'
            # the window: rain all evening (the clue), with a lightning fork
            f'<rect x="60" y="420" width="460" height="780" rx="6" fill="#0b1433" stroke="{O}" stroke-width="10"/>'
            f'<g class="rain">{rain}</g>'
            '<path d="M380 450 L340 560 L372 560 L320 690" stroke="#ffe9a8" stroke-width="7" fill="none" opacity=".8"/>'
            f'<path d="M290 420 V1200 M60 800 H520" stroke="{O}" stroke-width="8"/>'
            # the empty frame where the painting was
            f'<rect x="620" y="440" width="380" height="380" fill="#241e38" stroke="#c8a03a" stroke-width="22"/>'
            '<text x="810" y="690" text-anchor="middle" font-size="200" font-weight="900" fill="#c8a03a" opacity=".85">?</text>'
            f'<rect x="700" y="860" width="220" height="50" rx="6" fill="#c8a03a" stroke="{O}" stroke-width="4"/>'
            '<text x="810" y="895" text-anchor="middle" font-size="28" font-weight="800" fill="#111">STOLEN</text>'
            '<rect y="1290" width="1080" height="630" fill="#3a2a22"/>'
            + "".join(f'<path d="M0 {y} H1080" stroke="#2e2019" stroke-width="6"/>' for y in (1360, 1480, 1640, 1840))
            + '<path d="M0 1290 H1080" stroke="#c8a03a" stroke-width="8"/></svg>')


# ---------------------------------------------------------------- shots
CU = (110, 330, 860)
SHOTS = [
    ("gallery", [("RAFI", (440, 640, 600), dict(brows="angry", wet=True))], "hook"),
    ("gallery", [("CLARA", CU, dict(brows="raised", mouth="smile"))], ""),
    ("gallery", [("DEV", CU, dict(brows="worried", mouth="frown", wet=True))], ""),
    ("gallery", [("MARCUS", CU, dict(brows="smug", mouth="smirk"))], ""),
    ("gallery", [("CLARA", (-60, 700, 460), dict(brows="raised")), ("DEV", (310, 700, 460), dict(brows="worried", wet=True)),
                 ("MARCUS", (680, 700, 460), dict(brows="smug", mouth="smirk"))], "clock"),
    ("speed", [("RAFI", CU, dict(brows="angry", mouth="frown", wet=True))], "flash"),
    ("speed", [("MARCUS", CU, dict(brows="worried", mouth="shock", shock=True))], "stamp"),  # reaction shot, Rafi talking
    ("speedred", [("MARCUS", CU, dict(brows="angry", mouth="frown"))], ""),
    ("gallery", [("RAFI", (220, 640, 640), dict(brows="smug", mouth="smile", wet=True))], "next"),
]


def _bg(kind: str) -> str:
    return {"gallery": gallery(), "speed": speed(), "speedred": speed("#ff5a5a")}[kind]


def shot(i: int, line: dict) -> str:
    bg, people, extra = SHOTS[i]
    hidden = "" if i == 0 else ' style="opacity:0"'
    h = f'<div class="view" id="V{i}"{hidden}>' + _bg(bg)
    for who, (x, y, w), mood in people:
        h += f'<div class="who" style="left:{x}px;top:{y}px">{cast(who, f"v{i}{who.lower()}", width=w, **mood)}</div>'
    if line["who"] != "NAR":
        h += f'<div class="plate" style="background:{PLATE[line["who"]]}">{line["who"]}</div>'
    h += {
        "hook": '<div class="ttl"><h1>SPOT THE LIE</h1><h2>DETECTIVE RAFI &middot; EP 3 &middot; NOT ONE DROP</h2></div>'
                '<div class="hook"><span>ONE OF THESE 3 IS LYING</span></div>',
        "clock": '<div id="clock"><span id="kq">?</span>'
                 + "".join(f'<span id="k{n}" style="opacity:0">{n}</span>' for n in (3, 2, 1)) + "</div>",
        "flash": '<div id="flash" style="opacity:0"></div>',
        "stamp": '<div class="stamp2" id="st"><span>NOT ONE DROP.</span></div>',
        "next": '<div class="nx"><h1>NEXT WEEK</h1><h2>EPISODE 4</h2></div>'
                '<div class="pill gold" style="top:1330px"><span>FOLLOW DETECTIVE RAFI</span></div>',
        "": "",
    }[extra]
    return h + "</div>"


def build(task: Path, out: Path) -> Path:
    lines = json.loads((task / "lines.json").read_text(encoding="utf-8"))
    assert len(lines) == len(SHOTS), (len(lines), len(SHOTS))
    srt = task / "subtitle.srt"
    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    pop = 'tl.fromTo("%s",{scale:1.08},{scale:1,duration:.25,ease:"power3.out",immediateRender:false},@);'

    for i, ln in enumerate(lines):
        t0, t1 = ln["start"], ln["end"]
        if i:
            add(t0, f'tl.set("#V{i - 1}",{{opacity:0}},@);')
            add(t0, f'tl.set("#V{i}",{{opacity:1}},@);')
            add(t0, pop % f"#V{i}")
        if ln["who"] != "NAR" and any(w == ln["who"] for w, *_ in SHOTS[i][1]):
            k = int((t1 - t0 - 0.05) / 0.26)
            if k:
                add(t0 + 0.05, f'tl.to("#v{i}{ln["who"].lower()}-mo",{{opacity:1,duration:.13,yoyo:true,'
                                f'repeat:{2 * k - 1},ease:"steps(1)"}},@);')
        for j, (who, _pos, _m) in enumerate(SHOTS[i][1]):
            t = t0 + 0.6 + 0.45 * j
            if t + 0.12 < t1:
                add(t, f'tl.to("#v{i}{who.lower()}-eyes",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,'
                       f'repeat:1}},@);')

    cd = lines[COUNT]
    for n in (3, 2, 1):
        word = {3: "three", 2: "two", 1: "one"}[n]
        nth = _nth_one(srt, cd["start"]) if word == "one" else _nth_after(srt, word, cd["start"])
        t = max(cd["start"], min(word_time(srt, word, nth), cd["end"]))
        prev = "#kq" if n == 3 else f"#k{n + 1}"
        add(t, f'tl.set("{prev}",{{opacity:0}},@);tl.set("#k{n}",{{opacity:1}},@);')
        add(t, pop % "#clock")
    tr = lines[REVEAL]["start"]
    add(tr, 'tl.set("#flash",{opacity:1},@);')
    add(tr + 0.02, 'tl.to("#flash",{opacity:0,duration:.35},@);')
    add(tr, 'tl.set("#speedmark",{opacity:1},@);')
    add(lines[STAMP]["start"] + 0.9, pop % "#st")
    t_back = word_time(srt, "follow")
    add(t_back, f'tl.set("#V{len(lines) - 1}",{{opacity:0}},@);')
    add(t_back, 'tl.set("#V0",{opacity:1},@);')
    add(t_back, pop % "#V0")

    js.sort(key=lambda x: x[0])
    html = "".join(shot(i, ln) for i, ln in enumerate(lines)) + '<b id="speedmark" style="opacity:0"></b>'
    spec = {"bgm_volume": 0.10, "theme": THEME, "css": CSS3,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js, "html": html}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


def _nth_after(srt: Path, word: str, after: float) -> int:
    n = 1
    while word_time(srt, word, n) < after:
        n += 1
    return n


if __name__ == "__main__":
    print(build(TASK, Path(__file__).with_name("ep3_scenes.json")))
