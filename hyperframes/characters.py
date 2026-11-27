"""Original cartoon character busts as inline SVG (bold outline, flat cel shading).

No likeness of any real person or any game's character: faces are assembled from generic
parts (head, hair style, brows, beard, scar, jacket colour, accessories). Each call takes an
id prefix so GSAP can blink the eyes (`#<id>-eyes`) and bob the whole bust (`#<id>`).
"""

from __future__ import annotations

OUT = "#1a1020"

SKIN = {"tan": ("#d9a074", "#b97f56"), "light": ("#f0c4a0", "#d49f7a"),
        "brown": ("#9a6544", "#7a4c31"), "dark": ("#6b4430", "#523221")}


def character(cid: str, *, skin="tan", hair="slick", hair_color="#2a1c16", brows="flat",
              beard="stubble", mustache=False, scar=False, earring=False, chain=False,
              shades=False, jacket="#d23a3a", shirt="#f4f1ea", jaw=1.0, eye_gap=0,
              width=300, grey=False, scar_dy=0, stain=None) -> str:
    s, sd = SKIN[skin]
    jl, jr = 200 - 85 * jaw, 200 + 85 * jaw
    ex1, ex2 = 165 - eye_gap, 235 + eye_gap
    p: list[str] = []
    # jacket + shirt + neck
    p.append(f'<path d="M30 480 C40 385 115 352 200 352 C285 352 360 385 370 480 Z" fill="{jacket}" stroke="{OUT}" stroke-width="6"/>')
    p.append('<path d="M30 480 C40 385 115 352 200 352 L200 480 Z" fill="#000" opacity=".12"/>')
    p.append(f'<path d="M158 354 L200 440 L242 354 Z" fill="{shirt}" stroke="{OUT}" stroke-width="5"/>')
    p.append(f'<path d="M150 356 L196 470 M250 356 L204 470" stroke="{OUT}" stroke-width="5" fill="none"/>')
    if stain:  # a food stain on the shirt, the clue in a whodunit
        p.append(f'<g transform="translate(200 404) scale(1.6) translate(-200 -404)"><path d="M188 398 C180 388 194 380 202 388 C212 378 224 392 214 402 C222 412 206 424 198 414 '
                 f'C186 424 176 408 188 398 Z" fill="{stain}" opacity=".9"/><circle cx="222" cy="420" r="5" fill="{stain}"/>'
                 f'<circle cx="180" cy="418" r="4" fill="{stain}"/></g>')
    p.append(f'<path d="M168 290 L168 362 Q200 380 232 362 L232 290 Z" fill="{sd}" stroke="{OUT}" stroke-width="5"/>')
    if chain:
        p.append(f'<path d="M168 362 Q200 404 232 362" stroke="#f5c542" stroke-width="7" fill="none"/>')
    # ears
    for x in (jl - 2, jr + 2):
        p.append(f'<ellipse cx="{x:.0f}" cy="228" rx="17" ry="27" fill="{s}" stroke="{OUT}" stroke-width="5"/>')
    if earring:
        p.append(f'<circle cx="{jr + 4:.0f}" cy="258" r="7" fill="#f5c542" stroke="{OUT}" stroke-width="3"/>')
    # head
    head = (f"M{jl:.0f} 200 C{jl:.0f} 105 {jr:.0f} 105 {jr:.0f} 200 C{jr:.0f} 272 {200 + 55 * jaw:.0f} 322 200 326 "
            f"C{200 - 55 * jaw:.0f} 322 {jl:.0f} 272 {jl:.0f} 200 Z")
    p.append(f'<path d="{head}" fill="{s}" stroke="{OUT}" stroke-width="6"/>')
    p.append(f'<path d="M232 130 C{jr + 5:.0f} 160 {jr:.0f} 270 205 322 C{200 + 55 * jaw:.0f} 318 {jr:.0f} 272 {jr:.0f} 200 '
             f'C{jr:.0f} 150 260 125 232 130 Z" fill="{sd}" opacity=".55"/>')
    # beard
    if beard in ("stubble", "full"):
        op = ".42" if beard == "stubble" else "1"
        p.append(f'<path d="M{jl + 4:.0f} 232 C{jl + 10:.0f} 292 160 324 200 326 C240 324 {jr - 10:.0f} 292 {jr - 4:.0f} 232 '
                 f'C{jr - 25:.0f} 268 240 280 200 280 C160 280 {jl + 25:.0f} 268 {jl + 4:.0f} 232 Z" fill="{hair_color}" opacity="{op}"/>')
    if mustache:
        p.append(f'<path d="M172 274 Q200 258 228 274 Q214 268 200 272 Q186 268 172 274 Z" fill="{hair_color}" stroke="{OUT}" stroke-width="3"/>')
    # nose + mouth
    p.append(f'<path d="M200 214 L188 256 Q200 264 213 257" fill="none" stroke="{OUT}" stroke-width="5" stroke-linecap="round"/>')
    p.append(f'<path d="M176 290 Q200 298 224 288" fill="none" stroke="{OUT}" stroke-width="5" stroke-linecap="round"/>')
    # eyes (blink target)
    if shades:
        p.append(f'<g id="{cid}-eyes"><path d="M140 198 L190 198 L186 228 L146 228 Z M210 198 L260 198 L254 228 L214 228 Z" '
                 f'fill="#111" stroke="{OUT}" stroke-width="4"/><path d="M190 204 L210 204" stroke="{OUT}" stroke-width="5"/>'
                 f'<path d="M150 204 L168 204" stroke="#6ad" stroke-width="4"/></g>')
    else:
        eyes = "".join(f'<ellipse cx="{x}" cy="214" rx="17" ry="10" fill="#fff" stroke="{OUT}" stroke-width="4"/>'
                       f'<circle cx="{x + 2}" cy="215" r="7" fill="#2b1a10"/>' for x in (ex1, ex2))
        p.append(f'<g id="{cid}-eyes" style="transform-box:fill-box;transform-origin:center">{eyes}</g>')
    # brows
    tilt = {"flat": (0, 0), "angry": (-9, 9), "raised": (8, -4)}[brows]
    for x, sgn in ((ex1, 1), (ex2, -1)):
        y_in, y_out = 190 + tilt[0], 192 + tilt[1]
        xi, xo = (x + 22, x - 24) if sgn == 1 else (x - 22, x + 24)
        p.append(f'<path d="M{xo} {y_out} L{xi} {y_in}" stroke="{hair_color}" stroke-width="11" stroke-linecap="round"/>')
    if scar:
        d, sw = scar_dy, (7 if scar_dy else 5)
        p.append(f'<path d="M{ex1 - 14} {176 + d} L{ex1 + 6} {232 + d}" stroke="#c4505c" stroke-width="{sw}" stroke-linecap="round"/>'
                 f'<path d="M{ex1 - 12} {192 + d} L{ex1 + 2} {188 + d} M{ex1 - 6} {210 + d} L{ex1 + 8} {206 + d}" stroke="#c4505c" stroke-width="{sw - 2}"/>')
    # hair
    if hair == "slick":
        p.append(f'<path d="M{jl - 3:.0f} 205 C{jl - 15:.0f} 95 180 70 238 92 C300 108 {jr + 10:.0f} 160 {jr + 2:.0f} 208 '
                 f'C{jr - 15:.0f} 150 205 140 160 150 C130 160 {jl + 4:.0f} 182 {jl - 3:.0f} 205 Z" fill="{hair_color}" stroke="{OUT}" stroke-width="6"/>'
                 f'<path d="M180 96 C220 92 262 112 270 140" stroke="#fff" stroke-width="5" opacity=".25" fill="none"/>')
    elif hair == "buzz":
        p.append(f'<path d="M{jl:.0f} 190 C{jl:.0f} 110 {jr:.0f} 110 {jr:.0f} 190 C{jr - 20:.0f} 150 {jl + 20:.0f} 150 {jl:.0f} 190 Z" '
                 f'fill="{hair_color}" stroke="{OUT}" stroke-width="5" opacity=".9"/>')
    elif hair == "curly":
        blobs = "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="{hair_color}" stroke="{OUT}" stroke-width="5"/>'
                        for x, y in ((130, 160), (160, 122), (200, 110), (240, 122), (272, 160), (180, 140), (225, 140)))
        p.append(blobs)
    elif hair == "cap":
        p.append(f'<path d="M{jl - 4:.0f} 182 C{jl:.0f} 95 {jr:.0f} 95 {jr + 4:.0f} 182 Z" fill="{shirt if shirt != "#f4f1ea" else "#2d6cdf"}" stroke="{OUT}" stroke-width="6"/>'
                 f'<path d="M{jl - 4:.0f} 182 L{jr + 70:.0f} 176 L{jr + 60:.0f} 194 L{jl - 4:.0f} 196 Z" fill="#1e3f8a" stroke="{OUT}" stroke-width="5"/>')
    style = ' style="filter:grayscale(1) contrast(1.1)"' if grey else ""
    h = width * 480 / 400
    return (f'<svg id="{cid}" class="char" viewBox="0 0 400 480" width="{width}" height="{h:.0f}"{style} '
            f'xmlns="http://www.w3.org/2000/svg">{"".join(p)}</svg>')


