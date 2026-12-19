"""Build a 9:16 hook Short for a long-form doc.py video: camera moves over archive images + word captions.

    python doc_short.py --spec examples/doc1_short_pope.json --images ../storage/docs/doc1/img \
                        --task ../storage/tasks/<id> [--bgm-seed 5]

Spec: {"voice","rate","gap","lines":[{"text", "shots":[{"img","from":[cx,cy,w],"to":[cx,cy,w]}], "big"?}]}
from/to are 9:16 crops in source pixels (centre x, centre y, width). A line's shots share its time equally.
"big" is the large headline shown for that line; "big_y" moves it (default 300), "nocap" hides the captions. Output: <task>/final-1.mp4, -14 LUFS.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

import dialogue
from doc import FONTS, GOLD, loudness, wrap, font

W, H, FPS = 1080, 1920, 30
IMPACT = FONTS / "impact.ttf"


def words_of(srt: Path) -> list[tuple[float, float, str]]:
    def sec(s):
        h, m, r = s.split(":")
        return int(h) * 3600 + int(m) * 60 + float(r.replace(",", "."))
    out = []
    for blk in srt.read_text(encoding="utf-8").strip().split("\n\n"):
        _, t, w = blk.split("\n", 2)
        a, b = t.split(" --> ")
        out.append((sec(a), sec(b), w))
    return out


def chunks(words, lines, size=3):
    """Caption groups of up to `size` words that never cross a line."""
    out = []
    for ln in lines:
        ws = [w for w in words if ln["start"] - 0.05 <= w[0] < ln["end"]]
        toks = ln["text"].split()
        groups = [[]]
        for i, w in enumerate(ws):
            if len(groups[-1]) == size or (i and len(toks) == len(ws) and toks[i - 1][-1] in ".,?!"):
                groups.append([])
            groups[-1].append(w)
        for k, g in enumerate(groups):
            out.append((g[0][0], groups[k + 1][0][0] if k + 1 < len(groups) else ln["end"] + 0.1, g))
    return out


def text(d, x, y, s, f, fill, stroke=9):
    d.text((x, y), s, font=f, fill=fill, anchor="lm", stroke_width=stroke, stroke_fill=(0, 0, 0))


G: dict = {}


def init(state, images):
    G.update(state, fc=font(IMPACT, 104), fb=font(IMPACT, 150),
             imgs={k: Image.open(images / k).convert("RGB") for k in {x[2]["img"] for x in state["shots"]}})
    shade = Image.new("L", (1, H))
    shade.putdata([int(70 * max(0, 1 - y / 620) + 90 * max(0, 1 - abs(y - 1330) / 420)) for y in range(H)])
    G["shade"] = shade.resize((W, H))


def frame(n: int) -> bytes:
    t = n / FPS
    s, e, sh, ln = next((x for x in G["shots"] if x[0] <= t < x[1]), G["shots"][-1])
    p = min((t - s) / (e - s), 1)
    p = 1 - (1 - p) ** 2
    cx, cy, w = (u + (v - u) * p for u, v in zip(sh["from"], sh["to"]))
    h, im = w * H / W, G["imgs"][sh["img"]]
    x0 = min(max(cx - w / 2, 0), im.width - w)
    y0 = min(max(cy - h / 2, 0), im.height - h)
    assert x0 >= 0 and y0 >= 0, f"crop larger than {sh['img']}: {w:.0f}x{h:.0f} vs {im.size}"
    fr = im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
    fr.paste((0, 0, 0), (0, 0), G["shade"])
    d = ImageDraw.Draw(fr)
    if ln.get("big"):
        rows = wrap(d, ln["big"], G["fb"], 940)
        for r, row in enumerate(rows):
            text(d, (W - d.textlength(row, font=G["fb"])) / 2, ln.get("big_y", 300) + r * 165, row, G["fb"], GOLD if r % 2 else "white", 11)
    cap = next((c for c in G["caps"] if c[0] - 0.05 <= t < c[1]), None)
    if cap and not ln.get("nocap"):
        ws = [re.sub(r"[.,]$", "", w[2]).upper() for w in cap[2]]
        f = G["fc"]
        while sum(d.textlength(w + " ", font=f) for w in ws) > 900:
            f = font(IMPACT, f.size - 6)
        x = (W - d.textlength(" ".join(ws), font=f)) / 2
        for w, (ws0, _, _) in zip(ws, cap[2]):
            text(d, x, 1330, w, f, GOLD if t >= ws0 - 0.05 else "white")
            x += d.textlength(w + " ", font=f)
    return fr.tobytes()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True, type=Path)
    ap.add_argument("--images", required=True, type=Path)
    ap.add_argument("--task", required=True, type=Path)
    ap.add_argument("--bgm-seed", type=int, default=5)
    ap.add_argument("--bgm-volume", type=float, default=0.09)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    texts = [ln["text"] for ln in spec["lines"]]
    lf = a.task / "lines.json"
    if not lf.exists() or [x["text"] for x in json.loads(lf.read_text(encoding="utf-8"))] != texts:
        dialogue.record({"voices": {"N": spec["voice"]}, "rate": spec["rate"], "gap": spec.get("gap", 0.25),
                         "lines": [["N", t] for t in texts]}, a.task)
    lines = json.loads(lf.read_text(encoding="utf-8"))
    total = lines[-1]["end"] + 0.35
    caps = chunks(words_of(a.task / "subtitle.srt"), lines)
    shots = []
    starts = [0.0] + [ln["start"] - 0.05 for ln in lines[1:]] + [total]
    for i, ln in enumerate(spec["lines"]):
        step = (starts[i + 1] - starts[i]) / len(ln["shots"])
        for k, sh in enumerate(ln["shots"]):
            shots.append((starts[i] + k * step, starts[i] + (k + 1) * step, sh, ln))
    silent = a.task / "video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-maxrate", "6000k",
                           "-bufsize", "12000k", "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(a.jobs, initializer=init, initargs=({"shots": shots, "caps": caps}, a.images)) as ex:
        for fr in ex.map(frame, range(int(total * FPS)), chunksize=8):
            ff.stdin.write(fr)
    ff.stdin.close()
    assert ff.wait() == 0
    bgm = a.task / "bgm.mp3"
    subprocess.run([sys.executable, str(Path(__file__).with_name("bgm.py")), "--seconds", f"{total:.1f}", "--seed",
                    str(a.bgm_seed), "--bpm", "84", "--out", str(bgm)], check=True)
    mix = ("[1:a]aformat=sample_rates=48000:channel_layouts=stereo[v];"
           f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total},volume={a.bgm_volume}[m];"
           "[v][m]amix=inputs=2:duration=longest:normalize=0")
    ins = ["-i", str(silent), "-i", str(a.task / "audio.mp3"), "-i", str(bgm)]
    lim = lambda g: f"{mix},volume={g:.2f}dB,alimiter=limit=0.7:attack=2:release=60:level=false"  # noqa: E731
    meas = lambda c: loudness([*ins, "-filter_complex", c + ",loudnorm=print_format=json"])  # noqa: E731
    gain = -14.0 - meas(mix)
    for _ in range(4):
        err = -14.0 - meas(lim(gain))
        if abs(err) < 0.3:
            break
        gain += err
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", lim(gain) + "[a]", "-map", "0:v",
                    "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags",
                    "+faststart", "-t", f"{total:.2f}", str(a.task / "final-1.mp4")], check=True)
    for ln in lines:
        print(f'{ln["start"]:6.2f}-{ln["end"]:6.2f} {ln["text"]}')
    print(f"total {total:.1f}s")


if __name__ == "__main__":
    main()
