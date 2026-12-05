import math, random, cairo
import engine, scenes2, pastel, cards7, extra8
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky, far_city
from cards7 import card_bg, card
from extra8 import dog

PER = pastel.person

# ---------------------------------------------------------------- backgrounds
def bg_bridge(ctx):
    sky(ctx, "#a9c4cf", "#e6ecea", 700)
    rng = random.Random(4)
    for i in range(12):
        x = -300 + i*220; r_ = rng.randint(120, 200)
        ctx.arc(x, 620, r_, math.pi, 2*math.pi); fs(ctx, "#a6c49a" if i % 2 else "#93b688", 4)
    g = cairo.LinearGradient(0, 600, 0, 760); g.add_color_stop_rgb(0, *rgb("#8cc0d6")[:3]); g.add_color_stop_rgb(1, *rgb("#5f9cb8")[:3])
    ctx.rectangle(-400, 600, W+800, 200); ctx.set_source(g); ctx.fill()
    for i in range(10):
        line(ctx, -400 + (i*173) % 2000, 640 + i*12, -250 + (i*173) % 2000, 640 + i*12, 3, "#c5e3ef")
    # deck
    ctx.rectangle(-400, 760, W+800, 60); fs(ctx, "#b9b2a6", 6)
    ctx.rectangle(-400, 820, W+800, 400); setc(ctx, "#7e878a"); ctx.fill()
    for xx in range(-360, W+400, 260):
        rrect(ctx, xx, 930, 150, 14, 7); setc(ctx, "#f1f3f5"); ctx.fill()
    # railing
    line(ctx, -400, 690, W+400, 690, 12, OUT); line(ctx, -400, 690, W+400, 690, 6, "#d7d2c4")
    for xx in range(-400, W+400, 60):
        line(ctx, xx, 690, xx, 770, 6, "#a9a296")
    # suspension cables
    for x0 in (-200, 1400):
        line(ctx, x0+300, 120, x0+300, 770, 26, OUT); line(ctx, x0+300, 120, x0+300, 770, 16, "#c0617f")
        for k in range(-5, 6):
            line(ctx, x0+300, 140, x0+300 + k*110, 690, 3, "#8a8f96")

def car(ctx, x, y, col, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -90, 300, 90, 30); fs(ctx, col, 6)
    rrect(ctx, -90, -140, 180, 70, 24); fs(ctx, "#c8dbe3", 6)
    for wx in (-95, 95):
        ctx.arc(wx, 0, 32, 0, 2*math.pi); fs(ctx, "#3b3f45", 6)
    ctx.restore()

def bg_bridgecars(ctx):
    bg_bridge(ctx)
    for x, c_ in ((150, "#d9a3a3"), (520, "#a3c4d9"), (1450, "#c7b38f"), (1820, "#b3a3d9")):
        car(ctx, x, 900, c_)

def bg_farm(ctx):
    sky(ctx, "#b8d3df", "#eef2e6", 650)
    for i in range(8):
        ctx.arc(-200 + i*330, 660, 260, math.pi, 2*math.pi); fs(ctx, "#b5d39a" if i % 2 else "#a7c98a", 4)
    ctx.rectangle(-400, 640, W+800, 600); fs(ctx, "#c9d98f", 5)
    for i in range(12):
        line(ctx, -400, 700 + i*40, W+400, 680 + i*44, 3, "#b6c87c")
    # house
    rrect(ctx, 100, 380, 360, 300, 4); fs(ctx, "#efe3cf", 6)
    ctx.move_to(70, 390); ctx.line_to(280, 230); ctx.line_to(490, 390); ctx.close_path(); fs(ctx, "#8a6f73", 6)
    for wx in (150, 330):
        ctx.rectangle(wx, 440, 80, 80); fs(ctx, "#9fb7c3", 5)
        line(ctx, wx, 440, wx+80, 520, 3, OUT)
    ctx.rectangle(250, 560, 70, 120); fs(ctx, "#6c5a4e", 5)
    # barn
    ctx.move_to(1150, 700); ctx.line_to(1150, 380); ctx.line_to(1350, 230); ctx.line_to(1550, 380); ctx.line_to(1550, 700); ctx.close_path(); fs(ctx, "#c94c4c", 6)
    ctx.rectangle(1270, 520, 160, 180); fs(ctx, "#8f2f2f", 6)
    line(ctx, 1270, 520, 1430, 700, 5, "#f4f1ea"); line(ctx, 1430, 520, 1270, 700, 5, "#f4f1ea")
    ctx.rectangle(1300, 330, 100, 80); fs(ctx, "#f4f1ea", 5)
    # well
    ctx.save(); ctx.translate(760, 740); ctx.scale(1, 0.35); ctx.arc(0, 0, 90, 0, 2*math.pi); ctx.restore(); fs(ctx, "#a9a296", 5)
    ctx.rectangle(670, 740, 180, 100); fs(ctx, "#b9b2a6", 6)
    for yy in (770, 805):
        line(ctx, 675, yy, 845, yy, 3, "#8a8478")
    line(ctx, 680, 740, 680, 600, 10, OUT); line(ctx, 840, 740, 840, 600, 10, OUT)
    ctx.move_to(650, 610); ctx.line_to(760, 540); ctx.line_to(870, 610); ctx.close_path(); fs(ctx, "#8a6f73", 5)
    line(ctx, 760, 610, 760, 720, 3, OUT)
    # fence
    for xx in range(-400, W+400, 90):
        line(ctx, xx, 840, xx, 920, 8, "#a68a62")
    line(ctx, -400, 860, W+400, 860, 6, "#a68a62"); line(ctx, -400, 895, W+400, 895, 6, "#a68a62")

