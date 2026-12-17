import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16, extra17, extra18, extra19, extra20, extra21
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra19 import dam
from extra9 import fire, car

# arms_up in the old rig folds the forearms down over the face; for hanging/climbing we need straight arms up
_pa = engine.pose_angles
def _pose_angles(pose, ph):
    A = _pa(pose, ph)
    if pose == "arms_up":
        A.update(ua1=1.75, la1=1.15, ua2=-1.75, la2=-1.15)
    return A
engine.pose_angles = _pose_angles
pastel.pose_angles = _pose_angles

ZK = ("zombie", "zwoman", "zguard", "zigor", "zgranny")

def horde(ctx, t, n, y, s, seed=1, f=1, x0=-200, x1=2100, speed=40, rows=2, alpha_far=True):
    """A crowd of shuffling zombies. f = facing/direction of movement."""
    rng = random.Random(seed)
    items = []
    for i in range(n):
        r = i % rows
        x = rng.uniform(x0, x1) + f*speed*t
        span = (x1 - x0) + 400
        x = (x - x0 + 400) % span + x0 - 200
        yy = y - r*34 + rng.uniform(-8, 8)
        ss = s*(1 - 0.12*r)*rng.uniform(0.92, 1.06)
        items.append((yy, x, ss, rng.choice(ZK), rng.uniform(0, 6), rng.choice(("zwalk", "zwalk", "reach"))))
    for yy, x, ss, k, ph, pose in sorted(items):
        scenes2.person(ctx, x, yy, ss, k, pose, "angry", f, ph=t*5 + ph)

def redeye_glow(ctx, n, seed, y0, y1, t, x0=0, x1=W):
    rng = random.Random(seed)
    for i in range(n):
        x = rng.uniform(x0, x1); y = rng.uniform(y0, y1)
        if (t*1.3 + i*0.41) % 2 < 1.75:
            for dx in (-9, 9):
                ctx.arc(x + dx, y, 5.5, 0, 2*math.pi); setc(ctx, "#ff2d2d", 0.95); ctx.fill()

# ---------------------------------------------------------------- backgrounds
def bg_stair22(ctx):
    ctx.rectangle(-400, -400, W + 800, H + 800); setc(ctx, "#4a4f57"); ctx.fill()
    for y in range(-400, H + 400, 110): line(ctx, -400, y, W + 400, y, 3, "#40454c")
    # zig-zag stair flights
    for k in range(-2, 4):
        y0 = 980 - k*330
        ctx.move_to(-100, y0); ctx.line_to(900, y0 - 300); ctx.line_to(900, y0 - 270); ctx.line_to(-100, y0 + 30); ctx.close_path(); fs(ctx, "#868e96", 5)
        for i in range(10):
            xx = -100 + i*100; yy = y0 - i*30
            line(ctx, xx, yy, xx + 100, yy, 3, "#5c636a")
        ctx.move_to(1900, y0 - 165); ctx.line_to(900, y0 - 465); ctx.line_to(900, y0 - 435); ctx.line_to(1900, y0 - 135); ctx.close_path(); fs(ctx, "#7b8189", 5)
        line(ctx, -100, y0 - 120, 900, y0 - 420, 6, "#f08c00")
    rrect(ctx, 1500, 150, 300, 420, 8); fs(ctx, "#5c636a", 7)
    rrect(ctx, 1540, 90, 220, 60, 8); fs(ctx, "#2b8a3e", 4)
    text(ctx, "ROOF ↑", 1650, 132, 34, "#ffffff", fam="Inter ExtraBold")

