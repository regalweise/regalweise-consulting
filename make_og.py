"""Draws 1200x630 social share images (LinkedIn, WhatsApp, X) in the brand colours.
Called by build.py; writes og/<slug>.png."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1200, 630
NAVY, NAVY2, GOLD, GOLD_L = (12, 26, 58), (20, 34, 82), (201, 146, 42), (226, 175, 80)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
HERE = os.path.dirname(os.path.abspath(__file__))


def _bg():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):  # vertical gradient navy -> navy-mid
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(NAVY, NAVY2)))
    d.ellipse([W - 330, -260, W + 230, 300], outline=(70, 66, 70), width=2)
    d.rectangle([0, H - 10, W, H], fill=GOLD)
    return img


def _wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]


def draw(path, title, eyebrow):
    img = _bg(); d = ImageDraw.Draw(img)
    d.text((80, 78), eyebrow.upper(), font=ImageFont.truetype(SANS, 24), fill=GOLD_L, spacing=4)
    d.line([(80, 122), (150, 122)], fill=GOLD, width=3)
    for size in (64, 58, 52, 46, 42):  # largest size that fits in 4 lines
        f = ImageFont.truetype(SERIF, size); lines = _wrap(d, title, f, W - 160)
        if len(lines) <= 4: break
    y = 160
    for ln in lines[:4]:
        d.text((80, y), ln, font=f, fill=(255, 255, 255)); y += int(size * 1.28)
    logo = Image.open(os.path.join(HERE, "logo-horizontal.png")).convert("RGBA")
    lh = 64; logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    pad = Image.new("RGBA", (logo.width + 20, lh + 16), (251, 247, 238, 255)); pad.alpha_composite(logo, (10, 8))
    img.paste(pad.convert("RGB"), (80, H - 136))
    d.text((W - 80, H - 76), "regalweiseconsulting.in", font=ImageFont.truetype(SANS_R, 26),
           fill=(200, 205, 215), anchor="rs")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