def bg_barn(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#b98a5e"); ctx.fill()
    for x in range(-400, W+400, 90):
        line(ctx, x, -400, x, 800, 4, "#9c7148")
    for x in range(-380, W+400, 270):
        line(ctx, x+40, -400, x+40, 800, 10, "#f6e7b5")
    ctx.rectangle(-400, 260, W+800, 26); fs(ctx, "#7a5536", 5)
    # hay bales
    rng = random.Random(9)
    for row in range(3):
        for i in range(-1, 9):
            x = i*230 + (row % 2)*110 - 40; y = 790 - (row+1)*120
            if row == 2 and (i % 3 == 0):
                continue
            if 700 < x < 1250 and row < 2:
                continue
            rrect(ctx, x, y, 220, 116, 14); fs(ctx, "#e8c86a", 5)
            for k in range(5):
                line(ctx, x+20, y+20+k*18, x+200, y+20+k*18, 2, "#cfae4f")
    ctx.rectangle(-400, 790, W+800, 400); fs(ctx, "#8a6f52", 5)
    # loft
    ctx.rectangle(-400, 150, 900, 30); fs(ctx, "#7a5536", 5)
    # trough
    rrect(ctx, 820, 720, 320, 80, 10); fs(ctx, "#8a8f96", 5)
    ctx.rectangle(835, 730, 290, 22); setc(ctx, "#74c0fc"); ctx.fill()

def bg_rail(ctx):
    sky(ctx, "#f2a97a", "#fbe3c3", 650)
    ctx.arc(1500, 560, 140, 0, 2*math.pi); setc(ctx, "#ffd8a8"); ctx.fill()
    for i in range(8):
        ctx.arc(-200 + i*330, 650, 200, math.pi, 2*math.pi); fs(ctx, "#c9a27f" if i % 2 else "#b8936f", 4)
    ctx.rectangle(-400, 640, W+800, 600); fs(ctx, "#c2a477", 5)
    # tracks
    ctx.rectangle(-400, 745, W+800, 40); fs(ctx, "#8a7a68", 4)
    for xx in range(-400, W+400, 50):
        rrect(ctx, xx, 740, 26, 50, 3); fs(ctx, "#6b5a48", 2)
    line(ctx, -400, 752, W+400, 752, 6, "#4a4f55"); line(ctx, -400, 778, W+400, 778, 6, "#4a4f55")
    # freight cars
    for i, c_ in enumerate(("#8f5a4a", "#5a7a8f", "#7a8f5a", "#8f7a4a", "#6a5a8f")):
        x = -300 + i*470
        rrect(ctx, x, 470, 440, 260, 8); fs(ctx, c_, 6)
        for k in range(1, 6):
            line(ctx, x + k*73, 480, x + k*73, 720, 3, "#00000033" if False else OUT)
        for wx in (x+80, x+360):
            ctx.arc(wx, 740, 34, 0, 2*math.pi); fs(ctx, "#3b3f45", 5)
    line(ctx, -400, 735, W+400, 735, 8, OUT)
    # road + crossing sign
    ctx.rectangle(-400, 840, W+800, 400); setc(ctx, "#7e878a"); ctx.fill()
    line(ctx, 160, 840, 160, 520, 10, OUT)
    for a in (0.6, -0.6):
        ctx.save(); ctx.translate(160, 520); ctx.rotate(a); rrect(ctx, -110, -18, 220, 36, 6); fs(ctx, "#ffffff", 5); ctx.restore()
    ctx.arc(160, 600, 22, 0, 2*math.pi); fs(ctx, "#e03131", 4)

engine.BGS.update(dict(bridge=bg_bridgecars, farm=bg_farm, barn=bg_barn, rail=bg_rail))

def fire(ctx, x, y, s, t):
    for i in range(7):
        ph = t*6 + i*1.3
        h = (120 + 50*math.sin(ph))*s; w = (60 + 15*math.cos(ph))*s
        xx = x + (i - 3)*45*s
        for k, c_ in enumerate(("#ff6b00", "#ffa94d", "#ffe066")):
            hh = h*(1 - k*0.3); ww = w*(1 - k*0.3)
            ctx.move_to(xx - ww/2, y); ctx.curve_to(xx - ww/2, y - hh*0.5, xx - ww*0.1, y - hh*0.7, xx, y - hh)
            ctx.curve_to(xx + ww*0.1, y - hh*0.7, xx + ww/2, y - hh*0.5, xx + ww/2, y); ctx.close_path()
            setc(ctx, c_, 0.9); ctx.fill()

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "fire":
        fire(ctx, fx[1], fx[2], fx[3], t)
    elif k == "steam":
        for i in range(7):
            tt = (t*0.6 + i/7) % 1
            ctx.arc(fx[1] + 40*math.sin(i*2 + t), fx[2] - tt*300, 40 + tt*70, 0, 2*math.pi); setc(ctx, "#ffffff", 0.7*(1-tt)); ctx.fill()
    elif k == "car":
        x = fx[1]
        if isinstance(x, tuple):
            x = lerp(x[0], x[1], min(1, t/d))
        car(ctx, x, fx[2], fx[3], fx[4] if len(fx) > 4 else 1.0)
    elif k == "eyes":
        if (t*2) % 1 < 0.85:
            for dx in (-25, 25):
                ctx.arc(fx[1] + dx, fx[2], 14, 0, 2*math.pi); setc(ctx, "#ff2d2d"); ctx.fill()
    elif k == "flashlight":
        a = 0.5 + 0.5*math.sin(t*9)
        ctx.arc(fx[1], fx[2], 30, 0, 2*math.pi); setc(ctx, "#fff3bf", 0.6 + 0.4*a); ctx.fill()
        ctx.move_to(fx[1], fx[2]); ctx.line_to(fx[1] - 500, fx[2] + 260); ctx.line_to(fx[1] - 500, fx[2] - 160); ctx.close_path()
        setc(ctx, "#fff3bf", 0.25*a); ctx.fill()
    elif k == "darkwell":
        ctx.rectangle(-500, -500, W+1000, H+1000); setc(ctx, "#8a8478"); ctx.fill()
        for yy in range(-500, H+500, 70):
            line(ctx, -500, yy, W+500, yy, 4, "#77705f")
        ctx.save(); ctx.translate(fx[1], fx[2]); ctx.scale(1, 1)
        ctx.arc(0, 0, 330, 0, 2*math.pi); setc(ctx, "#2b2a33"); ctx.fill()
        ctx.arc(0, 0, 330, 0, 2*math.pi); ctx.set_line_width(60); setc(ctx, "#a9a296"); ctx.stroke(); ctx.restore()
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title9(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "farm"); ctx.restore()
    setc(ctx, "#1e2a33", 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 9", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE FARM", 0, 125, 100, "#ffffff", OUT, 14)
    rrect(ctx, -360, 175, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, OUT); ctx.stroke()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 225, 44, "#ffffff")
    ctx.restore()

