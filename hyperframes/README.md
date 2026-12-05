# HyperFrames motion layer for MoneyPrinterTurbo

MoneyPrinterTurbo still makes the narration (Edge TTS voice + word-level `subtitle.srt`).
HyperFrames (heygen-com/hyperframes, Apache-2.0) replaces the static PIL cards with animated
HTML/GSAP motion graphics rendered frame-by-frame to MP4.

## Requirements (installed 2026-11-19)
- Node 22+ (have 25.9), `hyperframes` 0.9.70 in `node_modules` (npm install)
- FFmpeg + FFprobe on PATH (`winget install --id Gyan.FFmpeg -e --scope user`)
- Google Chrome (system install is detected)
- HyperFrames agent skills in `~/.claude/skills/hyperframes*`

## Workflow
1. Narration only, from the project root:
   `uv run python cli.py --batch-file <batch.json> --stop-at subtitle --task-id <uuid>`
2. Write a scene list (see `examples/gta_scenes.json`). `at` is the second the scene starts
   (read it off `storage/tasks/<uuid>/subtitle.srt`). Kinds:
   `test` (label + framed sentence), `highlight` (same, with `mark: [[row, word], ...]`),
   `punch` (giant slam word + shake), `stat`, `counter` (`from`/`to`, counts up), `title`
   (letter-by-letter), `follow` (animated follow button tap), `cta` (share ask + arrow).
   A scene at 0 s is drawn already on screen - frame 0 is the thumbnail.
3. Build, check, render (from this folder):
   ```
   ..\.venv\Scripts\python.exe mpt_hf.py --task ..\storage\tasks\<uuid> --scenes my_scenes.json ^
       --out projects\<name> --bgm ..\resource\songs\output003.mp3 --render
   ```
   Preview / check by hand inside `projects\<name>`:
   `node %USERPROFILE%\.claude\skills\hyperframes\scripts\plugin-cli.mjs check` / `snapshot --at 0,5,10` / `preview`.
4. Output: `projects\<name>\renders\final.mp4` (1080x1920, 30 fps).

## Characters and the `custom` scene kind
`characters.py` draws original cartoon busts as inline SVG (no likeness of real people or game
characters): `character(id, skin=, hair=, brows=, beard=, scar=, shades=, jacket=, ...)`, with
`#<id>-eyes` for blinks. A `custom` scene takes raw `html` plus `js` lines as `[offset, "tl...(@)"]`,
where `@` becomes the absolute time; a top-level `css` string is injected into the page.

Worked examples (each writes its scene JSON next to itself):
- `examples/make_lineup.py` - "Spot the Suspect in 3 Seconds" (eyewitness lineup)
- `examples/make_disguise.py` - "Spot the Suspect in Disguise" (also overrides the layout:
  `.inner` top 230/height 880, captions at 1140, so frame 0 fills the screen)
- `examples/make_liar.py` - "One of Them Is Lying" (whodunit: four alibis and a visible clue on
  screen from frame 0, countdown beside the title; uses `character(..., stain=colour)`)
- `examples/make_whokilled.py` - "Who Killed the Chef?" (no-reveal whodunit on a blueprint floor plan; one
  scene with `"hold_end": true`, which skips the exit fade so the last frame loops into frame 0; times read
  from `subtitle.srt` by word). Tests: `..\.venv\Scripts\python.exe -m pytest tests -q`
- `examples/make_millionaire.py` - "Who Killed the Millionaire?" (same no-reveal loop, but one big thing at a time:
  four big faces at frame 0, then a full-screen card per suspect, then back to frame 0). Helpers: `anim.py`
  (blink, bob, loop-safe `loop_bob`) and `timing.py` (`word_time`, `audio_len`).
- `examples/make_skier.py` - "Who Killed the Skier?" (scene-first frame 0: one full-screen snowy crime scene with
  the clue drawn in, small suspect tokens, a card per suspect, back to frame 0; stars twinkle in whole cycles, no snowfall since the clue says it stopped).
- `examples/make_painter.py` - "Who Killed the Painter?" (same scene-first format; the clue is a one-of-a-kind
  paint colour on one suspect's shirt, via `character(..., stain=colour)`, with decoy stains on the others).
- `examples/make_lighthouse.py` - "Case #5: Who Killed the Lighthouse Keeper?" (first numbered case with the follow hook
  from `series.py`: `case_tag(n)` on frame 0, then `reveal_card`/`reveal_js` show the previous case's culprit after
  "comment" and cut back to frame 0 on "follow", so each answer only arrives in the next case).

Renders use `--low-memory-mode --workers 1`; close Edge tabs first if free RAM is under ~1 GB.
