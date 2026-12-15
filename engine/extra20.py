import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18, extra19
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra12 import pine, snowground
from extra19 import dam

engine.KINDS['kane'] = dict(body="#f8f9fa", head="#ffffff", shoe="#c92a2a", hair="#1a1a1a", bun=True, glasses=True, coat=True)
engine.KINDS['caleb'] = dict(body="#868e96", head="#ffffff", shoe="#343a40", hair="#7f5539")

def logtruck(ctx, x, y, s=1.0, f=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s)
    rrect(ctx, -330, -150, 420, 30, 6); fs(ctx, "#495057", 5)
    for i in range(3):
        for j in range(4 - i % 2):
            cx = -300 + j*100 + (i % 2)*50; cy = -190 - i*62
            ctx.arc(cx, cy, 34, 0, 2*math.pi); fs(ctx, "#b08968", 5)
            ctx.arc(cx, cy, 14, 0, 2*math.pi); fs(ctx, "#e6ccb2", 3)
    for xx in (-330, 80): rrect(ctx, xx, -360, 14, 240, 4); fs(ctx, "#343a40", 4)
    rrect(ctx, 100, -260, 190, 140, 18); fs(ctx, "#c92a2a", 6)
    rrect(ctx, 150, -240, 110, 60, 8); fs(ctx, "#a5d8ff", 5)
    for wx in (-250, -110, 200):
        ctx.arc(wx, -110, 46, 0, 2*math.pi); fs(ctx, "#212529", 6)
        ctx.arc(wx, -110, 18, 0, 2*math.pi); fs(ctx, "#adb5bd", 4)
    ctx.restore()

def bg_gateyard(ctx):
    sky(ctx, "#0b1736", "#2c3e74", 560)
    dam(ctx, -300, 2220, 120, 760, lights=True)
    rrect(ctx, 640, 380, 640, 380, 10); fs(ctx, "#343a40", 7)
    for x in range(660, 1280, 60): line(ctx, x, 390, x, 750, 5, "#495057")
    text(ctx, "STATION ZERO", 960, 350, 54, "#ff6b6b", fam="Inter ExtraBold")
    ctx.rectangle(-400, 760, W + 800, 600); setc(ctx, "#c5d1e8"); ctx.fill()
    for x in range(-300, 600, 70): line(ctx, x, 640, x, 790, 4, "#495057")
    for x in range(1340, 2300, 70): line(ctx, x, 640, x, 790, 4, "#495057")
    line(ctx, -300, 660, 600, 660, 3, "#868e96"); line(ctx, 1340, 660, 2300, 660, 3, "#868e96")

def bg_logroad(ctx):
    sky(ctx, "#ffa94d", "#ffe8cc", 600)
    for x, h in ((-200, 360), (60, 420), (300, 300), (1500, 380), (1760, 440), (2000, 320)): pine(ctx, x, 700, h, "#2f4f4f")
    ctx.rectangle(-400, 680, W + 800, 700); setc(ctx, "#e9ecef"); ctx.fill()
    ctx.move_to(-400, 900); ctx.line_to(W + 400, 900); ctx.line_to(W + 400, 1060); ctx.line_to(-400, 1060); ctx.close_path(); setc(ctx, "#adb5bd"); ctx.fill()
    for x in range(-400, W + 400, 160): rrect(ctx, x, 975, 80, 10, 3); setc(ctx, "#f8f9fa"); ctx.fill()
    rrect(ctx, 1380, 560, 200, 260, 8); fs(ctx, "#dee2e6", 6)
    rrect(ctx, 1410, 600, 140, 80, 6); fs(ctx, "#ffd43b", 5)
    text(ctx, "GENVITA", 1480, 790, 34, "#2f9e44", fam="Inter ExtraBold")
    for i in range(8):
        c_ = "#e03131" if i % 2 == 0 else "#ffffff"
        ctx.save(); ctx.translate(1600 + i*60, 860); ctx.rectangle(0, 0, 60, 20); setc(ctx, c_); ctx.fill(); ctx.restore()

