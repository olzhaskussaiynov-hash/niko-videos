import math, random, cairo
from engine import *
import engine

# ------------------------------------------------------------ backgrounds
def sky(ctx, top, bot, h=FLOOR):
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgba(0, *rgb(top)); g.add_color_stop_rgba(1, *rgb(bot))
    ctx.rectangle(0, 0, W, h); ctx.set_source(g); ctx.fill()

def lab_floor(ctx):
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#ced4da"); ctx.fill()
    for i in range(0, W+400, 140):
        line(ctx, i, FLOOR, i-260, H, 2, "#adb5bd")
    line(ctx, 0, FLOOR+70, W, FLOOR+70, 2, "#adb5bd")
    line(ctx, 0, FLOOR, W, FLOOR, 6, "#868e96")

LAB_CAGES = [(90, 330), (330, 330), (90, 520), (330, 520)]  # x,y top-left of cages (w220,h150)
LAB_FREEZER = (1560, 230, 300, FLOOR-230)

def bg_lab(ctx):
    ctx.rectangle(0, 0, W, FLOOR); setc(ctx, "#e6fcf5"); ctx.fill()
    for y in range(0, FLOOR, 60):
        line(ctx, 0, y, W, y, 1, "#c3fae8")
    for lx in range(160, W, 420):
        rrect(ctx, lx, 24, 260, 24, 10); setc(ctx, "#ffffff"); ctx.fill_preserve()
        ctx.set_line_width(3); setc(ctx, "#adb5bd"); ctx.stroke()
    lab_floor(ctx)
    # cage rack
    rrect(ctx, 70, 300, 500, FLOOR-300, 8); setc(ctx, "#dee2e6"); ctx.fill_preserve()
    ctx.set_line_width(4); setc(ctx, "#868e96"); ctx.stroke()
    for (x, y) in LAB_CAGES:
        cage(ctx, x, y)
    rrect(ctx, 150, 250, 380, 44, 8); setc(ctx, "#1c7ed6"); ctx.fill()
    text(ctx, "PROJECT REGENERIN", 340, 282, 24, "#ffffff")
    # bench
    rrect(ctx, 640, FLOOR-250, 820, 30, 6); setc(ctx, "#495057"); ctx.fill()
    rrect(ctx, 660, FLOOR-220, 780, 220, 6); setc(ctx, "#adb5bd"); ctx.fill()
    for dx in (700, 960, 1220):
        rrect(ctx, dx, FLOOR-200, 200, 180, 6); ctx.set_line_width(3); setc(ctx, "#868e96"); ctx.stroke()
    # microscope
    mx = 760
    rrect(ctx, mx-40, FLOOR-280, 80, 30, 6); setc(ctx, "#343a40"); ctx.fill()
    line(ctx, mx, FLOOR-280, mx+20, FLOOR-380, 16, "#343a40")
    line(ctx, mx+20, FLOOR-380, mx-10, FLOOR-420, 18, "#495057")
    # flasks
    for i, fx in enumerate((1000, 1060, 1120)):
        ctx.move_to(fx-12, FLOOR-330); ctx.line_to(fx+12, FLOOR-330); ctx.line_to(fx+30, FLOOR-252)
        ctx.line_to(fx-30, FLOOR-252); ctx.close_path(); setc(ctx, ["#a5d8ff", "#ffc9c9", "#b2f2bb"][i]); ctx.fill_preserve()
        ctx.set_line_width(3); setc(ctx, "#1a1a1a"); ctx.stroke()
    # fume hood "HOOD"
    rrect(ctx, 640, 170, 520, 330, 10); setc(ctx, "#dee2e6"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#495057"); ctx.stroke()
    rrect(ctx, 670, 230, 460, 240, 6); setc(ctx, "#d0ebff", 0.8); ctx.fill()
    text(ctx, "HOOD", 900, 215, 34, "#495057")
    # freezer
    x, y, w, h = LAB_FREEZER
    rrect(ctx, x, y, w, h, 12); setc(ctx, "#f8f9fa"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#495057"); ctx.stroke()
    rrect(ctx, x+30, y+30, 140, 60, 8); setc(ctx, "#212529"); ctx.fill()
    rrect(ctx, x+w-40, y+160, 16, 200, 8); setc(ctx, "#868e96"); ctx.fill()
    text(ctx, "−80 °C", x+w/2, y+h-60, 40, "#1c7ed6")
    # window
    rrect(ctx, 1240, 80, 260, 150, 8); setc(ctx, "#a5d8ff"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#868e96"); ctx.stroke()
    line(ctx, 1370, 80, 1370, 230, 5, "#868e96")

def bg_lab_corr(ctx):
    ctx.rectangle(0, 0, W, FLOOR); setc(ctx, "#e9ecef"); ctx.fill()
    ctx.rectangle(0, FLOOR-180, W, 180); setc(ctx, "#c3fae8"); ctx.fill()
    lab_floor(ctx)
    for i, dx in enumerate((160, 620, 1080, 1540)):
        rrect(ctx, dx, FLOOR-440, 220, 440, 6); setc(ctx, "#ced4da"); ctx.fill_preserve()
        ctx.set_line_width(5); setc(ctx, "#868e96"); ctx.stroke()
        rrect(ctx, dx+70, FLOOR-400, 80, 110, 6); setc(ctx, "#a5d8ff"); ctx.fill()
        rrect(ctx, dx+40, FLOOR-520, 140, 56, 8); setc(ctx, "#1c7ed6"); ctx.fill()
        text(ctx, f"{i+1}", dx+110, FLOOR-478, 36, "#ffffff")
    for lx in (380, 1300):
        ctx.arc(lx, 70, 30, 0, math.pi, ); setc(ctx, "#c92a2a"); ctx.fill()
    for lx in range(100, W, 500):
        rrect(ctx, lx, 20, 260, 20, 8); setc(ctx, "#ffffff"); ctx.fill()

def bg_lab_ext(ctx):
    sky(ctx, "#a5d8ff", "#e7f5ff")
    ctx.rectangle(0, FLOOR-60, W, 60+H); setc(ctx, "#8ce99a"); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#868e96"); ctx.fill()
    # building
    rrect(ctx, 620, 230, 1100, FLOOR-230, 8); setc(ctx, "#f8f9fa"); ctx.fill_preserve()
    ctx.set_line_width(6); setc(ctx, "#adb5bd"); ctx.stroke()
    for r in range(3):
        for c in range(7):
            rrect(ctx, 670 + c*150, 280 + r*150, 100, 90, 6); setc(ctx, "#74c0fc"); ctx.fill()
    rrect(ctx, 1110, FLOOR-170, 140, 170, 6); setc(ctx, "#495057"); ctx.fill()
    # fence + barbed wire
    for fx in range(0, W, 60):
        line(ctx, fx, FLOOR-260, fx, FLOOR, 6, "#495057")
    for yy in (FLOOR-250, FLOOR-150, FLOOR-50):
        line(ctx, 0, yy, 600, yy, 3, "#495057")
    for xx in range(0, 600, 24):
        ctx.arc(xx, FLOOR-262, 10, math.pi, 2*math.pi); ctx.set_line_width(2); setc(ctx, "#495057"); ctx.stroke()
    # gate booth
    rrect(ctx, 380, FLOOR-230, 160, 230, 8); setc(ctx, "#dee2e6"); ctx.fill_preserve()
    ctx.set_line_width(5); setc(ctx, "#868e96"); ctx.stroke()
    rrect(ctx, 400, FLOOR-200, 120, 80, 6); setc(ctx, "#a5d8ff"); ctx.fill()
    rrect(ctx, 380, FLOOR-300, 160, 50, 8); setc(ctx, "#2b8a3e"); ctx.fill()
    text(ctx, "GenVita", 460, FLOOR-264, 30, "#ffffff")

def bg_wc(ctx):
    ctx.rectangle(0, 0, W, FLOOR); setc(ctx, "#dbe4ff"); ctx.fill()
    for x in range(0, W, 80):
        line(ctx, x, 0, x, FLOOR, 2, "#bac8ff")
    for y in range(0, FLOOR, 80):
        line(ctx, 0, y, W, y, 2, "#bac8ff")
    lab_floor(ctx)
    rrect(ctx, 560, 150, 800, 460, 20); setc(ctx, "#868e96"); ctx.fill()
    rrect(ctx, 580, 170, 760, 420, 14); setc(ctx, "#e7f5ff"); ctx.fill()
    ctx.move_to(620, 560); ctx.line_to(760, 200); ctx.line_to(800, 200); ctx.line_to(660, 560); ctx.close_path()
    setc(ctx, "#ffffff", 0.5); ctx.fill()
    rrect(ctx, 760, FLOOR-260, 400, 70, 20); setc(ctx, "#f8f9fa"); ctx.fill_preserve()
    ctx.set_line_width(5); setc(ctx, "#868e96"); ctx.stroke()
    line(ctx, 960, FLOOR-260, 960, FLOOR-310, 12, "#adb5bd")

def bg_room(ctx):
    ctx.rectangle(0, 0, W, FLOOR); setc(ctx, "#fff4e6"); ctx.fill()
    for x in range(0, W, 120):
        line(ctx, x, 0, x, FLOOR, 8, "#ffe8cc")
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#b08968"); ctx.fill()
    for x in range(0, W, 160):
        line(ctx, x, FLOOR, x, H, 3, "#9c6644")
    line(ctx, 0, FLOOR, W, FLOOR, 6, "#7f5539")
    # window
    rrect(ctx, 1200, 140, 460, 340, 10); setc(ctx, "#a5d8ff"); ctx.fill_preserve()
    ctx.set_line_width(10); setc(ctx, "#f8f9fa"); ctx.stroke()
    line(ctx, 1430, 140, 1430, 480, 8, "#f8f9fa")
    for bx, bh in ((1220, 200), (1300, 260), (1480, 180), (1560, 240)):
        ctx.rectangle(bx, 480-bh*0.6, 70, bh*0.6); setc(ctx, "#748ffc"); ctx.fill()
    # bed
    rrect(ctx, 80, FLOOR-160, 560, 120, 16); setc(ctx, "#4c6ef5"); ctx.fill()
    rrect(ctx, 80, FLOOR-200, 160, 60, 20); setc(ctx, "#ffffff"); ctx.fill()
    rrect(ctx, 60, FLOOR-260, 30, 260, 8); setc(ctx, "#7f5539"); ctx.fill()
    # desk + pc
    rrect(ctx, 760, FLOOR-260, 380, 24, 6); setc(ctx, "#7f5539"); ctx.fill()
    line(ctx, 790, FLOOR-236, 790, FLOOR, 12, "#7f5539"); line(ctx, 1110, FLOOR-236, 1110, FLOOR, 12, "#7f5539")
    rrect(ctx, 850, FLOOR-450, 220, 150, 10); setc(ctx, "#212529"); ctx.fill()
    rrect(ctx, 864, FLOOR-436, 192, 122, 6); setc(ctx, "#5c7cfa"); ctx.fill()
    line(ctx, 960, FLOOR-300, 960, FLOOR-262, 12, "#212529")
    # poster
    rrect(ctx, 300, 160, 220, 300, 6); setc(ctx, "#ffd43b"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(410, 280, 60, 0, 2*math.pi); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "NIKO", 410, 420, 40, "#1a1a1a")

def city(ctx, top, bot, win_on=0.3, seed=7, lamp=False):
    sky(ctx, top, bot)
    rng = random.Random(seed)
    x = -40
    while x < W:
        bw = rng.randint(180, 320); bh = rng.randint(320, 640)
        col = rng.choice(["#495057", "#343a40", "#5c5f66", "#3b3f45"])
        ctx.rectangle(x, FLOOR-bh, bw, bh); setc(ctx, col); ctx.fill()
        for wy in range(FLOOR-bh+30, FLOOR-60, 70):
            for wx in range(x+20, x+bw-40, 60):
                on = rng.random() < win_on
                rrect(ctx, wx, wy, 34, 40, 4); setc(ctx, "#ffe066" if on else "#212529"); ctx.fill()
        x += bw + rng.randint(10, 30)
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#2b2d31"); ctx.fill()
    ctx.rectangle(0, FLOOR, W, 40); setc(ctx, "#868e96"); ctx.fill()
    for lx in range(0, W, 220):
        line(ctx, lx+60, FLOOR+120, lx+160, FLOOR+120, 8, "#f8f9fa")
    if lamp:
        for lx in (300, 1300):
            line(ctx, lx, FLOOR, lx, 300, 10, "#212529")
            ctx.arc(lx+30, 300, 22, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
            rg = cairo.RadialGradient(lx+30, 310, 10, lx+30, 500, 420)
            rg.add_color_stop_rgba(0, *rgb("#ffe066", 0.28)); rg.add_color_stop_rgba(1, *rgb("#ffe066", 0))
            ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()

def bg_alley(ctx):
    ctx.rectangle(0, 0, W, H); setc(ctx, "#2b2d31"); ctx.fill()
    for y in range(0, FLOOR, 46):
        off = 0 if (y//46) % 2 else 50
        for x in range(-100+off, W, 100):
            rrect(ctx, x, y, 94, 40, 4); setc(ctx, "#5c3d2e"); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#1f2023"); ctx.fill()
    rrect(ctx, 1300, FLOOR-220, 380, 220, 10); setc(ctx, "#2f9e44"); ctx.fill_preserve()
    ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    line(ctx, 960, 0, 960, 200, 6, "#1a1a1a")
    ctx.arc(960, 220, 26, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
    rg = cairo.RadialGradient(960, 240, 20, 960, 600, 600)
    rg.add_color_stop_rgba(0, *rgb("#ffe066", 0.35)); rg.add_color_stop_rgba(1, *rgb("#ffe066", 0))
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()

STORE_GATE = (560, 300, 800, FLOOR-300)

def bg_store_out(ctx):
    sky(ctx, "#0b1736", "#1c2a4f")
    ctx.rectangle(300, 120, 1320, FLOOR-120); setc(ctx, "#dee2e6"); ctx.fill()
    rrect(ctx, 500, 150, 920, 110, 14); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "SUPERMARKET", 960, 232, 76, "#ffffff")
    x, y, w, h = STORE_GATE
    ctx.rectangle(x, y, w, h); setc(ctx, "#ffe8a3"); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#343a40"); ctx.fill()
    for lx in range(80, W, 260):
        line(ctx, lx, FLOOR+20, lx+120, H, 5, "#f8f9fa")
    line(ctx, 160, FLOOR, 160, 260, 10, "#212529")
    ctx.arc(190, 260, 24, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()

def bg_dock(ctx):
    sky(ctx, "#070b17", "#141c33")
    ctx.rectangle(0, 140, W, FLOOR-140); setc(ctx, "#495057"); ctx.fill()
    for y in range(140, FLOOR, 50):
        line(ctx, 0, y, W, y, 2, "#3b3f45")
    # loading gate
    rrect(ctx, 600, 300, 720, FLOOR-300, 4); setc(ctx, "#868e96"); ctx.fill()
    for yy in range(300, FLOOR-60, 30):
        line(ctx, 600, yy, 1320, yy, 3, "#5c5f66")
    # bent bottom with a gap
    ctx.move_to(600, FLOOR-60); ctx.line_to(820, FLOOR-60); ctx.curve_to(900, FLOOR-120, 1000, FLOOR-110, 1080, FLOOR-60)
    ctx.line_to(1320, FLOOR-60); ctx.line_to(1320, FLOOR); ctx.line_to(600, FLOOR); ctx.close_path()
    setc(ctx, "#0b0b0b"); ctx.fill()
    ctx.rectangle(600, FLOOR-60, 720, 6); setc(ctx, "#868e96"); ctx.fill()
    rrect(ctx, 820, 230, 280, 54, 8); setc(ctx, "#f08c00"); ctx.fill()
    text(ctx, "LOADING DOCK", 960, 270, 34, "#1a1a1a")
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#2b2d31"); ctx.fill()
    for px in (120, 300):
        rrect(ctx, px, FLOOR-60, 160, 60, 4); setc(ctx, "#9c6644"); ctx.fill()
    rrect(ctx, 1480, FLOOR-200, 340, 200, 8); setc(ctx, "#1864ab"); ctx.fill()
    line(ctx, 1700, 140, 1700, 60, 6, "#212529")
    ctx.arc(1700, 160, 20, 0, 2*math.pi); setc(ctx, "#ff922b"); ctx.fill()

def bg_road(ctx):
    sky(ctx, "#ffd8a8", "#ffa94d")
    ctx.arc(1500, 640, 120, 0, 2*math.pi); setc(ctx, "#ff922b"); ctx.fill()
    ctx.rectangle(0, FLOOR-200, W, 200); setc(ctx, "#94d82d"); ctx.fill()
    for i, x in enumerate(range(0, W, 300)):
        ctx.arc(x+100, FLOOR-200, 90, math.pi, 2*math.pi); setc(ctx, "#74b816"); ctx.fill()
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#495057"); ctx.fill()
    for lx in range(0, W, 200):
        line(ctx, lx, FLOOR+100, lx+100, FLOOR+100, 8, "#f8f9fa")
    rrect(ctx, 200, FLOOR-300, 260, 90, 8); setc(ctx, "#1c7ed6"); ctx.fill()
    line(ctx, 330, FLOOR-210, 330, FLOOR, 8, "#495057")
    text(ctx, "CITY 7 mi", 330, FLOOR-240, 34, "#ffffff")

def bg_er(ctx):
    city(ctx, "#1c2a4f", "#364fc7", 0.6, 3)
    rrect(ctx, 500, 260, 920, FLOOR-260, 8); setc(ctx, "#f8f9fa"); ctx.fill()
    rrect(ctx, 760, 300, 400, 80, 10); setc(ctx, "#c92a2a"); ctx.fill()
    text(ctx, "HOSPITAL", 960, 358, 50, "#ffffff")
    rrect(ctx, 820, FLOOR-260, 280, 260, 6); setc(ctx, "#a5d8ff"); ctx.fill()
    for r in range(2):
        for c in range(5):
            rrect(ctx, 540 + c*180, 420 + r*130, 110, 80, 6); setc(ctx, "#ffe066"); ctx.fill()

engine.BGS.update(dict(
    lab=bg_lab, lab_corr=bg_lab_corr, lab_ext=bg_lab_ext, wc=bg_wc, room=bg_room,
    street_day=lambda c: city(c, "#74c0fc", "#d0ebff", 0.0, 7),
    street_eve=lambda c: city(c, "#f76707", "#ffc078", 0.35, 8, True),
    street_night=lambda c: city(c, "#0b1736", "#1c2a4f", 0.45, 9, True),
    alley=bg_alley, store_out=bg_store_out, dock=bg_dock, road=bg_road, er=bg_er))

# ------------------------------------------------------------ helpers
def P(t, d, a=0.0, b=1.0):
    return ease((t/d - a)/max(b-a, 1e-3))

def cam(ctx, t, d, z0=1.0, z1=1.06, cx=W/2, cy=H/2, cx1=None, cy1=None, shake=0.0):
    p = ease(t/max(d, 0.01))
    z = lerp(z0, z1, p)
    x = lerp(cx, cx1 if cx1 is not None else cx, p)
    y = lerp(cy, cy1 if cy1 is not None else cy, p)
    hw, hh = W/(2*z), H/(2*z)
    x = min(max(x, hw), W-hw); y = min(max(y, hh), H-hh)
    sx = sy = 0
    if shake:
        sx = shake*math.sin(t*53); sy = shake*math.cos(t*41)
    ctx.translate(W/2+sx, H/2+sy); ctx.scale(z, z); ctx.translate(-x, -y)

def name_tag(ctx, t, name, sub, x, y):
    k = back_out(clamp(t*3))
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    font(ctx, 52)
    w = max(text_w(ctx, name), 0) + 60
    font(ctx, 30, "Inter ExtraBold")
    w = max(w, text_w(ctx, sub) + 60)
    rrect(ctx, -w/2, -60, w, 120, 18); setc(ctx, "#0b0f1a", 0.9); ctx.fill_preserve()
    ctx.set_line_width(4); setc(ctx, "#ffe066"); ctx.stroke()
    text(ctx, name, 0, -8, 52, "#ffe066")
    text(ctx, sub, 0, 38, 30, "#ffffff", fam="Inter ExtraBold")
    ctx.restore()

def card_bg(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.04)
    paint_bg(ctx, "grid")
    ctx.restore()

def virus(ctx, x, y, r, col="#94d82d", rot=0.0):
    for i in range(10):
        a = rot + i*math.pi/5
        line(ctx, x+math.cos(a)*r, y+math.sin(a)*r, x+math.cos(a)*r*1.35, y+math.sin(a)*r*1.35, r*0.12, "#1a1a1a")
        ctx.arc(x+math.cos(a)*r*1.4, y+math.sin(a)*r*1.4, r*0.13, 0, 2*math.pi); setc(ctx, col); ctx.fill()
    ctx.arc(x, y, r, 0, 2*math.pi); setc(ctx, col); ctx.fill_preserve()
    ctx.set_line_width(max(3, r*0.08)); setc(ctx, "#1a1a1a"); ctx.stroke()

# ------------------------------------------------------------ cards
def c_vector(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "VIRUS COURIER", 1400, 660)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.arc(330, 40, 230, 0, 2*math.pi); setc(ctx, "#ffe3e3"); ctx.fill_preserve(); ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(330, 40, 80, 0, 2*math.pi); setc(ctx, "#ffa8a8"); ctx.fill()
    text(ctx, "cell", 330, 330, 40, "#495057", fam="Inter ExtraBold")
    vx = lerp(-480, 230, P(t, d, 0.2, 0.75))
    virus(ctx, vx, 40, 60, "#74c0fc", t)
    rrect(ctx, vx-40, -70, 80, 50, 6); setc(ctx, "#fff3bf"); ctx.fill_preserve(); ctx.set_line_width(4); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.move_to(vx-40, -70); ctx.line_to(vx, -40); ctx.line_to(vx+40, -70); ctx.stroke()
    text(ctx, "harmless virus", -330, -200, 44, "#1c7ed6")
    ctx.restore()

def c_genetherapy(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "GENE THERAPY", 1300, 620)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    virus(ctx, -380, 0, 90, "#74c0fc", t*0.5)
    text(ctx, "→", -150, 30, 120, "#1a1a1a")
    # DNA helix
    for i in range(14):
        yy = -200 + i*30
        a = math.sin(i*0.6 + t*2)*90
        line(ctx, 150-a, yy, 150+a, yy, 5, "#adb5bd")
        ctx.arc(150-a, yy, 12, 0, 2*math.pi); setc(ctx, "#e03131"); ctx.fill()
        ctx.arc(150+a, yy, 12, 0, 2*math.pi); setc(ctx, "#1c7ed6"); ctx.fill()
    text(ctx, "already treats rare diseases", 0, 260, 44, "#2b8a3e")
    ctx.restore()

def c_heal(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "REGENERIN", 1300, 620)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rat(ctx, -150, 120, 2.6, 1, t)
    fr = P(t, d, 0.2, 0.8)
    a = 1 - fr
    line(ctx, 0, 60, 60, 20, 10*a+1, "#e03131")
    timer_ring(ctx, 380, -20, 150, fr, f"{fr*6:.0f} h", "#2b8a3e", "wound heals")
    ctx.restore()

def c_side(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "SIDE EFFECT", 1300, 620, col="#fff5f5")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rat(ctx, -100 + math.sin(t*14)*6, 150, 3.0, 1, t*3, evil=True)
    for i, lab in enumerate(("aggression", "won't eat", "bites everything")):
        if t/d > 0.2 + i*0.2:
            text(ctx, "✗ " + lab, 380, -100 + i*90, 50, "#c92a2a", fam="DejaVu Sans")
    ctx.restore()

def c_rabies_path(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "RABIES: THE VIRUS PATH", 1400, 680)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    info = person(ctx, -200, 300, 1.4, "guy", "reach", "worried", 1, ph=0)
    hx, hy = info["hand"]; bx, by = info["head"]
    ctx.arc(hx, hy, 18, 0, 2*math.pi); setc(ctx, "#e03131"); ctx.fill()
    fr = P(t, d, 0.15, 0.8)
    pts = [(hx, hy), (hx-80, hy-20), (-60, -60), (bx, by+20)]
    n = 14
    for i in range(n):
        q = i/(n-1)
        if q > fr:
            break
        seg = q*3; j = min(2, int(seg)); u = seg-j
        x = lerp(pts[j][0], pts[j+1][0], u); y = lerp(pts[j][1], pts[j+1][1], u)
        ctx.arc(x, y, 10, 0, 2*math.pi); setc(ctx, "#94d82d"); ctx.fill_preserve(); ctx.set_line_width(3); setc(ctx, "#1a1a1a"); ctx.stroke()
    if fr > 0.95:
        ctx.arc(bx, by, 70, 0, 2*math.pi); setc(ctx, "#e03131", 0.4+0.2*math.sin(t*8)); ctx.fill()
    text(ctx, "bite", hx+60, hy+10, 40, "#c92a2a", align="left")
    text(ctx, "along nerves → to brain", 330, -200, 44, "#2b8a3e")
    ctx.restore()

def c_rabies_loop(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE VIRUS CONTROLS ITS HOST", 1450, 660)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    labs = ["bite", "virus in brain", "aggression", "new bite"]
    for i, lab in enumerate(labs):
        a = -math.pi/2 + i*math.pi/2
        x = math.cos(a)*400; y = math.sin(a)*190 + 30
        on = (int(t*1.2) % 4) == i
        rrect(ctx, x-170, y-50, 340, 100, 24); setc(ctx, "#e03131" if on else "#ffffff"); ctx.fill_preserve()
        ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, lab, x, y+14, 40, "#ffffff" if on else "#1a1a1a")
    ctx.arc(0, 30, 150, 0, 2*math.pi); ctx.set_line_width(6); ctx.set_dash([14, 14]); setc(ctx, "#868e96"); ctx.stroke(); ctx.set_dash([])
    ctx.restore()

def c_doctor(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "IMPORTANT IN REAL LIFE", 1400, 640, col="#ebfbee")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    person(ctx, -350, 280, 1.1, "doctor", "point", "happy", 1, ph=t)
    rrect(ctx, -60, -170, 620, 300, 26); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    text(ctx, "bitten by an animal?", 250, -80, 46, "#1a1a1a")
    text(ctx, "SEE A DOCTOR NOW", 250, 30, 64, "#c92a2a")
    text(ctx, "don't wait for symptoms", 250, 100, 36, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_freezer(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "MINUS 80 DEGREES", 1300, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -60, -230, 120, 400, 60); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(0, 200, 90, 0, 2*math.pi); setc(ctx, "#1c7ed6"); ctx.fill_preserve(); ctx.stroke()
    lv = lerp(0.9, 0.12, P(t, d, 0.1, 0.6))
    rrect(ctx, -30, 170 - 380*lv, 60, 380*lv + 20, 30); setc(ctx, "#1c7ed6"); ctx.fill()
    text(ctx, f"{int(lerp(20, -80, P(t, d, 0.1, 0.6)))}°", 0, 225, 60, "#ffffff")
    for i in range(3):
        vial(ctx, 300 + i*110, 60, 1.6, glow=False)
    text(ctx, "how viruses are stored", 400, -170, 40, "#1c7ed6")
    ctx.restore()

def c_rat_hole(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "A RAT FITS THROUGH A HOLE…", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.arc(250, 40, 130, 0, 2*math.pi); setc(ctx, "#ced4da"); ctx.fill_preserve(); ctx.set_line_width(8); setc(ctx, "#868e96"); ctx.stroke()
    text(ctx, "≈ 1 inch", 250, 60, 60, "#495057")
    text(ctx, "…the size of a coin", 250, 250, 46, "#c92a2a")
    rx = lerp(-500, -120, P(t, d, 0.1, 0.8))
    rat(ctx, rx, 120, 2.2, 1, t*3)
    ctx.restore()

def c_fever(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "FEVER IS A WEAPON", 1400, 660)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.1, 0.7)
    rrect(ctx, -460, -230, 110, 400, 55); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(-405, 200, 85, 0, 2*math.pi); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.stroke()
    rrect(ctx, -430, 160 - 330*lerp(0.35, 0.92, fr), 50, 330*lerp(0.35, 0.92, fr) + 30, 25); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, f"{lerp(36.6, 39.2, fr):.1f}°", -405, 225, 50, "#ffffff")
    for i in range(5):
        x = -50 + (i % 3)*190; y = -90 + (i//3)*200
        r = 50*(1 - 0.6*fr)
        virus(ctx, x, y, max(10, r), "#94d82d", t)
    for i in range(3):
        x = 0 + i*220 + 30*math.sin(t*2+i); y = 200
        ctx.arc(x, y, 50, 0, 2*math.pi); setc(ctx, "#74c0fc"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
        ctx.arc(x, y, 18, 0, 2*math.pi); setc(ctx, "#1864ab"); ctx.fill()
    text(ctx, "immune cells", 220, 300, 34, "#1864ab", fam="Inter ExtraBold")
    ctx.restore()

def c_ant(ctx, t, d, stage=0):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "ZOMBIE FUNGUS", 1400, 680, col="#f4fce3")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    # stem + leaf
    line(ctx, -100, 330, -100, -250, 14, "#5c940d")
    ctx.save(); ctx.translate(-100, -120); ctx.rotate(-0.5); ctx.scale(2.4, 0.9)
    ctx.arc(70, 0, 70, 0, 2*math.pi); ctx.restore(); setc(ctx, "#82c91e"); ctx.fill()
    # ant
    if stage == 0:
        ay = lerp(300, 0, P(t, d, 0.1, 0.9)); ax = -100
    else:
        ax, ay = 40, -170
    ctx.save(); ctx.translate(ax, ay)
    for i, (dx, r) in enumerate(((-30, 18), (0, 14), (32, 22))):
        ctx.arc(dx, 0, r, 0, 2*math.pi); setc(ctx, "#2b2b2b"); ctx.fill()
    for lx in (-10, 5, 20):
        line(ctx, lx, 0, lx-12, 28, 4, "#2b2b2b"); line(ctx, lx, 0, lx+12, -28, 4, "#2b2b2b")
    if stage >= 1:
        h = 160*P(t, d, 0.2, 0.7)
        line(ctx, 40, -10, 60, -10-h, 9, "#e8590c")
        if stage >= 2 or t/d > 0.7:
            ctx.arc(60, -10-h, 18, 0, 2*math.pi); setc(ctx, "#ff922b"); ctx.fill()
            for i in range(8):
                tt = (t*0.5 + i/8) % 1
                ctx.arc(60 + math.cos(i)*tt*260, -10-h + tt*300, 7, 0, 2*math.pi); setc(ctx, "#ffa94d", 1-tt); ctx.fill()
    ctx.restore()
    txt = {0: "forces the ant to climb", 1: "clamps onto a leaf", 2: "spores rain on new ants"}[stage]
    text(ctx, txt, 330, 280, 40, "#2b8a3e")
    ctx.restore()

def c_r0_def(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE R0 NUMBER", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    text(ctx, "R0", -380, 60, 220, "#e03131", "#1a1a1a", 10)
    person(ctx, 120, 220, 0.8, "zombie", "stand", "neutral", 1, ph=t)
    for i in range(3):
        if t/d > 0.25 + i*0.15:
            person(ctx, 330 + i*110, 220, 0.55, "guy", "stand", "worried", -1, ph=t)
    text(ctx, "how many people one sick person infects", 0, 290, 40, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_r0_threshold(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE LINE IS 1", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    for i, (lab, good, col) in enumerate((("R0 < 1", "the disease fades", "#2b8a3e"), ("R0 > 1", "grows like an avalanche", "#c92a2a"))):
        x = -330 + i*660
        if t/d < 0.1 + i*0.4:
            continue
        rrect(ctx, x-280, -200, 560, 400, 30); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, col); ctx.stroke()
        text(ctx, lab, x, -70, 90, col)
        text(ctx, good, x, 60, 46, "#1a1a1a")
        # mini graph
        ctx.move_to(x-200, 160)
        for j in range(20):
            xx = x-200 + j*20
            yy = 160 - (j*j*0.3 if i else 40*math.exp(-j*0.15))
            ctx.line_to(xx, max(yy, 90))
        ctx.set_line_width(6); setc(ctx, col); ctx.stroke()
    ctx.restore()

def c_r0_compare(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHO SPREADS FASTER", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.1, 0.6)
    for i, (lab, lo, hi, col) in enumerate((("Ebola", 1.5, 2.5, "#f08c00"), ("Measles", 12, 18, "#c92a2a"))):
        y = -100 + i*200
        if i == 1 and t/d < 0.45:
            continue
        f2 = fr if i == 0 else P(t, d, 0.45, 0.85)
        text(ctx, lab, -470, y+20, 56, "#1a1a1a", align="left")
        rrect(ctx, -180, y-30, 700*hi/18*f2, 60, 18); setc(ctx, col); ctx.fill()
        text(ctx, f"{lo:g}–{hi:g}", -170 + 700*hi/18*f2 + 20, y+18, 46, col, align="left")
    ctx.restore()

def c_r0_tree(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "AVALANCHE", 1500, 680, col="#fff5f5")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    levels = [1, 3, 9, 27, 81]
    shown = int(clamp(t/d*1.1)*5.0 + 0.999)
    for li, n in enumerate(levels[:max(1, shown)]):
        y = -230 + li*115
        cols = min(n, 81)
        sp = min(1300/cols, 120)
        for j in range(cols):
            x = (j - (cols-1)/2)*sp
            r = max(5, min(26, sp*0.38))
            ctx.arc(x, y, r, 0, 2*math.pi); setc(ctx, "#e03131" if li else "#1a1a1a"); ctx.fill()
        text(ctx, str(n), 640, y+16, 44, "#c92a2a")
    ctx.restore()

def c_title(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.0)
    paint_bg(ctx, "lab")
    ctx.restore()
    rw = 1 - P(t, d, 0.0, 0.35)
    setc(ctx, "#05070d", 0.4 + 0.4*(1-rw)); ctx.rectangle(0, 0, W, H); ctx.fill()
    if rw > 0:
        for i in range(12):
            y = (i*97 + t*2400) % H
            setc(ctx, "#ffffff", 0.25*rw); ctx.rectangle(0, y, W, 6); ctx.fill()
        text(ctx, "◀◀ −16 HOURS", W/2, H/2+40, 110, "#ffffff", "#1a1a1a", 10, alpha=rw)
    k = P(t, d, 0.3, 0.45)
    if k > 0:
        kk = back_out(clamp((t/d-0.3)*4))
        ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
        text(ctx, "EPISODE 2", 0, 0, 200, "#ffe066", "#1a1a1a", 18)
        text(ctx, "HOW IT ALL BEGAN", 0, 120, 84, "#ffffff", "#1a1a1a", 12)
        rrect(ctx, -360, 170, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill()
        text(ctx, "ZOMBIE APOCALYPSE", 0, 220, 44, "#ffffff")
        ctx.restore()

def c_question(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(k, k)
    text(ctx, "WOULD YOU OPEN THE DOOR?", 0, -170, 84, "#ffffff", "#1a1a1a", 10)
    for i, (lab, col) in enumerate((("OPEN", "#2b8a3e"), ("KEEP IT SHUT", "#c92a2a"))):
        x = -360 + i*720
        rrect(ctx, x-310, -80, 620, 230, 40); setc(ctx, col); ctx.fill_preserve()
        ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, lab, x, 60, 66, "#ffffff", "#1a1a1a", 8)
    text(ctx, "TELL ME IN THE COMMENTS", 0, 270, 56, "#ffe066", "#1a1a1a", 8)
    ctx.restore()

def c_sub(ctx, t, d):
    card_bg(ctx, t, d)
    person(ctx, 520, FLOOR+40, 1.2, "niko", "wave", "happy", 1, ph=t*2)
    person(ctx, 300, FLOOR+40, 1.1, "tema", "stand", "worried", 1, ph=t*2, hold="bandage")
    k = back_out(clamp((t-0.3)*2))
    pressed = t/d > 0.65
    subscribe_button(ctx, 1250, 470, k*(0.93 if 0.6 < t/d < 0.68 else 1.0), pressed)
    text(ctx, "EPISODE 3 — NIKO DECIDES", 1250, 650, 60, "#ffe066", "#1a1a1a", 8)
    text(ctx, "NIKO'S DIARY", 1250, 260, 90, "#ffffff", "#1a1a1a", 10)

CARDS = dict(vector=c_vector, genetherapy=c_genetherapy, heal=c_heal, side=c_side, rabies_path=c_rabies_path,
             rabies_loop=c_rabies_loop, doctor=c_doctor, freezer=c_freezer, rat_hole=c_rat_hole, fever=c_fever,
             ant0=lambda c, t, d: c_ant(c, t, d, 0), ant1=lambda c, t, d: c_ant(c, t, d, 1),
             ant2=lambda c, t, d: c_ant(c, t, d, 2), r0_def=c_r0_def, r0_thr=c_r0_threshold,
             r0_cmp=c_r0_compare, r0_tree=c_r0_tree, title=c_title, question=c_question, sub=c_sub)


def c_title3(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.05)
    paint_bg(ctx, "doorclose")
    ctx.restore()
    setc(ctx, "#05070d", 0.75); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 3", 0, 0, 220, "#ffe066", "#1a1a1a", 18)
    text(ctx, "THE ESCAPE", 0, 120, 96, "#ffffff", "#1a1a1a", 12)
    rrect(ctx, -360, 170, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 220, 44, "#ffffff")
    ctx.restore()

def c_wash(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "IF AN ANIMAL BITES YOU", 1400, 660, col="#e7f5ff")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    # tap + water
    rrect(ctx, -520, -220, 200, 40, 10); setc(ctx, "#adb5bd"); ctx.fill()
    rrect(ctx, -350, -220, 40, 90, 10); setc(ctx, "#adb5bd"); ctx.fill()
    for i in range(10):
        yy = (-130 + ((t*300 + i*40) % 300))
        ctx.arc(-330 + math.sin(i)*6, yy, 9, 0, 2*math.pi); setc(ctx, "#339af0"); ctx.fill()
    rrect(ctx, -420, 170, 180, 60, 20); setc(ctx, "#ffc9de"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    text(ctx, "SOAP", -330, 212, 34, "#1a1a1a")
    fr = P(t, d, 0.1, 0.9)
    timer_ring(ctx, 250, -40, 180, fr, f"{int(fr*15)}", "#1c7ed6")
    text(ctx, "WASH 15+ MINUTES", 250, 230, 52, "#1864ab")
    ctx.restore()

def c_doctor3(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THEN, A DOCTOR", 1400, 640, col="#ebfbee")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    person(ctx, -350, 280, 1.1, "doctor", "point", "happy", 1, ph=t)
    rrect(ctx, -60, -170, 620, 300, 26); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    text(ctx, "1. WASH 15 MIN", 250, -70, 50, "#1c7ed6")
    text(ctx, "2. SEE A DOCTOR", 250, 30, 50, "#c92a2a")
    text(ctx, "don't wait for symptoms", 250, 95, 34, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_voice(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY HIS VOICE CHANGED", 1400, 660)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    # vocal cords: two folds
    fr = P(t, d, 0.2, 0.7)
    for sg in (-1, 1):
        ctx.save(); ctx.translate(-250 + sg*60, 20); ctx.rotate(sg*0.2)
        ctx.save(); ctx.scale(0.35, 1.0); ctx.arc(0, 0, 160, 0, 2*math.pi); ctx.restore()
        setc(ctx, "#ffa8a8" if fr < 0.5 else "#e8590c"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
        ctx.restore()
    text(ctx, "vocal cords", -250, 250, 38, "#495057", fam="Inter ExtraBold")
    # wave
    ctx.move_to(60, 20)
    for i in range(60):
        x = 60 + i*8
        amp = 60*(1 if fr < 0.5 else 0.5 + 0.5*math.sin(i*1.7))
        y = 20 + math.sin(i*0.5 + t*8)*amp*(1 if fr < 0.5 else (1 if i % 3 else 0.2))
        ctx.line_to(x, y)
    ctx.set_line_width(7); setc(ctx, "#1c7ed6" if fr < 0.5 else "#c92a2a"); ctx.stroke()
    text(ctx, "smooth" if fr < 0.5 else "dry = hoarse", 300, -150, 50, "#1c7ed6" if fr < 0.5 else "#c92a2a")
    ctx.restore()

def c_honey_wound(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "MEDICAL HONEY", 1400, 660)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    honey_jar(ctx, -350, 120, 2.6)
    rrect(ctx, 0, -150, 520, 280, 26); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    text(ctx, "fights bacteria", 260, -60, 46, "#2b8a3e")
    text(ctx, "used in wound dressings", 260, 10, 36, "#495057", fam="Inter ExtraBold")
    if t/d > 0.5:
        rrect(ctx, 0, 170, 520, 90, 20); setc(ctx, "#c92a2a"); ctx.fill()
        text(ctx, "kitchen honey ≠ sterile", 260, 230, 40, "#ffffff")
    ctx.restore()

def c_chills(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY FEVER MAKES YOU SHIVER", 1450, 680)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    # thermostat dial
    fr = P(t, d, 0.1, 0.5)
    ctx.arc(-380, 0, 170, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
    a = -math.pi*0.9 + fr*math.pi*0.8
    line(ctx, -380, 0, -380 + math.cos(a)*130, math.sin(a)*130, 12, "#e03131")
    text(ctx, f"{lerp(37.0, 39.0, fr):.0f}°C", -380, 110, 50, "#e03131")
    text(ctx, "brain's thermostat", -380, 250, 34, "#495057", fam="Inter ExtraBold")
    # shivering person
    sh = 6*math.sin(t*40) if t/d > 0.35 else 0
    person(ctx, 280 + sh, 280, 1.2, "tema", "hug", "scared", -1, ph=t)
    if t/d > 0.35:
        for i in range(6):
            tt = (t*0.8 + i/6) % 1
            ctx.arc(200 + i*40, 40 - tt*200, 10 + tt*10, 0, 2*math.pi); setc(ctx, "#ff922b", 1-tt); ctx.fill()
        text(ctx, "muscles = heater", 300, -220, 46, "#e8590c")
    ctx.restore()

def c_breaths(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "NORMAL BREATHING", 1300, 620)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    b = 0.5 + 0.5*math.sin(t*1.6)
    lungs(ctx, -300, 60, 1.6 + 0.3*b)
    text(ctx, "12–20", 250, 20, 140, "#1c7ed6")
    text(ctx, "breaths per minute", 250, 100, 40, "#495057", fam="Inter ExtraBold")
    text(ctx, "adult, at rest", 250, 160, 34, "#868e96", fam="Inter ExtraBold")
    ctx.restore()

def c_question3(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(k, k)
    text(ctx, "IS TOMMY STILL TOMMY?", 0, -170, 84, "#ffffff", "#1a1a1a", 10)
    for i, (lab, col) in enumerate((("YES", "#2b8a3e"), ("NO", "#c92a2a"))):
        x = -360 + i*720
        rrect(ctx, x-310, -80, 620, 230, 40); setc(ctx, col); ctx.fill_preserve()
        ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, lab, x, 60, 90, "#ffffff", "#1a1a1a", 8)
    text(ctx, "TELL ME IN THE COMMENTS", 0, 270, 56, "#ffe066", "#1a1a1a", 8)
    ctx.restore()

def c_sub3(ctx, t, d):
    card_bg(ctx, t, d)
    person(ctx, 520, FLOOR+40, 1.2, "niko", "wave", "happy", 1, ph=t*2)
    person(ctx, 300, FLOOR+40, 1.1, "tema", "stand", "sleepy", 1, ph=t*2, hold="bandage")
    k = back_out(clamp((t-0.3)*2))
    pressed = t/d > 0.65
    subscribe_button(ctx, 1250, 470, k*(0.93 if 0.6 < t/d < 0.68 else 1.0), pressed)
    text(ctx, "DAY 4 — TOMORROW", 1250, 650, 64, "#ffe066", "#1a1a1a", 8)
    text(ctx, "NIKO'S DIARY", 1250, 260, 90, "#ffffff", "#1a1a1a", 10)

def c_diary_page(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-40); ctx.scale(k, k); ctx.rotate(-0.03)
    rrect(ctx, -560, -330, 1120, 660, 20); setc(ctx, "#f8f1e3"); ctx.fill_preserve(); ctx.set_line_width(8); setc(ctx, "#7f4f24"); ctx.stroke()
    for i in range(9):
        line(ctx, -500, -230 + i*62, 500, -230 + i*62, 2, "#a5d8ff")
    line(ctx, -440, -330, -440, 330, 3, "#ffa8a8")
    lines_ = ["Day 1.", "I found Tommy.", "He's bitten.", "He's still Tommy.", "I'm not giving up on him."]
    n = int(clamp(t/d*1.2)*len(lines_) + 0.999)
    for i, l in enumerate(lines_[:n]):
        text(ctx, l, -410, -180 + i*62*1.6, 58, "#1a1a1a", align="left", fam="Inter ExtraBold")
    ctx.restore()

CARDS.update(dict(title3=c_title3, wash=c_wash, doctor3=c_doctor3, voice=c_voice, honey_wound=c_honey_wound,
                  chills=c_chills, breaths=c_breaths, question3=c_question3, sub3=c_sub3, diary_page=c_diary_page))


def c_light(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "DARK → LIGHT IS FAST", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.1, 0.8)
    eye_icon(ctx, -330, 0, 1.9, lerp(0.85, 0.3, fr))
    timer_ring(ctx, 330, -20, 170, fr, f"{fr*5:.0f}", "#f08c00")
    text(ctx, "≈ 5 min to adjust to light", 330, 230, 40, "#495057", fam="Inter ExtraBold")
    text(ctx, "dark adjusting: 20–30 min", 0, -230, 40, "#5f3dc4", fam="Inter ExtraBold")
    ctx.restore()

def c_muffle(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "SOFT = QUIET", 1300, 620)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    keys(ctx, -330, 0, 2.2, t)
    for i in range(3):
        rr = 60 + ((t*120 + i*70) % 210)
        ctx.arc(-330, 0, rr, -0.8, 0.8); ctx.set_line_width(8); setc(ctx, "#e03131", 1-(rr-60)/210); ctx.stroke()
    rrect(ctx, 150, -110, 320, 200, 60); setc(ctx, "#74c0fc"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    text(ctx, "sock", 310, 10, 60, "#ffffff", "#1a1a1a", 6)
    text(ctx, "fabric soaks up sound waves", 0, 240, 44, "#2b8a3e")
    ctx.restore()

def c_title3b(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.05)
    paint_bg(ctx, "dock")
    ctx.restore()
    setc(ctx, "#05070d", 0.7); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 3", 0, 0, 220, "#ffe066", "#1a1a1a", 18)
    text(ctx, "THE ESCAPE", 0, 120, 96, "#ffffff", "#1a1a1a", 12)
    rrect(ctx, -360, 170, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 220, 44, "#ffffff")
    ctx.restore()

def c_choice(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(k, k)
    text(ctx, "WHERE SHOULD THEY GO?", 0, -170, 84, "#ffffff", "#1a1a1a", 10)
    for i, (lab, sub, col) in enumerate((("THE LAB", "find batch zero", "#2b8a3e"), ("THE STADIUM", "evacuation", "#1c7ed6"))):
        x = -360 + i*720
        rrect(ctx, x-310, -80, 620, 230, 40); setc(ctx, col); ctx.fill_preserve()
        ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, lab, x, 30, 80, "#ffffff", "#1a1a1a", 8)
        text(ctx, sub, x, 110, 40, "#ffffff", fam="Inter ExtraBold")
    text(ctx, "TELL ME IN THE COMMENTS", 0, 270, 56, "#ffe066", "#1a1a1a", 8)
    ctx.restore()

def keys(ctx, x, y, s, t=0.0):
    ctx.arc(x, y, 26*s, 0, 2*math.pi); ctx.set_line_width(6*s); setc(ctx, "#ced4da"); ctx.stroke()
    for i, a in enumerate((0.6, 1.3, 2.0)):
        a += 0.1*math.sin(t*8+i)
        kx = x + math.cos(a)*26*s; ky = y + math.sin(a)*26*s
        ex = kx + math.cos(a)*50*s; ey = ky + math.sin(a)*50*s
        line(ctx, kx, ky, ex, ey, 9*s, "#ffd43b")
        ctx.arc(ex, ey, 10*s, 0, 2*math.pi); setc(ctx, "#ffd43b"); ctx.fill()

CARDS.update(dict(light=c_light, muffle=c_muffle, title3b=c_title3b, choice=c_choice))


def bg_gas(ctx):
    sky(ctx, "#ffc078", "#ffe8cc")
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#495057"); ctx.fill()
    for lx in range(0, W, 200):
        line(ctx, lx, FLOOR+110, lx+100, FLOOR+110, 8, "#f8f9fa")
    # canopy
    rrect(ctx, 200, 200, 1100, 90, 10); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    text(ctx, "GAS", 750, 266, 60, "#ffffff")
    for px in (350, 1150):
        ctx.rectangle(px-20, 290, 40, FLOOR-290); setc(ctx, "#adb5bd"); ctx.fill()
    for px in (600, 900):
        rrect(ctx, px-50, FLOOR-220, 100, 220, 10); setc(ctx, "#f8f9fa"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
        rrect(ctx, px-32, FLOOR-190, 64, 50, 6); setc(ctx, "#212529"); ctx.fill()
        text(ctx, "OFF", px, FLOOR-155, 26, "#ff6b6b")
    # shop
    rrect(ctx, 1380, 330, 480, FLOOR-330, 8); setc(ctx, "#f1f3f5"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#495057"); ctx.stroke()
    rrect(ctx, 1420, 420, 400, 260, 6); setc(ctx, "#74c0fc", 0.6); ctx.fill()
    rrect(ctx, 1560, FLOOR-200, 120, 200, 4); setc(ctx, "#495057"); ctx.fill()
    text(ctx, "SHOP", 1620, 390, 44, "#e03131")

def bg_sunset_lab(ctx):
    bg_lab_ext(ctx)
    setc(ctx, "#e8590c", 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    for (x, y) in ((720, 300), (870, 450)):
        rrect(ctx, x, y, 100, 90, 6); setc(ctx, "#ffe066"); ctx.fill()

def bg_stairwell(ctx):
    ctx.rectangle(0, 0, W, H); setc(ctx, "#ced4da"); ctx.fill()
    for i in range(7):
        y = FLOOR - i*70
        ctx.rectangle(300 + i*170, y, 260, H); setc(ctx, "#868e96"); ctx.fill()
        line(ctx, 300 + i*170, y, 560 + i*170, y, 6, "#495057")
    line(ctx, 280, FLOOR-160, 1500, FLOOR-160-6*70, 8, "#495057")
    rrect(ctx, 1620, 80, 220, 320, 6); setc(ctx, "#5c5f66"); ctx.fill()
    text(ctx, "5", 1730, 60, 60, "#1c7ed6")

engine.BGS.update(dict(gas=bg_gas, sunset_lab=bg_sunset_lab, stairwell=bg_stairwell))

def c_peephole(ctx, t, d, who="mira"):
    ctx.rectangle(0, 0, W, H); setc(ctx, "#000000"); ctx.fill()
    ctx.save(); ctx.arc(W/2, H/2-40, 420, 0, 2*math.pi); ctx.clip()
    ctx.translate(W/2, H/2-40); ctx.scale(1.35, 1.35); ctx.translate(-W/2, -H/2)
    paint_bg(ctx, "lab_corr")
    sh = 4*math.sin(t*20)
    person(ctx, 960 + sh, FLOOR+260, 1.9, who, "scared", "scared", 1, ph=t)
    if t/d > 0.4:
        for i, x in enumerate((420, 1500)):
            person(ctx, lerp(x - (300 if i == 0 else -300), x, P(t, d, 0.4, 1.0)), FLOOR+120, 1.2, "zgranny" if i == 0 else "zombie", "zwalk", "neutral", 1 if i == 0 else -1, ph=t*5)
    ctx.restore()
    rg = cairo.RadialGradient(W/2, H/2-40, 200, W/2, H/2-40, 430)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0, 0, 0, 0.95)
    ctx.arc(W/2, H/2-40, 430, 0, 2*math.pi); ctx.set_source(rg); ctx.fill()

def c_fisheye(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "PEEPHOLE = FISHEYE LENS", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.arc(-330, 0, 170, 0, 2*math.pi); setc(ctx, "#d0ebff"); ctx.fill_preserve(); ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
    for a in range(-60, 61, 20):
        ctx.move_to(-330 + a*2.6, -160); ctx.curve_to(-330 + a*3.6, -60, -330 + a*3.6, 60, -330 + a*2.6, 160)
        ctx.set_line_width(3); setc(ctx, "#1c7ed6"); ctx.stroke()
    text(ctx, "wide angle", -330, 240, 40, "#495057", fam="Inter ExtraBold")
    text(ctx, "see the whole hall", 300, -40, 50, "#1c7ed6")
    text(ctx, "they can't see in", 300, 40, 50, "#2b8a3e")
    ctx.restore()

def c_dewar(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "LIQUID NITROGEN: −196 °C", 1400, 660)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -500, -220, 300, 440, 60); setc(ctx, "#ced4da"); ctx.fill_preserve(); ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, -470, -190, 240, 380, 46); setc(ctx, "#e7f5ff"); ctx.fill()
    for i in range(6):
        tt = (t*0.6 + i/6) % 1
        ctx.arc(-350 + math.sin(i*2)*60, -190 - tt*120, 18 + tt*20, 0, 2*math.pi); setc(ctx, "#ffffff", 0.7*(1-tt)); ctx.fill()
    vial(ctx, -350, 40, 1.4)
    text(ctx, "giant thermos", 250, -120, 54, "#1c7ed6")
    text(ctx, "no electricity needed", 250, -40, 44, "#2b8a3e")
    if t/d > 0.45:
        text(ctx, "cold for weeks", 250, 60, 60, "#c92a2a")
        text(ctx, "even months", 250, 130, 44, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_pumps(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "NO POWER = NO GAS", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -500, -200, 220, 400, 20); setc(ctx, "#f8f9fa"); ctx.fill_preserve(); ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, -460, -160, 140, 100, 10); setc(ctx, "#212529"); ctx.fill()
    text(ctx, "OFF", -390, -95, 44, "#ff6b6b")
    line(ctx, -280, -80, -180, 40, 10, "#1a1a1a")
    text(ctx, "pumps run on electricity", 250, -60, 46, "#1a1a1a")
    text(ctx, "gas is stuck underground", 250, 20, 46, "#c92a2a")
    text(ctx, "in a blackout", 250, 100, 40, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_title4(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.05); paint_bg(ctx, "street_day"); ctx.restore()
    setc(ctx, "#05070d", 0.7); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 4", 0, 0, 220, "#ffe066", "#1a1a1a", 18)
    text(ctx, "24 HOURS", 0, 120, 96, "#ffffff", "#1a1a1a", 12)
    rrect(ctx, -360, 170, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 220, 44, "#ffffff")
    ctx.restore()

def c_question4(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(k, k)
    text(ctx, "WHO IS IN THE LAB?", 0, -170, 90, "#ffffff", "#1a1a1a", 10)
    for i, (lab, col) in enumerate((("VETROVA", "#2b8a3e"), ("SOMETHING ELSE", "#c92a2a"))):
        x = -360 + i*720
        rrect(ctx, x-310, -80, 620, 230, 40); setc(ctx, col); ctx.fill_preserve()
        ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, lab, x, 60, 66, "#ffffff", "#1a1a1a", 8)
    text(ctx, "TELL ME IN THE COMMENTS", 0, 270, 56, "#ffe066", "#1a1a1a", 8)
    ctx.restore()

def c_sub4(ctx, t, d):
    card_bg(ctx, t, d)
    person(ctx, 520, FLOOR+40, 1.2, "niko", "wave", "happy", 1, ph=t*2)
    person(ctx, 300, FLOOR+40, 1.1, "tema", "stand", "sleepy", 1, ph=t*2, hold="bandage")
    person(ctx, 740, FLOOR+40, 1.1, "mira", "stand", "determined", -1, ph=t*2)
    k = back_out(clamp((t-0.3)*2))
    pressed = t/d > 0.65
    subscribe_button(ctx, 1300, 470, k*(0.93 if 0.6 < t/d < 0.68 else 1.0), pressed)
    text(ctx, "DAY 5 — TOMORROW", 1300, 650, 64, "#ffe066", "#1a1a1a", 8)
    text(ctx, "NIKO'S DIARY", 1300, 260, 90, "#ffffff", "#1a1a1a", 10)

CARDS.update(dict(peephole=c_peephole, fisheye=c_fisheye, dewar=c_dewar, pumps=c_pumps, title4=c_title4, question4=c_question4, sub4=c_sub4))


def c_title5(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.05); paint_bg(ctx, "sunset_lab"); ctx.restore()
    setc(ctx, "#05070d", 0.7); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 5", 0, 0, 220, "#ffe066", "#1a1a1a", 18)
    text(ctx, "BATCH ZERO", 0, 120, 96, "#ffffff", "#1a1a1a", 12)
    rrect(ctx, -360, 170, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 220, 44, "#ffffff")
    ctx.restore()

def c_generator(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "GENERATORS: NEVER INDOORS", 1450, 660, col="#fff5f5")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -560, -80, 300, 200, 20); setc(ctx, "#f08c00"); ctx.fill_preserve(); ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    for i in range(6):
        tt = (t*0.5 + i/6) % 1
        ctx.arc(-260 + tt*200, -100 - tt*160, 20 + tt*30, 0, 2*math.pi); setc(ctx, "#868e96", 0.6*(1-tt)); ctx.fill()
    text(ctx, "CO", -150, -170, 70, "#495057")
    text(ctx, "carbon monoxide", 300, -90, 50, "#c92a2a")
    text(ctx, "no color, no smell", 300, -10, 44, "#1a1a1a")
    text(ctx, "can kill in minutes", 300, 70, 44, "#1a1a1a")
    text(ctx, "outside, away from windows", 300, 170, 36, "#2b8a3e", fam="Inter ExtraBold")
    ctx.restore()

def c_n2gas(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE INVISIBLE DANGER", 1450, 660, col="#e7f5ff")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    text(ctx, "1 L liquid", -380, -120, 56, "#1c7ed6")
    text(ctx, "→", -380, 0, 90, "#1a1a1a")
    text(ctx, "≈ 700 L gas", -380, 110, 56, "#c92a2a")
    fr = P(t, d, 0.2, 0.8)
    rrect(ctx, 80, -200, 480, 380, 20); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, 80, 180 - 380*fr, 480, 380*fr, 20); setc(ctx, "#a5d8ff", 0.8); ctx.fill()
    text(ctx, "pushes out oxygen", 320, -230, 40, "#495057", fam="Inter ExtraBold")
    text(ctx, "O₂ ↓".replace("₂", "2"), 320, 0, 90, "#c92a2a" if fr > 0.5 else "#2b8a3e")
    text(ctx, "open the doors!", 0, 270, 48, "#2b8a3e")
    ctx.restore()

def c_thaw(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THAW IT FAST", 1300, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    vial(ctx, -300, 40, 3.0, glow=True)
    fr = P(t, d, 0.1, 0.9)
    timer_ring(ctx, 300, -20, 170, fr, f"{lerp(-196, 37, fr):.0f}°", "#e8590c")
    text(ctx, "body-warm, not boiling", 300, 230, 40, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_question5(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(k, k)
    text(ctx, "HOW DO THEY GET OUT?", 0, -170, 90, "#ffffff", "#1a1a1a", 10)
    for i, (lab, col) in enumerate((("THE ROOF", "#1c7ed6"), ("THE VENTS", "#2b8a3e"))):
        x = -360 + i*720
        rrect(ctx, x-310, -80, 620, 230, 40); setc(ctx, col); ctx.fill_preserve()
        ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, lab, x, 60, 80, "#ffffff", "#1a1a1a", 8)
    text(ctx, "TELL ME IN THE COMMENTS", 0, 270, 56, "#ffe066", "#1a1a1a", 8)
    ctx.restore()

def c_sub5(ctx, t, d):
    card_bg(ctx, t, d)
    person(ctx, 520, FLOOR+40, 1.2, "niko", "wave", "happy", 1, ph=t*2)
    person(ctx, 300, FLOOR+40, 1.1, "tema", "stand", "happy", 1, ph=t*2, hold="bandage")
    person(ctx, 740, FLOOR+40, 1.1, "mira", "stand", "determined", -1, ph=t*2)
    k = back_out(clamp((t-0.3)*2))
    pressed = t/d > 0.65
    subscribe_button(ctx, 1300, 470, k*(0.93 if 0.6 < t/d < 0.68 else 1.0), pressed)
    text(ctx, "DAY 6 — TOMORROW", 1300, 650, 64, "#ffe066", "#1a1a1a", 8)
    text(ctx, "NIKO'S DIARY", 1300, 260, 90, "#ffffff", "#1a1a1a", 10)

CARDS.update(dict(title5=c_title5, generator=c_generator, n2gas=c_n2gas, thaw=c_thaw, question5=c_question5, sub5=c_sub5))


def bg_roof(ctx):
    sky(ctx, "#070b17", "#1c2a4f", H)
    ctx.arc(1600, 180, 70, 0, 2*math.pi); setc(ctx, "#f1f3c4"); ctx.fill()
    rng = random.Random(3)
    for i in range(60):
        ctx.arc(rng.uniform(0, W), rng.uniform(0, 400), rng.uniform(1, 3), 0, 2*math.pi); setc(ctx, "#ffffff", 0.7); ctx.fill()
    x = 0
    while x < W:
        bw = rng.randint(120, 240); bh = rng.randint(80, 260)
        ctx.rectangle(x, 640-bh, bw, bh); setc(ctx, "#0e1320"); ctx.fill()
        x += bw + 10
    ctx.rectangle(0, 640, W, H-640); setc(ctx, "#3b3f45"); ctx.fill()
    for i in range(0, W, 160):
        line(ctx, i, 640, i-120, H, 2, "#2b2d31")
    ctx.rectangle(0, 630, W, 22); setc(ctx, "#5c5f66"); ctx.fill()
    # vent box + door
    rrect(ctx, 240, 420, 260, 220, 10); setc(ctx, "#868e96"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    for yy in range(450, 620, 30):
        line(ctx, 270, yy, 470, yy, 6, "#495057")
    # fire escape top
    line(ctx, 1780, 640, 1780, 380, 10, "#495057"); line(ctx, 1880, 640, 1880, 380, 10, "#495057")
    for yy in range(400, 640, 40):
        line(ctx, 1780, yy, 1880, yy, 6, "#495057")

def bg_vent(ctx):
    ctx.rectangle(0, 0, W, H); setc(ctx, "#343a40"); ctx.fill()
    cx, cy = W/2, H/2
    for i in range(8):
        k = 1 - i*0.11
        w = W*k; h = H*k
        ctx.rectangle(cx-w/2, cy-h/2, w, h); ctx.set_line_width(10*k+2); setc(ctx, "#868e96" if i % 2 else "#adb5bd"); ctx.stroke()
    for (x0, y0) in ((0, 0), (W, 0), (0, H), (W, H)):
        line(ctx, x0, y0, cx + (x0-cx)*0.2, cy + (y0-cy)*0.2, 6, "#adb5bd")
    ctx.rectangle(cx-W*0.12, cy-H*0.12, W*0.24, H*0.24); setc(ctx, "#0b0b0b"); ctx.fill()
    ctx.rectangle(0, H*0.72, W, H*0.28); setc(ctx, "#495057", 0.6); ctx.fill()

engine.BGS.update(dict(roof=bg_roof, vent=bg_vent))

def c_title6(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.05); paint_bg(ctx, "roof"); ctx.restore()
    setc(ctx, "#05070d", 0.6); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 6", 0, 0, 220, "#ffe066", "#1a1a1a", 18)
    text(ctx, "THE ROOF", 0, 120, 96, "#ffffff", "#1a1a1a", 12)
    rrect(ctx, -360, 170, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 220, 44, "#ffffff")
    ctx.restore()

def c_antibody(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "ANTIBODIES", 1450, 660)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    for i in range(4):
        x = -480 + i*120 + 15*math.sin(t*2+i); y = -40 + 60*math.cos(t*1.5+i)
        virus(ctx, x, y, 40, "#94d82d", t)
    fr = P(t, d, 0.2, 0.8)
    for i in range(5):
        a = i*1.25 + t
        x = lerp(200, -420 + (i % 4)*120, fr) + 30*math.cos(a); y = lerp(-150 + i*70, -40, fr)
        line(ctx, x, y+30, x, y-10, 10, "#1c7ed6"); line(ctx, x, y-10, x-24, y-40, 10, "#1c7ed6"); line(ctx, x, y-10, x+24, y-40, 10, "#1c7ed6")
    text(ctx, "Y-shaped hunters", 330, 160, 46, "#1c7ed6")
    text(ctx, "made by survivors", 330, 230, 40, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_plasma(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "SURVIVOR'S BLOOD", 1450, 660, col="#fff5f5")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -520, -200, 200, 360, 30); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, -510, 20, 180, 130, 22); setc(ctx, "#c92a2a"); ctx.fill()
    rrect(ctx, -510, -150, 180, 170, 22); setc(ctx, "#ffd43b"); ctx.fill()
    text(ctx, "plasma", -420, -60, 40, "#1a1a1a")
    text(ctx, "convalescent plasma", 250, -110, 50, "#c92a2a")
    text(ctx, "used against Ebola", 250, -20, 44, "#1a1a1a")
    text(ctx, "and COVID-19", 250, 50, 44, "#1a1a1a")
    text(ctx, "results: mixed, but real", 250, 150, 36, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_ducts(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "MOVIES LIE ABOUT VENTS", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -560, -60, 420, 120, 10); setc(ctx, "#ced4da"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    person(ctx, -350, 40, 0.35, "niko", "crouch", "shock", 1, ph=0)
    line(ctx, -560, -100, -140, 100, 14, "#e03131")
    text(ctx, "most are tiny + flimsy", -350, 170, 38, "#c92a2a", fam="Inter ExtraBold")
    rrect(ctx, 140, -170, 420, 340, 10); setc(ctx, "#adb5bd"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    person(ctx, 350, 150, 0.75, "niko", "crouch", "determined", 1, ph=0)
    text(ctx, "big main shafts: maybe", 350, 230, 38, "#2b8a3e", fam="Inter ExtraBold")
    ctx.restore()

def c_question6(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(k, k)
    text(ctx, "WHAT'S THE PASSWORD?", 0, -170, 90, "#ffffff", "#1a1a1a", 10)
    rrect(ctx, -520, -80, 1040, 230, 40); setc(ctx, "#0b0f1a"); ctx.fill_preserve(); ctx.set_line_width(8); setc(ctx, "#a9e34b"); ctx.stroke()
    text(ctx, "_ _ _ _ _ _ _", 0, 70, 100, "#a9e34b")
    text(ctx, "TELL ME YOUR GUESS IN THE COMMENTS", 0, 270, 48, "#ffe066", "#1a1a1a", 8)
    ctx.restore()

def c_sub6(ctx, t, d):
    card_bg(ctx, t, d)
    person(ctx, 520, FLOOR+40, 1.2, "niko", "wave", "happy", 1, ph=t*2)
    person(ctx, 300, FLOOR+40, 1.1, "tema", "stand", "happy", 1, ph=t*2, hold="bandage")
    person(ctx, 740, FLOOR+40, 1.1, "mira", "stand", "determined", -1, ph=t*2)
    k = back_out(clamp((t-0.3)*2))
    pressed = t/d > 0.65
    subscribe_button(ctx, 1300, 470, k*(0.93 if 0.6 < t/d < 0.68 else 1.0), pressed)
    text(ctx, "NIKO'S DIARY", 1300, 260, 90, "#ffffff", "#1a1a1a", 10)
    text(ctx, "🔔".replace("🔔", "TURN ON NOTIFICATIONS"), 1300, 650, 54, "#ffe066", "#1a1a1a", 8)

def c_morse(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "SOS IN MORSE CODE", 1400, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    seq = [(0,1),(0,1),(0,1),(1,1),(1,1),(1,1),(0,1),(0,1),(0,1)]
    x = -560
    n = int(clamp(t/d*1.3)*9 + 0.999)
    for i, (long_, _) in enumerate(seq[:n]):
        w = 120 if long_ else 40
        rrect(ctx, x, -80, w, 40, 20); setc(ctx, "#e03131"); ctx.fill()
        x += w + (60 if i in (2, 5) else 25)
    text(ctx, "S", -470, 60, 80, "#1a1a1a"); text(ctx, "O", -120, 60, 80, "#1a1a1a"); text(ctx, "S", 250, 60, 80, "#1a1a1a")
    text(ctx, "short-short-short, long-long-long, short-short-short", 0, 200, 34, "#495057", fam="Inter ExtraBold")
    ctx.restore()

CARDS.update(dict(morse=c_morse, title6=c_title6, antibody=c_antibody, plasma=c_plasma, ducts=c_ducts, question6=c_question6, sub6=c_sub6))

# ------------------------------------------------------------ phone chat overlay
def chat(ctx, t, d, msgs, title="Tommy"):
    k = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2-40); ctx.scale(k, k)
    pw, ph = 620, 860
    rrect(ctx, -pw/2-16, -ph/2-16, pw+32, ph+32, 60); setc(ctx, "#111111"); ctx.fill()
    rrect(ctx, -pw/2, -ph/2, pw, ph, 46); setc(ctx, "#0b0f1a"); ctx.fill()
    rrect(ctx, -pw/2, -ph/2, pw, 110, 46); setc(ctx, "#1a2235"); ctx.fill()
    ctx.arc(-pw/2+70, -ph/2+58, 30, 0, 2*math.pi); setc(ctx, "#1c7ed6" if title == "Tommy" else "#e03131"); ctx.fill()
    text(ctx, title, -pw/2+120, -ph/2+70, 38, "#ffffff", align="left")
    y = -ph/2 + 170
    n = len(msgs)
    for i, (side, txt) in enumerate(msgs):
        appear = 0.05 + i*(0.8/max(n, 1))
        if t/d < appear:
            break
        font(ctx, 30, "Inter ExtraBold")
        # wrap
        words = txt.split(); lines_ = [""]
        for w in words:
            if text_w(ctx, (lines_[-1] + " " + w).strip()) > 400:
                lines_.append(w)
            else:
                lines_[-1] = (lines_[-1] + " " + w).strip()
        bw = max(text_w(ctx, l) for l in lines_) + 40
        bh = 44*len(lines_) + 24
        x = -pw/2 + 30 if side == "L" else pw/2 - 30 - bw
        kk = back_out(clamp((t/d - appear)*8))
        ctx.save(); ctx.translate(x + bw/2, y + bh/2); ctx.scale(kk, kk); ctx.translate(-(x + bw/2), -(y + bh/2))
        rrect(ctx, x, y, bw, bh, 22); setc(ctx, "#2b3550" if side == "L" else "#a9e34b"); ctx.fill()
        for li, l in enumerate(lines_):
            text(ctx, l, x+20, y+46+li*44, 30, "#ffffff" if side == "L" else "#0b0f1a", align="left", fam="Inter ExtraBold")
        ctx.restore()
        y += bh + 22
    ctx.restore()

def tv(ctx, t, ticker=False, zoom_t=0.0):
    x, y, w, h = TV
    rrect(ctx, x-16, y-16, w+32, h+32, 14); setc(ctx, "#212529"); ctx.fill()
    rrect(ctx, x, y, w, h, 6); setc(ctx, "#1864ab"); ctx.fill()
    # news studio
    rrect(ctx, x, y+h-60, w, 60, 0); setc(ctx, "#c92a2a"); ctx.fill()
    rrect(ctx, x+20, y+20, 170, 46, 6); setc(ctx, "#c92a2a"); ctx.fill()
    text(ctx, "NEWS", x+105, y+54, 30, "#ffffff")
    person(ctx, x+w/2, y+h-60, 0.55, "woman", "stand", "worried", 1, ph=t*2)
    ctx.save(); rrect(ctx, x, y+h-60, w, 60, 0); ctx.clip()
    msg = "UNKNOWN DISEASE OUTBREAK • STAY INDOORS • "
    font(ctx, 34)
    tw = text_w(ctx, msg)
    off = (t*180) % tw
    for i in range(3):
        text(ctx, msg, x + w - off + (i-1)*tw, y+h-18, 34, "#ffffff", align="left")
    ctx.restore()
    # mute icon
    rrect(ctx, x+w-80, y+20, 60, 46, 8); setc(ctx, "#000000", 0.5); ctx.fill()
    line(ctx, x+w-70, y+32, x+w-30, y+56, 5, "#ff6b6b"); line(ctx, x+w-70, y+56, x+w-30, y+32, 5, "#ff6b6b")


# ------------------------------------------------------------ generic spec scene
def run(ctx, t, d, sp):
    if "card" in sp:
        CARDS[sp["card"]](ctx, t, d)
        for fx in sp.get("fx", []):
            do_fx(ctx, t, d, fx)
        return
    bg = sp.get("bg", "lab")
    z = sp.get("cam", (1.0, 1.06, W/2, H/2))
    shake = sp.get("shake", 0)
    ctx.save(); cam(ctx, t, d, *z, shake=shake)
    paint_bg(ctx, bg)
    for fx in sp.get("pre", []):
        do_fx(ctx, t, d, fx)
    for a in sp.get("a", []):
        a = list(a) + [None]*(8-len(a))
        kind, x, pose, face, f, s, hold, y = a
        if isinstance(x, tuple):
            x = lerp(x[0], x[1], P(t, d, *(x[2:] if len(x) > 2 else ())))
        pose = pose or "stand"
        ph = t*6 if pose in ("walk", "run", "carry", "tiptoe") else (t*5 if pose == "zwalk" else t*2)
        rot = 0.0
        if pose == "lie":
            pose = "stand"; rot = -1.45
        person(ctx, x, y or FLOOR, s or 1.0, kind, pose, face or "neutral", f or 1, ph=ph, hold=hold, rot=rot)
    for fx in sp.get("post", []):
        do_fx(ctx, t, d, fx)
    if sp.get("amt"):
        darkness(ctx, sp["amt"], sp.get("ex"))
    if sp.get("alarm"):
        a_ = 0.22*(0.5+0.5*math.sin(t*7))
        setc(ctx, "#e03131", a_); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
    ctx.restore()
    if sp.get("vig"):
        vignette(ctx, sp["vig"])
    if sp.get("clock"):
        clock_badge(ctx, sp["clock"], t)
    if sp.get("cd"):
        rrect(ctx, 60, 140, 380, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, "TOMMY: " + sp["cd"], 250, 197, 44, "#ff6b6b")
    if sp.get("chat"):
        chat(ctx, t, d, sp["chat"], sp.get("chat_title", "Tommy"))
    for fx in sp.get("fx", []):
        do_fx(ctx, t, d, fx)

def do_fx(ctx, t, d, fx):
    kind = fx[0]
    if kind == "t":        # comic text: ("t", text, x, y, size, delay_frac, col)
        _, s, x, y, size = fx[:5]
        dl = fx[5] if len(fx) > 5 else 0
        col = fx[6] if len(fx) > 6 else "#ffe066"
        sfx_text(ctx, s, x, y, size, t - dl*d, col)
    elif kind == "tag":    # ("tag", name, sub, x, y)
        name_tag(ctx, t - 0.3, fx[1], fx[2], fx[3], fx[4])
    elif kind == "rat":    # ("rat", x or (x0,x1), y, s, f, evil)
        _, x, y, s, f = fx[:5]
        evil = fx[5] if len(fx) > 5 else False
        if isinstance(x, tuple):
            x = lerp(x[0], x[1], P(t, d, *(x[2:] if len(x) > 2 else ())))
        rat(ctx, x, y, s, f, t*3 if isinstance(fx[1], tuple) else 0, evil)
    elif kind == "rats":   # rats in cages; ("rats", which_missing_index or -1, evil_idx)
        miss = fx[1]; ev = fx[2] if len(fx) > 2 else -1
        for i, (x, y) in enumerate(LAB_CAGES):
            if i == miss:
                continue
            rat(ctx, x+110 + (8*math.sin(t*9+i) if i == ev else 0), y+130, 0.9, 1 if i % 2 else -1, t if i != ev else t*4, i == ev)
    elif kind == "cage_open":
        x, y = LAB_CAGES[fx[1]]
        cage(ctx, x, y, open_=1.0)
    elif kind == "vials":  # rack of vials on bench at x
        x = fx[1]; y = fx[2] if len(fx) > 2 else FLOOR-262
        rrect(ctx, x-120, y-10, 240, 20, 4); setc(ctx, "#495057"); ctx.fill()
        for i in range(5):
            vial(ctx, x-96 + i*48, y-34, 0.8, glow=(i == 2))
    elif kind == "steam":
        x, y = fx[1], fx[2]
        for i in range(8):
            tt = (t*0.5 + i/8) % 1
            ctx.arc(x + math.sin(i*3+t)*60, y - tt*260, 30 + tt*40, 0, 2*math.pi); setc(ctx, "#ffffff", 0.5*(1-tt)); ctx.fill()
    elif kind == "lights_off":   # flicker then dark, fx[1] = frac when off, fx[2] frac when on again (or None)
        off, on = fx[1], fx[2]
        p = t/d
        if off <= p and (on is None or p < on):
            setc(ctx, "#000000", 0.78); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
        elif off - 0.08 < p < off and int(t*20) % 2:
            setc(ctx, "#000000", 0.5); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
    elif kind == "freezer_temp":
        x, y, w, h = LAB_FREEZER
        val = fx[1]
        if isinstance(val, tuple):
            val = int(lerp(val[0], val[1], P(t, d)))
        rrect(ctx, x+30, y+30, 140, 60, 8); setc(ctx, "#212529"); ctx.fill()
        text(ctx, f"{val}°", x+100, y+76, 40, "#ff6b6b" if val > -60 else "#69db7c")
    elif kind == "freezer_open":
        x, y, w, h = LAB_FREEZER
        rrect(ctx, x+10, y+10, w-20, h-20, 8); setc(ctx, "#d0ebff"); ctx.fill()
        for r in range(4):
            for c in range(4):
                vial(ctx, x+60 + c*60, y+110 + r*140, 0.6, glow=False)
    elif kind == "boxed":     # out-of-order sign on hood
        rrect(ctx, 760, 300, 280, 80, 10); setc(ctx, "#f08c00"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, "UNDER REPAIR", 900, 355, 44, "#1a1a1a")
    elif kind == "bite":      # red flash + text
        dl = fx[1]
        a = clamp(1 - abs(t/d - dl)*6)
        setc(ctx, "#e03131", 0.35*a); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
    elif kind == "van":       # ("van", x or tuple, y, s, f)
        _, x, y, s, f = fx[:5]
        if isinstance(x, tuple):
            x = lerp(x[0], x[1], P(t, d, *(x[2:] if len(x) > 2 else ())))
        van(ctx, x, y, s, f, t)
    elif kind == "car":
        _, x, y, s, f = fx[:5]
        col = fx[5] if len(fx) > 5 else "#1c7ed6"
        if isinstance(x, tuple):
            x = lerp(x[0], x[1], P(t, d, *(x[2:] if len(x) > 2 else ())))
        car(ctx, x, y, s, f, col)
    elif kind == "ambulance":
        x = fx[1]
        van(ctx, x, FLOOR+60, 1.0, 1, 0, "AMBULANCE", "#ffffff")
        if int(t*4) % 2:
            ctx.arc(x-40, FLOOR-130, 16, 0, 2*math.pi); setc(ctx, "#4dabf7"); ctx.fill()
    elif kind == "shutter":   # store_out shutters, fx[1] = (p0,p1)
        x, y, w, h = STORE_GATE
        p = lerp(fx[1][0], fx[1][1], P(t, d, 0.05, 0.6))
        ctx.rectangle(x, y, w, h*p); setc(ctx, "#868e96"); ctx.fill()
        for yy in range(int(y), int(y+h*p), 30):
            line(ctx, x, yy, x+w, yy, 3, "#495057")
    elif kind == "kids_feet":   # red sneakers seen under shutter gap
        x, y, w, h = STORE_GATE
        for fx_ in (920, 980):
            ctx.save(); ctx.translate(fx_, FLOOR-8); ctx.scale(1, 0.5)
            ctx.arc(0, 0, 22, 0, 2*math.pi); ctx.restore(); setc(ctx, "#e03131"); ctx.fill()
    elif kind == "storage_door":
        door(ctx, 1260, FLOOR)
        hx, hy = 1290, FLOOR-460*0.47
        for i in range(3):
            ang = (i-1)*0.15 + 0.15*math.sin(t*20)*fx[1]
            x2 = hx + 30 + math.sin(ang)*90 + i*22; y2 = hy + math.cos(ang)*100
            line(ctx, hx+20, hy, x2, y2, 3, "#e9ecef")
            tin(ctx, x2, y2+40, 0.55, ["#c92a2a", "#2f9e44", "#f08c00"][i])
    elif kind == "msg":       # little phone notification
        dl = fx[2] if len(fx) > 2 else 0
        k = back_out(clamp((t - dl*d)*3))
        if k > 0:
            ctx.save(); ctx.translate(fx[3] if len(fx) > 3 else 1500, fx[4] if len(fx) > 4 else 180); ctx.scale(k, k)
            rrect(ctx, -300, -60, 600, 120, 26); setc(ctx, "#0b0f1a", 0.92); ctx.fill_preserve()
            ctx.set_line_width(4); setc(ctx, "#a9e34b"); ctx.stroke()
            text(ctx, fx[1], 0, 14, 34, "#ffffff", fam="Inter ExtraBold")
            ctx.restore()
    elif kind == "mirror_eyes":
        for dx in (-70, 70):
            ctx.arc(960+dx, 390, 50, 0, 2*math.pi); setc(ctx, "#ffc9c9"); ctx.fill_preserve()
            ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
            ctx.arc(960+dx, 390, lerp(14, 32, P(t, d)), 0, 2*math.pi); setc(ctx, "#111111"); ctx.fill()
            for v in range(4):
                a = v*1.6
                line(ctx, 960+dx+math.cos(a)*48, 390+math.sin(a)*48, 960+dx+math.cos(a)*30, 390+math.sin(a)*30, 3, "#e03131")
    elif kind == "heartbeat":
        b = 1 + 0.15*max(0, math.sin(t*2*math.pi*1.4))**8
        heart(ctx, fx[1], fx[2], 1.4*b)
    elif kind == "keys":     # ("keys", x, y, s)
        keys(ctx, fx[1], fx[2], fx[3], t)
    elif kind == "zhand":    # zombie hand through door gap in doorclose bg, fx[1]=progress tuple
        p = lerp(fx[1][0], fx[1][1], P(t, d, 0.0, 0.5))
        x0 = 1360; y0 = 520
        ctx.save(); ctx.translate(x0 - 260*p, y0)
        rrect(ctx, 0, -40, 300, 80, 30); setc(ctx, "#9bb48a"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
        for i in range(4):
            rrect(ctx, -70, -38 + i*20, 90, 18, 9); setc(ctx, "#9bb48a"); ctx.fill_preserve(); ctx.set_line_width(4); setc(ctx, "#1a1a1a"); ctx.stroke()
        ctx.restore()
        ctx.rectangle(1360, 0, 30, H); setc(ctx, "#000000", 0.6); ctx.fill()
    elif kind == "throw":    # flying can arc: ("throw", x0, x1, y)
        p = P(t, d, 0.1, 0.6)
        x = lerp(fx[1], fx[2], p); y = fx[3] - math.sin(p*math.pi)*300
        tin(ctx, x, y, 0.6)
    elif kind == "sunrise":
        a = fx[1]
        setc(ctx, "#ff922b", a); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
    elif kind == "smoke":
        for i in range(6):
            tt = (t*0.15 + i/6) % 1
            ctx.arc(300 + i*280, 600 - tt*500, 60 + tt*80, 0, 2*math.pi); setc(ctx, "#495057", 0.5*(1-tt)); ctx.fill()
    elif kind == "veins":    # dark veins on forearm close-up card-less: draw lines near point
        x, y = fx[1], fx[2]
        for i in range(5):
            a = -0.6 + i*0.3
            line(ctx, x, y, x + math.cos(a)*120, y + math.sin(a)*60, 5, "#5f3dc4")
    elif kind == "fog":
        a = lerp(fx[1], fx[2], P(t, d))
        for i in range(10):
            x = (i*230 + t*40) % (W+400) - 200
            ctx.arc(x, FLOOR - 60 + math.sin(i)*40, 220, 0, 2*math.pi); setc(ctx, "#e7f5ff", a); ctx.fill()
    elif kind == "dewar":
        x, y = fx[1], fx[2]
        rrect(ctx, x-90, y-260, 180, 260, 40); setc(ctx, "#ced4da"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
        rrect(ctx, x-60, y-290, 120, 40, 12); setc(ctx, "#868e96"); ctx.fill_preserve(); ctx.stroke()
        text(ctx, "LN2", x, y-120, 44, "#1c7ed6")
    elif kind == "vialfx":
        vial(ctx, fx[1], fx[2], fx[3])
    elif kind == "drive":
        x, y = fx[1], fx[2]
        rrect(ctx, x-70, y-45, 140, 90, 12); setc(ctx, "#343a40"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
        ctx.arc(x+40, y+20, 8, 0, 2*math.pi); setc(ctx, "#40c057" if int(t*3) % 2 else "#2b8a3e"); ctx.fill()
        text(ctx, "DATA", x-10, y+10, 30, "#ffffff")
    elif kind == "carflash":
        if int(t*4) % 2:
            setc(ctx, "#ffd43b", 0.25); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
    elif kind == "horde":   # many zombie heads below roof edge
        rng = random.Random(9)
        for i in range(fx[1]):
            x = rng.uniform(0, W); y = rng.uniform(700, H+40)
            ctx.arc(x + 6*math.sin(t*3+i), y, 26, 0, 2*math.pi); setc(ctx, "#9bb48a"); ctx.fill_preserve(); ctx.set_line_width(3); setc(ctx, "#1a1a1a"); ctx.stroke()
            ctx.arc(x-8 + 6*math.sin(t*3+i), y-4, 4, 0, 2*math.pi); setc(ctx, "#1a1a1a"); ctx.fill()
            ctx.arc(x+8 + 6*math.sin(t*3+i), y-4, 4, 0, 2*math.pi); ctx.fill()
    elif kind == "sepia":
        setc(ctx, "#c08a3e", 0.35); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
    elif kind == "hamster":
        x, y = fx[1], fx[2]
        ctx.save(); ctx.translate(x + math.sin(t*3)*20, y); ctx.scale(1.0, 0.75)
        ctx.arc(0, 0, 60, 0, 2*math.pi); ctx.restore(); setc(ctx, "#e8a050"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
        ctx.arc(x + math.sin(t*3)*20 + 40, y - 10, 7, 0, 2*math.pi); setc(ctx, "#111111"); ctx.fill()
        ctx.arc(x + math.sin(t*3)*20 + 20, y - 40, 14, 0, 2*math.pi); setc(ctx, "#f3a5b5"); ctx.fill()
    elif kind == "label":   # ("label", text, x, y, size, col)
        text(ctx, fx[1], fx[2], fx[3], fx[4], fx[5] if len(fx) > 5 else "#ffffff", "#1a1a1a", 8)
    elif kind == "eyes_glow":   # tommy's eyes reveal: two eyes on black
        setc(ctx, "#000000", 0.85); ctx.rectangle(-300, -300, W+600, H+600); ctx.fill()
        k_ = P(t, d, 0.2, 0.9)
        for dx in (-130, 130):
            ctx.save(); ctx.translate(W/2+dx, H/2-40); ctx.scale(1, max(0.05, k_))
            ctx.arc(0, 0, 90, 0, 2*math.pi); ctx.restore(); setc(ctx, "#f1f3c4"); ctx.fill()
    elif kind == "tv":
        tv(ctx, t)
    elif kind == "dots":      # infection spread dots on city
        n = int(lerp(1, fx[1], P(t, d)))
        rng = random.Random(5)
        for i in range(n):
            ctx.arc(rng.uniform(100, W-100), rng.uniform(300, FLOOR-40), 12, 0, 2*math.pi); setc(ctx, "#e03131", 0.9); ctx.fill()
