"""Touch reactions from the full standing sprite, so the crown stays in frame."""
from PIL import Image

src = Image.open("art/kuro-stand.png").convert("RGBA")
W, H = src.size
base_px = src.load()

LEFT = (118, 42, 148, 66)
RIGHT = (152, 42, 182, 66)
MOUTH = (130, 66, 168, 82)


def luma(p):
    return (p[0] + p[1] + p[2]) / 3


def dark_near(px, x, y):
    for dist in range(2, 18):
        for ox, oy in ((0, -dist), (0, dist), (-dist, 0), (dist, 0), (-dist, -dist), (dist, -dist)):
            nx, ny = x + ox, y + oy
            if 0 <= nx < W and 0 <= ny < H:
                p = px[nx, ny]
                if p[3] > 200 and luma(p) < 28:
                    return p
    return (12, 12, 14, 255)


def erase(px, box):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            p = px[x, y]
            if p[3] > 40 and luma(p) > 48:
                px[x, y] = dark_near(px, x, y)


def fill_ellipse(px, cx, cy, rx, ry, color):
    cr, cg, cb, ca = color
    for y in range(int(cy - ry - 2), int(cy + ry + 3)):
        for x in range(int(cx - rx - 2), int(cx + rx + 3)):
            if not (0 <= x < W and 0 <= y < H) or px[x, y][3] < 20:
                continue
            dx = (x - cx) / rx
            dy = (y - cy) / ry
            d = dx * dx + dy * dy
            if d > 1:
                continue
            if d > 0.7:
                t = (1 - d) / 0.3
                bg = px[x, y]
                px[x, y] = (
                    int(bg[0] * (1 - t) + cr * t),
                    int(bg[1] * (1 - t) + cg * t),
                    int(bg[2] * (1 - t) + cb * t),
                    255,
                )
            else:
                px[x, y] = (cr, cg, cb, ca)


def dab(px, x, y, color, r=1.1):
    x, y = int(round(x)), int(round(y))
    cr, cg, cb, ca = color
    rr = int(r) + 1
    for oy in range(-rr, rr + 1):
        for ox in range(-rr, rr + 1):
            if ox * ox + oy * oy > r * r:
                continue
            nx, ny = x + ox, y + oy
            if 0 <= nx < W and 0 <= ny < H and px[nx, ny][3] > 0:
                px[nx, ny] = (cr, cg, cb, ca)


def dab_free(px, x, y, color, r=1.4):
    x, y = int(round(x)), int(round(y))
    cr, cg, cb, ca = color
    rr = int(r) + 1
    for oy in range(-rr, rr + 1):
        for ox in range(-rr, rr + 1):
            if ox * ox + oy * oy > r * r:
                continue
            nx, ny = x + ox, y + oy
            if 0 <= nx < W and 0 <= ny < H:
                px[nx, ny] = (cr, cg, cb, ca)


def stroke(px, points, color, r=1.35, free=False):
    put = dab_free if free else dab
    for i in range(len(points) - 1):
        x0, y0 = points[i]
        x1, y1 = points[i + 1]
        steps = int(max(abs(x1 - x0), abs(y1 - y0), 1) * 2)
        for s in range(steps + 1):
            t = s / steps
            put(px, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, color, r)


def arc(cx, cy, rx, ry, a0, a1, n=16):
    import math
    pts = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        pts.append((cx + math.cos(a) * rx, cy + math.sin(a) * ry))
    return pts


def fresh():
    im = src.copy()
    px = im.load()
    erase(px, LEFT)
    erase(px, RIGHT)
    erase(px, MOUTH)
    return im, px


INK = (168, 168, 176, 255)
BLUSH = (186, 142, 156, 255)
MARK = (236, 236, 240, 255)

EYE = (176, 176, 184, 255)
HOLE = (16, 16, 18, 255)

def eyes(px, rx=7.4, ry=6.6, dy=0):
    fill_ellipse(px, 131.5, 53 + dy, rx, ry, EYE)
    fill_ellipse(px, 165.5, 53 + dy, rx, ry, EYE)


def flat_mouth(px, cy=74):
    stroke(px, [(140, cy), (148, cy + 2), (156, cy)], INK, 1.35)


def open_box(px, cx=148, cy=76, hw=6, hh=4):
    for y in range(cy - hh - 1, cy + hh + 2):
        for x in range(cx - hw - 1, cx + hw + 2):
            if not (0 <= x < W and 0 <= y < H) or px[x, y][3] < 20:
                continue
            inside = abs(x - cx) <= hw - 2 and abs(y - cy) <= hh - 2
            edge = abs(x - cx) <= hw and abs(y - cy) <= hh
            if inside:
                px[x, y] = HOLE
            elif edge:
                px[x, y] = EYE


def open_dot(px, cx=148, cy=75):
    fill_ellipse(px, cx, cy, 3.2, 3.2, EYE)
    fill_ellipse(px, cx, cy, 1.5, 1.5, HOLE)


# surprise: round eyes and the stamp's open square mouth
im, px = fresh()
eyes(px, 8.6, 7.6)
open_box(px, 148, 76, 6, 4)
im.save("art/kuro-surprise.png")

# question: normal eyes, a small round open mouth, and the ?
im, px = fresh()
eyes(px, 7.2, 6.4, -2)
open_dot(px)
stroke(px, [
    (222, 40), (218, 28), (208, 20), (198, 26), (196, 36), (204, 44), (210, 46), (210, 56)
], MARK, 1.8, free=True)
dab_free(px, 210, 64, MARK, 2.0)
im.save("art/kuro-question.png")

# shy: the worried stamp, open mouth, no blush and no smile
im, px = fresh()
eyes(px, 7.6, 6.8)
open_box(px, 148, 76, 7, 3)
im.save("art/kuro-shy.png")

# happy: the singing stamp, wide eyes and an open mouth, no smile
im, px = fresh()
eyes(px, 8.2, 7.2)
open_box(px, 148, 75, 5, 5)
im.save("art/kuro-happy.png")

# pet: the resting stamp, flat mouth, eyes left as drawn
src.save("art/kuro-pet.png")

print("wrote five poses", W, H)
