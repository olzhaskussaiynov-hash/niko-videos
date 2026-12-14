import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra12 import pine, snowground
from extra13 import snowmobile

engine.KINDS['ruth'] = dict(body="#5f3dc4", head="#ffffff", shoe="#3b2f2f", hair="#dee2e6", bun=True)
engine.KINDS['gv'] = dict(body="#e9ecef", head="#ffffff", shoe="#343a40", cap="#2f9e44", badge=True)

# ---------------- props
def airboat(ctx, x, y, s, f=1, t=0.0, heads=("#e03131", "#1c7ed6", "#1a1a1a", "#adb5bd", "#3d5226"), spin=True, broken=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s)
    # riders (heads + bodies peeking over the hull)
    for i, c_ in enumerate(heads):
        hx = 150 - i*70
        rrect(ctx, hx - 26, -95, 52, 60, 14); fs(ctx, "#868e96", 4)
        ctx.arc(hx, -115, 28, 0, 2*math.pi); fs(ctx, "#ffffff", 4)
        ctx.arc(hx, -128, 26, math.pi, 2*math.pi); fs(ctx, c_, 4)
    # hull
    ctx.move_to(-250, -40); ctx.line_to(260, -40); ctx.curve_to(320, -40, 330, 0, 300, 20); ctx.line_to(-250, 20); ctx.close_path(); fs(ctx, "#adb5bd", 6)
    line(ctx, -240, -10, 280, -10, 4, "#868e96")
    # engine + cage
    rrect(ctx, -250, -110, 70, 70, 10); fs(ctx, "#495057", 5)
    ctx.arc(-290, -150, 120, 0, 2*math.pi); ctx.set_line_width(7); setc(ctx, OUT); ctx.stroke()
    for a in range(0, 360, 45):
        r = math.radians(a); line(ctx, -290, -150, -290 + math.cos(r)*120, -150 + math.sin(r)*120, 2, "#495057")
    if broken:
        for a in (20, 200):
            r = math.radians(a); line(ctx, -290, -150, -290 + math.cos(r)*40, -150 + math.sin(r)*40, 16, "#8d5524")
    elif spin:
        ctx.arc(-290, -150, 110, 0, 2*math.pi); setc(ctx, "#adb5bd", 0.45); ctx.fill()
        a = t*60
        for k in (0, math.pi):
            line(ctx, -290, -150, -290 + math.cos(a + k)*105, -150 + math.sin(a + k)*105, 10, "#8d5524")
    ctx.arc(-290, -150, 14, 0, 2*math.pi); fs(ctx, "#343a40", 4)
    ctx.restore()

def gv_chute(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -150, 120, math.pi, 2*math.pi); fs(ctx, "#f1f3f5", 5)
    for dx in (-110, -40, 40, 110): line(ctx, dx, -150, 0, -20, 3, OUT)
    rrect(ctx, -22, -30, 44, 70, 12); fs(ctx, "#e9ecef", 4)
    ctx.arc(0, -40, 22, 0, 2*math.pi); fs(ctx, "#ffffff", 4)
    ctx.restore()

def dam(ctx, x0, x1, ytop, ybot, lights=True, t=0.0):
    ctx.move_to(x0, ytop); ctx.line_to(x1, ytop); ctx.line_to(x1 + 60, ybot); ctx.line_to(x0 - 60, ybot); ctx.close_path()
    g = cairo.LinearGradient(0, ytop, 0, ybot); g.add_color_stop_rgb(0, 0.62, 0.64, 0.66); g.add_color_stop_rgb(1, 0.40, 0.42, 0.45)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, OUT); ctx.stroke()
    for i in range(1, 8):
        xx = x0 + (x1 - x0)*i/8; line(ctx, xx, ytop, xx + (i - 4)*8, ybot, 2, "#5c636a")
    rrect(ctx, (x0 + x1)/2 - 90, ytop - 70, 180, 70, 6); fs(ctx, "#495057", 5)
    if lights:
        for i in range(9):
            xx = x0 + (x1 - x0)*i/8
            a = 0.7 + 0.3*math.sin(t*3 + i)
            g = cairo.RadialGradient(xx, ytop - 6, 2, xx, ytop - 6, 70); g.add_color_stop_rgba(0, 1, 0.95, 0.7, a); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
            ctx.set_source(g); ctx.arc(xx, ytop - 6, 70, 0, 2*math.pi); ctx.fill()

