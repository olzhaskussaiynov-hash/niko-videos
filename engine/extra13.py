import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra8 import dog
from extra12 import pine, snowground, snow

# ---------------------------------------------------------------- backgrounds
def bg_porch(ctx):           # looking out from under the porch
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#e9eef2"); ctx.fill()
    sky(ctx, "#b9c9d6", "#e8eef3", 500)
    for i in range(12): pine(ctx, -200 + i*200, 520, 240, "#7fa08f")
    snowground(ctx, 520, "#f4f7fa")
    # porch boards above
    ctx.rectangle(-400, -400, W+800, 600); setc(ctx, "#5a3e2b"); ctx.fill()
    for x in range(-400, W+400, 150):
        line(ctx, x, -400, x, 200, 5, "#3e2a1d")
    ctx.rectangle(-400, 180, W+800, 40); setc(ctx, "#3e2a1d"); ctx.fill()
    # posts + lattice on the sides
    for x in (60, 1860):
        rrect(ctx, x - 30, 200, 60, 900, 6); fs(ctx, "#5a3e2b", 5)
    ctx.rectangle(-400, 900, W+800, 600); setc(ctx, "#d7e0e8"); ctx.fill()
    for x in range(-400, W+400, 90):
        ctx.save(); ctx.translate(x, 990); ctx.scale(1, 0.25); ctx.arc(0, 0, 60, 0, 2*math.pi); ctx.restore(); setc(ctx, "#c3cfd9"); ctx.fill()

