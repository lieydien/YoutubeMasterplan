"""Scene list for "3 Crime Riddles: What's Your Detective Score?" -> score_scenes.json.

New format (spec 2026-12-06, from public Shorts data): self-score quizzes and in-video payoffs were the outliers;
withheld answers never were. Three quick riddles, each: scene + on-screen alibis or clue -> narrated 3-2-1 ->
the answer and why (gold ring on the culprit, the rest dim, answer banner). Then a score ladder, and back to
frame 0 (riddle 1, reset) on "follow" so the Short loops and invites a retry.
Riddles 1-2 reuse the unpublished Case #5/#6 scenes; riddle 3 is a hidden impostor (the vampire has no reflection).
"""

import json
import math
import sys
from pathlib import Path

HF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HF))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_icecream  # noqa: E402
import make_lighthouse  # noqa: E402
from anim import blink, loop_bob  # noqa: E402
from characters import character  # noqa: E402
from timing import audio_len, word_time  # noqa: E402

TASK_ID = "11111111-5770-4000-8000-000000000017"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD = "#ffd23f"
SHIRT = "#f4f1ea"

GUESTS = [  # riddle 3: dinner guests; B is the vampire (no reflection). No fangs, capes or red: the mirror is the clue.
    ("A", "GUEST A", None, "#ff7a59",
     dict(skin="light", hair="slick", hair_color="#3a2a1a", brows="flat", beard="none", jacket="#1a1a2e", shirt=SHIRT), ""),
    ("B", "GUEST B", None, "#7ab8ff",
     dict(skin="tan", hair="buzz", hair_color="#2a1c16", brows="raised", beard="stubble", jacket="#2a3f7a", shirt=SHIRT), ""),
    ("C", "GUEST C", None, "#c79bff",
     dict(skin="dark", hair="curly", hair_color="#111", brows="flat", beard="none", earring=True, jacket="#c23b6b",
          shirt=SHIRT), ""),
    ("D", "GUEST D", None, "#8fe07a",
     dict(skin="brown", hair="cap", hair_color="#1a120e", brows="raised", beard="full", jacket="#4a7a3a", shirt=SHIRT), ""),
]

# per riddle: scene svg, stamp, suspects (letter, role, _, colour, character, short alibi), answer banner
SHORT_ALIBI = {
    1: {"A": "Fixing his boat by torchlight", "B": "Asleep in his cabin", "C": "Watching TV 8&ndash;9 PM",
        "D": "Reading by candlelight"},
    2: {"A": "At the beach all day", "B": "Watering roses at home", "C": "Delivering letters",
        "D": "Ice skating on the park lake"},
}
ANSWERS = [("C", "THE COOK"), ("D", "THE NEPHEW"), ("B", "GUEST B")]
WHY = ["NO POWER, NO TV", "THAT LAKE ISN&rsquo;T FROZEN", "NO REFLECTION"]
STAMPS = ["POWER CUT 8 PM &middot; KILLED 9 PM", "HEATWAVE 34&deg;C &middot; KILLED 3 PM", "ONE GUEST IS A VAMPIRE &middot; WHO?"]

THEME = {"bg1": "#0b1226", "bg2": "#14203f", "blob1": "#1f3a6b", "blob2": "#2a4f8a", "blob3": "#16294f",
         "accent": "#ff5a5a", "accent2": "#7ab8ff", "accent3": GOLD, "box": "#0a1020"}

