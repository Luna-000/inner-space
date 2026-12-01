"""Walk cycle and touch reactions. The body stays one piece; arms and legs shift inside it."""
import os
from PIL import Image

W, H = 291, 354
HEAD = 104
SHADOW = 328
CX = 148
OUT_TOUCH = "art/touch"
OUT_WALK = "art/walk"
os.makedirs(OUT_TOUCH, exist_ok=True)
os.makedirs(OUT_WALK, exist_ok=True)


def sample(sp, x, y):
    ix, iy = int(round(x)), int(round(y))
    if ix < 0 or iy < 0 or ix >= W or iy >= H:
        return (0, 0, 0, 0)
    return sp[ix, iy]


def warp(src, disp):
    sp = src.load()
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    op = out.load()
    for y in range(H):
        for x in range(W):
            dx, dy = disp(x, y)
            op[x, y] = sample(sp, x - dx, y - dy)
    return out


def save(src, disp, path):
    warp(src, disp).save(path)


def zone(y):
    if y < HEAD or y >= SHADOW:
        return None
    return (y - HEAD) / float(SHADOW - HEAD)


def side_of(x):
    return max(-1.0, min(1.0, (x - CX) / 26.0))


def walk_disp(phase, rise):
    def disp(x, y):
        t = zone(y)
        if t is None:
            return 0.0, 0.0
        side = side_of(x)
        dx = dy = 0.0
        if t > 0.46:
            k = ((t - 0.46) / 0.54) ** 1.4
            dx += phase * side * 14 * k
            lead = phase * side
            if lead > 0:
                dy -= 14 * k * min(1.0, lead)
            else:
                dy += 2 * k
        if 0.02 < t < 0.42:
            k = (1 - (t - 0.02) / 0.40) ** 1.2
            edge = max(0.0, abs(side) - 0.2) / 0.8
            dx += -phase * side * 14 * k * (0.45 + edge)
            if -phase * side > 0:
                dy -= 10 * k * edge
        dy -= rise * (1 - t) * 0.35
        return dx, dy
    return disp


def limb(arms, legs, lift=0, lean=0, duck=0):
    """arms/legs: (left_dx, left_dy, right_dx, right_dy). lift raises the whole body except the shadow."""
    def disp(x, y):
        if y >= SHADOW:
            return 0.0, 0.0
        if y < HEAD:
            return 0.0, 0.0
        t = (y - HEAD) / float(SHADOW - HEAD)
        side = side_of(x)
        dx = lean * (1 - t)
        dy = -lift * (1 - t * 0.15)
        if duck:
            dy += duck * t
        if t > 0.46:
            k = ((t - 0.46) / 0.54) ** 1.15
            ldx, ldy, rdx, rdy = legs
            w = max(0.0, -side)
            wr = max(0.0, side)
            dx += (ldx * w + rdx * wr) * k
            dy += (ldy * w + rdy * wr) * k
        if t < 0.48:
            k = (1 - t / 0.48) ** 1.05
            edge = max(0.15, abs(side))
            ldx, ldy, rdx, rdy = arms
            if side < 0:
                dx += ldx * k * edge
                dy += ldy * k * edge
            else:
                dx += rdx * k * edge
                dy += rdy * k * edge
        return dx, dy
    return disp


stand = Image.open("art/kuro-stand.png").convert("RGBA")
faces = {
    name: Image.open(f"art/kuro-{name}.png").convert("RGBA")
    for name in ("surprise", "question", "shy", "happy", "pet")
}

for i, (phase, rise) in enumerate(((-1, 0), (-0.45, 2), (0.15, 3), (1, 0), (0.45, 2), (-0.15, 3))):
    save(stand, walk_disp(phase, rise), f"{OUT_WALK}/walk-{i}.png")

# Each tuple is arms (l dx,dy, r dx,dy), legs the same, then lift, lean, duck.
touch = {
    "surprise": [
        ((-8, -14, 8, -14), (-3, 0, 3, 0), 0, 0, 2),
        ((-12, -18, 12, -18), (2, 4, -2, 4), 0, 0, 10),
        ((-14, -22, 14, -22), (-8, -16, 8, -16), 20, 0, 0),
        ((-6, -8, 6, -8), (-6, 2, 4, 5), 0, 0, 6),
        ((-3, -4, 3, -3), (0, 0, 0, 0), 0, 0, 0),
    ],
    "question": [
        ((-4, -18, 3, 6), (-2, 0, 5, 2), 0, -6, 0),
        ((-2, -22, 2, 4), (4, 2, -3, -6), 0, 2, 0),
        ((3, -8, 8, -16), (5, 2, -3, 0), 0, 7, 1),
        ((-6, -20, 2, 5), (-5, -3, 2, 2), 0, -4, 0),
        ((-4, -16, 2, 4), (0, 0, 3, 1), 0, 0, 0),
    ],
    "shy": [
        ((8, -2, -8, -2), (5, 0, -5, 0), 0, 0, 4),
        ((12, 2, -12, 2), (7, 3, -3, -2), 0, -4, 8),
        ((14, 4, -14, 3), (9, 2, -7, 4), 0, -2, 10),
        ((10, 1, -10, 1), (5, 1, -5, 1), 0, 0, 6),
    ],
    "happy": [
        ((-12, -6, 12, -6), (-5, 0, 5, 0), 0, 0, 0),
        ((-16, -18, 16, -18), (-10, -14, 3, 2), 16, 0, 0),
        ((-8, -4, 8, -4), (2, 2, 6, 4), 0, 0, 4),
        ((-14, -16, 14, -16), (3, 2, 10, -14), 14, 0, 0),
        ((-10, -8, 10, -8), (-3, 0, 3, 0), 0, 0, 0),
    ],
    "pet": [
        ((2, 3, -2, 3), (0, 0, 0, 0), 0, 0, 1),
        ((-5, -2, 3, 5), (-3, 1, 2, 0), 0, 3, 2),
        ((3, 5, -5, -2), (2, 0, -3, 1), 0, -3, 2),
        ((0, 2, 0, 2), (1, 0, -1, 0), 0, 0, 2),
    ],
}
for name, frames in touch.items():
    src = faces[name]
    for i, (arms, legs, lift, lean, duck) in enumerate(frames):
        save(src, limb(arms, legs, lift, lean, duck), f"{OUT_TOUCH}/{name}-{i}.png")

print("wrote walk and touch")
