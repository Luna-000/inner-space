"""Cut each figure off the character sheet onto pink, no stretching."""
from PIL import Image

SHEET = r"C:\Users\xxxun\.cursor\projects\c-Users-xxxun-inner-space\assets\c__Users_xxxun_AppData_Roaming_Cursor_User_workspaceStorage_353ee618092d73b9ba261316e3fa3d5e_images_kurokuro-chan-no-pupils-d3dbd12b-cdb7-4890-ab19-b85bd8d28d38.jpg"
OUT = r"C:\Users\xxxun\inner-space\scripts"

# boxes tuned to the 1024 sheet, a little loose
BOXES = {
    "bust": (40, 20, 520, 500),
    "sing": (640, 10, 980, 290),
    "walk": (640, 280, 980, 540),
    "notice": (40, 500, 340, 780),
    "sit": (340, 490, 680, 800),
    "spin": (660, 520, 1000, 800),
    "bubbles": (20, 760, 360, 1010),
    "stand": (360, 760, 660, 1010),
    "sleep": (640, 780, 1010, 1010),
}


def knock_out(im):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if abs(r - g) < 12 and abs(g - b) < 12 and 190 <= r <= 245:
                px[x, y] = (0, 0, 0, 0)
    return im


def main():
    sheet = Image.open(SHEET)
    for name, box in BOXES.items():
        crop = knock_out(sheet.crop(box))
        bb = crop.getchannel("A").point(lambda p: 255 if p > 20 else 0).getbbox()
        if not bb:
            print(name, "empty")
            continue
        crop = crop.crop(bb)
        bg = Image.new("RGBA", crop.size, (255, 40, 180, 255))
        bg.alpha_composite(crop)
        bg.convert("RGB").save(OUT + "\\raw-" + name + ".png")
        print(name, crop.size, "box", box)


if __name__ == "__main__":
    main()
