"""Detective Rafi, episode 2 "The Twelfth Floor": the first motion-comic episode -> ep2_scenes.json.

User request 2026-12-07: make it look like a real anime scene, with characters talking to each other. Each line is
voiced separately (dialogue.py -> lines.json). Each line gets its own shot V<i>: a background plus anime busts
(anime.py). The speaker's mouth flaps for the length of the line, and a name plate shows who's talking. Close-ups,
two-shots and reaction shots. Speed lines and a white flash only once the countdown is over.
Clue: both lifts have been out of order since nine (the sign is on screen from frame 0, and Rafi arrives
panting up the stairs). Victor says he "came straight up in the lift" five minutes ago.
Loop: on the last narrator line ("follow") it cuts back to V0, which is frame 0.
"""

import json
import math
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
from anime import cast  # noqa: E402
from timing import audio_len, word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000019"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD, RED, O = "#ffd23f", "#ff5a5a", "#1a1020"
PLATE = {"RAFI": "#c9a46a", "MAYA": "#7ab8ff", "BEN": "#cfcfcf", "VICTOR": "#ff7a9c", "NAR": GOLD}

THEME = {"bg1": "#0e0a1c", "bg2": "#1b1530", "blob1": "#2a1f4a", "blob2": "#3a2a5a", "blob3": "#1f1838",
         "accent": RED, "accent2": "#7ab8ff", "accent3": GOLD, "box": "#0a0814"}

CSS = """
.inner { left:0; right:0; top:0; height:1920px; display:block; text-align:left; }
#bar { display:none; }
#caps .cap { top:1590px; }
.view { position:absolute; inset:0; overflow:hidden; }
.bg { position:absolute; left:0; top:0; }
.who { position:absolute; }
.plate { position:absolute; left:70px; top:1468px; padding:6px 26px; border-radius:16px; color:#111; font-size:44px;
  letter-spacing:2px; border:5px solid #111; box-shadow:0 6px 0 #000; }
.ttl { position:absolute; left:60px; right:60px; top:130px; text-align:center; }
.ttl h1 { margin:0; font-size:92px; line-height:1; color:%(g)s; text-shadow:0 8px 0 #000; letter-spacing:2px; }
.ttl h2 { margin:12px 0 0; font-size:42px; color:#fff; text-shadow:0 5px 0 #000; }
.hook { position:absolute; left:0; right:0; top:1300px; text-align:center; }
.hook span, .pill span { display:inline-block; padding:12px 28px; border-radius:22px; background:%(r)s; color:#fff;
  font-size:46px; border:6px solid #111; box-shadow:0 8px 0 #000; white-space:nowrap; }
.pill { position:absolute; left:0; right:0; text-align:center; }
.pill.gold span { background:%(g)s; color:#111; }
#clock { position:absolute; left:50%%; margin-left:-110px; top:260px; width:220px; height:220px; border-radius:50%%;
  background:%(g)s; color:#111; font-size:150px; display:flex; align-items:center; justify-content:center;
  box-shadow:0 10px 0 #000; border:8px solid #111; }
#clock span { position:absolute; }
.stamp2 { position:absolute; left:0; right:0; top:300px; text-align:center; transform:rotate(-4deg); }
.stamp2 span { display:inline-block; padding:10px 26px; font-size:62px; color:%(g)s; border:10px solid %(g)s;
  border-radius:18px; background:rgba(10,8,20,.9); white-space:nowrap; }
#flash { position:absolute; inset:0; background:#fff; }
.nx { position:absolute; left:0; right:0; top:300px; text-align:center; }
.nx h1 { margin:0; font-size:110px; color:%(g)s; text-shadow:0 8px 0 #000; }
.nx h2 { margin:10px 0 0; font-size:56px; color:#fff; text-shadow:0 6px 0 #000; }
""" % {"g": GOLD, "r": RED}


