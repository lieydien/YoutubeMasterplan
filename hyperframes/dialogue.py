"""Record a multi-voice dialogue into a MoneyPrinterTurbo-style task dir for the HyperFrames bridge.

Each line is spoken by its own Edge TTS voice. Output in <task>/:
  audio.mp3     all lines joined, with a short pause between them
  subtitle.srt  one entry per word (from Edge's WordBoundary events), so the bridge captions work unchanged
  lines.json    [{"i", "who", "text", "start", "end"}] for camera cuts, name plates and mouth flaps

Usage: python dialogue.py --script examples/ep2_script.json --task ../storage/tasks/<id>
Script JSON: {"voices": {"RAFI": "en-US-AndrewMultilingualNeural", ...}, "rate": "+8%", "gap": 0.3,
              "lines": [["RAFI", "Twelve floors of stairs..."], ...]}
"""

from __future__ import annotations

import argparse
import asyncio
import io
import json
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# Trust the OS certificate store (corporate TLS proxies such as Zscaler) before edge_tts builds its SSL context,
# the same way the main app does in app/__init__.py.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app.utils import system_certs  # noqa: E402

system_certs.install()

import edge_tts  # noqa: E402

SR = 24000


def _ts(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


async def _speak(text: str, voice: str, rate: str) -> tuple[bytes, list[tuple[float, float, str]]]:
    audio, words = bytearray(), []
    async for ch in edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary").stream():
        if ch["type"] == "audio":
            audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            words.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
    if not audio or not words:
        raise RuntimeError(f"empty TTS for {voice}: {text!r}")
    return bytes(audio), words


def _to_pcm(mp3: bytes) -> bytes:
    return subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-f", "s16le", "-ac", "1", "-ar", str(SR), "pipe:1"],
                          input=mp3, capture_output=True, check=True).stdout


def record(script: dict, task: Path, tries: int = 6) -> list[dict]:
    task.mkdir(parents=True, exist_ok=True)
    voices, rate, gap = script["voices"], script.get("rate", "+8%"), float(script.get("gap", 0.3))
    pcm, srt, lines, t = bytearray(), [], [], 0.25
    pcm += b"\0\0" * int(SR * t)

    def speak(line):
        who, text = line
        for k in range(tries):
            try:
                mp3, words = asyncio.run(_speak(text, voices[who], rate))
                return _to_pcm(mp3), words
            except Exception:  # Edge TTS drops connections now and then
                if k == tries - 1:
                    raise

    with ThreadPoolExecutor(4) as ex:
        spoken = list(ex.map(speak, script["lines"]))
    for i, ((who, text), (raw, words)) in enumerate(zip(script["lines"], spoken)):
        dur = len(raw) / 2 / SR
        srt += [(t + a, t + b, w) for a, b, w in words]
        lines.append({"i": i, "who": who, "text": text, "start": round(t, 3), "end": round(t + dur, 3)})
        pcm += raw
        pause = float(script.get("pauses", {}).get(str(i), gap))
        pcm += b"\0\0" * int(SR * pause)
        t += dur + pause
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR), w.writeframes(bytes(pcm))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "pipe:0", "-c:a", "libmp3lame", "-b:a", "128k",
                    str(task / "audio.mp3")], input=buf.getvalue(), check=True)
    (task / "subtitle.srt").write_text(
        "".join(f"{n}\n{_ts(a)} --> {_ts(b)}\n{w}\n\n" for n, (a, b, w) in enumerate(srt, 1)), encoding="utf-8")
    (task / "lines.json").write_text(json.dumps(lines, indent=1), encoding="utf-8")
    return lines


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True, type=Path)
    ap.add_argument("--task", required=True, type=Path)
    a = ap.parse_args()
    for ln in record(json.loads(a.script.read_text(encoding="utf-8")), a.task):
        print(f'{ln["start"]:6.2f}-{ln["end"]:6.2f} {ln["who"]:7} {ln["text"]}')