def c_shadow(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "FIND NORTH WITH A STICK")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.save(); ctx.translate(0, 60); ctx.scale(1, 0.4); ctx.arc(0, 0, 520, 0, 2*math.pi); ctx.restore(); fs(ctx, "#d8e8c4", 5)
    line(ctx, 0, 60, 0, -170, 12, "#8a5a32")
    fr = P(t, d, 0.05, 0.7)
    a = lerp(-0.35, 0.35, fr)
    sx, sy = 380*math.sin(a + math.pi/2 + 0.0) * -1, 60 - 80*math.cos(a)
    line(ctx, 0, 60, -380*math.cos(a), 60 + 90*math.sin(a), 14, "#00000022" if False else "#6c757d")
    p1 = (-380*math.cos(-0.35), 60 + 90*math.sin(-0.35))
    ctx.arc(*p1, 22, 0, 2*math.pi); fs(ctx, "#adb5bd", 4); text(ctx, "1 = WEST", p1[0], p1[1] - 40, 34, "#c92a2a", fam="Inter ExtraBold")
    if fr > 0.95:
        p2 = (-380*math.cos(0.35), 60 + 90*math.sin(0.35))
        ctx.arc(*p2, 22, 0, 2*math.pi); fs(ctx, "#adb5bd", 4); text(ctx, "2 = EAST", p2[0], p2[1] + 60, 34, "#2b8a3e", fam="Inter ExtraBold")
    text(ctx, "wait ~15 min", 330, -150, 44, OUT, fam="Inter ExtraBold")
    if t/d > 0.6:
        text(ctx, "1 on your LEFT, 2 on your RIGHT", 300, 180, 34, OUT, fam="Inter ExtraBold")
        text(ctx, "= you face NORTH", 300, 240, 44, "#2b8a3e")
    ctx.restore()

