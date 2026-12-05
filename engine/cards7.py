import math, cairo
import engine, scenes2, pastel
from engine import *
from scenes2 import cam, P, CARDS, virus

OUT = pastel.OUT
PER = pastel.person

def card_bg(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.04)
    ctx.rectangle(-300, -300, W+600, H+600); setc(ctx, "#dfe7e4"); ctx.fill()
    for x in range(-300, W+300, 60):
        line(ctx, x, -300, x, H+300, 2, "#cfd9d5")
    for y in range(-300, H+300, 60):
        line(ctx, -300, y, W+300, y, 2, "#cfd9d5")
    ctx.restore()
scenes2.card_bg = card_bg

def card(ctx, t, title, w=1400, h=640):
    return engine.card(ctx, t, title, w, h)

def c_title7(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "street"); ctx.restore()
    pastel.rain(ctx, t)
    setc(ctx, "#1e2a33", 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 7", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE RAIN", 0, 125, 100, "#ffffff", OUT, 14)
    rrect(ctx, -360, 175, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, OUT); ctx.stroke()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 225, 44, "#ffffff")
    ctx.restore()

def c_recap(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "MY TEAM", 1500, 620)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    items = [("niko", "ME", "NIKO", "determined"), ("mira", "MIRA", "SCIENTIST", "neutral"),
             ("tema", "TOMMY", "BITTEN. CURED.", "happy"), ("vetrova", "VETROVA", "MADE THE CURE", "worried")]
    n = int(clamp(t/d*1.6)*4 + 0.999)
    for i, (kd, nm, sub, fc) in enumerate(items[:n]):
        x = -540 + i*360
        PER(ctx, x, 150, 0.85, kd, "stand", fc, 1, ph=t*2)
        text(ctx, nm, x, 230, 46, OUT)
        text(ctx, sub, x, 275, 28, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_antibiotics(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "ANTIBIOTICS vs VIRUSES")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    # bacteria (pills hit) left
    for i in range(3):
        x = -470 + i*110; y = -40 + 30*math.sin(t*2+i)
        rrect(ctx, x-45, y-24, 90, 48, 24); pastel.fs(ctx, "#8ce99a", 5)
        if P(t, d, 0.2, 0.5) > 0.5:
            line(ctx, x-40, y-40, x+40, y+40, 8, "#e03131"); line(ctx, x+40, y-40, x-40, y+40, 8, "#e03131")
    text(ctx, "bacteria: killed", -360, 120, 40, "#2b8a3e", fam="Inter ExtraBold")
    # virus inside cell right
    ctx.arc(360, -40, 150, 0, 2*math.pi); pastel.fs(ctx, "#ffd8a8", 6)
    ctx.arc(360, -40, 50, 0, 2*math.pi); pastel.fs(ctx, "#f4a261", 5)
    virus(ctx, 300 + 20*math.sin(t*2), -90, 22, "#94d82d", t)
    virus(ctx, 420, 10 + 15*math.cos(t*2), 20, "#94d82d", t)
    text(ctx, "virus: hides in YOUR cells", 360, 170, 40, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_ors(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WATER + SALT + SUGAR")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.1, 0.6)
    # glass
    ctx.move_to(-120, -200); ctx.line_to(-90, 160); ctx.line_to(90, 160); ctx.line_to(120, -200); ctx.close_path(); pastel.fs(ctx, "#e7f5ff", 6)
    lvl = lerp(150, -120, fr)
    ctx.move_to(-110, lvl); ctx.line_to(-90, 155); ctx.line_to(90, 155); ctx.line_to(110, lvl); ctx.close_path(); setc(ctx, "#a5d8ff"); ctx.fill()
    text(ctx, "+ a pinch of salt", -430, -40, 42, OUT, fam="Inter ExtraBold")
    text(ctx, "+ some sugar", 430, -40, 42, OUT, fam="Inter ExtraBold")
    text(ctx, "oral rehydration solution", 0, 230, 40, "#2b8a3e", fam="Inter ExtraBold")
    if t/d > 0.5:
        text(ctx, "saved millions of lives", 0, 280, 34, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_flood(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "FLOOD WATER IS STRONGER THAN YOU THINK")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    PER(ctx, -330, 170, 0.8, "niko", "freeze", "shock", 1, ph=t*3)
    wy = 110
    ctx.rectangle(-560, wy, 460, 70); setc(ctx, "#4dabf7", 0.7); ctx.fill()
    for i in range(4):
        x = -560 + ((t*200 + i*120) % 460); line(ctx, x, wy+20, x+50, wy+20, 5, "#e7f5ff")
    text(ctx, "15 cm moving water", -330, -230, 40, "#c92a2a", fam="Inter ExtraBold")
    text(ctx, "can knock you down", -330, -185, 34, OUT, fam="Inter ExtraBold")
    rrect(ctx, 200, 40, 300, 90, 30); pastel.fs(ctx, "#d9a3a3", 6)
    rrect(ctx, 250, -10, 200, 70, 24); pastel.fs(ctx, "#c8dbe3", 6)
    ctx.rectangle(120, 70, 460, 110); setc(ctx, "#4dabf7", 0.7); ctx.fill()
    text(ctx, "30 cm", 350, -230, 40, "#c92a2a", fam="Inter ExtraBold")
    text(ctx, "can float a car away", 350, -185, 34, OUT, fam="Inter ExtraBold")
    ctx.restore()

def c_glass(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "HOW TO BREAK A BUS WINDOW")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -560, -200, 600, 380, 20); pastel.fs(ctx, "#c5dde8", 7)
    ctx.arc(-500, -140, 40, 0, 2*math.pi); ctx.set_line_width(8); setc(ctx, "#2b8a3e"); ctx.stroke()
    text(ctx, "hit the CORNER", -260, 240, 40, "#2b8a3e", fam="Inter ExtraBold")
    ctx.arc(-260, -10, 40, 0, 2*math.pi); ctx.set_line_width(8); setc(ctx, "#e03131"); ctx.stroke()
    line(ctx, -290, -40, -230, 20, 8, "#e03131")
    if t/d > 0.45:
        import random
        rng = random.Random(1)
        for i in range(60):
            x = rng.uniform(150, 560); y = rng.uniform(-180, 180)
            rrect(ctx, x, y, 26, 26, 4); pastel.fs(ctx, "#d0ebff", 3)
    text(ctx, "tempered glass = small cubes", 360, 240, 36, OUT, fam="Inter ExtraBold")
    ctx.restore()

def c_keypad(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WORN BUTTONS GIVE IT AWAY", 1300, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    for i in range(9):
        x = -150 + (i % 3)*150; y = -200 + (i//3)*130
        worn = (i+1) in (1, 2, 3) and False or (i+1) in (2, 5, 7)
        rrect(ctx, x-55, y-45, 110, 90, 16); pastel.fs(ctx, "#f1ecdf" if worn else "#ced4da", 5)
        text(ctx, str(i+1), x, y+18, 50, "#adb5bd" if worn else OUT)
        if worn:
            ctx.arc(x, y, 62, 0, 2*math.pi); ctx.set_line_width(6); setc(ctx, "#e03131"); ctx.stroke()
    text(ctx, "3 worn keys = only 6 possible orders", 0, 250, 40, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_thunder(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "HOW FAR IS THE STORM?")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.move_to(-460, -220); ctx.line_to(-520, -60); ctx.line_to(-470, -60); ctx.line_to(-530, 100); ctx.line_to(-400, -100); ctx.line_to(-450, -100); ctx.line_to(-390, -220); ctx.close_path()
    pastel.fs(ctx, "#ffd43b", 6)
    n = int(clamp(t/d*1.4)*3 + 0.999)
    for i in range(n):
        ctx.arc(-200 + i*170, -60, 60, 0, 2*math.pi); pastel.fs(ctx, "#ffffff", 6); text(ctx, str(i+1), -200 + i*170, -40, 60, OUT)
    text(ctx, "seconds", 140, -130, 40, "#495057", fam="Inter ExtraBold")
    text(ctx, "3 seconds = about 1 km", 0, 150, 56, "#c92a2a")
    text(ctx, "sound: ~1 km every 3 s", 0, 230, 36, "#495057", fam="Inter ExtraBold")
    ctx.restore()

def c_question7(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(k, k)
    text(ctx, "\"THE NAME OF MY FIRST...\"", 0, -190, 80, "#ffffff", OUT, 12)
    rrect(ctx, -520, -90, 1040, 230, 40); pastel.fs(ctx, "#ffffff", 8)
    text(ctx, "_ _ _ _ _ _ _", 0, 60, 100, "#2b8a3e")
    text(ctx, "WRITE YOUR GUESS IN THE COMMENTS", 0, 260, 50, "#ffe066", OUT, 9)
    ctx.restore()

def c_sub7(ctx, t, d):
    card_bg(ctx, t, d)
    PER(ctx, 300, FLOOR+40, 1.0, "tema", "stand", "happy", 1, ph=t*2)
    PER(ctx, 540, FLOOR+40, 1.1, "niko", "wave", "happy", 1, ph=t*2)
    PER(ctx, 780, FLOOR+40, 1.0, "mira", "stand", "happy", -1, ph=t*2)
    k = back_out(clamp((t-0.3)*2))
    pressed = t/d > 0.65
    subscribe_button(ctx, 1350, 470, k*(0.93 if 0.6 < t/d < 0.68 else 1.0), pressed)
    text(ctx, "NIKO'S DIARY", 1350, 260, 90, "#ffffff", OUT, 12)
    text(ctx, "TURN ON NOTIFICATIONS", 1350, 650, 54, "#ffe066", OUT, 9)

CARDS.update(dict(title7=c_title7, recap=c_recap, antibiotics=c_antibiotics, ors=c_ors, flood=c_flood,
                  glass=c_glass, thunder=c_thunder, keypad=c_keypad, question7=c_question7, sub7=c_sub7))
