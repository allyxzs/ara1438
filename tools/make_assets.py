#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#f472b6"
NAME = "Nebula Catalog"
N = "1438"
KIND = "clouds"

def rgb(h):
    return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

def font(size, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def scene(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (8, 11, 24))
    d = ImageDraw.Draw(img, "RGBA")
    a = rgb(ACCENT)
    for i in range(90):
        x = (i * 137) % W; y = (i * 89) % H
        d.ellipse([x, y, x + 3, y + 3], fill=(255, 255, 255, 90))
    d.rounded_rectangle([36, 30, W - 36, H - 30], 28, fill=(16, 20, 38, 235), outline=a + (255,), width=3)
    d.text((70, 58), "ARA " + N, font=font(30, True), fill=a)
    d.text((70, 98), NAME, font=font(52, True), fill=(240, 244, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = W - 300 + i * 78
        d.rounded_rectangle([x, 62, x + 62, 104], 20, fill=a if i == 0 else (30, 36, 58), outline=a)
        d.text((x + 16, 72), lab, font=font(22, True), fill=(10, 12, 24) if i == 0 else (220, 226, 245))
    if KIND == "clouds":
        for i in range(6):
            x = 80 + (i % 3) * 360; y = 210 + (i // 3) * 240
            d.rounded_rectangle([x, y, x + 320, y + 200], 26, fill=(24, 28, 50), outline=(70, 78, 110))
            for k in range(7):
                cx = x + 60 + (k * 37 + int(14 * math.sin(t * 6 + k))) % 200
                cy = y + 45 + (k * 23) % 90; r = 34 - k * 3
                d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=a + (70,))
            d.rectangle([x + 24, y + 150, x + 24 + 90 + i * 30, y + 162], fill=a)
            d.rectangle([x + 24, y + 172, x + 180, y + 180], fill=(120, 130, 160))
    elif KIND == "hr":
        d.rounded_rectangle([80, 200, 760, 660], 26, fill=(20, 24, 46), outline=(70, 78, 110))
        pts = [(150, 260), (240, 320), (330, 390), (430, 460), (540, 530), (650, 590)]
        d.line(pts, fill=a, width=5)
        for (x, y) in pts:
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=a)
        hx = 150 + int(500 * (0.5 + 0.5 * math.sin(t * 6.28)))
        hy = 260 + int((hx - 150) * 0.66)
        d.ellipse([hx - 22, hy - 22, hx + 22, hy + 22], outline=(255, 255, 255), width=4)
        for i in range(3):
            y = 220 + i * 150
            d.rounded_rectangle([800, y, 1120, y + 120], 24, fill=(24, 28, 50), outline=(70, 78, 110))
            d.text((830, y + 22), str([12.4, 5778, 4.6][i]), font=font(44, True), fill=a)
    elif KIND == "spike":
        d.rounded_rectangle([80, 200, 1120, 520], 26, fill=(20, 24, 46), outline=(70, 78, 110))
        pts = []
        for i in range(41):
            x = 120 + i * 24
            peak = math.exp(-((i - 14) ** 2) / 18.0)
            y = 470 - peak * 230 - (30 if i > 14 else 0) * math.exp(-(i - 14) / 9.0)
            pts.append((x, y))
        d.line(pts, fill=a, width=6)
        reveal = pts[: max(2, int(len(pts) * (0.25 + 0.75 * t)))]
        d.line(reveal, fill=(255, 255, 255), width=3)
        for (x, y) in pts[::5]:
            d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=a)
        for i in range(4):
            x = 80 + i * 265
            d.rounded_rectangle([x, 555, x + 240, 665], 24, fill=(24, 28, 50), outline=(70, 78, 110))
            d.text((x + 26, 585), ["13.2", "+0.41", "-0.08", "27 d"][i], font=font(40, True), fill=a)
    else:  # ladder
        for i in range(5):
            y = 640 - i * 92; x = 140 + i * 60
            on = i <= int(t * 5) % 6
            d.rounded_rectangle([x, y, x + 620, y + 66], 22, fill=a if on and i == int(t * 5) % 6 else (24, 28, 50), outline=a, width=3)
            d.text((x + 28, y + 16), ["Parallax", "Cepheids", "Type Ia SN", "Tully-Fisher", "Hubble flow"][i],
                   font=font(28, True), fill=(10, 12, 24) if on and i == int(t * 5) % 6 else (230, 236, 250))
        d.rounded_rectangle([860, 220, 1120, 660], 26, fill=(24, 28, 50), outline=(70, 78, 110))
        d.text((890, 260), "12.6", font=font(64, True), fill=a)
        d.text((890, 340), "Mpc", font=font(34, True), fill=(220, 226, 245))
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    scene(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [scene(i / 12).resize((800, 500)) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
