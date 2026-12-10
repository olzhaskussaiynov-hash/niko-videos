import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra12 import pine, snowground, snow

def snowcat(ctx, x, y, s=1.0, f=1, tilt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s*f, s)
    rrect(ctx, -330, -120, 660, 120, 50); fs(ctx, "#343a40", 7)                     # tracks
    for wx in range(-280, 300, 90): ctx.arc(wx, -60, 34, 0, 2*math.pi); fs(ctx, "#868e96", 4)
    rrect(ctx, -300, -330, 420, 220, 18); fs(ctx, "#e8590c", 7)                     # cabin
    rrect(ctx, -260, -300, 140, 110, 10); fs(ctx, "#a5d8ff", 5); rrect(ctx, -90, -300, 160, 110, 10); fs(ctx, "#a5d8ff", 5)
    rrect(ctx, 120, -250, 200, 140, 14); fs(ctx, "#e8590c", 7)                      # hood
    ctx.arc(320, -200, 22, 0, 2*math.pi); fs(ctx, "#ffe066", 4)
    ctx.save(); ctx.translate(-40, -150); ctx.scale(f, 1); text(ctx, "ARMY", 0, 10, 36, "#ffffff", OUT, 5); ctx.restore()
    ctx.restore()

# ---------------- backgrounds
def bg_iceroad(ctx):
    sky(ctx, "#5c7cfa", "#ffc9c9", 560)
    ctx.move_to(1350, 560); ctx.line_to(1450, 500); ctx.line_to(1600, 510); ctx.line_to(1700, 560); ctx.close_path(); fs(ctx, "#495057", 4)   # island
    ctx.rectangle(1500, 470, 60, 40); setc(ctx, "#343a40"); ctx.fill(); ctx.arc(1530, 470, 8, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
    ctx.rectangle(-400, 560, W+800, 900); setc(ctx, "#d0ebff"); ctx.fill()
    rng = random.Random(6)
    for i in range(30):
        x = rng.uniform(-200, W+200); y = rng.uniform(600, 1080)
        line(ctx, x, y, x + rng.uniform(60, 220), y + rng.uniform(-10, 10), 3, "#a5d8ff")
    for i, x in enumerate(range(-200, W + 300, 260)):                               # road markers
        y = 640 + i*3; line(ctx, x, y + 120, x, y, 6, OUT); ctx.rectangle(x - 4, y, 30, 20); setc(ctx, "#e03131"); ctx.fill()
    ctx.move_to(-400, 1000); ctx.line_to(W+400, 960); ctx.set_line_width(4); setc(ctx, "#ffffff"); ctx.stroke()

def bg_icenight(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#1b2140"); ctx.fill()
    rng = random.Random(3)
    for i in range(120): ctx.arc(rng.uniform(-300, W+300), rng.uniform(-300, 500), rng.uniform(1, 3), 0, 2*math.pi); setc(ctx, "#ffffff", rng.uniform(0.4, 1)); ctx.fill()
    ctx.move_to(1300, 600); ctx.line_to(1420, 520); ctx.line_to(1620, 530); ctx.line_to(1760, 600); ctx.close_path(); setc(ctx, "#0b0e1e"); ctx.fill()
    ctx.arc(1520, 500, 10, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
    ctx.rectangle(-400, 600, W+800, 900); setc(ctx, "#5c6a99"); ctx.fill()
    for i in range(25):
        x = rng.uniform(-200, W+200); y = rng.uniform(640, 1080)
        line(ctx, x, y, x + rng.uniform(80, 260), y + rng.uniform(-10, 10), 3, "#748ffc")

def bg_shack(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#a47148"); ctx.fill()
    for x in range(-400, W + 400, 110): line(ctx, x, -400, x, 860, 5, "#8a5a36")
    rrect(ctx, 820, 240, 300, 220, 10); fs(ctx, "#1b2140", 7)                       # window to night
    ctx.arc(980, 330, 8, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
    rrect(ctx, 1400, 520, 220, 340, 16); fs(ctx, "#495057", 7); line(ctx, 1510, 520, 1510, 120, 26, "#495057")   # stove
    ctx.arc(1510, 720, 60, 0, 2*math.pi); fs(ctx, "#ff922b", 5)
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#6b4226", 5)
    ctx.save(); ctx.translate(500, 960); ctx.scale(1, 0.3); ctx.arc(0, 0, 90, 0, 2*math.pi); ctx.restore(); fs(ctx, "#1b2140", 5)   # fishing hole
    for i, c in enumerate(("#ffd43b", "#ff8787")): line(ctx, 260 + i*80, 400, 260 + i*80, 700, 8, c)            # rods

def bg_shore(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#1b2140"); ctx.fill()
    ctx.rectangle(700, 250, 900, 520); fs(ctx, "#ced4da", 7)                         # lab building
    for r in range(3):
        for c in range(6): ctx.rectangle(740 + c*140, 290 + r*140, 90, 90); setc(ctx, "#ffe066" if (r + c) % 3 == 0 else "#343a40"); ctx.fill()
    rrect(ctx, 960, 180, 380, 70, 12); fs(ctx, "#2f9e44", 5); text(ctx, "GENVITA", 1150, 230, 46, "#ffffff", fam="Inter ExtraBold")
    for x in range(-400, W + 400, 70): line(ctx, x, 880, x, 640, 5, "#adb5bd")         # fence
    for y in (660, 740, 820): line(ctx, -400, y, W+400, y, 4, "#adb5bd")
    rrect(ctx, 200, 700, 300, 110, 10); fs(ctx, "#ffe066", 5); text(ctx, "DANGER", 350, 750, 40, "#e03131", fam="Inter ExtraBold"); text(ctx, "HIGH VOLTAGE", 350, 795, 28, OUT, fam="Inter ExtraBold")
    ctx.rectangle(-400, 880, W+800, 600); setc(ctx, "#dee2e6"); ctx.fill()

def bg_server(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#1e2a3a"); ctx.fill()
    rng = random.Random(8)
    for x in range(-200, W + 200, 260):
        rrect(ctx, x, 120, 200, 740, 8); fs(ctx, "#2b3a4f", 6)
        for y in range(160, 840, 40):
            line(ctx, x + 20, y, x + 180, y, 3, "#3d4f68")
            ctx.arc(x + 160, y - 12, 5, 0, 2*math.pi); setc(ctx, rng.choice(["#51cf66", "#339af0", "#51cf66", "#ff6b6b"])); ctx.fill()
    rrect(ctx, 760, 420, 400, 260, 14); fs(ctx, "#0b0f1a", 7)                        # terminal
    text(ctx, "PASSWORD:", 960, 500, 40, "#51cf66", fam="DejaVu Sans Mono Bold")
    text(ctx, "ATTEMPT 3 / 3", 960, 620, 34, "#ff6b6b", fam="DejaVu Sans Mono Bold")
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#343a40", 5)

def bg_vault(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#adb5bd"); ctx.fill()
    ctx.arc(W/2, 480, 330, 0, 2*math.pi); fs(ctx, "#868e96", 9)
    ctx.arc(W/2, 480, 260, 0, 2*math.pi); fs(ctx, "#ced4da", 7)
    for k in range(6):
        a = k*math.pi/3; line(ctx, W/2, 480, W/2 + math.cos(a)*200, 480 + math.sin(a)*200, 18, "#495057")
    ctx.arc(W/2, 480, 50, 0, 2*math.pi); fs(ctx, "#495057", 6)
    text(ctx, "SAFE ROOM", W/2, 90, 60, "#343a40", fam="Inter ExtraBold")
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#868e96", 5)

engine.BGS.update(dict(iceroad=bg_iceroad, icenight=bg_icenight, shack=bg_shack, shore=bg_shore, server=bg_server, vault=bg_vault))

# ---------------- fx
_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "snowcat":      # ("snowcat", x or (x0,x1), y, s, f)
        x = fx[1]
        if isinstance(x, tuple): x = x[0] + (x[1] - x[0])*P(t, d, 0, 1)
        snowcat(ctx, x, fx[2] + math.sin(t*12)*2, fx[3], fx[4])
    elif k == "sink":       # ("sink", x, y, s) snowcat breaking through and sinking
        fr = P(t, d, 0.1, 0.9)
        ctx.save(); ctx.rectangle(-500, -500, W+1000, fx[2] + 500 - 20); ctx.clip()
        snowcat(ctx, fx[1], fx[2] + fr*380, fx[3], 1, tilt=0.25*fr); ctx.restore()
        ctx.save(); ctx.translate(fx[1], fx[2] - 10); ctx.scale(1, 0.25); ctx.arc(0, 0, 420, 0, 2*math.pi); ctx.restore(); fs(ctx, "#1b2140", 5)
    elif k == "icecrack":   # ("icecrack", x0, y0, x1, y1) crack running across the ice
        fr = P(t, d, 0, 0.7); rng = random.Random(4)
        ctx.move_to(fx[1], fx[2]); n = 14
        for i in range(1, int(n*fr) + 1):
            x = fx[1] + (fx[3] - fx[1])*i/n; y = fx[2] + (fx[4] - fx[2])*i/n + rng.uniform(-25, 25)
            ctx.line_to(x, y)
        ctx.set_line_width(8); setc(ctx, "#1b2140"); ctx.stroke()
    elif k == "drill":      # ("drill", x, y, inches)
        x, y = fx[1], fx[2]
        line(ctx, x, y - 260, x, y, 12, "#868e96"); line(ctx, x - 70, y - 260, x + 70, y - 260, 14, "#e03131")
        rrect(ctx, x + 80, y - 200, 260, 100, 16); fs(ctx, "#ffffff", 6)
        text(ctx, fx[3], x + 210, y - 130, 56, OUT, fam="Inter ExtraBold")
    elif k == "fence_spark":
        if (t*5) % 1 < 0.3:
            for i in range(6):
                a = i*1.05 + t; line(ctx, fx[1], fx[2], fx[1] + math.cos(a)*70, fx[2] + math.sin(a)*70, 5, "#74c0fc")
    elif k == "sunclock":   # ("sunclock", text)
        rrect(ctx, 60, 140, 360, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ffa94d"); ctx.stroke()
        text(ctx, "SUNRISE: " + fx[1], 240, 197, 40, "#ffa94d")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------- cards
def c_title15(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "iceroad"); ctx.restore()
    snow(ctx, t, 0.5)
    setc(ctx, "#1e2a33", 0.4); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(kk, kk)
    text(ctx, "DAY 15", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE ICE ROAD", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def c_icefact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "HOW THICK MUST ICE BE?")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rows = (("4 in", "walking", "#51cf66"), ("5–7 in", "snowmobile", "#94d82d"), ("9–12 in", "car", "#fab005"), ("13–17 in", "truck", "#e03131"))
    fr = P(t, d, 0.05, 0.7)
    for i, (a, b, c_) in enumerate(rows):
        if i/4 > fr: break
        x = -540 + i*360
        h = 60 + i*45
        rrect(ctx, x - 130, 60 - h, 260, h, 14); setc(ctx, "#a5d8ff"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, OUT); ctx.stroke()
        text(ctx, a, x, -h - 10 + 60 - 20, 54, c_, OUT, 5)
        text(ctx, b, x, 130, 44, OUT, fam="Inter ExtraBold")
    if t/d > 0.55: text(ctx, "clear ice only — double it for white ice", 0, 230, 40, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_singfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY FROZEN LAKES BOOM")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -600, -40, 1200, 80, 10); setc(ctx, "#a5d8ff"); ctx.fill()
    fr = P(t, d, 0.1, 0.6)
    for i in range(3):
        ctx.arc(0, 0, 60 + i*90 + fr*60, 0, 2*math.pi); ctx.set_line_width(6); setc(ctx, "#1c7ed6", 0.6 - i*0.15); ctx.stroke()
    text(ctx, "BOOM", 0, -160, 90, "#e03131", OUT, 7)
    text(ctx, "ice expands and shrinks with temperature", 0, 160, 46, OUT, fam="Inter ExtraBold")
    if t/d > 0.5: text(ctx, "the noise alone doesn't mean it's breaking", 0, 240, 40, "#2b8a3e", fam="Inter ExtraBold")
    ctx.restore()

def c_frostfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "FROSTBITE CLOCK")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.8)
    ctx.arc(-300, 0, 170, 0, 2*math.pi); fs(ctx, "#ffffff", 8)
    ctx.move_to(-300, 0); ctx.arc(-300, 0, 160, -math.pi/2, -math.pi/2 + 2*math.pi*fr); ctx.close_path(); setc(ctx, "#74c0fc"); ctx.fill()
    text(ctx, "30", -300, 30, 110, OUT); text(ctx, "min", -300, 100, 40, OUT, fam="Inter ExtraBold")
    text(ctx, "wind chill", 250, -60, 54, OUT, fam="Inter ExtraBold")
    text(ctx, "-20°F / -29°C", 250, 30, 70, "#1c7ed6", OUT, 5)
    if t/d > 0.5: text(ctx, "exposed skin can freeze", 250, 120, 44, "#e03131", fam="Inter ExtraBold")
    ctx.restore()

def c_question15(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "WHAT DO WE DO?", 0, -240, 96, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("CHASE TOMMY", "#ff8787"), ("TRADE THE DOG", "#ffd8a8"), ("MAKE THE CURE", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 250, -120, 500, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 46, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title15=c_title15, icefact=c_icefact, singfact=c_singfact, frostfact=c_frostfact, question15=c_question15))