# ---------------- backgrounds
def bg_island(ctx):
    sky(ctx, "#a5d8ff", "#e7f5ff", 600)
    ctx.rectangle(-400, 600, W + 800, 900); setc(ctx, "#f8f9fa"); ctx.fill()
    ctx.move_to(300, 640); ctx.curve_to(600, 540, 1300, 540, 1650, 640); ctx.close_path(); setc(ctx, "#ced4da"); ctx.fill()
    rrect(ctx, 650, 380, 620, 240, 10); fs(ctx, "#dee2e6", 6)
    for i in range(6):
        rrect(ctx, 690 + i*95, 430, 60, 60, 6); fs(ctx, "#74c0fc", 4)
    text(ctx, "GENVITA", 960, 560, 46, "#2f9e44", fam="Inter ExtraBold")
    rrect(ctx, 1350, 540, 220, 100, 6); fs(ctx, "#a47148", 5)
    ctx.move_to(1330, 540); ctx.line_to(1460, 480); ctx.line_to(1590, 540); ctx.close_path(); fs(ctx, "#7f5539", 5)

def bg_boathouse(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#9c6644"); ctx.fill()
    for x in range(-400, W + 400, 90): line(ctx, x, -400, x, 760, 4, "#7f5539")
    rrect(ctx, 1380, 200, 300, 220, 10); fs(ctx, "#d0ebff", 7)
    line(ctx, 1530, 200, 1530, 420, 5, OUT); line(ctx, 1380, 310, 1680, 310, 5, OUT)
    rrect(ctx, 160, 260, 280, 500, 8); fs(ctx, "#6f4518", 7)
    ctx.arc(400, 520, 14, 0, 2*math.pi); setc(ctx, "#ffd43b"); ctx.fill()
    ctx.rectangle(-400, 760, W + 800, 500); setc(ctx, "#b08968"); ctx.fill()
    ctx.rectangle(500, 800, 1300, 280); setc(ctx, "#a5c8e1"); ctx.fill()
    for i in range(10): line(ctx, 520 + i*125, 820, 600 + i*125, 1060, 3, "#d0ebff")

def bg_canyon(ctx, dusk=False):
    sky(ctx, "#f08c00" if dusk else "#74c0fc", "#ffd8a8" if dusk else "#e7f5ff", 520)
    ctx.move_to(-400, -400); ctx.line_to(520, -400); ctx.line_to(560, 300); ctx.line_to(700, 620); ctx.line_to(-400, 620); ctx.close_path(); fs(ctx, "#8d7b68", 6)
    ctx.move_to(W + 400, -400); ctx.line_to(1400, -400); ctx.line_to(1360, 300); ctx.line_to(1220, 620); ctx.line_to(W + 400, 620); ctx.close_path(); fs(ctx, "#7d6b58", 6)
    for x, y, h in ((80, 300, 200), (300, 200, 220), (1500, 230, 200), (1760, 320, 190)):
        pine(ctx, x, y, h, "#40695a")
    ctx.rectangle(-400, 620, W + 800, 700); setc(ctx, "#e7f5ff"); ctx.fill()
    ctx.move_to(-400, 1080); ctx.curve_to(400, 800, 1500, 800, W + 400, 1080); ctx.set_line_width(5); setc(ctx, "#a5d8ff"); ctx.stroke()
    for x, y in ((420, 900), (1350, 850)):
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, 110, 0, 2*math.pi); ctx.restore(); setc(ctx, "#4dabf7", 0.55); ctx.fill()

def bg_canyonday(ctx): bg_canyon(ctx, False)

