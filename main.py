import os

ENTRY = """MILO LANTERN HANDOFF: each scene grows from the closing shot of the scene before it, so cat, light, rain never drift.

FORMULA (one fixed order): [MILO] ginger tomcat, sturdy build, copper eyes, pale chest, crimson neckerchief, rain-matted coat; [LANTERN] ribbed paper lamp, honeyed glow, held low; [RAIN] night street, silver rain, puddle reflections; [BEAT] one action only.

BEATS: street, Milo spots the lamp; puddle, lamp-light across his face; alley, rain hardens, neckerchief whips; bridge, lamp sways, glow spreads; door, Milo offers the light; glow, lamp lifts, rain eases, cat settles beneath it.

SOUND (never changes): soft rain, thunder every 20 s, lamp drone in C, one music-box theme, wordless throughout.

KIT: Kling 2.1 frame-to-clip, 1280x720, seed 11, 24 fps, CFG 6, 5s a scene, closing shot seeds the next; DaVinci: cool teal shade, honeyed lift, gentle push-in, 35mm feel. CUT any shot where neckerchief, eyes or glow slip; rebuild from the last clean shot."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
