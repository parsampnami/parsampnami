"""Oblique, parallel projection. One date per tile, linear elevation."""
import io
import math
from PIL import Image, ImageDraw, ImageFilter

COLUMNS = 24
ROWS = 15
SCALE = 3
WIDTH = 1024
BASE = (6, 9, 15)


def shade(rgb, factor):
    return tuple(min(255, round(v * factor)) for v in rgb)


def render(values):
    if len(values) != ROWS * COLUMNS or any(type(n) is not int or n < 0 for n in values):
        raise ValueError("Expected 360 non-negative daily counts")
    # Keep a constant scale within a snapshot. Increase headroom for large peaks.
    step = min(4.4, 120 / max(1, max(values)))
    headroom = max(12, math.ceil(max(
        count * step - (24 - i % COLUMNS) * 4.25 - (i // COLUMNS) * 6.9
        for i, count in enumerate(values))) + 7)
    height = headroom + 222
    image = Image.new("RGB", (WIDTH * SCALE, height * SCALE), BASE)
    draw = ImageDraw.Draw(image)

    def xy(col, row, z=0):
        return (round((23 + col * 30 + row * 17) * SCALE),
                round((headroom + (24 - col) * 4.25 + row * 6.9 - z) * SCALE))

    def polygon(points, color, outline=None):
        draw.polygon(points, fill=color, outline=outline, width=1)

    def line(points, color, width=1):
        draw.line(points, fill=color, width=width)

    # Receding graphite floor with a perspective-independent drafting grid.
    for r in range(-4, ROWS + 5):
        line([xy(-5, r), xy(30, r)], (16, 29, 46), 2)
    for c in range(-5, COLUMNS + 6):
        line([xy(c, -5), xy(c, 21)], (15, 29, 49), 2)

    cells = sorted(range(len(values)), key=lambda n: xy(n % COLUMNS, n // COLUMNS)[1])
    lights = Image.new("RGB", image.size)
    glow = ImageDraw.Draw(lights)
    for index in cells:
        col, row = index % COLUMNS, index // COLUMNS
        count = values[index]
        z = count * step
        tile = [(col + i, row + j) for i, j in
                ((.08, .08), (.92, .08), (.92, .92), (.08, .92))]
        top = [xy(i, j, z) for i, j in tile]
        foot = [xy(i, j) for i, j in tile]
        if not count:
            polygon(top, (12, 21, 33), (36, 54, 80))
            line([top[0], top[3], top[2]], (30, 48, 69), 2)
            continue
        polygon([foot[0], foot[3], xy(col + .9, row + 1.4),
                 xy(col + 1.45, row + 1.15), foot[2]], (2, 5, 11))
        glass = count >= 6
        if glass:
            roof = (10, 118, 250)
            left, right = (2, 19, 62), (0, 68, 153)
            edge = (69, 202, 255)
        else:
            roof = (50, 67, 94)
            left, right = (8, 15, 25), (22, 35, 54)
            edge = (107, 138, 175)
        for side, color in [(3, left), (2, right)]:
            p, q = top[side], top[(side + 1) % 4]
            for k in range(13):
                def at(f):
                    return (round(p[0] + f * (q[0] - p[0])), round(p[1] + f * (q[1] - p[1])))
                a, b = at(k / 13), at((k + 1) / 13)
                light = .61 + .55 * k / 12 + .19 * math.cos(k * .68)
                polygon([a, b, (b[0], b[1] + round(z * SCALE)),
                         (a[0], a[1] + round(z * SCALE))], shade(color, light))
            line([top[side], foot[side]], shade(edge, .7), 2)
        polygon(top, shade(roof, .79 + .17 * math.sin(index)), edge)
        line([top[3], top[2], top[1]], (177, 235, 255) if glass else edge, 2)
        if glass:
            glow.polygon(top, (0, 107, 255))
            glow.line([top[3], foot[3]], (0, 101, 247), width=5)
            glow.ellipse((foot[3][0]-16, foot[3][1]-6, foot[3][0]+16, foot[3][1]+6), (0, 148, 255))
            line([top[3], foot[3]], (37, 183, 255), 3)
            for level in range(1, count):
                line([xy(*tile[i], level * step) for i in (0, 3, 2)], (4, 117, 205))
    from PIL import ImageChops
    for radius, amount in [(9, .55), (48, .85)]:
        halo = lights.filter(ImageFilter.GaussianBlur(radius)).point(lambda n: int(n * amount))
        image = ImageChops.add(image, halo)
    image = image.resize((WIDTH * 2, height * 2), Image.Resampling.LANCZOS)
    output = io.BytesIO()
    image.save(output, "PNG", optimize=True)
    return output.getvalue()
