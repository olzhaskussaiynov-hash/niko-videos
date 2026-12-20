"""FILM 1 — '100 Days With Only My Dog'. New cinematic look: lit gradient skies, depth layers, fog, glows,
soft shadows under every character. Backgrounds are cached once, so detail is free at render time."""
import math, random, cairo
import engine, scenes2, pastel, cards7, extra22
from engine import *
from scenes2 import cam, P, CARDS
from pastel import OUT
from extra22 import horde

M = 320  # margin outside the frame (camera shake / zoom)

# ---------------------------------------------------------------- helpers
def _c(h, a=1.0):
    r, g, b, _ = rgb(h); return (r, g, b, a)

def lin(ctx, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for st in stops:
        o, col = st[0], st[1]; a = st[2] if len(st) > 2 else 1.0
        g.add_color_stop_rgba(o, *_c(col, a))
    return g

def rad(x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for st in stops:
        o, col = st[0], st[1]; a = st[2] if len(st) > 2 else 1.0
        g.add_color_stop_rgba(o, *_c(col, a))
    return g

def fillall(ctx, src):
    ctx.set_source(src); ctx.rectangle(-M, -M, W + 2*M, H + 2*M); ctx.fill()

def glow(ctx, x, y, r, col, a=0.8):
    ctx.set_source(rad(x, y, 0, r, [(0, col, a), (1, col, 0)]))
    ctx.rectangle(-M, -M, W + 2*M, H + 2*M); ctx.fill()

def band(ctx, y0, y1, col, a0, a1):
    ctx.set_source(lin(ctx, 0, y0, 0, y1, [(0, col, a0), (1, col, a1)]))
    ctx.rectangle(-M, y0, W + 2*M, y1 - y0); ctx.fill()

def ground(ctx, y, top, bot):
    ctx.set_source(lin(ctx, 0, y, 0, H + M, [(0, top), (1, bot)])); ctx.rectangle(-M, y, W + 2*M, H + 2*M - y); ctx.fill()

def skyline(ctx, seed, base, h0, h1, w0, w1, col, win, lit, litcol="#ffcf7a"):
    rnd = random.Random(seed); x = -M
    while x < W + M:
        w = rnd.randint(w0, w1); h = rnd.randint(h0, h1)
        setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
        if rnd.random() < 0.3:
            ctx.rectangle(x + w*0.3, base - h - 30, 8, 30); ctx.fill()
        cols = max(2, int(w // 34)); rows = max(2, int(h // 44))
        for i in range(cols):
            for j in range(rows - 1):
                on = rnd.random() < lit
                setc(ctx, litcol if on else win, 0.95 if on else 1.0)
                ctx.rectangle(x + 10 + i*(w - 20)/cols, base - h + 16 + j*44, (w - 20)/cols - 9, 22); ctx.fill()
        x += w + rnd.randint(4, 30)

def tree(ctx, x, base, s, leaf, trunk="#7a5a45", shade=None):
    setc(ctx, trunk); ctx.rectangle(x - 9*s, base - 100*s, 18*s, 100*s); ctx.fill()
    for dx, dy, r in ((0, -165, 78), (-52, -125, 58), (52, -125, 58), (0, -225, 54)):
        setc(ctx, leaf); ctx.arc(x + dx*s, base + dy*s, r*s, 0, 2*math.pi); ctx.fill()
    if shade:
        for dx, dy, r in ((22, -150, 52), (40, -115, 40)):
            setc(ctx, shade, 0.45); ctx.arc(x + dx*s, base + dy*s, r*s, 0, 2*math.pi); ctx.fill()

def pine(ctx, x, base, h, col, snow=None):
    for k in range(3):
        w_ = h*0.42*(1 - k*0.22); yy = base - k*h*0.28
        ctx.move_to(x - w_, yy); ctx.line_to(x, yy - h*0.5); ctx.line_to(x + w_, yy); ctx.close_path(); setc(ctx, col); ctx.fill()
        if snow:
            ctx.move_to(x - w_*0.55, yy - h*0.22); ctx.line_to(x, yy - h*0.5); ctx.line_to(x + w_*0.55, yy - h*0.22); ctx.close_path(); setc(ctx, snow, 0.9); ctx.fill()

def pines(ctx, seed, base, n, h0, h1, col, snow=None):
    rnd = random.Random(seed)
    for _ in range(n):
        pine(ctx, rnd.uniform(-M, W + M), base + rnd.uniform(-10, 10), rnd.uniform(h0, h1), col, snow)

def clouds(ctx, seed, n, y0, y1, col, a=0.9, s0=0.6, s1=1.2):
    rnd = random.Random(seed)
    for _ in range(n):
        cx = rnd.uniform(-200, W + 200); cy = rnd.uniform(y0, y1); s = rnd.uniform(s0, s1)
        for dx, r in ((-70, 42), (0, 62), (70, 46), (125, 32), (-120, 30)):
            setc(ctx, col, a); ctx.arc(cx + dx*s, cy + (62 - r)*0.5*s, r*s, 0, 2*math.pi); ctx.fill()

def stars(ctx, seed, n, y1):
    rnd = random.Random(seed)
    for _ in range(n):
        setc(ctx, "#ffffff", rnd.uniform(0.3, 0.9)); ctx.arc(rnd.uniform(-M, W + M), rnd.uniform(-M, y1), rnd.uniform(1, 2.6), 0, 2*math.pi); ctx.fill()

def house(ctx, x, w, h, base, wall, roof, lit=False):
    setc(ctx, wall); rrect(ctx, x, base - h, w, h, 6); ctx.fill()
    setc(ctx, "#000000", 0.08); ctx.rectangle(x + w*0.7, base - h, w*0.3, h); ctx.fill()
    setc(ctx, roof); ctx.move_to(x - 22, base - h + 4); ctx.line_to(x + w/2, base - h - h*0.55); ctx.line_to(x + w + 22, base - h + 4); ctx.close_path(); ctx.fill()
    for i in range(2):
        setc(ctx, "#ffd98a" if lit else "#eaf4fb", 0.95); rrect(ctx, x + w*0.13 + i*w*0.47, base - h*0.76, w*0.27, h*0.3, 6); ctx.fill()
        setc(ctx, "#ffffff", 0.5); ctx.rectangle(x + w*0.13 + i*w*0.47 + 6, base - h*0.76 + 6, 8, h*0.3 - 12); ctx.fill()
    setc(ctx, "#7a5a4a"); rrect(ctx, x + w*0.42, base - h*0.44, w*0.16, h*0.44, 6); ctx.fill()

def car(ctx, x, y, s, body, glass="#bcd7ea", dark=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, body); rrect(ctx, -150, -95, 300, 90, 26); ctx.fill(); rrect(ctx, -95, -148, 180, 70, 24); ctx.fill()
    setc(ctx, glass, 0.85); rrect(ctx, -82, -136, 72, 46, 10); ctx.fill(); rrect(ctx, -2, -136, 72, 46, 10); ctx.fill()
    if dark:
        setc(ctx, "#000000", 0.25); rrect(ctx, -150, -95, 300, 90, 26); ctx.fill()
    for cx in (-90, 90):
        setc(ctx, "#2a2730"); ctx.arc(cx, -8, 34, 0, 2*math.pi); ctx.fill()
        setc(ctx, "#8a8790"); ctx.arc(cx, -8, 13, 0, 2*math.pi); ctx.fill()
    ctx.restore()

def lightbeams(ctx, x, y, n, spread, length, col, a=0.18):
    for k in range(n):
        ang = math.pi/2 + (k - (n - 1)/2)*spread
        x1 = x + math.cos(ang)*length; y1 = y + math.sin(ang)*length
        ctx.move_to(x - 30, y); ctx.line_to(x + 30, y); ctx.line_to(x1 + 160, y1); ctx.line_to(x1 - 160, y1); ctx.close_path()
        ctx.set_source(lin(ctx, x, y, x1, y1, [(0, col, a), (1, col, 0)])); ctx.fill()

# ---------------------------------------------------------------- backgrounds
def bg_f_suburb(ctx):       # Day 1, summer morning
    fillall(ctx, lin(ctx, 0, -M, 0, 640, [(0, "#79b4e3"), (1, "#e5f3f2")]))
    glow(ctx, 1520, 120, 520, "#fff6d6", 0.9)
    clouds(ctx, 3, 5, 60, 260, "#ffffff", 0.92)
    ctx.move_to(-M, 620)
    for x in range(-M, W + M + 80, 80): ctx.line_to(x, 565 - 45*math.sin(x/280))
    ctx.line_to(W + M, 720); ctx.line_to(-M, 720); ctx.close_path(); setc(ctx, "#b4d1b0"); ctx.fill()
    band(ctx, 480, 640, "#e5f3f2", 0.0, 0.6)
    for x in (-60, 1640, 1900): tree(ctx, x, 700, 0.95, "#8fbf86", shade="#5f9a5e")
    walls = ["#f4d9c6", "#cfe0ec", "#f2e6c4", "#dcd2ea", "#f6d3c9", "#cfe6d8", "#f2e6c4"]
    roofs = ["#d9826f", "#6f8fb0", "#c9a26a", "#8d79a8", "#c47b6a", "#6fa58c", "#b98d5a"]
    x = -120
    for i in range(7):
        w = 230; house(ctx, x, w, 175, 705, walls[i], roofs[i]); x += w + 55
        if i in (1, 3, 5): tree(ctx, x - 28, 712, 1.0, "#7fb57a", shade="#4f8a52")
    setc(ctx, "#a7d495"); ctx.rectangle(-M, 700, W + 2*M, 48); ctx.fill()
    for i in range(-4, 30):
        setc(ctx, "#ffffff", 0.9); ctx.rectangle(i*80, 712, 8, 36); ctx.fill()
    setc(ctx, "#ffffff", 0.9); ctx.rectangle(-M, 712, W + 2*M, 7); ctx.fill()
    ground(ctx, 748, "#cdc6bf", "#9f9792")
    for i in range(-2, 11):
        setc(ctx, "#ffffff", 0.85); rrect(ctx, i*230 + 40, 905, 130, 14, 7); ctx.fill()

def bg_f_kitchen(ctx):      # inside Niko's house, morning sun
    fillall(ctx, lin(ctx, 0, -M, 0, 760, [(0, "#f3e6d6"), (1, "#ead8c4")]))
    # window with garden
    setc(ctx, "#ffffff"); rrect(ctx, 260, 150, 560, 380, 18); ctx.fill()
    ctx.set_source(lin(ctx, 0, 170, 0, 510, [(0, "#8cc6ec"), (1, "#dff1ea")])); rrect(ctx, 280, 170, 520, 340, 10); ctx.fill()
    ctx.save(); rrect(ctx, 280, 170, 520, 340, 10); ctx.clip()
    for x in (330, 520, 700): tree(ctx, x, 560, 0.8, "#86bb7e", shade="#5a9459")
    house(ctx, 560, 180, 120, 520, "#f4d9c6", "#d9826f"); ctx.restore()
    setc(ctx, "#ffffff"); ctx.rectangle(535, 170, 10, 340); ctx.fill(); ctx.rectangle(280, 335, 520, 10); ctx.fill()
    lightbeams(ctx, 540, 330, 1, 0, 900, "#fff1c4", 0.28)
    # cabinets
    for i in range(4):
        setc(ctx, "#b9d0c9"); rrect(ctx, 960 + i*230, 130, 210, 250, 10); ctx.fill()
        setc(ctx, "#ffffff", 0.7); ctx.arc(1050 + i*230, 260, 9, 0, 2*math.pi); ctx.fill()
    setc(ctx, "#e6eef0"); ctx.rectangle(-M, 560, W + 2*M, 200); ctx.fill()
    setc(ctx, "#8aa9a1"); ctx.rectangle(-M, 560, W + 2*M, 24); ctx.fill()
    # TV on the counter
    setc(ctx, "#2b2a33"); rrect(ctx, 1300, 380, 330, 200, 12); ctx.fill()
    ctx.set_source(lin(ctx, 0, 395, 0, 565, [(0, "#d94b4b"), (1, "#7a1f2a")])); rrect(ctx, 1314, 394, 302, 172, 6); ctx.fill()
    text(ctx, "BREAKING", 1465, 470, 40, "#ffffff"); text(ctx, "STAY INSIDE", 1465, 525, 34, "#ffe066")
    ground(ctx, 760, "#d6b99a", "#b39274")
    for i in range(-3, 20):
        setc(ctx, "#000000", 0.05); ctx.rectangle(i*160, 760, 3, H + M); ctx.fill()
    glow(ctx, 540, 900, 520, "#fff1c4", 0.35)

def bg_f_citydusk(ctx):     # empty city street at sunset
    fillall(ctx, lin(ctx, 0, -M, 0, 700, [(0, "#2f3a66"), (0.45, "#8a5f8f"), (0.8, "#f0a07a"), (1, "#ffd3a0")]))
    glow(ctx, 1380, 560, 560, "#ffd8a0", 0.9)
    setc(ctx, "#fff3d6"); ctx.arc(1380, 560, 70, 0, 2*math.pi); ctx.fill()
    skyline(ctx, 4, 650, 160, 360, 70, 150, "#7d6b8c", "#8a7898", 0.05)
    band(ctx, 380, 660, "#f3b48f", 0.0, 0.55)
    skyline(ctx, 5, 710, 220, 430, 110, 210, "#4f4766", "#5a5274", 0.18)
    band(ctx, 560, 720, "#e8a58e", 0.0, 0.5)
    ground(ctx, 700, "#6d5d73", "#342e40")
    glow(ctx, 1380, 720, 620, "#ffd2a0", 0.45)
    vx, vy = 1380, 700
    for i in range(9):
        t0 = (i/9)**1.6; t1 = ((i + 0.45)/9)**1.6
        a = (vx + (560 - vx)*t0, vy + (H + 60 - vy)*t0); b = (vx + (560 - vx)*t1, vy + (H + 60 - vy)*t1)
        line(ctx, a[0], a[1], b[0], b[1], 4 + 30*t0, "#ffe2a8")
    setc(ctx, "#2a2436"); ctx.rectangle(-M, 80, 230 + M, 640); ctx.fill()
    for j in range(7):
        setc(ctx, "#ffcf7a", 0.9 if j % 3 == 1 else 0.12); ctx.rectangle(40, 130 + j*84, 60, 46); ctx.fill()
        setc(ctx, "#ffcf7a", 0.12); ctx.rectangle(130, 130 + j*84, 60, 46); ctx.fill()
    car(ctx, 1720, 800, 1.0, "#5a4c66", "#f0b48a", dark=True)
    car(ctx, 300, 790, 0.8, "#6b5570", "#f0b48a", dark=True)

def bg_f_market(ctx):       # supermarket, dim with skylight beams
    fillall(ctx, lin(ctx, 0, -M, 0, H, [(0, "#3d4656"), (1, "#2a2f3b")]))
    for i in range(4):
        setc(ctx, "#cfe3f0", 0.85); ctx.rectangle(200 + i*450, 40, 260, 40); ctx.fill()
        lightbeams(ctx, 330 + i*450, 80, 1, 0, 900, "#dbeefa", 0.16)
    # back wall sign
    setc(ctx, "#b8483e"); rrect(ctx, 640, 150, 640, 90, 14); ctx.fill(); text(ctx, "FRESH MARKET", 960, 212, 54, "#fff3e0")
    # shelves in perspective (3 rows)
    for row, (y, s, col) in enumerate(((420, 0.55, "#5b6577"), (520, 0.78, "#687387"), (640, 1.0, "#7a8598"))):
        for k in range(-1, 4):
            x = 140 + k*560*s + row*60
            setc(ctx, col); rrect(ctx, x, y - 260*s, 440*s, 260*s, 10*s); ctx.fill()
            rnd = random.Random(row*10 + k)
            for sh in range(3):
                yy = y - 230*s + sh*80*s
                setc(ctx, "#2f3540"); ctx.rectangle(x + 10*s, yy + 60*s, 420*s, 8*s); ctx.fill()
                for p in range(9):
                    if rnd.random() < 0.55:
                        setc(ctx, rnd.choice(("#e8a33d", "#d9534f", "#5bc0de", "#7ac36a", "#f2e6c4"))); rrect(ctx, x + (18 + p*45)*s, yy + 18*s, 34*s, 42*s, 4*s); ctx.fill()
    ground(ctx, 700, "#b7c0c9", "#7f8894")
    for i in range(-3, 14):
        setc(ctx, "#000000", 0.06); ctx.rectangle(i*180, 700, 4, H + M); ctx.fill()
    glow(ctx, 960, 760, 700, "#dbeefa", 0.25)
    # knocked over cart
    ctx.save(); ctx.translate(1600, 900); ctx.rotate(0.3); ctx.set_line_width(8); setc(ctx, "#c9ced6")
    ctx.rectangle(-110, -120, 220, 110); ctx.stroke(); ctx.restore()

def bg_f_roofnight(ctx):    # rooftop camp, night city
    fillall(ctx, lin(ctx, 0, -M, 0, 720, [(0, "#0d1530"), (0.7, "#233a6b"), (1, "#3d5a8a")]))
    stars(ctx, 6, 160, 380)
    glow(ctx, 1500, 170, 260, "#e6efff", 0.6); setc(ctx, "#f4f7ff"); ctx.arc(1500, 170, 52, 0, 2*math.pi); ctx.fill()
    skyline(ctx, 21, 700, 120, 360, 80, 170, "#1f2c4d", "#26365a", 0.12, "#ffcf7a")
    band(ctx, 500, 720, "#3d5a8a", 0.0, 0.5)
    for i in range(3):
        glow(ctx, 300 + i*700, 690, 260, "#ff7b4a", 0.25)
    # roof deck
    ground(ctx, 720, "#4a4f63", "#2d3142")
    setc(ctx, "#5a6078"); ctx.rectangle(-M, 690, W + 2*M, 34); ctx.fill()
    # garden boxes + lantern
    for x in (250, 520):
        setc(ctx, "#6b4f3a"); rrect(ctx, x, 760, 220, 70, 8); ctx.fill()
        for k in range(5):
            setc(ctx, "#5fa860"); ctx.arc(x + 25 + k*42, 755, 24, 0, 2*math.pi); ctx.fill()
    setc(ctx, "#8a6a40"); ctx.rectangle(1405, 700, 10, 150); ctx.fill()
    glow(ctx, 1410, 690, 420, "#ffb85c", 0.55)
    setc(ctx, "#ffd27a"); rrect(ctx, 1390, 670, 40, 50, 10); ctx.fill()
    # water tank
    setc(ctx, "#3a3f52"); rrect(ctx, 1640, 440, 240, 260, 20); ctx.fill()
    for k in range(4): line(ctx, 1660 + k*60, 700, 1660 + k*60, 860, 10, "#3a3f52")

def bg_f_autumn(ctx):       # forest road, golden autumn
    fillall(ctx, lin(ctx, 0, -M, 0, 640, [(0, "#6fa3d6"), (0.7, "#f5d7a8"), (1, "#ffe6bd")]))
    glow(ctx, 400, 420, 600, "#fff0c4", 0.8)
    clouds(ctx, 8, 4, 80, 240, "#fff8ec", 0.8)
    for i, (y, col) in enumerate(((600, "#d99a5c"), (640, "#c97f45"))):
        rnd = random.Random(30 + i)
        for _ in range(26):
            tree(ctx, rnd.uniform(-M, W + M), y + rnd.uniform(-10, 10), rnd.uniform(0.7, 1.0), col, shade="#a35b2e")
    band(ctx, 450, 660, "#ffe6bd", 0.0, 0.45)
    ground(ctx, 660, "#b9a07a", "#7f6a4c")
    ctx.move_to(800, 660); ctx.line_to(1120, 660); ctx.line_to(W + 400, H + M); ctx.line_to(-400, H + M); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 660, 0, H, [(0, "#9a9490"), (1, "#6e6864")])); ctx.fill()
    for i in range(7):
        t0 = (i/7)**1.5; y = 670 + (H - 660)*t0; line(ctx, 960, y, 960, y + 20 + 60*t0, 4 + 16*t0, "#f2e6c4")
    rnd = random.Random(9)
    for _ in range(140):
        setc(ctx, rnd.choice(("#e08a3c", "#c9542f", "#f2b84b")), 0.9)
        ctx.save(); ctx.translate(rnd.uniform(-M, W + M), rnd.uniform(680, H + M)); ctx.rotate(rnd.uniform(0, 3)); ctx.scale(1, 0.5)
        ctx.arc(0, 0, rnd.uniform(6, 13), 0, 2*math.pi); ctx.fill(); ctx.restore()
    for x in (-40, 1860): tree(ctx, x, 980, 1.9, "#c96a35", shade="#8f4423")
    car(ctx, 1500, 780, 0.75, "#7a8a6a", "#f5e0b8")

def bg_f_gasnight(ctx):     # gas station at night
    fillall(ctx, lin(ctx, 0, -M, 0, 640, [(0, "#0b1026"), (1, "#1e2a4a")]))
    stars(ctx, 11, 120, 360)
    pines(ctx, 12, 620, 40, 160, 300, "#0f1a2c")
    ground(ctx, 640, "#2b3040", "#1a1d28")
    # canopy + light pool
    glow(ctx, 960, 760, 760, "#e9f3ff", 0.45)
    setc(ctx, "#d9dde6"); ctx.rectangle(380, 300, 1160, 70); ctx.fill()
    setc(ctx, "#c43d3d"); ctx.rectangle(380, 355, 1160, 18); ctx.fill()
    for x in (470, 1450): setc(ctx, "#9aa0ad"); ctx.rectangle(x - 18, 370, 36, 380); ctx.fill()
    for x in (700, 1220):
        setc(ctx, "#e7e9ee"); rrect(ctx, x - 60, 560, 120, 190, 12); ctx.fill()
        setc(ctx, "#c43d3d"); rrect(ctx, x - 60, 560, 120, 40, 10); ctx.fill()
        setc(ctx, "#1e2a4a"); rrect(ctx, x - 40, 615, 80, 50, 6); ctx.fill()
    lightbeams(ctx, 960, 370, 3, 0.35, 700, "#f2f7ff", 0.10)
    # shop
    setc(ctx, "#2f3446"); ctx.rectangle(1600, 420, 520, 300); ctx.fill()
    setc(ctx, "#ffe8a8", 0.85); ctx.rectangle(1640, 500, 300, 150); ctx.fill()
    glow(ctx, 1790, 580, 300, "#ffd98a", 0.4)
    # pole sign
    setc(ctx, "#59606f"); ctx.rectangle(160, 150, 22, 560); ctx.fill()
    setc(ctx, "#c43d3d"); rrect(ctx, 70, 120, 200, 130, 14); ctx.fill(); text(ctx, "GAS", 170, 205, 56, "#ffffff")

def bg_f_cabinsnow(ctx):    # snowy cabin exterior, blue dusk
    fillall(ctx, lin(ctx, 0, -M, 0, 640, [(0, "#2c3d6e"), (0.7, "#7f8fc0"), (1, "#d6c4d9")]))
    stars(ctx, 17, 60, 260)
    ctx.move_to(-M, 560)
    for x in range(-M, W + M + 60, 60): ctx.line_to(x, 470 - 90*abs(math.sin(x/340)))
    ctx.line_to(W + M, 640); ctx.line_to(-M, 640); ctx.close_path(); setc(ctx, "#a6b2d6"); ctx.fill()
    pines(ctx, 18, 600, 36, 160, 260, "#3e5078", "#dbe4f7")
    band(ctx, 480, 640, "#d6c4d9", 0.0, 0.5)
    ground(ctx, 630, "#e8eefa", "#b9c6e2")
    # cabin
    setc(ctx, "#6b4a3a"); ctx.rectangle(560, 380, 620, 330); ctx.fill()
    for k in range(8): line(ctx, 560, 400 + k*40, 1180, 400 + k*40, 4, "#5a3d30")
    setc(ctx, "#4a3a3a"); ctx.move_to(520, 395); ctx.line_to(870, 220); ctx.line_to(1220, 395); ctx.close_path(); ctx.fill()
    setc(ctx, "#f2f5fc"); ctx.move_to(520, 395); ctx.line_to(870, 215); ctx.line_to(1220, 395); ctx.line_to(1200, 385); ctx.line_to(870, 245); ctx.line_to(540, 385); ctx.close_path(); ctx.fill()
    glow(ctx, 760, 540, 330, "#ffb85c", 0.6)
    setc(ctx, "#ffd27a"); rrect(ctx, 690, 480, 140, 110, 8); ctx.fill()
    setc(ctx, "#6b4a3a"); ctx.rectangle(755, 480, 10, 110); ctx.fill(); ctx.rectangle(690, 530, 140, 10); ctx.fill()
    setc(ctx, "#3a2a24"); rrect(ctx, 960, 520, 130, 190, 8); ctx.fill()
    setc(ctx, "#59606f"); ctx.rectangle(1030, 200, 50, 120); ctx.fill()
    for k in range(5):
        setc(ctx, "#e6ebf5", 0.5 - k*0.08); ctx.arc(1060 + k*30, 180 - k*45, 26 + k*10, 0, 2*math.pi); ctx.fill()
    for x, h in ((-60, 620), (150, 520), (1790, 560), (2000, 640)): pine(ctx, x, 1010, h, "#2c3a5c", "#e6ecf8")

def bg_f_cabinin(ctx):      # cabin interior, fireplace
    fillall(ctx, lin(ctx, 0, -M, 0, H, [(0, "#3a2a26"), (1, "#22191a")]))
    for k in range(14): line(ctx, -M, 60 + k*52, W + M, 60 + k*52, 5, "#2e211e")
    setc(ctx, "#5a4c48"); rrect(ctx, 1150, 300, 520, 460, 14); ctx.fill()
    setc(ctx, "#1a1212"); rrect(ctx, 1260, 470, 300, 260, 40); ctx.fill()
    glow(ctx, 1410, 650, 760, "#ff9a4a", 0.55)
    for k, (dx, h, col) in enumerate(((-60, 110, "#ff7a2a"), (0, 160, "#ffb347"), (60, 120, "#ff7a2a"), (0, 80, "#ffe08a"))):
        ctx.move_to(1410 + dx - 45, 720); ctx.curve_to(1410 + dx - 40, 700 - h*0.5, 1410 + dx, 720 - h, 1410 + dx, 720 - h)
        ctx.curve_to(1410 + dx, 720 - h, 1410 + dx + 40, 700 - h*0.5, 1410 + dx + 45, 720); ctx.close_path(); setc(ctx, col, 0.95); ctx.fill()
    # window with snow night
    setc(ctx, "#4a3a34"); rrect(ctx, 260, 220, 420, 320, 12); ctx.fill()
    ctx.set_source(lin(ctx, 0, 240, 0, 520, [(0, "#1c2a50"), (1, "#3d5585")])); rrect(ctx, 280, 240, 380, 280, 6); ctx.fill()
    rnd = random.Random(3)
    for _ in range(40):
        setc(ctx, "#ffffff", 0.8); ctx.arc(rnd.uniform(285, 655), rnd.uniform(245, 515), rnd.uniform(2, 4), 0, 2*math.pi); ctx.fill()
    setc(ctx, "#4a3a34"); ctx.rectangle(465, 240, 10, 280); ctx.fill()
    ground(ctx, 760, "#6b4a36", "#3e2a20")
    setc(ctx, "#8a3d3d"); ctx.save(); ctx.translate(800, 900); ctx.scale(1, 0.3); ctx.arc(0, 0, 360, 0, 2*math.pi); ctx.restore(); ctx.fill()

def bg_f_river(ctx):        # frozen river at pink sunrise
    fillall(ctx, lin(ctx, 0, -M, 0, 620, [(0, "#5a6fae"), (0.55, "#e9a3b4"), (1, "#ffd9b0")]))
    glow(ctx, 1200, 600, 600, "#fff0d0", 0.9)
    setc(ctx, "#fff6e0"); ctx.arc(1200, 600, 64, 0, 2*math.pi); ctx.fill()
    pines(ctx, 31, 610, 50, 110, 220, "#55628f", "#f0dbe2")
    band(ctx, 460, 630, "#ffd9b0", 0.0, 0.55)
    ground(ctx, 610, "#f3e6ef", "#c9d6ee")
    ctx.move_to(-M, 700); ctx.curve_to(600, 640, 1300, 640, W + M, 690); ctx.line_to(W + M, 920); ctx.curve_to(1300, 860, 600, 900, -M, 960); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 640, 0, 960, [(0, "#bfe0f2"), (1, "#8fbfe0")])); ctx.fill()
    glow(ctx, 1200, 760, 500, "#fff0d0", 0.45)
    rnd = random.Random(4)
    for _ in range(26):
        x = rnd.uniform(-200, W + 200); y = rnd.uniform(680, 920)
        line(ctx, x, y, x + rnd.uniform(60, 200), y + rnd.uniform(-8, 8), 3, "#ffffff")
    for x, h in ((-80, 640), (140, 520), (1800, 540), (2010, 660)): pine(ctx, x, 1060, h, "#3d4870", "#f3e6ef")

