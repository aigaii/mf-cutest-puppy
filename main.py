"""Draw the Cutest Puppy — a program that draws one cute puppy image with code.

A front-facing cartoon puppy: big golden head, floppy ears, oversized glossy
eyes, a pink tongue out, blush cheeks, and a red collar with a gold tag.
The face is kept huge in frame so the charm reads at thumbnail size.
Pure Python standard library only (math, os, struct, zlib); no network, no
extra files. Writes a single 800x800 PNG to /output/entry.png.
"""

import math
import os
import struct
import zlib

WIDTH = 800
HEIGHT = 800
OUT_PATH = "/output/entry.png"

# Palette (R, G, B).
BG = (253, 235, 215)
DOT = (247, 220, 192)
HEART = (246, 184, 193)
FUR = (233, 184, 114)
FUR_LIGHT = (242, 206, 154)
EAR_DARK = (122, 74, 33)
EAR_INNER = (160, 107, 53)
MUZZLE = (255, 246, 232)
DARK = (43, 26, 18)
NOSE = (58, 42, 32)
PINK = (242, 140, 160)
PINK_DARK = (217, 106, 130)
BLUSH = (245, 168, 184)
RED = (217, 79, 61)
GOLD = (232, 185, 60)
GOLD_DARK = (138, 109, 31)
TOE = (185, 138, 78)
WHITE = (255, 255, 255)


def _chunk(kind, data):
    """One PNG chunk (length, type, data, CRC)."""
    body = kind + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)


def write_png(path, width, height, buf):
    """Encode an RGB bytearray as a PNG file."""
    raw = b"".join(b"\x00" + bytes(buf[y * width * 3:(y + 1) * width * 3]) for y in range(height))
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    png += _chunk(b"IDAT", zlib.compress(raw, 9))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def draw_shape(buf, bbox, color, inside, alpha=1.0):
    """Fill a shape into the buffer, 2x2 supersampled for smooth edges."""
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0)
    y0 = max(0, y0)
    x1 = min(WIDTH, x1)
    y1 = min(HEIGHT, y1)
    for y in range(y0, y1):
        row = y * WIDTH
        for x in range(x0, x1):
            cov = 0.0
            for dx in (0.25, 0.75):
                for dy in (0.25, 0.75):
                    if inside(x + dx, y + dy):
                        cov += 0.25
            if cov:
                a = cov * alpha
                i = (row + x) * 3
                buf[i] = int(color[0] * a + buf[i] * (1 - a) + 0.5)
                buf[i + 1] = int(color[1] * a + buf[i + 1] * (1 - a) + 0.5)
                buf[i + 2] = int(color[2] * a + buf[i + 2] * (1 - a) + 0.5)


def ellipse(cx, cy, rx, ry, rot=0.0):
    """Inside-test for an ellipse, optionally rotated (radians)."""
    c = math.cos(rot)
    s = math.sin(rot)

    def inside(x, y):
        dx = x - cx
        dy = y - cy
        u = dx * c + dy * s
        v = -dx * s + dy * c
        return (u / rx) ** 2 + (v / ry) ** 2 <= 1.0

    return inside


def circle(cx, cy, r):
    """Inside-test for a circle."""

    def inside(x, y):
        return (x - cx) ** 2 + (y - cy) ** 2 <= r * r

    return inside


def rounded_rect(x0, y0, x1, y1, r):
    """Inside-test for a rectangle with rounded corners."""

    def inside(x, y):
        cx = min(max(x, x0 + r), x1 - r)
        cy = min(max(y, y0 + r), y1 - r)
        return (x - cx) ** 2 + (y - cy) ** 2 <= r * r

    return inside


def heart(cx, cy, s):
    """Implicit heart, point down: (x^2+y^2-1)^3 - x^2 y^3 <= 0."""

    def inside(x, y):
        u = (x - cx) / s
        v = -(y - cy) / s
        return (u * u + v * v - 1) ** 3 - u * u * v * v * v <= 0

    return inside


def thick_line(x0, y0, x1, y1, w):
    """Round-capped line segment of width w."""

    def inside(x, y):
        vx = x1 - x0
        vy = y1 - y0
        length2 = vx * vx + vy * vy
        t = 0.0 if length2 == 0 else max(0.0, min(1.0, ((x - x0) * vx + (y - y0) * vy) / length2))
        px = x0 + t * vx
        py = y0 + t * vy
        return (x - px) ** 2 + (y - py) ** 2 <= (w / 2) ** 2

    return inside


def arc_band(cx, cy, r, w, a0, a1):
    """Band of an arc: radius r +/- w/2, angles a0..a1 (radians, y down)."""

    def inside(x, y):
        dx = x - cx
        dy = y - cy
        if abs(math.hypot(dx, dy) - r) > w / 2:
            return False
        return a0 <= math.atan2(dy, dx) <= a1

    return inside


def ellipse_band(cx, cy, rx, ry, lo, hi, y_min):
    """Band hugging an ellipse edge, only below y_min."""

    def inside(x, y):
        if y < y_min:
            return False
        t = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        return lo * lo <= t <= hi * hi

    return inside


