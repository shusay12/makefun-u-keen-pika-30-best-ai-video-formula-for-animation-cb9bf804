#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula text to /output/entry.txt (created if missing).
Standard library only, fully deterministic: the same bytes every run.
"""

import os

ENTRY = """MILO FORMULA — lock character, sound, quality.

CHARACTER: Milo = orange tabby, big green eyes, blue scarf. Seed 4177. milo_ref.png as img2vid ref in EVERY scene; paste verbatim, never rewrite.

TEMPLATE: '[Pixar 3D 9:16 24fps] [SHOT] [MILO] [ACTION] [LIGHT]. Seed 4177, ref milo_ref.png, warm light, slow motion, no text.'

WORKFLOW: 1 Sheet, ref. 2 Write 3 prompts. 3 Kling/Pika img2vid, seed 4177, motion 4/10. 4 Check eyes/scarf; redo drift only. 5 Upscale 1080x1920, match S1; CapCut, crossfade 6f.

SOUND: Voice: Milo's warm meow, ElevenLabs 'Milo', stability 65. Rain loop -18dB, all scenes. Piano 72bpm, same track, duck -12dB under meow; mix once, reuse.

SCENES: S1 Milo walks alone in rain, lantern unlit. S2 Lantern glows gold, rain turns to sparkles, close-up. S3 Milo shares light with friends under one umbrella.

CARRY-OVER: End scenes on Milo's pose; start next from that frame. Keep seed, ref, palette, piano, rain same. If it drifts, change only the action — never the locks.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"Wrote {path}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