def bg_damcrest(ctx):
    sky(ctx, "#101a33", "#3a4a72", 700)
    rng = random.Random(4)
    for i in range(70):
        ctx.arc(rng.uniform(-300, W + 300), rng.uniform(-300, 420), rng.uniform(1.5, 3.5), 0, 2*math.pi); setc(ctx, "#ffffff", rng.uniform(0.4, 0.9)); ctx.fill()
    # far mountains + dark reservoir
    ctx.move_to(-400, 560); ctx.curve_to(200, 430, 600, 520, 900, 470); ctx.curve_to(1300, 420, 1700, 520, W + 400, 470); ctx.line_to(W + 400, 640); ctx.line_to(-400, 640); ctx.close_path(); setc(ctx, "#1f2a44"); ctx.fill()
    ctx.rectangle(-400, 600, W + 800, 140); setc(ctx, "#14203a"); ctx.fill()
    # zombie town lights far below on the left
    for i in range(40):
        ctx.arc(rng.uniform(-300, 700), rng.uniform(610, 690), 3, 0, 2*math.pi); setc(ctx, "#ffd43b", 0.7); ctx.fill()
    # crest road
    ctx.rectangle(-400, 740, W + 800, 600); setc(ctx, "#5c636a"); ctx.fill()
    ctx.rectangle(-400, 880, W + 800, 500); setc(ctx, "#495057"); ctx.fill()
    for x in range(-400, W + 400, 160): line(ctx, x, 815, x + 80, 815, 6, "#f8f9fa")
    line(ctx, -400, 690, W + 400, 690, 8, "#adb5bd")
    for x in range(-400, W + 400, 70): line(ctx, x, 690, x, 745, 5, "#adb5bd")
    for x in range(-200, W + 400, 520):
        line(ctx, x, 745, x, 300, 10, "#343a40"); line(ctx, x, 300, x + 70, 300, 10, "#343a40")
        g = cairo.RadialGradient(x + 70, 310, 4, x + 70, 310, 160); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.9); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(g); ctx.arc(x + 70, 310, 160, 0, 2*math.pi); ctx.fill()

def bg_intake(ctx):
    sky(ctx, "#0f1830", "#2f3d62", 1080)
    rng = random.Random(9)
    for i in range(50):
        ctx.arc(rng.uniform(-300, W + 300), rng.uniform(-300, 700), rng.uniform(1.5, 3), 0, 2*math.pi); setc(ctx, "#ffffff", 0.7); ctx.fill()
    rrect(ctx, 620, -600, 680, 2400, 10); fs(ctx, "#8d949c", 7)
    for y in range(-600, 1800, 140): line(ctx, 620, y, 1300, y, 3, "#7b8189")
    # ladder
    line(ctx, 880, -600, 880, 1800, 10, "#495057"); line(ctx, 1040, -600, 1040, 1800, 10, "#495057")
    for y in range(-600, 1800, 60): line(ctx, 880, y, 1040, y, 7, "#6c757d")
    # icicles
    for x in range(640, 1300, 45):
        ctx.move_to(x, 40); ctx.line_to(x + 12, 40); ctx.line_to(x + 6, 40 + 30 + (x % 70)); ctx.close_path(); setc(ctx, "#d0ebff", 0.9); ctx.fill()
    for y in range(-600, 1800, 300):
        for x in range(640, 1300, 90):
            ctx.arc(x, y + 20, 3, 0, 2*math.pi); setc(ctx, "#e7f5ff", 0.6); ctx.fill()

