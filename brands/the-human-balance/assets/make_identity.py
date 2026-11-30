"""Identity pieces from the mark, drawn with the same outlines tools/mark_sheet.py checks.

    uv run python brands/the-human-balance/assets/make_identity.py

avatar-800.png        white mark on teal, for profile pictures (YouTube shows it as a circle)
avatar-800-light.png  full-colour mark on white
watermark-300.png     white mark on a transparent ground, for the video corner
watermark-300-disc.png  the avatar as a disc: docs/youtube-channel-art.md found a disc reads on every kind of
                      footage, dimmed too, where a pale silhouette nearly disappears on pale footage
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "lib" / "blender"))
import svg  # noqa: E402
from mark_sheet import draw  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

TEAL, WHITE = (14, 124, 123, 255), (255, 255, 255, 255)


def mark(name, size):
    parts, box, _ = svg.read(str(HERE / name))
    return draw(parts, box, size)


def on_ground(name, size, ground, scale):
    """The mark at `scale` of the canvas, centred on a flat ground."""
    im = Image.new("RGBA", (size, size), ground)
    m = mark(name, round(size * scale))
    im.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
    return im


def disc(size, ground, name, scale):
    ss = 4
    big = Image.new("L", (size * ss, size * ss), 0)
    ImageDraw.Draw(big).ellipse([0, 0, size * ss - 1, size * ss - 1], fill=255)
    im = on_ground(name, size, ground, scale)
    im.putalpha(big.resize((size, size), Image.LANCZOS))
    return im


if __name__ == "__main__":
    # The mark's outline stays inside a 226 px radius of its 512 box, so at 0.82 it clears a circle crop.
    on_ground("mark-white.svg", 800, TEAL, 0.82).convert("RGB").save(HERE / "avatar-800.png")
    on_ground("mark.svg", 800, WHITE, 0.82).convert("RGB").save(HERE / "avatar-800-light.png")
    mark("mark-white.svg", 300).save(HERE / "watermark-300.png")
    disc(300, TEAL, "mark-white.svg", 0.82).save(HERE / "watermark-300-disc.png")
    for f in ("avatar-800.png", "avatar-800-light.png", "watermark-300.png", "watermark-300-disc.png"):
        im = Image.open(HERE / f)
        print(f, im.size, im.mode, (HERE / f).stat().st_size // 1024, "KB")
