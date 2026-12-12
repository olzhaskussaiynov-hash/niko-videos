"""Day 17 thumbnail: tilted cockpit falling in a whiteout, giant red FUEL 0 gauge in front, Niko + Tommy screaming."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")
def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

# background: tilted whiteout with frozen lake rushing up
s, c = surf()
c.translate(W/2, H/2); c.rotate(-0.38); c.translate(-W/2, -H/2)
c.rectangle(-800, -800, W+1600, H+1600); c.set_source_rgba(*rgb("#e9ecef")); c.fill()
c.rectangle(-800, 640, W+1600, 1600); c.set_source_rgba(*rgb("#9fb4d9")); c.fill()
rng = random.Random(3)
for i in range(140):
    x = rng.uniform(-600, W+600); y = rng.uniform(-400, H+400)
    c.move_to(x, y); c.line_to(x + 160, y + 40); c.set_line_width(rng.uniform(3, 8)); c.set_source_rgba(1, 1, 1, 0.8); c.stroke()
bg = to_pil(s).filter(ImageFilter.GaussianBlur(5)).convert("RGB")

# cockpit frame (dark, tilted the other way slightly)
s, c = surf()
c.set_source_rgba(*rgb("#15181d"))
c.rectangle(0, 0, W, 90); c.fill()
c.move_to(0, 720); c.line_to(W, 640); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
c.move_to(900, 0); c.line_to(1010, 0); c.line_to(960, 680); c.line_to(880, 690); c.close_path(); c.fill()
frame = to_pil(s)

# characters: Niko and Tommy screaming
s, c = surf()
scenes2.person(c, 470, 1180, 2.3, "tema", "arms_up", "shock", 1, ph=0.5)
scenes2.person(c, 1430, 1220, 2.6, "niko", "scared", "shock", -1, ph=1.1)
ppl = to_pil(s)

# giant fuel gauge bottom-center
s, c = surf()
gx, gy, R = 960, 860, 230
c.arc(gx, gy, R + 18, 0, 2*math.pi); c.set_source_rgba(*rgb("#2b2f36")); c.fill()
c.arc(gx, gy, R, 0, 2*math.pi); c.set_source_rgba(*rgb("#0b0f1a")); c.fill()
for k in range(9):
    a = math.pi*(0.8 + 1.4*k/8)
    c.move_to(gx + math.cos(a)*(R - 20), gy + math.sin(a)*(R - 20)); c.line_to(gx + math.cos(a)*(R - 55), gy + math.sin(a)*(R - 55))
    c.set_line_width(8); c.set_source_rgba(1, 1, 1, 0.9 if k else 1); c.stroke()
c.arc(gx, gy, R - 30, math.pi*0.8, math.pi*0.95); c.set_line_width(26); c.set_source_rgba(*rgb("#ff3b3b")); c.stroke()
text(c, "E", gx + math.cos(math.pi*0.8)*(R - 90), gy + math.sin(math.pi*0.8)*(R - 95) - 10, 50, "#ff3b3b")
text(c, "F", gx + math.cos(math.pi*2.2)*(R - 90), gy + math.sin(math.pi*2.2)*(R - 90) + 18, 56, "#ffffff")
a = math.pi*0.78
c.move_to(gx, gy); c.line_to(gx + math.cos(a)*(R - 40), gy + math.sin(a)*(R - 40)); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb("#ff3b3b")); c.stroke()
c.arc(gx, gy, 26, 0, 2*math.pi); c.set_source_rgba(*rgb("#dee2e6")); c.fill()
text(c, "FUEL", gx, gy + 110, 52, "#adb5bd")
gauge = to_pil(s)

img = bg.convert("RGBA")
img = Image.alpha_composite(img, ppl)
img = Image.alpha_composite(img, frame)
# red glow behind gauge
s, c = surf()
g = cairo.RadialGradient(960, 860, 30, 960, 860, 520); g.add_color_stop_rgba(0, 1, 0.1, 0.05, 0.75); g.add_color_stop_rgba(1, 1, 0, 0, 0)
c.arc(960, 860, 520, 0, 2*math.pi); c.set_source(g); c.fill()
img = Image.alpha_composite(img, to_pil(s))
img = Image.alpha_composite(img, gauge)
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
bright = np.clip((arr - 205)*3, 0, 255).astype(np.uint8)
rgbimg = ImageChops.add(rgbimg, Image.fromarray(bright).filter(ImageFilter.GaussianBlur(16)))
# text
s, c = surf()
c.save(); c.translate(540, 250); c.rotate(-0.06); text(c, "NO FUEL", 0, 0, 190, "#ff3b3b", "#111111", 30); c.restore()
c.save(); c.translate(1440, 230); c.rotate(0.05); text(c, "WHITEOUT", 0, 0, 120, "#ffffff", "#111111", 22); c.restore()
rrect(c, 1620, 930, 260, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#111111")); c.stroke()
text(c, "DAY 17", 1750, 1008, 64, "#ffffff")
tl = to_pil(s)
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(tl.split()[3].filter(ImageFilter.GaussianBlur(14)))
rgbimg = Image.alpha_composite(Image.alpha_composite(rgbimg.convert("RGBA"), sh), tl).convert("RGB")
# grade: contrast, teal-orange, vignette, CA, grain
rgbimg = ImageEnhance.Contrast(rgbimg).enhance(1.15)
a = np.asarray(rgbimg).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W/2)/(W/1.3))**2 + ((yy - H/2)/(H/1.1))**2)
a *= np.clip(1.15 - d*0.55, 0.45, 1)[..., None]
r = np.roll(a[:, :, 0], 3, axis=1); b = np.roll(a[:, :, 2], -3, axis=1); a[:, :, 0] = r; a[:, :, 2] = b
a += np.random.default_rng(1).normal(0, 6, a.shape)
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((1280, 720), Image.LANCZOS).save("thumb.jpg", quality=92)
print("ok")
