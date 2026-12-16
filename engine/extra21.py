import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18, extra19, extra20
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra19 import dam

def bg_duct(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#1d2127"); ctx.fill()
    ctx.move_to(-400, -200); ctx.line_to(800, 380); ctx.line_to(1120, 380); ctx.line_to(W + 400, -200); ctx.line_to(W + 400, H + 400); ctx.line_to(1120, 640); ctx.line_to(800, 640); ctx.line_to(-400, H + 400); ctx.close_path()
    setc(ctx, "#6c757d"); ctx.fill()
    ctx.move_to(-400, H + 400); ctx.line_to(800, 640); ctx.line_to(1120, 640); ctx.line_to(W + 400, H + 400); ctx.close_path(); setc(ctx, "#868e96"); ctx.fill()
    rrect(ctx, 800, 380, 320, 260, 4); fs(ctx, "#0b0f14", 5)
    for i in range(1, 7):
        fr = i/7.0
        x0 = -400 + 1200*fr; x1 = W + 400 - (W + 400 - 1120)*fr; y0 = -200 + 580*fr; y1 = H + 400 - (H + 400 - 640)*fr
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_line_width(3); setc(ctx, "#495057"); ctx.stroke()
        for (rx, ry) in ((x0 + 20, y0 + 20), (x1 - 20, y0 + 20), (x0 + 20, y1 - 20), (x1 - 20, y1 - 20)):
            ctx.arc(rx, ry, 5, 0, 2*math.pi); setc(ctx, "#adb5bd"); ctx.fill()

def bg_turbinehall(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#2b3240"); ctx.fill()
    for x in range(-400, W + 400, 220): rrect(ctx, x, -400, 40, 1200, 4); setc(ctx, "#232936"); ctx.fill()
    for i in range(-400, W + 400, 300):
        ctx.move_to(i, 40); ctx.line_to(i + 150, 0); ctx.line_to(i + 300, 40); ctx.set_line_width(10); setc(ctx, "#f08c00"); ctx.stroke()
    for cx in (300, 960, 1620):
        ctx.save(); ctx.translate(cx, 620); ctx.scale(1, 0.45); ctx.arc(0, 0, 260, 0, 2*math.pi); ctx.restore(); fs(ctx, "#c92a2a", 7)
        rrect(ctx, cx - 260, 620, 520, 160, 10); fs(ctx, "#a61e1e", 7)
        ctx.save(); ctx.translate(cx, 620); ctx.scale(1, 0.45); ctx.arc(0, 0, 160, 0, 2*math.pi); ctx.restore(); fs(ctx, "#ffd43b", 5)
        ctx.save(); ctx.translate(cx, 620); ctx.scale(1, 0.45); ctx.arc(0, 0, 60, 0, 2*math.pi); ctx.restore(); fs(ctx, "#495057", 4)
    ctx.rectangle(-400, 780, W + 800, 600); setc(ctx, "#495057"); ctx.fill()
    # catwalk
    rrect(ctx, -400, 300, W + 800, 22, 3); fs(ctx, "#868e96", 4)
    for x in range(-400, W + 400, 80): line(ctx, x, 240, x, 300, 4, "#f08c00")
    line(ctx, -400, 240, W + 400, 240, 6, "#f08c00")

def bg_breaker(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#3b4252"); ctx.fill()
    for y in range(0, 800, 120): line(ctx, -400, y, W + 400, y, 3, "#343a46")
    rrect(ctx, 700, 160, 520, 560, 14); fs(ctx, "#adb5bd", 7)
    rrect(ctx, 730, 190, 460, 80, 8); fs(ctx, "#f8f9fa", 4)
    text(ctx, "MAIN POWER", 960, 245, 44, "#c92a2a", fam="Inter ExtraBold")
    for r_ in range(3):
        for c_ in range(6):
            rrect(ctx, 750 + c_*72, 310 + r_*70, 50, 50, 6); fs(ctx, "#495057", 3)
    rrect(ctx, 900, 530, 120, 160, 10); fs(ctx, "#343a40", 5)
    for x in range(-300, 600, 200):
        ctx.move_to(x, -400); ctx.line_to(x, 800); ctx.set_line_width(16); setc(ctx, "#212529"); ctx.stroke()
    ctx.rectangle(-400, 780, W + 800, 600); setc(ctx, "#495057"); ctx.fill()

_mr = engine.BGS["machroom"]
def bg_machroom21(ctx):
    _mr(ctx)
    rrect(ctx, 760, 480, 400, 120, 10); fs(ctx, "#212529", 5)
    text(ctx, "DOSES: 120/1000", 960, 555, 40, "#c6ff3d", fam="Inter ExtraBold")
engine.BGS.update(dict(duct=bg_duct, turbinehall=bg_turbinehall, breaker=bg_breaker, machroom=bg_machroom21))

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "fan":              # ("fan", x, y, r, spin)
        x, y, r = fx[1], fx[2], fx[3]
        ctx.arc(x, y, r + 14, 0, 2*math.pi); fs(ctx, "#343a40", 6)
        a = t*(14 if fx[4] else 0) + 0.3
        for i in range(4):
            ang = a + i*math.pi/2
            ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
            ctx.move_to(0, 0); ctx.curve_to(r*0.3, -r*0.25, r*0.9, -r*0.2, r, 0); ctx.curve_to(r*0.7, r*0.15, r*0.3, r*0.12, 0, 0)
            ctx.restore(); fs(ctx, "#adb5bd", 4)
        ctx.arc(x, y, 30, 0, 2*math.pi); fs(ctx, "#212529", 4)
        if not fx[4]:
            rrect(ctx, x - 160, y - 18, 320, 36, 10); fs(ctx, "#ffd43b", 4)
    elif k == "vent":           # looking down through a ceiling vent
        for x in range(-400, W + 400, 150): line(ctx, x, -400, x, H + 400, 16, "#1a1d22")
        g = cairo.RadialGradient(W/2, H/2, 250, W/2, H/2, 1100); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.8)
        ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    elif k == "tap":            # sound rings on a pipe
        for i in range(3):
            r_ = 20 + ((t*160 + i*45) % 140)
            ctx.arc(fx[1], fx[2], r_, 0, 2*math.pi); ctx.set_line_width(5); setc(ctx, "#ffe066", max(0, 1 - r_/160)); ctx.stroke()
    elif k == "pipe":           # ("pipe", y)
        rrect(ctx, -400, fx[1] - 22, W + 800, 44, 20); fs(ctx, "#868e96", 5)
        for x in range(-300, W + 300, 260): rrect(ctx, x, fx[1] - 30, 30, 60, 6); fs(ctx, "#495057", 4)
    elif k == "lever":          # ("lever", x, y, down)
        x, y = fx[1], fx[2]
        fr = P(t, d, 0.35, 0.6) if fx[3] else 0
        ang = -0.9 + 1.8*fr
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
        rrect(ctx, -14, -150, 28, 150, 10); fs(ctx, "#c92a2a", 5)
        ctx.arc(0, -150, 30, 0, 2*math.pi); fs(ctx, "#e03131", 5)
        ctx.restore()
    elif k == "redlight":       # emergency red light pulse
        a = 0.35 + 0.15*math.sin(t*6)
        setc(ctx, "#8b0000", a); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
        for x in (300, 1620):
            g = cairo.RadialGradient(x, 60, 5, x, 60, 400); g.add_color_stop_rgba(0, 1, 0.2, 0.1, 0.8); g.add_color_stop_rgba(1, 1, 0, 0, 0)
            ctx.set_source(g); ctx.arc(x, 60, 400, 0, 2*math.pi); ctx.fill()
    elif k == "blackout":
        fr = P(t, d, 0.4, 0.55)
        setc(ctx, "#000000", min(1, fr*1.2) * (1 - P(t, d, 0.75, 1)*0.6)); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    elif k == "opencage":       # cage doors swing open
        for x in (60, 1500):
            fr = P(t, d, 0.2, 0.6)
            rrect(ctx, x + 360 - 180*fr, 420, 20, 340, 4); fs(ctx, "#868e96", 4)
    elif k == "doses":          # ("doses", text)
        rrect(ctx, 760, 480, 400, 120, 10); fs(ctx, "#212529", 5)
        text(ctx, fx[1], 960, 555, 42, "#c6ff3d", fam="Inter ExtraBold")
    elif k == "emptychair":
        x, y = fx[1], fx[2]
        rrect(ctx, x - 90, y - 260, 180, 280, 16); fs(ctx, "#212529", 6)
        for yy in (y - 120, y - 40): rrect(ctx, x - 110, yy, 220, 18, 6); setc(ctx, "#e03131"); ctx.fill()
        line(ctx, x + 90, y - 140, x + 220, y - 60, 6, "#c92a2a")
    elif k == "sparks":
        rng = random.Random(int(t*20))
        for i in range(24):
            a = rng.uniform(0, 2*math.pi); r_ = rng.uniform(20, 160)
            line(ctx, fx[1], fx[2], fx[1] + math.cos(a)*r_, fx[2] + math.sin(a)*r_, 4, "#ffd43b")
    elif k == "rat":
        x = fx[1] + 300*P(t, d, 0, 1); y = fx[2]
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.7); ctx.arc(0, -20, 34, 0, 2*math.pi); ctx.restore(); fs(ctx, "#868e96", 4)
        ctx.arc(x + 34, y - 26, 16, 0, 2*math.pi); fs(ctx, "#868e96", 4)
        ctx.arc(x + 30, y - 42, 8, 0, 2*math.pi); fs(ctx, "#ffc9c9", 3)
        ctx.move_to(x - 34, y - 14); ctx.curve_to(x - 70, y - 10, x - 80, y - 40, x - 110, y - 30); ctx.set_line_width(4); setc(ctx, "#ffc9c9"); ctx.stroke()
    elif k == "bluecap":
        x, y = fx[1], fx[2]
        ctx.arc(x, y, 70, math.pi, 2*math.pi); fs(ctx, "#1c7ed6", 6)
        rrect(ctx, x - 10, y - 10, 120, 24, 10); fs(ctx, "#1864ab", 5)
        text(ctx, "ROOF", x, y + 80, 56, "#ffffff", OUT, 8)
    elif k == "clock21":
        rrect(ctx, 60, 140, 560, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, fx[1], 340, 197, 34, "#ff6b6b")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

def c_title21(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "turbinehall"); ctx.restore()
    setc(ctx, "#1e2a33", 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 21", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "BLACKOUT", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def _fact(title, l1, l2, l3, art):
    def f(ctx, t, d):
        card_bg(ctx, t, d)
        cx, cy, k = card(ctx, t, title)
        ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
        art(ctx, t, d)
        text(ctx, l1, 230, -90, 50, "#e8590c", OUT, 5)
        text(ctx, l2, 230, 10, 46, OUT, fam="Inter ExtraBold")
        if t/d > 0.45: text(ctx, l3, 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
        ctx.restore()
    return f

def art_sound(ctx, t, d):
    for i, (lbl, sp, col) in enumerate((("air", 1, "#adb5bd"), ("water", 4.3, "#4dabf7"), ("steel", 15, "#495057"))):
        y = -110 + i*100
        text(ctx, lbl, -560, y + 12, 34, OUT, fam="Inter ExtraBold")
        w_ = 22*sp*P(t, d, 0.1, 0.7)
        rrect(ctx, -480, y - 18, max(4, w_), 36, 10); setc(ctx, col); ctx.fill()

def art_blood(ctx, t, d):
    for i in range(5):
        x = -600 + i*80
        rrect(ctx, x, -120, 60, 220, 14); fs(ctx, "#fff5f5", 4)
        lost = i >= 3 and P(t, d, 0.2, 0.7) > (i - 3)*0.5
        if not lost:
            rrect(ctx, x + 6, -40, 48, 134, 10); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "≈5 L", -440, 170, 44, OUT, fam="Inter ExtraBold")

def art_turbine(ctx, t, d):
    ctx.arc(-430, 0, 150, 0, 2*math.pi); fs(ctx, "#ffd43b", 6)
    for i in range(6):
        a = t*4 + i*math.pi/3
        line(ctx, -430, 0, -430 + math.cos(a)*140, math.sin(a)*140, 14, "#e8590c")
    ctx.arc(-430, 0, 30, 0, 2*math.pi); fs(ctx, "#495057", 4)

def art_lock(ctx, t, d):
    on = P(t, d, 0.3, 0.32) < 1
    rrect(ctx, -620, -150, 160, 300, 10); fs(ctx, "#868e96", 5)
    gap = 0 if on else 60*P(t, d, 0.35, 0.6)
    rrect(ctx, -440 + gap, -150, 160, 300, 10); fs(ctx, "#adb5bd", 5)
    text(ctx, "⚡ ON" if on else "OFF", -450, 200, 40, "#2b8a3e" if on else "#e03131", fam="Inter ExtraBold")

CARDS.update(dict(title21=c_title21,
    soundfact=_fact("WHY I TAP ON THE PIPE", "sound in steel: ~15× faster", "than in air", "water: ~4×", art_sound),
    bloodfact=_fact("HOW MUCH BLOOD WE HAVE", "an adult has about 5 liters", "losing ~40% is deadly", "Tommy can't lose much more", art_blood),
    turbinefact=_fact("WATER MAKES ELECTRICITY", "falling water spins turbines", "turbines spin generators", "Hoover: ~4 billion kWh a year", art_turbine),
    lockfact=_fact("MAGNETIC LOCKS FAIL OPEN", "no power = no magnet", "the door unlocks", "built that way for fires", art_lock)))

def c_question21(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHAT DO I DO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("CHASE KANE", "#ff8787"), ("SAVE THE 300", "#ffe066"), ("FIND VETROVA", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 260, -120, 520, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 46, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()
CARDS["question21"] = c_question21