def bg_f_stadium(ctx):      # stadium roof helipad at dawn, city below
    fillall(ctx, lin(ctx, 0, -M, 0, 760, [(0, "#3a4f86"), (0.5, "#d98fa0"), (1, "#ffcf9e")]))
    glow(ctx, 380, 700, 620, "#fff1d0", 0.85)
    clouds(ctx, 41, 5, 120, 380, "#ffd9c4", 0.55, 0.8, 1.6)
    skyline(ctx, 42, 820, 80, 260, 60, 130, "#7d6f9a", "#8d7fa8", 0.04)
    band(ctx, 600, 830, "#ffcf9e", 0.0, 0.6)
    # stadium bowl edge
    ctx.move_to(-M, 760); ctx.curve_to(500, 700, 1400, 700, W + M, 760); ctx.line_to(W + M, H + M); ctx.line_to(-M, H + M); ctx.close_path()
    ctx.set_source(lin(ctx, 0, 700, 0, H, [(0, "#8b93a8"), (1, "#545a6e")])); ctx.fill()
    for k in range(10):
        ctx.move_to(-M, 790 + k*30); ctx.curve_to(500, 740 + k*30, 1400, 740 + k*30, W + M, 790 + k*30); ctx.set_line_width(3); setc(ctx, "#000000", 0.12); ctx.stroke()
    # helipad
    ctx.save(); ctx.translate(1180, 900); ctx.scale(1, 0.28)
    setc(ctx, "#e9e4d8"); ctx.arc(0, 0, 360, 0, 2*math.pi); ctx.fill()
    ctx.set_line_width(26); setc(ctx, "#e0a53a"); ctx.arc(0, 0, 320, 0, 2*math.pi); ctx.stroke(); ctx.restore()
    setc(ctx, "#2b2a33"); ctx.save(); ctx.translate(1180, 900); ctx.scale(1, 0.28)
    for rx in (-120, 80): ctx.rectangle(rx, -170, 40, 340)
    ctx.rectangle(-80, -20, 160, 40); ctx.fill(); ctx.restore()
    for x in (120, 1820):
        setc(ctx, "#9aa0ad"); ctx.rectangle(x - 10, 300, 20, 460); ctx.fill()
        setc(ctx, "#fffbe6"); rrect(ctx, x - 70, 270, 140, 50, 8); ctx.fill()

