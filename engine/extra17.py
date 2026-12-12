import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13, extra14, extra15, extra16
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra16 import iced_heli

def fire(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for i, (c, k) in enumerate((("#e8590c", 1.0), ("#fab005", 0.7), ("#fff3bf", 0.4))):
        w = 70*k; h = 160*k*(1 + 0.12*math.sin(t*9 + i))
        ctx.move_to(-w, 0); ctx.curve_to(-w, -h*0.5, -w*0.2, -h*0.7, 0, -h); ctx.curve_to(w*0.2, -h*0.7, w, -h*0.5, w, 0); ctx.close_path()
        setc(ctx, c); ctx.fill()
    for j in range(3): line(ctx, -80 + j*20, 10, 80 - j*20, -5 + j*8, 14, "#5c3d2e")
    ctx.restore()
    g = cairo.RadialGradient(x, y - 60*s, 10, x, y - 60*s, 420*s)
    g.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.35); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
    ctx.set_source(g); ctx.arc(x, y - 60*s, 420*s, 0, 2*math.pi); ctx.fill()

# ---------------- backgrounds
def bg_cockpit(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#f1f3f5"); ctx.fill()          # white outside
    for i in range(30):
        y = (i*53) % 900
        line(ctx, -400 + (i*197) % (W+800), y, -300 + (i*197) % (W+800), y + 40, 4, "#dee2e6")
    ctx.rectangle(-400, -400, W+800, 120); setc(ctx, "#343a40"); ctx.fill()
    line(ctx, 960, -400, 960, 600, 40, "#343a40")                                         # window frame
    line(ctx, -400, 600, W+400, 560, 50, "#343a40")
    rrect(ctx, -200, 600, W+400, 700, 30); fs(ctx, "#212529", 6)                          # dashboard
    for k, x in enumerate((420, 700, 1220, 1500)):
        ctx.arc(x, 760, 95, 0, 2*math.pi); fs(ctx, "#0b0f1a", 6)
        ctx.arc(x, 760, 80, 0, 2*math.pi); ctx.set_line_width(3); setc(ctx, "#495057"); ctx.stroke()
    for i in range(10): rrect(ctx, 860 + (i % 5)*44, 700 + (i // 5)*44, 30, 30, 6); fs(ctx, "#495057", 3)

def bg_whiteout(ctx):
    sky(ctx, "#ced4da", "#f8f9fa", 900)
    ctx.rectangle(-400, 900, W+800, 600); setc(ctx, "#f8f9fa"); ctx.fill()
    rng = random.Random(4)
    for i in range(80):
        x = rng.uniform(-300, W + 300); y = rng.uniform(-200, H + 200)
        line(ctx, x, y, x + 120, y + 30, 3, "#ffffff")

def bg_nightlake(ctx):
    sky(ctx, "#0b1736", "#2c3e74", 560)
    rng = random.Random(8)
    for i in range(60):
        ctx.arc(rng.uniform(-300, W+300), rng.uniform(-300, 450), rng.uniform(1.5, 3.5), 0, 2*math.pi); setc(ctx, "#ffffff", 0.7); ctx.fill()
    ctx.move_to(1000, 560); ctx.curve_to(1150, 470, 1500, 460, 1700, 520); ctx.line_to(1900, 560); ctx.close_path(); setc(ctx, "#111a33"); ctx.fill()   # island
    rrect(ctx, 1320, 470, 160, 60, 6); setc(ctx, "#1b2547"); ctx.fill()                   # dark lab
    ctx.rectangle(-400, 560, W+800, 900); setc(ctx, "#5c7cba"); ctx.fill()                # ice
    for i in range(30):
        x = rng.uniform(-300, W + 300); y = rng.uniform(600, 1080)
        line(ctx, x, y, x + rng.uniform(80, 240), y + rng.uniform(-6, 6), 3, "#7d96c9")

def bg_fireshore(ctx):
    sky(ctx, "#0b1736", "#253669", 600)
    for x in range(-300, W + 300, 170):
        pine(ctx, x + (x * 37) % 60, 640, 300 + (x * 13) % 120, "#2f4f4a")
    ctx.rectangle(-400, 600, W+800, 900); setc(ctx, "#8aa1cf"); ctx.fill()
    ctx.rectangle(-400, 760, W+800, 900); setc(ctx, "#dfe7f5"); ctx.fill()               # snowy shore

from extra12 import pine
engine.BGS.update(dict(cockpit=bg_cockpit, whiteout=bg_whiteout, nightlake=bg_nightlake, fireshore=bg_fireshore))

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "fires3":      # ("fires3", cx, cy, spread, s)
        cx, cy, sp, s = fx[1], fx[2], fx[3], fx[4]
        for (dx, dy) in ((0, -0.45), (-0.6, 0.35), (0.6, 0.35)):
            fire(ctx, cx + dx*sp, cy + dy*sp*0.4, s, t)
    elif k == "fire1":
        fire(ctx, fx[1], fx[2], fx[3], t)
    elif k == "horizon":   # ("horizon", x, y, bank) attitude indicator
        x, y, b = fx[1], fx[2], fx[3]*math.sin(t*0.9)
        ctx.save(); ctx.arc(x, y, 78, 0, 2*math.pi); ctx.clip()
        ctx.translate(x, y); ctx.rotate(b)
        ctx.rectangle(-120, -120, 240, 120); setc(ctx, "#4dabf7"); ctx.fill()
        ctx.rectangle(-120, 0, 240, 120); setc(ctx, "#a47148"); ctx.fill()
        line(ctx, -120, 0, 120, 0, 3, "#ffffff"); ctx.restore()
        line(ctx, x - 40, y, x - 12, y, 6, "#ffd43b"); line(ctx, x + 12, y, x + 40, y, 6, "#ffd43b")
    elif k == "fuel":      # ("fuel", x, y, level0, level1)
        x, y = fx[1], fx[2]; lv = fx[3] + (fx[4] - fx[3])*P(t, d, 0, 1)
        a = math.pi*(0.8 + 1.4*lv)
        line(ctx, x, y, x + math.cos(a)*66, y + math.sin(a)*66, 7, "#ff6b6b" if lv < 0.15 else "#ffffff")
        text(ctx, "FUEL", x, y + 45, 22, "#adb5bd", fam="DejaVu Sans Mono Bold")
    elif k == "flyheli":   # ("flyheli", x0, x1, y0, y1, s)
        fr = P(t, d, 0, 1)
        iced_heli(ctx, fx[1] + (fx[2] - fx[1])*fr, fx[3] + (fx[4] - fx[3])*fr + math.sin(t*2)*10, fx[5], 0.0, 8, t)
    elif k == "snowblast":
        for i in range(60):
            x = (i*137 + t*900) % (W + 400) - 200; y = (i*71 + t*260) % (H + 200) - 100
            line(ctx, x, y, x - 40, y - 10, 4, "#ffffff")
    elif k == "clock17":
        rrect(ctx, 60, 140, 460, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#ff6b6b"); ctx.stroke()
        text(ctx, fx[1], 290, 197, 36, "#ff6b6b")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

def c_title17(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "whiteout"); ctx.restore()
    setc(ctx, "#1e2a33", 0.45); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DAY 17", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "WHITEOUT", 0, 125, 120, "#ffffff", OUT, 14)
    ctx.restore()

def c_sdfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY PILOTS TRUST INSTRUMENTS")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.save(); ctx.translate(-420, 0); ctx.rotate(0.35*math.sin(t*1.2))
    ctx.arc(0, 0, 150, 0, 2*math.pi); ctx.clip()
    ctx.rectangle(-200, -200, 400, 200); setc(ctx, "#4dabf7"); ctx.fill(); ctx.rectangle(-200, 0, 400, 200); setc(ctx, "#a47148"); ctx.fill()
    ctx.restore()
    text(ctx, "no horizon → inner ear lies", 230, -90, 50, OUT, fam="Inter ExtraBold")
    text(ctx, "5–10% of small-plane crashes", 230, 10, 54, "#e03131", OUT, 4)
    if t/d > 0.45: text(ctx, "~90% of those are fatal", 230, 100, 46, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_autofact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "ENGINE DEAD? THE ROTOR STILL SPINS")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.save(); ctx.translate(-420, 40)
    a = t*6
    line(ctx, -200*math.cos(a), -60, 200*math.cos(a), -60, 14, "#495057")
    ctx.save(); ctx.scale(1, 0.55); ctx.arc(0, 40, 110, 0, 2*math.pi); ctx.restore(); fs(ctx, "#f8f9fa", 6)
    for i in range(4):
        yy = 200 - ((t*220 + i*70) % 260)
        line(ctx, -150 + i*100, yy, -150 + i*100, yy - 50, 6, "#74c0fc")
    ctx.restore()
    text(ctx, "AUTOROTATION", 230, -90, 70, "#e8590c", OUT, 5)
    text(ctx, "air rushing UP spins the blades", 230, 10, 46, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "pilots practice it to land safely", 230, 100, 44, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_firefact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE SIGNAL EVERY RESCUER KNOWS")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    for (dx, dy) in ((-420, -90), (-520, 90), (-320, 90)):
        fire(ctx, dx, dy + 40, 0.55, t)
    text(ctx, "3 fires in a triangle", 230, -90, 60, "#e8590c", OUT, 5)
    text(ctx, "= HELP (international distress)", 230, 10, 46, OUT, fam="Inter ExtraBold")
    if t/d > 0.45: text(ctx, "3 whistles · 3 flashes · 3 shots", 230, 100, 44, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_question17(ctx, t, d):
    card_bg(ctx, t, d)
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2 - 60); ctx.scale(kk, kk)
    text(ctx, "DANIELS IS BITTEN", 0, -240, 96, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("DOSE NOW", "#a5d8ff"), ("WAIT & WATCH", "#ffd8a8"))):
        x = -380 + i*760
        rrect(ctx, x - 320, -120, 640, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 60, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title17=c_title17, sdfact=c_sdfact, autofact=c_autofact, firefact=c_firefact, question17=c_question17))
