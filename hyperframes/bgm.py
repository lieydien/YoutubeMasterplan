"""Original, procedurally generated background music for Infra Obscura Shorts.

Why: every Short used resource/songs/output003.mp3, which Content ID matched as
"Sweet Dreams Calm Piano" (PRADED, claimed via HAAWK) on 2026-12-17. Music made
here from sine/noise synthesis has no third-party owner, so it can't be claimed.

Style: low-key detective suspense - minor pad, soft plucked arpeggio, clock tick
(fits the countdown format) and a heartbeat pulse. Ends where it starts so the
Short loops cleanly.

    python bgm.py --seconds 32 --out projects/x/assets/bgm.mp3 [--seed 3] [--bpm 96]
"""
from __future__ import annotations

import argparse
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 44100
A4 = 440.0

# A-minor family progressions (semitones from A3 = MIDI 57). Seed picks one.
PROGRESSIONS = [
    [[0, 3, 7], [-4, 0, 3], [-7, -4, 0], [-5, -1, 2]],   # Am F Dm E
    [[0, 3, 7], [-2, 2, 5], [-4, 0, 3], [-5, -1, 2]],    # Am G F E
    [[0, 3, 7], [-7, -4, 0], [-4, 0, 3], [-5, -1, 2]],   # Am Dm F E
]


def hz(semi_from_a3: float) -> float:
    return A4 / 2 * 2 ** (semi_from_a3 / 12)


def env_adsr(n: int, a: float, d: float, s: float, r: float) -> np.ndarray:
    a_n, d_n, r_n = int(a * SR), int(d * SR), int(r * SR)
    s_n = max(n - a_n - d_n - r_n, 0)
    e = np.concatenate([
        np.linspace(0, 1, a_n, endpoint=False),
        np.linspace(1, s, d_n, endpoint=False),
        np.full(s_n, s),
        np.linspace(s, 0, r_n),
    ])
    return np.pad(e, (0, max(n - len(e), 0)))[:n]


def pad_voice(f: float, n: int, rng: np.random.Generator) -> np.ndarray:
    t = np.arange(n) / SR
    out = np.zeros(n)
    for det in (-0.12, 0.0, 0.12):          # three detuned partials = soft chorus
        ph = rng.uniform(0, 2 * np.pi)
        ff = f * 2 ** (det / 12)
        out += np.sin(2 * np.pi * ff * t + ph) + 0.25 * np.sin(4 * np.pi * ff * t + ph)
    return out / 3


def pluck(f: float, n: int) -> np.ndarray:
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return tone * np.exp(-t * 5.5)


def tick(n: int, rng: np.random.Generator, accent: bool) -> np.ndarray:
    t = np.arange(n) / SR
    click = rng.standard_normal(n) * np.exp(-t * 260)
    body = np.sin(2 * np.pi * (2400 if accent else 1800) * t) * np.exp(-t * 180)
    return 0.5 * click + body


def thump(n: int) -> np.ndarray:
    t = np.arange(n) / SR
    f = 55 * np.exp(-t * 8) + 38
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def place(buf: np.ndarray, sig: np.ndarray, at: float, gain: float) -> None:
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += gain * sig[: j - i]


def render(seconds: float, bpm: float, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    prog = PROGRESSIONS[seed % len(PROGRESSIONS)]
    n = int(seconds * SR)
    beat = 60 / bpm
    bar = 4 * beat
    padL, padR = np.zeros(n), np.zeros(n)
    arp, perc = np.zeros(n), np.zeros(n)

    t0, k = 0.0, 0
    while t0 < seconds:
        chord = prog[k % len(prog)]
        seg = int(bar * SR) + int(0.6 * SR)            # overlap into next bar
        e = env_adsr(seg, 0.5, 0.4, 0.8, 0.9)
        for i, s in enumerate(chord):
            v = pad_voice(hz(s - 12), seg, rng) * e
            pan = 0.35 + 0.15 * i
            place(padL, v, t0, 1 - pan)
            place(padR, v, t0, pan)
        place(padL, pad_voice(hz(chord[0] - 24), seg, rng) * e, t0, 0.6)  # bass
        place(padR, pad_voice(hz(chord[0] - 24), seg, rng) * e, t0, 0.6)
        notes = [chord[0], chord[1], chord[2], chord[1] + 12 if k % 2 else chord[2] + 5]
        for b in range(8):                              # eighth-note arpeggio
            s = notes[(b * 3 + k) % 4] + (12 if b in (3, 7) else 0)
            place(arp, pluck(hz(s), int(0.9 * SR)), t0 + b * beat / 2, 0.9 if b % 2 == 0 else 0.6)
        for b in range(4):
            place(perc, tick(int(0.06 * SR), rng, b == 0), t0 + b * beat, 0.25)
            place(perc, tick(int(0.04 * SR), rng, False), t0 + b * beat + beat / 2, 0.1)
            if b in (0, 2):
                place(perc, thump(int(0.5 * SR)), t0 + b * beat, 0.9)
                place(perc, thump(int(0.4 * SR)), t0 + b * beat + 0.22, 0.5)
        t0 += bar
        k += 1

    L = 0.55 * padL + 0.30 * arp + 0.35 * perc
    R = 0.55 * padR + 0.30 * np.roll(arp, int(0.011 * SR)) + 0.35 * perc  # tiny delay = width
    st = np.stack([L, R], axis=1)
    fi, fo = int(0.25 * SR), int(1.2 * SR)              # soft head, tail fades into loop
    st[:fi] *= np.linspace(0, 1, fi)[:, None]
    st[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return st / (np.abs(st).max() + 1e-9) * 0.89


def write_mp3(st: np.ndarray, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        wav = Path(d) / "bgm.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((st * 32767).astype("<i2").tobytes())
        # -18 LUFS: at the bridge's bgm volume 0.1 (-20 dB) this sits ~18 dB under
        # the Edge-TTS voice (~-20 LUFS). The old stock track was 24 dB under = inaudible.
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav),
                        "-af", "loudnorm=I=-18:TP=-2:LRA=11", "-ar", str(SR), "-c:a", "libmp3lame", "-b:a", "192k", str(out)], check=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seconds", type=float, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--bpm", type=float, default=96)
    a = ap.parse_args()
    write_mp3(render(a.seconds, a.bpm, a.seed), a.out)
    print(a.out)


if __name__ == "__main__":
    main()