def bg_roofpad(ctx):
    sky(ctx, "#0e1630", "#36446a", 640)
    rng = random.Random(12)
    for i in range(60):
        ctx.arc(rng.uniform(-300, W + 300), rng.uniform(-300, 520), rng.uniform(1.5, 3), 0, 2*math.pi); setc(ctx, "#ffffff", 0.75); ctx.fill()
    for i in range(30):
        ctx.arc(rng.uniform(-300, W + 300), rng.uniform(600, 650), 3, 0, 2*math.pi); setc(ctx, "#ffd43b", 0.6); ctx.fill()
    ctx.rectangle(-400, 640, W + 800, 800); setc(ctx, "#6c757d"); ctx.fill()
    ctx.save(); ctx.translate(1180, 860); ctx.scale(1, 0.22); ctx.arc(0, 0, 520, 0, 2*math.pi); ctx.restore(); fs(ctx, "#495057", 6)
    ctx.save(); ctx.translate(1180, 860); ctx.scale(1, 0.22); ctx.arc(0, 0, 430, 0, 2*math.pi); ctx.restore(); ctx.set_line_width(10); setc(ctx, "#ffd43b"); ctx.stroke()
    text(ctx, "H", 1180, 890, 90, "#ffffff", fam="Inter ExtraBold")
    # stair housing on the left with a broken door
    rrect(ctx, -60, 360, 420, 420, 8); fs(ctx, "#868e96", 7)
    rrect(ctx, 100, 500, 160, 280, 6); fs(ctx, "#212529", 5)
    for x, y in ((-40, 660), (1700, 660), (700, 650)):
        a = 0.5 + 0.5*math.sin(x)
        g = cairo.RadialGradient(x, y, 3, x, y, 60); g.add_color_stop_rgba(0, 1, 0.2, 0.2, 0.9); g.add_color_stop_rgba(1, 1, 0, 0, 0)
        ctx.set_source(g); ctx.arc(x, y, 60, 0, 2*math.pi); ctx.fill()

def bg_skyview(ctx):
    # looking down from under a helicopter: the dam, the spillway and the zombie town far below
    sky(ctx, "#0b1226", "#25335a", 380)
    ctx.rectangle(-400, 380, W + 800, 1100); setc(ctx, "#1a2238"); ctx.fill()
    ctx.move_to(-400, 520); ctx.line_to(W + 400, 470); ctx.line_to(W + 400, 560); ctx.line_to(-400, 610); ctx.close_path(); setc(ctx, "#8d949c"); ctx.fill()
    g = cairo.LinearGradient(900, 0, 1300, 0); g.add_color_stop_rgba(0, 0.85, 0.93, 1, 0.5); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.9); g.add_color_stop_rgba(1, 0.85, 0.93, 1, 0.5)
    ctx.move_to(950, 500); ctx.line_to(1250, 490); ctx.line_to(1350, 1400); ctx.line_to(850, 1400); ctx.close_path(); ctx.set_source(g); ctx.fill()
    rng = random.Random(21)
    for i in range(160):
        x = rng.uniform(-300, W + 300); y = rng.uniform(650, 1300)
        if 800 < x < 1400: continue
        ctx.rectangle(x, y, rng.uniform(20, 60), rng.uniform(14, 40)); setc(ctx, "#2c3550"); ctx.fill()
        ctx.arc(x + 10, y + 6, 3, 0, 2*math.pi); setc(ctx, "#ffd43b", 0.8); ctx.fill()

engine.BGS.update(dict(stair22=bg_stair22, damcrest=bg_damcrest, intake=bg_intake, roofpad=bg_roofpad, skyview=bg_skyview))

