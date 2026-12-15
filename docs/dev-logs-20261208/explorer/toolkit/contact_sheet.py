"""Build one contact sheet from the rendered page screenshots."""
import pathlib
import sys

from PIL import Image, ImageDraw

images = sorted(pathlib.Path(".shots").glob("calculus-*.png"))
if not images:
    sys.exit("no shots")
columns, thumb_width = 4, 470
peek = []
for path in images:
    image = Image.open(path).convert("RGB")
    ratio = thumb_width / image.width
    resized = image.resize((thumb_width, int(image.height * ratio)), Image.LANCZOS)
    resized = resized.crop((0, 0, thumb_width, min(resized.height, 700)))
    peek.append((path.stem, resized))
rows = (len(peek) + columns - 1) // columns
cell_height = max(item[1].height for item in peek) + 26
sheet = Image.new("RGB", (columns * thumb_width + 20, rows * cell_height + 20), "white")
draw = ImageDraw.Draw(sheet)
for index, (name, image) in enumerate(peek):
    column = index % columns
    row = index // columns
    x = 10 + column * thumb_width
    y = 10 + row * cell_height
    sheet.paste(image, (x, y + 18))
    draw.text((x + 4, y + 2), name.replace("calculus-", ""), fill="black")
sheet.save(".shots/contact_sheet.png")
print("sheet", sheet.size, len(peek))
