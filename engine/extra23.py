import math, random, cairo
import engine, scenes2, pastel, cards7, extra22
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra9 import car
from extra22 import horde, redeye_glow, bigheli

# ---------------------------------------------------------------- backgrounds
def _stars(ctx, seed, n, y1):
    rng = random.Random(seed)
    for i in range(n):
        ctx.arc(rng.uniform(-300, W + 300), rng.uniform(-300, y1), rng.uniform(1.5, 3.2), 0, 2*math.pi); setc(ctx, "#ffffff", rng.uniform(0.4, 0.9)); ctx.fill()

def bg_towntop(ctx):
    # skimming low over the rooftops of the zombie town at night
    sky(ctx, "#0b1226", "#2c3a63", 520); _stars(ctx, 31, 60, 380)
    rng = random.Random(23)
    for layer, (y0, col, roof) in enumerate(((520, "#26304d", "#323d5e"), (640, "#303a58", "#3d4a6e"), (780, "#3a4566", "#4a587f"))):
        x = -400
        while x < W + 400:
            w = rng.uniform(220, 380); h = rng.uniform(60, 200)
            ctx.rectangle(x, y0 - h, w - 12, 1400); setc(ctx, col); ctx.fill()
            ctx.rectangle(x - 6, y0 - h - 16, w, 20); setc(ctx, roof); ctx.fill()
            ctx.rectangle(x - 6, y0 - h - 24, w, 10); setc(ctx, "#e7f5ff", 0.8); ctx.fill()
            for wy in range(int(y0 - h + 30), int(y0 + 300), 70):
                for wx in range(int(x + 25), int(x + w - 40), 60):
                    if rng.random() < 0.25:
                        ctx.rectangle(wx, wy, 26, 34); setc(ctx, "#ffd43b", 0.75); ctx.fill()
            x += w

def bg_helicab(ctx):
    # inside the GenVita helicopter: seats, the open side door, the night outside
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#343a40"); ctx.fill()
    rrect(ctx, 1150, 120, 620, 760, 40); setc(ctx, "#0b1226"); ctx.fill()
    g = cairo.LinearGradient(0, 120, 0, 880); g.add_color_stop_rgb(0, 0.04, 0.07, 0.15); g.add_color_stop_rgb(1, 0.17, 0.23, 0.38)
    rrect(ctx, 1150, 120, 620, 760, 40); ctx.set_source(g); ctx.fill()
    rng = random.Random(5)
    for i in range(40):
        ctx.arc(rng.uniform(1170, 1750), rng.uniform(140, 600), 2, 0, 2*math.pi); setc(ctx, "#ffffff", 0.7); ctx.fill()
    for i in range(30):
        ctx.rectangle(rng.uniform(1170, 1740), rng.uniform(700, 860), rng.uniform(20, 50), 16); setc(ctx, "#ffd43b", 0.6); ctx.fill()
    rrect(ctx, 1150, 120, 620, 760, 40); ctx.set_line_width(16); setc(ctx, "#212529"); ctx.stroke()
    for x in (80, 420):
        rrect(ctx, x, 560, 280, 200, 20); fs(ctx, "#5c636a", 6)
        rrect(ctx, x + 20, 380, 240, 200, 20); fs(ctx, "#495057", 6)
    ctx.rectangle(-400, 900, W + 800, 500); setc(ctx, "#212529"); ctx.fill()
    line(ctx, -400, 905, W + 400, 905, 8, "#868e96")
    for x in range(0, 1100, 160): ctx.arc(x, 80, 10, 0, 2*math.pi); setc(ctx, "#ff6b6b", 0.8); ctx.fill()

