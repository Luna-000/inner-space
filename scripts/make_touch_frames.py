"""Body poses for touch reactions. Head stays the drawn face; the body is redrawn shorter, airborne, or leaning."""
import math
import os
from PIL import Image

W, H = 291, 354
CHIN = 98
SHADOW = 332
CX = 158
OUT = "art/touch"
os.makedirs(OUT, exist_ok=True)


def load(name):
    return Image.open(name).convert("RGBA")


def paint(src, fn, splat=False):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sp = src.load()
    op = out.load()
    for y in range(H):
        for x in range(W):
            p = sp[x, y]
            if p[3] < 16:
                continue
            dx, dy = fn(x, y)
            ix, iy = int(round(dx)), int(round(dy))
            points = ((0, 0),) if not splat else ((0, 0), (1, 0), (-1, 0), (0, 1))
            for ox, oy in points:
                nx, ny = ix + ox, iy + oy
                if 0 <= nx < W and 0 <= ny < H and op[nx, ny][3] < p[3]:
                    op[nx, ny] = p
    return out


def body_y(y, top, bottom):
    t = (y - CHIN) / (SHADOW - CHIN)
    return top + t * (bottom - top)


def crouch(duck, widen):
    top = CHIN + duck

    def fn(x, y):
        if y >= SHADOW or y < CHIN:
            return x, y + (duck if y < CHIN else 0)
        t = (y - CHIN) / (SHADOW - CHIN)
        dy = body_y(y, top, SHADOW)
        bulge = 1 + widen * math.sin(t * math.pi)
        return CX + (x - CX) * bulge, dy

    return fn


def hunch(duck):
    top = CHIN + duck

    def fn(x, y):
        if y >= SHADOW:
            return x, y
        if y < CHIN:
            return x, y + duck
        t = (y - CHIN) / (SHADOW - CHIN)
        dy = body_y(y, top, SHADOW)
        # shoulders up and out, waist pulled in
        if t < 0.35:
            bulge = 1.22
        elif t < 0.7:
            bulge = 0.86
        else:
            bulge = 1.08
        return CX + (x - CX) * bulge, dy

    return fn


def lean(amount):
    def fn(x, y):
        if y >= SHADOW:
            return x, y
        shift = amount * (1 - min(1, y / SHADOW))
        return x + shift, y

    return fn


def airborne(lift, spread, stretch=1.0):
    """Feet leave the floor. Shadow stays. lift is how high the feet rise."""
    foot = SHADOW - lift

    def fn(x, y):
        if y >= SHADOW:
            return x, y
        if y < CHIN:
            return x, y
        t = (y - CHIN) / (SHADOW - CHIN)
        dy = CHIN + (t ** stretch) * (foot - CHIN)
        if t > 0.5:
            k = (t - 0.5) / 0.5
            sign = 1 if x >= CX else -1
            return x + sign * spread * k, dy
        return x, dy

    return fn, True


def save(src, fn, path, splat=False):
    paint(src, fn, splat).save(path)


poses = {
    "surprise": load("art/kuro-surprise.png"),
    "question": load("art/kuro-question.png"),
    "shy": load("art/kuro-shy.png"),
    "happy": load("art/kuro-happy.png"),
    "pet": load("art/kuro-pet.png"),
}

# surprise: ready, crouch, jump, land
save(poses["surprise"], crouch(36, 0.16), f"{OUT}/surprise-0.png", True)
save(poses["surprise"], crouch(100, 0.42), f"{OUT}/surprise-1.png", True)
fn, splat = airborne(130, 34)
save(poses["surprise"], fn, f"{OUT}/surprise-2.png", splat)
save(poses["surprise"], crouch(70, 0.28), f"{OUT}/surprise-3.png", True)
save(poses["surprise"], lambda x, y: (x, y), f"{OUT}/surprise-4.png")

save(poses["question"], lean(-52), f"{OUT}/question-0.png")
save(poses["question"], lambda x, y: (x, y), f"{OUT}/question-1.png")
save(poses["question"], lean(54), f"{OUT}/question-2.png")
save(poses["question"], lean(-28), f"{OUT}/question-3.png")

save(poses["shy"], crouch(48, 0.12), f"{OUT}/shy-0.png", True)
save(poses["shy"], hunch(110), f"{OUT}/shy-1.png", True)
save(poses["shy"], hunch(124), f"{OUT}/shy-2.png", True)

save(poses["happy"], crouch(64, 0.3), f"{OUT}/happy-0.png", True)
fn, splat = airborne(118, 36, 0.75)
save(poses["happy"], fn, f"{OUT}/happy-1.png", splat)
save(poses["happy"], crouch(40, 0.16), f"{OUT}/happy-2.png", True)
fn, splat = airborne(90, 26, 0.85)
save(poses["happy"], fn, f"{OUT}/happy-3.png", splat)
save(poses["happy"], lambda x, y: (x, y), f"{OUT}/happy-4.png")

save(poses["pet"], lambda x, y: (x, y), f"{OUT}/pet-0.png")
save(poses["pet"], crouch(28, 0.1), f"{OUT}/pet-1.png", True)
save(poses["pet"], crouch(42, 0.14), f"{OUT}/pet-2.png", True)

print("frames", len(os.listdir(OUT)))
