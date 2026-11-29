# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent / "app" / "res"


def make(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (16, 16, 19, 255))
    d = ImageDraw.Draw(img)
    s = size / 192.0
    cx = cy = size / 2
    r = 74 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(229, 9, 20, 255))
    # cabeca do dragao (perfil)
    head = [(58, 104), (66, 76), (88, 62), (112, 64), (126, 78), (140, 82),
            (132, 94), (140, 106), (120, 112), (112, 128), (92, 132), (74, 122)]
    d.polygon([(x * s, y * s) for x, y in head], fill=(255, 255, 255, 255))
    # chifre
    d.polygon([(84 * s, 66 * s), (76 * s, 42 * s), (98 * s, 60 * s)], fill=(255, 255, 255, 255))
    # asa
    d.polygon([(70 * s, 112 * s), (38 * s, 78 * s), (52 * s, 118 * s),
               (34 * s, 140 * s), (76 * s, 128 * s)], fill=(255, 210, 210, 255))
    # olho
    d.ellipse([(106 * s, 84 * s), (114 * s, 92 * s)], fill=(229, 9, 20, 255))
    return img


for folder, size in [("mipmap-mdpi", 48), ("mipmap-hdpi", 72), ("mipmap-xhdpi", 96),
                     ("mipmap-xxhdpi", 144), ("mipmap-xxxhdpi", 192)]:
    out = ROOT / folder
    out.mkdir(parents=True, exist_ok=True)
    make(size).save(out / "ic_launcher.png")
    print(out / "ic_launcher.png")