# ---------------------------------------------------------------- backgrounds (1080x1920)
def corridor(lift=True) -> str:
    p = ['<svg class="bg" width="1080" height="1920" viewBox="0 0 1080 1920">',
         '<rect width="1080" height="1920" fill="#2b2140"/>',
         '<rect y="0" width="1080" height="330" fill="#0e0a1c"/>',
         '<rect y="330" width="1080" height="60" fill="#3a2d55"/>',
         *[f'<rect x="{x}" y="390" width="10" height="900" fill="#33284d"/>' for x in range(60, 1080, 160)],
         *[f'<circle cx="{x}" cy="420" r="16" fill="#ffe9a8"/><polygon points="{x},430 {x - 90},700 {x + 90},700" '
           f'fill="#ffe9a8" opacity=".07"/>' for x in (180, 540, 900)],
         '<rect y="1290" width="1080" height="630" fill="#6a1f2e"/>',
         *[f'<path d="M0 {y} H1080" stroke="#5a1826" stroke-width="6"/>' for y in (1360, 1480, 1640, 1840)],
         '<path d="M0 1290 H1080" stroke="#c8a03a" stroke-width="8"/>']
    if lift:  # the clue, readable even behind a bust
        p += [f'<rect x="60" y="560" width="420" height="730" rx="8" fill="#9aa3b5" stroke="{O}" stroke-width="8"/>',
              f'<path d="M270 568 V1290" stroke="{O}" stroke-width="6"/>',
              f'<rect x="200" y="470" width="140" height="70" rx="10" fill="#111" stroke="{O}" stroke-width="5"/>',
              '<text x="270" y="520" text-anchor="middle" font-size="44" font-weight="800" fill="#ff5a5a">12</text>',
              f'<g transform="rotate(-6 270 800)"><rect x="96" y="730" width="348" height="140" rx="10" fill="#ffd23f" '
              f'stroke="{O}" stroke-width="7"/>'
              '<text x="270" y="790" text-anchor="middle" font-size="50" font-weight="900" fill="#111">OUT OF</text>'
              '<text x="270" y="848" text-anchor="middle" font-size="50" font-weight="900" fill="#111">ORDER</text></g>']
    for x, n in ((620, "1201"), (880, "1202")):
        p += [f'<rect x="{x}" y="640" width="200" height="650" rx="6" fill="#4a2a1e" stroke="{O}" stroke-width="7"/>',
              f'<rect x="{x + 50}" y="690" width="100" height="44" rx="6" fill="#c8a03a"/>',
              f'<text x="{x + 100}" y="724" text-anchor="middle" font-size="32" font-weight="800" fill="#111">{n}</text>',
              f'<circle cx="{x + 170}" cy="980" r="12" fill="#c8a03a"/>']
    return "".join(p) + "</svg>"


def room() -> str:
    return ('<svg class="bg" width="1080" height="1920" viewBox="0 0 1080 1920">'
            '<rect width="1080" height="1920" fill="#3a2a3e"/><rect y="0" width="1080" height="330" fill="#0e0a1c"/>'
            f'<rect x="120" y="420" width="840" height="560" fill="#0b1433" stroke="{O}" stroke-width="10"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{1000 - y}" fill="#1b2752"/>'
                      for x, y, w in ((150, 700, 120), (300, 600, 90), (420, 760, 140), (600, 640, 110), (740, 720, 180)))
            + "".join(f'<rect x="{x}" y="{y}" width="16" height="22" fill="#ffd23f" opacity=".8"/>'
                      for x, y in ((180, 740), (220, 800), (320, 650), (450, 800), (630, 690), (790, 760), (860, 820)))
            + f'<path d="M540 420 V980 M120 700 H960" stroke="{O}" stroke-width="8"/>'
            '<rect y="1100" width="1080" height="820" fill="#5a4a3a"/>'
            + "".join(f'<path d="M0 {y} H1080" stroke="#4a3a2c" stroke-width="5"/>' for y in (1180, 1320, 1500, 1720))
            + f'<rect x="640" y="980" width="440" height="220" rx="20" fill="#f4f1ea" stroke="{O}" stroke-width="8"/>'
            f'<rect x="640" y="960" width="440" height="60" rx="20" fill="#c23b6b" stroke="{O}" stroke-width="8"/>'
            # Mr Hale, face down, and the golf trophy
            '<ellipse cx="420" cy="1395" rx="280" ry="30" fill="#000" opacity=".35"/>'
            f'<rect x="300" y="1330" width="260" height="74" rx="32" fill="#3a3a5a" stroke="{O}" stroke-width="7"/>'
            f'<rect x="550" y="1342" width="210" height="48" rx="20" fill="#2a2238" stroke="{O}" stroke-width="7"/>'
            f'<circle cx="262" cy="1364" r="46" fill="#e0b48a" stroke="{O}" stroke-width="7"/>'
            '<path d="M226 1340 q34 -30 74 -4" stroke="#bfc4cc" stroke-width="18" fill="none"/>'
            f'<g transform="rotate(70 860 1440)"><rect x="830" y="1400" width="60" height="22" fill="#c8a03a" stroke="{O}" '
            f'stroke-width="5"/><path d="M836 1400 L884 1400 L870 1340 L850 1340 Z" fill="#ffd23f" stroke="{O}" '
            f'stroke-width="5"/><circle cx="860" cy="1322" r="22" fill="#ffd23f" stroke="{O}" stroke-width="5"/></g>'
            '<text x="540" y="400" text-anchor="middle" font-size="40" font-weight="800" fill="#ffd23f">ROOM 1203</text>'
            "</svg>")


