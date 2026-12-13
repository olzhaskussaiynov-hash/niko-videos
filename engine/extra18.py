import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra12 import pine

def plane(ctx, x, y, s, f=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s)
    ctx.move_to(-260, 0); ctx.curve_to(-200, -40, 200, -40, 260, -10); ctx.curve_to(200, 30, -200, 30, -260, 0); fs(ctx, "#495057", 6)
    ctx.move_to(-40, -10); ctx.line_to(60, -170); ctx.line_to(110, -170); ctx.line_to(60, -10); ctx.close_path(); fs(ctx, "#343a40", 5)
    ctx.move_to(-40, 10); ctx.line_to(60, 170); ctx.line_to(110, 170); ctx.line_to(60, 10); ctx.close_path(); fs(ctx, "#343a40", 5)
    ctx.move_to(-230, -10); ctx.line_to(-270, -90); ctx.line_to(-240, -90); ctx.line_to(-190, -10); ctx.close_path(); fs(ctx, "#343a40", 5)
    text(ctx, "GENVITA", 0, 10, 34, "#8ce99a", fam="Inter ExtraBold")
    ctx.restore()

# ---------------- backgrounds
def bg_dawnlake(ctx):
    sky(ctx, "#7048e8", "#ffc078", 560)
    ctx.arc(1400, 560, 90, math.pi, 2*math.pi); setc(ctx, "#fff3bf"); ctx.fill()
    ctx.move_to(-400, 560); ctx.curve_to(200, 500, 500, 520, 800, 560); ctx.close_path(); setc(ctx, "#5c4d7d"); ctx.fill()
    ctx.rectangle(-400, 560, W+800, 900); setc(ctx, "#e5dbff"); ctx.fill()
    rng = random.Random(2)
    for i in range(30):
        x = rng.uniform(-300, W + 300); y = rng.uniform(600, 1080)
        line(ctx, x, y, x + rng.uniform(80, 220), y + rng.uniform(-6, 6), 3, "#d0bfff")

def bg_sunice(ctx):
    sky(ctx, "#74c0fc", "#e7f5ff", 560)
    ctx.arc(1500, 180, 120, 0, 2*math.pi); setc(ctx, "#fff9db"); ctx.fill()
    ctx.move_to(900, 560); ctx.curve_to(1100, 470, 1500, 460, 1800, 520); ctx.line_to(2000, 560); ctx.close_path(); setc(ctx, "#5c7cba"); ctx.fill()
    rrect(ctx, 1320, 470, 160, 60, 6); setc(ctx, "#ced4da"); ctx.fill()
    ctx.rectangle(-400, 560, W+800, 900); setc(ctx, "#ffffff"); ctx.fill()

