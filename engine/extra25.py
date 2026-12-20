import math, random, cairo
import engine, scenes2, pastel, cards7, extra22, extra23, extra24
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra22 import horde, bigheli
from extra23 import _fact

# ---------------------------------------------------------------- backgrounds
def _pines(ctx, seed, y0, n, h0, h1, col):
    rng = random.Random(seed)
    for i in range(n):
        x = rng.uniform(-300, W + 300); h = rng.uniform(h0, h1)
        for k in range(3):
            w_ = h*0.42*(1 - k*0.22); yy = y0 - k*h*0.28
            ctx.move_to(x - w_, yy); ctx.line_to(x, yy - h*0.5); ctx.line_to(x + w_, yy); ctx.close_path(); setc(ctx, col); ctx.fill()
        ctx.move_to(x - h*0.2, y0 - h*0.62); ctx.line_to(x, y0 - h*0.9); ctx.line_to(x + h*0.2, y0 - h*0.62); ctx.close_path(); setc(ctx, "#f1f3f5", 0.9); ctx.fill()

def bg_pineroad25(ctx):
    sky(ctx, "#a5d8ff", "#e7f5ff", 560)
    _pines(ctx, 3, 560, 26, 220, 380, "#2f5d50")
    ctx.rectangle(-400, 540, W + 800, 900); setc(ctx, "#f8f9fa"); ctx.fill()
    ctx.move_to(700, 540); ctx.line_to(1220, 540); ctx.line_to(W + 300, 1300); ctx.line_to(-300, 1300); ctx.close_path(); setc(ctx, "#ced4da"); ctx.fill()
    for i in range(6):
        y = 600 + i*110; x = 960; line(ctx, x, y, x, y + 50, 10 + i*3, "#ffd43b")
    _pines(ctx, 9, 900, 6, 420, 560, "#1b4332")

def _huts(ctx, seed, y, n, s=1.0):
    rng = random.Random(seed)
    for i in range(n):
        x = rng.uniform(-200, W + 200); c_ = rng.choice(("#e03131", "#1971c2", "#f08c00", "#2f9e44"))
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        rrect(ctx, -70, -110, 140, 110, 6); fs(ctx, c_, 5)
        ctx.move_to(-80, -110); ctx.line_to(0, -160); ctx.line_to(80, -110); ctx.close_path(); fs(ctx, "#495057", 5)
        rrect(ctx, -22, -70, 44, 70, 4); setc(ctx, "#212529"); ctx.fill()
        ctx.restore()

def bg_icecamp25(ctx):
    sky(ctx, "#868e96", "#dee2e6", 500)
    _pines(ctx, 5, 500, 30, 120, 220, "#495057")
    ctx.rectangle(-400, 480, W + 800, 900); setc(ctx, "#e3f2fb"); ctx.fill()
    rng = random.Random(2)
    for i in range(40):
        x = rng.uniform(-300, W + 300); y = rng.uniform(560, 1080)
        line(ctx, x, y, x + rng.uniform(40, 160), y + rng.uniform(-6, 6), 2, "#a5d8ff")
    _huts(ctx, 4, 600, 7, 0.6); _huts(ctx, 8, 760, 4, 0.9)

def bg_lakemid25(ctx):
    sky(ctx, "#495057", "#adb5bd", 460)
    _pines(ctx, 11, 460, 34, 80, 150, "#343a40")
    ctx.rectangle(-400, 440, W + 800, 900); setc(ctx, "#d0ebff"); ctx.fill()
    for r in (300, 520, 780):
        ctx.save(); ctx.translate(960, 900); ctx.scale(1, 0.18); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore(); ctx.set_line_width(3); setc(ctx, "#a5d8ff"); ctx.stroke()
    _huts(ctx, 15, 520, 6, 0.4)

