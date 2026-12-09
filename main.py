import os

ENTRY = """MILO LANTERN HANDOFF: each scene grows from the last frame of the one before it, so cat, light, rain never drift.

FORMULA (same order, every scene): [MILO] stocky orange tabby, round face, amber eyes, cream belly, red scarf, wet fur clumped; [LANTERN] paper lantern, warm amber glow, ribbed, carried low; [RAIN] night street, silver rain, puddle reflections; [BEAT] one action only.

BEATS: 1 street, Milo finds the lantern; 2 puddle, glow lights his face; 3 alley, rain thickens, scarf flutters; 4 bridge, lantern swings, glow widens; 5 door, Milo offers the light; 6 glow, lantern rises, rain softens, cat sits under it.

SOUND (never changes): soft rain, thunder every 20 s, lantern hum in C major, one music-box motif, no dialogue.

TOOLS: Kling 2.1 image-to-video, 24 fps, 1280x720, seed 7, CFG 7, 5 s a scene, last frame seeds the next; DaVinci: teal shadows, warm highlights, slow dolly-in, 35mm look. REJECT any frame where scarf, eyes or glow change; redo it from the last good frame."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