def bg_spillway(ctx):
    sky(ctx, "#a5d8ff", "#e7f5ff", 300)
    ctx.rectangle(-400, -400, W + 800, 1100); setc(ctx, "#868e96"); ctx.fill()
    for y in range(0, 700, 90): line(ctx, -400, y, W + 400, y, 3, "#6c757d")
    # spillway curtain
    g = cairo.LinearGradient(1100, 0, 1700, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0.75); g.add_color_stop_rgba(0.5, 0.85, 0.93, 1, 0.95); g.add_color_stop_rgba(1, 1, 1, 1, 0.75)
    ctx.rectangle(1100, -400, 600, 1100); ctx.set_source(g); ctx.fill()
    for x in range(1110, 1700, 40): line(ctx, x, -400, x + 10, 700, 3, "#d0ebff")
    # little steel door
    rrect(ctx, 520, 420, 200, 280, 8); fs(ctx, "#a0522d", 7)
    for y in (480, 560, 640): line(ctx, 530, y, 710, y, 3, "#7f3f1e")
    ctx.arc(690, 570, 12, 0, 2*math.pi); fs(ctx, "#ffd43b", 4)
    text(ctx, "G-1", 620, 460, 34, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(-400, 700, W + 800, 600); setc(ctx, "#d0ebff"); ctx.fill()
    for x in range(1050, 1800, 90):
        ctx.arc(x, 720, 70, math.pi, 2*math.pi); setc(ctx, "#ffffff", 0.9); ctx.fill()
    for x, y in ((200, 900), (800, 960), (1500, 920)):
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.25); ctx.arc(0, 0, 120, 0, 2*math.pi); ctx.restore(); setc(ctx, "#74c0fc", 0.5); ctx.fill()

def bg_gallery(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#2b2f36"); ctx.fill()
    # tunnel perspective
    ctx.move_to(-400, -100); ctx.line_to(760, 330); ctx.line_to(1160, 330); ctx.line_to(W + 400, -100); ctx.line_to(W + 400, H + 400); ctx.line_to(1160, 620); ctx.line_to(760, 620); ctx.line_to(-400, H + 400); ctx.close_path()
    setc(ctx, "#5c636a"); ctx.fill()
    rrect(ctx, 760, 330, 400, 290, 6); fs(ctx, "#0b0f14", 5)
    ctx.move_to(-400, H + 400); ctx.line_to(760, 620); ctx.line_to(1160, 620); ctx.line_to(W + 400, H + 400); ctx.close_path(); setc(ctx, "#495057"); ctx.fill()
    for i in range(6):
        fr = i/6.0; y = -100 + (330 + 100)*fr; x0 = -400 + (760 + 400)*fr; x1 = W + 400 - (W + 400 - 1160)*fr
        line(ctx, x0, y, x1, y, 2, "#495057")
        lx = (x0 + x1)/2; ly = y + 30
        g = cairo.RadialGradient(lx, ly, 2, lx, ly, 160*(1 - fr) + 30); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
        ctx.set_source(g); ctx.arc(lx, ly, 160*(1 - fr) + 30, 0, 2*math.pi); ctx.fill()
    for yy, col in ((150, "#868e96"), (210, "#a61e4d")):
        ctx.move_to(-400, yy); ctx.line_to(760, 360 + (yy - 150)*0.3); ctx.set_line_width(22); setc(ctx, col); ctx.stroke()
    for x, y in ((500, 950), (1300, 1000), (900, 800)):
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.2); ctx.arc(0, 0, 140, 0, 2*math.pi); ctx.restore(); setc(ctx, "#74c0fc", 0.35); ctx.fill()

def bg_stairshaft(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#495057"); ctx.fill()
    for i in range(12):
        y = 1000 - i*90; x = 200 + (i % 2)*500
        rrect(ctx, x, y, 900, 24, 4); fs(ctx, "#adb5bd", 4)
        line(ctx, x, y - 60, x + 900, y - 60, 4, "#f08c00")
        for k in range(0, 900, 150): line(ctx, x + k, y - 60, x + k, y, 3, "#f08c00")
    g = cairo.RadialGradient(960, 120, 10, 960, 120, 500); g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.6); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(g); ctx.arc(960, 120, 500, 0, 2*math.pi); ctx.fill()
    rrect(ctx, 820, 40, 280, 70, 8); fs(ctx, "#343a40", 5)
    for x in range(830, 1100, 30): line(ctx, x, 45, x, 105, 4, "#868e96")

