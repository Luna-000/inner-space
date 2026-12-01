"""Keep each head. Shrink the body to the same thin width on every pose."""
from PIL import Image, ImageFilter

ART = r"C:\Users\xxxun\inner-space\art"
OUT = r"C:\Users\xxxun\inner-space\scripts"
NAMES = [
    "kuro-stand", "kuro-look", "kuro-notice", "kuro-walk",
    "kuro-sit", "kuro-sing", "kuro-spin", "kuro-sleep",
]
# Body span compared with the head diameter. Lower is thinner.
BODY = 0.46


def components(im):
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    found = []
    for y in range(h):
        for x in range(w):
            i = y * w + x
            if seen[i] or px[x, y][3] < 40:
                continue
            stack = [(x, y)]
            seen[i] = 1
            pts = []
            while stack:
                cx, cy = stack.pop()
                pts.append((cx, cy))
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < w or False:
                        pass
                    if nx < 0 or ny < 0 or nx >= w or ny >= h:
                        continue
                    j = ny * w + nx
                    if seen[j] or px[nx, ny][3] < 40:
                        continue
                    seen[j] = 1
                    stack.append((nx, ny))
            found.append(pts)
    found.sort(key=len, reverse=True)
    return found


def row_spans(pts):
    rows = {}
    for x, y in pts:
        rows.setdefault(y, []).append(x)
    spans = {}
    for y, xs in rows.items():
        xs.sort()
        start = prev = xs[0]
        best = (0, xs[0], xs[0])
        for x in xs[1:]:
            if x - prev > 14:
                if prev - start > best[0]:
                    best = (prev - start, start, prev)
                start = x
            prev = x
        if prev - start >= best[0]:
            best = (prev - start, start, prev)
        spans[y] = best
    return spans


def col_spans(pts):
    cols = {}
    for x, y in pts:
        cols.setdefault(x, []).append(y)
    spans = {}
    for x, ys in cols.items():
        ys.sort()
        start = prev = ys[0]
        best = (0, ys[0], ys[0])
        for y in ys[1:]:
            if y - prev > 14:
                if prev - start > best[0]:
                    best = (prev - start, start, prev)
                start = y
            prev = y
        if prev - start >= best[0]:
            best = (prev - start, start, prev)
        spans[x] = best
    return spans


def find_head(pts, horizontal):
    if horizontal:
        spans = col_spans(pts)
        xs = sorted(spans)
        limit = xs[0] + int((xs[-1] - xs[0]) * 0.42)
        peak = 0
        peak_x = xs[0]
        for x in xs:
            if x > limit:
                break
            if spans[x][0] > peak:
                peak = spans[x][0]
                peak_x = x
        _, y0, y1 = spans[peak_x]
        return peak_x, (y0 + y1) // 2, peak * 0.46, True
    spans = row_spans(pts)
    ys = sorted(spans)
    limit = ys[0] + int((ys[-1] - ys[0]) * 0.4)
    peak = 0
    peak_y = ys[0]
    for y in ys:
        if y > limit:
            break
        if spans[y][0] > peak:
            peak = spans[y][0]
            peak_y = y
    _, x0, x1 = spans[peak_y]
    return (x0 + x1) // 2, peak_y, peak * 0.46, False


