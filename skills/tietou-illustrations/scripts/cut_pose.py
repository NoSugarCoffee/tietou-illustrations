# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Cut a generated pose of Tietou to her outline, for sketch.py to place on a diagram.

    uv run cut_pose.py <generated.png> ../assets/cutouts/<pose>.png

The pose is generated with the avatar template of references/prompt-template.md: her alone on
white paper, no props, no ground line.
"""
import sys

from PIL import Image, ImageChops

# A diagram shows her about 110 units tall; three times that stays sharp on a high-density screen.
HEIGHT = 360

source, target = sys.argv[1], sys.argv[2]
image = Image.open(source).convert("RGB")
# Generated paper is off-white (about 253). Lift it to pure white, or a faint box shows on the sheet.
image = image.point(lambda value: 255 if value >= 246 else value)
drawn = ImageChops.difference(image, Image.new("RGB", image.size, (255, 255, 255))).getbbox()
if drawn is None:
    sys.exit(f"{source} is blank: nothing differs from white paper")
left, top, right, bottom = drawn
cut = image.crop((max(left - 4, 0), max(top - 4, 0), min(right + 4, image.width), min(bottom + 4, image.height)))
cut = cut.resize((round(cut.width * HEIGHT / cut.height), HEIGHT), Image.LANCZOS)
cut.save(target, optimize=True)