def bg_cabinback(ctx):
    sky(ctx, "#a9bccc", "#e3eaf0", 600)
    for i in range(14): pine(ctx, -200 + i*170, 600, 260, "#6f9481")
    ctx.rectangle(200, 260, 1500, 600); fs(ctx, "#9c6b4a", 7)
    for y in range(280, 860, 44): line(ctx, 200, y, 1700, y, 4, "#7f5236")
    rrect(ctx, 1240, 430, 240, 190, 6); fs(ctx, "#ffd8a8", 7)
    line(ctx, 1360, 430, 1360, 620, 6, OUT); line(ctx, 1240, 525, 1480, 525, 6, OUT)
    rrect(ctx, 520, 520, 150, 330, 8); fs(ctx, "#6b4430", 7)        # back door
    ctx.arc(650, 690, 9, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
    for r in range(5):                                             # woodpile
        for c in range(6 - r % 2):
            x = 820 + c*72 + (36 if r % 2 else 0); y = 830 - r*58
            ctx.arc(x, y, 30, 0, 2*math.pi); fs(ctx, "#c69c6d", 4)
            ctx.arc(x, y, 12, 0, 2*math.pi); ctx.set_line_width(3); setc(ctx, "#8c6239"); ctx.stroke()
    ctx.rectangle(800, 520, 470, 16); setc(ctx, "#ffffff"); ctx.fill()
    snowground(ctx, 850)

def bg_ravine(ctx):
    sky(ctx, "#9fb3c6", "#dde6ee", 420)
    for i in range(10): pine(ctx, 1000 + i*130, 420, 180, "#7fa08f")
    ctx.move_to(-400, 520); ctx.line_to(700, 520); ctx.line_to(1900, 1200); ctx.line_to(-400, 1200); ctx.close_path(); fs(ctx, "#f4f7fa", 6)
    # the slope from top-right
    ctx.move_to(800, 140); ctx.line_to(W+400, 100); ctx.line_to(W+400, 900); ctx.line_to(1300, 760); ctx.close_path(); fs(ctx, "#e6edf2", 6)
    for i in range(6): line(ctx, 900 + i*150, 200 + i*40, 1100 + i*150, 330 + i*60, 3, "#cdd8e1")
    ctx.move_to(-400, 1000); ctx.line_to(600, 940); ctx.line_to(800, 1300); ctx.line_to(-400, 1300); ctx.close_path(); fs(ctx, "#8d99a6", 6)   # cliff edge rock
    for i in range(7): pine(ctx, -200 + i*140, 620, 200, "#5f8a74")

def bg_skilift(ctx):
    sky(ctx, "#6f7fa3", "#f0b99a", 650)
    ctx.move_to(-400, 700); ctx.line_to(1100, 200); ctx.line_to(W+400, 640); ctx.line_to(W+400, 1300); ctx.line_to(-400, 1300); ctx.close_path(); fs(ctx, "#eef2f6", 6)
    line(ctx, 200, 300, 1700, 120, 4, OUT)                         # cable
    for x in (500, 1000, 1450):
        y = 300 - (x - 200)*0.12
        line(ctx, x, y, x, y + 110, 4, OUT); rrect(ctx, x - 50, y + 110, 100, 22, 6); fs(ctx, "#e03131", 4)
    rrect(ctx, 260, 560, 520, 300, 10); fs(ctx, "#c2a477", 7)        # lift hut
    ctx.move_to(230, 570); ctx.line_to(520, 420); ctx.line_to(810, 570); ctx.close_path(); fs(ctx, "#4c6ef5", 7)
    rrect(ctx, 330, 640, 140, 110, 6); fs(ctx, "#2b2a33", 5)
    text(ctx, "LIFT 3", 620, 690, 44, "#2b2a33", fam="Inter ExtraBold")
    for i in range(6): pine(ctx, 1150 + i*140, 780, 220, "#5f8a74")
    snowground(ctx, 860)

def bg_snowcave(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#a9c7dc"); ctx.fill()
    g = cairo.RadialGradient(W/2, 700, 80, W/2, 700, 1100)
    g.add_color_stop_rgb(0, 0.93, 0.96, 0.99); g.add_color_stop_rgb(1, 0.55, 0.68, 0.80)
    ctx.save(); ctx.translate(W/2, 900); ctx.scale(1.6, 1.0); ctx.arc(0, 0, 820, math.pi, 2*math.pi); ctx.restore(); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(1650, 860); ctx.scale(1, 0.9); ctx.arc(0, 0, 160, math.pi, 2*math.pi); ctx.restore(); setc(ctx, "#1d2a3a"); ctx.fill()
    ctx.rectangle(-400, 860, W+800, 400); fs(ctx, "#dce8f1", 5)
    rng = random.Random(5)
    for i in range(30):
        x = rng.uniform(200, 1700); y = rng.uniform(200, 800)
        ctx.arc(x, y, rng.uniform(8, 22), 0, 2*math.pi); setc(ctx, "#ffffff", 0.35); ctx.fill()

def bg_wallout(ctx):
    sky(ctx, "#f3b391", "#fde7d2", 500)
    ctx.rectangle(-400, 150, W+800, 690); fs(ctx, "#a9a298", 7)
    for y in range(190, 840, 70): line(ctx, -400, y, W+400, y, 3, "#948d82")
    for x in range(-400, W+400, 40):
        ctx.arc(x, 152, 18, math.pi, 2*math.pi); ctx.set_line_width(3); setc(ctx, "#495057"); ctx.stroke()
    ctx.rectangle(-400, 142, W+800, 14); setc(ctx, "#ffffff"); ctx.fill()
    ctx.arc(700, 800, 110, math.pi, 2*math.pi); ctx.line_to(810, 840); ctx.line_to(590, 840); ctx.close_path(); fs(ctx, "#6c757d", 6)   # welded shut
    for i in range(7): line(ctx, 610 + i*30, 700, 620 + i*30, 840, 4, "#ff922b")
    text(ctx, "WELDED", 700, 640, 40, "#e03131", fam="Inter ExtraBold")
    rrect(ctx, 1300, 420, 360, 420, 10); fs(ctx, "#6c757d", 7)        # main gate
    line(ctx, 1480, 420, 1480, 840, 6, OUT)
    text(ctx, "MAIN GATE", 1480, 400, 42, "#2b2a33", fam="Inter ExtraBold")
    snowground(ctx, 840)

engine.BGS.update(dict(porch=bg_porch, cabinback=bg_cabinback, ravine=bg_ravine, skilift=bg_skilift, snowcave=bg_snowcave, wallout=bg_wallout))

# ---------------------------------------------------------------- fx
def snowmobile(ctx, x, y, s=1.0, f=1, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s)
    line(ctx, -260, 30, 240, 30, 12, OUT); ctx.arc(250, 10, 22, -math.pi/2, math.pi/2); ctx.set_line_width(12); setc(ctx, OUT); ctx.stroke()
    ctx.move_to(-220, -10); ctx.line_to(200, -10); ctx.line_to(260, -70); ctx.line_to(120, -110); ctx.line_to(-200, -90); ctx.close_path(); fs(ctx, "#e03131", 7)
    rrect(ctx, -200, -130, 260, 40, 16); fs(ctx, "#2b2a33", 5)
    line(ctx, 120, -110, 170, -190, 8, OUT); line(ctx, 140, -200, 210, -180, 8, OUT)
    ctx.restore()

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "boots":        # ("boots", x0, x1, y) Carter's boots walking across
        fr = P(t, d, 0, 1); x = fx[1] + (fx[2] - fx[1])*fr; y = fx[3]
        for i, dx in enumerate((-60, 60)):
            lift = max(0, math.sin(t*7 + i*math.pi))*25
            rrect(ctx, x + dx - 55, y - 220 - lift, 90, 200, 20); fs(ctx, "#495057", 6)
            rrect(ctx, x + dx - 70, y - 40 - lift, 130, 60, 22); fs(ctx, "#2b2a33", 6)
    elif k == "snowball":   # ("snowball", x0, y0, x1, y1)
        fr = P(t, d, 0.05, 0.7); x = fx[1] + (fx[3] - fx[1])*fr; y = fx[2] + (fx[4] - fx[2])*fr - math.sin(fr*math.pi)*300
        ctx.arc(x, y, 26, 0, 2*math.pi); fs(ctx, "#ffffff", 5)
    elif k == "sled":       # ("sled", x, y, s, f)
        snowmobile(ctx, fx[1], fx[2], fx[3], fx[4], t)
    elif k == "sledmove":   # ("sledmove", x0, x1, y, s, f)
        fr = P(t, d, 0, 1); snowmobile(ctx, fx[1] + (fx[2] - fx[1])*fr, fx[3], fx[4], fx[5], t)
    elif k == "speed":      # speed lines
        rng = random.Random(int(t*12))
        for i in range(26):
            y = rng.uniform(80, H - 80); x = rng.uniform(-200, W); L_ = rng.uniform(200, 600)
            line(ctx, x, y, x + L_, y, rng.uniform(3, 8), "#ffffff")
    elif k == "aval":       # ("aval", fr0) white wave rushing down from top-right
        fr = P(t, d, fx[1] if len(fx) > 1 else 0, 1)
        rng = random.Random(9)
        for i in range(40):
            a = rng.uniform(0, 1); x = W + 300 - fr*(1700 + a*600); y = 80 + a*800 + fr*300
            r = rng.uniform(80, 220)
            ctx.arc(x + rng.uniform(-100, 100), y, r, 0, 2*math.pi); setc(ctx, "#ffffff", 0.92); ctx.fill()
    elif k == "cageopen":   # ("cageopen", x, y) cage with the door open, cut lock on the floor
        x, y = fx[1], fx[2]
        rrect(ctx, x - 150, y - 200, 300, 200, 8); ctx.set_line_width(8); setc(ctx, "#495057"); ctx.stroke()
        for xx in range(int(x - 120), int(x + 150), 40): line(ctx, xx, y - 200, xx, y, 6, "#495057")
        ctx.move_to(x + 150, y - 200); ctx.line_to(x + 300, y - 240); ctx.line_to(x + 300, y - 40); ctx.line_to(x + 150, y); ctx.close_path(); ctx.set_line_width(7); setc(ctx, "#495057"); ctx.stroke()
        rrect(ctx, x + 340, y - 40, 50, 40, 8); fs(ctx, "#fab005", 4)
    elif k == "padlock":    # ("padlock", x, y)
        x, y = fx[1], fx[2]
        ctx.arc(x, y - 40, 40, math.pi, 2*math.pi); ctx.set_line_width(14); setc(ctx, "#868e96"); ctx.stroke()
        rrect(ctx, x - 60, y - 40, 120, 100, 14); fs(ctx, "#fab005", 6)
    elif k == "cutters":    # ("cutters", x, y) bolt cutters
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4)
        line(ctx, -260, -20, 40, -10, 18, "#e03131"); line(ctx, -260, 20, 40, 10, 18, "#e03131")
        line(ctx, 40, -10, 160, -4, 14, "#495057"); line(ctx, 40, 10, 160, 4, 14, "#495057")
        ctx.restore()
    elif k == "heli":       # ("heli", x, y, s) helicopter silhouette
        x, y, s = fx[1], fx[2], fx[3]
        ctx.save(); ctx.translate(x + math.sin(t*0.8)*20, y); ctx.scale(s, s)
        ctx.save(); ctx.scale(1, 0.55); ctx.arc(0, 0, 120, 0, 2*math.pi); ctx.restore(); fs(ctx, "#343a40", 6)
        line(ctx, 100, 0, 330, -20, 24, "#343a40"); line(ctx, 320, -60, 340, 20, 10, "#343a40")
        line(ctx, -60, 80, 120, 80, 8, "#343a40")
        a = (t*25) % (2*math.pi)
        line(ctx, -260*math.cos(a), -80, 260*math.cos(a), -80, 8, "#343a40"); line(ctx, 0, -66, 0, -80, 8, "#343a40")
        ctx.restore()
    elif k == "radio":      # ("radio", x, y) a handheld radio glowing
        x, y = fx[1], fx[2]
        rrect(ctx, x - 50, y - 100, 100, 200, 18); fs(ctx, "#2b2a33", 6)
        line(ctx, x + 25, y - 100, x + 25, y - 200, 8, OUT)
        rrect(ctx, x - 32, y - 70, 64, 50, 8); setc(ctx, "#8ce99a", 0.6 + 0.4*abs(math.sin(t*6))); ctx.fill()
        for i in range(3):
            ctx.arc(x + 80, y - 120, 30 + i*24 + (t*40 % 24), -0.8, 0.8); ctx.set_line_width(5); setc(ctx, "#8ce99a", 0.7); ctx.stroke()
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title13(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "cabin"); ctx.restore()
    snow(ctx, t, 0.8)
    setc(ctx, "#1e2a33", 0.4); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(kk, kk)
    text(ctx, "DAY 13", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE TRADE", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def c_dogear(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "HOW HIGH CAN A DOG HEAR?")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.6)
    rrect(ctx, -560, -140, 480*fr*0.44, 70, 20); setc(ctx, "#ffd8a8"); ctx.fill()
    text(ctx, "HUMAN  20,000 Hz", -300, -180, 44, OUT, fam="Inter ExtraBold")
    rrect(ctx, -560, 60, 1100*fr, 70, 20); setc(ctx, "#a5d8ff"); ctx.fill()
    text(ctx, "DOG  ~45,000 Hz", -300, 20, 44, OUT, fam="Inter ExtraBold")
    if t/d > 0.55: text(ctx, "more than twice as high", 0, 250, 50, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_avalfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHO STARTS AVALANCHES?")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.7)
    for i in range(10):
        x = -450 + i*100; on = i < 9
        if i/10 > fr: break
        ctx.arc(x, -60, 40, 0, 2*math.pi); fs(ctx, "#ff8787" if on else "#ced4da", 6)
        rrect(ctx, x - 30, -10, 60, 90, 20); fs(ctx, "#ff8787" if on else "#ced4da", 6)
    text(ctx, "9 out of 10", 0, 170, 80, "#c92a2a")
    if t/d > 0.5: text(ctx, "are triggered by the victims or their group", 0, 250, 38, OUT, fam="Inter ExtraBold")
    ctx.restore()

def c_frostfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY TOES FREEZE FIRST")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.save(); ctx.scale(1, 1.3); ctx.arc(-300, -20, 150, 0, 2*math.pi); ctx.restore(); fs(ctx, "#ffc9c9", 7)
    text(ctx, "CORE", -300, 0, 54, "#c92a2a")
    fr = P(t, d, 0.1, 0.7)
    for i, (lab, y) in enumerate((("fingers", -220), ("toes", -110), ("ears", 0), ("nose", 110))):
        if i/4 > fr: break
        line(ctx, -120, -20, 120, y - 15, 6, "#74c0fc")
        rrect(ctx, 140, y - 55, 300, 80, 20); fs(ctx, "#d0ebff", 5); text(ctx, lab, 290, y, 44, "#1c7ed6", fam="Inter ExtraBold")
    text(ctx, "body keeps warm blood in the core", 0, 250, 38, OUT, fam="Inter ExtraBold")
    ctx.restore()

def c_cavefact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE SNOW CAVE TRICK")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.arc(-150, 120, 280, math.pi, 2*math.pi); fs(ctx, "#e7f5ff", 8)
    text(ctx, "INSIDE", -150, -20, 44, "#1c7ed6", fam="Inter ExtraBold")
    text(ctx, "0°C / 32°F", -150, 70, 70, "#2b8a3e")
    if t/d > 0.35:
        text(ctx, "OUTSIDE", 380, -120, 44, "#868e96", fam="Inter ExtraBold")
        text(ctx, "-40°", 380, -20, 110, "#1c7ed6")
    if t/d > 0.6: text(ctx, "snow is full of trapped air = insulation", 0, 250, 38, OUT, fam="Inter ExtraBold")
    ctx.restore()

def c_question13(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "WHAT DO WE DO?", 0, -240, 96, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("TRADE THE DOG", "#ff8787"), ("SNEAK IN ANOTHER WAY", "#ffd8a8"), ("CALL BROOKS'S BLUFF", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 250, -120, 500, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 44 if len(lbl) < 14 else 34, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title13=c_title13, dogear=c_dogear, avalfact=c_avalfact, frostfact=c_frostfact, cavefact=c_cavefact, question13=c_question13))
