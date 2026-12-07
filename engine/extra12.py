import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra8 import dog

PER = pastel.person
engine.KINDS['carter'] = {'body': '#868e96', 'head': '#ffffff', 'shoe': '#343a40'}

def snowground(ctx, y=840, col="#f4f7fa"):
    ctx.rectangle(-400, y, W+800, 500); fs(ctx, col, 5)
    rng = random.Random(y)
    for i in range(40):
        x = rng.uniform(-300, W+300); yy = rng.uniform(y + 20, H + 100)
        ctx.save(); ctx.translate(x, yy); ctx.scale(1, 0.25); ctx.arc(0, 0, rng.uniform(30, 80), 0, 2*math.pi); ctx.restore()
        setc(ctx, "#dde6ee"); ctx.fill()

def pine(ctx, x, y0, h, col="#5f8a74", snow=True):
    for k in range(4):
        w = h*0.42*(1 - k*0.18); top = y0 - h*(0.25 + k*0.22)
        ctx.move_to(x, top - h*0.22); ctx.line_to(x - w, top + h*0.18); ctx.line_to(x + w, top + h*0.18); ctx.close_path(); fs(ctx, col, 4)
        if snow:
            ctx.move_to(x, top - h*0.22); ctx.line_to(x - w*0.45, top - h*0.02); ctx.line_to(x + w*0.45, top - h*0.02); ctx.close_path(); setc(ctx, "#ffffff"); ctx.fill()
    rrect(ctx, x - 14, y0 - h*0.1, 28, h*0.12, 6); fs(ctx, "#7a5a44", 4)