for name in ("suburb", "kitchen", "citydusk", "market", "roofnight", "autumn", "gasnight", "cabinsnow", "cabinin", "river", "stadium"):
    BGS["f_" + name] = globals()["bg_f_" + name]

# ---------------------------------------------------------------- soft shadows under everyone
_orig_person = scenes2.person
SHADOW = {"a": 0.32}
def _person(ctx, x, yf, s=1.0, kind="niko", pose="stand", *a, **k):
    rot = k.get("rot", 0.0) if "rot" in k else (a[5] if len(a) > 5 else 0.0)
    if not rot and pose not in ("lie",):
        ctx.save(); ctx.translate(x, yf + 2*s); ctx.scale(1, 0.2)
        ctx.set_source(rad(0, 0, 0, 80*s, [(0, "#14101c", SHADOW["a"]), (1, "#14101c", 0)])); ctx.arc(0, 0, 80*s, 0, 2*math.pi); ctx.fill()
        ctx.restore()
    return _orig_person(ctx, x, yf, s, kind, pose, *a, **k)
scenes2.person = _person
extra22.scenes2.person = _person

_orig_dog_fx = scenes2.do_fx
def _do_fx(ctx, t, d, fx):
    if fx[0] == "dog":
        x = fx[1]
        if isinstance(x, tuple):
            x = lerp(x[0], x[1], P(t, d, *(x[2:] if len(x) > 2 else ())))
        y, s = fx[2], fx[3]
        ctx.save(); ctx.translate(x + 0*s, y + 4); ctx.scale(1, 0.2)
        ctx.set_source(rad(0, 0, 0, 120*s, [(0, "#14101c", SHADOW["a"]), (1, "#14101c", 0)])); ctx.arc(0, 0, 120*s, 0, 2*math.pi); ctx.fill()
        ctx.restore()
    if fx[0] == "fstamp":   # big DAY stamp: ("fstamp", day)
        k = back_out(clamp(t*3.2)); a = clamp(1.6 - t*0.9)
        if a > 0:
            ctx.save(); ctx.translate(W/2, H/2 - 120); ctx.scale(k, k); ctx.rotate(-0.04)
            ctx.push_group()
            text(ctx, f"DAY {fx[1]}", 0, 40, 190, "#ffffff", OUT, 18)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
        return
    if fx[0] == "snow":
        rnd = random.Random(5)
        for i in range(fx[1] if len(fx) > 1 else 120):
            x = (rnd.uniform(-200, W + 200) + 40*math.sin(t*0.8 + i)) % (W + 200) - 100
            y = (rnd.uniform(-100, H) + t*rnd.uniform(60, 140)) % (H + 100) - 50
            setc(ctx, "#ffffff", rnd.uniform(0.5, 0.95)); ctx.arc(x, y, rnd.uniform(2, 5), 0, 2*math.pi); ctx.fill()
        return
    if fx[0] == "leaves":
        rnd = random.Random(6)
        for i in range(fx[1] if len(fx) > 1 else 40):
            x = (rnd.uniform(-200, W + 200) - t*rnd.uniform(60, 160)) % (W + 300) - 150
            y = (rnd.uniform(-100, H) + t*rnd.uniform(50, 110)) % (H + 100) - 50
            ctx.save(); ctx.translate(x, y); ctx.rotate(t*2 + i); ctx.scale(1, 0.5)
            setc(ctx, rnd.choice(("#e08a3c", "#c9542f", "#f2b84b"))); ctx.arc(0, 0, 9, 0, 2*math.pi); ctx.fill(); ctx.restore()
        return
    if fx[0] == "cable":    # ("cable", x0, y0, x1, y1, sag)
        x0, y0, x1, y1, sag = fx[1:6]
        ctx.move_to(x0, y0); ctx.curve_to(x0 + (x1 - x0)*0.33, y0 + sag, x0 + (x1 - x0)*0.66, y1 + sag, x1, y1)
        ctx.set_line_width(7); setc(ctx, "#1a1c24"); ctx.stroke()
        return
    if fx[0] == "fire2":    # burning glow behind: ("fire2", x, y, r)
        x, y, r = fx[1], fx[2], fx[3]
        fl = 0.85 + 0.15*math.sin(t*17) * math.sin(t*7)
        ctx.set_source(rad(x, y, 0, r*fl, [(0, "#ffb347", 0.75), (0.5, "#ff6a2a", 0.35), (1, "#ff6a2a", 0)]))
        ctx.rectangle(-M, -M, W + 2*M, H + 2*M); ctx.fill()
        return
    return _orig_dog_fx(ctx, t, d, fx)
