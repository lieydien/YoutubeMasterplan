"""MoneyPrinterTurbo -> HyperFrames bridge.

Takes the narration MoneyPrinterTurbo already made (audio.mp3 + word-level subtitle.srt from
`cli.py --stop-at subtitle`) and a short scene list, and writes a HyperFrames project with
animated motion graphics instead of static PNG cards:

  * a drifting gradient background with a camera punch-in on every scene change
  * scene kinds: test, punch, highlight, stat, counter, title, follow, cta
  * karaoke word-by-word captions synced to the voice (active word lit up)
  * a progress bar, pop/whoosh/hit sound effects, background music under the voice

Usage:
  python mpt_hf.py --task ../storage/tasks/<id> --scenes examples/gta_scenes.json \
                   --out projects/gta [--bgm ../resource/songs/output003.mp3] [--render]
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MPT = HERE.parent
SKILL_CLI = Path.home() / ".claude" / "skills" / "hyperframes" / "scripts" / "plugin-cli.mjs"

DEFAULT_THEME = {
    "bg1": "#140726", "bg2": "#2a0b45",
    "blob1": "#ff2e93", "blob2": "#18e0ff", "blob3": "#ff8a1f",
    "ink": "#ffffff", "accent": "#ff2e93", "accent2": "#18e0ff", "accent3": "#ffb020",
    "box": "#0b0418",
}


# ---------------------------------------------------------------- input parsing
def parse_srt(path: Path) -> list[dict]:
    """Return [{text,start,end}] one entry per word. Multi-word lines are split by length."""
    def ts(s: str) -> float:
        h, m, rest = s.strip().split(":")
        sec, ms = rest.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

    words: list[dict] = []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8").strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        a, b = lines[1].split("-->")
        start, end = ts(a), ts(b)
        toks = " ".join(lines[2:]).split()
        total = sum(len(t) for t in toks) or 1
        t = start
        for tok in toks:
            d = (end - start) * len(tok) / total
            words.append({"text": tok, "start": t, "end": t + d})
            t += d
    # Edge TTS splits possessives/plurals after a quote ("the" + "s"): glue them back.
    merged: list[dict] = []
    for w in words:
        if merged and re.fullmatch(r"[sS]|'s|n't", w["text"]):
            merged[-1]["text"] += "'S" if w["text"] in ("s", "S") else w["text"]
            merged[-1]["end"] = w["end"]
        else:
            merged.append(dict(w))
    return merged


def group_words(words: list[dict], max_words: int = 3, gap: float = 0.15) -> list[list[dict]]:
    groups: list[list[dict]] = []
    cur: list[dict] = []
    for w in words:
        if cur and (len(cur) >= max_words or w["start"] - cur[-1]["end"] >= gap
                    or re.search(r"[.?!,]$", cur[-1]["text"])):
            groups.append(cur)
            cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    return groups


def probe_duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def make_sfx(assets: Path) -> None:
    """Synthesise three short sound effects with ffmpeg (no downloads)."""
    specs = {
        "pop.wav": "sine=f=660:d=0.09,volume=0.5,afade=t=out:st=0.02:d=0.07",
        "hit.wav": "sine=f=90:d=0.28,volume=0.9,afade=t=out:st=0.03:d=0.25",
        "whoosh.wav": "anoisesrc=d=0.35:c=pink:a=0.35,highpass=f=600,lowpass=f=5000,"
                      "afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.2",
    }
    for name, graph in specs.items():
        dst = assets / name
        if not dst.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", graph, str(dst)],
                           check=True)


# ---------------------------------------------------------------- scene markup + motion
E = html.escape


def scene_html(i: int, s: dict, start: float, dur: float) -> tuple[str, list[str], str | None]:
    """Return (markup, js tween lines, sfx name) for one scene."""
    sid = f"s{i}"
    k = s["kind"]
    js: list[str] = []
    at = f"{start:.3f}"
    out_at = f"{start + dur - 0.18:.3f}"
    sfx = s.get("sfx")
    inner = ""

    if k in ("test", "highlight"):
        label = s.get("label", "")
        marks = {tuple(m) for m in s.get("mark", [])}
        rows = []
        for r, line in enumerate(s["lines"]):
            ws = []
            for c, word in enumerate(line.split()):
                cls = "w mark" if (r, c) in marks else "w"
                ws.append(f'<span class="{cls}" id="{sid}w{r}_{c}">{E(word)}'
                          + ('<i class="ul"></i>' if (r, c) in marks else "") + "</span>")
            rows.append('<div class="row">' + " ".join(ws) + "</div>")
        inner = (f'<div class="label" id="{sid}l">{E(label)}</div>' if label else "") + \
                f'<div class="box" id="{sid}b">' + "".join(rows) + "</div>"
        if label:
            js.append(f'tl.fromTo("#{sid}l",{{y:-120,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"back.out(2)"}},{at});')
        js.append(f'tl.fromTo("#{sid}b",{{scale:.6,opacity:0,rotation:-4}},{{scale:1,opacity:1,rotation:0,duration:.45,ease:"back.out(1.8)"}},{at});')
        js.append(f'tl.fromTo("#{sid} .w",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.22,stagger:.06,ease:"power3.out"}},{start + 0.15:.3f});')
        js.append(f'tl.to("#{sid}b",{{scale:1.04,duration:{max(dur - 0.6, 0.3):.2f},ease:"sine.inOut"}},{start + 0.5:.3f});')
        if k == "highlight":
            js.append(f'tl.fromTo("#{sid} .ul",{{scaleX:0}},{{scaleX:1,duration:.3,stagger:.25,ease:"power2.out"}},{start + 0.5:.3f});')
            js.append(f'tl.fromTo("#{sid} .mark",{{scale:1}},{{scale:1.1,duration:.18,yoyo:true,repeat:3,stagger:.25,ease:"power1.inOut"}},{start + 0.5:.3f});')
        sfx = sfx or ("whoosh" if k == "test" else "pop")

    elif k == "punch":
        inner = f'<div class="punch" id="{sid}t">{E(s["text"])}</div>'
        if s.get("sub"):
            inner += f'<div class="sub" id="{sid}u">{E(s["sub"])}</div>'
            js.append(f'tl.fromTo("#{sid}u",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{start + 0.25:.3f});')
        js.append(f'tl.fromTo("#{sid}t",{{scale:3.2,opacity:0}},{{scale:1,opacity:1,duration:.28,ease:"power4.in"}},{at});')
        js.append(f'shake({start + 0.28:.3f});')
        js.append(f'tl.to("#{sid}t",{{scale:1.08,duration:{max(dur - 0.5, 0.3):.2f},ease:"sine.out"}},{start + 0.4:.3f});')
        sfx = sfx or "hit"

    elif k in ("stat", "counter"):
        val = str(s.get("to", s.get("value", "")))
        inner = (f'<div class="big" id="{sid}n">{E(str(s.get("from", val)) if k == "counter" else E(val))}</div>'
                 f'<div class="sub" id="{sid}u">{E(s.get("caption", ""))}</div>')
        if k == "counter":
            js.append(f'tl.fromTo("#{sid}n",{{innerText:{int(s.get("from", 0))}}},{{innerText:{int(s["to"])},'
                      f'duration:{min(1.2, dur * 0.6):.2f},snap:{{innerText:1}},ease:"power2.out"}},{start + 0.1:.3f});')
        js.append(f'tl.fromTo("#{sid}n",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2.2)"}},{at});')
        js.append(f'tl.fromTo("#{sid}u",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{start + 0.3:.3f});')
        sfx = sfx or "pop"

    elif k == "title":
        letters = " ".join('<span class="tw">' + "".join(f'<span class="ch">{E(ch)}</span>' for ch in word) + "</span>" for word in s["text"].split())
        inner = f'<div class="title" id="{sid}t">{letters}</div>'
        if s.get("sub"):
            inner += f'<div class="sub" id="{sid}u">{E(s["sub"])}</div>'
            js.append(f'tl.fromTo("#{sid}u",{{opacity:0}},{{opacity:1,duration:.3}},{start + 0.6:.3f});')
        js.append(f'tl.fromTo("#{sid} .ch",{{y:120,opacity:0,rotation:25}},{{y:0,opacity:1,rotation:0,duration:.35,stagger:.03,ease:"back.out(2)"}},{at});')
        sfx = sfx or "whoosh"

    elif k == "follow":
        inner = (f'<div class="sub" id="{sid}u">{E(s.get("text", "ONE TEST EVERY WEEK"))}</div>'
                 f'<div class="btn" id="{sid}b">FOLLOW</div><div class="tap" id="{sid}c"></div>')
        js.append(f'tl.fromTo("#{sid}u",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.3}},{at});')
        js.append(f'tl.fromTo("#{sid}b",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(2.5)"}},{start + 0.15:.3f});')
        js.append(f'tl.fromTo("#{sid}c",{{scale:2.5,opacity:0}},{{scale:1,opacity:.9,duration:.25}},{start + 0.8:.3f});')
        js.append(f'tl.to("#{sid}b",{{scale:.9,duration:.1,yoyo:true,repeat:1}},{start + 1.05:.3f});')
        js.append(f'tl.set("#{sid}b",{{backgroundColor:"var(--accent2)",color:"#000"}},{start + 1.1:.3f});')
        js.append(f'tl.set("#{sid}b",{{innerText:"FOLLOWING"}},{start + 1.1:.3f});')
        sfx = sfx or "pop"

    elif k == "cta":
        inner = (f'<div class="title" id="{sid}t">{E(s.get("text", "SEND THIS"))}</div>'
                 f'<div class="sub" id="{sid}u">{E(s.get("sub", ""))}</div>'
                 f'<div class="arrow" id="{sid}a">&#x27A4;</div>')
        js.append(f'tl.fromTo("#{sid}t",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2)"}},{at});')
        js.append(f'tl.fromTo("#{sid}u",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.3}},{start + 0.25:.3f});')
        js.append(f'tl.fromTo("#{sid}a",{{x:-60}},{{x:60,duration:.35,yoyo:true,repeat:{max(1, int(dur / 0.35) - 1)},ease:"sine.inOut"}},{start + 0.3:.3f});')
        sfx = sfx or "whoosh"
    elif k == "custom":
        # Free-form scene: raw markup plus [offset, js] pairs; "@" in js = absolute time.
        inner = s["html"]
        for off, line in s.get("js", []):
            js.append(line.replace("@", f"{start + float(off):.3f}"))
    else:
        raise ValueError(f"unknown scene kind {k!r}")

    # every scene: camera punch-in + exit
    js.append(f'tl.fromTo("#cam",{{scale:1.08}},{{scale:1,duration:.45,ease:"power3.out",immediateRender:false}},{at});')
    if not s.get("hold_end"):  # hold_end: stay on screen to the last frame (loops back into frame 0)
        js.append(f'tl.to("#{sid} .inner",{{opacity:0,scale:.92,duration:.16,ease:"power2.in"}},{out_at});')
    if start < 0.05:
        # Frame 0 is the thumbnail and the hook: the opening scene is already fully on screen,
        # so drop its entrance tweens (anything starting in the first half second).
        def _pos(line: str) -> float:
            m = re.search(r",([\d.]+)\);$", line)
            return float(m.group(1)) if m else 99.0
        js = [l for l in js if not (l.startswith("tl.fromTo") and _pos(l) < 0.5)]
        sfx = "none"
    markup = (f'<div id="{sid}" class="clip scene" data-start="{start:.3f}" data-duration="{dur:.3f}" '
              f'data-track-index="1"><div class="inner">{inner}</div></div>')
    return markup, js, sfx


# ---------------------------------------------------------------- build
def build(task: Path, scenes_file: Path, out: Path, bgm: Path | None) -> Path:
    spec = json.loads(scenes_file.read_text(encoding="utf-8-sig"))
    theme = {**DEFAULT_THEME, **spec.get("theme", {})}
    words = parse_srt(task / "subtitle.srt")
    audio_len = probe_duration(task / "audio.mp3")
    total = round(audio_len + 0.5, 3)

    assets = out / "assets"
    (assets / "fonts").mkdir(parents=True, exist_ok=True)
    shutil.copy2(task / "audio.mp3", assets / "voice.mp3")
    shutil.copy2(MPT / "resource" / "fonts" / "BeVietnamPro-Bold.ttf", assets / "fonts" / "BeVietnamPro-Bold.ttf")
    if bgm:
        shutil.copy2(bgm, assets / "bgm.mp3")
    make_sfx(assets)

    # scenes
    sc = spec["scenes"]
    scene_markup, js, audio_tags = [], [], []
    for i, s in enumerate(sc):
        start = float(s["at"])
        end = float(sc[i + 1]["at"]) if i + 1 < len(sc) else total
        m, j, sfx = scene_html(i, s, start, end - start)
        scene_markup.append(m)
        js += j
        if sfx and sfx != "none":
            d = {"pop": 0.09, "hit": 0.28, "whoosh": 0.35}[sfx]
            audio_tags.append(f'<audio id="fx{i}" src="assets/{sfx}.wav" data-start="{start:.3f}" '
                              f'data-duration="{d}" data-track-index="4" data-volume="0.55"></audio>')

    # captions
    cap_markup = []
    for g, grp in enumerate(group_words(words)):
        gs = max(grp[0]["start"] - 0.05, 0.1)
        nxt = None
        ge = grp[-1]["end"] + 0.25
        cap_markup.append(None)  # placeholder, fixed below
        cap_markup[-1] = (g, gs, ge, grp)
    caps = []
    for idx, (g, gs, ge, grp) in enumerate(cap_markup):
        if idx + 1 < len(cap_markup):
            ge = min(ge, cap_markup[idx + 1][1])
        ge = min(ge, total)
        spans = []
        for wi, w in enumerate(grp):
            wid = f"c{g}_{wi}"
            spans.append(f'<span class="cw" id="{wid}">{E(w["text"].upper())}</span>')
            js.append(f'tl.set("#{wid}",{{color:"var(--accent3)",scale:1.06}},{w["start"]:.3f});')
            js.append(f'tl.set("#{wid}",{{color:"#ffffff",scale:1}},{w["end"]:.3f});')
        caps.append(f'<div id="c{g}" class="clip cap" data-start="{gs:.3f}" data-duration="{ge - gs:.3f}" '
                    f'data-track-index="2">{" ".join(spans)}</div>')
        js.append(f'tl.fromTo("#c{g}",{{scale:.7,opacity:0}},{{scale:1,opacity:1,duration:.12,ease:"back.out(3)"}},{gs:.3f});')

    # background motion (finite yoyo tweens, deterministic)
    reps = int(total / 4) + 1
    blob = {"b1": 4, "b2": 5, "b3": 6}
    if any(s.get("hold_end") for s in sc):
        # looping Short: an even number of half-cycles that ends exactly at `total`, back where frame 0 starts
        blob = {k: total / max(2, round(total / d / 2) * 2) for k, d in blob.items()}
    rep = {k: (round(total / d) - 1 if any(s.get("hold_end") for s in sc) else reps) for k, d in blob.items()}
    js.insert(0, f'tl.fromTo("#b1",{{x:-120,y:-80}},{{x:160,y:120,duration:{blob["b1"]:.4g},yoyo:true,repeat:{rep["b1"]},ease:"sine.inOut"}},0);')
    js.insert(1, f'tl.fromTo("#b2",{{x:140,y:100}},{{x:-160,y:-140,duration:{blob["b2"]:.4g},yoyo:true,repeat:{rep["b2"]},ease:"sine.inOut"}},0);')
    js.insert(2, f'tl.fromTo("#b3",{{x:0,y:160,scale:.9}},{{x:-60,y:-160,scale:1.2,duration:{blob["b3"]:.4g},yoyo:true,repeat:{rep["b3"]},ease:"sine.inOut"}},0);')
    js.insert(3, f'tl.fromTo("#bar",{{scaleX:0}},{{scaleX:1,duration:{audio_len:.3f},ease:"none"}},0);')

    bgm_tag = (f'<audio id="bgm" src="assets/bgm.mp3" data-start="0" data-duration="{total}" '
               f'data-track-index="5" data-volume="{spec.get("bgm_volume", 0.12)}" data-fade-out="1.5"></audio>'
               if bgm else "")
    t = theme
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family: "BVP"; src: url("assets/fonts/BeVietnamPro-Bold.ttf"); font-weight: 700; }}
:root {{ --ink:{t['ink']}; --accent:{t['accent']}; --accent2:{t['accent2']}; --accent3:{t['accent3']}; --box:{t['box']}; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:{t['bg1']}; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"BVP",sans-serif; color:var(--ink);
        background:linear-gradient(165deg,{t['bg1']} 0%,{t['bg2']} 60%,{t['bg1']} 100%); }}
.clip {{ position:absolute; inset:0; }}
.blob {{ position:absolute; width:900px; height:900px; border-radius:50%; filter:blur(140px); opacity:.55; }}
#b1 {{ left:-250px; top:150px; background:{t['blob1']}; }}
#b2 {{ right:-300px; top:700px; background:{t['blob2']}; opacity:.4; }}
#b3 {{ left:100px; top:1100px; background:{t['blob3']}; opacity:.35; }}
#grid {{ position:absolute; inset:0; opacity:.10;
        background-image:linear-gradient(#fff 2px,transparent 2px),linear-gradient(90deg,#fff 2px,transparent 2px);
        background-size:120px 120px; }}
#cam {{ position:absolute; inset:0; }}
.inner {{ position:absolute; left:90px; right:170px; top:300px; height:760px; display:flex; flex-direction:column;
         align-items:center; justify-content:center; text-align:center; gap:36px; }}
.label {{ font-size:60px; color:var(--accent3); letter-spacing:2px; text-shadow:0 6px 0 #000; }}
.box {{ background:var(--box); border:8px solid var(--accent2); border-radius:36px; padding:36px 44px;
       box-shadow:0 0 60px var(--accent2), inset 0 0 40px rgba(24,224,255,.25); }}
.row {{ font-size:100px; line-height:1.12; white-space:nowrap; }}
.w {{ display:inline-block; position:relative; margin:0 10px; }}
.mark {{ color:var(--accent); }}
.ul {{ position:absolute; left:-6px; right:-6px; bottom:4px; height:14px; background:var(--accent3);
      border-radius:8px; transform-origin:left center; }}
.punch {{ font-size:150px; max-width:800px; color:var(--accent3); text-shadow:0 12px 0 #000, 0 0 50px var(--accent); }}
.big {{ font-size:230px; line-height:1; color:var(--accent2); text-shadow:0 14px 0 #000, 0 0 60px var(--accent2); }}
.title {{ font-size:104px; line-height:1.1; max-width:800px; color:#fff; text-shadow:0 10px 0 var(--accent); }}
.ch, .tw {{ display:inline-block; }}
.sub {{ font-size:54px; max-width:780px; color:#fff; text-shadow:0 6px 0 #000; }}
.btn {{ font-size:96px; padding:30px 80px; border-radius:999px; background:var(--accent); color:#fff;
       box-shadow:0 14px 0 #000; }}
.tap {{ width:110px; height:110px; border-radius:50%; border:10px solid #fff; margin-top:-120px; margin-left:260px; }}
.arrow {{ font-size:200px; color:var(--accent3); }}
{spec.get("css", "")}
#caps {{ position:absolute; inset:0; }}
.cap {{ top:1090px; bottom:auto; left:90px; right:170px; height:170px; flex-wrap:wrap; display:flex; align-items:center; justify-content:center; column-gap:36px; row-gap:0;
       font-size:84px; text-align:center; overflow:visible; }}
.cw {{ display:inline-block; color:#fff; -webkit-text-stroke:6px #000; paint-order:stroke fill; text-shadow:0 8px 0 #000; }}
#bar {{ position:absolute; left:60px; right:60px; top:186px; height:12px; border-radius:6px; background:var(--accent3);
       transform-origin:left center; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
  <div id="bg" class="clip" data-start="0" data-duration="{total}" data-track-index="0">
    <div class="blob" id="b1"></div><div class="blob" id="b2"></div><div class="blob" id="b3"></div><div id="grid"></div>
    <div id="bar"></div>
  </div>
  <div id="cam" class="clip" data-start="0" data-duration="{total}" data-track-index="1" data-track-kind="graphics">
    {chr(10).join(scene_markup)}
  </div>
  <div id="caps" class="clip" data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="captions">
    {chr(10).join(caps)}
  </div>
  <audio id="voice" src="assets/voice.mp3" data-start="0" data-duration="{audio_len:.3f}" data-track-index="3" data-volume="1"></audio>
  {bgm_tag}
  {chr(10).join(audio_tags)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.set("#cam", {{ scale: 1, x: 0, y: 0 }}, 0);
function shake(t) {{
  [[-22,10],[18,-12],[-12,8],[8,-4],[0,0]].forEach((p, i) => tl.set("#cam", {{ x: p[0], y: p[1] }}, t + i * 0.035));
}}
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
    (out / "index.html").write_text(doc, encoding="utf-8")
    (out / "meta.json").write_text(json.dumps({"id": out.name, "name": out.name}), encoding="utf-8")
    return out


def hf(args: list[str], cwd: Path) -> int:
    return subprocess.call(["node", str(SKILL_CLI), *args], cwd=cwd)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--task", required=True, type=Path, help="MoneyPrinterTurbo task dir (audio.mp3, subtitle.srt)")
    ap.add_argument("--scenes", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--bgm", type=Path)
    ap.add_argument("--render", action="store_true", help="render MP4 to <out>/renders/final.mp4")
    a = ap.parse_args()
    out = build(a.task.resolve(), a.scenes.resolve(), a.out.resolve(), a.bgm.resolve() if a.bgm else None)
    print(f"project written: {out}")
    if a.render:
        sys.exit(hf(["render", ".", "-o", "renders/final.mp4", "--quality", "delivery",
                     "--low-memory-mode", "--workers", "1"], out))


if __name__ == "__main__":
    main()