# ---------------------------------------------------------------- fx
def bigheli(ctx, x, y, s, t, door=True, faces=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # tail
    line(ctx, 200, -40, 620, -90, 46, "#f1f3f5"); line(ctx, 200, -40, 620, -90, 0.1, OUT)
    ctx.move_to(200, -66); ctx.line_to(620, -112); ctx.line_to(620, -68); ctx.line_to(200, -14); ctx.close_path(); fs(ctx, "#f1f3f5", 6)
    rrect(ctx, 590, -200, 50, 140, 10); fs(ctx, "#e9ecef", 5)
    # body
    ctx.save(); ctx.scale(1, 0.62); ctx.arc(0, 0, 260, 0, 2*math.pi); ctx.restore(); fs(ctx, "#f8f9fa", 7)
    ctx.move_to(-250, -30); ctx.curve_to(-250, -150, -120, -160, -40, -150); ctx.line_to(-40, 20); ctx.close_path(); fs(ctx, "#74c0fc", 5)
    text(ctx, "GENVITA", 70, 70, 44, "#2f9e44", fam="Inter ExtraBold")
    if door:
        rrect(ctx, -10, -120, 170, 170, 10); fs(ctx, "#212529", 5)
    # skids
    line(ctx, -40, 150, -40, 200, 10, "#495057"); line(ctx, 160, 150, 160, 200, 10, "#495057")
    line(ctx, -220, 200, 260, 200, 14, "#495057")
    # rotor
    a = (t*30) % (2*math.pi)
    line(ctx, 60, -165, 60, -195, 12, "#495057")
    line(ctx, 60 - 560*math.cos(a), -200, 60 + 560*math.cos(a), -200, 12, "#343a40")
    setc(ctx, "#adb5bd", 0.18); ctx.save(); ctx.translate(60, -200); ctx.scale(1, 0.08); ctx.arc(0, 0, 560, 0, 2*math.pi); ctx.restore(); ctx.fill()
    ctx.restore()

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "horde":        # ("horde", n, y, s, seed, dir[, x0, x1, speed, rows])
        n, y, s, seed, f = fx[1], fx[2], fx[3], fx[4], fx[5]
        x0 = fx[6] if len(fx) > 6 else -200; x1 = fx[7] if len(fx) > 7 else 2100
        sp_ = fx[8] if len(fx) > 8 else 40; rows = fx[9] if len(fx) > 9 else 2
        horde(ctx, t, n, y, s, seed, f, x0, x1, sp_, rows)
    elif k == "eyesdark":   # ("eyesdark", n, seed, y0, y1)
        redeye_glow(ctx, fx[1], fx[2], fx[3], fx[4], t)
    elif k == "chain":      # ("chain", x, y, w)
        x, y, w = fx[1], fx[2], fx[3]
        for i in range(int(w/36)):
            ctx.save(); ctx.translate(x + i*36, y + 10*math.sin(i*0.9)); ctx.scale(1, 0.6)
            ctx.arc(0, 0, 20, 0, 2*math.pi); ctx.restore(); ctx.set_line_width(8); setc(ctx, "#adb5bd"); ctx.stroke()
        rrect(ctx, x + w/2 - 40, y + 10, 80, 90, 10); fs(ctx, "#ffd43b", 5)
    elif k == "bang":       # door bulging from blows
        x, y = fx[1], fx[2]
        k2 = abs(math.sin(t*9))*14
        rrect(ctx, x - 80 - k2/2, y - 140, 160 + k2, 280, 6); fs(ctx, "#5c636a", 6)
    elif k == "gvtruck":    # ("gvtruck", x, y, s, alarm)
        x, y, s = fx[1], fx[2], fx[3]
        car(ctx, x, y, "#f8f9fa", s)
        text(ctx, "GENVITA", x, y - 30*s, 30*s, "#2f9e44", fam="Inter ExtraBold")
        if fx[4] and (t*4) % 1 < 0.5:
            for dx in (-130, 130):
                g = cairo.RadialGradient(x + dx*s, y - 60*s, 2, x + dx*s, y - 60*s, 120*s); g.add_color_stop_rgba(0, 1, 0.75, 0.1, 0.95); g.add_color_stop_rgba(1, 1, 0.6, 0, 0)
                ctx.set_source(g); ctx.arc(x + dx*s, y - 60*s, 120*s, 0, 2*math.pi); ctx.fill()
    elif k == "puddle":     # diesel puddle ("puddle", x, y, w)
        ctx.save(); ctx.translate(fx[1], fx[2]); ctx.scale(1, 0.12); ctx.arc(0, 0, fx[3], 0, 2*math.pi); ctx.restore()
        setc(ctx, "#3b3f45", 0.8); ctx.fill()
    elif k == "firewall":   # ("firewall", x0, x1, y, grow)
        fr = P(t, d, 0, 0.5) if fx[4] else 1
        n = int(1 + 9*fr)
        for i in range(n):
            xx = fx[1] + (fx[2] - fx[1])*i/9
            fire(ctx, xx, fx[3], 1.4 + 0.3*math.sin(i), t + i)
        g = cairo.RadialGradient((fx[1] + fx[2])/2, fx[3] - 100, 10, (fx[1] + fx[2])/2, fx[3] - 100, 900)
        g.add_color_stop_rgba(0, 1, 0.55, 0.1, 0.35*fr); g.add_color_stop_rgba(1, 1, 0.4, 0, 0)
        ctx.set_source(g); ctx.rectangle(-400, -400, W + 800, H + 800); ctx.fill()
    elif k == "flare":      # ("flare", x, y)
        x, y = fx[1], fx[2]
        g = cairo.RadialGradient(x, y, 3, x, y, 380); g.add_color_stop_rgba(0, 1, 0.3, 0.3, 0.9); g.add_color_stop_rgba(1, 1, 0, 0, 0)
        ctx.set_source(g); ctx.arc(x, y, 380, 0, 2*math.pi); ctx.fill()
        rrect(ctx, x - 10, y - 50, 20, 70, 6); fs(ctx, "#e03131", 3)
    elif k == "bigheli":    # ("bigheli", x, y, s[, rise_to_y])
        y = fx[2]
        if len(fx) > 4: y = fx[2] + (fx[4] - fx[2])*P(t, d, 0.2, 1)**1.5
        bigheli(ctx, fx[1] + math.sin(t*1.3)*10, y, fx[3], t)
    elif k == "skid":       # ("skid", x, y, w) close-up landing skid bar
        x, y, w = fx[1], fx[2], fx[3]
        y += math.sin(t*2.2)*12
        line(ctx, x - w/2, y, x + w/2, y, 34, "#495057"); line(ctx, x - w/2, y, x + w/2, y, 10, "#868e96")
        line(ctx, x - w/4, y, x - w/4, -400, 24, "#495057"); line(ctx, x + w/4, y, x + w/4, -400, 24, "#495057")
    elif k == "window":     # ("window", x, y, who) a face behind the helicopter window
        x, y = fx[1], fx[2]
        rrect(ctx, x - 130, y - 110, 260, 220, 30); fs(ctx, "#a5d8ff", 7)
        if fx[3] == "tommy":
            ctx.arc(x, y + 10, 60, 0, 2*math.pi); fs(ctx, "#f1c9a5", 5)
            ctx.arc(x, y - 10, 62, math.pi, 2*math.pi); fs(ctx, "#1c7ed6", 5)
            for dx in (-22, 22): ctx.arc(x + dx, y + 14, 7, 0, 2*math.pi); setc(ctx, "#1a1a1a"); ctx.fill()
            for i, dx in enumerate((-100, 100)):
                if (t*3 + i*0.5) % 1 < 0.5:
                    ctx.arc(x + dx, y + 60, 26, 0, 2*math.pi); fs(ctx, "#f1c9a5", 4)
        elif fx[3] == "vetrova":
            ctx.arc(x, y + 10, 58, 0, 2*math.pi); fs(ctx, "#f1d3b5", 5)
            ctx.arc(x, y - 50, 30, 0, 2*math.pi); fs(ctx, "#868e96", 4)
            for dx in (-22, 22): ctx.arc(x + dx, y + 10, 16, 0, 2*math.pi); ctx.set_line_width(4); setc(ctx, OUT); ctx.stroke()
            line(ctx, x - 40, y + 46, x + 40, y + 46, 12, "#adb5bd")
        ctx.move_to(x - 100, y - 90); ctx.line_to(x - 40, y - 90); ctx.line_to(x - 110, y + 60); ctx.close_path(); setc(ctx, "#ffffff", 0.35); ctx.fill()
    elif k == "syringe":    # ("syringe", x, y)
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4)
        rrect(ctx, -90, -18, 160, 36, 8); fs(ctx, "#e7f5ff", 4); rrect(ctx, -80, -10, 90, 20, 4); setc(ctx, "#94d82d"); ctx.fill()
        line(ctx, 70, 0, 150, 0, 4, "#adb5bd"); line(ctx, -90, 0, -130, 0, 10, "#495057")
        ctx.restore()
    elif k == "sneaker":    # a red sneaker falling
        x = fx[1]; y = fx[2] + 900*P(t, d, 0.3, 1)**2
        ctx.save(); ctx.translate(x, y); ctx.rotate(t*5)
        rrect(ctx, -60, -26, 120, 52, 22); fs(ctx, "#e03131", 5); line(ctx, -60, 20, 60, 20, 8, "#ffffff")
        ctx.restore()
    elif k == "hatch":      # ("hatch", x, y, open)
        x, y = fx[1], fx[2]
        fr = P(t, d, 0.3, 0.6) if fx[3] else 0
        ctx.save(); ctx.translate(x - 120, y); ctx.scale(1, 1 - 0.85*fr)
        rrect(ctx, 0, -20, 240, 40, 6); fs(ctx, "#5c636a", 5); ctx.restore()
    elif k == "clock22":
        rrect(ctx, 60, 140, 560, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, fx[1], 340, 197, 34, "#ff6b6b")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title22(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "damcrest"); horde(ctx, t, 14, 880, 0.55, 5, 1); ctx.restore()
    setc(ctx, "#1e2a33", 0.4); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 22", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE ROOF", 0, 125, 110, "#ffffff", OUT, 14)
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