def bg_machroom(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#1b1f2a"); ctx.fill()
    for x in range(-400, W + 400, 140): line(ctx, x, -400, x, 780, 3, "#252b38")
    # the machine
    rrect(ctx, 620, 80, 680, 560, 20); fs(ctx, "#495057", 7)
    for i, cx in enumerate((720, 960, 1200)):
        rrect(ctx, cx - 70, 140, 140, 300, 60); fs(ctx, "#c5f6fa", 6)
        h = 120 + i*50
        rrect(ctx, cx - 60, 430 - h, 120, h, 50); setc(ctx, "#ff6b6b" if i == 1 else "#ffd43b", 0.85); ctx.fill()
    rrect(ctx, 760, 480, 400, 120, 10); fs(ctx, "#212529", 5)
    text(ctx, "DOSES: 0/1000", 960, 555, 42, "#c6ff3d", fam="Inter ExtraBold")
    # cages
    for x in (60, 1500):
        rrect(ctx, x, 420, 360, 340, 8); fs(ctx, "#2b2f36", 6)
        rng = random.Random(x)
        for i in range(9):
            hx, hy = x + 30 + i*36, 520 + rng.uniform(0, 160)
            ctx.arc(hx, hy, 20, 0, 2*math.pi); fs(ctx, "#ffffff", 3)
            ctx.arc(hx - 7, hy - 4, 3, 0, 2*math.pi); ctx.arc(hx + 7, hy - 4, 3, 0, 2*math.pi); setc(ctx, OUT); ctx.fill()
        for k in range(x + 20, x + 360, 34): line(ctx, k, 420, k, 760, 4, "#868e96")
        for i in range(6):
            hx = x + 40 + i*55; hy = 600 + (i % 3)*30
            ctx.arc(hx, hy, 9, 0, 2*math.pi); fs(ctx, "#ffd8a8", 2)
    ctx.rectangle(-400, 780, W + 800, 600); setc(ctx, "#343a40"); ctx.fill()

engine.BGS.update(dict(gateyard=bg_gateyard, logroad=bg_logroad, spillway=bg_spillway, gallery=bg_gallery, stairshaft=bg_stairshaft, machroom=bg_machroom))

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "logtruck":       # ("logtruck", x or (x0,x1), y, s, f)
        x = fx[1]
        if isinstance(x, tuple): x = x[0] + (x[1] - x[0])*P(t, d, 0, 1)
        logtruck(ctx, x, fx[2] + math.sin(t*12)*2, fx[3], fx[4])
    elif k == "gateclose":    # dark steel gate panel slides down
        fr = P(t, d, 0.3, 0.9)
        rrect(ctx, 640, 380, 640, 380*fr, 6); fs(ctx, "#212529", 6)
    elif k == "waterrise":    # ("waterrise", y0, y1)
        y = fx[1] + (fx[2] - fx[1])*P(t, d, 0, 1)
        ctx.rectangle(-400, y, W + 800, 1600); setc(ctx, "#1c7ed6", 0.55); ctx.fill()
        for i in range(12):
            x = (i*190 + t*120) % (W + 400) - 200
            line(ctx, x, y + 6 + math.sin(t*4 + i)*4, x + 80, y + 6 + math.sin(t*4 + i)*4, 4, "#d0ebff")
    elif k == "grate":        # looking up through a floor grate
        for x in range(-400, W + 400, 160): line(ctx, x, -400, x, H + 400, 7, (0.05, 0.05, 0.07, 0.55))
        for y in range(-400, H + 400, 160): line(ctx, -400, y, W + 400, y, 7, (0.05, 0.05, 0.07, 0.55))
        g = cairo.RadialGradient(W/2, H/2, 300, W/2, H/2, 1100); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.75)
        ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    elif k == "key":          # ("key", x, y)
        x, y = fx[1], fx[2] - 20*P(t, d, 0, 0.4)
        ctx.save(); ctx.translate(x, y); ctx.scale(1.6, 1.6); ctx.translate(-x, -y)
        ctx.arc(x - 70, y, 40, 0, 2*math.pi); ctx.set_line_width(16); setc(ctx, "#f2c94c"); ctx.stroke()
        rrect(ctx, x - 30, y - 10, 170, 20, 6); setc(ctx, "#f2c94c"); ctx.fill()
        for dx in (100, 130): rrect(ctx, x + dx, y, 16, 36, 4); setc(ctx, "#f2c94c"); ctx.fill()
        ctx.restore()
    elif k == "spray":        # icy spray from the spillway
        rng = random.Random(int(t*12))
        for i in range(70):
            ctx.arc(rng.uniform(900, 1900), rng.uniform(0, 1000), rng.uniform(2, 6), 0, 2*math.pi); setc(ctx, "#ffffff", 0.7); ctx.fill()
    elif k == "steamcup":     # thermos tea steaming on a lock
        for i in range(5):
            y = fx[2] - ((t*60 + i*40) % 200)
            ctx.arc(fx[1] + math.sin(t*2 + i)*20, y, 30, 0, 2*math.pi); setc(ctx, "#ffffff", 0.25); ctx.fill()
    elif k == "chair":        # Tommy strapped in a chair
        x, y = fx[1], fx[2]
        rrect(ctx, x - 90, y - 260, 180, 280, 16); fs(ctx, "#212529", 6)
        for yy in (y - 120, y - 40): rrect(ctx, x - 110, yy, 220, 18, 6); setc(ctx, "#e03131"); ctx.fill()
    elif k == "speaker":      # loudspeaker waves
        for i in range(3):
            r_ = 40 + ((t*120 + i*50) % 150)
            ctx.arc(fx[1], fx[2], r_, -0.6, 0.6); ctx.set_line_width(6); setc(ctx, "#ffffff", 1 - r_/190); ctx.stroke()
    elif k == "clock20":
        rrect(ctx, 60, 140, 520, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, fx[1], 320, 197, 34, "#ff6b6b")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

