import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra12 import pine, snowground, snow

def hovercraft(ctx, x, y, s=1.0, f=1, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s)
    ctx.move_to(-360, -40); ctx.curve_to(-380, 40, 380, 40, 360, -40); ctx.close_path(); fs(ctx, "#343a40", 7)   # skirt
    rrect(ctx, -330, -170, 560, 140, 30); fs(ctx, "#ffd43b", 7)                     # hull
    rrect(ctx, -250, -260, 260, 100, 22); fs(ctx, "#ffd43b", 7)                     # cabin
    rrect(ctx, -225, -240, 210, 60, 12); fs(ctx, "#a5d8ff", 4)
    ctx.arc(300, -190, 110, 0, 2*math.pi); fs(ctx, "#495057", 7)                    # fan duct
    a = t*30
    for k in range(3):
        b = a + k*2*math.pi/3; line(ctx, 300, -190, 300 + math.cos(b)*90, -190 + math.sin(b)*90, 12, "#ced4da")
    ctx.save(); ctx.translate(-60, -95); ctx.scale(f, 1); text(ctx, "GENVITA", 0, 14, 40, "#2f9e44", fam="Inter ExtraBold"); ctx.restore()
    ctx.restore()

def iced_heli(ctx, x, y, s=1.0, ice=1.0, spin=0.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.55); ctx.arc(0, 0, 160, 0, 2*math.pi); ctx.restore(); fs(ctx, "#f8f9fa", 7)
    ctx.save(); ctx.scale(1, 0.55); ctx.arc(-50, -30, 70, 0, 2*math.pi); ctx.restore(); fs(ctx, "#a5d8ff", 5)
    line(ctx, 140, 0, 440, -30, 30, "#f8f9fa"); line(ctx, 430, -90, 455, 30, 12, "#dee2e6")
    line(ctx, -100, 110, 160, 110, 10, "#495057"); line(ctx, -60, 80, -60, 110, 8, "#495057"); line(ctx, 110, 80, 110, 110, 8, "#495057")
    text(ctx, "GENVITA", 20, 40, 40, "#2f9e44", fam="Inter ExtraBold")
    a = t*spin
    L = 380
    line(ctx, -L*math.cos(a), -105, L*math.cos(a), -105, 12, "#495057"); line(ctx, 0, -88, 0, -105, 10, "#495057")
    if ice > 0:
        rng = random.Random(5)
        for i in range(int(40*ice)):
            px = rng.uniform(-L, L)*abs(math.cos(a)) if spin else rng.uniform(-L, L)
            line(ctx, px, -112, px + rng.uniform(-6, 6), -112 + rng.uniform(18, 40), 5, "#d0ebff")
        for i in range(int(18*ice)):
            px = rng.uniform(-150, 150); py = rng.uniform(-80, 0)
            ctx.arc(px, py, rng.uniform(6, 14), 0, 2*math.pi); setc(ctx, "#e7f5ff", 0.9); ctx.fill()
    ctx.restore()

