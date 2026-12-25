#!/usr/bin/env python3
"""Proud cat, obvious crime scene. Wordless. Drawn with PIL."""
import math, os, random
from PIL import Image, ImageDraw

W = H = 1024
INK = (62, 44, 38)
random.seed(7)
img = Image.new("RGB", (W, H), (238, 244, 238))
d = ImageDraw.Draw(img, "RGBA")
# wall, window light, floor
d.rectangle([0, 690, W, H], fill=(214, 170, 125))
for y in range(730, H, 54):
    d.line([(0, y), (W, y - 16)], fill=(190, 142, 98), width=5)
d.rounded_rectangle([700, 70, 960, 380], 18, fill=(190, 225, 240), outline=INK, width=9)
d.line([(830, 70), (830, 380)], fill=INK, width=8)
d.line([(700, 225), (960, 225)], fill=INK, width=8)
d.ellipse([745, 105, 815, 175], fill=(255, 214, 90), outline=INK, width=5)
d.ellipse([90, 790, 940, 985], fill=(245, 226, 190), outline=INK, width=7)
d.ellipse([150, 820, 880, 955], outline=(220, 160, 110), width=8)
# a shelf the plant used to live on, with its empty saucer
d.rectangle([55, 430, 285, 462], fill=(150, 100, 65), outline=INK, width=7)
d.polygon([(95, 462), (135, 462), (95, 520)], fill=(150, 100, 65), outline=INK, width=5)
d.ellipse([150, 405, 275, 438], fill=(190, 95, 60), outline=INK, width=6)
d.ellipse([190, 398, 238, 420], fill=(120, 82, 55), outline=INK, width=4)
# books knocked sideways on the shelf
for x, c, tilt in [(62, (210, 90, 90), 0), (102, (90, 140, 200), 18)]:
    d.polygon([(x, 430), (x + 36, 430), (x + 36 + tilt, 320), (x + tilt, 320)], fill=c, outline=INK, width=6)

# THE CRIME SCENE: overturned pot, soil explosion, victim plant
# soil spill
d.ellipse([520, 800, 985, 945], fill=(105, 72, 48), outline=INK, width=7)
for _ in range(70):
    x, y = random.randint(500, 985), random.randint(760, 960)
    r = random.randint(6, 20)
    d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=random.choice([(120, 85, 55), (90, 60, 40), (140, 105, 70)]))
# pot on its side, mouth facing the viewer-left, cracked
d.polygon([(640, 700), (855, 745), (840, 905), (625, 865)], fill=(205, 105, 62), outline=INK, width=10)
d.ellipse([585, 685, 700, 885], fill=(225, 125, 75), outline=INK, width=10)
d.ellipse([612, 715, 675, 855], fill=(105, 72, 48), outline=INK, width=7)
d.line([(700, 760), (760, 800), (735, 845), (800, 875)], fill=INK, width=7, joint="curve")
d.line([(760, 800), (815, 790)], fill=INK, width=6)
# shards
for pts in [[(545, 905), (615, 880), (600, 935)], [(880, 925), (945, 900), (935, 950)], [(700, 935), (760, 920), (745, 965)]]:
    d.polygon(pts, fill=(225, 125, 75), outline=INK, width=6)
# the plant, sprawled dramatically, leaves everywhere
d.line([(640, 800), (520, 860)], fill=(70, 140, 80), width=14)
for cx, cy, a in [(520, 855, -30), (565, 825, 20), (600, 870, -60), (490, 895, 10), (655, 745, -80), (700, 720, -40)]:
    dx, dy = 62 * math.cos(math.radians(a)), 62 * math.sin(math.radians(a))
    d.polygon([(cx, cy), (cx + dx, cy + dy - 26), (cx + dx * 1.5, cy + dy), (cx + dx, cy + dy + 26)],
              fill=(95, 180, 105), outline=INK, width=5)
    d.line([(cx, cy), (cx + dx * 1.45, cy + dy)], fill=(60, 130, 75), width=5)
for cx, cy in [(455, 760), (905, 700), (960, 800), (420, 905)]:
    d.ellipse([cx - 34, cy - 16, cx + 34, cy + 16], fill=(95, 180, 105), outline=INK, width=5)
