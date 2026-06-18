"""Generate the app icon for The Workspace — a warm terracotta monogram."""
from PIL import Image, ImageDraw, ImageFont

S = 1024
TOP = (180, 80, 42)      # terracotta #b4502a-ish, slightly deeper at edges
BOT = (150, 58, 28)      # deeper rust for subtle gradient
CREAM = (250, 248, 243)  # #faf8f3

img = Image.new("RGB", (S, S), TOP)
px = img.load()
# vertical gradient
for y in range(S):
    t = y / (S - 1)
    r = round(TOP[0] + (BOT[0] - TOP[0]) * t)
    g = round(TOP[1] + (BOT[1] - TOP[1]) * t)
    b = round(TOP[2] + (BOT[2] - TOP[2]) * t)
    for x in range(S):
        px[x, y] = (r, g, b)

draw = ImageDraw.Draw(img)

# subtle inset frame
inset = 70
draw.rounded_rectangle(
    [inset, inset, S - inset, S - inset],
    radius=64, outline=(250, 248, 243, 255), width=6,
)

# centered bold monogram "W"
font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 560)
text = "W"
bbox = draw.textbbox((0, 0), text, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
tx = (S - tw) / 2 - bbox[0]
ty = (S - th) / 2 - bbox[1] - 18  # optical nudge up
draw.text((tx, ty), text, font=font, fill=CREAM)

# small accent dot under the W (brand mark)
cx, cy, rr = S // 2, int(S * 0.80), 16
draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=CREAM)

img.save("C:/Users/Avery Mageors/the-workspace-site/icon.png", "PNG")
print("wrote icon.png", img.size)