def art_sprint(ctx, t, d):
    fr = P(t, d, 0.05, 0.8)
    rrect(ctx, -640, -40, 420, 70, 20); fs(ctx, "#f1f3f5", 5)
    w_ = 400*max(0.04, 1 - fr) if fr > 0.25 else 400
    rrect(ctx, -630, -30, w_, 50, 16); setc(ctx, "#51cf66" if w_ > 200 else "#e03131"); ctx.fill()
    text(ctx, "TOP SPEED", -430, -80, 34, OUT, fam="Inter ExtraBold")
    text(ctx, f"{min(10, int(fr*12))} s", -430, 110, 56, "#e03131", OUT, 5)

def art_fire(ctx, t, d):
    pts = [(-430, -170), (-600, 120), (-260, 120)]
    ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2]); ctx.close_path(); fs(ctx, "#fff4e6", 6)
    for (lbl, x, y) in (("HEAT", -430, -200), ("FUEL", -640, 170), ("AIR", -220, 170)):
        text(ctx, lbl, x, y, 34, "#e8590c", fam="Inter ExtraBold")
    fire(ctx, -430, 70, 1.0, t)

def art_ladder(ctx, t, d):
    line(ctx, -540, -190, -540, 190, 12, "#495057"); line(ctx, -340, -190, -340, 190, 12, "#495057")
    for y in range(-170, 200, 60): line(ctx, -540, y, -340, y, 8, "#868e96")
    on = int(t*2) % 4
    pts = [(-520, -110), (-360, -110), (-520, 130), (-360, 130)]
    for i, (x, y) in enumerate(pts):
        ctx.arc(x, y, 22, 0, 2*math.pi); setc(ctx, "#51cf66" if i != on else "#ced4da"); ctx.fill()

CARDS.update(dict(title22=c_title22,
    sprintfact=_fact("WHY YOU CAN'T SPRINT FOREVER", "full speed: ~5–10 seconds", "then the fast fuel runs out", "pick your sprint moment", art_sprint),
    firefact=_fact("THE FIRE TRIANGLE", "heat + fuel + oxygen", "remove one — fire dies", "all three — a wall of fire", art_fire),
    ladderfact=_fact("THREE POINTS OF CONTACT", "2 hands + 1 foot", "or 2 feet + 1 hand", "move only one at a time", art_ladder)))

def c_question22(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "WHAT DO I DO?", 0, -240, 100, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("LET GO", "#a5d8ff"), ("CLIMB IN & FIGHT", "#ff8787"), ("TRUST CALEB", "#ffe066"))):
        x = -560 + i*560
        rrect(ctx, x - 260, -120, 520, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 44, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()
CARDS["question22"] = c_question22
