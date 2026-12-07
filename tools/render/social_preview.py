"""Social preview image (1280x640) for the website and the GitHub repository.

    python social_preview.py <stills dir> docs/images/social-preview.png

Expects handle.png, top.png and main.png in the stills dir, rendered by scene.py at
frame 270 (window tilted), see README.md in this folder.
"""

import sys

from PIL import Image, ImageDraw, ImageFont

FONT = "/System/Library/Fonts/SFNS.ttf"
W, H = 1280, 640
BG = (246, 246, 244)


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f


def cover(img, w, h, cx=0.5, cy=0.5):
    """Scale to cover w x h and crop around (cx, cy), given as fractions of the image."""
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = min(max(round(img.width * cx - w / 2), 0), img.width - w)
    y = min(max(round(img.height * cy - h / 2), 0), img.height - h)
    return img.crop((x, y, x + w, y + h))


def chip(draw, xy, text, note="", size=19):
    """Label box like the insets of the video, with an optional smaller note after the text."""
    f, fn = font(size, "Medium"), font(size - 4, "Regular")
    x, y = xy
    w = draw.textlength(text, font=f) + (draw.textlength(note, font=fn) + 8 if note else 0)
    draw.rounded_rectangle((x, y, x + w + 20, y + size + 14), 6, fill=(0, 0, 0, 150))
    draw.text((x + 10, y + 6), text, font=f, fill="white")
    if note:
        baseline = y + 6 + f.getmetrics()[0]
        draw.text((x + 18 + draw.textlength(text, font=f), baseline), note, font=fn,
                  fill=(225, 225, 225), anchor="ls")


def main(stills, dst):
    load = lambda name: Image.open(f"{stills}/{name}.png").convert("RGB")
    canvas = Image.new("RGB", (W, H), BG)
    # text | tilted window | close-ups of both units
    canvas.paste(cover(load("main"), 420, H, 0.4), (520, 0))
    fade = Image.new("L", (70, H))
    for x in range(70):
        ImageDraw.Draw(fade).line([(x, 0), (x, H)], fill=255 - int(255 * x / 69))
    canvas.paste(Image.new("RGB", (70, H), BG), (520, 0), fade)
    canvas.paste(cover(load("handle"), 340, 320, 0.7, 0.55), (940, 0))
    canvas.paste(cover(load("top"), 340, 320, 0.5, 0.55), (940, 320))
    d = ImageDraw.Draw(canvas, "RGBA")
    d.line([(940, 0), (940, H)], fill="white", width=4)
    d.line([(940, 320), (W, 320)], fill="white", width=4)
    chip(d, (954, 14), "Handle unit", "section view")
    chip(d, (954, 334), "Top unit")

    x, top = 64, 150
    d.text((x, top), "ESPHome", font=font(38, "Semibold"), fill=(46, 120, 200))
    d.text((x, top + 48), "Tilt Window", font=font(72, "Bold"), fill=(30, 30, 30))
    d.text((x, top + 128), "Opener", font=font(72, "Bold"), fill=(30, 30, 30))
    d.text((x, top + 240), "Tilts a tilt-and-turn window open", font=font(30, "Regular"), fill=(70, 70, 70))
    d.text((x, top + 280), "and closed from Home Assistant", font=font(30, "Regular"), fill=(70, 70, 70))
    d.text((x, top + 360), "2 servos  ·  ESP8266  ·  3D-printed  ·  no drilling", font=font(22, "Medium"),
           fill=(120, 120, 120))
    canvas.save(dst, optimize=True)
    print("wrote", dst)


if __name__ == "__main__":
    main(*sys.argv[1:3])
