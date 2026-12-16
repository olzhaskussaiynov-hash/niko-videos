"""Day 19 thumbnail: a giant floodlit dam at night, tiny Tommy with a flashlight walking alone toward the gate,
rows of glowing red eyes on top of the dam, Niko in the foreground reaching after him: "TOMMY, NO!"."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18, extra19, extra20, extra21

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")
def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

# background: red emergency light, cage with zombies on the right
s, c = surf()
g = cairo.RadialGradient(1500, 100, 50, 1200, 500, 1400); g.add_color_stop_rgb(0, 0.85, 0.1, 0.08); g.add_color_stop_rgb(0.5, 0.35, 0.03, 0.03); g.add_color_stop_rgb(1, 0.06, 0.0, 0.0)
c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
for x in range(1000, W + 40, 90):
    c.rectangle(x, 120, 22, 900); c.set_source_rgba(0.1, 0.02, 0.02, 1); c.fill()
bg = to_pil(s).filter(ImageFilter.GaussianBlur(2)).convert("RGBA")
s, c = surf()
rng3 = random.Random(5)
for i, (zx, zy, zr) in enumerate(((1180, 430, 120), (1440, 380, 140), (1700, 470, 125), (1320, 650, 110), (1600, 700, 120))):
    c.arc(zx, zy, zr, 0, 2*math.pi); c.set_source_rgba(0.36, 0.52, 0.3, 1); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(0.08, 0.06, 0.06, 1); c.stroke()
    for dx in (-0.38, 0.38):
        ex, ey = zx + dx*zr, zy - 0.1*zr
        c.arc(ex, ey, zr*0.2, 0, 2*math.pi); c.set_source_rgba(0.05, 0.03, 0.03, 1); c.fill()
        gg = cairo.RadialGradient(ex, ey, 1, ex, ey, zr*0.32); gg.add_color_stop_rgba(0, 1, 0.25, 0.1, 1); gg.add_color_stop_rgba(0.4, 1, 0.1, 0.05, 0.9); gg.add_color_stop_rgba(1, 1, 0, 0, 0)
        c.set_source(gg); c.arc(ex, ey, zr*0.32, 0, 2*math.pi); c.fill()
    c.move_to(zx - zr*0.4, zy + zr*0.45); c.line_to(zx + zr*0.4, zy + zr*0.4); c.set_line_width(10); c.set_source_rgba(0.1, 0.02, 0.02, 1); c.stroke()
zom = to_pil(s)
s, c = surf()
for x in range(1000, W + 40, 90):
    c.rectangle(x, 120, 22, 960); c.set_source_rgba(0.12, 0.03, 0.03, 1); c.fill()
c.save(); c.translate(1000, 120); c.rotate(-0.5); c.rectangle(0, 0, 22, 960); c.set_source_rgba(0.2, 0.05, 0.05, 1); c.fill(); c.restore()
bars = to_pil(s)
# the big lever + Niko pulling it
s, c = surf()
c.rectangle(40, 240, 340, 560); c.set_source_rgba(0.55, 0.57, 0.6, 1); c.fill_preserve(); c.set_line_width(10); c.set_source_rgba(0.08, 0.08, 0.1, 1); c.stroke()
c.save(); c.translate(230, 600); c.rotate(-0.35)
c.rectangle(-26, -420, 52, 420); c.set_source_rgba(0.85, 0.12, 0.12, 1); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(0.08, 0.08, 0.1, 1); c.stroke()
c.arc(0, -420, 60, 0, 2*math.pi); c.set_source_rgba(0.95, 0.2, 0.2, 1); c.fill_preserve(); c.stroke()
c.restore()
rng4 = random.Random(3)
for i in range(40):
    a = rng4.uniform(0, 2*math.pi); r_ = rng4.uniform(40, 260)
    c.move_to(230, 600); c.line_to(230 + math.cos(a)*r_, 600 + math.sin(a)*r_); c.set_line_width(5); c.set_source_rgba(1, 0.85, 0.3, 0.9); c.stroke()
lev = to_pil(s)
s, c = surf()
scenes2.person(c, 640, 1250, 2.5, "niko", "reach", "shock", -1, ph=0.2)
nk = to_pil(s)
rim = Image.new("RGBA", (W, H), (255, 80, 60, 0)); rim.putalpha(nk.split()[3].filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v*0.6)))
img = Image.alpha_composite(bg, zom); img = Image.alpha_composite(img, bars); img = Image.alpha_composite(img, lev)
img = Image.alpha_composite(img, rim); img = Image.alpha_composite(img, nk)
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
rgbimg = ImageChops.add(rgbimg, Image.fromarray(np.clip((arr - 200)*3, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16)))
# words
s, c = surf()
c.save(); c.translate(960, 980); c.rotate(-0.03); text(c, "BLACKOUT!", 0, 0, 170, "#ffe066", "#111111", 28); c.restore()
rrect(c, 1580, 40, 300, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#111111")); c.stroke()
text(c, "DAY 21", 1730, 118, 64, "#ffffff")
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