CSS = """
.inner { left:0; right:0; top:0; height:1920px; display:block; text-align:left; }
#bar { display:none; }
#caps .cap { top:1125px; }
.view { position:absolute; inset:0; }
#scene { position:absolute; left:0; top:0; }
#hud { position:absolute; inset:0; pointer-events:none; }
#ttl { position:absolute; left:90px; right:220px; top:150px; text-align:left; font-size:60px; line-height:1.04; color:#fff;
  text-shadow:0 6px 0 #000; }
#ttl b { color:%(g)s; }
#clock { position:absolute; right:110px; top:150px; width:110px; height:110px; border-radius:50%%; background:%(g)s; color:#111;
  font-size:72px; display:flex; align-items:center; justify-content:center; box-shadow:0 8px 0 #000, 0 0 0 8px #0a1020; }
#clock span { position:absolute; }
#rpill { position:absolute; left:90px; top:375px; padding:4px 18px; border-radius:14px; background:%(g)s; color:#111;
  font-size:30px; letter-spacing:1px; white-space:nowrap; box-shadow:0 5px 0 #000; }
#rpill span { display:inline-block; }
.stamp { position:absolute; left:90px; top:300px; transform:rotate(-2deg); white-space:nowrap; padding:6px 20px; font-size:38px;
  border:6px solid #ff5a5a; color:#ff5a5a; background:rgba(10,16,32,.92); border-radius:10px; }
.toks { position:absolute; left:90px; top:1370px; display:flex; gap:18px; }
.tk { position:relative; width:190px; text-align:center; }
.tk .face { width:190px; height:210px; border-radius:22px; overflow:hidden; border:6px solid #fff; box-sizing:border-box;
  background:#14203f; box-shadow:0 6px 0 #000; display:flex; align-items:flex-end; justify-content:center; }
.tk .face svg { flex:none; }
.tk i { position:absolute; left:-8px; top:-12px; width:54px; height:54px; border-radius:50%%; border:4px solid #fff; color:#111;
  font-style:normal; font-size:34px; display:flex; align-items:center; justify-content:center; box-shadow:0 4px 0 #000; z-index:2; }
.tk span { display:inline-block; margin-top:8px; padding:2px 10px; border-radius:10px; background:#0a1020; font-size:24px;
  letter-spacing:1px; color:#fff; white-space:nowrap; }
.tk em { display:block; margin-top:6px; font-style:normal; font-size:23px; line-height:1.1; color:#111; background:#fff;
  border-radius:10px; padding:4px 6px; box-shadow:0 4px 0 #000; }
.ring { position:absolute; left:-12px; top:-12px; width:214px; height:234px; box-sizing:border-box; border:10px solid %(g)s;
  border-radius:30px; box-shadow:0 0 0 4px #000; z-index:3; }
.ansb { position:absolute; left:60px; right:60px; top:1730px; text-align:center; }
.ansb span { display:inline-block; padding:14px 30px; border-radius:26px; background:%(g)s; color:#111; font-size:44px;
  border:6px solid #111; box-shadow:0 10px 0 #000; white-space:normal; line-height:1.1; }
.ladder { position:absolute; left:110px; right:110px; top:470px; }
.ladder div { margin:0 0 34px; padding:22px 30px; border-radius:26px; border:6px solid #111; box-shadow:0 10px 0 #000;
  font-size:64px; color:#111; display:flex; justify-content:space-between; }
.lh { position:absolute; left:0; right:0; top:330px; text-align:center; font-size:72px; color:#fff; text-shadow:0 8px 0 #000; }
""" % {"g": GOLD}


