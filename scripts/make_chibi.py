"""Short tactics-style versions of the existing drawings. The linework stays; the body is compressed."""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "art")
OUT = os.path.join(ART, "chibi")


def rows_of(im, thresh=40):
    w, h = im.size
    px = im.load()
    spans = []
    for y in range(h):
        xs = [x for x in range(w) if px[x, y][3] > thresh]
        spans.append((min(xs), max(xs)) if xs else None)
    return spans


def content_box(im, thresh=20):
    w, h = im.size
    px = im.load()
    xs, ys = [], []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] > thresh:
                xs.append(x)
                ys.append(y)
    if not xs:
        return (0, 0, w, h)
    return (min(xs), min(ys), max(xs) + 1, max(ys) + 1)


def find_head(im):
    spans = rows_of(im)
    wide = [0 if s is None else s[1] - s[0] + 1 for s in spans]
    start = next((y for y, width in enumerate(wide) if width >= 36), None)
    if start is None:
        box = content_box(im)
        return box[1], box[1] + max(8, (box[3] - box[1]) // 3)
    peak_y = max(range(start, min(len(wide), start + 150)), key=lambda y: wide[y])
    peak = wide[peak_y]
    end = peak_y
    run = 0
    for y in range(peak_y, min(len(wide), peak_y + 90)):
        if wide[y] < peak * 0.72:
            run += 1
            if run >= 3:
                end = y - 2
                break
        else:
            run = 0
            end = y
    return start, max(start + 8, end)


def horizontal(im):
    box = content_box(im)
    return (box[2] - box[0]) > (box[3] - box[1]) * 1.15


def sample(px, x, y, w, h):
    ix, iy = int(round(x)), int(round(y))
    if ix < 0 or iy < 0 or ix >= w or iy >= h:
        return (0, 0, 0, 0)
    return px[ix, iy]


def smoothstep(t):
    t = 0.0 if t < 0 else 1.0 if t > 1 else t
    return t * t * (3 - 2 * t)


def drop_collar(im, head):
    """Move the solid ledge under the chin down into the arms, leaving a narrow neck."""
    w, h = im.size
    hs, he = head
    spans = rows_of(im)
    chin = hs
    narrow = 10 ** 9
    for y in range(int(hs + (he - hs) * 0.45), min(h - 1, he + 8)):
        if not spans[y]:
            continue
        width = spans[y][1] - spans[y][0]
        if width < narrow:
            narrow = width
            chin = y
    if not spans[chin]:
        return im
    chin_left, chin_right = spans[chin]
    pad = 2
    drop = 18
    src = im.load()
    out = im.copy()
    dest = out.load()
    cx = (chin_left + chin_right) / 2
    for y in range(chin + 1, min(h - drop - 1, chin + 16)):
        xs = [x for x in range(w) if src[x, y][3] > 40]
        if not xs:
            continue
        runs = []
        start = prev = xs[0]
        for x in xs[1:]:
            if x > prev + 3:
                runs.append((start, prev))
                start = x
            prev = x
        runs.append((start, prev))
        torso = min(runs, key=lambda run: 0 if run[0] <= cx <= run[1] else min(abs(run[0] - cx), abs(run[1] - cx)))
        for x in range(w):
            if src[x, y][3] < 40:
                continue
            if chin_left - pad <= x <= chin_right + pad and torso[0] <= x <= torso[1]:
                continue
            dest[x, y] = (0, 0, 0, 0)
            ny = y + drop
            if ny < h and dest[x, ny][3] < src[x, y][3]:
                dest[x, ny] = src[x, y]
    return out


def squash(im, head):
    """Shorten the body by resampling whole rows, so the neck strokes stay attached."""
    im = drop_collar(im, head)
    w, h = im.size
    hs, he = head
    spans = rows_of(im)
    box = content_box(im)
    top, bot = box[1], box[3]
    chin = hs
    narrow = 10 ** 9
    for y in range(int(hs + (he - hs) * 0.45), min(h, he + 12)):
        if not spans[y]:
            continue
        width = spans[y][1] - spans[y][0]
        if width < narrow:
            narrow = width
            chin = y
    # Keep the original neck, not only the face, at full size.
    neck_end = min(bot - 8, chin + max(36, int((he - hs) * 0.7)))
    shadow_start = max(neck_end + 4, bot - min(34, max(8, (bot - chin) // 5)))

    def scale_at(sy):
        if sy <= neck_end:
            return 1.0
        if sy >= shadow_start:
            return 0.55
        t = smoothstep((sy - neck_end) / max(1.0, shadow_start - neck_end))
        return 1.0 + (0.48 - 1.0) * t

    rows = list(range(top, bot))
    accum = [0.0]
    for sy in rows:
        accum.append(accum[-1] + scale_at(sy))
    out_h = max(1, int(round(accum[-1])))
    src = im.load()
    out = Image.new("RGBA", (w, out_h), (0, 0, 0, 0))
    op = out.load()

    def src_y(y):
        target = (y + 0.5) / out_h * accum[-1]
        lo, hi = 0, len(rows) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if accum[mid + 1] < target:
                lo = mid + 1
            else:
                hi = mid
        return rows[lo]

    for y in range(out_h):
        sy = src_y(y)
        for x in range(w):
            op[x, y] = sample(src, x, sy, w, h)
    return soften_rim(trim_flecks(out))


def trim_flecks(im):
    """Drop tiny pieces left beside the neck."""
    w, h = im.size
    px = im.load()
    seen = [[False] * w for _ in range(h)]
    limit = int(h * 0.62)
    for y in range(limit):
        for x in range(w):
            if seen[y][x] or px[x, y][3] < 30:
                continue
            stack = [(x, y)]
            seen[y][x] = True
            cells = []
            touches_center = False
            while stack:
                cx, cy = stack.pop()
                cells.append((cx, cy))
                if abs(cx - w / 2) < 10:
                    touches_center = True
                for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                    if 0 <= nx < w and 0 <= ny < h and not seen[ny][nx] and px[nx, ny][3] >= 30:
                        seen[ny][nx] = True
                        stack.append((nx, ny))
            if touches_center or len(cells) > 80:
                continue
            for cx, cy in cells:
                px[cx, cy] = (0, 0, 0, 0)
    return im


def soften_rim(im):
    """Let the body ink cover the bright line along the bottom of the head."""
    w, h = im.size
    src = im.load()
    out = im.copy()
    dest = out.load()
    limit = int(h * 0.55)
    for y in range(1, limit):
        for x in range(1, w - 1):
            red, green, blue, alpha = src[x, y]
            if alpha < 40 or red < 70:
                continue
            edge = False
            for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if src[nx, ny][3] < 30:
                    edge = True
                    break
            if not edge:
                continue
            for ny in range(y + 1, min(h, y + 8)):
                below = src[x, ny]
                if below[3] > 80 and below[0] < 40:
                    dest[x, y] = below
                    break
    return out


def fit_horizontal(im, height=92):
    box = content_box(im)
    crop = im.crop(box)
    scale = height / max(1, crop.size[1])
    resized = crop.resize((max(1, int(crop.size[0] * scale)), height), Image.Resampling.BOX)
    return resized


def pull_marks(im):
    """Bring stray notes and motion marks in beside the body so the foot stays centered."""
    width, height = im.size
    pixels = im.load()
    seen = [[False] * width for _ in range(height)]
    parts = []
    for y in range(height):
        for x in range(width):
            if seen[y][x] or pixels[x, y][3] < 20:
                continue
            stack = [(x, y)]
            seen[y][x] = True
            cells = []
            while stack:
                cx, cy = stack.pop()
                cells.append((cx, cy))
                for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                    if 0 <= nx < width and 0 <= ny < height and not seen[ny][nx] and pixels[nx, ny][3] >= 20:
                        seen[ny][nx] = True
                        stack.append((nx, ny))
            parts.append(cells)
    if len(parts) < 2:
        return im
    parts.sort(key=len, reverse=True)
    body = parts[0]
    if len(body) < 40:
        return im
    body_x = [point[0] for point in body]
    body_y = [point[1] for point in body]
    left, top = min(body_x), min(body_y)
    right, bottom = max(body_x), max(body_y)
    out = im.copy()
    dest = out.load()
    for part in parts[1:]:
        if len(part) > len(body) * 0.45:
            continue
        light = sum(1 for px, py in part if pixels[px, py][0] > 100)
        if light < len(part) * 0.4 and len(part) > 40:
            continue
        xs = [point[0] for point in part]
        ys = [point[1] for point in part]
        part_left, part_top = min(xs), min(ys)
        part_right, part_bottom = max(xs), max(ys)
        center_x = (part_left + part_right) / 2
        center_y = (part_top + part_bottom) / 2
        shift_x = shift_y = 0
        if center_x < left:
            shift_x = (left - 6) - part_right
        elif center_x > right:
            shift_x = (right + 6) - part_left
        if center_y < top:
            shift_y = (top - 4) - part_bottom
        elif center_y > bottom:
            shift_y = (bottom + 4) - part_top
        if abs(shift_x) < 28 and abs(shift_y) < 28:
            continue
        for x, y in part:
            dest[x, y] = (0, 0, 0, 0)
        for x, y in part:
            nx = int(x + shift_x)
            ny = int(y + shift_y)
            if 0 <= nx < width and 0 <= ny < height:
                dest[nx, ny] = pixels[x, y]
    return out


def foot_x(im):
    w, h = im.size
    px = im.load()
    xs = []
    for y in range(int(h * 0.55), h):
        for x in range(w):
            red, green, blue, alpha = px[x, y]
            if alpha > 40 and red < 90 and green < 90 and blue < 90:
                xs.append(x)
    if len(xs) < 8:
        return w / 2
    xs.sort()
    return xs[len(xs) // 2]


def pack(frames, anchor):
    boxes = [content_box(frame) for frame in frames]
    left = min(box[0] for box in boxes)
    top = min(box[1] for box in boxes)
    right = max(box[2] for box in boxes)
    bottom = max(box[3] for box in boxes)
    pad = 8
    left -= pad
    top -= pad
    right += pad
    bottom += pad
    half = min(96, max(anchor - left, right - anchor, 8))
    left = int(anchor - half)
    right = int(anchor + half)
    top = max(0, int(top))
    bottom = int(bottom)
    width = max(1, right - left)
    height = max(1, bottom - top)
    packed = []
    for frame in frames:
        canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        canvas.paste(frame, (-left, -top))
        packed.append(canvas)
    return packed


def save_group(base_path, frame_paths, out_paths, lie=False):
    base = Image.open(os.path.join(ROOT, base_path)).convert("RGBA")
    frames = [Image.open(os.path.join(ROOT, path)).convert("RGBA") for path in frame_paths]
    if lie and horizontal(base):
        made = [fit_horizontal(frame) for frame in frames]
        anchor = foot_x(made[0])
    else:
        head = find_head(base)
        made = [pull_marks(squash(frame, head)) for frame in frames]
        anchor = foot_x(made[0])
    packed = pack(made, anchor)
    for image, path in zip(packed, out_paths):
        dest = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        image.save(dest)
    print(os.path.basename(out_paths[0]), packed[0].size, "head", None if horizontal(base) else find_head(base))


def main():
    poses = [
        "stand", "look", "sit", "sleep", "spin", "sing", "notice",
        "surprise", "question", "shy", "happy", "pet"
    ]
    for name in poses:
        src = f"art/kuro-{name}.png"
        save_group(src, [src], [f"art/chibi/{name}.png"], lie=(name == "sleep"))

    walk = [f"art/walk/walk-{i}.png" for i in range(6)]
    save_group("art/kuro-stand.png", walk, [f"art/chibi/walk/walk-{i}.png" for i in range(6)])

    touch = {
        "surprise": 5,
        "question": 5,
        "shy": 4,
        "happy": 5,
        "pet": 4
    }
    for name, count in touch.items():
        frames = [f"art/touch/{name}-{i}.png" for i in range(count)]
        outs = [f"art/chibi/touch/{name}-{i}.png" for i in range(count)]
        save_group(f"art/kuro-{name}.png", frames, outs)

if __name__ == "__main__":
    main()