def c_title20(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "gallery"); ctx.restore()
    setc(ctx, "#1e2a33", 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 20", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE TUNNEL", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def c_snowfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY SNOW HIDES YOU")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rng = random.Random(4)
    rrect(ctx, -620, -150, 380, 300, 30); fs(ctx, "#e7f5ff", 5)
    for i in range(60):
        ctx.arc(rng.uniform(-600, -260), rng.uniform(-130, 130), rng.uniform(4, 10), 0, 2*math.pi); fs(ctx, "#a5d8ff", 2)
    text(ctx, "fresh snow = 90–95% air", 230, -90, 50, "#e8590c", OUT, 5)
    text(ctx, "trapped air blocks heat", 230, 10, 48, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "and blocks the wind", 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_spillfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY DAMS HAVE SPILLWAYS")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    dam(ctx, -600, -300, -140, 170, lights=False)
    fr = P(t, d, 0.1, 0.8)
    rrect(ctx, -480, -140, 60, 310*fr, 10); setc(ctx, "#74c0fc"); ctx.fill()
    text(ctx, "spillway = safety valve", 230, -90, 50, "#e8590c", OUT, 5)
    text(ctx, "water over the top = failure", 230, 10, 44, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "~1 in 3 US dam failures", 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_drainfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "DAMS LEAK. ON PURPOSE.")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    dam(ctx, -620, -260, -150, 180, lights=False)
    rrect(ctx, -470, 60, 70, 50, 20); fs(ctx, "#343a40", 4)
    for i in range(5):
        y = -120 + ((t*120 + i*50) % 180)
        ctx.arc(-435, y, 9, 0, 2*math.pi); setc(ctx, "#1c7ed6"); ctx.fill()
    text(ctx, "water seeps through concrete", 230, -90, 44, "#e8590c", OUT, 5)
    text(ctx, "drains + galleries catch it", 230, 10, 46, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "less push = safer dam", 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_question20(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHAT DO WE DO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("GO UP TO KANE", "#ff8787"), ("CALEB'S SHAFT", "#ffe066"), ("DIVE BACK", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 260, -120, 520, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 46, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title20=c_title20, snowfact=c_snowfact, spillfact=c_spillfact, drainfact=c_drainfact, question20=c_question20))