def vampire_svg() -> str:
    """Dinner room with a big mirror; it reflects guests A, C and D, but nothing where B stands."""
    W, H = 1080, 1920
    O = "#1a1020"
    xs = {L: 185 + i * 208 for i, L in enumerate("ABCD")}  # token centres
    p = [f'<svg id="scene" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#3a1f3a"/>',
         '<rect y="0" width="1080" height="480" fill="#0a1020"/>',
         *[f'<rect x="{x}" y="480" width="30" height="620" fill="#44254a"/>' for x in range(0, 1080, 90)],
         # candle chandelier (flames twinkle with the .star1 loop)
         f'<path d="M540 480 V520 M400 540 H680" stroke="#c8a03a" stroke-width="8"/>',
         '<g class="star1">' + "".join(f'<path d="M{x} 530 q-8 -16 0 -28 q8 12 0 28" fill="#ffb35a"/>' for x in (410, 480, 600, 670))
         + '</g>',
         # the mirror: gilded frame, pale glass, reflections of A, C, D only
         f'<rect x="60" y="560" width="960" height="520" rx="30" fill="#c8a03a" stroke="{O}" stroke-width="8"/>',
         '<rect x="90" y="590" width="900" height="460" rx="18" fill="#a9bfd4"/>',
         *[f'<path d="M{x} 600 l120 -0 l-220 440 l-120 0 Z" fill="#ffffff" opacity=".18"/>' for x in (330, 760)],
         ]
    for L, _r, _w, _c, ch, _a in GUESTS:
        if L == "B":
            continue
        p.append(f'<g id="refl{L}" opacity=".6" transform="translate({xs[L] - 110} 820)">'
                 f'{character(f"m{L}", width=220, **ch)}</g>')
    p += [f'<rect x="0" y="1080" width="1080" height="{H - 1080}" fill="#5a3320"/>',
          *[f'<path d="M0 {y} H1080" stroke="#4a2a18" stroke-width="5"/>' for y in (1160, 1300, 1460, 1640)],
          # dinner table edge in front of the mirror
          f'<rect x="40" y="1090" width="1000" height="60" rx="14" fill="#f4f1ea" stroke="{O}" stroke-width="7"/>',
          *[f'<g id="plate{L}"><ellipse cx="{xs[L]}" cy="1112" rx="46" ry="16" fill="#ffffff" stroke="{O}" stroke-width="4"/>'
            f'<text x="{xs[L]}" y="1122" text-anchor="middle" font-size="28" font-weight="800" fill="#8a8f9a">{L}</text></g>'
            for L in "ABCD"],
          "</svg>"]
    return "".join(p)


def _tokens(i: int, sus: list, culprit: str) -> str:
    out = ""
    for L, role, _w, col, ch, _a in sus:
        al = SHORT_ALIBI.get(i, {}).get(L)
        ring = f'<b class="ring" id="ring{i}" style="opacity:0"></b>' if L == culprit else ""
        dim = "" if L == culprit else f" dim{i}"
        out += (f'<div class="tk{dim}" id="tk{i}{L}">{ring}<i style="background:{col}">{L}</i>'
                f'<div class="face">{character(f"t{i}{L}", width=250, **ch)}</div><span>{role.split()[-1]}</span>'
                + (f"<em>{al}</em>" if al else "") + "</div>")
    return f'<div class="toks">{out}</div>'


def riddle_view(i: int) -> str:
    scene = [make_lighthouse.scene_svg, make_icecream.scene_svg, vampire_svg][i - 1]()
    sus = [make_lighthouse.SUS, make_icecream.SUS, GUESTS][i - 1]
    L, name = ANSWERS[i - 1]
    hidden = "" if i == 1 else ' style="opacity:0"'
    return (f'<div class="view" id="R{i}"{hidden}>{scene}<div class="stamp" id="st{i}">{STAMPS[i - 1]}</div>'
            + _tokens(i, sus, L)
            + f'<div class="ansb" id="ans{i}" style="opacity:0"><span>{L} &middot; {name} &mdash; {WHY[i - 1]}</span></div></div>')


def score_view() -> str:
    rows = [("3/3", "DETECTIVE", GOLD), ("2/3", "SHARP EYE", "#7ab8ff"), ("1/3", "ROOKIE", "#c79bff"),
            ("0/3", "FOLLOW &amp; TRAIN", "#ff7a59")]
    lad = "".join(f'<div style="background:{c}"><b>{s}</b><span>{n}</span></div>' for s, n, c in rows)
    return f'<div class="view" id="SC" style="opacity:0"><div class="lh">YOUR SCORE?</div><div class="ladder">{lad}</div></div>'


def hud() -> str:
    clock = ('<div id="clock"><span id="q" style="opacity:1">?</span>'
             + "".join(f'<span id="k{n}" style="opacity:0">{n}</span>' for n in (3, 2, 1)) + "</div>")
    pill = '<div id="rpill">' + "".join(
        f'<span id="rp{i}"{"" if i == 1 else " style=&quot;display:none&quot;".replace("&quot;", chr(34))}>RIDDLE {i}/3</span>'
        for i in (1, 2, 3)) + "</div>"
    return f'<div id="hud"><div id="ttl">WHAT&rsquo;S YOUR <b>DETECTIVE SCORE?</b></div>{clock}{pill}</div>'


