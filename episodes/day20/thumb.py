"""Day 19 thumbnail: a giant floodlit dam at night, tiny Tommy with a flashlight walking alone toward the gate,
rows of glowing red eyes on top of the dam, Niko in the foreground reaching after him: "TOMMY, NO!"."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18, extra19, extra20

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")
def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

# background: dark shaft, warm light from the grate above
s, c = surf()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.55, 0.42, 0.2); g.add_color_stop_rgb(0.45, 0.16, 0.14, 0.14); g.add_color_stop_rgb(1, 0.03, 0.05, 0.1)
c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
bg = to_pil(s).convert("RGBA")
# Kane's face looking down through the grate
s, c = surf()
fx_, fy_ = 1320, 230
c.arc(fx_, fy_ - 150, 90, 0, 2*math.pi); c.set_source_rgba(0.08, 0.08, 0.09, 1); c.fill()
gg = cairo.RadialGradient(fx_ - 50, fy_ - 60, 20, fx_, fy_, 230); gg.add_color_stop_rgb(0, 1, 0.93, 0.85); gg.add_color_stop_rgb(1, 0.78, 0.66, 0.56)
c.arc(fx_, fy_, 210, 0, 2*math.pi); c.set_source(gg); c.fill_preserve(); c.set_line_width(12); c.set_source_rgba(0.1, 0.1, 0.12, 1); c.stroke()
c.arc(fx_, fy_ - 40, 214, math.pi*1.05, math.pi*1.95); c.set_line_width(70); c.set_source_rgba(0.08, 0.08, 0.09, 1); c.stroke()
for ex in (-80, 80):
    c.arc(fx_ + ex, fy_ + 10, 58, 0, 2*math.pi); c.set_source_rgba(0.9, 0.95, 1, 0.35); c.fill_preserve(); c.set_line_width(12); c.set_source_rgba(0.1, 0.1, 0.12, 1); c.stroke()
    c.arc(fx_ + ex, fy_ + 18, 14, 0, 2*math.pi); c.fill()
    c.move_to(fx_ + ex - 45, fy_ - 60); c.line_to(fx_ + ex + 40, fy_ - 45 if ex < 0 else fy_ - 75); c.set_line_width(14); c.stroke()
c.move_to(fx_ - 22, fy_ + 10); c.line_to(fx_ + 22, fy_ + 10); c.set_line_width(10); c.stroke()
c.move_to(fx_ - 90, fy_ + 110); c.curve_to(fx_ - 30, fy_ + 150, fx_ + 50, fy_ + 145, fx_ + 100, fy_ + 95); c.set_line_width(12); c.stroke()
kane = to_pil(s)
s, c = surf()
for x in range(-40, W + 80, 150): c.rectangle(x, 0, 26, 430); c.set_source_rgba(0.05, 0.05, 0.06, 1); c.fill()
for y in range(0, 431, 150): c.rectangle(0, y, W, 26); c.fill()
c.rectangle(0, 410, W, 40); c.set_source_rgba(0.08, 0.08, 0.1, 1); c.fill()
grate = to_pil(s)
# glints on Kane's glasses
s, c = surf()
for gx in (1255, 1415):
    gg = cairo.RadialGradient(gx, 225, 1, gx, 225, 34); gg.add_color_stop_rgba(0, 1, 1, 1, 1); gg.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(gg); c.arc(gx, 225, 34, 0, 2*math.pi); c.fill()
glint = to_pil(s)
# black water + zombie hands + Niko up to his chin
s, c = surf()
c.rectangle(0, 830, W, H - 830); c.set_source_rgba(0.02, 0.08, 0.16, 0.96); c.fill()
for i in range(18):
    x = i*120 + (i % 3)*20; c.move_to(x, 832); c.line_to(x + 70, 832); c.set_line_width(4); c.set_source_rgba(0.5, 0.75, 1, 0.6); c.stroke()
rng2 = random.Random(7)
for hx, hy, a in ((180, 900, -0.3), (1680, 880, 0.35), (1500, 960, 0.15), (380, 980, -0.15)):
    c.save(); c.translate(hx, hy); c.rotate(a)
    c.rectangle(-30, -10, 60, 160); c.set_source_rgba(0.42, 0.62, 0.38, 1); c.fill()
    c.arc(0, -40, 55, 0, 2*math.pi); c.fill()
    for k in range(4):
        c.save(); c.translate(-42 + k*28, -80); c.rectangle(-9, -60, 18, 70); c.fill(); c.restore()
    c.set_source_rgba(0.1, 0.12, 0.1, 1); c.set_line_width(5); c.arc(0, -40, 55, 0, 2*math.pi); c.stroke()
    c.restore()
water = to_pil(s)
s, c = surf()
scenes2.person(c, 760, 1500, 3.1, "niko", "reach", "shock", 1, ph=0.2)
nk = to_pil(s)
s, c = surf(); c.rectangle(0, 860, W, H); c.set_source_rgba(0.02, 0.08, 0.16, 0.9); c.fill()
front = to_pil(s)
rim = Image.new("RGBA", (W, H), (255, 190, 90, 0)); rim.putalpha(nk.split()[3].filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v*0.55)))
img = Image.alpha_composite(bg, kane); img = Image.alpha_composite(img, glint); img = Image.alpha_composite(img, grate)
img = Image.alpha_composite(img, water); img = Image.alpha_composite(img, rim); img = Image.alpha_composite(img, nk); img = Image.alpha_composite(img, front)
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
rgbimg = ImageChops.add(rgbimg, Image.fromarray(np.clip((arr - 200)*3, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16)))
# words
s, c = surf()
c.save(); c.translate(1430, 640); c.rotate(-0.05); text(c, "SHE KNEW.", 0, 0, 150, "#ff5c5c", "#111111", 26); c.restore()
rrect(c, 1580, 40, 300, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#111111")); c.stroke()
text(c, "DAY 20", 1730, 118, 64, "#ffffff")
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
