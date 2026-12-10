"""Anime-style bust portraits (original designs) for the motion-comic episodes.

bust(cid, **look) returns an <svg> 600x720 viewBox bust with parts the timeline can drive:
  #{cid}-eyes    blink (scaleY)            #{cid}-mo   open mouth, opacity 0 (flap while talking)
  #{cid}-sweat   sweat drop, opacity 0     #{cid}-shock  "!" mark, opacity 0
  wet=True draws rain drops on the hair, a drip off the chin and streaks on the clothes (rain clues).
Expressions are baked per instance (brows / mouth), so each shot can use its own mood.
"""

from __future__ import annotations

O = "#1a1020"  # line colour

HAIR = {  # (back mass, front bangs) paths in the 600x720 box
    "spiky": ("M140 340 L118 250 L150 262 L126 172 L176 192 L176 108 L226 140 L246 66 L290 114 L322 50 L352 112 "
              "L398 70 L406 140 L454 108 L442 190 L484 174 L456 262 L484 250 L460 340 Z",
              "M162 280 C146 150 228 82 310 88 C402 90 458 160 440 280 L414 212 L400 268 L372 196 L350 258 L326 186 "
              "L302 254 L278 184 L254 258 L232 200 L212 266 L190 210 Z"),
    "bob": ("M136 500 C104 300 150 84 300 78 C452 84 498 300 466 500 L404 488 L414 330 L186 330 L196 488 Z",
            "M166 296 C158 160 230 100 300 100 C372 100 444 160 436 296 L414 236 L384 254 L362 210 L332 250 L300 202 "
            "L270 250 L240 210 L218 254 L188 236 Z"),
    "short": ("M156 312 L146 230 C150 150 214 88 300 86 C388 88 452 150 456 230 L446 312 L430 250 L172 250 Z",
              "M168 270 C160 170 230 110 300 108 C372 110 440 170 432 270 L410 220 L392 246 L376 204 L350 232 L330 194 "
              "L300 226 L272 194 L250 234 L226 206 L206 248 L188 224 Z"),
    "slick": ("M160 300 C148 160 220 84 300 80 C382 84 452 160 440 300 L426 236 L174 236 Z",
              "M166 252 C170 140 250 96 322 102 C404 108 446 172 434 254 C422 206 392 186 352 180 L374 226 L326 184 "
              "C280 182 222 198 166 252 Z"),
}
SPIKES: dict = {}

BROWS = {"neutral": (0, 0), "angry": (14, 10), "worried": (-12, -6), "raised": (-4, -14), "smug": (6, -4)}


def _eye(cx: float, cy: float, iris: str, h: float, flip: bool) -> str:
    ox, oy, s = (cx + 42, cy - 12, 1) if flip else (cx - 42, cy - 8, -1)  # wing on the outer corner
    wing = f'<path d="M{ox} {oy} l{s * 14} -8" stroke="{O}" stroke-width="7" stroke-linecap="round"/>'
    return (f'<path d="M{cx - 38} {cy - 6} Q{cx} {cy - 36 * h} {cx + 38} {cy - 8} Q{cx + 34} {cy + 30 * h} {cx} {cy + 33 * h} '
            f'Q{cx - 34} {cy + 30 * h} {cx - 38} {cy - 6} Z" fill="#fff"/>'
            f'<ellipse cx="{cx}" cy="{cy + 5}" rx="21" ry="{27 * h}" fill="{iris}"/>'
            f'<ellipse cx="{cx}" cy="{cy - 8 * h}" rx="21" ry="{13 * h}" fill="#000" opacity=".35"/>'
            f'<ellipse cx="{cx}" cy="{cy + 6}" rx="9" ry="{13 * h}" fill="#111"/>'
            f'<circle cx="{cx + 8}" cy="{cy - 8 * h}" r="7" fill="#fff"/><circle cx="{cx - 8}" cy="{cy + 16 * h}" r="3.5" fill="#fff"/>'
            f'<path d="M{cx - 42} {cy - 8} Q{cx} {cy - 42 * h} {cx + 42} {cy - 12}" stroke="{O}" stroke-width="9" fill="none" '
            f'stroke-linecap="round"/>{wing}'
            f'<path d="M{cx - 18} {cy + 34 * h} Q{cx} {cy + 38 * h} {cx + 18} {cy + 33 * h}" stroke="{O}" stroke-width="3" fill="none"/>')


