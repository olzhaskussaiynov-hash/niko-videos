"""Pastel cartoon style (Day 7+): thick outlines, filled bodies, soft colors.
Import AFTER scenes2: patches engine.person / scenes2.person and adds pastel backgrounds."""
import math, random, cairo
import engine, scenes2
from engine import W, H, FLOOR, KINDS, pose_angles, rgb, setc, lerp, rrect, line, text

OUT = "#2b2a33"
SKIN = "#fbfbf8"
ZSKIN = "#a8c08f"

PANTS = dict(niko="#3d4a5c", tema="#2f3b52", mira="#4a4458", vetrova="#5a4a6a", igor="#4a4a4a",
             zigor="#4a4a4a", zombie="#5c5048", zwoman="#3a3340", zguard="#2a3048", zgranny="#5a5060",
             guard="#2a3048", granny="#5a5060", woman="#3a3340", guy="#3d4a5c", doctor="#2f4f4f",
             sci="#4a4a4a", palych="#4b4038", cashier="#3d4a5c")
SOFT = {"#3fa34d": "#4caf50", "#6b5b4b": "#7a8b5e", "#f76707": "#ff8a3d", "#f8f9fa": "#f4f1ea",
        "#2b3a67": "#4a5d8f", "#c2255c": "#c0617f", "#9c36b5": "#9a7bb0", "#fab005": "#f2c14e",
        "#1098ad": "#5aa9b5", "#38d9a9": "#7cc9b0"}

def fs(ctx, fill, lw):
    setc(ctx, fill); ctx.fill_preserve()
    ctx.set_line_width(lw); setc(ctx, OUT); ctx.stroke()

def seg(ctx, pts, w, col, lwo):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for width, c in ((w + 2*lwo, OUT), (w, col)):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_line_width(width); setc(ctx, c); ctx.stroke()

