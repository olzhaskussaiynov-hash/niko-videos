"""Cinematic thumbnail: shaded close-up zombie at the 'screen', cracked glass, bloom, grain."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance, ImageOps
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12, extra13

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    a = a[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")

def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)


from extra8 import dog
# ---------- layer 1: dusk sky + wall + gate, blurred
s, c = surf()
gr = cairo.LinearGradient(0, 0, 0, H); gr.add_color_stop_rgb(0, 0.16, 0.12, 0.25); gr.add_color_stop_rgb(0.6, 0.85, 0.45, 0.35); gr.add_color_stop_rgb(1, 0.95, 0.75, 0.6)
c.rectangle(0, 0, W, H); c.set_source(gr); c.fill()
c.rectangle(0, 260, W, 600); c.set_source_rgba(*rgb("#4a4651")); c.fill()
for y in range(300, 860, 70):
    c.move_to(0, y); c.line_to(W, y); c.set_line_width(3); c.set_source_rgba(0, 0, 0, 0.25); c.stroke()
for x in (300, 1650):   # alarm lights
    g2 = cairo.RadialGradient(x, 250, 5, x, 250, 260); g2.add_color_stop_rgba(0, 1, 0.15, 0.1, 0.9); g2.add_color_stop_rgba(1, 1, 0, 0, 0)
    c.arc(x, 250, 260, 0, 2*math.pi); c.set_source(g2); c.fill()
c.rectangle(0, 860, W, 300); c.set_source_rgba(*rgb("#e9edf2")); c.fill()
bg = to_pil(s).filter(ImageFilter.GaussianBlur(10))
# ---------- layer 2: right side — Mira behind a chain-link gate, soldier glove on her shoulder
s, c = surf()
scenes2.person(c, 1420, 1150, 2.2, "mira", "freeze", "scared", -1, ph=1.0)
mira = to_pil(s)
s, c = surf()
c.save(); c.rectangle(1040, 0, W - 1040, H); c.clip()
for k in range(-30, 40):
    x0 = 1040 + k*48
    c.move_to(x0, 0); c.line_to(x0 + H*0.6, H); c.move_to(x0, 0); c.line_to(x0 - H*0.6, H)
c.set_line_width(5); c.set_source_rgba(0.75, 0.78, 0.82, 0.85); c.stroke(); c.restore()
c.rectangle(1030, 0, 22, H); c.set_source_rgba(*rgb("#868e96")); c.fill()
# gloved hand gripping her shoulder from the right edge
c.save(); c.translate(1640, 720); c.rotate(-0.25)
rrect(c, 0, -60, 420, 120, 50); c.set_source_rgba(*rgb("#3d4a2f")); c.fill()
rrect(c, -150, -80, 190, 160, 60); c.set_source_rgba(*rgb("#1f1f24")); c.fill()
for i in range(4):
    rrect(c, -190, -78 + i*40, 90, 34, 16); c.set_source_rgba(*rgb("#1f1f24")); c.fill()
c.restore()
gate = to_pil(s)
# ---------- layer 3: left side — the dog, big, looking up scared, leash pulled
s, c = surf()
dog(c, 420, 960, 2.7, 1, 0.3, "scared", False)
c.move_to(560, 700); c.curve_to(760, 760, 930, 700, 1040, 660); c.set_line_width(14); c.set_source_rgba(*rgb("#c92a2a")); c.stroke()
pup = to_pil(s)
# ---------- layer 4: trade arrows in the middle
s, c = surf()
for dy, d_ in ((-70, 1), (70, -1)):
    y = 800 + dy; x0, x1 = (780, 1000) if d_ == 1 else (1000, 780)
    c.move_to(x0, y); c.line_to(x1, y); c.set_line_width(26); c.set_source_rgba(*rgb("#ffe066")); c.stroke()
    c.move_to(x1 + 40*d_, y); c.line_to(x1 - 20*d_, y - 45); c.line_to(x1 - 20*d_, y + 45); c.close_path(); c.fill()
arrows = to_pil(s)
img = bg.convert("RGBA")
for lay in (mira, gate, pup, arrows):
    sh = lay.split()[3].filter(ImageFilter.GaussianBlur(20)); shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: int(v*0.5)))
    img = Image.alpha_composite(img, shadow); img = Image.alpha_composite(img, lay)
s, c = surf(); extra12.snow(c, 2.0, 0.5); img = Image.alpha_composite(img, to_pil(s).filter(ImageFilter.GaussianBlur(1.5)))
rgbimg = img.convert("RGB")
# title text
s, c = surf()
c.save(); c.translate(W/2, 150); c.rotate(-0.02); text(c, "THE TRADE", 0, 0, 170, "#ffe066", "#1a1a1a", 28); c.restore()
rrect(c, 40, 930, 300, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#1a1a1a")); c.stroke()
text(c, "DAY " + open("/home/claude/work/day.txt").read().strip(), 190, 1008, 70, "#ffffff")
tl = to_pil(s)
tsh = tl.split()[3].filter(ImageFilter.GaussianBlur(14))
sh_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh_.putalpha(tsh)
rgbimg = Image.alpha_composite(rgbimg.convert("RGBA"), sh_)
rgbimg = Image.alpha_composite(rgbimg, tl).convert("RGB")

# grade: contrast, teal/orange, vignette, chromatic aberration, grain
rgbimg = ImageEnhance.Contrast(rgbimg).enhance(1.15)
rgbimg = ImageEnhance.Color(rgbimg).enhance(1.15)
arr = np.asarray(rgbimg).astype(np.float32)
lum = arr.mean(axis=2, keepdims=True)/255
arr = arr + (1 - lum)*np.array([-10, 4, 14]) + lum*np.array([10, 3, -8])
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W/2)/(W/1.5))**2 + ((yy - H/2)/(H/1.3))**2)
arr *= np.clip(1.15 - d*0.75, 0.35, 1)[..., None]
r = np.roll(arr[:, :, 0], 3, axis=1); b = np.roll(arr[:, :, 2], -3, axis=1)
arr[:, :, 0] = r; arr[:, :, 2] = b
arr += np.random.default_rng(1).normal(0, 7, arr.shape)
out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
out.resize((1280, 720), Image.LANCZOS).save("thumb.jpg", quality=88)
print("ok")
