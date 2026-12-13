"""Day 18 thumbnail: Tommy alone on the white ice holding a radio, giant red 48:00 countdown, GenVita plane shadow sweeping over him."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")
def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

s, c = surf()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.42, 0.28, 0.55); g.add_color_stop_rgb(0.5, 0.98, 0.75, 0.5); g.add_color_stop_rgb(0.52, 0.9, 0.86, 1.0); g.add_color_stop_rgb(1, 0.75, 0.72, 0.9)
c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
bg = to_pil(s).filter(ImageFilter.GaussianBlur(4)).convert("RGBA")
# plane shadow (cross) over the ice, dark and big
s, c = surf()
c.translate(1250, 760); c.rotate(-0.3); c.scale(2.6, 1.2)
c.move_to(-260, 0); c.curve_to(-200, -40, 200, -40, 260, -10); c.curve_to(200, 30, -200, 30, -260, 0); c.set_source_rgba(0.1, 0.05, 0.2, 0.55); c.fill()
c.move_to(-40, -10); c.line_to(60, -200); c.line_to(120, -200); c.line_to(60, -10); c.close_path(); c.fill()
c.move_to(-40, 10); c.line_to(60, 200); c.line_to(120, 200); c.line_to(60, 10); c.close_path(); c.fill()
shadow = to_pil(s).filter(ImageFilter.GaussianBlur(10))
# plane small in sky
s, c = surf(); extra18.plane(c, 1600, 170, 0.7, 1); pl = to_pil(s)
# Tommy holding radio
s, c = surf()
scenes2.person(c, 560, 1180, 2.3, "tema", "phone", "shock", 1, ph=0.4)
tm = to_pil(s)
img = Image.alpha_composite(bg, shadow); img = Image.alpha_composite(img, pl); img = Image.alpha_composite(img, tm)
# giant countdown with red glow
s, c = surf()
gg = cairo.RadialGradient(1300, 520, 40, 1300, 520, 650); gg.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.55); gg.add_color_stop_rgba(1, 1, 0, 0, 0)
c.set_source(gg); c.arc(1300, 520, 650, 0, 2*math.pi); c.fill()
rrect(c, 900, 360, 820, 330, 40); c.set_source_rgba(0.05, 0.05, 0.08, 0.92); c.fill_preserve(); c.set_line_width(12); c.set_source_rgba(*rgb("#ff3b3b")); c.stroke()
text(c, "48:00", 1310, 615, 260, "#ff3b3b", fam="DejaVu Sans Mono Bold")
img = Image.alpha_composite(img, to_pil(s))
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
rgbimg = ImageChops.add(rgbimg, Image.fromarray(np.clip((arr - 205)*3, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16)))
s, c = surf()
c.save(); c.translate(560, 190); c.rotate(-0.05); text(c, "TRADE HIM?", 0, 0, 150, "#ffffff", "#111111", 26); c.restore()
rrect(c, 1560, 900, 300, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#111111")); c.stroke()
text(c, "DAY 18", 1710, 978, 64, "#ffffff")
tl = to_pil(s)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(tl.split()[3].filter(ImageFilter.GaussianBlur(14)))
rgbimg = Image.alpha_composite(Image.alpha_composite(rgbimg.convert("RGBA"), sh), tl).convert("RGB")
rgbimg = ImageEnhance.Contrast(rgbimg).enhance(1.15)
a = np.asarray(rgbimg).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W/2)/(W/1.3))**2 + ((yy - H/2)/(H/1.1))**2)
a *= np.clip(1.15 - d*0.55, 0.45, 1)[..., None]
a[:, :, 0] = np.roll(a[:, :, 0], 3, axis=1); a[:, :, 2] = np.roll(a[:, :, 2], -3, axis=1)
a += np.random.default_rng(1).normal(0, 6, a.shape)
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((1280, 720), Image.LANCZOS).save("thumb.jpg", quality=92)
print("ok")