def bg_bridge(ctx):
    bg_canyon(ctx, True)
    ctx.save(); ctx.translate(960, 780); ctx.scale(1, 0.22); ctx.arc(0, 0, 520, 0, 2*math.pi); ctx.restore()
    setc(ctx, "#0b0f1a"); ctx.fill()
    # broken railway bridge
    ctx.rectangle(-400, 230, 820, 50); fs(ctx, "#a61e4d", 6)
    ctx.rectangle(1500, 230, 820, 50); fs(ctx, "#a61e4d", 6)
    ctx.move_to(420, 230); ctx.line_to(640, 330); ctx.line_to(620, 370); ctx.line_to(400, 280); ctx.close_path(); fs(ctx, "#a61e4d", 6)
    ctx.move_to(1500, 230); ctx.line_to(1300, 340); ctx.line_to(1320, 380); ctx.line_to(1500, 280); ctx.close_path(); fs(ctx, "#a61e4d", 6)
    for x in range(-300, 420, 80): line(ctx, x, 280, x + 40, 230, 4, "#862e9c")
    for x, l in ((700, 380), (820, 300), (1100, 420), (1220, 280)):
        ctx.move_to(x, 260); ctx.curve_to(x + 20, 260 + l*0.5, x - 20, 260 + l*0.8, x + 10, 260 + l); ctx.set_line_width(5); setc(ctx, "#495057"); ctx.stroke()

def bg_sawtown(ctx):
    sky(ctx, "#1b2b5a", "#5c4d7d", 600)
    rng = random.Random(3)
    for i in range(40):
        ctx.arc(rng.uniform(-300, W + 300), rng.uniform(-300, 380), rng.uniform(1.5, 3), 0, 2*math.pi); setc(ctx, "#ffffff", 0.6); ctx.fill()
    for x, y, h in ((-150, 640, 260), (60, 640, 300), (1820, 640, 280), (2000, 640, 240)): pine(ctx, x, y, h, "#2f4f4f")
    # sawmill
    rrect(ctx, 1080, 300, 700, 340, 8); fs(ctx, "#6f4518", 6)
    ctx.move_to(1050, 300); ctx.line_to(1430, 170); ctx.line_to(1810, 300); ctx.close_path(); fs(ctx, "#4a3426", 6)
    rrect(ctx, 1640, 60, 70, 200, 6); fs(ctx, "#495057", 5)
    rrect(ctx, 1170, 330, 520, 70, 8); fs(ctx, "#f8f1e3", 5)
    text(ctx, "PINE CREEK SAWMILL", 1430, 382, 40, "#5c3b1e", fam="Inter ExtraBold")
    for i in range(5):
        ctx.arc(1110 + i*55, 600 - (i % 2)*20, 40, 0, 2*math.pi); fs(ctx, "#b08968", 4)
        ctx.arc(1110 + i*55, 600 - (i % 2)*20, 16, 0, 2*math.pi); fs(ctx, "#e6ccb2", 3)
    # houses
    for hx, lit in ((180, False), (560, True)):
        rrect(ctx, hx, 430, 300, 210, 6); fs(ctx, "#8d6e63", 6)
        ctx.move_to(hx - 30, 430); ctx.line_to(hx + 150, 330); ctx.line_to(hx + 330, 430); ctx.close_path(); fs(ctx, "#f1f3f5", 6)
        rrect(ctx, hx + 40, 480, 90, 80, 6); fs(ctx, "#ffd43b" if lit else "#343a40", 5)
        if lit:
            g = cairo.RadialGradient(hx + 85, 520, 10, hx + 85, 520, 200); g.add_color_stop_rgba(0, 1, 0.85, 0.3, 0.45); g.add_color_stop_rgba(1, 1, 0.8, 0.2, 0)
            ctx.set_source(g); ctx.arc(hx + 85, 520, 200, 0, 2*math.pi); ctx.fill()
            rrect(ctx, hx + 220, 300, 40, 80, 4); fs(ctx, "#495057", 4)
            for k in range(4):
                ctx.arc(hx + 240 + k*18, 270 - k*55, 26 + k*8, 0, 2*math.pi); setc(ctx, "#ced4da", 0.6 - k*0.12); ctx.fill()
    snowground(ctx, 640, "#dbe4ff")