# The suspect and a fair lineup: same skin, similar hair, so the face details decide.
SUSPECT = dict(skin="tan", hair="slick", brows="angry", beard="stubble", scar=True, chain=True, jacket="#d23a3a")
LINEUP = [
    dict(skin="tan", hair="slick", brows="flat", beard="full", jacket="#2f8f5b", jaw=1.08),            # 1
    dict(skin="tan", hair="buzz", brows="angry", beard="stubble", mustache=True, jacket="#d23a3a",
         jaw=1.12, eye_gap=6),                                                                       # 2 decoy jacket
    dict(SUSPECT, jacket="#2d6cdf"),                                                                 # 3 = suspect
    dict(skin="tan", hair="slick", brows="raised", beard="stubble", earring=True, jacket="#6b6f7a",
         jaw=0.94, eye_gap=-4),                                                                      # 4
]
CROWD = [
    dict(skin="light", hair="curly", hair_color="#c98a3a", beard="none", jacket="#f2a33a"),
    dict(skin="dark", hair="buzz", beard="full", jacket="#7a3fd1", shades=True),
    dict(skin="brown", hair="cap", beard="none", jacket="#2f8f5b"),
    dict(SUSPECT, jacket="#2d6cdf"),
    dict(skin="light", hair="slick", hair_color="#e0c070", beard="none", jacket="#e0569b", shades=True),
    dict(skin="tan", hair="buzz", beard="stubble", jacket="#d23a3a", earring=True),
]