def build(srt: Path, out: Path) -> Path:
    T = lambda w, n=1: word_time(srt, w, n)  # noqa: E731
    end = audio_len(srt) + 0.5
    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    pop = 'tl.fromTo("%s",{scale:1.25},{scale:1,duration:.22,ease:"back.out(2.5)",immediateRender:false},@);'

    def cut(t, hide, show):
        add(t, f'tl.set("#{hide}",{{opacity:0}},@);')
        add(t, f'tl.set("#{show}",{{opacity:1}},@);')

    def pill(t, i):
        add(t, "".join(f'tl.set("#rp{k}",{{display:"{"inline-block" if k == i else "none"}"}},@);' for k in (1, 2, 3)))

    n = max(2, round(end / 1.1) // 2 * 2)
    add(0, f'tl.to(".star1",{{opacity:.3,duration:{math.floor(end / n * 1e4) / 1e4},yoyo:true,repeat:{n - 1},ease:"sine.inOut"}},@);')
    # spoken numbers repeat: "Riddle one/two/three" and "One dinner guest" sit between the countdown words
    threes, twos, ones = [1, 2, 4], [1, 3, 4], [2, 3, 6]  # "Which one?" is the 5th "one"
    answer_at = [T("cook"), T("nephew"), T("guest", 2)]
    for i in (1, 2, 3):
        t3, t2, t1 = T("three", threes[i - 1]), T("two", twos[i - 1]), T("one", ones[i - 1])
        add(t3, 'tl.set("#q",{opacity:0},@);tl.set("#k3",{opacity:1},@);')
        add(t2, 'tl.set("#k3",{opacity:0},@);tl.set("#k2",{opacity:1},@);')
        add(t1, 'tl.set("#k2",{opacity:0},@);tl.set("#k1",{opacity:1},@);')
        for t in (t3, t2, t1):
            add(t, pop % "#clock")
        ta = answer_at[i - 1]
        add(ta, 'tl.set("#k1",{opacity:0},@);tl.set("#q",{opacity:1},@);')
        add(ta, f'tl.set("#ans{i}",{{opacity:1}},@);tl.set("#ring{i}",{{opacity:1}},@);tl.set(".dim{i}",{{opacity:.3}},@);')
        add(ta, pop % f"#ans{i}")
    # riddle 2 and 3 in; riddle 1's reveal is undone as it leaves, so it is clean when the loop comes back
    tr2 = T("riddle", 2)
    cut(tr2, "R1", "R2"); pill(tr2, 2); add(tr2, pop % "#st2")
    add(tr2, 'tl.set("#ans1",{opacity:0},@);tl.set("#ring1",{opacity:0},@);tl.set(".dim1",{opacity:1},@);')
    tr3 = T("riddle", 3)
    cut(tr3, "R2", "R3"); pill(tr3, 3); add(tr3, pop % "#st3")
    ts = T("three", 5)  # "Three out of three?"
    cut(ts, "R3", "SC"); add(ts, 'tl.set("#rpill",{opacity:0},@);'); add(ts, pop % "#SC")
    tb = T("follow")
    cut(tb, "SC", "R1"); pill(tb, 1); add(tb, 'tl.set("#rpill",{opacity:1},@);'); add(tb, pop % "#R1")
    add(T("power"), pop % "#st1")
    for k, L in enumerate("ABCD"):
        js.extend(loop_bob(f"tk1{L}", 0.2 + 0.25 * k, end - 0.1, amp=5))
        js.extend([[round(1.0 + 0.6 * k + o, 3), l] for o, l in blink(f"t1{L}", [0])])
        js.extend([[round(tr2 + 0.8 + 0.5 * k + o, 3), l] for o, l in blink(f"t2{L}", [0])])
        js.extend([[round(tr3 + 0.8 + 0.5 * k + o, 3), l] for o, l in blink(f"t3{L}", [0])])

    js.sort(key=lambda x: x[0])
    html = riddle_view(1) + riddle_view(2) + riddle_view(3) + score_view() + hud()
    spec = {"bgm_volume": 0.12, "theme": THEME, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js, "html": html}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("score_scenes.json")))
