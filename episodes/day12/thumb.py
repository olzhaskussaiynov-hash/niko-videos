"""Cinematic thumbnail: shaded close-up zombie at the 'screen', cracked glass, bloom, grain."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance, ImageOps
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    a = a[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")

def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

# ---------- layer 1: dark water under the ice (top-down view)
yy0, xx0 = np.mgrid[0:H, 0:W]
dd = np.sqrt(((xx0 - 980)/900.0)**2 + ((yy0 - 520)/600.0)**2)
base = np.stack([20 + 40*(1 - np.clip(dd, 0, 1)), 55 + 70*(1 - np.clip(dd, 0, 1)), 75 + 90*(1 - np.clip(dd, 0, 1))], -1)
bg = Image.fromarray(base.astype(np.uint8)).convert("RGBA")
# ---------- layer 2: Niko (cartoon, shaded with rim light)
s, c = surf()
scenes2.person(c, 1640, 1450, 2.05, "niko", "freeze", "shock", -1, ph=1.0)
niko = to_pil(s)
# shading: darken right side, blue rim on left
mask = niko.split()[3]
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
g = np.zeros((H, W), np.float32)
xs = np.linspace(0, 1, W)[None, :]
g[:] = np.clip((0.82 - xs)*2.2, 0, 0.55)
sh = Image.fromarray((g*255).astype(np.uint8))
dark = Image.new("RGBA", (W, H), (20, 10, 40, 255)); dark.putalpha(ImageChops.multiply(sh, mask))
niko = Image.alpha_composite(niko, dark)
rim = mask.filter(ImageFilter.MaxFilter(9))
rim = ImageChops.subtract(rim, mask).filter(ImageFilter.GaussianBlur(6))
rimc = Image.new("RGBA", (W, H), (255, 120, 90, 0)); rimc.putalpha(rim)

# ---------- layer 3: zombie close-up face
s, c = surf()
fx, fy, R = 1100, 560, 440
c.save(); c.translate(fx, fy); c.rotate(-0.12)
# neck / vest
c.move_to(-330, 330); c.curve_to(-380, 520, -420, 700, -460, 800); c.line_to(480, 800); c.curve_to(430, 700, 380, 520, 330, 330); c.close_path()
gr = cairo.LinearGradient(-400, 0, 400, 0); gr.add_color_stop_rgb(0, *rgb("#b8501c")[:3]); gr.add_color_stop_rgb(1, *rgb("#5a2410")[:3]); c.set_source(gr); c.fill()
for yy in (520, 600):
    c.move_to(-420, yy); c.line_to(420, yy + 20); c.set_line_width(26); c.set_source_rgba(*rgb("#d9d4a0", 0.9)); c.stroke()
# head shape (slightly irregular)
c.move_to(0, -R)
pts = []
rng = random.Random(3)
for i in range(1, 37):
    a = -math.pi/2 + i*2*math.pi/36
    rr = R*(1.0 + 0.04*math.sin(i*1.7) + 0.02*rng.random())*(1.08 if math.sin(a) > 0.3 else 1.0)
    c.line_to(rr*math.cos(a)*0.92, rr*math.sin(a))
c.close_path()
gr = cairo.RadialGradient(-120, -150, 40, 0, 0, R*1.1)
gr.add_color_stop_rgb(0, *rgb("#a9bf8a")[:3]); gr.add_color_stop_rgb(0.55, *rgb("#6f8a58")[:3]); gr.add_color_stop_rgb(1, *rgb("#2c3a24")[:3])
c.set_source(gr); c.fill_preserve(); c.set_line_width(10); c.set_source_rgba(*rgb("#15180f")); c.stroke()
# blotches / rot
for i in range(26):
    x = rng.uniform(-330, 330); y = rng.uniform(-360, 330); r = rng.uniform(10, 45)
    if x*x/(330**2) + y*y/(380**2) > 0.85: continue
    c.arc(x, y, r, 0, 2*math.pi); c.set_source_rgba(*rgb(rng.choice(["#4f6a3c", "#7a5a3c", "#5b2a2a"]), 0.35)); c.fill()
# veins
for i in range(16):
    x = rng.uniform(-300, 300); y = rng.uniform(-330, 250)
    c.move_to(x, y)
    for k in range(5):
        x += rng.uniform(-45, 45); y += rng.uniform(-35, 35); c.line_to(x, y)
    c.set_line_width(rng.uniform(2, 5)); c.set_source_rgba(*rgb("#3b1f2a", 0.55)); c.stroke()
# brow ridge shadow + eye sockets
for ex in (-150, 150):
    gr = cairo.RadialGradient(ex, -40, 10, ex, -40, 150)
    gr.add_color_stop_rgba(0, 0.05, 0.03, 0.03, 0.95); gr.add_color_stop_rgba(1, 0.05, 0.03, 0.03, 0.0)
    c.arc(ex, -40, 150, 0, 2*math.pi); c.set_source(gr); c.fill()
    # eyeball
    c.save(); c.translate(ex, -40); c.scale(1, 0.8); c.arc(0, 0, 70, 0, 2*math.pi); c.restore()
    c.set_source_rgba(*rgb("#e9e4c0")); c.fill()
    for k in range(8):
        a = k*0.8
        c.move_to(ex + 65*math.cos(a), -40 + 52*math.sin(a)); c.line_to(ex + 30*math.cos(a+0.3), -40 + 22*math.sin(a+0.3))
        c.set_line_width(2.5); c.set_source_rgba(*rgb("#c0392b", 0.8)); c.stroke()
    gr = cairo.RadialGradient(ex + 10, -35, 2, ex + 10, -35, 34)
    gr.add_color_stop_rgb(0, 1, 0.95, 0.7); gr.add_color_stop_rgb(0.35, 1, 0.15, 0.1); gr.add_color_stop_rgb(1, 0.35, 0, 0)
    c.arc(ex + 10, -35, 34, 0, 2*math.pi); c.set_source(gr); c.fill()
    c.arc(ex + 10, -35, 10, 0, 2*math.pi); c.set_source_rgba(0, 0, 0, 1); c.fill()
    # angry brow
    sg = 1 if ex < 0 else -1
    c.move_to(ex - sg*100, -175); c.line_to(ex + sg*80, -115)
    c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb("#1d2416")); c.stroke()
# nose holes
for nx in (-25, 25):
    c.save(); c.translate(nx, 90); c.scale(0.7, 1); c.arc(0, 0, 16, 0, 2*math.pi); c.restore(); c.set_source_rgba(0.08, 0.05, 0.05, 1); c.fill()
# mouth wide open
c.save(); c.translate(0, 230); c.scale(1.0, 0.75)
c.arc(0, 0, 175, 0, 2*math.pi); c.restore()
gr = cairo.RadialGradient(0, 250, 10, 0, 230, 180); gr.add_color_stop_rgb(0, 0.25, 0.02, 0.04); gr.add_color_stop_rgb(1, 0.06, 0.0, 0.01)
c.set_source(gr); c.fill()
for i in range(9):   # upper teeth
    x = -140 + i*35; c.move_to(x - 16, 112 + abs(i-4)*6); c.line_to(x + 16, 112 + abs(i-4)*6); c.line_to(x + rng.uniform(-4, 4), 165 + rng.uniform(-10, 15)); c.close_path()
    c.set_source_rgba(*rgb(rng.choice(["#e8dfb8", "#cfc28a", "#bfae70"]))); c.fill()
for i in range(8):   # lower teeth
    x = -120 + i*35; c.move_to(x - 15, 345 - abs(i-3.5)*7); c.line_to(x + 15, 345 - abs(i-3.5)*7); c.line_to(x + rng.uniform(-4, 4), 300 + rng.uniform(-12, 8)); c.close_path()
    c.set_source_rgba(*rgb(rng.choice(["#e8dfb8", "#cfc28a"]))); c.fill()
# drool + blood
for x0 in (-90, 60):
    c.move_to(x0, 330); c.curve_to(x0 + 5, 420, x0 - 8, 470, x0 + 2, 520); c.set_line_width(9); c.set_source_rgba(*rgb("#7a0f14", 0.85)); c.stroke()
c.restore()
zombie = ImageOps.mirror(to_pil(s))

# ---------- layer 4: ice sheet with cracks and a black hole with Tommy's hand
s, c = surf()
c.rectangle(0, 0, W, H)
c.save(); c.translate(250, 740); c.scale(1, 0.55); c.arc(0, 0, 230, 0, 2*math.pi); c.restore()
c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
gr = cairo.LinearGradient(0, 0, W, H); gr.add_color_stop_rgba(0, 0.82, 0.93, 0.99, 0.50); gr.add_color_stop_rgba(1, 0.72, 0.87, 0.96, 0.40)
c.set_source(gr); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
rng2 = random.Random(11)
for i in range(16):
    x, y = 250 + rng2.uniform(-120, 120), 740 + rng2.uniform(-60, 60); a0 = rng2.uniform(0, 2*math.pi)
    c.move_to(x, y)
    for k in range(7):
        x += 120*math.cos(a0 + rng2.uniform(-0.5, 0.5)); y += 120*math.sin(a0 + rng2.uniform(-0.5, 0.5)); c.line_to(x, y)
    c.set_line_width(rng2.uniform(3, 7)); c.set_source_rgba(1, 1, 1, 0.85); c.stroke()
for i in range(14):
    x = rng2.uniform(0, W); y = rng2.uniform(0, H)
    c.save(); c.translate(x, y); c.scale(1, 0.3); c.arc(0, 0, rng2.uniform(120, 300), 0, 2*math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 0.18); c.fill()
for i in range(40):
    x = rng2.uniform(0, W); y = rng2.uniform(0, H)
    c.move_to(x, y); c.line_to(x + rng2.uniform(-200, 200), y + rng2.uniform(-30, 30)); c.set_line_width(2); c.set_source_rgba(1, 1, 1, 0.25); c.stroke()
# hole edge + black water
c.save(); c.translate(250, 740); c.scale(1, 0.55); c.arc(0, 0, 230, 0, 2*math.pi); c.restore()
c.set_source_rgba(0.03, 0.08, 0.12, 1); c.fill_preserve(); c.set_line_width(14); c.set_source_rgba(1, 1, 1, 0.95); c.stroke()
# Tommy's arm (orange sleeve) reaching out of the hole
c.save(); c.translate(230, 740); c.rotate(0.25)
rrect(c, -45, -330, 90, 330, 40); c.set_source_rgba(*rgb("#f08c00")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(0.1, 0.1, 0.1, 1); c.stroke()
c.arc(0, -350, 58, 0, 2*math.pi); c.set_source_rgba(*rgb("#ffe3c4")); c.fill_preserve(); c.stroke()
for i, fx_ in enumerate((-42, -14, 14, 42)):
    rrect(c, fx_ - 12, -450, 24, 80, 12); c.set_source_rgba(*rgb("#ffe3c4")); c.fill_preserve(); c.set_line_width(6); c.set_source_rgba(0.1, 0.1, 0.1, 1); c.stroke()
c.restore()
hands = to_pil(s)

# ---------- compose
img = bg.convert("RGBA")
zsh = zombie.split()[3].filter(ImageFilter.GaussianBlur(30))
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shadow.putalpha(zsh.point(lambda v: int(v*0.7)))
img = Image.alpha_composite(img, shadow)
zr, zg, zb, za = zombie.split()
zt = Image.merge('RGB', (zr.point(lambda v: int(v*0.55)), zg.point(lambda v: int(v*0.9 + 10)), zb.point(lambda v: int(v*0.9 + 40))))
zombie = Image.merge('RGBA', (*zt.split(), za)).filter(ImageFilter.GaussianBlur(3))
img = Image.alpha_composite(img, zombie)
img = Image.alpha_composite(img, hands)
img = Image.alpha_composite(img, niko)
img = Image.alpha_composite(img, rimc)

# eyes in the fog + fog wisps
s, c = surf()
rng = random.Random(7)
for i in range(30):
    x = rng.uniform(650, 1900); y = rng.uniform(200, 760); r = rng.uniform(5, 11)
    x = W - x
    continue
    for dx in (-r*2, r*2):
        c.arc(x + dx, y, r, 0, 2*math.pi); c.set_source_rgba(1, 0.15, 0.1, 0.95); c.fill()
extra12.snow(c, 3.0, 0.6)
eyes = to_pil(s).filter(ImageFilter.GaussianBlur(2))
img = Image.alpha_composite(img, eyes)
# bloom on eyes / bright parts
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
bright = np.clip((arr - 200)*3, 0, 255).astype(np.uint8)
bloom = Image.fromarray(bright).filter(ImageFilter.GaussianBlur(18))
rgbimg = ImageChops.add(rgbimg, bloom)
# red eye glow
s, c = surf()
for ex in (-150, 150):
    ang = -0.12; x = W - (1100 + (ex + 10)*math.cos(ang) - (-35)*math.sin(ang)); y = 600 + (ex + 10)*math.sin(ang) + (-35)*math.cos(ang)
    gr = cairo.RadialGradient(x, y, 5, x, y, 140); gr.add_color_stop_rgba(0, 1, 0.1, 0.05, 0.85); gr.add_color_stop_rgba(1, 1, 0, 0, 0)
    c.arc(x, y, 140, 0, 2*math.pi); c.set_source(gr); c.fill()
eg = to_pil(s)
rgbimg = Image.alpha_composite(rgbimg.convert("RGBA"), eg).convert("RGB")

# title text
s, c = surf()
for i, l in enumerate(["DON'T", "LOOK DOWN"]):
    c.save(); c.translate(1340, 150 + i*160); c.rotate(-0.03)
    text(c, l, 0, 0, 150, "#ffe066", "#1a1a1a", 26); c.restore()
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