# ---------------- backgrounds
def bg_genroom(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#495057"); ctx.fill()
    for x in range(-400, W + 400, 160): line(ctx, x, -400, x, 860, 4, "#3d4349")
    rrect(ctx, 760, 480, 520, 380, 20); fs(ctx, "#fab005", 8)                       # generator
    rrect(ctx, 810, 530, 200, 140, 12); fs(ctx, "#343a40", 5)
    for i in range(5): line(ctx, 1060, 540 + i*28, 1240, 540 + i*28, 6, "#e8590c")
    line(ctx, 1200, 480, 1200, 200, 30, "#868e96"); line(ctx, 1200, 200, 1700, 200, 30, "#868e96")   # exhaust pipe
    rrect(ctx, 1640, 140, 160, 130, 10); fs(ctx, "#ced4da", 6); text(ctx, "VENT", 1720, 290, 34, "#ffffff", OUT, 4)
    rrect(ctx, 200, 300, 220, 120, 12); fs(ctx, "#ffe066", 5); text(ctx, "BASEMENT", 310, 375, 34, OUT, fam="Inter ExtraBold")
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#343a40", 5)

def bg_centlab(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#e7f5ff"); ctx.fill()
    for x in range(-400, W + 400, 140): line(ctx, x, -400, x, 860, 3, "#d0ebff")
    rrect(ctx, -100, 600, W+200, 60, 8); fs(ctx, "#ced4da", 5)                    # counter
    rrect(ctx, 820, 430, 300, 170, 30); fs(ctx, "#f8f9fa", 7)                      # centrifuge
    ctx.save(); ctx.translate(970, 430); ctx.scale(1, 0.3); ctx.arc(0, 0, 130, 0, 2*math.pi); ctx.restore(); fs(ctx, "#adb5bd", 5)
    rrect(ctx, 880, 520, 180, 50, 10); fs(ctx, "#0b0f1a", 4)
    for i, c in enumerate(("#ff8787", "#ffd43b", "#ff8787", "#ffd43b")):
        rrect(ctx, 260 + i*70, 470, 34, 130, 14); fs(ctx, "#ffffff", 4)
        ctx.rectangle(264 + i*70, 540, 26, 56); setc(ctx, c); ctx.fill()
    rrect(ctx, 1350, 200, 420, 280, 14); fs(ctx, "#0b0f1a", 7)                     # monitor with map
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#ced4da", 5)

def bg_coldlab(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#c5f6fa"); ctx.fill()
    for y in range(-200, 860, 120): line(ctx, -400, y, W+400, y, 4, "#99e9f2")
    for x in (300, 700, 1300, 1700):
        rrect(ctx, x - 120, 260, 240, 600, 10); fs(ctx, "#e3fafc", 6)
        for y in range(320, 840, 110): line(ctx, x - 100, y, x + 100, y, 5, "#99e9f2")
    rrect(ctx, 820, 120, 280, 80, 12); fs(ctx, "#1098ad", 5); text(ctx, "-20°C", 960, 175, 46, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#99e9f2", 5)

def bg_hoverdock(ctx):
    sky(ctx, "#364fc7", "#ffc078", 600)
    ctx.move_to(-400, 600); ctx.line_to(300, 470); ctx.line_to(800, 600); ctx.close_path(); setc(ctx, "#2b2a33"); ctx.fill()
    ctx.rectangle(-400, 600, W+800, 900); setc(ctx, "#d0ebff"); ctx.fill()
    rng = random.Random(9)
    for i in range(25):
        x = rng.uniform(-200, W+200); y = rng.uniform(640, 1080)
        line(ctx, x, y, x + rng.uniform(60, 200), y + rng.uniform(-8, 8), 3, "#a5d8ff")
    rrect(ctx, -200, 640, 900, 60, 6); fs(ctx, "#a47148", 5)                        # dock
    for x in range(-150, 700, 140): line(ctx, x, 700, x, 900, 14, "#8a5a36")

def bg_fogice(ctx):
    sky(ctx, "#adb5bd", "#e9ecef", 600)
    ctx.rectangle(-400, 600, W+800, 900); setc(ctx, "#dee2e6"); ctx.fill()
    ctx.save(); ctx.translate(900, 960); ctx.scale(1, 0.2); ctx.arc(0, 0, 700, 0, 2*math.pi); ctx.restore(); setc(ctx, "#364fc7", 0.85); ctx.fill()   # open water lead
    for i in range(6):
        ctx.rectangle(-400, 300 + i*90, W+800, 70); setc(ctx, "#ffffff", 0.18); ctx.fill()

def bg_wxstation(ctx):
    sky(ctx, "#868e96", "#dee2e6", 640)
    ctx.rectangle(-400, 640, W+800, 900); setc(ctx, "#f1f3f5"); ctx.fill()
    rrect(ctx, 1150, 340, 600, 330, 10); fs(ctx, "#ced4da", 7)                     # station building
    ctx.arc(1600, 330, 110, math.pi, 2*math.pi); fs(ctx, "#ffffff", 7)             # radar dome
    for c in range(3): ctx.rectangle(1200 + c*150, 420, 90, 80); setc(ctx, "#ffe066" if c == 1 else "#495057"); ctx.fill()
    rrect(ctx, 1210, 560, 240, 60, 10); fs(ctx, "#1c7ed6", 5); text(ctx, "WEATHER STN 7", 1330, 600, 28, "#ffffff", fam="Inter ExtraBold")
    line(ctx, 1800, 670, 1800, 200, 8, OUT)                                          # mast
    for i in range(7):
        ctx.rectangle(-400, 260 + i*80, W+800, 60); setc(ctx, "#ffffff", 0.2); ctx.fill()

def bg_wxroom(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#5c677d"); ctx.fill()
    rrect(ctx, 200, 300, 600, 300, 14); fs(ctx, "#343a40", 7)                       # radio desk
    for i in range(6): ctx.arc(260 + i*90, 380, 22, 0, 2*math.pi); fs(ctx, "#adb5bd", 4)
    rrect(ctx, 250, 450, 500, 100, 10); setc(ctx, "#8ce99a", 0.7); ctx.fill()
    rrect(ctx, 1200, 220, 420, 300, 12); fs(ctx, "#a5d8ff", 7)                      # window to fog
    line(ctx, 1410, 220, 1410, 520, 6, OUT)
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#3d4349", 5)

engine.BGS.update(dict(genroom=bg_genroom, centlab=bg_centlab, coldlab=bg_coldlab, hoverdock=bg_hoverdock,
                       fogice=bg_fogice, wxstation=bg_wxstation, wxroom=bg_wxroom))

# ---------------- fx
_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "hover":        # ("hover", x or (x0,x1), y, s, f)
        x = fx[1]
        if isinstance(x, tuple): x = x[0] + (x[1] - x[0])*P(t, d, 0, 1)
        hovercraft(ctx, x, fx[2] + math.sin(t*9)*6, fx[3], fx[4], t)
        for i in range(5):
            ctx.arc(x - fx[4]*(380 + i*60)*fx[3], fx[2] + 10, 20 + i*8, 0, 2*math.pi); setc(ctx, "#ffffff", 0.5 - i*0.08); ctx.fill()
    elif k == "iceheli":    # ("iceheli", x, y, s, ice, spin)
        iced_heli(ctx, fx[1], fx[2], fx[3], fx[4], fx[5], t)
    elif k == "spin":       # ("spin", x, y) centrifuge spinning + rpm
        a = t*40
        for i in range(3):
            b = a + i*2.1; line(ctx, fx[1], fx[2], fx[1] + math.cos(b)*110, fx[2] + math.sin(b)*33, 8, "#868e96")
        rrect(ctx, fx[1] - 90, fx[2] + 90, 180, 50, 10); setc(ctx, "#0b0f1a"); ctx.fill()
        text(ctx, "%d RPM" % int(3000*min(1, t/1.5)), fx[1], fx[2] + 128, 30, "#51cf66", fam="DejaVu Sans Mono Bold")
    elif k == "tracker":    # ("tracker", x, y, w, h, label) map with moving red dot
        x, y, w, h = fx[1], fx[2], fx[3], fx[4]
        rrect(ctx, x, y, w, h, 12); setc(ctx, "#0b0f1a"); ctx.fill()
        for i in range(1, 5): line(ctx, x + i*w/5, y, x + i*w/5, y + h, 2, "#1f3a2a"); line(ctx, x, y + i*h/5, x + w, y + i*h/5, 2, "#1f3a2a")
        fr = P(t, d, 0, 0.8)
        px, py = x + w*0.25, y + h*0.8
        qx, qy = x + w*0.7, y + h*0.25
        ctx.move_to(px, py); ctx.line_to(px + (qx - px)*fr, py + (qy - py)*fr); ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.set_dash([10, 8]); ctx.stroke(); ctx.set_dash([])
        r = 12 + 6*abs(math.sin(t*5))
        ctx.arc(px + (qx - px)*fr, py + (qy - py)*fr, r, 0, 2*math.pi); setc(ctx, "#ff6b6b"); ctx.fill()
        text(ctx, fx[5], x + w/2, y + h - 18, 30, "#51cf66", fam="DejaVu Sans Mono Bold")
    elif k == "co":         # ("co", x, y) CO detector screaming
        rrect(ctx, fx[1] - 110, fx[2] - 70, 220, 140, 20); fs(ctx, "#ffffff", 6)
        on = (t*4) % 1 < 0.5
        ctx.arc(fx[1] - 60, fx[2], 22, 0, 2*math.pi); setc(ctx, "#ff3b3b" if on else "#862e2e"); ctx.fill()
        text(ctx, "CO", fx[1] + 30, fx[2] + 18, 54, "#e03131", fam="Inter ExtraBold")
    elif k == "vials":      # ("vials", x, y, n) glowing yellow cure doses
        for i in range(fx[3]):
            xx = fx[1] + (i - (fx[3] - 1)/2)*90
            rrect(ctx, xx - 22, fx[2] - 110, 44, 150, 16); fs(ctx, "#ffffff", 5)
            ctx.rectangle(xx - 16, fx[2] - 50, 32, 84); setc(ctx, "#ffd43b", 0.75 + 0.25*math.sin(t*4 + i)); ctx.fill()
    elif k == "alarm":      # red flashing light wash
        if (t*3) % 1 < 0.5:
            ctx.rectangle(-500, -500, W+1000, H+1000); setc(ctx, "#ff0000", 0.16); ctx.fill()
    elif k == "fogwash":
        for i in range(5):
            ctx.rectangle(-500, 150 + i*170 + math.sin(t + i)*20, W+1000, 120); setc(ctx, "#ffffff", 0.16); ctx.fill()
    elif k == "clock16":    # ("clock16", text)
        rrect(ctx, 60, 140, 420, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, fx[1], 270, 197, 38, "#ff6b6b")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------- cards
def c_title16(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "centlab"); ctx.restore()
    setc(ctx, "#1e2a33", 0.5); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(kk, kk)
    text(ctx, "DAY 16", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THREE DOSES", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def c_plasmafact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHAT A CENTRIFUGE DOES")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.6)
    rrect(ctx, -520, -230, 160, 440, 60); fs(ctx, "#ffffff", 7)
    top = -200 + 0*fr
    hp = 230*fr                                   # plasma layer grows from top as cells sink
    ctx.rectangle(-500, -200, 120, 380); setc(ctx, "#e03131"); ctx.fill()
    ctx.rectangle(-500, -200, 120, hp); setc(ctx, "#ffd43b"); ctx.fill()
    if fr > 0.9: ctx.rectangle(-500, -200 + hp, 120, 10); setc(ctx, "#f8f9fa"); ctx.fill()
    text(ctx, "spin fast →", -100, -120, 46, OUT, fam="Inter ExtraBold")
    text(ctx, "PLASMA ~55%", 200, -40, 70, "#f08c00", OUT, 5)
    text(ctx, "red cells sink to the bottom", 200, 60, 44, "#c92a2a", fam="Inter ExtraBold")
    if t/d > 0.5: text(ctx, "antibodies travel in the plasma", 200, 160, 42, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_cofact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE INVISIBLE KILLER")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -620, -150, 330, 260, 24); fs(ctx, "#fab005", 7)
    for i in range(4):
        r = 40 + i*45 + (t*60 % 45)
        ctx.arc(-300, -150, r, -1.2, 0.2); ctx.set_line_width(6); setc(ctx, "#868e96", 0.5); ctx.stroke()
    text(ctx, "CO", -455, 10, 90, OUT)
    text(ctx, "no smell, no color", 240, -80, 56, OUT, fam="Inter ExtraBold")
    text(ctx, "generator = OUTSIDE", 240, 20, 56, "#e03131", OUT, 4)
    if t/d > 0.45: text(ctx, "20+ feet from doors, windows, vents", 240, 110, 40, "#2b8a3e", fam="Inter ExtraBold")
    ctx.restore()

def c_icingfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY ICE GROUNDS HELICOPTERS")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.save(); ctx.translate(-330, 0); ctx.scale(1.6, 1.6)
    ctx.move_to(-120, 0); ctx.curve_to(-100, -50, 80, -40, 140, 0); ctx.curve_to(80, 15, -100, 20, -120, 0); fs(ctx, "#ced4da", 4)
    fr = P(t, d, 0.1, 0.6)
    for i in range(int(10*fr)): ctx.arc(-115 + i*6, -8 - (i % 3)*6, 10, 0, 2*math.pi); setc(ctx, "#a5d8ff"); ctx.fill()
    ctx.restore()
    text(ctx, "freezing fog → ice on the blades", 280, -80, 46, OUT, fam="Inter ExtraBold")
    text(ctx, "less lift, more weight", 280, 10, 60, "#e03131", OUT, 4)
    if t/d > 0.45: text(ctx, "most helicopters can't fly into icing", 280, 100, 40, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_question16(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "ONE DOSE FOR BROOKS?", 0, -240, 90, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("GIVE IT", "#a5d8ff"), ("LEAVE HIM", "#ff8787"), ("LOCK HIM UP", "#ffd8a8"))):
        x = -560 + i*560
        rrect(ctx, x - 250, -120, 500, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 50, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title16=c_title16, plasmafact=c_plasmafact, cofact=c_cofact, icingfact=c_icingfact, question16=c_question16))