def _mouth(kind: str) -> str:
    return {
        "neutral": f'<path d="M284 464 Q300 470 316 464" stroke="{O}" stroke-width="4" fill="none" stroke-linecap="round"/>',
        "smile": f'<path d="M278 458 Q300 480 322 458" stroke="{O}" stroke-width="4.5" fill="none" stroke-linecap="round"/>',
        "frown": f'<path d="M282 472 Q300 458 318 472" stroke="{O}" stroke-width="4.5" fill="none" stroke-linecap="round"/>',
        "smirk": f'<path d="M282 466 Q306 474 324 456" stroke="{O}" stroke-width="4.5" fill="none" stroke-linecap="round"/>',
        "shock": f'<ellipse cx="300" cy="468" rx="12" ry="16" fill="#5a1a24" stroke="{O}" stroke-width="4"/>',
    }[kind]


def bust(cid: str, *, skin="#f1c9a5", shade="#d9a47e", hair="spiky", hair_color="#1d1b2e", hair_hi="#4a4870",
         iris="#6b4a2a", eye_h=1.0, brows="neutral", mouth="neutral", outfit="#2f4f8a", outfit_dark="#22396a",
         shirt="#f4f1ea", tie=None, lapels=False, earrings=None, blush=False, sweat=False, shock=False,
         wet=False, width=600) -> str:
    back, front = HAIR[hair]
    da, dy = BROWS[brows]
    h = width * 720 / 600
    p = [f'<svg id="{cid}" width="{width}" height="{h:.0f}" viewBox="0 0 600 720" overflow="visible">',
         f'<defs><clipPath id="{cid}-fc"><path d="M178 230 C178 120 422 120 422 230 L422 300 C420 400 380 470 300 515 '
         f'C220 470 180 400 178 300 Z"/></clipPath></defs>',
         f'<path d="{back}" fill="{hair_color}" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>',
         # body
         f'<path d="M40 720 C50 630 140 590 232 574 L300 612 L368 574 C460 590 550 630 560 720 Z" fill="{outfit}" '
         f'stroke="{O}" stroke-width="6"/>',
         f'<path d="M560 720 C552 650 500 610 440 592 L470 720 Z" fill="{outfit_dark}"/>',
         f'<path d="M248 576 L300 660 L352 576 L330 568 L300 612 L270 568 Z" fill="{shirt}" stroke="{O}" stroke-width="5"/>']
    if tie:
        p.append(f'<path d="M290 616 L310 616 L318 700 L300 716 L282 700 Z" fill="{tie}" stroke="{O}" stroke-width="5"/>')
    if lapels:
        p += [f'<path d="M232 574 L300 700 L250 720 L190 600 Z" fill="{outfit_dark}" stroke="{O}" stroke-width="5"/>',
              f'<path d="M368 574 L300 700 L350 720 L410 600 Z" fill="{outfit_dark}" stroke="{O}" stroke-width="5"/>',
              f'<path d="M232 574 L200 520 L262 560 Z M368 574 L400 520 L338 560 Z" fill="{outfit}" stroke="{O}" stroke-width="5"/>']
    p += [f'<rect x="258" y="462" width="84" height="126" fill="{skin}" stroke="{O}" stroke-width="6"/>',
          f'<path d="M261 466 L339 466 L339 520 Q300 546 261 520 Z" fill="{shade}"/>',
          *[f'<ellipse cx="{x}" cy="335" rx="18" ry="32" fill="{skin}" stroke="{O}" stroke-width="6"/>' for x in (178, 422)],
          f'<path d="M178 230 C178 120 422 120 422 230 L422 300 C420 400 380 470 300 515 C220 470 180 400 178 300 Z" '
          f'fill="{skin}" stroke="{O}" stroke-width="6"/>',
          # cel shadow under the bangs and down one cheek, clipped to the face
          f'<g clip-path="url(#{cid}-fc)"><path d="{front}" fill="{shade}" transform="translate(0 18)"/>'
          f'<path d="M422 250 C416 380 380 455 300 515 L360 515 C410 450 430 360 430 250 Z" fill="{shade}"/></g>']
    if blush:
        p += [f'<ellipse cx="{x}" cy="420" rx="26" ry="10" fill="#ff8a8a" opacity=".45"/>' for x in (228, 372)]
    if earrings:
        p += [f'<circle cx="{x}" cy="372" r="8" fill="{earrings}" stroke="{O}" stroke-width="3"/>' for x in (176, 424)]
    p += [f'<g id="{cid}-eyes"><g transform="translate(234 352) scale(1.12) translate(-234 -352)">{_eye(234, 350, iris, eye_h, False)}</g>'
          f'<g transform="translate(366 352) scale(1.12) translate(-366 -352)">{_eye(366, 350, iris, eye_h, True)}</g></g>',
          f'<g id="{cid}-brows" stroke="{O}" stroke-width="8" stroke-linecap="round" fill="none">'
          f'<path d="M204 {292 + dy} Q240 {280 + dy} 276 {290 + dy}" transform="rotate({da} 240 {290 + dy})"/>'
          f'<path d="M324 {290 + dy} Q360 {280 + dy} 396 {292 + dy}" transform="rotate({-da} 360 {290 + dy})"/></g>',
          f'<path d="M304 404 L296 426 L308 428" stroke="{O}" stroke-width="3.5" fill="none" stroke-linecap="round" '
          f'stroke-linejoin="round"/>',
          _mouth(mouth),
          f'<g id="{cid}-mo" opacity="0"><path d="M282 456 Q300 452 318 456 Q316 486 300 488 Q284 486 282 456 Z" '
          f'fill="#5a1a24" stroke="{O}" stroke-width="4"/><ellipse cx="300" cy="479" rx="10" ry="5" fill="#e0707a"/></g>',
          f'<path d="{front}" fill="{hair_color}" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>',
          *[f'<path d="{s}" fill="{hair_color}" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>' for s in SPIKES.get(hair, [])],
          f'<path d="M226 150 Q300 118 378 148" stroke="{hair_hi}" stroke-width="12" fill="none" stroke-linecap="round" '
          f'opacity=".7"/>',
          *([f'<path d="M{x} {y} q-11 18 0 25 q11 -7 0 -25 Z" fill="#8fd3ff" stroke="{O}" stroke-width="3.5"/>'
             for x, y in ((210, 196), (300, 150), (392, 186), (160, 300), (446, 312), (300, 528), (196, 610), (420, 640))]
            + [f'<path d="M{x} {y} l-6 34" stroke="#bfe6ff" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
               for x, y in ((110, 660), (150, 680), (470, 650), (510, 676), (240, 690))] if wet else []),
          f'<path id="{cid}-sweat" opacity="{int(sweat)}" d="M448 250 q-16 26 0 34 q16 -8 0 -34 Z" fill="#8fd3ff" stroke="{O}" '
          f'stroke-width="4"/>',
          f'<g id="{cid}-shock" opacity="{int(shock)}"><path d="M470 150 l24 -60 l18 8 l-30 58 Z M466 172 l10 4 l-6 12 l-10 -4 Z" '
          f'fill="#ffd23f" stroke="{O}" stroke-width="5"/></g>',
          "</svg>"]
    return "".join(p)