# ---------------------------------------------------------------- backgrounds
def bg_northwall(ctx):
    sky(ctx, "#c4d3df", "#eef2f5", 600)
    ctx.rectangle(-400, 120, W+800, 720); fs(ctx, "#b3aca0", 7)
    for y in range(160, 830, 70):
        line(ctx, -400, y, W+400, y, 3, "#9d968a")
    for x in range(-400, W+400, 140):
        for y in range(120, 830, 140):
            xx = x + (70 if (y//140) % 2 else 0)
            line(ctx, xx, y, xx, y + 70, 3, "#9d968a")
    for x in range(-400, W+400, 40):
        ctx.arc(x, 122, 18, math.pi, 2*math.pi); ctx.set_line_width(3); setc(ctx, "#495057"); ctx.stroke()
    # snow on top
    ctx.rectangle(-400, 112, W+800, 16); setc(ctx, "#ffffff"); ctx.fill()
    # drainage grate in the wall
    ctx.arc(1320, 760, 120, math.pi, 2*math.pi); ctx.line_to(1440, 840); ctx.line_to(1200, 840); ctx.close_path(); fs(ctx, "#2b2a33", 6)
    for x in range(1215, 1440, 34):
        line(ctx, x, 650, x, 840, 7, "#6c757d")
    text(ctx, "NO ENTRY", 1320, 600, 34, "#e03131", fam="Inter ExtraBold")
    # supply crates
    for i, x in enumerate((180, 330)):
        rrect(ctx, x, 690 - i*10, 140, 150 + i*10, 8); fs(ctx, "#b08458", 5)
        line(ctx, x, 690 - i*10, x + 140, 840, 4, "#8c6239")
    snowground(ctx, 840)

def bg_pipe(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#1d2126"); ctx.fill()
    for i in range(7, 0, -1):
        r = 140 + i*130
        ctx.arc(W/2, H/2, r, 0, 2*math.pi)
        c = 0.12 + 0.05*(7 - i)
        ctx.set_source_rgb(0.30*c*3, 0.33*c*3, 0.36*c*3); ctx.fill()
        ctx.arc(W/2, H/2, r, 0, 2*math.pi); ctx.set_line_width(5); setc(ctx, "#2b2a33"); ctx.stroke()
    # light at the end
    g = cairo.RadialGradient(W/2, H/2, 10, W/2, H/2, 160); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 0.85, 0.9, 0.95, 0.2)
    ctx.arc(W/2, H/2, 150, 0, 2*math.pi); ctx.set_source(g); ctx.fill()
    # icy water at the bottom
    ctx.rectangle(-400, 860, W+800, 400); setc(ctx, "#4a6a7a", 0.85); ctx.fill()
    for x in range(-300, W+300, 220):
        line(ctx, x, 900, x + 120, 900, 4, "#8fb1c2")

def bg_snowforest(ctx):
    sky(ctx, "#cfdbe6", "#f1f5f8", 700)
    rng = random.Random(12)
    for layer, (col, y0, sc) in enumerate((("#9fb8ac", 650, 0.8), ("#7fa08f", 720, 1.0), ("#5f8a74", 800, 1.3))):
        for i in range(15):
            x = -300 + i*180 + rng.randint(-50, 50)
            pine(ctx, x, y0, rng.randint(260, 360)*sc, col)
    snowground(ctx, 820)

def bg_lake(ctx):
    sky(ctx, "#bfd0de", "#eef3f7", 560)
    for i in range(18):
        pine(ctx, -200 + i*130, 560, 200, "#7fa08f")
    # ice
    ctx.rectangle(-400, 560, W+800, 700); fs(ctx, "#cfe6f2", 5)
    rng = random.Random(4)
    for i in range(30):
        x = rng.uniform(-300, W+300); y = rng.uniform(600, 1050)
        line(ctx, x, y, x + rng.uniform(60, 200), y + rng.uniform(-8, 8), 3, "#a9cfe0")
    for i in range(10):
        x = rng.uniform(0, W); y = rng.uniform(620, 1000)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.2); ctx.arc(0, 0, rng.uniform(80, 200), 0, 2*math.pi); ctx.restore()
        setc(ctx, "#ffffff", 0.7); ctx.fill()
    # far shore with cabin smoke
    rrect(ctx, 1560, 470, 120, 80, 4); fs(ctx, "#8c6239", 4)
    ctx.move_to(1550, 475); ctx.line_to(1620, 430); ctx.line_to(1690, 475); ctx.close_path(); fs(ctx, "#ffffff", 4)
    for k in range(4):
        ctx.arc(1650 + k*14, 400 - k*40, 16 + k*6, 0, 2*math.pi); setc(ctx, "#e9ecef", 0.8); ctx.fill()

def bg_cabin(ctx):
    sky(ctx, "#a9bccc", "#e3eaf0", 600)
    for i in range(14):
        pine(ctx, -200 + i*170, 640, 280, "#6f9481")
    # cabin
    ctx.rectangle(560, 420, 760, 420); fs(ctx, "#9c6b4a", 7)
    for y in range(440, 840, 44):
        line(ctx, 560, y, 1320, y, 4, "#7f5236")
    ctx.move_to(520, 430); ctx.line_to(940, 220); ctx.line_to(1360, 430); ctx.close_path(); fs(ctx, "#5a4636", 7)
    ctx.move_to(560, 410); ctx.line_to(940, 230); ctx.line_to(1320, 410); ctx.line_to(1300, 425); ctx.line_to(940, 255); ctx.line_to(580, 425); ctx.close_path(); setc(ctx, "#ffffff"); ctx.fill()
    rrect(ctx, 1120, 180, 60, 140, 4); fs(ctx, "#6c757d", 5)
    # window (warm light)
    rrect(ctx, 640, 520, 220, 170, 6); fs(ctx, "#ffd8a8", 7)
    line(ctx, 750, 520, 750, 690, 6, OUT); line(ctx, 640, 605, 860, 605, 6, OUT)
    # door
    rrect(ctx, 1000, 560, 160, 280, 8); fs(ctx, "#6b4430", 7)
    ctx.arc(1135, 710, 10, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
    # snowmobile
    rrect(ctx, 1480, 760, 260, 70, 30); fs(ctx, "#e03131", 6)
    rrect(ctx, 1540, 720, 120, 50, 16); fs(ctx, "#2b2a33", 5)
    line(ctx, 1450, 850, 1780, 850, 8, OUT)
    # white van
    rrect(ctx, 60, 600, 420, 230, 30); fs(ctx, "#f1f3f5", 7)
    rrect(ctx, 360, 630, 100, 80, 10); fs(ctx, "#a5d8ff", 5)
    for x in (140, 390):
        ctx.arc(x, 830, 42, 0, 2*math.pi); fs(ctx, "#3b3f45", 6)
    text(ctx, "GENVITA", 230, 720, 46, "#c92a2a", fam="Inter ExtraBold")
    snowground(ctx, 840)

def bg_cabin_in(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#b88a62"); ctx.fill()
    for y in range(-400, H+400, 60):
        line(ctx, -400, y, W+400, y, 4, "#9c7350")
    # stove with fire
    rrect(ctx, 1450, 520, 260, 320, 20); fs(ctx, "#3b3f45", 7)
    rrect(ctx, 1500, 620, 160, 110, 14); fs(ctx, "#ff922b", 5)
    line(ctx, 1580, 520, 1580, -100, 30, "#495057")
    # table with radio
    rrect(ctx, 420, 640, 520, 34, 6); fs(ctx, "#7f5236", 6)
    line(ctx, 460, 674, 460, 840, 10, OUT); line(ctx, 900, 674, 900, 840, 10, OUT)
    rrect(ctx, 520, 540, 200, 100, 12); fs(ctx, "#556b2f", 6)
    ctx.arc(570, 590, 24, 0, 2*math.pi); fs(ctx, "#2b2a33", 4)
    line(ctx, 690, 540, 740, 430, 6, OUT)
    # map on the wall
    rrect(ctx, 820, 220, 380, 260, 6); fs(ctx, "#f4f1ea", 6)
    line(ctx, 860, 300, 1160, 420, 5, "#e03131"); ctx.arc(1160, 420, 14, 0, 2*math.pi); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "PICKUP", 1060, 270, 34, "#c92a2a", fam="Inter ExtraBold")
    ctx.rectangle(-400, 840, W+800, 400); fs(ctx, "#8c6239", 5)

engine.BGS.update(dict(northwall=bg_northwall, pipe=bg_pipe, snowforest=bg_snowforest, lake=bg_lake, cabin=bg_cabin, cabin_in=bg_cabin_in))

def snow(ctx, t, amount=1.0):
    rng = random.Random(8)
    for i in range(int(120*amount)):
        x0 = rng.uniform(-100, W+100); sp = rng.uniform(60, 140); r = rng.uniform(3, 8)
        y = (rng.uniform(0, H) + t*sp) % (H + 40) - 20
        x = x0 + 20*math.sin(t*1.3 + i)
        ctx.arc(x, y, r, 0, 2*math.pi); setc(ctx, "#ffffff", 0.9); ctx.fill()

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "snow":
        snow(ctx, t, fx[1] if len(fx) > 1 else 1.0)
    elif k == "darkpipe":   # flashlight cone in a dark pipe ("darkpipe", x, y)
        x, y = fx[1], fx[2]
        g = cairo.RadialGradient(x, y, 60, x, y, 900)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0.9)
        ctx.rectangle(-400, -400, W+800, H+800); ctx.set_source(g); ctx.fill()
    elif k == "holeback":   # ("holeback", x, y) back half of an ice hole
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32); ctx.arc(0, 0, 230, 0, 2*math.pi); ctx.restore()
        setc(ctx, "#1d3b4f"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#ffffff"); ctx.stroke()
    elif k == "holefront":  # ice in front of the hole, hides the body below the water line
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32); ctx.arc(0, 0, 230, 0, math.pi); ctx.restore()
        ctx.line_to(x - 230, y); ctx.close_path(); setc(ctx, "#1d3b4f"); ctx.fill()
        ctx.move_to(x - 230, y)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32); ctx.arc_negative(0, 0, 230, math.pi, 0); ctx.restore()
        ctx.line_to(x + 230, y + 4)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32); ctx.arc(0, 4/0.32, 230, 0, math.pi); ctx.restore()
        ctx.close_path(); setc(ctx, "#cfe6f2"); ctx.fill()
        ctx.rectangle(x - 400, y + 74, 800, 600); setc(ctx, "#cfe6f2"); ctx.fill()
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32); ctx.arc(0, 0, 230, 0, math.pi); ctx.restore()
        ctx.set_line_width(6); setc(ctx, "#ffffff"); ctx.stroke()
        for i in range(6):   # ripples
            a = (t*2 + i) % 3
            ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, 60 + a*50, 0, math.pi); ctx.restore()
            ctx.set_line_width(3); setc(ctx, "#a5d8ff", max(0, 1 - a/3)); ctx.stroke()
    elif k == "crack":      # ("crack", x, y) cracks spreading
        x, y = fx[1], fx[2]; fr = P(t, d, 0.05, 0.6)
        rng = random.Random(3)
        for i in range(9):
            a = rng.uniform(0, 2*math.pi); L = rng.uniform(150, 420)*fr
            px, py = x, y
            ctx.move_to(px, py)
            for s in range(5):
                px += L/5*math.cos(a + rng.uniform(-0.4, 0.4)); py += L/5*0.35*math.sin(a + rng.uniform(-0.4, 0.4))
                ctx.line_to(px, py)
            ctx.set_line_width(5); setc(ctx, "#ffffff"); ctx.stroke()
    elif k == "underice":   # a frozen zombie face under the ice ("underice", x, y)
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.75)
        ctx.arc(0, 0, 110, 0, 2*math.pi); setc(ctx, "#8fbf8a", 0.75); ctx.fill()
        for dx in (-40, 40):
            ctx.arc(dx, -10, 20, 0, 2*math.pi); setc(ctx, "#ffffff", 0.9); ctx.fill()
            ctx.arc(dx, -10, 8, 0, 2*math.pi); setc(ctx, "#e03131"); ctx.fill()
        rrect(ctx, -40, 40, 80, 26, 10); setc(ctx, "#2b2a33", 0.7); ctx.fill()
        for dx in (-160, 160):
            rrect(ctx, dx - 20, -60, 40, 140, 20); setc(ctx, "#8fbf8a", 0.6); ctx.fill()
        ctx.restore()
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.5); ctx.arc(0, 0, 260, 0, 2*math.pi); ctx.restore()
        setc(ctx, "#cfe6f2", 0.45); ctx.fill()
    elif k == "cage":       # ("cage", x, y) bars over the dog
        x, y = fx[1], fx[2]
        rrect(ctx, x - 150, y - 200, 300, 200, 8); ctx.set_line_width(8); setc(ctx, "#495057"); ctx.stroke()
        for xx in range(int(x - 120), int(x + 150), 40):
            line(ctx, xx, y - 200, xx, y, 6, "#495057")
    elif k == "winframe":   # looking through a frosty window
        ctx.rectangle(-400, -400, W+800, H+800)
        ctx.rectangle(260, 140, W - 520, H - 280)
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); setc(ctx, "#6b4430"); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
        rrect(ctx, 260, 140, W - 520, H - 280, 4); ctx.set_line_width(14); setc(ctx, OUT); ctx.stroke()
        line(ctx, W/2, 140, W/2, H - 140, 16, "#6b4430")
        for (cx_, cy_) in ((260, 140), (W - 260, 140), (260, H - 140), (W - 260, H - 140)):
            g = cairo.RadialGradient(cx_, cy_, 10, cx_, cy_, 260); g.add_color_stop_rgba(0, 1, 1, 1, 0.85); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            ctx.arc(cx_, cy_, 260, 0, 2*math.pi); ctx.set_source(g); ctx.fill()
    elif k == "badge":      # ("badge", x, y)
        x, y = fx[1], fx[2]; kk = back_out(clamp(t*3))
        ctx.save(); ctx.translate(x, y); ctx.scale(kk, kk)
        rrect(ctx, -230, -140, 460, 280, 24); fs(ctx, "#ffffff", 8)
        rrect(ctx, -230, -140, 460, 70, 24); setc(ctx, "#c92a2a"); ctx.fill()
        text(ctx, "GENVITA", 0, -90, 46, "#ffffff", fam="Inter ExtraBold")
        ctx.arc(-130, 20, 50, 0, 2*math.pi); fs(ctx, "#ced4da", 5)
        text(ctx, "R. CARTER", 60, 10, 42, OUT, fam="Inter ExtraBold")
        text(ctx, "SECURITY", 60, 70, 34, "#868e96", fam="Inter ExtraBold")
        ctx.restore()
    elif k == "rope":       # Jackson tied to a tree ("rope", x, y)
        x, y = fx[1], fx[2]
        for dy in (-150, -110):
            line(ctx, x - 90, y + dy, x + 90, y + dy + 10, 9, "#c2a477")
    elif k == "branch":     # ("branch", x0, y0, x1, y1)
        line(ctx, fx[1], fx[2], fx[3], fx[4], 16, "#7a5a44")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title12(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "lake"); ctx.restore()
    snow(ctx, t, 0.8)
    setc(ctx, "#1e2a33", 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 12", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE FROZEN LAKE", 0, 125, 100, "#ffffff", OUT, 14)
    rrect(ctx, -360, 175, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, OUT); ctx.stroke()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 225, 44, "#ffffff")
    ctx.restore()

