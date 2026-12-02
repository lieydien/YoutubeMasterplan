"""Read narration timings: word start times from subtitle.srt and the audio length next to it."""

import re
import subprocess
from pathlib import Path


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))


def word_time(srt_path: Path, word: str, nth: int = 1) -> float:
    """Start time (s) of the nth subtitle entry whose word equals `word` (case, punctuation and curly quotes ignored)."""
    want, seen = _norm(word), 0
    for block in re.split(r"\n\s*\n", Path(srt_path).read_text(encoding="utf-8").strip()):
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        if _norm(" ".join(lines[2:])) == want:
            seen += 1
            if seen == nth:
                h, m, rest = lines[1].split("-->")[0].strip().split(":")
                s, ms = rest.split(",")
                return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
    raise KeyError(f"{word!r} #{nth} not in {srt_path}")


def audio_len(srt: Path) -> float:
    """Length (s) of the narration audio.mp3 that sits next to `srt`."""
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(Path(srt).parent / "audio.mp3")], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())