def speed(colour="#fff") -> str:
    rays = "".join(f'<polygon points="540,900 {540 + 1400 * math.cos(a):.0f},{900 + 1400 * math.sin(a):.0f} '
                   f'{540 + 1400 * math.cos(a + .03):.0f},{900 + 1400 * math.sin(a + .03):.0f}" fill="{colour}" opacity=".5"/>'
                   for a in [k * 2 * math.pi / 56 for k in range(56)])
    return (f'<svg class="bg" width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" '
            f'fill="#2a0e1a"/>{rays}<circle cx="540" cy="900" r="300" fill="#2a0e1a" opacity=".9"/></svg>')


# ---------------------------------------------------------------- shots
# per line: background, [(who, cid-suffix, x, y, width, mood)], extras html
CU = (110, 330, 860)  # close-up: left, top, width
L2, R2 = (-40, 640, 600), (520, 640, 600)  # two-shot left / right
SHOTS = [
    ("corridor", [("RAFI", (500, 560, 620), dict(brows="worried", mouth="shock", sweat=True))], "hook"),
    ("corridor", [("RAFI", L2, dict(brows="worried", sweat=True)), ("MAYA", R2, dict(brows="worried", sweat=True))], ""),
    ("corridor0", [("RAFI", CU, dict(brows="angry"))], ""),
    ("corridor0", [("MAYA", CU, dict(brows="worried", mouth="frown", shock=True))], ""),
    ("room", [("RAFI", (560, 820, 560), dict(brows="angry", mouth="frown"))], ""),
    ("corridor0", [("RAFI", CU, dict(brows="angry"))], ""),
    ("corridor0", [("MAYA", CU, dict(brows="worried", sweat=True))], ""),
    ("corridor0", [("BEN", CU, dict(brows="raised"))], ""),
    ("corridor", [("VICTOR", (300, 560, 760), dict(brows="smug", mouth="smirk"))], ""),
    ("corridor0", [("RAFI", CU, dict(brows="smug", mouth="smirk"))], ""),
    ("corridor", [("MAYA", (-60, 700, 460), dict(brows="worried", sweat=True)), ("BEN", (310, 700, 460), dict(brows="raised")),
                  ("VICTOR", (680, 700, 460), dict(brows="smug", mouth="smirk"))], "clock"),
    ("speed", [("RAFI", CU, dict(brows="angry", mouth="frown"))], "flash"),
    ("speed", [("VICTOR", CU, dict(brows="worried", mouth="shock", sweat=True, shock=True))], ""),
    ("speedred", [("VICTOR", CU, dict(brows="angry", mouth="frown", sweat=True))], ""),
    ("corridor0", [("RAFI", CU, dict(brows="smug", mouth="smirk"))], "stamp"),
    ("corridor0", [("RAFI", (220, 640, 640), dict(brows="smug", mouth="smile"))], "next"),
]


def _bg(kind: str) -> str:
    return {"corridor": corridor(True), "corridor0": corridor(False), "room": room(), "speed": speed(),
            "speedred": speed("#ff5a5a")}[kind]