scenes2.do_fx = _do_fx

# ---------------------------------------------------------------- cards
def c_title100(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "f_citydusk"); ctx.restore()
    setc(ctx, "#140f1f", 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "100 DAYS", 0, 0, 240, "#ffe066", OUT, 20)
    text(ctx, "WITH ONLY MY DOG", 0, 130, 96, "#ffffff", OUT, 14)
    ctx.restore()

def c_question100(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.05); paint_bg(ctx, "f_stadium"); ctx.restore()
    setc(ctx, "#140f1f", 0.55); ctx.rectangle(0, 0, W, H); ctx.fill()
    k = back_out(clamp(t*2.2))
    ctx.save(); ctx.translate(W/2, 300); ctx.scale(k, k)
    text(ctx, "WOULD YOU HAVE", 0, 0, 110, "#ffffff", OUT, 14)
    text(ctx, "LEFT THE DOG?", 0, 125, 130, "#ffe066", OUT, 16)
    ctx.restore()
    for i, (s, col) in enumerate((("YES", "#e03131"), ("NEVER", "#2f9e44"))):
        kk = back_out(clamp(t*2.2 - 0.5 - i*0.25))
        if kk <= 0: continue
        ctx.save(); ctx.translate(W/2 - 330 + i*660, 740); ctx.scale(kk, kk)
        rrect(ctx, -260, -90, 520, 180, 36); setc(ctx, col); ctx.fill_preserve(); ctx.set_line_width(8); setc(ctx, OUT); ctx.stroke()
        text(ctx, s, 0, 35, 96, "#ffffff", OUT, 10); ctx.restore()
    text(ctx, "TELL ME IN THE COMMENTS", W/2, 540, 50, "#ffffff", OUT, 8)

CARDS.update(dict(title100=c_title100, question100=c_question100))