def draw_puppy():
    """Paint the puppy into an RGB buffer and return it."""
    buf = bytearray(BG * WIDTH * HEIGHT)

    # Background polka dots and little hearts.
    for (cx, cy) in [(100, 100), (300, 80), (520, 105), (700, 90), (80, 320), (720, 310), (120, 650), (690, 660), (255, 150), (560, 140)]:
        draw_shape(buf, (cx - 18, cy - 18, cx + 18, cy + 18), DOT, circle(cx, cy, 16))
    for (cx, cy, s) in [(110, 185, 22), (692, 185, 22), (92, 560, 18), (708, 560, 18)]:
        draw_shape(buf, (cx - s - 4, cy - s - 4, cx + s + 4, cy + s + 4), HEART, heart(cx, cy, s))

    # Front paws at the bottom, just under the head.
    for (cx, cy) in [(300, 705), (500, 705)]:
        draw_shape(buf, (cx - 92, cy - 46, cx + 92, cy + 46), FUR, ellipse(cx, cy, 88, 42))
        draw_shape(buf, (cx - 45, cy - 28, cx - 5, cy + 30), TOE, thick_line(cx - 25, cy - 22, cx - 25, cy + 26, 4))
        draw_shape(buf, (cx + 5, cy - 28, cx + 45, cy + 30), TOE, thick_line(cx + 25, cy - 22, cx + 25, cy + 26, 4))

    # Floppy ears behind the head, with lighter inner ears.
    draw_shape(buf, (90, 190, 320, 510), EAR_DARK, ellipse(205, 350, 88, 165, rot=0.5))
    draw_shape(buf, (480, 190, 710, 510), EAR_DARK, ellipse(595, 350, 88, 165, rot=-0.5))
    draw_shape(buf, (150, 240, 280, 490), EAR_INNER, ellipse(215, 365, 52, 115, rot=0.5))
    draw_shape(buf, (520, 240, 650, 490), EAR_INNER, ellipse(585, 365, 52, 115, rot=-0.5))

    # Big round head and lighter forehead patch.
    draw_shape(buf, (130, 175, 670, 665), FUR, ellipse(400, 420, 265, 240))
    draw_shape(buf, (245, 205, 555, 385), FUR_LIGHT, ellipse(400, 295, 150, 85))

    # Cream muzzle.
    draw_shape(buf, (225, 400, 575, 620), MUZZLE, ellipse(400, 510, 170, 105))

    # Red collar hugging the bottom of the head, gold tag.
    draw_shape(buf, (130, 575, 670, 680), RED, ellipse_band(400, 420, 265, 240, 0.98, 1.07, 580))
    draw_shape(buf, (378, 630, 422, 674), GOLD, circle(400, 652, 20))
    draw_shape(buf, (394, 634, 406, 646), GOLD_DARK, circle(400, 640, 4))

    # Oversized glossy eyes.
    for (cx, cy) in [(300, 400), (500, 400)]:
        draw_shape(buf, (cx - 46, cy - 46, cx + 46, cy + 46), DARK, circle(cx, cy, 42))
        draw_shape(buf, (cx - 26, cy - 28, cx + 2, cy), WHITE, circle(cx - 13, cy - 15, 13))
        draw_shape(buf, (cx + 2, cy + 2, cx + 22, cy + 22), WHITE, circle(cx + 12, cy + 12, 5))

    # Nose with a shine spot.
    draw_shape(buf, (360, 444, 440, 500), NOSE, ellipse(400, 472, 38, 26))
    draw_shape(buf, (376, 455, 400, 473), WHITE, ellipse(388, 463, 10, 6), alpha=0.8)

    # Tongue sticking out, with a centre groove.
    draw_shape(buf, (372, 542, 428, 628), PINK, rounded_rect(375, 545, 425, 625, 25))
    draw_shape(buf, (396, 552, 404, 614), PINK_DARK, thick_line(400, 555, 400, 610, 4))

    # Smile: philtrum line down from the nose, then one wide arc.
    draw_shape(buf, (394, 492, 406, 542), NOSE, thick_line(400, 498, 400, 538, 6))
    draw_shape(buf, (320, 478, 480, 545), NOSE, arc_band(400, 465, 75, 7, math.radians(15), math.radians(165)))

    # Blush cheeks.
    draw_shape(buf, (183, 472, 287, 538), BLUSH, ellipse(235, 505, 48, 30), alpha=0.55)
    draw_shape(buf, (513, 472, 617, 538), BLUSH, ellipse(565, 505, 48, 30), alpha=0.55)

    return buf


def main():
    """Draw the puppy and write /output/entry.png."""
    buf = draw_puppy()
    os.makedirs("/output", exist_ok=True)
    write_png(OUT_PATH, WIDTH, HEIGHT, buf)
    size = os.path.getsize(OUT_PATH)
    assert size <= 1048576, f"entry.png too big: {size} bytes"
    print(f"wrote {OUT_PATH} ({WIDTH}x{HEIGHT}, {size} bytes)")


if __name__ == "__main__":
    main()
