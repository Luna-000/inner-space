"""Seal see-through gaps. Preview only."""
from PIL import Image, ImageFilter
from collections import deque

ART = r"C:\Users\xxxun\inner-space\art"
OUT = r"C:\Users\xxxun\inner-space\scripts"
NAMES = [
    "kuro-stand",
    "kuro-look",
    "kuro-notice",
    "kuro-walk",
    "kuro-sit",
    "kuro-sing",
    "kuro-spin",
    "kuro-sleep",
]
WHITE = (248, 248, 250, 255)
GRAY = (168, 168, 176, 255)


def interior_components(im, alpha_cut=40):
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    exterior = bytearray(w * h)

    def idx(x, y):
        return y * w + x

    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if px[x, y][3] < alpha_cut and not seen[idx(x, y)]:
                seen[idx(x, y)] = 1
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if px[x, y][3] < alpha_cut and not seen[idx(x, y)]:
                seen[idx(x, y)] = 1
                q.append((x, y))
    while q:
        x, y = q.popleft()
        exterior[idx(x, y)] = 1
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < w and 0 <= ny < h and not seen[idx(nx, ny)] and px[nx, ny][3] < alpha_cut:
                seen[idx(nx, ny)] = 1
                q.append((nx, ny))
    found = []
    seen2 = bytearray(w * h)
    for y in range(h):
        for x in range(w):
            i = idx(x, y)
            if px[x, y][3] >= alpha_cut or exterior[i] or seen2[i]:
                continue
            q = deque([(x, y)])
            seen2[i] = 1
            cells = []
            while q:
                cx, cy = q.popleft()
                cells.append((cx, cy))
                for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                    if 0 <= nx < w and 0 <= ny < h and not seen2[idx(nx, ny)] and px[nx, ny][3] < alpha_cut and not exterior[idx(nx, ny)]:
                        seen2[idx(nx, ny)] = 1
                        q.append((nx, ny))
            found.append(cells)
    return found


def nearest(px, w, h, x, y):
    for dist in range(1, 28):
        for ny in range(max(0, y - dist), min(h, y + dist + 1)):
            for nx in range(max(0, x - dist), min(w, x + dist + 1)):
                if px[nx, ny][3] > 80:
                    return px[nx, ny]
    return (16, 16, 18, 255)


def seal(im, radius):
    im = im.copy()
    w, h = im.size
    px = im.load()
    # Large enclosed holes are the paper. Keep the face holes gray.
    for cells in interior_components(im):
        if len(cells) > 700:
            for x, y in cells:
                px[x, y] = WHITE
        elif 40 < len(cells) < 700:
            ys = [y for _, y in cells]
            if sum(ys) / len(ys) < h * 0.62:
                for x, y in cells:
                    px[x, y] = GRAY
    size = radius * 2 + 1
    mask = im.getchannel("A").point(lambda a: 255 if a > 40 else 0)
    closed = mask.filter(ImageFilter.MaxFilter(size)).filter(ImageFilter.MinFilter(size))
    closed_px = closed.load()
    pending = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] < 40 and closed_px[x, y] > 128:
                pending.append((x, y))
    for x, y in pending:
        color = nearest(px, w, h, x, y)
        px[x, y] = (color[0], color[1], color[2], 255)
        # Treat the new ink as opaque for the gap pass below.
    extra = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] > 40:
                continue
            sides = 0
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nx, ny = x + dx, y + dy
                hit = False
                for _ in range(3):
                    if not (0 <= nx < w and 0 <= ny < h):
                        break
                    if px[nx, ny][3] > 40:
                        hit = True
                        break
                    nx += dx
                    ny += dy
                if hit:
                    sides += 1
            if sides >= 3:
                extra.append((x, y))
    for x, y in extra:
        color = nearest(px, w, h, x, y)
        px[x, y] = (color[0], color[1], color[2], 255)
    return im, len(pending) + len(extra)


def preview(im, name):
    base = Image.new("RGBA", im.size, (255, 40, 180, 255))
    base.alpha_composite(im)
    base.convert("RGB").save(OUT + "\\seal-" + name + ".png")


def main():
    for name in NAMES:
        im = Image.open(ART + "\\" + name + ".png").convert("RGBA")
        out, n = seal(im, 4)
        out.save(ART + "\\" + name + ".png")
        preview(out, name)
        print(name, "closed gaps", n)


if __name__ == "__main__":
    main()