def bg_icehole25(ctx):
    # close to the ice surface: broken hole with black water
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#dbe9f4"); ctx.fill()
    ctx.move_to(520, 540); ctx.curve_to(700, 380, 1240, 380, 1420, 540); ctx.curve_to(1500, 760, 1200, 900, 960, 880); ctx.curve_to(640, 900, 420, 760, 520, 540); ctx.close_path()
    setc(ctx, "#0b2239"); ctx.fill_preserve(); ctx.set_line_width(10); setc(ctx, "#ffffff"); ctx.stroke()
    rng = random.Random(6)
    for i in range(14):
        a = rng.uniform(0, 2*math.pi); x0, y0 = 960 + math.cos(a)*470, 640 + math.sin(a)*260
        line(ctx, x0, y0, x0 + math.cos(a)*rng.uniform(120, 380), y0 + math.sin(a)*rng.uniform(60, 200), 4, "#74c0fc")
    for i in range(6):
        x = rng.uniform(560, 1350); y = rng.uniform(520, 820)
        rrect(ctx, x, y, rng.uniform(60, 140), 30, 8); setc(ctx, "#e7f5ff", 0.9); ctx.fill()

def bg_truckcab25(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#5c3d2e"); ctx.fill()
    rrect(ctx, 160, 120, 1600, 520, 40); setc(ctx, "#a5d8ff"); ctx.fill()
    _pines(ctx, 21, 640, 14, 160, 300, "#2f5d50")
    rrect(ctx, 160, 120, 1600, 520, 40); ctx.set_line_width(26); setc(ctx, "#3b2a20"); ctx.stroke()
    rrect(ctx, -400, 700, W + 800, 600, 0); setc(ctx, "#7f5539"); ctx.fill()
    ctx.arc(1400, 760, 150, 0, 2*math.pi); ctx.set_line_width(26); setc(ctx, "#212529"); ctx.stroke()

engine.BGS.update(dict(pineroad25=bg_pineroad25, icecamp25=bg_icecamp25, lakemid25=bg_lakemid25, icehole25=bg_icehole25, truckcab25=bg_truckcab25))

# ---------------------------------------------------------------- fx
_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "crack25":        # ("crack25", x, y, size) spreading cracks in the ice
        x, y, s = fx[1], fx[2], fx[3]; fr = P(t, d, 0.0, 0.8)
        rng = random.Random(int(x))
        for i in range(12):
            a = i*2*math.pi/12 + rng.uniform(-0.2, 0.2); px, py = x, y; ctx.move_to(px, py)
            for j in range(5):
                px += math.cos(a)*s*0.2*fr; py += math.sin(a)*s*0.07*fr; a += rng.uniform(-0.4, 0.4); ctx.line_to(px, py)
            ctx.set_line_width(5); setc(ctx, "#1c7ed6", 0.85); ctx.stroke()
    elif k == "whistle25":    # ("whistle25", x, y) silent whistle waves
        x, y = fx[1], fx[2]
        rrect(ctx, x - 70, y - 18, 140, 36, 18); fs(ctx, "#ced4da", 5)
        for i in range(4):
            r = 40 + ((t*160 + i*50) % 200)
            ctx.arc(x + 80, y, r, -0.6, 0.6); ctx.set_line_width(6); setc(ctx, "#c6ff3d", max(0, 1 - r/240)); ctx.stroke()
    elif k == "auger25":      # ("auger25", x, y) ice hole with depth ruler
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.35); ctx.arc(0, 0, 60, 0, 2*math.pi); ctx.restore(); setc(ctx, "#0b2239"); ctx.fill()
        rrect(ctx, x + 80, y - 180, 50, 200, 6); fs(ctx, "#ffd43b", 4)
        for i in range(6): line(ctx, x + 80, y - 160 + i*30, x + 105, y - 160 + i*30, 3, OUT)
        text(ctx, '5"', x + 105, y - 210, 50, "#1971c2", OUT, 5)
    elif k == "splash25":     # ("splash25", x, y)
        x, y = fx[1], fx[2]; fr = P(t, d, 0.0, 0.5)
        rng = random.Random(3)
        for i in range(26):
            a = rng.uniform(math.pi*1.05, math.pi*1.95); r = rng.uniform(60, 330)*fr
            ctx.arc(x + math.cos(a)*r, y + math.sin(a)*r + 200*fr*fr, rng.uniform(8, 20), 0, 2*math.pi); setc(ctx, "#a5d8ff", 0.9*(1 - fr*0.6)); ctx.fill()
    elif k == "shiver25":     # ("shiver25", x, y) blue lips / cold breath puffs
        x, y = fx[1], fx[2]
        for i in range(3):
            fr = ((t*0.8 + i*0.33) % 1)
            ctx.arc(x + 40 + fr*120, y - fr*60, 18 + fr*30, 0, 2*math.pi); setc(ctx, "#ffffff", 0.6*(1 - fr)); ctx.fill()
    elif k == "leash25":      # ("leash25", x0, y0, x1, y1)
        ctx.move_to(fx[1], fx[2]); ctx.curve_to((fx[1] + fx[3])/2, fx[2] + 80, (fx[1] + fx[3])/2, fx[4] + 80, fx[3], fx[4]); ctx.set_line_width(7); setc(ctx, "#e03131"); ctx.stroke()
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title25(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "lakemid25"); horde(ctx, t, 16, 900, 0.5, 25, -1); ctx.restore()
    setc(ctx, "#1e2a33", 0.4); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 25", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE TRADE", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def art_ice(ctx, t, d):
    for i, (h, c_, lab) in enumerate(((40, "#ff8787", "<4\""), (80, "#74c0fc", "4\""), (150, "#4dabf7", "9-10\""))):
        x = -660 + i*140
        rrect(ctx, x - 50, 120 - h, 100, h, 8); fs(ctx, c_, 5)
        text(ctx, lab, x, 170, 30, OUT, fam="Inter ExtraBold")