def face(ctx, hx, hy, R, fc, f, z, ph, s):
    lo = 5*s
    ex = R*0.36
    cx = hx + f*R*0.12
    sq = {"scared": 1.3, "shock": 1.4, "sleepy": 0.35, "happy": 0.85}.get(fc, 1.1)
    blink = 0.12 if (not z and (ph % 5.3) < 0.13) else 1.0
    for i, exx in enumerate((cx-ex, cx+ex)):
        ctx.save(); ctx.translate(exx, hy+R*0.08); ctx.scale(1, sq*blink)
        ctx.arc(0, 0, R*0.22, 0, 2*math.pi); ctx.restore()
        fs(ctx, "#f1f3c4" if z else "#ffffff", lo)
        if blink > 0.5:
            pr = R*(0.07 if z else (0.08 if fc in ("shock", "scared") else 0.1))
            px = exx + f*R*0.07
            ctx.arc(px, hy+R*0.08, pr, 0, 2*math.pi); setc(ctx, "#c92a2a" if z else OUT); ctx.fill()
            if not z:
                ctx.arc(px + R*0.035, hy + R*0.04, pr*0.35, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill()
        if not z:
            ang = {"scared": -0.4, "worried": -0.35, "shock": -0.1, "determined": 0.35, "angry": 0.5,
                   "happy": -0.1, "neutral": 0.0, "think": 0.2}.get(fc, 0)
            sg = -1 if i == 0 else 1
            a = ang*sg
            by = hy + R*0.08 - R*0.22*sq - R*0.12 - (R*0.05 if fc in ("shock", "scared") else 0)
            bw = R*0.32
            line(ctx, exx-bw/2*math.cos(a), by+bw/2*math.sin(a), exx+bw/2*math.cos(a), by-bw/2*math.sin(a), R*0.1, OUT)
    mx, my = cx, hy + R*0.55
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if z:
        ctx.move_to(mx-R*0.3, my)
        for i in range(1, 7):
            ctx.line_to(mx-R*0.3+i*R*0.1, my + (R*0.07 if i % 2 else -R*0.06))
        ctx.set_line_width(R*0.08); setc(ctx, OUT); ctx.stroke()
        return
    if fc == "happy":
        ctx.arc(mx, my-R*0.14, R*0.24, 0.12*math.pi, 0.88*math.pi); ctx.close_path(); fs(ctx, "#8a3b3b", lo)
    elif fc in ("shock", "scared"):
        ctx.save(); ctx.translate(mx, my); ctx.scale(0.85, 1.25 if fc == "shock" else 0.95)
        ctx.arc(0, 0, R*0.15, 0, 2*math.pi); ctx.restore(); fs(ctx, "#6b2b2b", lo)
    elif fc == "worried":
        ctx.arc(mx, my+R*0.16, R*0.2, 1.2*math.pi, 1.8*math.pi); ctx.set_line_width(R*0.09); setc(ctx, OUT); ctx.stroke()
    elif fc in ("determined", "angry"):
        rrect(ctx, mx-R*0.2, my-R*0.06, R*0.4, R*0.14, R*0.05); fs(ctx, "#ffffff", lo*0.8)
        line(ctx, mx-R*0.2, my+R*0.01, mx+R*0.2, my+R*0.01, R*0.03, OUT)
    elif fc == "sleepy":
        line(ctx, mx-R*0.12, my, mx+R*0.12, my, R*0.08, OUT)
    else:
        ctx.arc(mx, my-R*0.06, R*0.17, 0.2*math.pi, 0.8*math.pi); ctx.set_line_width(R*0.09); setc(ctx, OUT); ctx.stroke()
    for dx in (-R*0.6, R*0.6):
        ctx.save(); ctx.translate(cx+dx, hy+R*0.36); ctx.scale(1, 0.6); ctx.arc(0, 0, R*0.15, 0, 2*math.pi); ctx.restore()
        setc(ctx, "#ff8fa3", 0.5); ctx.fill()
    if fc in ("scared", "shock", "worried"):
        x, y, k = hx - f*R*1.02, hy - R*0.45, R*0.2
        ctx.move_to(x, y-k); ctx.curve_to(x+k*0.7, y, x+k*0.6, y+k*0.8, x, y+k*0.8); ctx.curve_to(x-k*0.6, y+k*0.8, x-k*0.7, y, x, y-k)
        fs(ctx, "#8fd0f0", lo*0.7)

def person(ctx, x, yf, s=1.0, kind="niko", pose="stand", face_="neutral", f=1, ph=0.0, hold=None, rot=0.0):
    k = KINDS[kind]
    z = k.get("zombie")
    A = pose_angles(pose, ph)
    body = SOFT.get(k["body"], k["body"])
    skin = ZSKIN if z else SKIN
    pants = PANTS.get(kind, "#3d4a5c")
    ctx.save()
    if rot:
        ctx.translate(x, yf); ctx.rotate(rot); ctx.translate(-x, -yf)
    L1, L2 = 70*s, 66*s
    T = 104*s
    U1, U2 = 54*s, 52*s
    R = 66*s
    lo = 5*s
    def fdy(a1, a2):
        return math.cos(a1)*L1 + math.cos(a1+a2)*L2
    drop_ = max(fdy(A["th1"], A["sh1"]), fdy(A["th2"], A["sh2"]), 12*s)
    hipx, hipy = x, yf - drop_ - A["bob"]*s*0.5 - 10*s
    lean = A["lean"]
    shx = hipx + f*math.sin(lean)*T; shy = hipy - math.cos(lean)*T
    def limb(px, py, a1, a2, l1, l2):
        kx = px + f*math.sin(a1)*l1; ky = py + math.cos(a1)*l1
        ex = kx + f*math.sin(a1+a2)*l2; ey = ky + math.cos(a1+a2)*l2
        return kx, ky, ex, ey
    legs = [(A["th2"], A["sh2"]), (A["th1"], A["sh1"])]
    arms = [(A["ua2"], A["la2"]), (A["ua1"], A["la1"])]
    def draw_legs():
        for i, (a1, a2) in enumerate(legs):
            kx, ky, ex, ey = limb(hipx, hipy, a1, a2, L1, L2)
            seg(ctx, [(hipx, hipy), (kx, ky), (ex, ey)], 26*s, pants, lo)
            ctx.save(); ctx.translate(ex + f*10*s, ey + 4*s); ctx.scale(1, 0.55)
            ctx.arc(0, 0, 24*s, 0, 2*math.pi); ctx.restore()
            fs(ctx, k["shoe"] if not z else "#5b4f47", lo)
            if kind == "niko":
                line(ctx, ex - 10*s + f*8*s, ey + 8*s, ex + f*30*s, ey + 8*s, 4*s, "#ffffff")
    seated = pose in ("sit", "hug", "breathe")
    if not seated:
        draw_legs()
    def arm(a1, a2):
        kx, ky, ex, ey = limb(shx, shy + 14*s, a1, a2, U1, U2)
        seg(ctx, [(shx, shy + 14*s), (kx, ky), (ex, ey)], 24*s, body, lo)
        ctx.arc(ex, ey, 14*s, 0, 2*math.pi); fs(ctx, skin, lo)
        return ex, ey
    hb = arm(*arms[0])
    # torso: hoodie trapezoid along spine
    ang = math.atan2(hipx - shx, hipy - shy)
    ctx.save(); ctx.translate(shx, shy); ctx.rotate(-ang)
    Ln = math.hypot(hipx - shx, hipy - shy)
    ctx.move_to(-40*s, 0); ctx.curve_to(-50*s, Ln*0.4, -52*s, Ln*0.8, -50*s, Ln + 12*s)
    ctx.line_to(50*s, Ln + 12*s); ctx.curve_to(52*s, Ln*0.8, 50*s, Ln*0.4, 40*s, 0); ctx.close_path()
    fs(ctx, body, lo*1.1)
    if kind == "niko" or kind == "tema":
        for dx in (-9*s, 9*s):
            line(ctx, dx, 8*s, dx, 42*s, 4*s, "#ffffff")
        line(ctx, -26*s, Ln*0.62, 26*s, Ln*0.62, 3*s, OUT)
    if k.get("coat"):
        line(ctx, 0, 6*s, 0, Ln + 10*s, 3*s, "#c9c4b8")
        rrect(ctx, 12*s, 22*s, 16*s, 22*s, 3*s); setc(ctx, "#4dabf7"); ctx.fill()
    if k.get("badge"):
        ctx.arc(14*s, 30*s, 8*s, 0, 2*math.pi); fs(ctx, "#ffd43b", 3*s)
    if z:
        for (dx, dy, r_, c_) in ((-18, 0.35, 9, "#4b3a2f"), (14, 0.7, 7, "#8a1c1c")):
            ctx.arc(dx*s, Ln*dy, r_*s, 0, 2*math.pi); setc(ctx, c_); ctx.fill()
    ctx.restore()
    if seated:
        draw_legs()
    # head
    hx = shx + f*math.sin(lean + A["tilt"]*0.3)*(R*0.9)
    hy = shy - R*0.92
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(f*A["tilt"]*0.35); ctx.translate(-hx, -hy)
    if k.get("bun"):
        ctx.arc(hx - f*R*0.5, hy - R*0.85, R*0.34, 0, 2*math.pi); fs(ctx, k["hair"], lo)
    if k.get("hair") and not k.get("bun") and kind in ("mira", "woman", "zwoman", "cashier"):
        rrect(ctx, hx - R*1.02, hy - R*0.4, R*2.04, R*1.3, R*0.5); fs(ctx, k["hair"], lo)
    ctx.arc(hx, hy, R, 0, 2*math.pi); fs(ctx, skin, lo*1.3)
    if k.get("hair"):
        ctx.arc(hx, hy, R, math.pi*1.06, math.pi*1.94); ctx.close_path(); fs(ctx, k["hair"], lo)
    if k.get("cap"):
        ctx.arc(hx, hy - R*0.38, R*0.93, math.pi, 2*math.pi); ctx.close_path(); fs(ctx, k["cap"], lo)
        rrect(ctx, hx + (f*R*0.05 if f > 0 else -R*1.35), hy - R*0.5, R*1.3, R*0.26, R*0.13); fs(ctx, k["cap"], lo)
        ctx.arc(hx, hy - R*1.33, R*0.1, 0, 2*math.pi); fs(ctx, k["cap"], lo*0.8)
    face(ctx, hx, hy, R, face_, f, z, ph, s)
    if k.get("glasses"):
        cx = hx + f*R*0.12
        for exx in (cx - R*0.36, cx + R*0.36):
            ctx.arc(exx, hy + R*0.08, R*0.29, 0, 2*math.pi); ctx.set_line_width(4.5*s); setc(ctx, OUT); ctx.stroke()
        line(ctx, cx - R*0.07, hy + R*0.05, cx + R*0.07, hy + R*0.05, 4*s, OUT)
    if k.get("phones"):
        ctx.arc(hx, hy, R*1.12, math.pi*1.1, math.pi*1.9); ctx.set_line_width(7*s); setc(ctx, OUT); ctx.stroke()
    ctx.restore()
    hf = arm(*arms[1])
    if hold:
        engine.draw_held(ctx, hold, hf[0], hf[1], s, f)
    ctx.restore()
    return dict(head=(hx, hy), hand=hf, hand_back=hb, R=R)

def _person(ctx, x, yf, s=1.0, kind="niko", pose="stand", face="neutral", f=1, ph=0.0, hold=None, rot=0.0):
    return person(ctx, x, yf, s, kind, pose, face, f, ph, hold, rot)

engine.person = _person
scenes2.person = _person

# ------------------------------------------------------------------ backgrounds
def sky(ctx, top, bot, h=640):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *rgb(top)[:3]); g.add_color_stop_rgb(1, *rgb(bot)[:3])
    ctx.rectangle(-400, -400, W+800, H+800); ctx.set_source(g); ctx.fill()

