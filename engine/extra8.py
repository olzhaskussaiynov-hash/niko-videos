import math, random, cairo
import engine, scenes2, pastel, cards7
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky, far_city, ground
from cards7 import card_bg, card

PER = pastel.person

# ---------------------------------------------------------------- backgrounds
def pumps(ctx, xs, dead=True):
    for x in xs:
        rrect(ctx, x-60, 560, 120, 240, 14); fs(ctx, "#e8e1d3", 6)
        rrect(ctx, x-42, 590, 84, 60, 8); fs(ctx, "#3b4148" if dead else "#8ce99a", 4)
        if not dead:
            text(ctx, "0.00", x, 630, 26, OUT, fam="Inter ExtraBold")
        rrect(ctx, x-50, 670, 100, 30, 6); fs(ctx, "#e03131", 4)
        line(ctx, x+60, 650, x+90, 700, 8, OUT); line(ctx, x+90, 700, x+90, 760, 8, OUT)
        rrect(ctx, x-70, 795, 140, 20, 6); fs(ctx, "#bfc5c2", 4)

def bg_gas(ctx):
    sky(ctx, "#a9c4cf", "#e3e9e6"); far_city(ctx, 21, 640, "#c3d0d2", "#b0c0c3")
    # shop
    rrect(ctx, 1260, 420, 640, 380, 6); fs(ctx, "#efe7d6", 6)
    ctx.rectangle(1260, 420, 640, 70); fs(ctx, "#f2c14e", 6); text(ctx, "MINI MART", 1580, 472, 46, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(1300, 540, 360, 200); fs(ctx, "#b7cfd6", 5)
    ctx.rectangle(1720, 560, 130, 240); fs(ctx, "#6c7f8a", 5)
    # canopy
    for x in (260, 980):
        rrect(ctx, x, 360, 30, 440, 6); fs(ctx, "#d9d9d9", 5)
    rrect(ctx, 160, 300, 960, 70, 10); fs(ctx, "#e03131", 6)
    text(ctx, "GAS", 640, 352, 50, "#ffffff", fam="Inter ExtraBold")
    ground(ctx)
    pumps(ctx, (470, 800))
    # tall price sign
    line(ctx, 80, 800, 80, 300, 14, OUT); rrect(ctx, 0, 140, 160, 170, 12); fs(ctx, "#ffffff", 6)
    text(ctx, "3.99", 80, 210, 44, "#e03131", fam="Inter ExtraBold"); text(ctx, "4.29", 80, 280, 44, "#e03131", fam="Inter ExtraBold")
    # underground tank cap
    ctx.save(); ctx.translate(640, 860); ctx.scale(1, 0.35); ctx.arc(0, 0, 48, 0, 2*math.pi); ctx.restore(); fs(ctx, "#ffd43b", 5)

def bg_minimart(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#f1ece0"); ctx.fill()
    for i in range(-2, 7):
        x = i*340 + 40
        rrect(ctx, x, 200, 300, 560, 6); fs(ctx, "#e4dccb", 5)
        for r_ in range(4):
            y = 260 + r_*125
            ctx.rectangle(x, y+70, 300, 12); fs(ctx, "#c2b8a3", 4)
            rng = random.Random(i*13 + r_)
            for b in range(5):
                bx = x + 16 + b*56; bh = rng.randint(40, 68); c_ = rng.choice(["#ff8a3d", "#f2c14e", "#74c0fc", "#e03131", "#8ce99a", "#c0617f"])
                rrect(ctx, bx, y+70-bh, 44, bh, 5); fs(ctx, c_, 3)
    ctx.rectangle(-400, 790, W+800, 400); fs(ctx, "#d7d0c0", 5)
    for xx in range(-400, W+400, 140):
        line(ctx, xx, 790, xx-70, H+300, 3, "#c5bdab")
    rrect(ctx, 700, 90, 520, 80, 16); fs(ctx, "#f2c14e", 5); text(ctx, "MINI MART", 960, 146, 46, "#ffffff", fam="Inter ExtraBold")
    # fridge on right
    rrect(ctx, 1560, 220, 330, 570, 10); fs(ctx, "#cfe6ee", 6)
    for yy in (330, 450, 570, 690):
        line(ctx, 1570, yy, 1880, yy, 4, "#9fc3d1")

def bg_carwash(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#cdd9e0"); ctx.fill()
    for i in range(-1, 8):
        x = i*300
        ctx.rectangle(x, 120, 280, 40); fs(ctx, "#5aa9b5", 5)
    ctx.rectangle(-400, 790, W+800, 400); fs(ctx, "#9aa3a7", 5)
    for yy in (840, 900, 960):
        line(ctx, -400, yy, W+400, yy, 3, "#b9c1c4")
    text(ctx, "CAR WASH", 960, 100, 60, "#5aa9b5", OUT, 8)

def brushes(ctx, t, spin):
    for x in (420, 1500):
        rrect(ctx, x-20, 160, 40, 640, 10); fs(ctx, "#868e96", 5)
        for k in range(14):
            y = 190 + k*44
            off = math.sin(t*spin*8 + k)*30*min(1, spin)
            ctx.save(); ctx.translate(x + off, y); ctx.scale(1, 0.35)
            ctx.arc(0, 0, 110, 0, 2*math.pi); ctx.restore()
            fs(ctx, "#4dabf7" if k % 2 else "#e64980", 4)

def bg_forest(ctx):
    sky(ctx, "#f3d5b5", "#f8ecd8", 700)
    rng = random.Random(30)
    for layer, (col, y0, sc) in enumerate((("#a9c6a0", 640, 0.8), ("#8fb486", 700, 1.0), ("#759f6c", 760, 1.25))):
        for i in range(16):
            x = -300 + i*170 + rng.randint(-40, 40)
            h = rng.randint(220, 320)*sc
            ctx.move_to(x, y0 - h); ctx.line_to(x - 70*sc, y0); ctx.line_to(x + 70*sc, y0); ctx.close_path(); fs(ctx, col, 4)
    ctx.rectangle(-400, 760, W+800, 100); fs(ctx, "#9cc27a", 5)
    ctx.rectangle(-400, 840, W+800, 400); setc(ctx, "#7e878a"); ctx.fill()
    for xx in range(-360, W+400, 260):
        rrect(ctx, xx, 940, 150, 14, 7); setc(ctx, "#f1f3f5"); ctx.fill()

engine.BGS.update(dict(gas=bg_gas, minimart=bg_minimart, carwash=bg_carwash, forest=bg_forest))

# ---------------------------------------------------------------- props
def dog(ctx, x, y, s=1.0, f=1, ph=0.0, mood="happy", run=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s)
    lo = 5
    sw = math.sin(ph*(14 if run else 6))
    # tail
    ctx.save(); ctx.translate(-70, -95); ctx.rotate(-0.8 + 0.4*sw)
    rrect(ctx, -10, -60, 20, 64, 10); fs(ctx, "#c48a54", lo); ctx.restore()
    # legs
    for i, lx in enumerate((-55, -30, 40, 65)):
        a = (0.5*sw*(1 if i % 2 else -1)) if run else 0
        ctx.save(); ctx.translate(lx, -60); ctx.rotate(a)
        rrect(ctx, -10, 0, 20, 60, 9); fs(ctx, "#b07a46", lo); ctx.restore()
    # body
    ctx.save(); ctx.translate(0, -90); ctx.scale(1, 0.55); ctx.arc(0, 0, 95, 0, 2*math.pi); ctx.restore(); fs(ctx, "#d9a066", lo)
    ctx.save(); ctx.translate(-10, -86); ctx.scale(1, 0.5); ctx.arc(0, 0, 50, 0, math.pi); ctx.restore(); setc(ctx, "#f1d3a8"); ctx.fill()
    # collar + tag
    rrect(ctx, 52, -132, 22, 46, 8); fs(ctx, "#e03131", 4)
    ctx.arc(70, -84, 11, 0, 2*math.pi); fs(ctx, "#ffd43b", 3)
    # head
    hy = -160 + (4*sw if run else 0)
    ctx.arc(95, hy, 52, 0, 2*math.pi); fs(ctx, "#d9a066", lo)
    ctx.save(); ctx.translate(140, hy+18); ctx.scale(1.2, 0.8); ctx.arc(0, 0, 26, 0, 2*math.pi); ctx.restore(); fs(ctx, "#f1d3a8", lo)
    ctx.arc(162, hy+8, 10, 0, 2*math.pi); setc(ctx, OUT); ctx.fill()
    # ear
    ctx.save(); ctx.translate(70, hy-30); ctx.rotate(0.5 + (0.2*sw if mood == "happy" else 0))
    ctx.move_to(0, 0); ctx.curve_to(-30, 20, -30, 70, -5, 80); ctx.curve_to(15, 60, 20, 20, 0, 0); fs(ctx, "#8a5a32", lo); ctx.restore()
    # eye
    ctx.arc(108, hy-10, 11, 0, 2*math.pi); fs(ctx, "#ffffff", 4)
    ctx.arc(111, hy-10, 6, 0, 2*math.pi); setc(ctx, OUT); ctx.fill()
    if mood == "bark":
        ctx.move_to(130, hy+32); ctx.line_to(170, hy+30); ctx.line_to(150, hy+50); ctx.close_path(); fs(ctx, "#8a3b3b", 4)
    elif mood == "scared":
        line(ctx, 95, hy-30, 120, hy-24, 5, OUT)
    else:
        ctx.arc(150, hy+36, 10, 0, math.pi); fs(ctx, "#ff8fa3", 3)
    ctx.restore()

def jerrycan(ctx, x, y, s=1.0, col="#e03131"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -45, -120, 90, 120, 12); fs(ctx, col, 5)
    rrect(ctx, -30, -150, 40, 30, 8); fs(ctx, col, 5)
    rrect(ctx, 14, -146, 18, 26, 4); fs(ctx, "#ffd43b", 4)
    line(ctx, -30, -90, 30, -30, 4, "#2b2a33"); line(ctx, 30, -90, -30, -30, 4, "#2b2a33")
    ctx.restore()

def hose(ctx, x0, y0, x1, y1):
    ctx.move_to(x0, y0); ctx.curve_to(x0, y0+120, x1, y1-120, x1, y1)
    ctx.set_line_width(18); setc(ctx, OUT); ctx.stroke_preserve(); ctx.set_line_width(10); setc(ctx, "#69db7c"); ctx.stroke()

_held = engine.draw_held
def draw_held(ctx, hold, x, y, s, f):
    if hold == "can":
        jerrycan(ctx, x, y + 70*s, 0.55*s)
    else:
        _held(ctx, hold, x, y, s, f)
engine.draw_held = draw_held

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "dog":   # ("dog", x or (x0,x1), y, s, f, mood, run)
        x = fx[1]
        if isinstance(x, tuple):
            x = lerp(x[0], x[1], ease(min(1, t/d)))
        dog(ctx, x, fx[2], fx[3], fx[4], t, fx[5], fx[6] if len(fx) > 6 else False)
    elif k == "can":
        jerrycan(ctx, fx[1], fx[2], fx[3] if len(fx) > 3 else 1.0, fx[4] if len(fx) > 4 else "#e03131")
    elif k == "hose":
        hose(ctx, *fx[1:5])
    elif k == "brushes":
        brushes(ctx, t, fx[1])
    elif k == "gauge":   # fuel gauge ("gauge", x, y, v0, v1)
        x, y = fx[1], fx[2]; v = lerp(fx[3], fx[4], min(1, t/d))
        ctx.arc(x, y, 110, math.pi, 2*math.pi); ctx.close_path(); fs(ctx, "#ffffff", 7)
        text(ctx, "E", x-80, y-15, 36, "#e03131", fam="Inter ExtraBold"); text(ctx, "F", x+80, y-15, 36, OUT, fam="Inter ExtraBold")
        a = math.pi + v*math.pi
        line(ctx, x, y, x + 90*math.cos(a), y + 90*math.sin(a), 8, "#e03131")
        ctx.arc(x, y, 12, 0, 2*math.pi); setc(ctx, OUT); ctx.fill()
    elif k == "cloud":
        for i in range(8):
            a = i*0.8 + t; r = 60 + 30*math.sin(t*2 + i)
            ctx.arc(fx[1] + 90*math.cos(a), fx[2] + 60*math.sin(a), r, 0, 2*math.pi); setc(ctx, "#ffffff", 0.85); ctx.fill()
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

def ease(x):
    return x*x*(3 - 2*x)

# ---------------------------------------------------------------- cards
def c_title8(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "gas"); ctx.restore()
    setc(ctx, "#1e2a33", 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 8", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE GAS STATION", 0, 125, 100, "#ffffff", OUT, 14)
    rrect(ctx, -360, 175, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, OUT); ctx.stroke()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 225, 44, "#ffffff")
    ctx.restore()

def c_pumps(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "NO POWER = NO FUEL")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.rectangle(-600, 40, 1200, 14); fs(ctx, "#8e9799", 4)
    rrect(ctx, -400, -230, 120, 260, 14); fs(ctx, "#e8e1d3", 6); rrect(ctx, -380, -200, 80, 56, 8); fs(ctx, "#3b4148", 4)
    line(ctx, -280, -120, -180, -120, 6, "#e03131"); text(ctx, "electric pump", -340, -260, 34, "#c92a2a", fam="Inter ExtraBold")
    # underground tank
    rrect(ctx, -100, 110, 600, 150, 75); fs(ctx, "#ffd43b", 6)
    fr = 0.5 + 0.05*math.sin(t*2)
    text(ctx, "UNDERGROUND TANK", 200, 200, 40, OUT, fam="Inter ExtraBold")
    line(ctx, 200, 40, 200, 110, 10, OUT)
    text(ctx, "thousands of liters", 200, 300, 34, "#2b8a3e", fam="Inter ExtraBold")
    ctx.restore()

def c_static(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "STATIC SPARK + FUEL VAPOR = FIRE")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    PER(ctx, -330, 200, 0.75, "niko", "reach", "determined", 1, ph=t*2)
    rrect(ctx, -180, -120, 80, 200, 10); fs(ctx, "#adb5bd", 5)
    text(ctx, "METAL", -140, 130, 30, OUT, fam="Inter ExtraBold")
    if (t*3) % 1 < 0.5:
        for a in range(6):
            line(ctx, -195, -40, -195 + 40*math.cos(a), -40 + 40*math.sin(a), 5, "#ffd43b")
    text(ctx, "1. touch metal first", 300, -100, 44, "#2b8a3e", fam="Inter ExtraBold")
    text(ctx, "2. then the nozzle", 300, -30, 44, "#2b8a3e", fam="Inter ExtraBold")
    text(ctx, "it's the VAPOR that burns", 300, 120, 38, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_nose(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "A DOG'S NOSE")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    dog(ctx, -380, 200, 1.1, 1, t, "happy")
    fr = P(t, d, 0.1, 0.6)
    rrect(ctx, 0, -180, 520*fr, 70, 14); fs(ctx, "#f2c14e", 5)
    text(ctx, "DOG: up to 300 million", 260, -210, 40, OUT, fam="Inter ExtraBold")
    rrect(ctx, 0, 0, 12, 70, 6); fs(ctx, "#74c0fc", 4)
    text(ctx, "HUMAN: about 6 million", 260, -20, 40, OUT, fam="Inter ExtraBold")
    text(ctx, "smell receptors", 260, 170, 40, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_stale(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "GASOLINE GOES BAD")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    jerrycan(ctx, -400, 150, 1.6)
    for i, (m, col) in enumerate((("0", "#2b8a3e"), ("3", "#f08c00"), ("6", "#e03131"))):
        x = -60 + i*230
        ctx.arc(x, -40, 85, 0, 2*math.pi); fs(ctx, "#ffffff", 6)
        text(ctx, m, x, -20, 80, col); text(ctx, "months", x, 80, 30, OUT, fam="Inter ExtraBold")
    text(ctx, "regular gas lasts about 3 to 6 months", 170, 200, 38, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_question8(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "WHAT'S THE DOG'S NAME?", 0, -230, 80, "#ffffff", OUT, 12)
    dog(ctx, -380, 160, 1.3, 1, t, "happy")
    rrect(ctx, -60, -110, 560, 200, 40); fs(ctx, "#ffffff", 8)
    text(ctx, "B _ _ _ _ _ _", 220, 30, 90, "#2b8a3e")
    text(ctx, "7 LETTERS — WRITE YOUR GUESS", 0, 260, 50, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title8=c_title8, pumps=c_pumps, static=c_static, nose=c_nose, stale=c_stale, question8=c_question8))