def bg_garage23(ctx):
    # top deck of a parking garage in the zombie town, snow, lamps
    sky(ctx, "#0e1630", "#38466e", 600); _stars(ctx, 41, 50, 400)
    rng = random.Random(8)
    for i in range(14):
        x = rng.uniform(-300, W + 300); h = rng.uniform(120, 300)
        ctx.rectangle(x, 600 - h, rng.uniform(140, 260), h + 20); setc(ctx, "#27314f"); ctx.fill()
    ctx.rectangle(-400, 600, W + 800, 900); setc(ctx, "#868e96"); ctx.fill()
    ctx.rectangle(-400, 600, W + 800, 40); setc(ctx, "#e7f5ff"); ctx.fill()
    for x in range(-300, W + 400, 260):
        line(ctx, x, 700, x - 120, 1300, 6, "#f8f9fa")
    line(ctx, -400, 660, W + 400, 660, 10, "#adb5bd")
    for x in (180, 1000, 1780):
        line(ctx, x, 660, x, 260, 10, "#495057"); line(ctx, x - 40, 260, x + 40, 260, 12, "#495057")
        g = cairo.RadialGradient(x, 270, 5, x, 270, 260); g.add_color_stop_rgba(0, 1, 0.93, 0.6, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(g); ctx.arc(x, 270, 260, 0, 2*math.pi); ctx.fill()
    rrect(ctx, 1560, 470, 300, 80, 10); fs(ctx, "#2b8a3e", 5)
    text(ctx, "EXIT ↓  RAMP", 1710, 525, 36, "#ffffff", fam="Inter ExtraBold")
    text(ctx, "LEVEL 6", 300, 560, 60, "#ffe066", OUT, 6)

def bg_ramp23(ctx):
    # inside the spiral ramp: concrete pillars, low ceiling, yellow arrows
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#5c636a"); ctx.fill()
    ctx.rectangle(-400, -400, W + 800, 520); setc(ctx, "#495057"); ctx.fill()
    for x in range(-200, W + 400, 300):
        line(ctx, x, 120, x, 900, 70, "#7b8189"); line(ctx, x, 120, x, 900, 0.1, OUT)
    ctx.move_to(-400, 1100); ctx.line_to(W + 400, 820); ctx.line_to(W + 400, 1400); ctx.line_to(-400, 1400); ctx.close_path(); setc(ctx, "#868e96"); ctx.fill()
    for x in range(-200, W + 400, 380):
        y = 1100 - (x + 400)*280/(W + 800) - 60
        ctx.move_to(x, y); ctx.line_to(x + 120, y - 24); ctx.line_to(x + 90, y + 10); ctx.close_path(); setc(ctx, "#ffd43b"); ctx.fill()
    for x in range(-200, W + 400, 240):
        line(ctx, x, 150, x + 120, 150, 8, "#f8f9fa")
    text(ctx, "LEVEL 4", 1500, 300, 56, "#ffe066", OUT, 6)

def bg_street23(ctx):
    # snowy main street of the zombie town, shops, stuck cars
    sky(ctx, "#101a33", "#3b4a73", 560); _stars(ctx, 51, 40, 360)
    rng = random.Random(14)
    x = -400
    names = ("PHARMACY", "PIZZA", "SHOES", "HARDWARE", "DINER", "BANK")
    i = 0
    while x < W + 400:
        w = rng.uniform(320, 420); h = rng.uniform(380, 520)
        ctx.rectangle(x, 760 - h, w - 10, h); setc(ctx, rng.choice(("#5f3dc4", "#364fc7", "#862e9c", "#495057", "#c92a2a"))); ctx.fill()
        rrect(ctx, x + 20, 760 - h + 30, w - 50, 60, 8); fs(ctx, "#f8f9fa", 4)
        text(ctx, names[i % len(names)], x + w/2 - 15, 760 - h + 74, 30, OUT, fam="Inter ExtraBold")
        rrect(ctx, x + 30, 560, w - 70, 170, 8); setc(ctx, "#ffd43b" if rng.random() < 0.4 else "#1c2440", 0.85); ctx.fill()
        x += w; i += 1
    ctx.rectangle(-400, 760, W + 800, 700); setc(ctx, "#6c757d"); ctx.fill()
    ctx.rectangle(-400, 760, W + 800, 40); setc(ctx, "#e7f5ff"); ctx.fill()
    for x in range(-300, W + 400, 200): line(ctx, x, 1010, x + 100, 1010, 8, "#ffe066")

engine.BGS.update(dict(towntop=bg_towntop, helicab=bg_helicab, garage23=bg_garage23, ramp23=bg_ramp23, street23=bg_street23))

# ---------------------------------------------------------------- fx
def van(ctx, x, y, s, t, lights=False, tilt=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    rrect(ctx, -260, -230, 520, 210, 24); fs(ctx, "#f8f9fa", 7)
    rrect(ctx, 160, -200, 100, 90, 16); fs(ctx, "#a5d8ff", 5)
    rrect(ctx, -240, -170, 360, 70, 12); setc(ctx, "#f06595"); ctx.fill()
    text(ctx, "SHOE EXPRESS", -60, -122, 40, "#ffffff", fam="Inter ExtraBold")
    for wx in (-160, 170):
        ctx.arc(wx, -18, 48, 0, 2*math.pi); fs(ctx, "#343a40", 6); ctx.arc(wx, -18, 18, 0, 2*math.pi); setc(ctx, "#adb5bd"); ctx.fill()
    if lights:
        g = cairo.LinearGradient(260, -90, 900, -60); g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.8); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0)
        ctx.move_to(260, -110); ctx.line_to(900, -220); ctx.line_to(900, 60); ctx.line_to(260, -60); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.restore()

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "van":            # ("van", x, y, s[, x_to, lights, tilt])
        x = fx[1]
        if len(fx) > 4 and fx[4] is not None: x = fx[1] + (fx[4] - fx[1])*P(t, d, 0.05, 1)
        lights = fx[5] if len(fx) > 5 else False
        tilt = fx[6] if len(fx) > 6 else 0
        van(ctx, x, fx[2] + math.sin(t*14)*3, fx[3], t, lights, tilt)
    elif k == "fallneedle":   # ("fallneedle", x, y) needle spinning down
        x = fx[1]; y = fx[2] + 800*P(t, d, 0.2, 1)**2
        ctx.save(); ctx.translate(x, y); ctx.rotate(t*7)
        rrect(ctx, -70, -14, 130, 28, 7); fs(ctx, "#e7f5ff", 4); rrect(ctx, -60, -8, 70, 16, 4); setc(ctx, "#94d82d"); ctx.fill()
        line(ctx, 60, 0, 120, 0, 4, "#adb5bd"); ctx.restore()
    elif k == "fuelspray":    # ("fuelspray", x, y) fuel spraying from a cut line
        x, y = fx[1], fx[2]
        rng = random.Random(int(t*20))
        for i in range(24):
            a = rng.uniform(-0.4, 0.4); r = rng.uniform(20, 260)
            ctx.arc(x + math.cos(a)*r, y + math.sin(a)*r + r*r/900, rng.uniform(3, 7), 0, 2*math.pi); setc(ctx, "#ffd8a8", 0.8); ctx.fill()
    elif k == "gauge":        # ("gauge", x, y, from, to) fuel gauge needle falling
        x, y = fx[1], fx[2]
        v = fx[3] + (fx[4] - fx[3])*P(t, d, 0.1, 0.9)
        ctx.arc(x, y, 120, math.pi, 2*math.pi); fs(ctx, "#212529", 6)
        text(ctx, "E", x - 90, y - 20, 34, "#ff6b6b", fam="Inter ExtraBold"); text(ctx, "F", x + 90, y - 20, 34, "#ffffff", fam="Inter ExtraBold")
        a = math.pi + v*math.pi
        line(ctx, x, y, x + 100*math.cos(a), y + 100*math.sin(a), 8, "#ff6b6b")
    elif k == "boot":         # ("boot", x, y) a pink rain boot
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t*3)*0.1)
        rrect(ctx, -40, -150, 80, 150, 18); fs(ctx, "#f783ac", 6)
        rrect(ctx, -40, -40, 140, 50, 20); fs(ctx, "#f783ac", 6)
        ctx.restore()
    elif k == "barrier":      # ("barrier", x, y, broken)
        x, y = fx[1], fx[2]
        rrect(ctx, x - 30, y - 120, 60, 120, 8); fs(ctx, "#ffd43b", 5)
        ang = -1.2 if fx[3] else 0
        ctx.save(); ctx.translate(x, y - 100); ctx.rotate(ang)
        for i in range(6):
            ctx.rectangle(i*70, -14, 70, 28); setc(ctx, "#e03131" if i % 2 == 0 else "#ffffff"); ctx.fill()
        ctx.restore()
    elif k == "radio23":      # ("radio23", x, y) walkie-talkie with a crackle
        x, y = fx[1], fx[2]
        rrect(ctx, x - 50, y - 110, 100, 200, 18); fs(ctx, "#212529", 6)
        line(ctx, x + 25, y - 110, x + 25, y - 210, 10, "#212529")
        rrect(ctx, x - 32, y - 80, 64, 60, 8); setc(ctx, "#69db7c" if (t*4) % 1 < 0.6 else "#2b8a3e"); ctx.fill()
        for r in (60, 100, 140):
            ctx.arc(x + 25, y - 210, r*0.5 + (t*60) % 40, -1.2, -0.3); ctx.set_line_width(5); setc(ctx, "#ffe066", 0.7); ctx.stroke()
    elif k == "tanks23":      # ("tanks23", x, y) the dose canister
        x, y = fx[1], fx[2]
        rrect(ctx, x - 70, y - 200, 140, 200, 30); fs(ctx, "#e7f5ff", 6)
        rrect(ctx, x - 55, y - 120, 110, 110, 20); setc(ctx, "#94d82d", 0.85); ctx.fill()
        text(ctx, "120", x, y - 140, 40, OUT, fam="Inter ExtraBold")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title23(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "towntop"); horde(ctx, t, 16, 900, 0.5, 23, 1); ctx.restore()
    setc(ctx, "#1e2a33", 0.4); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 23", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "GOING DOWN", 0, 125, 110, "#ffffff", OUT, 14)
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

