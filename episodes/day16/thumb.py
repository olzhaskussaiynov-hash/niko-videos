"""Cinematic thumbnail: shaded close-up zombie at the 'screen', cracked glass, bloom, grain."""
import engine, extra15, extra16
import cairo, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
from engine import W, H, text, rrect, setc, line
import scenes2, pastel, extra8, extra9, extra10

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

def to_pil(s):
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    a = a[:, :, [2, 1, 0, 3]]
    return Image.fromarray(a, "RGBA")

def rgb(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

FX, FY = 1270, 640
# ---------- background: weather station radio room, fog, blurred
s, c = surf()
c.save(); c.translate(-80, -100); c.scale(1.1, 1.1); engine.paint_bg(c, "wxroom"); c.restore()
bg = to_pil(s).filter(ImageFilter.GaussianBlur(10))
bg = Image.blend(bg.convert("RGB"), Image.new("RGB", (W, H), (40, 50, 80)), 0.4)
s, c = surf()
fx, fy, R = FX, FY, 380
c.save(); c.translate(fx, fy); c.rotate(-0.12)
# neck / vest
c.move_to(-330, 330); c.curve_to(-380, 520, -420, 700, -460, 800); c.line_to(480, 800); c.curve_to(430, 700, 380, 520, 330, 330); c.close_path()
gr = cairo.LinearGradient(-400, 0, 400, 0); gr.add_color_stop_rgb(0, *rgb("#2b3a67")[:3]); gr.add_color_stop_rgb(1, *rgb("#121a33")[:3]); c.set_source(gr); c.fill()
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
# ---------- human half (left side of the face): pale skin over the zombie, with cap
s, c = surf()
c.save(); c.translate(FX, FY); c.rotate(-0.12)
c.rectangle(-700, -700, 700, 1600); c.clip()
c.save(); c.scale(0.92, 1.0); c.arc(0, 0, 395, 0, 2*math.pi); c.restore()
gr = cairo.RadialGradient(-160, -150, 40, -60, 0, 460); gr.add_color_stop_rgb(0, 0.86, 0.72, 0.62); gr.add_color_stop_rgb(1, 0.45, 0.33, 0.30)
c.set_source(gr); c.fill()
# human eye (scared)
c.save(); c.translate(-150, -40); c.scale(1, 0.8); c.arc(0, 0, 66, 0, 2*math.pi); c.restore(); c.set_source_rgba(1, 1, 1, 1); c.fill()
c.arc(-140, -38, 30, 0, 2*math.pi); c.set_source_rgba(0.35, 0.22, 0.12, 1); c.fill()
c.arc(-140, -38, 12, 0, 2*math.pi); c.set_source_rgba(0, 0, 0, 1); c.fill()
c.move_to(-260, -150); c.line_to(-60, -165); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.2, 0.13, 0.08, 1); c.stroke()
# grimace mouth
c.move_to(-230, 230); c.curve_to(-170, 200, -80, 205, -10, 225); c.line_to(-10, 270); c.curve_to(-90, 255, -170, 260, -230, 230); c.set_source_rgba(0.25, 0.05, 0.06, 1); c.fill()
for i in range(5): rrect(c, -210 + i*40, 218, 32, 22, 4); c.set_source_rgba(0.95, 0.93, 0.85, 1); c.fill()
# sweat
c.move_to(-300, -120); c.curve_to(-320, -80, -290, -60, -300, -120); c.set_source_rgba(0.7, 0.85, 1, 0.9); c.fill()
c.restore()
# cap across whole head
c.save(); c.translate(FX, FY); c.rotate(-0.12)
c.move_to(-380, -230); c.curve_to(-360, -470, 360, -470, 380, -230); c.close_path(); c.set_source_rgba(*rgb("#1d2747")); c.fill()
c.move_to(-400, -230); c.line_to(560, -230); c.line_to(520, -170); c.line_to(-400, -190); c.close_path(); c.set_source_rgba(*rgb("#141a33")); c.fill()
rrect(c, -60, -360, 120, 80, 14); c.set_source_rgba(*rgb("#ffd43b")); c.fill()
# jagged split line (rot creeping)
c.move_to(0, -230)
rng2 = random.Random(7)
for y in range(-200, 420, 40): c.line_to(rng2.uniform(-35, 35), y)
c.set_line_width(10); c.set_source_rgba(*rgb("#3b1f2a", 0.9)); c.stroke()
c.restore()
human = to_pil(s)
# ---------- foreground: hand holding a glowing golden vial
s, c = surf()
c.save(); c.translate(430, 760); c.rotate(-0.25)
rrect(c, -70, -330, 140, 420, 60); c.set_source_rgba(0.95, 0.97, 1, 0.9); c.fill_preserve(); c.set_line_width(10); c.set_source_rgba(0.1, 0.1, 0.12, 1); c.stroke()
gr = cairo.LinearGradient(0, -200, 0, 80); gr.add_color_stop_rgb(0, 1, 0.95, 0.45); gr.add_color_stop_rgb(1, 1, 0.7, 0.1)
rrect(c, -55, -200, 110, 280, 48); c.set_source(gr); c.fill()
rrect(c, -80, -380, 160, 70, 16); c.set_source_rgba(*rgb("#e03131")); c.fill()
# fingers (Niko's skin, green sleeve)
for i, y in enumerate((-60, 10, 80)):
    rrect(c, -150, y - 30, 230, 64, 32); c.set_source_rgba(*rgb("#f1c8a8")); c.fill_preserve(); c.set_line_width(7); c.set_source_rgba(0.1, 0.1, 0.12, 1); c.stroke()