def bg_openlead(ctx):
    sky(ctx, "#0b1736", "#2c3e74", 560)
    rng = random.Random(8)
    for i in range(60):
        ctx.arc(rng.uniform(-300, W+300), rng.uniform(-300, 450), rng.uniform(1.5, 3.5), 0, 2*math.pi); setc(ctx, "#ffffff", 0.7); ctx.fill()
    ctx.rectangle(-400, 560, W+800, 900); setc(ctx, "#5c7cba"); ctx.fill()
    ctx.move_to(-400, 760); ctx.curve_to(400, 700, 1200, 820, W + 400, 740); ctx.line_to(W + 400, 880); ctx.curve_to(1200, 960, 400, 840, -400, 900); ctx.close_path()
    setc(ctx, "#0b0f1a"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#a5d8ff"); ctx.stroke()

engine.BGS.update(dict(dawnlake=bg_dawnlake, sunice=bg_sunice, openlead=bg_openlead))

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "plane":        # ("plane", x0, x1, y, s, f)
        fr = P(t, d, 0, 1)
        plane(ctx, fx[1] + (fx[2] - fx[1])*fr, fx[3] + math.sin(t*1.5)*8, fx[4], fx[5])
    elif k == "flareglow":  # ("flareglow", x, y, r)
        x, y, r = fx[1], fx[2], fx[3]*(1 + 0.08*math.sin(t*14))
        g = cairo.RadialGradient(x, y, 5, x, y, r); g.add_color_stop_rgba(0, 1, 0.3, 0.3, 0.85); g.add_color_stop_rgba(1, 1, 0, 0, 0)
        ctx.set_source(g); ctx.arc(x, y, r, 0, 2*math.pi); ctx.fill()
        ctx.arc(x, y, 14, 0, 2*math.pi); setc(ctx, "#fff5f5"); ctx.fill()
    elif k == "glare":
        g = cairo.RadialGradient(W/2, H*0.7, 50, W/2, H*0.7, 1300); g.add_color_stop_rgba(0, 1, 1, 1, 0.28 + 0.06*math.sin(t*3)); g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        ctx.set_source(g); ctx.rectangle(-500, -500, W+1000, H+1000); ctx.fill()
    elif k == "veins":      # ("veins", x, y, grow)
        fr = P(t, d, 0, 1)*fx[3]
        for i in range(5):
            a = -1.2 + i*0.35
            ctx.move_to(fx[1], fx[2])
            ctx.line_to(fx[1] + math.cos(a)*120*fr, fx[2] + math.sin(a)*120*fr - 40*fr)
            ctx.set_line_width(6); setc(ctx, "#2b8a3e"); ctx.stroke()
    elif k == "package":    # ("package", x, y0, y1) parachute drop
        fr = P(t, d, 0, 0.9); y = fx[2] + (fx[3] - fx[2])*fr; x = fx[1] + math.sin(t*2)*30
        ctx.arc(x, y - 160, 110, math.pi, 2*math.pi); fs(ctx, "#ff6b6b", 5)
        for dx in (-100, 0, 100): line(ctx, x + dx, y - 160, x, y - 30, 3, OUT)
        rrect(ctx, x - 45, y - 40, 90, 70, 8); fs(ctx, "#ffd43b", 5)
    elif k == "square":     # expanding square on a mini map
        x, y = fx[1], fx[2]
        rrect(ctx, x - 200, y - 200, 400, 400, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill()
        pts = [(0, 0)]; dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]; L = 30; cx_, cy_ = 0, 0
        for i in range(9):
            dx, dy = dirs[i % 4]; ln = L*((i // 2) + 1); cx_ += dx*ln; cy_ += dy*ln; pts.append((cx_, cy_))
        n = 1 + int(P(t, d, 0, 0.9)*(len(pts) - 1))
        ctx.move_to(x + pts[0][0], y + pts[0][1])
        for p in pts[1:n + 1]: ctx.line_to(x + p[0], y + p[1])
        ctx.set_line_width(5); setc(ctx, "#ff6b6b"); ctx.stroke()
        ctx.arc(x, y, 9, 0, 2*math.pi); setc(ctx, "#51cf66"); ctx.fill()
    elif k == "splash":     # ("splash", x, y)
        for i in range(8):
            a = math.pi*(1.1 + 0.8*i/7); r = 40 + 60*abs(math.sin(t*3 + i))
            ctx.arc(fx[1] + math.cos(a)*r, fx[2] + math.sin(a)*r, 12, 0, 2*math.pi); setc(ctx, "#a5d8ff"); ctx.fill()
        ctx.save(); ctx.translate(fx[1], fx[2]); ctx.scale(1, 0.25); ctx.arc(0, 0, 90 + 30*math.sin(t*4), 0, 2*math.pi); ctx.restore()
        ctx.set_line_width(5); setc(ctx, "#d0ebff"); ctx.stroke()
    elif k == "wallmsg":    # marker note on the wall
        x, y = fx[1], fx[2]
        rrect(ctx, x - 330, y - 150, 660, 300, 10); setc(ctx, "#f8f9fa", 0.92); ctx.fill()
        for i, l in enumerate(("STATION ZERO = OLD DAM", "BIG MACHINE: 1 DOG = 1000", "DON'T TRADE TOMMY  - V")):
            if t > 0.4 + i*0.6:
                text(ctx, l, x, y - 70 + i*80, 46, "#c92a2a" if i == 2 else "#1c3d7a", fam="Inter ExtraBold")
    elif k == "clock18":
        rrect(ctx, 60, 140, 480, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, fx[1], 300, 197, 34, "#ff6b6b")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

def c_title18(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "dawnlake"); ctx.restore()
    setc(ctx, "#1e2a33", 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 18", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE ULTIMATUM", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def c_coldfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "FALLING INTO ICE WATER: 1 – 10 – 1")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    for i, (n, lbl, c_) in enumerate((("1", "minute: gasp — control your breathing", "#e03131"), ("10", "minutes: useful movement — get out", "#f08c00"), ("1", "hour: before cold knocks you out", "#1c7ed6"))):
        if t/d > 0.12 + i*0.22:
            text(ctx, n, -520, -110 + i*110, 90, c_, OUT, 5)
            text(ctx, lbl, 80, -110 + i*110, 42, OUT, fam="Inter ExtraBold")
    if t/d > 0.8: text(ctx, "a rough guide, not a stopwatch", 0, 220, 36, "#868e96", fam="Inter ExtraBold")
    ctx.restore()

def c_searchfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "HOW SEARCH PLANES HUNT")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    pts = [(0, 0)]; dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]; L = 26; x_, y_ = 0, 0
    for i in range(9):
        dx, dy = dirs[i % 4]; ln = L*((i // 2) + 1); x_ += dx*ln; y_ += dy*ln; pts.append((x_, y_))
    n = 1 + int(P(t, d, 0.05, 0.6)*(len(pts) - 1))
    ctx.move_to(-420 + pts[0][0], pts[0][1])
    for p in pts[1:n + 1]: ctx.line_to(-420 + p[0], p[1])
    ctx.set_line_width(6); setc(ctx, "#e03131"); ctx.stroke()
    text(ctx, "EXPANDING SQUARE", 230, -90, 62, "#e8590c", OUT, 5)
    text(ctx, "spiral out from the last known spot", 230, 10, 44, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "used when they know roughly where you are", 230, 100, 38, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_snowfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "SNOW BLINDNESS")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.arc(-440, -40, 80, 0, 2*math.pi); setc(ctx, "#fcc419"); ctx.fill()
    for i in range(5):
        line(ctx, -440, -40, -440 + (i - 2)*70, 160, 6, "#fab005")
    rrect(ctx, -560, 150, 240, 40, 8); fs(ctx, "#ffffff", 4)
    text(ctx, "snow reflects 80%+ of UV", 230, -90, 56, "#e8590c", OUT, 5)
    text(ctx, "it can sunburn your eyes", 230, 10, 50, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "blurry, painful — even in winter", 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_question18(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHERE DO WE GO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("STATION ZERO", "#ff8787"), ("NORTH ZONE", "#a5d8ff"))):
        x = -380 + i*760
        rrect(ctx, x - 320, -120, 640, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 60, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title18=c_title18, coldfact=c_coldfact, searchfact=c_searchfact, snowfact=c_snowfact, question18=c_question18))