def art_brace(ctx, t, d):
    # a seated stick figure folding forward, head down
    fr = P(t, d, 0.05, 0.5)
    rrect(ctx, -560, 40, 200, 30, 8); fs(ctx, "#adb5bd", 4); line(ctx, -560, 70, -560, 180, 8, "#495057")
    a = -1.5 + 1.1*fr
    hx, hy = -460 + 150*math.cos(a), 40 + 150*math.sin(a)
    line(ctx, -460, 40, hx, hy, 14, OUT)
    ctx.arc(hx + 10, hy - 10, 34, 0, 2*math.pi); fs(ctx, "#ffe8cc", 5)
    line(ctx, -460, 40, -360, 40, 14, OUT); line(ctx, -360, 40, -360, 170, 14, OUT)
    text(ctx, "HEAD DOWN", -460, -200, 34, "#e8590c", fam="Inter ExtraBold")

def art_pass(ctx, t, d):
    rrect(ctx, -520, -120, 110, 260, 40); fs(ctx, "#e03131", 6)
    line(ctx, -465, -120, -465, -170, 14, OUT); line(ctx, -465, -170, -380, -190, 10, OUT)
    k = int(t*1.6) % 4
    for i, ch in enumerate("PASS"):
        text(ctx, ch, -630 + i*70, 210, 64, "#e8590c" if i == k else "#adb5bd", OUT if i == k else None, 5 if i == k else 0)