def c_pawfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY DOG PAWS DON'T FREEZE")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    dog(ctx, -330, 150, 1.1, 1, t, "happy", False)
    fr = P(t, d, 0.05, 0.8)
    for i in range(int(6*fr) + 1):
        y = -200 + i*60
        line(ctx, 60, y, 260, y, 10, "#e03131")
        line(ctx, 260, y + 24, 60, y + 24, 10, "#1c7ed6")
    text(ctx, "warm blood in", 460, -170, 40, "#c92a2a", fam="Inter ExtraBold")
    text(ctx, "cold blood out", 460, -100, 40, "#1c7ed6", fam="Inter ExtraBold")
    if t/d > 0.4:
        text(ctx, "they swap heat", 360, 60, 54, OUT)
        text(ctx, "= a living heat exchanger", 360, 130, 40, "#2b8a3e", fam="Inter ExtraBold")
    ctx.restore()

def c_icefact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "HOW THICK ICE MUST BE TO WALK ON")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rows = (("2 in", "STAY OFF", "#ffc9c9", 40), ("4 in (10 cm)", "ONE PERSON", "#d3f9d8", 80), ("6 in", "SNOWMOBILE", "#d0ebff", 120))
    for i, (a, b, c_, th) in enumerate(rows):
        if t/d < 0.15 + i*0.2: break
        y = -200 + i*150
        rrect(ctx, -560, y, 560, th, 8); fs(ctx, "#cfe6f2", 5)
        text(ctx, a, -280, y + th/2 + 14, 40, OUT, fam="Inter ExtraBold")
        rrect(ctx, 60, y, 480, 90, 20); fs(ctx, c_, 5); text(ctx, b, 300, y + 62, 44, OUT, fam="Inter ExtraBold")
    if t/d > 0.7:
        text(ctx, "clear ice is strongest", 0, 290, 40, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_outfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "IF YOU FALL THROUGH ICE")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    steps = ("1. turn back the way you came", "2. arms on the ice, kick your legs", "3. slide out flat", "4. ROLL away. don't stand up")
    for i, s in enumerate(steps):
        if t/d > 0.05 + i*0.2:
            text(ctx, s, 0, -180 + i*110, 48, "#1c7ed6" if i < 3 else "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_onetenone(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE 1-10-1 RULE OF ICE WATER")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    items = (("1", "MINUTE", "to control your breathing", "#ffe066"), ("10", "MINUTES", "of useful movement", "#ffc078"), ("1", "HOUR", "before hypothermia knocks you out", "#a5d8ff"))
    for i, (n, u, s, c_) in enumerate(items):
        if t/d < 0.05 + i*0.25: break
        x = -440 + i*440
        ctx.arc(x, -90, 110, 0, 2*math.pi); fs(ctx, c_, 8)
        text(ctx, n, x, -60, 110, OUT)
        text(ctx, u, x, 70, 44, OUT, fam="Inter ExtraBold")
        text(ctx, s, x, 130, 28, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_question12(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "WHAT DO WE DO?", 0, -240, 96, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("BREAK IN NOW", "#ff8787"), ("RUN BACK FOR MIRA", "#ffd8a8"), ("WAIT FOR THE CHOPPER", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 250, -120, 500, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 44 if len(lbl) < 14 else 36, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title12=c_title12, pawfact=c_pawfact, icefact=c_icefact, outfact=c_outfact, onetenone=c_onetenone, question12=c_question12))
