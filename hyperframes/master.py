"""Make the YouTube upload copy of a HyperFrames render, loudness-normalised.

Audio audit 2026-12-17: our uploads measured -17.5 LUFS, ~3.5 dB under YouTube's -14 reference (YouTube
turns loud videos down but never turns quiet ones up), so every Short played quieter than its neighbours
in the feed. This normalises to -14 LUFS / -1.5 dBTP.

--remix swaps the music without re-rendering: it takes the video from the render and re-mixes the
project's assets/voice.mp3 with assets/bgm.mp3 (same volume/fade the bridge uses). Use it after
replacing assets/bgm.mp3, e.g. to drop a Content-ID-claimed track.

    python master.py --project projects/spot4 --out ../storage/tasks/<id>/final-1.mp4 [--remix]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

X264 = ["-c:v", "libx264", "-crf", "24", "-maxrate", "2000k", "-bufsize", "4000k", "-pix_fmt", "yuv420p"]
AAC = ["-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart"]


def bgm_params(index_html: Path) -> tuple[float, float, float]:
    tag = re.search(r'<audio id="bgm"[^>]*>', index_html.read_text(encoding="utf-8")).group(0)
    get = lambda k, d: float(m.group(1)) if (m := re.search(rf'{k}="([\d.]+)"', tag)) else d  # noqa: E731
    return get("data-volume", 0.12), get("data-duration", 0.0), get("data-fade-out", 1.5)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--render", type=Path, help="defaults to <project>/renders/final.mp4")
    ap.add_argument("--remix", action="store_true")
    a = ap.parse_args()
    render = a.render or a.project / "renders" / "final.mp4"
    inputs = ["-i", str(render)]
    if a.remix:
        vol, dur, fade = bgm_params(a.project / "index.html")
        inputs += ["-i", str(a.project / "assets" / "voice.mp3"), "-i", str(a.project / "assets" / "bgm.mp3")]
        # voice.mp3 is 24 kHz mono: force 48 kHz stereo or amix outputs mono, which measures ~3 dB low
        mix = ("[1:a]aformat=sample_rates=48000:channel_layouts=stereo[v];"
               f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{dur},volume={vol},"
               f"afade=t=out:st={dur - fade}:d={fade}[m];[v][m]amix=inputs=2:duration=longest:normalize=0")
    else:
        mix = "[0:a]aformat=sample_rates=48000:channel_layouts=stereo"

    def measure(chain: str) -> float:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *inputs, "-filter_complex",
                            f"{chain},loudnorm=print_format=json[a]", "-map", "[a]", "-f", "null", "-"],
                           capture_output=True, text=True, check=True)
        return float(json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])["input_i"])

    # Gain to -14 LUFS, then a look-ahead limiter at -3 dB (headroom for AAC overshoot -> about -1 dBTP).
    # The limiter eats some loudness, so measure after it and top the gain up (converges in 2-3 rounds).
    # (loudnorm alone undershoots on ~30 s clips: -16.7, and linear mode falls back to dynamic when it would clip.)
    lim = lambda g: f"{mix},volume={g:.2f}dB,alimiter=limit=0.7:attack=2:release=60:level=false"  # noqa: E731
    gain = -14.0 - measure(mix)
    for _ in range(3):
        err = -14.0 - measure(lim(gain))
        if abs(err) < 0.3:
            break
        gain += err
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", lim(gain) + "[a]",
                    "-map", "0:v", "-map", "[a]", "-shortest", *X264, *AAC, str(a.out)], check=True)
    print(a.out)


if __name__ == "__main__":
    main()
