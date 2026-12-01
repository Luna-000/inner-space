"""Fill dense scribble gaps so the room cannot show through the body."""
from PIL import Image

ART = r"C:\Users\xxxun\inner-space\art"
OUT = r"C:\Users\xxxun\inner-space\scripts"
NAMES = [
    "kuro-stand", "kuro-look", "kuro-notice", "kuro-walk",
    "kuro-sit", "kuro-sing", "kuro-spin", "kuro-sleep",
]


def fill_mouths(im, reach=8):
    """Paint black pixels trapped inside a gray eye or mouth."""
    px = im.load()
    w, h = im.size
    n = 0
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 250 or r > 45:
                continue
            hits = 0
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                for dist in range(1, reach + 1):
                    nx, ny = x + dx * dist, y + dy * dist
                    if not (0 <= nx < w and 0 <= ny < h):
                        break
                    pr, pg, pb, pa = px[nx, ny]
                    if pa > 200 and pr > 140 and abs(pr - pg) < 18 and abs(pr - 168) < 30:
                        hits += 1
                        break
            if hits == 4:
                px[x, y] = (168, 168, 176, 255)
                n += 1
    return n


def fill_dense(im, radius=4, need=0.42):
    im = im.convert("RGBA")
    w, h = im.size
    src = im.load()
    opaque = [[src[x, y][3] > 200 for x in range(w)] for y in range(h)]
    span = radius * 2 + 1
    area = span * span
    hits = []
    for y in range(h):
        for x in range(w):
            if opaque[y][x]:
                continue
            count = 0
            dark = None
            for ny in range(max(0, y - radius), min(h, y + radius + 1)):
                row = opaque[ny]
                for nx in range(max(0, x - radius), min(w, x + radius + 1)):
                    if row[nx]:
                        count += 1
                        r, g, b, a = src[nx, ny]
                        if dark is None and r < 70 and g < 70 and b < 80:
                            dark = (r, g, b, 255)
            if count / area >= need:
                hits.append((x, y, dark or (18, 18, 20, 255)))
    for x, y, color in hits:
        src[x, y] = color
    return im, len(hits)


def main():
    for name in NAMES:
        im = Image.open(ART + "\\" + name + ".png")
        out, n = fill_dense(im)
        mouths = fill_mouths(out)
        out.save(ART + "\\" + name + ".png")
        base = Image.new("RGBA", out.size, (255, 40, 180, 255))
        base.alpha_composite(out)
        base.convert("RGB").save(OUT + "\\thick-" + name + ".png")
        print(name, "gaps", n, "mouth", mouths)


if __name__ == "__main__":
    main()