CAST = {
    "RAFI": dict(skin="#e9b98f", shade="#c8916a", hair="spiky", hair_color="#1d1b2e", hair_hi="#4d4a7a", iris="#d9921f",
                 outfit="#c9a46a", outfit_dark="#a8844e", shirt="#2a2f45", tie="#b8323a", lapels=True),
    "MAYA": dict(skin="#f3cfae", shade="#dcab86", hair="bob", hair_color="#5a2e1e", hair_hi="#94573a", iris="#3f8a5a",
                 outfit="#2f4f8a", outfit_dark="#22396a", shirt="#f4f1ea", earrings="#ffd23f", blush=True),
    "BEN": dict(skin="#c98a5e", shade="#a96e47", hair="short", hair_color="#141414", hair_hi="#3d3d3d", iris="#4a3020",
                outfit="#262626", outfit_dark="#141414", shirt="#f4f1ea", tie="#262626"),
    "VICTOR": dict(skin="#f0c8a0", shade="#d3a27c", hair="slick", hair_color="#6b6f7a", hair_hi="#a3a8b5", iris="#4a6a9a",
                   eye_h=0.78, outfit="#5a1f2e", outfit_dark="#3f1420", shirt="#f4f1ea", tie="#c8a03a", lapels=True),
}


CAST.update({
    "CLARA": dict(skin="#f6d6b8", shade="#ddb193", hair="bob", hair_color="#16161f", hair_hi="#4a4a6a", iris="#8a55c8",
                  outfit="#3b3b4a", outfit_dark="#2a2a36", shirt="#f4f1ea", earrings="#cfd6e0", blush=True),
    "DEV": dict(skin="#a86e48", shade="#8a5532", hair="short", hair_color="#141414", hair_hi="#3d3d3d", iris="#3a2416",
                outfit="#2f8a4a", outfit_dark="#1f6a36", shirt="#f2c230"),
    "MARCUS": dict(skin="#f3d2b4", shade="#d9ad8c", hair="slick", hair_color="#d9b45a", hair_hi="#f4dc96", iris="#3a8a8a",
                   eye_h=0.82, outfit="#1f2a4a", outfit_dark="#141c34", shirt="#f4f1ea", tie="#4a9adf", lapels=True),
})


def cast(who: str, cid: str, **mood) -> str:
    return bust(cid, **{**CAST[who], **mood})