def bg_icehouse(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#5c4433"); ctx.fill()
    for x in range(-400, W + 400, 80): line(ctx, x, -400, x, H + 400, 3, "#4a3426")
    rng = random.Random(9)
    for row in range(5):
        for col in range(9):
            x = 60 + col*210 + (row % 2)*100; y = 760 - row*150
            rrect(ctx, x, y - 140, 200, 140, 10); fs(ctx, "#c5f6fa", 4)
            line(ctx, x + 30, y - 110, x + 90, y - 100, 4, "#e3fafc")
    ctx.rectangle(-400, 760, W + 800, 500); setc(ctx, "#d4a373"); ctx.fill()
    for i in range(200):
        ctx.arc(rng.uniform(-200, W + 200), rng.uniform(770, 1080), rng.uniform(2, 5), 0, 2*math.pi); setc(ctx, "#b5835a"); ctx.fill()
    for x in (300, 1000, 1600):
        ctx.move_to(x - 260, 1080); ctx.curve_to(x - 120, 800, x + 120, 800, x + 260, 1080); ctx.close_path(); fs(ctx, "#e0b07e", 0)

def bg_damview(ctx):
    sky(ctx, "#0b1736", "#2c3e74", 620)
    rng = random.Random(5)
    for i in range(60):
        ctx.arc(rng.uniform(-300, W + 300), rng.uniform(-300, 300), rng.uniform(1.5, 3), 0, 2*math.pi); setc(ctx, "#ffffff", 0.7); ctx.fill()
    ctx.move_to(-400, 620); ctx.line_to(200, 300); ctx.line_to(560, 420); ctx.line_to(560, 760); ctx.line_to(-400, 760); ctx.close_path(); fs(ctx, "#1f2a44", 0)
    ctx.move_to(W + 400, 620); ctx.line_to(1700, 280); ctx.line_to(1360, 420); ctx.line_to(1360, 760); ctx.line_to(W + 400, 760); ctx.close_path(); fs(ctx, "#1f2a44", 0)
    dam(ctx, 560, 1360, 360, 700, lights=True)
    ctx.rectangle(-400, 700, W + 800, 600); setc(ctx, "#c5d1e8"); ctx.fill()
    ctx.move_to(960, 700); ctx.curve_to(900, 820, 700, 900, 500, 1100); ctx.set_line_width(26); setc(ctx, "#9aa9c7"); ctx.stroke()
    for x, h in ((80, 300), (260, 260), (1700, 280), (1880, 320)): pine(ctx, x, 1000, h, "#14213d")

engine.BGS.update(dict(island=bg_island, boathouse=bg_boathouse, canyon=bg_canyonday, bridge=bg_bridge,
                       sawtown=bg_sawtown, icehouse=bg_icehouse, damview=bg_damview))

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "airboat":      # ("airboat", x or (x0,x1), y, s, f[, broken])
        x = fx[1]
        if isinstance(x, tuple): x = x[0] + (x[1] - x[0])*P(t, d, 0, 1)
        br = len(fx) > 5 and fx[5]
        airboat(ctx, x, fx[2] + (0 if br else math.sin(t*16)*3), fx[3], fx[4], t, spin=not br, broken=br)
    elif k == "chutes":     # ("chutes", n)
        fr = P(t, d, 0, 1)
        for i in range(fx[1]):
            x = 450 + i*330 + math.sin(t*1.3 + i)*30; y = -120 + (480 + (i % 2)*80)*fr
            gv_chute(ctx, x, y, 0.8)
    elif k == "propblast":  # snow blasting back from the propeller
        rng = random.Random(int(t*14))
        for i in range(40):
            x = fx[1] - rng.uniform(0, 900); y = fx[2] + rng.uniform(-200, 120)
            line(ctx, x, y, x - 70, y, 5, "#ffffff")
    elif k == "debris":     # ("debris", x, y)
        fr = P(t, d, 0, 0.6); rng = random.Random(2)
        for i in range(16):
            a = rng.uniform(0, 2*math.pi); r = 40 + 420*fr*rng.uniform(0.5, 1)
            rrect(ctx, fx[1] + math.cos(a)*r - 20, fx[2] + math.sin(a)*r - 6, 40, 12, 4); fs(ctx, "#8d5524", 3)
    elif k == "poster":     # wanted poster
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.04)
        rrect(ctx, -230, -300, 460, 600, 8); fs(ctx, "#fff3bf", 6)
        text(ctx, "REWARD", 0, -220, 70, "#c92a2a", fam="Inter Black")
        rrect(ctx, -140, -180, 280, 220, 10); fs(ctx, "#dee2e6", 4)
        ctx.arc(0, -70, 70, 0, 2*math.pi); fs(ctx, "#ffffff", 4)
        ctx.arc(-25, -85, 9, 0, 2*math.pi); ctx.arc(25, -85, 9, 0, 2*math.pi); setc(ctx, OUT); ctx.fill()
        text(ctx, "WHITE LAB DOG", 0, 110, 40, OUT, fam="Inter ExtraBold")
        text(ctx, "$10,000", 0, 200, 76, "#2b8a3e", fam="Inter Black")
        text(ctx, "GENVITA", 0, 260, 30, "#2f9e44", fam="Inter ExtraBold")
        ctx.restore()
    elif k == "blueprint":
        x, y = fx[1], fx[2]
        rrect(ctx, x - 520, y - 260, 1040, 520, 12); fs(ctx, "#1c4f8a", 7)
        for gx in range(-500, 520, 60): line(ctx, x + gx, y - 250, x + gx, y + 250, 1, "#3b6fb0")
        ctx.move_to(x - 420, y - 180); ctx.line_to(x + 420, y - 180); ctx.line_to(x + 470, y + 200); ctx.line_to(x - 470, y + 200); ctx.close_path()
        ctx.set_line_width(5); setc(ctx, "#e7f5ff"); ctx.stroke()
        fr = P(t, d, 0.1, 0.8)
        pts = [(-460, 190), (-300, 190), (-300, 60), (60, 60), (60, -80), (200, -80), (200, -150)]
        ctx.move_to(x + pts[0][0], y + pts[0][1])
        n = 1 + int(fr*(len(pts) - 1))
        for p in pts[1:n + 1]: ctx.line_to(x + p[0], y + p[1])
        ctx.set_line_width(9); setc(ctx, "#ffd43b"); ctx.stroke()
        for gy in (-60, 60): line(ctx, x - 380, y + gy, x + 380, y + gy, 3, "#a5d8ff")
        rrect(ctx, x + 120, y - 240, 170, 80, 6); fs(ctx, "#e03131", 4)
        text(ctx, "MACHINE", x + 205, y - 188, 30, "#ffffff", fam="Inter ExtraBold")
        text(ctx, "INSPECTION GALLERY", x - 150, y + 150, 34, "#ffd43b", fam="Inter ExtraBold")
    elif k == "thermal":    # thermal camera screen: everything blue
        a = 0.5 + 0.1*math.sin(t*6)
        setc(ctx, "#1c3faa", a); ctx.rectangle(-500, -500, W + 1000, H + 1000); ctx.fill()
        rrect(ctx, 80, 80, W - 160, H - 160, 20); ctx.set_line_width(6); setc(ctx, "#ffffff", 0.8); ctx.stroke()
        text(ctx, "THERMAL", 260, 150, 40, "#ffffff", fam="Inter ExtraBold")
        text(ctx, "-18°C", W - 240, 150, 40, "#74c0fc", fam="Inter ExtraBold")
        line(ctx, W/2 - 40, H/2, W/2 + 40, H/2, 4, "#ffffff"); line(ctx, W/2, H/2 - 40, W/2, H/2 + 40, 4, "#ffffff")
    elif k == "sawdust":    # sawdust falling
        rng = random.Random(int(t*10))
        for i in range(60):
            ctx.arc(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 5), 0, 2*math.pi); setc(ctx, "#d4a373", 0.8); ctx.fill()
    elif k == "headlights": # ("headlights", x0, x1, y)
        fr = P(t, d, 0, 1); x = fx[1] + (fx[2] - fx[1])*fr
        for dx in (0, 260):
            g = cairo.RadialGradient(x + dx, fx[3], 5, x + dx, fx[3], 260); g.add_color_stop_rgba(0, 1, 1, 0.85, 0.9); g.add_color_stop_rgba(1, 1, 1, 0.7, 0)
            ctx.set_source(g); ctx.arc(x + dx, fx[3], 260, 0, 2*math.pi); ctx.fill()
    elif k == "tinylight":  # one small flashlight walking to the dam
        fr = P(t, d, 0, 1)
        x = 560 + (920 - 560)*fr; y = 1040 + (730 - 1040)*fr
        g = cairo.RadialGradient(x, y, 2, x, y, 60); g.add_color_stop_rgba(0, 1, 1, 0.8, 1); g.add_color_stop_rgba(1, 1, 1, 0.6, 0)
        ctx.set_source(g); ctx.arc(x, y, 60, 0, 2*math.pi); ctx.fill()
        rrect(ctx, x - 6, y - 26, 12, 24, 5); setc(ctx, "#f76707"); ctx.fill()
    elif k == "steamwater": # steam over black water
        for i in range(8):
            x = fx[1] - 400 + i*110 + math.sin(t + i)*20; y = fx[2] - 60 - ((t*40 + i*30) % 160)
            ctx.arc(x, y, 50, 0, 2*math.pi); setc(ctx, "#ffffff", 0.18); ctx.fill()
    elif k == "clock19":
        rrect(ctx, 60, 140, 520, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, fx[1], 320, 197, 34, "#ff6b6b")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