def art_whistle(ctx, t, d):
    rrect(ctx, -650, -30, 170, 50, 25); fs(ctx, "#ced4da", 5)
    for i in range(4):
        r = 40 + ((t*120 + i*40) % 160)
        ctx.arc(-460, -5, r, -0.7, 0.7); ctx.set_line_width(6); setc(ctx, "#e8590c", max(0, 1 - r/200)); ctx.stroke()
    text(ctx, "35 kHz", -560, 110, 44, "#e8590c", OUT, 5)

def art_cold(ctx, t, d):
    for i, (n, lab) in enumerate((("1", "min"), ("10", "min"), ("1", "hour"))):
        x = -670 + i*130
        ctx.arc(x, -10, 55, 0, 2*math.pi); fs(ctx, ("#ffe066", "#74c0fc", "#ff8787")[i], 5)
        text(ctx, n, x, 8, 50, OUT, fam="Inter ExtraBold"); text(ctx, lab, x, 90, 28, "#495057", fam="Inter ExtraBold")

CARDS.update(dict(title25=c_title25,
    icefact=_fact("HOW THICK IS SAFE?", "on foot: at least 4\" of clear ice", "car: 9-10\" · snowy white ice: x2", "there is no 100% safe ice", art_ice),
    whistlefact=_fact("THE SILENT WHISTLE", "dogs hear up to ~45,000 Hz", "people only to ~20,000 Hz", "dog whistle ≈ 35,000 Hz", art_whistle),
    coldfact=_fact("FELL THROUGH? 1-10-1", "1 min: control your breathing", "10 min: kick flat, slide out", "~1 hour before hypothermia", art_cold)))

def c_question25(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHAT DO WE DO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("THE SAWMILL NOW", "#ff8787"), ("WARM NIKO FIRST", "#a5d8ff"), ("FOLLOW KANE", "#ffe066"))):
        x = -560 + i*560
        rrect(ctx, x - 260, -120, 520, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 40, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()
CARDS["question25"] = c_question25
