"""Build a 16:9 long-form "list documentary" (narration + cards + archive photos) for Infra Obscura.

Pivot 2026-12-18: Shorts die after their first test batch and don't count toward YPP watch hours, so the
channel moved to 20-30 min lists of strange true history (niche scan: small channels hit 20-250x their
median with this shape). HyperFrames renders through a browser and is too slow for 20 minutes, so this
builds the cards with PIL and the motion with ffmpeg (slow push-in on every beat).

    python doc.py --spec examples/doc1_spec.py --task ../storage/tasks/<id> --images ../storage/docs/doc1/img \
                  --out ../storage/docs/doc1 [--bgm-seed 5] [--jobs 4]

Outputs in --out: final.mp4 (-14 LUFS), captions.srt (sentence level, upload to YouTube), chapters.txt
(paste into the description), shorts.json (start/end of every entry, for cutting hook Shorts).
Spec module: TITLE, VOICE, RATE, INTRO, ENTRIES, OUTRO - see examples/doc1_spec.py for the beat format.
"""
from __future__ import annotations

import argparse
import importlib.util
import io
import json
import subprocess
import sys
import textwrap
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import dialogue

W, H, FPS = 1920, 1080, 30
BG, INK, GOLD, DIM = (16, 14, 11), (239, 230, 210), (217, 164, 65), (150, 140, 120)
FONTS = Path("C:/Windows/Fonts")
SERIF_B, SERIF_I, SANS = FONTS / "georgiab.ttf", FONTS / "georgiai.ttf", FONTS / "bahnschrift.ttf"
X264 = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS)]


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


# ---------------------------------------------------------------- spec -> beats
def load_spec(path: Path):
    spec = importlib.util.spec_from_file_location("docspec", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def flatten(spec) -> list[dict]:
    beats = [dict(text=t, vis=v, chapter=None) for t, v in spec.INTRO]
    for n, entry in enumerate(spec.ENTRIES, 1):
        name = entry[0][1][2]
        for k, (t, v) in enumerate(entry):
            beats.append(dict(text=t, vis=v, chapter=(n, name), first=k == 0))
    beats += [dict(text=t, vis=v, chapter=None) for t, v in spec.OUTRO]
    return beats


# ---------------------------------------------------------------- drawing
def backdrop() -> Image.Image:
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    vign = 1 - 0.55 * np.clip((x ** 2 * 0.6 + (y * 2 - 1) ** 2 * 0.9), 0, 1)
    base = np.array(BG, float)[None, None, :] * (0.75 + 0.5 * vign[..., None])
    rng = np.random.default_rng(7)
    base += rng.normal(0, 4.5, (H, W, 1))
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))


BACK = None


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur] if cur else lines


def fit_text(draw, text, path, size, max_w, max_lines):
    while size > 30:
        f = font(path, size)
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 6
    return f, lines


def block(draw, lines, fnt, cx, cy, fill, spacing=1.18, anchor="center"):
    lh = fnt.size * spacing
    top = cy - lh * len(lines) / 2
    for i, ln in enumerate(lines):
        y = top + i * lh + lh / 2
        if anchor == "center":
            draw.text((cx, y), ln, font=fnt, fill=fill, anchor="mm")
        else:
            draw.text((cx, y), ln, font=fnt, fill=fill, anchor="lm")
    return top, top + lh * len(lines)


TAG_PREFIX = "No."  # spec may set CHAPTER_TAG = "Chapter" for single-story videos


def chapter_tag(draw, chapter):
    if not chapter:
        return
    n, name = chapter
    f = font(SANS, 34)
    tag = f"{TAG_PREFIX} {n}"
    draw.text((80, 70), tag, font=f, fill=GOLD, anchor="lm")
    draw.text((80 + draw.textlength(tag, font=f) + 22, 70), name.upper(), font=f, fill=DIM, anchor="lm")