def art_skid(ctx, t, d):
    ctx.save(); ctx.translate(-450, 0); ctx.rotate(math.sin(t*2)*0.35)
    rrect(ctx, -110, -60, 220, 120, 30); fs(ctx, "#4dabf7", 6); ctx.restore()
    line(ctx, -450, -90, -450, -230, 10, "#2f9e44"); ctx.move_to(-480, -210); ctx.line_to(-450, -260); ctx.line_to(-420, -210); ctx.close_path(); setc(ctx, "#2f9e44"); ctx.fill()
    text(ctx, "LOOK + STEER HERE", -450, -280, 30, "#2f9e44", fam="Inter ExtraBold")

CARDS.update(dict(title23=c_title23,
    bracefact=_fact("BRACE FOR IMPACT", "bend forward, head down", "stops you flailing in a crash", "same for helicopters", art_brace),
    passfact=_fact("FIRE EXTINGUISHER: P.A.S.S.", "Pull · Aim · Squeeze · Sweep", "aim low, at the base", "then back away", art_pass),
    skidfact=_fact("SLIDING ON ICE", "don't slam the brakes", "look where you WANT to go", "and steer there, gently", art_skid)))

def c_question23(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHAT DO WE DO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("BACK TO THE DAM", "#ff8787"), ("TOMMY TO SAFETY", "#a5d8ff"), ("CHASE KANE", "#ffe066"))):
        x = -560 + i*560
        rrect(ctx, x - 260, -120, 520, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 42, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()
CARDS["question23"] = c_question23
