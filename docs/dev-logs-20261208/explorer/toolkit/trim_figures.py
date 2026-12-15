"""Trim the white border of every figure PNG that a page embeds."""
import pathlib

from PIL import Image, ImageChops

count = 0
for path in sorted(pathlib.Path(".").glob("calculus-*/attempt/*figure*.png")):
    image = Image.open(path).convert("RGB")
    background = Image.new("RGB", image.size, (255, 255, 255))
    difference = ImageChops.difference(image, background).convert("L").point(lambda v: 255 if v > 6 else 0)
    box = difference.getbbox()
    if not box:
        continue
    left, top, right, bottom = box
    pad = 8
    box = (max(0, left - pad), max(0, top - pad),
           min(image.width, right + pad), min(image.height, bottom + pad))
    trimmed = image.crop(box)
    if trimmed.size != image.size:
        trimmed.save(path)
        count += 1
print("trimmed", count)
