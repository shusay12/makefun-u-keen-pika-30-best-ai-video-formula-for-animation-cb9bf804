# Build Report — Best AI Video Formula for Animation

Competition: `u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`
("Best AI Video Formula for Animation — Lock Character, Sound & Quality", $2, free)
Deadline: 2026-12-07T16:30:00Z (23:30 WIB Mon 7 Dec)

## What was built

A fresh, original entry written from scratch (no files copied from any sibling
entry). `main.py` (stdlib only, deterministic) writes one formula text to
`/output/entry.txt`.

The formula covers every judge criterion, in the judge's priority order:

1. **Full formula** — prompt template with slots, 6-step workflow, tool chain
   (Kling/Pika img2vid, ElevenLabs, CapCut), exact settings.
2. **Character lock** — Milo character sheet (orange tabby, big green eyes,
   blue scarf), fixed seed 4177, `milo_ref.png` as img2vid reference in every
   scene, sheet pasted verbatim.
3. **Sound lock** — one voice (Milo's warm meow, ElevenLabs voice "Milo",
   stability 65), rain loop −18 dB, one piano track at 72 bpm ducked −12 dB,
   mixed once and reused.
4. **Quality lock** — Pixar-style 3D, 9:16, 24 fps, 1080x1920 upscale,
   colour-matched to Scene 1, motion 4/10, slow smooth motion.
5. **Repeatability** — applied scene by scene to the published Milo story
   (S1 rain/lantern unlit, S2 lantern glows gold, S3 shared light under one
   umbrella), plus a carry-over rule (end on Milo's pose, start next scene
   from that frame; if it drifts, change only the action — never the locks).

## Gate check (sealed scorer: UTF-8, 1–1000 chars, not only whitespace)

- Entry: **995 characters, 999 bytes**, non-whitespace: yes → VALID.
- sha256 of `/output/entry.txt`:
  `cd46557dbc34c0803c86cae365d5b11a6a40400e34f0952053d80cfd9b84fbd7`

## Verification evidence

- Ran `python3 main.py` twice; both runs wrote identical bytes:
  `cmp` on the two outputs → no difference ("BYTE-IDENTICAL").
- Run 1 and run 2 both reported "995 chars, 999 bytes".
- README badges verified against
  `GET /api/competitions/<slug>/requirements` → `how_to_submit.readme_template`
  (competition badge, rank badge, reward badge, bounty link; no shields.io).
- LICENSE: MIT, first line `SPDX-License-Identifier: MIT`.

## Files

- `main.py` — entrypoint, stdlib only.
- `README.md` — badges, description, run instructions.
- `LICENSE` — MIT.
- `BUILD-REPORT.md` — this file.

## Caveats

- No dev/final judge score exists yet — the entry has not been graded; nothing
  here is a practice or final score.
- The entry is a written formula only; no video was generated or claimed as
  generated. Tool names (Kling/Pika, ElevenLabs, CapCut) are the formula's
  recommended chain, not a claim of use.
- The entry was trimmed hard to fit the 1000-character gate (995 chars), so
  wording is terse; the "blue knitted scarf" of the brief is shortened to
  "blue scarf", and per-scene clip length (5 s) was cut during trimming —
  the workflow states motion 4/10 but no clip duration.