def card(vis, chapter, images: Path) -> Image.Image:
    kind = vis[0]
    if kind == "image":
        p = images / vis[1]
        if p.exists():
            return photo(p, vis[2], chapter)
        vis, kind = ("line", vis[2]), "line"
    if kind == "full" and not (images / vis[1]).exists():
        vis, kind = ("line", vis[2]), "line"
    if kind == "full":
        return full(images / vis[1], vis[2], chapter, *(vis[3] if len(vis) > 3 else (0.5, 0.5, 1.0)),
                    vis[4] if len(vis) > 4 else None)
    im = BACK.copy()
    d = ImageDraw.Draw(im)
    if kind == "entry":
        _, n, title, where = vis
        fn = font(SERIF_B, 430)
        d.text((560, H / 2 + 10), str(n), font=fn, fill=GOLD, anchor="rm")
        d.line([(640, 330), (640, 750)], fill=GOLD, width=4)
        ft, lines = fit_text(d, title, SERIF_B, 120, 1150, 3)
        top, bot = block(d, lines, ft, 700, H / 2 - 30, INK, anchor="left")
        d.text((704, bot + 50), where.upper(), font=font(SANS, 46), fill=DIM, anchor="lm")
    elif kind == "fact":
        _, big, label = vis
        fb, lb = fit_text(d, big, SERIF_B, 250, 1700, 1)
        block(d, lb, fb, W / 2, H / 2 - 70, GOLD)
        fl, ll = fit_text(d, label, SANS, 64, 1500, 2)
        block(d, ll, fl, W / 2, H / 2 + 140, INK)
        chapter_tag(d, chapter)
    elif kind == "quote":
        _, text, who = vis
        d.text((W / 2, 250), "\u201c", font=font(SERIF_B, 220), fill=GOLD, anchor="mm")
        fq, lq = fit_text(d, text, SERIF_I, 92, 1500, 4)
        _, bot = block(d, lq, fq, W / 2, H / 2 + 20, INK)
        d.text((W / 2, bot + 70), "\u2014 " + who, font=font(SANS, 46), fill=DIM, anchor="mm")
        chapter_tag(d, chapter)
    elif kind == "title":
        d.text((W / 2, 300), "I N F R A   O B S C U R A", font=font(SANS, 40), fill=GOLD, anchor="mm")
        ft, lt = fit_text(d, vis[1], SERIF_B, 112, 1600, 3)
        block(d, lt, ft, W / 2, H / 2 + 40, INK)
    else:  # line
        fl, ll = fit_text(d, vis[1], SERIF_B, 104, 1500, 3)
        top, _ = block(d, ll, fl, W / 2, H / 2 + 10, INK)
        d.line([(W / 2 - 60, top - 50), (W / 2 + 60, top - 50)], fill=GOLD, width=5)
        chapter_tag(d, chapter)
    return im


