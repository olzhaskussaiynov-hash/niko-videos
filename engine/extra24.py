import math, random, cairo
import engine, scenes2, pastel, cards7, extra22, extra23
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra22 import horde, redeye_glow, bigheli
from extra23 import _fact, _stars, van

# ---------------------------------------------------------------- backgrounds
def bg_dealer24(ctx):
    # car dealership showroom at night: glass front, shiny cars, banners
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#e9ecef"); ctx.fill()
    ctx.rectangle(-400, -400, W + 800, 480); setc(ctx, "#ced4da"); ctx.fill()
    for x in range(-300, W + 400, 300):
        ctx.arc(x, 60, 26, 0, 2*math.pi); setc(ctx, "#fff9db"); ctx.fill()
    for x, c_ in ((150, "#e03131"), (820, "#1971c2"), (1500, "#f08c00")):
        rrect(ctx, x, 600, 460, 160, 70); fs(ctx, c_, 7)
        rrect(ctx, x + 90, 520, 260, 110, 40); fs(ctx, c_, 7)
        rrect(ctx, x + 120, 540, 200, 70, 20); setc(ctx, "#a5d8ff"); ctx.fill()
        for wx in (x + 90, x + 370):
            ctx.arc(wx, 770, 50, 0, 2*math.pi); fs(ctx, "#343a40", 6)
    rrect(ctx, 600, 150, 720, 110, 16); fs(ctx, "#1971c2", 6)
    text(ctx, "NEW CARS · BIG SALE", 960, 222, 54, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(-400, 840, W + 800, 600); setc(ctx, "#dee2e6"); ctx.fill()
    for x in range(-300, W + 400, 220): line(ctx, x, 840, x - 160, 1300, 3, "#adb5bd")

def bg_cargo24(ctx):
    # inside the back of the SHOE EXPRESS van: shelves of shoe boxes, rear doors
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#495057"); ctx.fill()
    rng = random.Random(24)
    for row in range(5):
        for i in range(-2, 16):
            x = i*150 + (row % 2)*60; y = 140 + row*150
            if 620 < x < 1300 and row > 1: continue
            rrect(ctx, x, y, 140, 130, 8); setc(ctx, rng.choice(("#f783ac", "#ffa94d", "#74c0fc", "#ffe066", "#b197fc"))); ctx.fill()
            rrect(ctx, x, y, 140, 130, 8); ctx.set_line_width(4); setc(ctx, OUT); ctx.stroke()
    rrect(ctx, 680, 300, 560, 560, 20); setc(ctx, "#1c2440"); ctx.fill()
    line(ctx, 960, 300, 960, 860, 10, "#212529")
    ctx.rectangle(-400, 900, W + 800, 500); setc(ctx, "#343a40"); ctx.fill()

def bg_tunnel24(ctx):
    # highway tunnel jammed with cars, half the lights dead, green exit signs
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#2b2f36"); ctx.fill()
    ctx.move_to(-400, 120); ctx.curve_to(400, -180, 1500, -180, W + 400, 120); ctx.line_to(W + 400, 900); ctx.line_to(-400, 900); ctx.close_path(); setc(ctx, "#3d434c"); ctx.fill()
    for i, x in enumerate(range(-200, W + 400, 280)):
        on = i % 3 != 1
        rrect(ctx, x, 70, 160, 26, 10); setc(ctx, "#ffe8a1" if on else "#495057"); ctx.fill()
        if on:
            g = cairo.RadialGradient(x + 80, 90, 5, x + 80, 90, 280); g.add_color_stop_rgba(0, 1, 0.93, 0.65, 0.35); g.add_color_stop_rgba(1, 1, 0.93, 0.65, 0)
            ctx.set_source(g); ctx.arc(x + 80, 90, 280, 0, 2*math.pi); ctx.fill()
    for x in (300, 1500):
        rrect(ctx, x, 380, 220, 300, 10); fs(ctx, "#2b8a3e", 5)
        text(ctx, "EXIT", x + 110, 450, 46, "#ffffff", fam="Inter ExtraBold")
        text(ctx, "→", x + 110, 530, 70, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(-400, 820, W + 800, 600); setc(ctx, "#495057"); ctx.fill()
    for x in range(-300, W + 400, 240): line(ctx, x, 1000, x + 120, 1000, 8, "#f8f9fa")

def bg_service24(ctx):
    # narrow emergency gallery: concrete, green lights, numbered doors
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#5c6670"); ctx.fill()
    ctx.move_to(-400, -100); ctx.line_to(760, 380); ctx.line_to(1160, 380); ctx.line_to(W + 400, -100); ctx.close_path(); setc(ctx, "#4a535c"); ctx.fill()
    ctx.move_to(-400, 1400); ctx.line_to(760, 700); ctx.line_to(1160, 700); ctx.line_to(W + 400, 1400); ctx.close_path(); setc(ctx, "#6f7a85"); ctx.fill()
    rrect(ctx, 780, 400, 360, 300, 10); fs(ctx, "#2b8a3e", 6)
    text(ctx, "EXIT 2", 960, 520, 60, "#ffffff", fam="Inter ExtraBold"); text(ctx, "500 m", 960, 610, 44, "#d3f9d8", fam="Inter ExtraBold")
    for x, y in ((200, 260), (1720, 260)):
        ctx.arc(x, y, 30, 0, 2*math.pi); setc(ctx, "#69db7c", 0.9); ctx.fill()
    line(ctx, -400, 380, 760, 700, 6, "#343a40"); line(ctx, W + 400, 380, 1160, 700, 6, "#343a40")

def bg_riverroad24(ctx):
    # dawn road along the frozen river, the dam far ahead with floodlights
    sky(ctx, "#ff922b", "#364fc7", 600)
    ctx.rectangle(1050, 260, 760, 340); setc(ctx, "#868e96"); ctx.fill()
    ctx.rectangle(1050, 250, 760, 26); setc(ctx, "#ced4da"); ctx.fill()
    for x in range(1080, 1800, 120):
        g = cairo.RadialGradient(x, 250, 3, x, 250, 70); g.add_color_stop_rgba(0, 1, 1, 0.85, 0.9); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        ctx.set_source(g); ctx.arc(x, 250, 70, 0, 2*math.pi); ctx.fill()
    rng = random.Random(7)
    for i in range(30):
        x = rng.uniform(-300, 1050); h = rng.uniform(140, 300)
        ctx.move_to(x, 620); ctx.line_to(x + 60, 620 - h); ctx.line_to(x + 120, 620); ctx.close_path(); setc(ctx, "#1b4332"); ctx.fill()
    ctx.rectangle(-400, 600, W + 800, 160); setc(ctx, "#d0ebff"); ctx.fill()
    ctx.rectangle(-400, 760, W + 800, 700); setc(ctx, "#e9ecef"); ctx.fill()
    for x in range(-300, W + 400, 260): line(ctx, x, 960, x + 130, 960, 8, "#ffd43b")

engine.BGS.update(dict(dealer24=bg_dealer24, cargo24=bg_cargo24, tunnel24=bg_tunnel24, service24=bg_service24, riverroad24=bg_riverroad24))

# ---------------------------------------------------------------- fx
def logtruck24(ctx, x, y, s, logs=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, 120, -260, 220, 220, 24); fs(ctx, "#e03131", 7)
    rrect(ctx, 200, -230, 110, 90, 14); setc(ctx, "#a5d8ff"); ctx.fill()
    rrect(ctx, -420, -80, 560, 50, 10); fs(ctx, "#495057", 6)
    if logs:
        for i in range(3):
            for j in range(3 - i):
                ctx.arc(-340 + j*140 + i*70, -120 - i*80, 42, 0, 2*math.pi); fs(ctx, "#a47148", 5)
                ctx.arc(-340 + j*140 + i*70, -120 - i*80, 16, 0, 2*math.pi); setc(ctx, "#e6b98a"); ctx.fill()
    for wx in (-330, -170, 240):
        ctx.arc(wx, -20, 50, 0, 2*math.pi); fs(ctx, "#212529", 6)
    ctx.restore()

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "glassburst":     # ("glassburst", x, y) tempered glass breaking into small cubes
        x, y = fx[1], fx[2]; fr = P(t, d, 0.0, 0.7)
        rng = random.Random(9)
        for i in range(90):
            a = rng.uniform(0, 2*math.pi); r = rng.uniform(20, 520)*fr
            px, py = x + math.cos(a)*r, y + math.sin(a)*r + 300*fr*fr
            ctx.rectangle(px, py, 14, 14); setc(ctx, "#d0ebff", 0.9*(1 - fr*0.5)); ctx.fill()
    elif k == "boxes":        # ("boxes", x, y) shoe boxes flying
        x, y = fx[1], fx[2]; fr = P(t, d, 0.05, 0.9)
        rng = random.Random(4)
        for i in range(8):
            ax = rng.uniform(-500, 500); ay = rng.uniform(-300, 100)
            ctx.save(); ctx.translate(x + ax*fr, y + ay*fr + 300*fr*fr); ctx.rotate(fr*rng.uniform(-4, 4))
            rrect(ctx, -60, -40, 120, 80, 6); fs(ctx, rng.choice(("#f783ac", "#ffa94d", "#74c0fc")), 5); ctx.restore()
    elif k == "crates24":     # ("crates24", x, y, n_left)  two dose crates marked 60
        x, y = fx[1], fx[2]
        for i in range(fx[3]):
            cx = x + i*300
            rrect(ctx, cx - 130, y - 160, 260, 160, 14); fs(ctx, "#e7f5ff", 6)
            rrect(ctx, cx - 100, y - 130, 200, 70, 10); setc(ctx, "#94d82d", 0.9); ctx.fill()
            text(ctx, "60", cx, y - 78, 52, OUT, fam="Inter ExtraBold")
    elif k == "logtruck24":   # ("logtruck24", x0, x1, y, s, logs)
        fr = P(t, d, 0.02, 1); x = fx[1] + (fx[2] - fx[1])*fr
        logtruck24(ctx, x, fx[3] + math.sin(t*12)*2, fx[4], fx[5])
    elif k == "rolllogs":     # ("rolllogs", x0, x1, y) logs rolling across the road
        fr = P(t, d, 0.05, 1)
        for i in range(5):
            x = fx[1] + (fx[2] - fx[1])*fr - i*170; y = fx[3] - (i % 2)*40
            ctx.save(); ctx.translate(x, y); ctx.rotate(fr*14 + i)
            ctx.arc(0, 0, 60, 0, 2*math.pi); fs(ctx, "#a47148", 6)
            ctx.arc(0, 0, 24, 0, 2*math.pi); setc(ctx, "#e6b98a"); ctx.fill()
            line(ctx, -50, 0, 50, 0, 4, "#7f5539"); ctx.restore()
    elif k == "exitsign":     # ("exitsign", x, y) glowing green EXIT door
        x, y = fx[1], fx[2]
        g = cairo.RadialGradient(x, y - 200, 10, x, y - 200, 260); g.add_color_stop_rgba(0, 0.4, 1, 0.5, 0.45); g.add_color_stop_rgba(1, 0.4, 1, 0.5, 0)
        ctx.set_source(g); ctx.arc(x, y - 200, 260, 0, 2*math.pi); ctx.fill()
        rrect(ctx, x - 110, y - 320, 220, 320, 12); fs(ctx, "#495057", 6)
        rrect(ctx, x - 90, y - 400, 180, 60, 8); fs(ctx, "#2b8a3e", 5)
        text(ctx, "EXIT", x, y - 355, 36, "#ffffff", fam="Inter ExtraBold")
    elif k == "chain24":      # ("chain24", x, y) chain + padlock on a door
        x, y = fx[1], fx[2]
        for i in range(8):
            ctx.save(); ctx.translate(x - 160 + i*44, y + math.sin(i)*8); ctx.scale(1, 0.6)
            ctx.arc(0, 0, 22, 0, 2*math.pi); ctx.set_line_width(9); setc(ctx, "#adb5bd"); ctx.stroke(); ctx.restore()
        rrect(ctx, x - 30, y - 10, 60, 70, 10); fs(ctx, "#ffd43b", 5)
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title24(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "riverroad24"); horde(ctx, t, 18, 900, 0.5, 24, 1); ctx.restore()
    setc(ctx, "#1e2a33", 0.4); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 24", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE RACE BACK", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def art_glass(ctx, t, d):
    rng = random.Random(3)
    for i in range(40):
        ctx.rectangle(-640 + rng.uniform(0, 260), -120 + rng.uniform(0, 240), 16, 16); setc(ctx, "#74c0fc", 0.9); ctx.fill()
    rrect(ctx, -620, -190, 230, 40, 8); setc(ctx, "#1c7ed6", 0.25); ctx.fill()
    text(ctx, "SIDE = CUBES", -505, -220, 30, "#1c7ed6", fam="Inter ExtraBold")

def art_tunnel(ctx, t, d):
    ctx.move_to(-700, 150); ctx.curve_to(-700, -200, -260, -200, -260, 150); ctx.close_path(); fs(ctx, "#495057", 6)
    for i, x in enumerate((-640, -480, -320)):
        rrect(ctx, x - 26, 40, 52, 70, 6); setc(ctx, "#2b8a3e"); ctx.fill()
    line(ctx, -640, 170, -320, 170, 6, "#e8590c")
    text(ctx, "≤ 500 m", -480, 230, 38, "#e8590c", fam="Inter ExtraBold")

def art_voice(ctx, t, d):
    extra22.redeye_glow  # keep import used
    from extra8 import dog
    dog(ctx, -470, 120, 1.1, 1, t, "happy", False)
    for r in (60, 100, 140):
        ctx.arc(-660, -60, r*0.5 + (t*50) % 40, -0.6, 0.6); ctx.set_line_width(6); setc(ctx, "#e8590c", 0.8); ctx.stroke()
    text(ctx, "82%", -470, -170, 64, "#e8590c", OUT, 5)

CARDS.update(dict(title24=c_title24,
    glassfact=_fact("CAR GLASS", "side windows: tempered glass", "breaks into small blunt cubes", "windshield: glued layers, holds", art_glass),
    tunnelfact=_fact("LONG ROAD TUNNELS", "emergency exits — green doors", "EU rule: max 500 m apart", "follow the green signs", art_tunnel),
    voicefact=_fact("DOGS KNOW YOUR VOICE", "dogs found their owner by voice", "in 82% of tries (2022 study)", "no smell, no sight — just voice", art_voice)))

def c_question24(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHAT DO WE DO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("DOSE FOR JACKSON", "#ff8787"), ("SAVE ALL 60", "#a5d8ff"), ("CHASE KANE", "#ffe066"))):
        x = -560 + i*560
        rrect(ctx, x - 260, -120, 520, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 42, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()
CARDS["question24"] = c_question24
