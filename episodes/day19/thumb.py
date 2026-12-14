"""Day 19 thumbnail: a giant floodlit dam at night, tiny Tommy with a flashlight walking alone toward the gate,
rows of glowing red eyes on top of the dam, Niko in the foreground reaching after him: "TOMMY, NO!"."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18, extra19

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")
def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

# background: night valley with a huge dam
s, c = surf()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.03, 0.05, 0.14); g.add_color_stop_rgb(0.6, 0.12, 0.16, 0.32); g.add_color_stop_rgb(1, 0.55, 0.6, 0.75)
c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
rng = random.Random(4)
for i in range(80):
    c.arc(rng.uniform(0, W), rng.uniform(0, 300), rng.uniform(1, 2.5), 0, 2*math.pi); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
c.move_to(0, 560); c.line_to(250, 250); c.line_to(420, 330); c.line_to(420, 760); c.line_to(0, 760); c.close_path(); c.set_source_rgba(0.06, 0.08, 0.16, 1); c.fill()
c.move_to(W, 560); c.line_to(1680, 230); c.line_to(1500, 330); c.line_to(1500, 760); c.line_to(W, 760); c.close_path(); c.fill()
extra19.dam(c, 420, 1500, 300, 760, lights=True, t=0.3)
c.rectangle(0, 760, W, H - 760); c.set_source_rgba(0.78, 0.82, 0.9, 1); c.fill()
c.move_to(960, 760); c.curve_to(940, 860, 880, 960, 820, 1080); c.set_line_width(60); c.set_source_rgba(0.6, 0.66, 0.8, 1); c.stroke()
bg = to_pil(s).filter(ImageFilter.GaussianBlur(3)).convert("RGBA")
# floodlight beams down from the dam
s, c = surf()
for x in (560, 820, 1100, 1360):
    gg = cairo.LinearGradient(x, 300, x, 1000); gg.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.35); gg.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    c.move_to(x - 20, 300); c.line_to(x + 20, 300); c.line_to(x + 200, 1000); c.line_to(x - 200, 1000); c.close_path(); c.set_source(gg); c.fill()
beams = to_pil(s).filter(ImageFilter.GaussianBlur(12))
# red eyes on the dam top
s, c = surf()
for i in range(12):
    x = 480 + i*88 + rng.uniform(-10, 10); y = 262 + rng.uniform(-10, 6)
    c.move_to(x - 40, y + 60); c.curve_to(x - 38, y, x + 38, y, x + 40, y + 60); c.close_path(); c.set_source_rgba(0.2, 0.24, 0.2, 1); c.fill()
    c.arc(x, y - 18, 30, 0, 2*math.pi); c.set_source_rgba(0.45, 0.6, 0.4, 1); c.fill_preserve(); c.set_line_width(5); c.set_source_rgba(0.08, 0.08, 0.1, 1); c.stroke()
    for dx in (-11, 11):
        gg = cairo.RadialGradient(x + dx, y - 22, 1, x + dx, y - 22, 13); gg.add_color_stop_rgba(0, 1, 0.15, 0.1, 1); gg.add_color_stop_rgba(0.5, 1, 0.1, 0.05, 0.9); gg.add_color_stop_rgba(1, 1, 0, 0, 0)
        c.set_source(gg); c.arc(x + dx, y - 22, 13, 0, 2*math.pi); c.fill()
eyes = to_pil(s)
# tiny Tommy with flashlight on the road
s, c = surf()
scenes2.person(c, 1000, 930, 0.85, "tema", "walk", "determined", 1, ph=0.3)
gg = cairo.RadialGradient(1045, 800, 2, 1045, 800, 110); gg.add_color_stop_rgba(0, 1, 1, 0.8, 1); gg.add_color_stop_rgba(1, 1, 1, 0.6, 0)
c.set_source(gg); c.arc(1045, 800, 110, 0, 2*math.pi); c.fill()
tm = to_pil(s)
# Niko in the foreground, reaching
s, c = surf()
scenes2.person(c, 330, 1250, 2.4, "niko", "reach", "shock", 1, ph=0.2)
nk = to_pil(s)
# blue rim light on Niko
rim = Image.new("RGBA", (W, H), (90, 160, 255, 0)); rim.putalpha(nk.split()[3].filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v*0.6)))
img = Image.alpha_composite(bg, beams); img = Image.alpha_composite(img, eyes); img = Image.alpha_composite(img, tm)
img = Image.alpha_composite(img, rim); img = Image.alpha_composite(img, nk)
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
rgbimg = ImageChops.add(rgbimg, Image.fromarray(np.clip((arr - 200)*3, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16)))
# words
s, c = surf()
c.save(); c.translate(1430, 990); c.rotate(-0.05); text(c, "TOMMY, NO!", 0, 0, 135, "#ffffff", "#111111", 26); c.restore()
c.save(); c.translate(960, 150); text(c, "HE WENT ALONE", 0, 0, 90, "#ff5c5c", "#111111", 18); c.restore()
rrect(c, 1580, 40, 300, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#111111")); c.stroke()
text(c, "DAY 19", 1730, 118, 64, "#ffffff")
tl = to_pil(s)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(tl.split()[3].filter(ImageFilter.GaussianBlur(14)))
rgbimg = Image.alpha_composite(Image.alpha_composite(rgbimg.convert("RGBA"), sh), tl).convert("RGB")
rgbimg = ImageEnhance.Contrast(rgbimg).enhance(1.15)
a = np.asarray(rgbimg).astype(np.float32)
a[:, :, 2] *= 1.06; a[:, :, 0] *= 1.02
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W/2)/(W/1.3))**2 + ((yy - H/2)/(H/1.1))**2)
a *= np.clip(1.15 - d*0.55, 0.45, 1)[..., None]
a[:, :, 0] = np.roll(a[:, :, 0], 3, axis=1); a[:, :, 2] = np.roll(a[:, :, 2], -3, axis=1)
a += np.random.default_rng(1).normal(0, 6, a.shape)
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((1280, 720), Image.LANCZOS).save("thumb.jpg", quality=90)
print("ok")
