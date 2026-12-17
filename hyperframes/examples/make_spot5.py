"""Spot the Difference #3: the office safe break-in -> spot5_scenes.json.

Checkpoint 2026-12-17: Spot the Difference #1 held 45.6% stayed-to-watch (+3 subs), Memorize His Face only
23.1%, so this format continues. Difficulty ramps easy -> medium -> hard: the safe door (closed -> open),
the phone handset (on the hook -> dangling off the desk), and the mug (red -> blue).
First Short on the original procedural BGM (hyperframes/bgm.py) after the Content ID claim on output003.mp3.
"""

import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF / "examples"))
from make_spot3 import O, PH, PW, build  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000024"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
HITS = {"safe": (815, 400, 150), "phone": (345, 400, 95), "mug": (575, 372, 62)}


def safe(b: bool) -> str:
    s = [f'<rect x="690" y="270" width="250" height="250" rx="12" fill="#7c8696" stroke="{O}" stroke-width="7"/>']
    if b:  # open: dark interior with gold bars, door swung out to the right
        s += [f'<rect x="712" y="292" width="206" height="206" fill="#14121c" stroke="{O}" stroke-width="5"/>',
              *[f'<rect x="{x}" y="{y}" width="58" height="26" rx="4" fill="#ffd23f" stroke="{O}" stroke-width="4"/>'
                for x, y in ((730, 466), (792, 466), (760, 438))],
              f'<path d="M940 282 L985 300 L985 510 L940 520 Z" fill="#9aa4b4" stroke="{O}" stroke-width="6"/>']
    else:  # closed: door with dial and handle
        s += [f'<rect x="712" y="292" width="206" height="206" rx="8" fill="#97a1b1" stroke="{O}" stroke-width="5"/>',
              f'<circle cx="815" cy="395" r="40" fill="#cfd5de" stroke="{O}" stroke-width="6"/>',
              *[f'<path d="M815 395 L{815 + 30 * c} {395 + 30 * s_}" stroke="{O}" stroke-width="4"/>'
                for c, s_ in ((1, 0), (0, 1), (-1, 0), (0, -1))],
              f'<rect x="870" y="380" width="30" height="30" rx="6" fill="#2a2a34" stroke="{O}" stroke-width="4"/>']
    return "".join(s)


def phone(b: bool) -> str:
    base = (f'<rect x="300" y="372" width="100" height="30" rx="8" fill="#2a2a34" stroke="{O}" stroke-width="5"/>'
            '<rect x="318" y="362" width="64" height="12" rx="4" fill="#44444f"/>')
    if b:  # handset off the hook, hanging below the desk edge on its cord
        return base + (f'<path d="M310 395 q-30 40 -10 70 q20 30 -5 60" stroke="{O}" stroke-width="4" fill="none"/>'
                       f'<rect x="270" y="520" width="80" height="26" rx="12" fill="#2a2a34" stroke="{O}" '
                       'stroke-width="5" transform="rotate(70 310 533)"/>')
    return base + (f'<rect x="296" y="346" width="108" height="24" rx="12" fill="#2a2a34" stroke="{O}" '
                   'stroke-width="5"/>')


def scene(b: bool) -> str:
    s = [f'<svg width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}">',
         '<rect width="1000" height="720" fill="#3b3550"/>',
         '<rect y="520" width="1000" height="200" fill="#9a6b45"/>',
         *[f'<path d="M0 {y} H1000" stroke="#7d5536" stroke-width="4"/>' for y in (560, 610, 665)],
         f'<path d="M0 520 H1000" stroke="{O}" stroke-width="6"/>']
    # window with blinds + framed certificate (same in both, kept off the timer at top centre)
    s += [f'<rect x="60" y="90" width="200" height="210" fill="#1d2b4a" stroke="{O}" stroke-width="7"/>',
          *[f'<path d="M62 {y} H258" stroke="#c9c1b0" stroke-width="9"/>' for y in range(110, 300, 24)],
          f'<rect x="590" y="110" width="150" height="110" fill="#f2e6c9" stroke="{O}" stroke-width="7"/>',
          '<path d="M615 145 H715 M615 168 H700 M615 191 H690" stroke="#8a7a5a" stroke-width="6"/>',
          '<circle cx="712" cy="192" r="12" fill="#e04848"/>']
    # desk with phone, papers, mug
    mug = "#3a7bff" if b else "#e04848"
    s += [f'<rect x="250" y="400" width="420" height="30" fill="#6b4630" stroke="{O}" stroke-width="7"/>',
          f'<rect x="270" y="430" width="26" height="90" fill="#5a3a26" stroke="{O}" stroke-width="5"/>',
          f'<rect x="624" y="430" width="26" height="90" fill="#5a3a26" stroke="{O}" stroke-width="5"/>',
          f'<rect x="430" y="384" width="90" height="16" fill="#ffffff" stroke="{O}" stroke-width="4" '
          'transform="rotate(-6 475 392)"/>',
          phone(b),
          f'<rect x="552" y="345" width="46" height="55" rx="6" fill="{mug}" stroke="{O}" stroke-width="5"/>',
          f'<path d="M598 358 q22 0 22 16 q0 16 -22 16" stroke="{O}" stroke-width="5" fill="none"/>']
    s.append(safe(b))
    # plant, scattered papers, tape (same in both)
    s += [f'<rect x="80" y="440" width="70" height="80" fill="#c46a3a" stroke="{O}" stroke-width="5"/>',
          f'<path d="M115 440 q-50 -50 -30 -100 M115 440 q5 -80 25 -95 M115 440 q45 -45 55 -85" stroke="#2f8f5b" '
          'stroke-width="16" fill="none" stroke-linecap="round"/>',
          *[f'<rect x="{x}" y="{y}" width="70" height="50" fill="#ffffff" stroke="{O}" stroke-width="4" '
            f'transform="rotate({r} {x + 35} {y + 25})"/>' for x, y, r in ((380, 560, 12), (520, 600, -18))],
          '<g transform="rotate(-10 800 660)"><rect x="590" y="636" width="430" height="50" fill="#ffd23f" '
          f'stroke="{O}" stroke-width="5"/><text x="790" y="672" text-anchor="middle" font-size="28" font-weight="900" '
          'fill="#111">DO NOT CROSS</text></g>']
    return "".join(s) + "</svg>"


if __name__ == "__main__":
    print(build(TASK, Path(__file__).with_name("spot5_scenes.json"), scene, HITS))
