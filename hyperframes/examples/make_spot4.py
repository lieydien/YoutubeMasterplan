"""Spot the Difference #2: the jewellery-shop break-in -> spot4_scenes.json.

Same format as make_spot3.py (#1 kept 45.3% of viewers, +3 subs in 48 h), with a new room and one subtler
difference so the timer feels tight: the door sign (OPEN -> CLOSED), the missing middle ring, and the security
camera turned the other way.
"""

import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF / "examples"))
from make_spot3 import O, PH, PW, build  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000023"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
HITS = {"sign": (155, 250, 95), "ring": (500, 385, 64), "camera": (865, 100, 95)}


def ring(x: int, y: int) -> str:
    return (f'<circle cx="{x}" cy="{y}" r="36" fill="#5b1f4a" stroke="{O}" stroke-width="5"/>'
            f'<circle cx="{x}" cy="{y + 6}" r="17" fill="none" stroke="#ffd23f" stroke-width="7"/>'
            f'<circle cx="{x}" cy="{y - 13}" r="9" fill="#7ad7ff" stroke="{O}" stroke-width="3"/>')


def camera(b: bool) -> str:
    g = (f'<rect x="770" y="78" width="120" height="48" rx="10" fill="#dcdce4" stroke="{O}" stroke-width="6"/>'
         f'<rect x="752" y="86" width="26" height="32" rx="4" fill="#2a2a34" stroke="{O}" stroke-width="5"/>'
         '<circle cx="874" cy="92" r="7" fill="#ff3040"/>'
         f'<path d="M890 102 H930 V40" stroke="{O}" stroke-width="10" fill="none"/>')
    g = f'<g transform="rotate(18 900 102)">{g}</g>'
    return f'<g transform="translate(1730 0) scale(-1 1)">{g}</g>' if b else g


def scene(b: bool) -> str:
    s = [f'<svg width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}">',
         '<rect width="1000" height="720" fill="#2e3a4f"/>',
         '<rect y="520" width="1000" height="200" fill="#c9c1b0"/>',
         *[f'<path d="M{x} 520 V720" stroke="#ada592" stroke-width="4"/>' for x in range(0, 1000, 125)],
         *[f'<path d="M0 {y} H1000" stroke="#ada592" stroke-width="4"/>' for y in (585, 650)],
         f'<path d="M0 520 H1000" stroke="{O}" stroke-width="6"/>']
    # neon sign, same in both
    s += [f'<rect x="250" y="36" width="170" height="80" rx="14" fill="#1a1020" stroke="#ff4fd8" stroke-width="7"/>',
          '<text x="335" y="95" text-anchor="middle" font-size="50" font-weight="900" fill="#ff9bf0">GEMS</text>']
    # door with the hanging sign: OPEN in A, CLOSED in B
    word, col = ("CLOSED", "#ff5a5a") if b else ("OPEN", "#2bd46b")
    s += [f'<rect x="60" y="150" width="190" height="370" fill="#6b4630" stroke="{O}" stroke-width="7"/>',
          f'<rect x="85" y="300" width="140" height="190" fill="#a6d4ff" opacity=".35" stroke="{O}" stroke-width="5"/>',
          '<circle cx="228" cy="350" r="9" fill="#c8a03a"/>',
          f'<path d="M110 222 L155 185 L200 222" stroke="{O}" stroke-width="4" fill="none"/>',
          f'<rect x="78" y="220" width="154" height="62" rx="8" fill="{col}" stroke="{O}" stroke-width="5"/>',
          f'<text x="155" y="263" text-anchor="middle" font-size="32" font-weight="900" fill="#111">{word}</text>']
    # display case with three rings in A, the middle one gone in B
    s += [f'<rect x="290" y="430" width="420" height="92" fill="#5a3d2e" stroke="{O}" stroke-width="7"/>',
          f'<rect x="290" y="330" width="420" height="100" fill="#9fd0ff" opacity=".22" stroke="{O}" stroke-width="7"/>',
          ring(390, 385), ring(610, 385),
          (f'<circle cx="500" cy="385" r="36" fill="#5b1f4a" stroke="{O}" stroke-width="5"/>' if b else ring(500, 385))]
    # shelf with vases, plant, shards, camera, tape
    s += [f'<rect x="700" y="220" width="250" height="16" fill="#8a5a3a" stroke="{O}" stroke-width="5"/>',
          f'<path d="M730 220 q-10 -50 18 -70 q28 20 18 70 z" fill="#4fa3a5" stroke="{O}" stroke-width="5"/>',
          f'<rect x="800" y="160" width="50" height="60" rx="8" fill="#e0569b" stroke="{O}" stroke-width="5"/>',
          f'<path d="M880 220 q0 -60 30 -60 q30 0 30 60 z" fill="#ffd23f" stroke="{O}" stroke-width="5"/>',
          f'<rect x="860" y="440" width="70" height="80" fill="#8a5a3a" stroke="{O}" stroke-width="5"/>',
          f'<path d="M895 440 q-60 -60 -40 -110 M895 440 q10 -90 30 -100 M895 440 q50 -50 60 -90" stroke="#2f8f5b" '
          'stroke-width="16" fill="none" stroke-linecap="round"/>',
          *[f'<polygon points="{x},{y} {x + 24},{y + 6} {x + 8},{y + 22}" fill="#e8f6ff" stroke="{O}" stroke-width="3"/>'
            for x, y in ((330, 560), (420, 600), (560, 575), (640, 615))],
          camera(b),
          '<g transform="rotate(-10 800 660)"><rect x="590" y="636" width="430" height="50" fill="#ffd23f" '
          f'stroke="{O}" stroke-width="5"/><text x="790" y="672" text-anchor="middle" font-size="28" font-weight="900" '
          'fill="#111">DO NOT CROSS</text></g>']
    return "".join(s) + "</svg>"


if __name__ == "__main__":
    print(build(TASK, Path(__file__).with_name("spot4_scenes.json"), scene, HITS))