# muddy paw prints leading away from the pot, straight to the suspect
for cx, cy, s in [(560, 930, 20), (495, 895, 22), (440, 935, 24), (385, 900, 26)]:
    d.ellipse([cx - s, cy - s * 2 // 3, cx + s, cy + s * 2 // 3], fill=(105, 72, 48))
    for dx in (-s, -s // 3, s // 3, s):
        d.ellipse([cx + dx - 8, cy - s - 12, cx + dx + 8, cy - s + 6], fill=(105, 72, 48))

ORANGE, ORANGE_D, CREAM = (242, 150, 62), (214, 112, 40), (255, 238, 215)
# tail curled high and proud, striped, tip flicking
tail = [(300, 830), (175, 820), (130, 700), (165, 575), (245, 520)]
d.line(tail, fill=ORANGE, width=58, joint="curve")
d.line(tail, fill=INK, width=58, joint="curve")
d.line(tail, fill=ORANGE, width=44, joint="curve")
for cx, cy in [(150, 745), (150, 650), (195, 565)]:
    d.line([(cx - 24, cy + 14), (cx + 24, cy - 14)], fill=ORANGE_D, width=13)
d.ellipse([218, 488, 282, 552], fill=CREAM, outline=INK, width=7)
# sitting body, chest out like a statue of himself
d.ellipse([235, 520, 545, 905], fill=ORANGE, outline=INK, width=10)
d.ellipse([320, 620, 475, 875], fill=CREAM)
for i in range(4):
    d.arc([255, 580 + i * 62, 360, 660 + i * 62], 100, 215, fill=ORANGE_D, width=11)
    d.arc([430, 580 + i * 62, 535, 660 + i * 62], -35, 80, fill=ORANGE_D, width=11)
# front legs perfectly parallel, one paw resting ON a shard
for x in (315, 420):
    d.rounded_rectangle([x, 705, x + 66, 900], 30, fill=ORANGE, outline=INK, width=8)
    d.ellipse([x - 10, 858, x + 80, 912], fill=CREAM, outline=INK, width=7)
    for t in (16, 40, 64):
        d.line([(x + t, 876), (x + t, 898)], fill=INK, width=5)
d.polygon([(455, 905), (545, 885), (535, 935), (470, 940)], fill=(225, 125, 75), outline=INK, width=6)
# haunches
d.ellipse([225, 740, 375, 905], fill=ORANGE, outline=INK, width=8)
d.ellipse([415, 740, 560, 905], fill=ORANGE, outline=INK, width=8)
# ears: tall, unbothered triangles
for pts, inner in [([(268, 330), (300, 155), (395, 275)], [(298, 300), (312, 205), (360, 272)]),
                   ([(520, 330), (492, 155), (398, 275)], [(492, 300), (478, 205), (432, 272)])]:
    d.polygon(pts, fill=ORANGE, outline=INK, width=9)
    d.polygon(inner, fill=(250, 180, 175), outline=INK, width=5)
# head high, chin up
d.ellipse([245, 245, 550, 565], fill=ORANGE, outline=INK, width=10)
for i, x in enumerate((360, 398, 436)):
    d.line([(x, 258), (x, 305)], fill=ORANGE_D, width=11)
d.ellipse([320, 420, 480, 550], fill=CREAM)
# smug half-closed eyes looking down his nose at the viewer
for cx in (335, 462):
    d.ellipse([cx - 46, 345, cx + 46, 425], fill=(255, 255, 255), outline=INK, width=7)
    d.ellipse([cx - 20, 368, cx + 20, 425], fill=(70, 160, 90), outline=INK, width=4)
    d.ellipse([cx - 6, 378, cx + 6, 420], fill=INK)
    d.pieslice([cx - 48, 338, cx + 48, 428], 180, 360, fill=ORANGE)  # heavy smug lids
    d.arc([cx - 48, 338, cx + 48, 428], 180, 360, fill=INK, width=8)
    d.line([(cx - 46, 383), (cx + 46, 383)], fill=INK, width=8)
# one raised eyebrow of pure contempt
d.arc([285, 300, 390, 355], 200, 330, fill=INK, width=10)
# pink nose, tiny self-satisfied smile, whiskers, soil smudge on cheek
d.polygon([(378, 448), (422, 448), (400, 478)], fill=(240, 120, 140), outline=INK, width=6)
d.line([(400, 478), (400, 498)], fill=INK, width=6)
d.arc([352, 482, 402, 532], 15, 120, fill=INK, width=8)
d.arc([400, 482, 455, 532], 45, 160, fill=INK, width=8)
for dy, tilt in [(-18, -26), (2, -4), (22, 20)]:
    d.line([(330, 465 + dy), (205, 450 + dy + tilt)], fill=INK, width=5)
    d.line([(472, 465 + dy), (598, 450 + dy + tilt)], fill=INK, width=5)
for cx, cy, r in [(495, 455, 17), (520, 478, 12), (478, 482, 10)]:
    d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(105, 72, 48))
# a single leaf stuck to his head. He has noticed nothing.
d.polygon([(398, 238), (455, 190), (505, 225), (450, 262)], fill=(95, 180, 105), outline=INK, width=6)
d.line([(405, 235), (495, 222)], fill=(60, 130, 75), width=5)

out = "/output/entry.png"
try:
    os.makedirs("/output", exist_ok=True)
    img.save(out, optimize=True)
except OSError:
    out = "/tmp/entry.png"
    img.save(out, optimize=True)
print(out)