def c_radiator(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "NEVER OPEN A HOT RADIATOR")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -520, -160, 420, 320, 20); fs(ctx, "#adb5bd", 6)
    for i in range(9):
        line(ctx, -500, -130 + i*34, -120, -130 + i*34, 4, "#868e96")
    rrect(ctx, -350, -220, 80, 60, 10); fs(ctx, "#ffd43b", 5)
    if t/d > 0.3:
        for i in range(6):
            tt = (t*0.8 + i/6) % 1
            ctx.arc(-310 + 30*math.sin(i), -230 - tt*220, 30 + tt*50, 0, 2*math.pi); setc(ctx, "#ffffff", 0.9*(1-tt)); ctx.fill()
        text(ctx, "BOILING SPRAY", -310, 230, 40, "#c92a2a", fam="Inter ExtraBold")
    text(ctx, "it's under PRESSURE", 300, -100, 46, "#c92a2a", fam="Inter ExtraBold")
    text(ctx, "wait until it cools", 300, 0, 44, OUT, fam="Inter ExtraBold")
    text(ctx, "cap cool to the touch = OK", 300, 100, 38, "#2b8a3e", fam="Inter ExtraBold")
    ctx.restore()

def c_hay(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WET HAY CAN CATCH FIRE BY ITSELF")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -560, -60, 360, 190, 20); fs(ctx, "#e8c86a", 6)
    for i in range(6):
        line(ctx, -540, -30 + i*28, -220, -30 + i*28, 3, "#cfae4f")
    rng = random.Random(2)
    for i in range(12):
        x = rng.uniform(-530, -230); y = rng.uniform(-40, 110)
        ctx.arc(x + 4*math.sin(t*5 + i), y, 7, 0, 2*math.pi); setc(ctx, "#94d82d"); ctx.fill()
    text(ctx, "bacteria = heat", -380, -100, 36, "#2b8a3e", fam="Inter ExtraBold")
    fr = P(t, d, 0.1, 0.8)
    rrect(ctx, -60, -200, 60, 360, 30); fs(ctx, "#ffffff", 5)
    rrect(ctx, -45, 160 - 340*fr, 30, 340*fr, 15); setc(ctx, "#e03131"); ctx.fill()
    for i, (lbl, y) in enumerate((("55°C", 80), ("70°C", -20), ("80°C+  DANGER", -140))):
        text(ctx, lbl, 220, y, 40, "#c92a2a" if i == 2 else OUT, fam="Inter ExtraBold")
    if fr > 0.9:
        fire(ctx, -380, -60, 0.8, t)
    ctx.restore()

def c_note9(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "ON THE FRIDGE", 1300, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    for i in range(14):
        x = -520 + (i % 7)*90; y = -200 + (i//7)*100
        rrect(ctx, x, y, 80, 80, 6); fs(ctx, "#ffffff", 3)
        text(ctx, str(i+1), x+40, y+52, 34, OUT, fam="Inter ExtraBold")
        if i < 3:
            line(ctx, x+8, y+8, x+72, y+72, 6, "#e03131"); line(ctx, x+72, y+8, x+8, y+72, 6, "#e03131")
    if t/d > 0.4:
        text(ctx, "THEY COME AT NIGHT.", 300 - 120, 120, 60, "#c92a2a")
        text(ctx, "STAY IN THE LIGHT.", 300 - 120, 200, 60, "#c92a2a")
    ctx.restore()

def c_question9(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "SHOULD WE TRUST HIM?", 0, -230, 90, "#ffffff", OUT, 12)
    rrect(ctx, -560, -120, 500, 200, 40); fs(ctx, "#8ce99a", 8); text(ctx, "YES", -310, 20, 110, OUT)
    rrect(ctx, 60, -120, 500, 200, 40); fs(ctx, "#ff8787", 8); text(ctx, "NO", 310, 20, 110, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title9=c_title9, shadow=c_shadow, radiator=c_radiator, hay=c_hay, question9=c_question9, note9=c_note9))