def squeeze(im):
    im = im.convert("RGBA")
    w, h = im.size
    px = im.load()
    groups = components(im)
    main = groups[0]
    xs = [p[0] for p in main]
    ys = [p[1] for p in main]
    horizontal = (max(xs) - min(xs)) > (max(ys) - min(ys)) * 1.25
    cx, cy, radius, horizontal = find_head(main, horizontal)

    mask = Image.new("L", (w, h), 0)
    mp = mask.load()
    for x, y in main:
        mp[x, y] = 255
    near = mask.filter(ImageFilter.MaxFilter(11))
    npx = near.load()
    body = set(main)
    for pts in groups[1:]:
        if len(pts) > 2500:
            continue
        if any(npx[x, y] for x, y in pts[::2]):
            body.update(pts)

    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    # Notes, Zzz, and speed lines stay. A neighboring head cropped into the sheet does not.
    for pts in groups[1:]:
        if len(pts) > 500:
            continue
        pxs = [p[0] for p in pts]
        pys = [p[1] for p in pts]
        # A scrap of the next head on the sheet, not a music note or a speed line.
        if min(pxs) > w * 0.68 and max(pys) - min(pys) > 36:
            sample = [px[x, y] for x, y in pts[::3]]
            if sum(1 for r, g, b, a in sample if r > 200 and g > 200) < len(sample) * 0.5:
                continue
        for x, y in pts:
            if (x, y) not in body:
                out.putpixel((x, y), px[x, y])

    r2 = radius * radius
    head_pts = [(x, y) for x, y in body if (x - cx) ** 2 + (y - cy) ** 2 <= r2]
    if horizontal:
        cut = cx + radius * 0.72
        rest = [(x, y) for x, y in body if x > cut]
    else:
        cut = cy + radius * 0.72
        rest = [(x, y) for x, y in body if y > cut]
    if not rest:
        out.paste(im, (0, 0))
        return out, radius

    if horizontal:
        ys = [p[1] for p in rest]
        y0, y1 = min(ys), max(ys)
        piece = im.crop((int(cut), y0, w, y1 + 1))
        target = max(8, int(round(radius * 2 * BODY)))
        # Thickness is the short side of a lying body.
        target = max(8, int(round(radius * 2 * BODY * 0.55)))
        thin = piece.resize((piece.width, target), Image.Resampling.NEAREST)
        out.paste(thin, (int(cut) - 2, int(cy - target / 2)), thin)
    else:
        xs = [p[0] for p in rest]
        x0, x1 = min(xs), max(xs)
        piece = im.crop((x0, int(cut), x1 + 1, h))
        target = max(10, int(round(radius * 2 * BODY)))
        thin = piece.resize((target, piece.height), Image.Resampling.NEAREST)
        out.paste(thin, (int(cx - target / 2), int(cut) - 2), thin)

    dp = out.load()
    src = im.load()
    for x, y in head_pts:
        dp[x, y] = src[x, y]
    return out, radius


def normalize(images):
    """One head diameter, feet on the same baseline."""
    radii = []
    for im, radius, _ in images:
        radii.append(radius)
    target = sorted(radii)[len(radii) // 2]
    scaled = []
    for im, radius, horizontal in images:
        s = target / max(1, radius)
        im = im.resize(
            (max(1, int(round(im.width * s))), max(1, int(round(im.height * s)))),
            Image.Resampling.NEAREST,
        )
        scaled.append(im)
    height = max(im.height for im in scaled)
    placed = []
    for im in scaled:
        canvas = Image.new("RGBA", (im.width, height), (0, 0, 0, 0))
        canvas.paste(im, (0, height - im.height), im)
        placed.append(canvas)
    return placed


def main():
    made = []
    for name in NAMES:
        im = Image.open(ART + "\\" + name + ".png")
        out, radius = squeeze(im)
        horizontal = "sleep" in name
        made.append((out, radius, horizontal))
        print(name, "head", round(radius))
    placed = normalize(made)
    thumbs = []
    for name, im in zip(NAMES, placed):
        im.save(OUT + "\\pose-" + name + ".png")
        bg = Image.new("RGBA", im.size, (255, 40, 180, 255))
        bg.alpha_composite(im)
        thumbs.append(bg.convert("RGB"))
    gap = 8
    height = max(t.height for t in thumbs)
    width = sum(t.width for t in thumbs) + gap * (len(thumbs) + 1)
    sheet = Image.new("RGB", (width, height + 12), (30, 30, 30))
    x = gap
    for t in thumbs:
        sheet.paste(t, (x, 6))
        x += t.width + gap
    sheet.save(OUT + "\\thin-contact.png")
    print("contact", sheet.size)


if __name__ == "__main__":
    main()