rrect(c, -330, -80, 220, 320, 60); c.set_source_rgba(*rgb("#2f9e44")); c.fill_preserve(); c.set_line_width(9); c.set_source_rgba(0.1, 0.1, 0.12, 1); c.stroke()
c.restore()
vial = to_pil(s)
# glow behind vial
s, c = surf()
gr = cairo.RadialGradient(470, 620, 10, 470, 620, 420); gr.add_color_stop_rgba(0, 1, 0.85, 0.3, 0.75); gr.add_color_stop_rgba(1, 1, 0.6, 0, 0)
c.arc(470, 620, 420, 0, 2*math.pi); c.set_source(gr); c.fill()
glow = to_pil(s)

img = bg.convert("RGBA")
zsh = zombie.split()[3].filter(ImageFilter.GaussianBlur(30))
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); shadow.putalpha(zsh.point(lambda v: int(v*0.7)))
img = Image.alpha_composite(img, shadow)
img = Image.alpha_composite(img, zombie)
img = Image.alpha_composite(img, human)
img = Image.alpha_composite(img, glow)
img = Image.alpha_composite(img, vial)
rgbimg = img.convert("RGB")
arr = np.asarray(rgbimg).astype(np.float32)
bright = np.clip((arr - 200)*3, 0, 255).astype(np.uint8)
rgbimg = ImageChops.add(rgbimg, Image.fromarray(bright).filter(ImageFilter.GaussianBlur(18)))
# red glow on the zombie eye (right side only)
s, c = surf()
ang = -0.12; ex = 160; x = FX + ex*math.cos(ang) - (-35)*math.sin(ang); y = FY + ex*math.sin(ang) + (-35)*math.cos(ang)
gr = cairo.RadialGradient(x, y, 5, x, y, 150); gr.add_color_stop_rgba(0, 1, 0.1, 0.05, 0.9); gr.add_color_stop_rgba(1, 1, 0, 0, 0)
c.arc(x, y, 150, 0, 2*math.pi); c.set_source(gr); c.fill()
rgbimg = Image.alpha_composite(rgbimg.convert("RGBA"), to_pil(s)).convert("RGB")
s, c = surf()
for i, l in enumerate(["ONE DOSE", "FOR HIM?"]):
    c.save(); c.translate(500, 250 + i*160); c.rotate(-0.05)
    text(c, l, 0, 0, 150, "#ffe066" if i == 0 else "#ffffff", "#1a1a1a", 26); c.restore()
rrect(c, 40, 930, 300, 110, 22); c.set_source_rgba(*rgb("#e03131")); c.fill_preserve(); c.set_line_width(8); c.set_source_rgba(*rgb("#1a1a1a")); c.stroke()
text(c, "DAY 16", 190, 1008, 70, "#ffffff")
tl = to_pil(s)
sh_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh_.putalpha(tl.split()[3].filter(ImageFilter.GaussianBlur(14)))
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