def c_title19(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "damview"); ctx.restore()
    setc(ctx, "#1e2a33", 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 19", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE DAM", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def c_airfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY AIRBOATS GO OVER ICE")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    airboat(ctx, -380, 80, 0.75, 1, t, heads=("#e03131",))
    text(ctx, "nothing under the water", 260, -90, 52, "#e8590c", OUT, 5)
    text(ctx, "a big fan pushes AIR", 260, 10, 50, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "water · ice · snow · mud", 260, 100, 44, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_riverfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "RIVER ICE IS TRICKY")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.move_to(-620, -150); ctx.curve_to(-450, 0, -300, -100, -200, 180); ctx.set_line_width(60); setc(ctx, "#a5d8ff"); ctx.stroke()
    for i in range(4):
        x = -560 + i*110 + (t*80 % 110)
        line(ctx, x, -60 + i*40, x + 40, -40 + i*40, 6, "#1c7ed6")
    text(ctx, "moving water eats ice", 230, -90, 52, "#e8590c", OUT, 5)
    text(ctx, "weak near bridges & streams", 230, 10, 46, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "1 foot here · 1 inch nearby", 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_damfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE DAM THAT HAD TO COOL")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    dam(ctx, -620, -260, -150, 180, lights=False)
    fr = P(t, d, 0.1, 0.8)
    for i in range(4):
        y = -100 + i*70
        line(ctx, -600, y, -600 + 320*fr, y, 6, "#4dabf7")
    text(ctx, "one big pour = 125 years", 230, -90, 50, "#e8590c", OUT, 5)
    text(ctx, "to cool down (Hoover Dam)", 230, 10, 46, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "580+ miles of cooling pipe", 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_sawfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "ICE THAT LASTED ALL SUMMER")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    for r in range(3):
        for c_ in range(3):
            rrect(ctx, -600 + c_*120, 60 - r*100, 110, 90, 10); fs(ctx, "#c5f6fa", 4)
    ctx.move_to(-640, 160); ctx.curve_to(-560, -260, -300, -260, -240, 160); ctx.close_path(); setc(ctx, "#d4a373", 0.55); ctx.fill()
    text(ctx, "ice packed in sawdust", 230, -90, 52, "#e8590c", OUT, 5)
    text(ctx, "trapped air blocks heat", 230, 10, 48, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "sawmills made tons of it", 230, 100, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_question19(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHAT DO I DO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("RUN AFTER TOMMY", "#ff8787"), ("SECRET TUNNEL", "#ffe066"), ("WAIT FOR ARMY", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 260, -120, 520, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 46, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title19=c_title19, airfact=c_airfact, riverfact=c_riverfact, damfact=c_damfact, sawfact=c_sawfact, question19=c_question19))