def photo(path: Path, caption: str, chapter) -> Image.Image:
    src = Image.open(path).convert("RGB")
    cover = src.copy()
    s = max(W / cover.width, H / cover.height)
    cover = cover.resize((int(cover.width * s) + 1, int(cover.height * s) + 1)).crop((0, 0, W, H))
    cover = Image.blend(cover.filter(ImageFilter.GaussianBlur(40)), Image.new("RGB", (W, H), BG), 0.55)
    s = min((W - 160) / src.width, (H - 160) / src.height)
    fg = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
    cover.paste(fg, ((W - fg.width) // 2, (H - fg.height) // 2))
    d = ImageDraw.Draw(cover, "RGBA")
    f = font(SANS, 40)
    tw = d.textlength(caption, font=f)
    d.rectangle([(60, H - 140), (60 + tw + 60, H - 70)], fill=(0, 0, 0, 175))
    d.rectangle([(60, H - 140), (66, H - 70)], fill=GOLD + (255,))
    d.text((96, H - 105), caption, font=f, fill=INK, anchor="lm")
    chapter_tag(d, chapter)
    return cover


def full(path: Path, caption: str, chapter, fx=0.5, fy=0.5, zoom=1.0, big=None) -> Image.Image:
    """Full-screen crop centred on (fx, fy) (0-1 of the picture); zoom 1 = widest 16:9 crop that fits."""
    src = Image.open(path).convert("RGB")
    cw = min(src.width, src.height * W / H) / zoom
    ch = cw * H / W
    x = min(max(fx * src.width - cw / 2, 0), src.width - cw)
    y = min(max(fy * src.height - ch / 2, 0), src.height - ch)
    im = src.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))
    g = np.linspace(0, 1, H)[:, None]
    dark = 0.55 * np.clip(1 - g / 0.16, 0, 1) + (0.8 if big else 0.6) * np.clip((g - (0.45 if big else 0.75)) / 0.4, 0, 1)
    im = Image.fromarray((np.array(im) * (1 - dark[..., None])).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    if big:
        f, lines = fit_text(d, big, SERIF_B, 120, 1600, 2)
        block(d, lines, f, W / 2, H - 290, GOLD)
    if caption:
        f = font(SANS, 38)
        d.rectangle([(60, H - 128), (66, H - 72)], fill=GOLD + (255,))
        d.text((88, H - 100), caption, font=f, fill=INK, anchor="lm")
    chapter_tag(d, chapter)
    return im


# ---------------------------------------------------------------- video
def segment(png: Path, out: Path, dur: float, fade: bool, move: int = 0):
    n = max(int(round(dur * FPS)), 1)
    if out.exists() and out.stat().st_mtime > png.stat().st_mtime:  # resume: keep finished, complete clips
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                            "stream=nb_read_packets", "-of", "csv=p=0", str(out)], capture_output=True, text=True)
        if r.stdout.strip() == str(n):
            return
    z, x = [(f"1+0.05*on/{n}", "iw/2-(iw/zoom/2)"), (f"1.08-0.07*on/{n}", "iw/2-(iw/zoom/2)"),
            ("1.08", f"(iw-iw/zoom)*on/{n}"), ("1.08", f"(iw-iw/zoom)*(1-on/{n})")][move]
    vf = (f"scale=3840:-1,zoompan=z='{z}':x='{x}':y='ih/2-(ih/zoom/2)'"
          f":d={n}:s={W}x{H}:fps={FPS}")
    if fade:
        vf += ",fade=t=in:st=0:d=0.5"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-vf", vf,
                    "-frames:v", str(n), *X264, str(out)], check=True)


def loudness(args: list[str]) -> float:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *args, "-vn", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1]
    return float(json.loads(txt)["input_i"])


def ts(t: float, sep=","):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"