def far_city(ctx, seed, base=640, col="#b9c9cc", win="#a3b6ba"):
    rng = random.Random(seed); x = -300
    while x < W + 300:
        w = rng.randint(140, 230); h = rng.randint(250, 450)
        ctx.rectangle(x, base-h, w, h); setc(ctx, col); ctx.fill()
        for yy in range(base-h+20, base-10, 34):
            for xx in range(x+14, x+w-20, 30):
                ctx.rectangle(xx, yy, 16, 20); setc(ctx, win); ctx.fill()
        x += w + 16

def shop(ctx, sx, w, cc, name, broken=False):
    rrect(ctx, sx, 360, w, 430, 4); fs(ctx, "#e8e1d3", 6)
    for yy in (395, 470):
        for xx in range(sx+30, sx+w-60, 80):
            ctx.rectangle(xx, yy, 50, 44); fs(ctx, "#9fb7c3", 4)
    ctx.rectangle(sx, 550, w, 64); fs(ctx, cc, 5); text(ctx, name, sx+w/2, 597, 40, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(sx+40, 640, w*0.55, 150); fs(ctx, "#b7cfd6", 5)
    if broken:
        for a in (0.3, 1.2, 2.4, 3.6, 5.0):
            line(ctx, sx+40+w*0.27, 715, sx+40+w*0.27 + 90*math.cos(a), 715 + 60*math.sin(a), 3, OUT)
    ctx.rectangle(sx+w-170, 640, 120, 150); fs(ctx, "#6c7f8a", 5)

def ground(ctx, y=790):
    ctx.rectangle(-400, y, W+800, 120); fs(ctx, "#cfd4d1", 5)
    for xx in range(-400, W+400, 160):
        line(ctx, xx, y, xx-40, y+120, 3, "#b5bcb8")
    ctx.rectangle(-400, y+120, W+800, 400); setc(ctx, "#8e9799"); ctx.fill()
    for xx in range(-360, W+400, 260):
        rrect(ctx, xx, y+200, 150, 14, 7); setc(ctx, "#e9ecef"); ctx.fill()

def bg_street(ctx):
    sky(ctx, "#9fb8c2", "#cdd9d8"); far_city(ctx, 2)
    shop(ctx, 40, 560, "#8fb8a8", "SUPERMARKET", broken=True)
    shop(ctx, 680, 560, "#d9c7a3", "PHARMACY")
    ctx.rectangle(950, 510, 20, 40); setc(ctx, "#40c057"); ctx.fill(); ctx.rectangle(940, 520, 40, 20); ctx.fill()
    shop(ctx, 1320, 560, "#c9a9a6", "CAFE")
    ground(ctx)
    for px, pw in ((300, 220), (1500, 160)):
        ctx.save(); ctx.translate(px, 850); ctx.scale(1, 0.22); ctx.arc(0, 0, pw/2, 0, 2*math.pi); ctx.restore()
        setc(ctx, "#9fc3d1", 0.8); ctx.fill()

def bg_street2(ctx):   # crossroads with traffic light, abandoned cars
    sky(ctx, "#9fb8c2", "#cdd9d8"); far_city(ctx, 5)
    shop(ctx, -60, 520, "#a3b8d9", "BANK")
    shop(ctx, 1460, 520, "#c7b38f", "HARDWARE")
    ground(ctx)
    line(ctx, 760, 800, 760, 420, 14, OUT); rrect(ctx, 725, 400, 70, 170, 14); fs(ctx, "#495057", 5)
    for i, c_ in enumerate(("#ff6b6b", "#ffd43b", "#69db7c")):
        ctx.arc(760, 430 + i*50, 18, 0, 2*math.pi); setc(ctx, c_ if i == 1 else "#343a40"); ctx.fill()
    for (cx, cc) in ((1050, "#d9a3a3"), (500, "#a3c4d9")):
        rrect(ctx, cx-150, 830, 300, 90, 30); fs(ctx, cc, 6)
        rrect(ctx, cx-90, 780, 180, 70, 24); fs(ctx, "#c8dbe3", 6)
        for wx in (cx-95, cx+95):
            ctx.arc(wx, 920, 32, 0, 2*math.pi); fs(ctx, "#3b3f45", 6)

def bg_pharmacy(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#e9efe9"); ctx.fill()
    for i in range(-2, 7):
        x = i*340 + 40
        rrect(ctx, x, 150, 300, 600, 6); fs(ctx, "#dfe8e3", 5)
        for r_ in range(5):
            y = 220 + r_*110
            ctx.rectangle(x, y+60, 300, 10); fs(ctx, "#b9c8c0", 4)
            rng = random.Random(i*10 + r_)
            for b in range(6):
                bx = x + 18 + b*46; bh = rng.randint(30, 55); c_ = rng.choice(["#f2c14e", "#74c0fc", "#ff8fa3", "#ffffff", "#8ce99a"])
                rrect(ctx, bx, y+60-bh, 34, bh, 4); fs(ctx, c_, 3)
    ctx.rectangle(-400, 790, W+800, 400); fs(ctx, "#cfd8d4", 5)
    for xx in range(-400, W+400, 120):
        line(ctx, xx, 790, xx-60, H+300, 3, "#bcc7c2")
    rrect(ctx, 700, 80, 520, 70, 16); fs(ctx, "#40c057", 5); text(ctx, "PHARMACY", 960, 132, 44, "#ffffff", fam="Inter ExtraBold")
    rrect(ctx, 600, 600, 720, 200, 10); fs(ctx, "#f4f1ea", 6)
    ctx.rectangle(600, 600, 720, 36); fs(ctx, "#7cc9b0", 5)

def bg_storeroom(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#d9d2c3"); ctx.fill()
    for i in range(-1, 6):
        x = i*380 + 60
        for r_ in range(4):
            y = 200 + r_*150
            rng = random.Random(i*7 + r_)
            for b in range(3):
                bw = rng.randint(80, 110)
                rrect(ctx, x + b*110, y + 140 - 90, bw, 90, 6); fs(ctx, "#c4a77d", 4)
                line(ctx, x + b*110 + bw/2, y + 50, x + b*110 + bw/2, y + 140, 3, "#a68a62")
            ctx.rectangle(x - 10, y + 140, 350, 12); fs(ctx, "#8a8f96", 4)
    ctx.rectangle(-400, 800, W+800, 400); fs(ctx, "#b8b0a0", 5)
    rrect(ctx, 1650, 380, 200, 420, 6); fs(ctx, "#7c8a93", 6)
    rrect(ctx, 1680, 420, 140, 50, 8); fs(ctx, "#69db7c", 4); text(ctx, "EXIT", 1750, 458, 34, "#ffffff", fam="Inter ExtraBold")

def bg_underpass(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#a9b4b8"); ctx.fill()
    cx, cy = W/2, 520
    for i in range(7):
        k = 1 - i*0.13
        ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
        ctx.arc(0, 0, 900, math.pi, 2*math.pi); ctx.line_to(900, 600); ctx.line_to(-900, 600); ctx.close_path()
        ctx.restore(); fs(ctx, "#b9c3c6" if i % 2 else "#c7d0d2", 5)
    ctx.arc(cx, cy, 900*0.09, math.pi, 2*math.pi); ctx.close_path(); setc(ctx, "#e9f1f2"); ctx.fill()
    for i in range(6):   # lamps
        k = 1 - i*0.15
        ctx.arc(cx + 600*k, cy - 450*k, 18*k, 0, 2*math.pi); setc(ctx, "#ffe8a3"); ctx.fill()
        ctx.arc(cx - 600*k, cy - 450*k, 18*k, 0, 2*math.pi); ctx.fill()
    # water
    g = cairo.LinearGradient(0, 700, 0, H); g.add_color_stop_rgba(0, *rgb("#7fb3c8", 0.85)); g.add_color_stop_rgba(1, *rgb("#5b8fa6", 0.95))
    ctx.rectangle(-400, 700, W+800, H+400); ctx.set_source(g); ctx.fill()
    for i in range(14):
        y = 730 + i*28
        line(ctx, -400 + (i*97) % 300, y, W+400, y, 2, "#b9dbe8")

def bg_bus(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#e6e0d2"); ctx.fill()
    for i in range(-1, 6):
        x = i*360 + 80
        rrect(ctx, x, 180, 300, 260, 20); fs(ctx, "#a9c3cf", 6)
        for j in range(10):
            line(ctx, x + 20 + j*30, 200, x + j*30, 420, 2, "#c9dbe3")
        rrect(ctx, x + 20, 560, 240, 160, 26); fs(ctx, "#5a8fbf", 6)
        rrect(ctx, x + 20, 470, 60, 120, 20); fs(ctx, "#4a7fae", 5)
    line(ctx, -400, 120, W+400, 120, 12, "#adb5bd")
    for i in range(0, 12):
        x = i*180
        line(ctx, x, 120, x, 170, 4, "#adb5bd"); ctx.arc(x, 185, 16, 0, 2*math.pi); ctx.set_line_width(5); setc(ctx, "#ffd43b"); ctx.stroke()
    ctx.rectangle(-400, 800, W+800, 400); fs(ctx, "#9aa3a7", 5)

def bg_van_in(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#cfc8b8"); ctx.fill()
    rrect(ctx, 300, 140, 1320, 360, 40); fs(ctx, "#a9c3cf", 7)
    for j in range(24):
        line(ctx, 330 + j*56, 160, 300 + j*56, 480, 2, "#c9dbe3")
    ctx.rectangle(-400, 540, W+800, 600); fs(ctx, "#8a8478", 6)
    rrect(ctx, 200, 600, 700, 300, 30); fs(ctx, "#6b6f78", 6)
    rrect(ctx, 1020, 600, 700, 300, 30); fs(ctx, "#6b6f78", 6)

def bg_highway(ctx):
    sky(ctx, "#f2c6a0", "#f7e3c9", 700)
    ctx.arc(1500, 520, 120, 0, 2*math.pi); setc(ctx, "#ffd8a8"); ctx.fill()
    rng = random.Random(8)
    for i in range(14):
        x = -300 + i*190; r_ = rng.randint(90, 150)
        ctx.arc(x, 700, r_, math.pi, 2*math.pi); fs(ctx, "#9bbf85" if i % 2 else "#86ad72", 5)
    ctx.rectangle(-400, 700, W+800, 140); fs(ctx, "#b8d49a", 5)
    ctx.rectangle(-400, 840, W+800, 400); setc(ctx, "#7e878a"); ctx.fill()
    for xx in range(-360, W+400, 260):
        rrect(ctx, xx, 940, 150, 14, 7); setc(ctx, "#f1f3f5"); ctx.fill()
    line(ctx, 160, 840, 160, 560, 10, OUT); rrect(ctx, 30, 520, 260, 90, 10); fs(ctx, "#2f9e44", 5)
    text(ctx, "CITY 2 mi", 160, 580, 36, "#ffffff", fam="Inter ExtraBold")

def bg_rooftop2(ctx):
    sky(ctx, "#9fb8c2", "#dfe6e4", 600); far_city(ctx, 11, 700, "#b4c4c8", "#9fb2b6")
    ctx.rectangle(-400, 700, W+800, 500); fs(ctx, "#c2c7c4", 6)
    ctx.rectangle(-400, 690, W+800, 26); fs(ctx, "#a9aeab", 5)
    rrect(ctx, 220, 470, 260, 230, 10); fs(ctx, "#d7d2c4", 6)
    for yy in range(500, 690, 32):
        line(ctx, 250, yy, 450, yy, 6, "#b3ad9e")
    rrect(ctx, 1500, 380, 220, 320, 6); fs(ctx, "#8aa0ab", 6)
    ctx.arc(1690, 540, 10, 0, 2*math.pi); setc(ctx, OUT); ctx.fill()

engine.BGS.update(dict(street=bg_street, street2=bg_street2, pharmacy=bg_pharmacy, storeroom=bg_storeroom,
                       underpass=bg_underpass, bus=bg_bus, van_in=bg_van_in, highway=bg_highway, rooftop2=bg_rooftop2))

def rain(ctx, t, amount=1.0, col="#6f8ea0"):
    rng = random.Random(7)
    n = int(240*amount)
    for i in range(n):
        x0 = rng.uniform(-200, W+200); y0 = rng.uniform(0, H); sp = rng.uniform(900, 1300)
        y = (y0 + t*sp) % (H+80) - 40; x = x0 - (y - y0)*0.2
        line(ctx, x, y, x-8, y+34, 2.5, col)

def ripples(ctx, t, y0=820, y1=1080):
    rng = random.Random(3)
    for i in range(18):
        x = rng.uniform(0, W); y = rng.uniform(y0, y1); ph = (t*1.3 + rng.random()) % 1
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, 10 + ph*50, 0, 2*math.pi); ctx.restore()
        ctx.set_line_width(3); setc(ctx, "#dbeef5", 1 - ph); ctx.stroke()

_old_fx = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "rain":
        rain(ctx, t, fx[1] if len(fx) > 1 else 1.0)
    elif k == "ripples":
        ripples(ctx, t)
    elif k == "water":   # water level rising: ("water", y0, y1)
        y = lerp(fx[1], fx[2], min(1, t/d))
        ctx.rectangle(-400, y, W+800, H+800); setc(ctx, "#6fa5bb", 0.75); ctx.fill()
        for i in range(5):
            line(ctx, -400, y + 8 + i*30, W+400, y + 8 + i*30, 3, "#b9dbe8")
    elif k == "pills":   # pill box ("pills", x, y, label, col)
        x, y = fx[1], fx[2]
        rrect(ctx, x-80, y-50, 160, 100, 12); fs(ctx, fx[4] if len(fx) > 4 else "#ffffff", 5)
        text(ctx, fx[3], x, y+14, 30, OUT, fam="Inter ExtraBold")
    elif k == "counter":
        rrect(ctx, 600, 600, 720, 200, 10); fs(ctx, "#f4f1ea", 6)
        ctx.rectangle(600, 600, 720, 36); fs(ctx, "#7cc9b0", 5)
    elif k == "flash":
        a = max(0, 1 - t/0.25)
        setc(ctx, "#ffffff", a*0.8); ctx.rectangle(-400, -400, W+800, H+800); ctx.fill()
    else:
        _old_fx(ctx, t, d, fx)
scenes2.do_fx = do_fx
