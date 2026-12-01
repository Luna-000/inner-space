"""One head size for every pose, and a full body under the busts."""
from collections import deque
from PIL import Image, ImageFilter

SHEET = r"C:\Users\xxxun\.cursor\projects\c-Users-xxxun-inner-space\assets\c__Users_xxxun_AppData_Roaming_Cursor_User_workspaceStorage_353ee618092d73b9ba261316e3fa3d5e_images_kurokuro-chan-no-pupils-d3dbd12b-cdb7-4890-ab19-b85bd8d28d38.jpg"
OUT = r"C:\Users\xxxun\inner-space\scripts"
ART = r"C:\Users\xxxun\inner-space\art"
GRAY = (168, 168, 176, 255)
INK = (16, 16, 18, 255)

BOXES = {
    "sing": (640, 10, 980, 290),
    "walk": (640, 280, 980, 540),
    "notice": (40, 500, 340, 780),
    "sit": (340, 490, 680, 745),
    "spin": (660, 520, 1000, 800),
    "stand": (360, 760, 660, 1010),
    "sleep": (640, 780, 1010, 1010),
}
# Bottom of the round head, measured from the width profile.
NECK = {"stand": 156, "notice": 146}


def is_bg(r, g, b):
    return abs(r - g) < 14 and abs(g - b) < 14 and 200 <= r <= 248


def flood_background(im):
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    q = deque()
    for x in range(w):
        q.append((x, 0))
        q.append((x, h - 1))
    for y in range(h):
        q.append((0, y))
        q.append((w - 1, y))
    while q:
        x, y = q.popleft()
        if x < 0 or y < 0 or x >= w or y >= h:
            continue
        i = y * w + x
        if seen[i]:
            continue
        seen[i] = 1
        r, g, b, a = px[x, y]
        if not is_bg(r, g, b):
            continue
        px[x, y] = (0, 0, 0, 0)
        q.append((x + 1, y))
        q.append((x - 1, y))
        q.append((x, y + 1))
        q.append((x, y - 1))
    return im


def trim(im, pad=2):
    bb = im.getchannel("A").point(lambda p: 255 if p > 16 else 0).getbbox()
    if not bb:
        return im
    x0, y0, x1, y1 = bb
    return im.crop((
        max(0, x0 - pad),
        max(0, y0 - pad),
        min(im.width, x1 + pad),
        min(im.height, y1 + pad),
    ))


def extract(sheet, box):
    return trim(flood_background(sheet.crop(box)))


def components(im, test):
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    found = []
    for y in range(h):
        for x in range(w):
            i = y * w + x
            if seen[i] or not test(x, y, px[x, y]):
                continue
            stack = [(x, y)]
            seen[i] = 1
            pts = []
            while stack:
                cx, cy = stack.pop()
                pts.append((cx, cy))
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if nx < 0 or ny < 0 or nx >= w or ny >= h:
                        continue
                    j = ny * w + nx
                    if seen[j] or not test(nx, ny, px[nx, ny]):
                        continue
                    seen[j] = 1
                    stack.append((nx, ny))
            found.append(pts)
    return found


def gray_features(im):
    """Turn enclosed white eyes and mouths gray. Leave notes, paper, and Zzz."""
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size

    def is_white(x, y, p):
        r, g, b, a = p
        return a > 200 and r > 210 and g > 210 and b > 210

    for pts in components(im, is_white):
        if len(pts) > 800:
            continue
        ink = 0
        edge = 0
        for x, y in pts:
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if nx < 0 or ny < 0 or nx >= w or ny >= h:
                    continue
                if any(abs(nx - ax) + abs(ny - ay) == 0 for ax, ay in ()):
                    pass
                pr, pg, pb, pa = px[nx, ny]
                if pa < 40:
                    edge += 1
                elif pr < 80:
                    ink += 1
                    edge += 1
        if edge and ink / edge > 0.55:
            for x, y in pts:
                px[x, y] = GRAY
    return im


def solidify(im):
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if 0 < a < 255:
                px[x, y] = (r, g, b, 255)
    mask = im.getchannel("A").point(lambda a: 255 if a > 0 else 0)
    closed = mask.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7))
    cp = closed.load()
    holes = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and cp[x, y] == 255]
    for x, y in holes:
        px[x, y] = INK
    return im


