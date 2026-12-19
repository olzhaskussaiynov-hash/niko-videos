"""Day 24 thumbnail: the chained emergency-exit door in the dark tunnel — a zombie face pressed into the door window, green EXIT glow, chain + padlock in front, Niko pushing the bar, "LOCKED IN!"."""
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18, extra19, extra20, extra21, extra22, extra23, extra24

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    a = a[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")

def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

# ---------- layer 1: dark gallery, green exit glow, horde in the tunnel behind
s, c = surf()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.05, 0.08, 0.07); g.add_color_stop_rgb(1, 0.16, 0.2, 0.19)
c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
gr = cairo.RadialGradient(1250, 300, 30, 1250, 300, 900); gr.add_color_stop_rgba(0, 0.3, 1, 0.45, 0.45); gr.add_color_stop_rgba(1, 0.3, 1, 0.45, 0)
c.arc(1250, 300, 900, 0, 2*math.pi); c.set_source(gr); c.fill()
extra22.horde(c, 18, 860, 0.9, 12, 1, -100, 900, 0, 2)
bg = to_pil(s).filter(ImageFilter.GaussianBlur(5))

# ---------- layer 2: Niko (cartoon, shaded with rim light)
s, c = surf()
scenes2.person(c, 330, 1260, 2.3, "niko", "reach", "shock", 1, ph=1.0)
niko = to_pil(s)
# shading: darken right side, blue rim on left
mask = niko.split()[3]
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
g = np.zeros((H, W), np.float32)
xs = np.linspace(0, 1, W)[None, :]
g[:] = np.clip((0.35 - xs)*2.2, 0, 0.55)
sh = Image.fromarray((g*255).astype(np.uint8))
dark = Image.new("RGBA", (W, H), (20, 10, 40, 255)); dark.putalpha(ImageChops.multiply(sh, mask))
niko = Image.alpha_composite(niko, dark)
rim = mask.filter(ImageFilter.MaxFilter(9))
rim = ImageChops.subtract(rim, mask).filter(ImageFilter.GaussianBlur(6))
rimc = Image.new("RGBA", (W, H), (120, 200, 255, 0)); rimc.putalpha(rim)

# ---------- layer 3: zombie close-up face
s, c = surf()
fx, fy, R = 1230, 520, 380
c.save(); c.translate(fx, fy); c.rotate(0.12); c.scale(1.0, 1.0)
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
zombie = to_pil(s)

# ---------- layer 4: hands reaching at the viewer (foreground, blurred)
s, c = surf()
def hand(cx, cy, sc, rot):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(sc, sc)
    gr = cairo.RadialGradient(0, 0, 20, 0, 0, 260); gr.add_color_stop_rgb(0, *rgb("#9db47f")[:3]); gr.add_color_stop_rgb(1, *rgb("#3f5232")[:3])
    c.move_to(-130, 120); c.curve_to(-170, -20, -110, -110, 0, -110); c.curve_to(110, -110, 170, -20, 130, 120); c.close_path()
    c.set_source(gr); c.fill()
    for i, (fx_, ln) in enumerate(((-120, 230), (-55, 290), (15, 300), (85, 260))):
        c.save(); c.translate(fx_, -80); c.rotate(-0.15 + i*0.1)
        rrect(c, -30, -ln, 60, ln, 30); c.set_source(gr); c.fill()
        rrect(c, -22, -ln + 6, 44, 50, 18); c.set_source_rgba(*rgb("#2b1d16")); c.fill()
        for k in (0.35, 0.6):
            line(c, -22, -ln*k, 22, -ln*k + 6, 4, "#2c3a24")
        c.restore()
    c.save(); c.translate(150, 20); c.rotate(0.9); rrect(c, -28, -170, 56, 170, 28); c.set_source(gr); c.fill(); c.restore()
    c.restore()
hand(850, 330, 0.8, -0.5)
hand(1640, 300, 0.8, 0.5)
hands = to_pil(s).filter(ImageFilter.GaussianBlur(1))
# steel door around a small window, chain + padlock in front
s, c = surf()
c.rectangle(0, 0, W, H); c.rectangle(860, 120, 760, 820); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
c.set_source_rgba(*rgb("#2f3a36")); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
c.rectangle(860, 120, 760, 820); c.set_line_width(30); c.set_source_rgba(*rgb("#141a18")); c.stroke()
for x in range(880, 1620, 60):
    line(c, x, 130, x + 40, 930, 2, "#ffffff")
rrect(c, 1090, 0, 300, 90, 12); c.set_source_rgba(*rgb("#2b8a3e")); c.fill()
text(c, "EXIT", 1240, 66, 62, "#ffffff")
for i in range(14):
    c.save(); c.translate(560 + i*72, 760 + math.sin(i*0.8)*18); c.rotate(0.15 if i % 2 else -0.15); c.scale(1, 0.62)
    c.arc(0, 0, 40, 0, 2*math.pi); c.set_line_width(16); c.set_source_rgba(*rgb("#aab4bb")); c.stroke(); c.restore()
rrect(c, 1080, 760, 140, 160, 22); c.set_source_rgba(*rgb("#f2c230")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#1a1a1a")); c.stroke()
c.arc(1150, 760, 50, math.pi, 2*math.pi); c.set_line_width(22); c.set_source_rgba(*rgb("#aab4bb")); c.stroke()
crack = to_pil(s)
hands = Image.alpha_composite(hands, crack)

# ---------- compose
img = bg.convert("RGBA")
zsh = zombie.split()[3].filter(ImageFilter.GaussianBlur(30))
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shadow.putalpha(zsh.point(lambda v: int(v*0.7)))
img = Image.alpha_composite(img, shadow)
img = Image.alpha_composite(img, zombie)
img = Image.alpha_composite(img, hands)
img = Image.alpha_composite(img, niko)
img = Image.alpha_composite(img, rimc)

# bloom on eyes / bright parts
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
bright = np.clip((arr - 200)*3, 0, 255).astype(np.uint8)
bloom = Image.fromarray(bright).filter(ImageFilter.GaussianBlur(18))
rgbimg = ImageChops.add(rgbimg, bloom)
# red eye glow
s, c = surf()
for ex in (-150, 150):
    ang = 0.12; x = 1230 + (ex + 10)*math.cos(ang) - (-35)*math.sin(ang); y = 520 + (ex + 10)*math.sin(ang) + (-35)*math.cos(ang)
    gr = cairo.RadialGradient(x, y, 5, x, y, 140); gr.add_color_stop_rgba(0, 1, 0.1, 0.05, 0.85); gr.add_color_stop_rgba(1, 1, 0, 0, 0)
    c.arc(x, y, 140, 0, 2*math.pi); c.set_source(gr); c.fill()
eg = to_pil(s)
rgbimg = Image.alpha_composite(rgbimg.convert("RGBA"), eg).convert("RGB")

# title text
s, c = surf()
for i, l in enumerate(["LOCKED", "IN!"]):
    c.save(); c.translate(400, 170 + i*170); c.rotate(-0.05)
    text(c, l, 0, 0, 150, "#ffe066", "#1a1a1a", 26); c.restore()
rrect(c, 40, 920, 300, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#1a1a1a")); c.stroke()
text(c, "DAY 24", 190, 998, 70, "#ffffff")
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