def shot(i: int, line: dict) -> str:
    bg, people, extra = SHOTS[i]
    hidden = "" if i == 0 else ' style="opacity:0"'
    h = f'<div class="view" id="V{i}"{hidden}>' + _bg(bg)
    for who, (x, y, w), mood in people:
        h += f'<div class="who" style="left:{x}px;top:{y}px">{cast(who, f"v{i}{who.lower()}", width=w, **mood)}</div>'
    if line["who"] != "NAR":
        h += f'<div class="plate" style="background:{PLATE[line["who"]]}">{line["who"]}</div>'
    h += {
        "hook": '<div class="ttl"><h1>DETECTIVE RAFI</h1><h2>EP 2 &middot; THE TWELFTH FLOOR</h2></div>'
                '<div class="hook"><span>ONE OF THEM WILL LIE TO HIM</span></div>',
        "clock": '<div id="clock"><span id="kq">?</span>'
                 + "".join(f'<span id="k{n}" style="opacity:0">{n}</span>' for n in (3, 2, 1)) + "</div>",
        "flash": '<div id="flash" style="opacity:0"></div>',
        "stamp": '<div class="stamp2" id="st"><span>TWELVE FLOORS. ONE LIE.</span></div>',
        "next": '<div class="nx"><h1>NEXT WEEK</h1><h2>EPISODE 3</h2></div>'
                '<div class="pill gold" style="top:1330px"><span>FOLLOW DETECTIVE RAFI</span></div>',
        "": "",
    }[extra]
    return h + "</div>"


def build(task: Path, out: Path) -> Path:
    lines = json.loads((task / "lines.json").read_text(encoding="utf-8"))
    assert len(lines) == len(SHOTS), (len(lines), len(SHOTS))
    srt = task / "subtitle.srt"
    end = audio_len(srt) + 0.5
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
            k = int((t1 - t0 - 0.05) / 0.26)  # open+close cycles that fit inside the line
            if k:
                add(t0 + 0.05, f'tl.to("#v{i}{ln["who"].lower()}-mo",{{opacity:1,duration:.13,yoyo:true,'
                                f'repeat:{2 * k - 1},ease:"steps(1)"}},@);')
        for j, (who, _pos, _m) in enumerate(SHOTS[i][1]):  # everyone on screen blinks once
            t = t0 + 0.6 + 0.45 * j
            if t + 0.12 < t1:
                add(t, f'tl.to("#v{i}{who.lower()}-eyes",{{scaleY:.1,transformOrigin:"50% 50%",duration:.06,yoyo:true,'
                       f'repeat:1}},@);')

    cd = lines[10]  # "Three. Two. One."
    for n, nth in ((3, 1), (2, 1), (1, 1)):
        word = {3: "three", 2: "two", 1: "one"}[n]
        t = max(cd["start"], min(word_time(srt, word, nth if word != "one" else _nth_one(srt, cd["start"])), cd["end"]))
        prev = "#kq" if n == 3 else f"#k{n + 1}"
        add(t, f'tl.set("{prev}",{{opacity:0}},@);tl.set("#k{n}",{{opacity:1}},@);')
        add(t, pop % "#clock")
    t11 = lines[11]["start"]
    add(t11, 'tl.set("#flash",{opacity:1},@);')
    add(t11 + 0.02, 'tl.to("#flash",{opacity:0,duration:.35},@);')
    add(t11, 'tl.set("#speedmark",{opacity:1},@);')
    add(lines[14]["start"], pop % "#st")
    t_back = word_time(srt, "follow")
    add(t_back, f'tl.set("#V{len(lines) - 1}",{{opacity:0}},@);')
    add(t_back, 'tl.set("#V0",{opacity:1},@);')
    add(t_back, pop % "#V0")

    js.sort(key=lambda x: x[0])
    html = "".join(shot(i, ln) for i, ln in enumerate(lines)) + '<b id="speedmark" style="opacity:0"></b>'
    spec = {"bgm_volume": 0.10, "theme": THEME, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js, "html": html}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


def _nth_one(srt: Path, after: float) -> int:
    n = 1
    while word_time(srt, "one", n) < after:
        n += 1
    return n


if __name__ == "__main__":
    print(build(TASK, Path(__file__).with_name("ep2_scenes.json")))
