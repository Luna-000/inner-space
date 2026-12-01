"""Make every drawn pixel opaque, then close leftover pinholes."""
from PIL import Image, ImageFilter

ART = r"C:\Users\xxxun\inner-space\art"
OUT = r"C:\Users\xxxun\inner-space\scripts"
NAMES = [
    "kuro-stand", "kuro-look", "kuro-notice", "kuro-walk",
    "kuro-sit", "kuro-sing", "kuro-spin", "kuro-sleep",
]
GRAY = (168, 168, 176, 255)


def nearest(px, w, h, x, y):
    for dist in range(1, 20):
        for ny in range(max(0, y - dist), min(h, y + dist + 1)):
            for nx in range(max(0, x - dist), min(w, x + dist + 1)):
                if px[nx, ny][3] == 255:
                    return px[nx, ny]
    return (16, 16, 18, 255)


def solidify(im):
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0 or a == 255:
                continue
            near_gray = False
            for ny in range(max(0, y - 2), min(h, y + 3)):
                for nx in range(max(0, x - 2), min(w, x + 3)):
                    pr, pg, pb, pa = px[nx, ny]
                    if pa > 200 and abs(pr - 168) < 22 and abs(pg - 168) < 22:
                        near_gray = True
            if near_gray and a < 200:
                px[x, y] = GRAY
            else:
                px[x, y] = (r, g, b, 255)
    mask = im.getchannel("A").point(lambda a: 255 if a > 0 else 0)
    closed = mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
    closed_px = closed.load()
    n = 0
    todo = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] == 0 and closed_px[x, y] == 255:
                todo.append((x, y))
    for x, y in todo:
        px[x, y] = nearest(px, w, h, x, y)
        n += 1
    return im, n


def main():
    for name in NAMES:
        im = Image.open(ART + "\\" + name + ".png")
        out, n = solidify(im)
        out.save(ART + "\\" + name + ".png")
        base = Image.new("RGBA", out.size, (255, 40, 180, 255))
        base.alpha_composite(out)
        base.convert("RGB").save(OUT + "\\solid-" + name + ".png")
        print(name, n)


if __name__ == "__main__":
    main()
