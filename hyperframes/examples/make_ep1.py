"""Scene list for "Detective Rafi - Episode 1: Death at the Museum" -> ep1_scenes.json.

Weekly episodic series (user request 2026-12-07). The style takes inspiration from detective anime, but the detective,
cast and look are all original. Each episode is self-contained, because the data showed in-video payoffs outperform
withheld answers. The follow reason is the recurring detective plus "next week, episode 2".
Clue: Rafi tells the suspects only that the curator is dead; the doctor told the cause (poison) to Rafi alone.
The assistant asks "who would put poison in his tea?", so only the killer could know.
Views: H (hook, frame 0) -> RF (Rafi) -> G (gallery) -> P (private note) -> L (line-up + quotes + 3-2-1 + reveal)
-> M (motive, CASE SOLVED) -> N (next week) -> back to H on "follow" so the Short loops.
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

TASK_ID = "11111111-5770-4000-8000-000000000018"
TASK = HF.parent / "storage" / "tasks" / TASK_ID
GOLD = "#ffd23f"
RED = "#ff5a5a"
SHIRT = "#f4f1ea"

RAFI = dict(skin="tan", hair="slick", hair_color="#111", brows="flat", beard="stubble", jacket="#b5895a", shirt=SHIRT)
DOCTOR = dict(skin="light", hair="slick", hair_color="#8a8f9a", brows="raised", beard="none", jacket="#f4f1ea",
              shirt="#7ab8ff")
SUSPECTS = [  # (key, role, colour, character, quote)
    ("guard", "NIGHT GUARD", "#7ab8ff",
     dict(skin="light", hair="buzz", hair_color="#3a2a1a", brows="raised", beard="none", mustache=True,
          jacket="#2a3f7a", shirt=SHIRT),
     "&ldquo;I was on my rounds all night. I didn&rsquo;t hear a thing.&rdquo;"),
    ("cleaner", "CLEANER", "#8fe07a",
     dict(skin="dark", hair="cap", hair_color="#1a120e", brows="flat", beard="full", jacket="#4a7a3a", shirt=SHIRT),
     "&ldquo;I was mopping the stairs. Look, they&rsquo;re still wet.&rdquo;"),
    ("assistant", "ASSISTANT", "#ff7a9c",
     dict(skin="brown", hair="curly", hair_color="#111", brows="flat", beard="none", earring=True, jacket="#c23b6b",
          shirt=SHIRT),
     "&ldquo;How awful. Who would put <span id=\"pw\">poison</span> in his <span id=\"tw\">tea</span>?&rdquo;"),
]

THEME = {"bg1": "#0e0a1c", "bg2": "#1b1530", "blob1": "#2a1f4a", "blob2": "#3a2a5a", "blob3": "#1f1838",
         "accent": RED, "accent2": "#7ab8ff", "accent3": GOLD, "box": "#0a0814"}

CSS = """
.inner { left:0; right:0; top:0; height:1920px; display:block; text-align:left; }
#bar { display:none; }
#caps .cap { top:1125px; }
.view { position:absolute; inset:0; }
.gal { position:absolute; left:0; top:0; }
.ttl { position:absolute; left:70px; right:70px; top:150px; text-align:center; }
.ttl h1 { margin:0; font-size:96px; line-height:1; color:%(g)s; text-shadow:0 8px 0 #000; letter-spacing:2px; }
.ttl h2 { margin:14px 0 0; font-size:44px; color:#fff; text-shadow:0 5px 0 #000; }
.hook { position:absolute; left:0; right:0; top:1520px; text-align:center; }
.hook span, .pill span { display:inline-block; padding:12px 28px; border-radius:22px; background:%(r)s; color:#fff;
  font-size:46px; border:6px solid #111; box-shadow:0 8px 0 #000; white-space:nowrap; }
.pill { position:absolute; left:0; right:0; text-align:center; }
.pill.gold span { background:%(g)s; color:#111; }
.bust { position:absolute; left:50%%; margin-left:-300px; width:600px; top:330px; }
.stamp { position:absolute; left:90px; top:300px; transform:rotate(-2deg); white-space:nowrap; padding:6px 20px;
  font-size:42px; border:6px solid %(r)s; color:%(r)s; background:rgba(10,8,20,.92); border-radius:10px; }
.env { position:absolute; left:140px; right:140px; top:1300px; height:330px; background:#f2e6c9; border:8px solid #111;
  border-radius:20px; box-shadow:0 12px 0 #000; text-align:center; color:#111; }
.env b { display:block; margin-top:60px; font-size:60px; }
.env i { display:block; font-style:normal; margin-top:20px; font-size:40px; color:#8a1f1f; }
.duo { position:absolute; top:360px; width:440px; }
.said { position:absolute; left:60px; right:60px; top:300px; padding:18px 26px; border-radius:24px; background:%(g)s;
  color:#111; font-size:46px; border:6px solid #111; box-shadow:0 8px 0 #000; }
.qt { position:absolute; left:60px; right:60px; padding:16px 24px; border-radius:24px; background:#fff; color:#111;
  font-size:40px; line-height:1.15; border:6px solid #111; box-shadow:0 8px 0 #000; }
.qt em { font-style:normal; display:inline-block; padding:0 12px; margin-right:10px; border-radius:10px; color:#111;
  font-size:30px; vertical-align:middle; }
#pw, #tw { border-radius:8px; padding:0 4px; }
.toks { position:absolute; left:110px; top:1330px; display:flex; gap:40px; }
.tk { position:relative; width:250px; text-align:center; }
.tk .face { width:250px; height:270px; border-radius:24px; overflow:hidden; border:6px solid #fff; box-sizing:border-box;
  background:#1b1530; box-shadow:0 6px 0 #000; display:flex; align-items:flex-end; justify-content:center; }
.tk .face svg { flex:none; }
.tk span { display:inline-block; margin-top:10px; padding:4px 12px; border-radius:10px; font-size:28px; color:#111;
  white-space:nowrap; }
#ring { position:absolute; left:-14px; top:-14px; width:278px; height:298px; box-sizing:border-box;
  border:12px solid %(g)s; border-radius:32px; box-shadow:0 0 0 4px #000; z-index:3; }
#ansb { position:absolute; left:0; right:0; top:1740px; text-align:center; }
#ansb span { display:inline-block; padding:12px 30px; border-radius:24px; background:%(g)s; color:#111; font-size:50px;
  border:6px solid #111; box-shadow:0 10px 0 #000; white-space:nowrap; }
#clock { position:absolute; right:80px; top:150px; width:120px; height:120px; border-radius:50%%; background:%(g)s;
  color:#111; font-size:78px; display:flex; align-items:center; justify-content:center; box-shadow:0 8px 0 #000; }
#clock span { position:absolute; }
#closed { position:absolute; left:0; right:0; top:1450px; text-align:center; transform:rotate(-6deg); }
#closed span { display:inline-block; padding:10px 34px; font-size:96px; color:%(r)s; border:10px solid %(r)s;
  border-radius:18px; background:rgba(10,8,20,.9); }
.frame { position:absolute; left:560px; top:520px; width:400px; height:480px; background:#c8a03a; border:8px solid #111;
  border-radius:12px; }
.frame div { position:absolute; inset:28px; background:linear-gradient(160deg,#3a6b8a,#8ab86b 60%%,#e0c36b); }
.frame b { position:absolute; left:40px; top:190px; transform:rotate(-14deg); padding:4px 18px; font-size:72px; color:%(r)s;
  border:8px solid %(r)s; border-radius:12px; background:rgba(255,255,255,.85); }
.nx { position:absolute; left:0; right:0; top:330px; text-align:center; }
.nx h1 { margin:0; font-size:110px; color:%(g)s; text-shadow:0 8px 0 #000; }
.nx h2 { margin:10px 0 0; font-size:56px; color:#fff; text-shadow:0 6px 0 #000; }
""" % {"g": GOLD, "r": RED}


def gallery_svg(gid: str, body: bool = True) -> str:
    """Night gallery: dark wall, three framed paintings under spotlights, rope stanchions, the curator on the floor."""
    W, H, O = 1080, 1920, "#0a0814"
    p = [f'<svg class="gal" id="{gid}" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#1b1530"/>',
         '<rect y="0" width="1080" height="480" fill="#0e0a1c"/>',
         *[f'<rect x="{x}" y="480" width="40" height="620" fill="#221a3c"/>' for x in range(0, 1080, 120)]]
    for x, c in ((70, "#c2553a"), (400, "#3a6b8a"), (730, "#6b8a3a")):
        p += [f'<polygon points="{x + 140},480 {x - 10},1080 {x + 290},1080" fill="#ffe9a8" opacity=".10" class="spot"/>',
              f'<rect x="{x}" y="620" width="280" height="340" rx="8" fill="#c8a03a" stroke="{O}" stroke-width="8"/>',
              f'<rect x="{x + 22}" y="642" width="236" height="296" fill="{c}"/>',
              f'<circle cx="{x + 140}" cy="760" r="60" fill="#ffffff" opacity=".25"/>']
    p += [f'<rect x="0" y="1100" width="1080" height="{H - 1100}" fill="#2a2238"/>',
          *[f'<path d="M0 {y} H1080" stroke="#221a30" stroke-width="5"/>' for y in (1180, 1320, 1500, 1720)],
          *[f'<rect x="{x}" y="1010" width="14" height="110" fill="#c8a03a"/>' for x in (60, 520, 1000)],
          '<path d="M67 1030 Q290 1080 527 1030 Q760 1080 1007 1030" stroke="#a3243a" stroke-width="12" fill="none"/>']
    if body:  # face down, arm out, no visible wound or cup: the cause of death must stay private
        p += ['<ellipse cx="540" cy="1395" rx="260" ry="26" fill="#000" opacity=".35"/>',
              f'<rect x="420" y="1335" width="250" height="70" rx="30" fill="#3a3a5a" stroke="{O}" stroke-width="7"/>',
              f'<rect x="660" y="1345" width="200" height="46" rx="20" fill="#2a2238" stroke="{O}" stroke-width="7"/>',
              f'<circle cx="385" cy="1368" r="44" fill="#d9a77a" stroke="{O}" stroke-width="7"/>',
              f'<path d="M352 1342 q30 -26 66 -4" stroke="#8a8f9a" stroke-width="16" fill="none"/>',
              f'<rect x="300" y="1398" width="140" height="26" rx="13" fill="#3a3a5a" stroke="{O}" stroke-width="6"/>']
    return "".join(p) + "</svg>"


def hook_view() -> str:
    return ('<div class="view" id="H">' + gallery_svg("g0")
            + '<div class="ttl"><h1>DETECTIVE RAFI</h1><h2>EPISODE 1 &middot; DEATH AT THE MUSEUM</h2></div>'
            + '<div class="hook"><span>ONE WORD GIVES THE KILLER AWAY</span></div></div>')


def rafi_view() -> str:
    return ('<div class="view" id="RF" style="opacity:0">' + gallery_svg("g1", body=False)
            + f'<div class="bust" id="rfb">{character("rafi", width=600, **RAFI)}</div>'
            + '<div class="pill gold" style="top:1420px"><span>DETECTIVE RAFI</span></div>'
            + '<div class="pill" style="top:1560px"><span>EPISODE 1</span></div></div>')


def gallery_view() -> str:
    return ('<div class="view" id="G" style="opacity:0">' + gallery_svg("g2")
            + '<div class="stamp" id="gst">MIDNIGHT &middot; CITY MUSEUM</div>'
            + '<div class="pill gold" style="top:1530px"><span>NO WOUNDS &middot; NO STRUGGLE</span></div></div>')


def private_view() -> str:
    return ('<div class="view" id="P" style="opacity:0">' + gallery_svg("g3", body=False)
            + f'<div class="duo" style="left:60px">{character("doc", width=440, **DOCTOR)}</div>'
            + f'<div class="duo" style="left:580px">{character("rafi2", width=440, **RAFI)}</div>'
            + '<div class="env" id="env"><b>&#128274; CAUSE OF DEATH</b><i>TOLD ONLY TO RAFI</i></div></div>')


def lineup_view() -> str:
    quotes = "".join(
        f'<div class="qt" id="q{i}" style="opacity:0;top:{440 + (i - 1) * 205}px"><em style="background:{col}">{role}</em>'
        f'{q}</div>' for i, (_k, role, col, _ch, q) in enumerate(SUSPECTS, 1))
    toks = ""
    for k, role, col, ch, _q in SUSPECTS:
        ring = '<b id="ring" style="opacity:0"></b>' if k == "assistant" else ""
        dim = "" if k == "assistant" else " dimL"
        toks += (f'<div class="tk{dim}" id="tk{k}">{ring}<div class="face">{character(f"s{k}", width=330, **ch)}</div>'
                 f'<span style="background:{col}">{role}</span></div>')
    clock = ('<div id="clock" style="opacity:0"><span id="kq" style="opacity:1">?</span>'
             + "".join(f'<span id="k{n}" style="opacity:0">{n}</span>' for n in (3, 2, 1)) + "</div>")
    return ('<div class="view" id="L" style="opacity:0">' + gallery_svg("g4", body=False)
            + '<div class="said"><em style="font-style:normal">RAFI:</em> &ldquo;The curator is dead.&rdquo;</div>'
            + quotes + f'<div class="toks">{toks}</div>' + clock
            + '<div id="ansb" style="opacity:0"><span>NOBODY SAID POISON OR TEA</span></div></div>')


def motive_view() -> str:
    _k, _r, _c, ch, _q = SUSPECTS[2]
    return ('<div class="view" id="M" style="opacity:0">' + gallery_svg("g5", body=False)
            + f'<div class="duo" style="left:60px;top:520px">{character("mot", width=460, **ch)}</div>'
            + '<div class="frame"><div></div><b>FAKE</b></div>'
            + '<div class="pill gold" style="top:330px"><span>THE ASSISTANT SOLD FAKES</span></div>'
            + '<div id="closed" style="opacity:0"><span>CASE SOLVED</span></div></div>')


def next_view() -> str:
    return ('<div class="view" id="N" style="opacity:0">' + gallery_svg("g6", body=False)
            + '<div class="nx"><h1>NEXT WEEK</h1><h2>EPISODE 2</h2></div>'
            + f'<div class="bust" style="top:1190px;width:420px;margin-left:-210px" id="nxb">{character("rafi3", width=420, **RAFI)}</div>'
            + '<div class="pill gold" style="top:1660px"><span>FOLLOW DETECTIVE RAFI</span></div></div>')


def build(srt: Path, out: Path) -> Path:
    T = lambda w, n=1: word_time(srt, w, n)  # noqa: E731
    end = audio_len(srt) + 0.5
    js: list[list] = []
    add = lambda t, line: js.append([round(t, 3), line])  # noqa: E731
    pop = 'tl.fromTo("%s",{scale:1.2},{scale:1,duration:.22,ease:"back.out(2.5)",immediateRender:false},@);'
    on = lambda t, sel: add(t, f'tl.set("{sel}",{{opacity:1}},@);')  # noqa: E731

    def cut(t, hide, show):
        add(t, f'tl.set("#{hide}",{{opacity:0}},@);')
        add(t, f'tl.set("#{show}",{{opacity:1}},@);')
        add(t, pop % f"#{show}")

    n = max(2, round(end / 1.4) // 2 * 2)
    add(0, f'tl.to(".spot",{{opacity:.22,duration:{math.floor(end / n * 1e4) / 1e4},yoyo:true,repeat:{n - 1},'
           f'ease:"sine.inOut"}},@);')
    cut(T("detective"), "H", "RF")
    cut(T("midnight"), "RF", "G")
    cut(T("private"), "G", "P")
    add(T("nobody"), pop % "#env")
    cut(T("keeps"), "P", "L")
    for i, (k, *_r) in enumerate(SUSPECTS, 1):
        t = T(k)
        on(t, f"#q{i}")
        add(t, pop % f"#q{i}")
        add(t, pop % f"#tk{k}")
    tc = T("catch", 2)
    on(tc, "#clock")
    add(tc, pop % "#clock")
    for d, t in ((3, T("three", 2)), (2, T("two")), (1, T("one", 3))):
        prev = "#kq" if d == 3 else f"#k{d + 1}"
        add(t, f'tl.set("{prev}",{{opacity:0}},@);tl.set("#k{d}",{{opacity:1}},@);')
        add(t, pop % "#clock")
    ta = T("assistant", 2)
    add(ta, 'tl.set("#k1",{opacity:0},@);tl.set("#kq",{opacity:1},@);')
    on(ta, "#ansb"), on(ta, "#ring")
    add(ta, 'tl.set(".dimL",{opacity:.3},@);tl.set("#q1",{opacity:.3},@);tl.set("#q2",{opacity:.3},@);')
    add(ta, f'tl.set("#pw",{{backgroundColor:"{RED}",color:"#fff"}},@);')
    add(ta, pop % "#ansb")
    cut(T("curator", 3), "L", "M")
    add(T("tea", 2), f'tl.set("#tw",{{backgroundColor:"{RED}",color:"#fff"}},@);')
    add(T("tea", 2), pop % "#tw")
    tcl = T("case")
    on(tcl, "#closed")
    add(tcl, pop % "#closed")
    cut(T("next"), "M", "N")
    cut(T("follow"), "N", "H")
    js.extend(loop_bob("rfb", T("detective") + 0.3, T("midnight") - 0.05, amp=6, half=0.6))
    js.extend([[round(T("detective") + 0.8 + o, 3), l] for o, l in blink("rafi", [0])])
    js.extend([[round(T("private") + 1.0 + o, 3), l] for o, l in blink("rafi2", [0])])
    for j, (k, *_r) in enumerate(SUSPECTS):
        js.extend([[round(T("keeps") + 1.0 + 0.7 * j + o, 3), l] for o, l in blink(f"s{k}", [0])])
    js.extend([[round(T("next") + 0.6 + o, 3), l] for o, l in blink("rafi3", [0])])

    js.sort(key=lambda x: x[0])
    html = hook_view() + rafi_view() + gallery_view() + private_view() + lineup_view() + motive_view() + next_view()
    spec = {"bgm_volume": 0.12, "theme": THEME, "css": CSS,
            "scenes": [{"at": 0.0, "kind": "custom", "sfx": "none", "hold_end": True, "js": js, "html": html}]}
    out.write_text(json.dumps(spec, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(build(TASK / "subtitle.srt", Path(__file__).with_name("ep1_scenes.json")))