def head_box(im):
    """Widest solid band of the body. Thin swirls and notes do not count."""
    px = im.load()
    w, h = im.size
    solid = [[False] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            if px[x, y][3] < 40:
                continue
            n = 0
            for ny in range(max(0, y - 2), min(h, y + 3)):
                for nx in range(max(0, x - 2), min(w, x + 3)):
                    if px[nx, ny][3] > 40:
                        n += 1
            solid[y][x] = n >= 12
    best = (0, 0, 1, 1)
    best_w = 0
    for y in range(h):
        xs = [x for x in range(w) if solid[y][x]]
        if len(xs) < 8:
            continue
        # Collapse gaps so a music note off to the side does not widen the head.
        spans = []
        start = prev = xs[0]
        for x in xs[1:]:
            if x - prev > 8:
                spans.append((start, prev))
                start = x
            prev = x
        spans.append((start, prev))
        x0, x1 = max(spans, key=lambda s: s[1] - s[0])
        span = x1 - x0 + 1
        if span > best_w:
            best_w = span
            best = (x0, y, x1, y)
    x0, y, x1, _ = best
    return x0, y, x1, best_w


def head_width(im):
    return head_box(im)[3]


def scale_to_head(im, target):
    hw = max(1, head_width(im))
    s = target / hw
    return im.resize(
        (max(1, int(round(im.width * s))), max(1, int(round(im.height * s)))),
        Image.Resampling.NEAREST,
    )


def shorten_mouth(im):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    pts = [
        (x, y)
        for y in range(int(h * 0.35), int(h * 0.72))
        for x in range(w)
        if px[x, y][3] > 200 and px[x, y][0] > 140 and abs(px[x, y][0] - px[x, y][1]) < 20
    ]
    if len(pts) < 8:
        return im
    xs = [p[0] for p in pts]
    x0, x1 = min(xs), max(xs)
    cut = int((x1 - x0 + 1) * 0.28)
    for x, y in pts:
        if x < x0 + cut or x > x1 - cut:
            px[x, y] = INK
    return im


def drop_speed_lines(im):
    """Remove the short horizontal strokes beside the running body."""
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size

    def is_ink(x, y, p):
        return p[3] > 40

    for pts in components(im, is_ink):
        if len(pts) > 500:
            continue
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        if min(xs) > w * 0.62 and (max(ys) - min(ys)) < h * 0.2:
            for x, y in pts:
                px[x, y] = (0, 0, 0, 0)
    return im


def standing_body(head, walk_body):
    """Bust head on the real full-body torso, at the same proportion as the other poses."""
    head = trim(head)
    target_h = int(head.height * 1.12)
    scale = target_h / max(1, walk_body.height)
    body = walk_body.resize(
        (max(1, int(round(walk_body.width * scale))), target_h),
        Image.Resampling.NEAREST,
    )
    overlap = int(head.height * 0.18)
    out_w = max(head.width, body.width)
    out_h = head.height + body.height - overlap
    out = Image.new("RGBA", (out_w, out_h), (0, 0, 0, 0))
    out.alpha_composite(body, ((out_w - body.width) // 2, head.height - overlap))
    out.alpha_composite(head, ((out_w - head.width) // 2, 0))
    return trim(drop_speed_lines(out))


def prepare(im):
    return solidify(gray_features(im))


def place(im, canvas_h):
    """Feet on the bottom, main body centered."""
    im = trim(im)
    pad = max(0, canvas_h - im.height)
    canvas = Image.new("RGBA", (im.width, im.height + pad), (0, 0, 0, 0))
    canvas.alpha_composite(im, (0, pad))
    # Center the widest part of the body, not a stray note.
    x0, y, x1, _ = head_box(canvas)
    mid = (x0 + x1) // 2
    shift = canvas.width // 2 - mid
    if shift == 0:
        return canvas
    moved = Image.new("RGBA", (canvas.width + abs(shift) * 2, canvas.height), (0, 0, 0, 0))
    moved.alpha_composite(canvas, (abs(shift) + shift, 0))
    alpha = moved.getchannel("A")
    bb = alpha.point(lambda p: 255 if p > 16 else 0).getbbox()
    if not bb:
        return moved
    return moved.crop((bb[0], 0, bb[2], moved.height))


def main():
    sheet = Image.open(SHEET)
    raw = {name: extract(sheet, box) for name, box in BOXES.items()}
    stand = raw["stand"]
    notice = raw["notice"]
    walk_body = drop_speed_lines(trim(raw["walk"].crop((0, 112, 190, raw["walk"].height))))
    figures = {
        "stand": standing_body(stand.crop((0, 0, stand.width, NECK["stand"])), walk_body),
        "notice": standing_body(notice.crop((0, 0, notice.width, NECK["notice"])), walk_body),
    }
    for name in ("walk", "sit", "sing", "spin", "sleep"):
        figures[name] = raw[name]
    figures = {name: prepare(im) for name, im in figures.items()}
    figures["look"] = shorten_mouth(figures["stand"].copy())

    target = head_width(figures["stand"])
    stand_head_h = int(figures["stand"].height * 0.62)
    print("target head", target, "sleep scale height", stand_head_h)
    scaled = {}
    for name, im in figures.items():
        if name == "sleep":
            s = stand_head_h / max(1, im.height)
            scaled[name] = im.resize(
                (max(1, int(round(im.width * s))), max(1, int(round(im.height * s)))),
                Image.Resampling.NEAREST,
            )
        else:
            scaled[name] = scale_to_head(im, target)
        print(f"{name:8} {im.size} -> {scaled[name].size} head {head_width(im)}")

    canvas_h = max(im.height for im in scaled.values())
    print("canvas", canvas_h)
    posed = {name: place(im, canvas_h) for name, im in scaled.items()}

    # Contact sheet at the on-screen proportion (same canvas height).
    gap = 16
    thumbs = []
    for name in ("stand", "look", "notice", "walk", "sit", "sing", "spin", "sleep"):
        im = posed[name]
        bg = Image.new("RGBA", im.size, (255, 40, 180, 255))
        bg.alpha_composite(im)
        thumbs.append(bg.convert("RGB"))
    sheet_w = sum(t.width for t in thumbs) + gap * (len(thumbs) + 1)
    contact = Image.new("RGB", (sheet_w, canvas_h + 20), (30, 30, 30))
    x = gap
    for thumb in thumbs:
        contact.paste(thumb, (x, 10))
        x += thumb.width + gap
    contact.save(OUT + "\\contact.png")
    for name, im in posed.items():
        im.save(OUT + "\\pose-" + name + ".png")
    print("wrote contact", contact.size)


if __name__ == "__main__":
    main()