def main():
    global BACK
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True, type=Path)
    ap.add_argument("--task", required=True, type=Path)
    ap.add_argument("--images", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--bgm-seed", type=int, default=5)
    ap.add_argument("--bgm-volume", type=float, default=0.07)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--cards-only", action="store_true", help="draw the PNG cards and stop (for review)")
    a = ap.parse_args()
    spec = load_spec(a.spec)
    global TAG_PREFIX
    TAG_PREFIX = getattr(spec, "CHAPTER_TAG", "No.")
    beats = flatten(spec)
    out, cards = a.out, a.out / "cards"
    cards.mkdir(parents=True, exist_ok=True)
    BACK = backdrop()

    # 1. narration (cached)
    lines_f = a.task / "lines.json"
    if not lines_f.exists() or [x["text"] for x in json.loads(lines_f.read_text(encoding="utf-8"))] != [b["text"] for b in beats]:
        pauses = {}
        for i, b in enumerate(beats):
            if b.get("first"):
                pauses[str(i)] = 0.8
            if i + 1 < len(beats) and beats[i + 1].get("first"):
                pauses[str(i)] = 1.2
        dialogue.record({"voices": {"N": spec.VOICE}, "rate": spec.RATE, "gap": 0.45, "pauses": pauses,
                         "lines": [["N", b["text"]] for b in beats]}, a.task)
    lines = json.loads(lines_f.read_text(encoding="utf-8"))
    voice = a.task / "audio.mp3"
    total = lines[-1]["end"] + 2.5
    starts = [0.0] + [ln["start"] - 0.15 for ln in lines[1:]]
    durs = [e - s for s, e in zip(starts, starts[1:] + [total])]

    # 2. cards: a beat's visual may be a list of visuals that share its time equally
    shots = []
    for b, dur in zip(beats, durs):
        vs = b["vis"] if isinstance(b["vis"], list) else [b["vis"]]
        shots += [(v, b["chapter"], dur / len(vs)) for v in vs]
    # snap shot lengths to whole frames on the running total, so rounding never drifts from the voice
    t, snapped = 0.0, []
    for v, ch, dur in shots:
        f0, t = round(t * FPS), t + dur
        snapped.append((v, ch, (round(t * FPS) - f0) / FPS))
    shots = snapped
    for i, (v, ch, _) in enumerate(shots):
        buf = io.BytesIO()
        card(v, ch, a.images).save(buf, "PNG")
        f = cards / f"{i:03d}.png"
        if not f.exists() or f.read_bytes() != buf.getvalue():  # unchanged cards keep their date, so clips resume
            f.write_bytes(buf.getvalue())
    pics = sum(d for v, _, d in shots if v[0] in ("image", "full"))
    print(f"{len(beats)} beats, {len(shots)} shots, {total / 60:.1f} min, pictures {pics / total:.0%} of the time")
    if a.cards_only:
        return

    # 3. motion segments, in parallel
    segs = out / "segs"
    segs.mkdir(exist_ok=True)
    with ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(lambda i: segment(cards / f"{i:03d}.png", segs / f"{i:03d}.mp4", shots[i][2],
                                      shots[i][0][0] in ("entry", "title"),
                                      i % 4 if shots[i][0][0] == "full" else 0), range(len(shots))))
    (segs / "list.txt").write_text("".join(f"file '{i:03d}.mp4'\n" for i in range(len(shots))))
    video = out / "video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(segs / "list.txt"),
                    "-c", "copy", str(video)], check=True)

    # 4. music + mix + master to -14 LUFS (same method as master.py: stereo 48 kHz, gain + limiter, iterate)
    bgm = out / "bgm.mp3"
    if not bgm.exists():
        subprocess.run([sys.executable, str(Path(__file__).with_name("bgm.py")), "--seconds", f"{total:.1f}",
                        "--seed", str(a.bgm_seed), "--bpm", "70", "--out", str(bgm)], check=True)
    mix = (f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo[v];"
           f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total},volume={a.bgm_volume},"
           f"afade=t=out:st={total - 3}:d=3[m];[v][m]amix=inputs=2:duration=longest:normalize=0")
    ins = ["-i", str(video), "-i", str(voice), "-i", str(bgm)]
    lim = lambda g: f"{mix},volume={g:.2f}dB,alimiter=limit=0.7:attack=2:release=60:level=false"  # noqa: E731
    meas = lambda chain: loudness([*ins, "-filter_complex", chain + ",loudnorm=print_format=json"])  # noqa: E731
    gain = -14.0 - meas(mix)
    for _ in range(3):
        err = -14.0 - meas(lim(gain))
        if abs(err) < 0.3:
            break
        gain += err
    final = out / "final.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", lim(gain) + "[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-movflags", "+faststart", "-t", f"{total:.2f}", str(final)], check=True)

    # 5. captions, chapters, short cut points
    (out / "captions.srt").write_text("".join(
        f"{k}\n{ts(ln['start'])} --> {ts(ln['end'])}\n" + "\n".join(textwrap.wrap(ln["text"], 60)) + "\n\n"
        for k, ln in enumerate(lines, 1)), encoding="utf-8")
    chap, shorts = ["00:00 Intro"], []
    for i, b in enumerate(beats):
        if b.get("first"):
            s = int(starts[i])
            chap.append(f"{s // 60:02d}:{s % 60:02d} {b['chapter'][0]}. {b['chapter'][1]}")
            j = i + 1
            while j < len(beats) and beats[j]["chapter"] == b["chapter"]:
                j += 1
            shorts.append({"n": b["chapter"][0], "name": b["chapter"][1], "start": starts[i],
                           "end": starts[j] if j < len(beats) else total})
    chap.append(f"{int(starts[len(beats) - len(spec.OUTRO)]) // 60:02d}:"
                f"{int(starts[len(beats) - len(spec.OUTRO)]) % 60:02d} "
                + getattr(spec, "OUTRO_CHAPTER", "Which one didn't you believe?"))
    (out / "chapters.txt").write_text("\n".join(chap) + "\n", encoding="utf-8")
    (out / "shorts.json").write_text(json.dumps(shorts, indent=1), encoding="utf-8")
    print(final, f"{total / 60:.1f} min")


if __name__ == "__main__":
    main()
