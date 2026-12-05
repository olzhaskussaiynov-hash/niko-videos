import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra8 import dog

PER = pastel.person

# ---------------------------------------------------------------- backgrounds
def bg_foggy(ctx):
    sky(ctx, "#c9d3d6", "#e4e9e8", 700)
    for i in range(9):
        ctx.arc(-200 + i*300, 680, 220, math.pi, 2*math.pi); fs(ctx, "#c3cfc4" if i % 2 else "#b9c7bb", 3)
    ctx.rectangle(-400, 700, W+800, 140); fs(ctx, "#bfcdb0", 4)
    ctx.rectangle(-400, 840, W+800, 400); setc(ctx, "#8e9799"); ctx.fill()
    for xx in range(-360, W+400, 260):
        rrect(ctx, xx, 940, 150, 14, 7); setc(ctx, "#e9ecef"); ctx.fill()
    for x in (300, 1100, 1700):
        line(ctx, x, 840, x, 560, 8, "#6c757d")

def bg_checkpoint(ctx):
    bg_foggy(ctx)
    # sandbag walls
    for x0 in (80, 1350):
        for row in range(3):
            for k in range(5):
                rrect(ctx, x0 + k*92 + (row % 2)*46, 760 - row*48, 96, 52, 22); fs(ctx, "#c2a477", 4)
    # barrier gate
    rrect(ctx, 600, 690, 40, 160, 6); fs(ctx, "#495057", 5)
    for k in range(8):
        rrect(ctx, 640 + k*80, 700, 80, 34, 4); fs(ctx, "#e03131" if k % 2 else "#ffffff", 4)
    # guard booth
    rrect(ctx, 1200, 520, 160, 300, 8); fs(ctx, "#7a8f5a", 6)
    ctx.rectangle(1220, 560, 120, 90); fs(ctx, "#c8dbe3", 4)
    text(ctx, "CHECKPOINT", 960, 470, 44, "#2b2a33", fam="Inter ExtraBold")

def bg_gate(ctx):
    sky(ctx, "#9fb3bd", "#dfe6e4", 600)
    # walls
    ctx.rectangle(-400, 260, W+800, 580); fs(ctx, "#a9a296", 7)
    for y in range(300, 830, 70):
        line(ctx, -400, y, W+400, y, 3, "#948d81")
    for x in range(-400, W+400, 140):
        for y in range(260, 830, 140):
            line(ctx, x + (70 if (y//140) % 2 else 0), y, x + (70 if (y//140) % 2 else 0), y + 70, 3, "#948d81")
    # towers
    for x in (180, 1740):
        rrect(ctx, x - 90, 120, 180, 720, 6); fs(ctx, "#8a8478", 6)
        rrect(ctx, x - 120, 90, 240, 60, 6); fs(ctx, "#5a5d64", 5)
    # gate
    rrect(ctx, 700, 420, 520, 420, 10); fs(ctx, "#5a6470", 7)
    for x in range(730, 1200, 60):
        line(ctx, x, 430, x, 830, 6, "#47505a")
    rrect(ctx, 760, 330, 400, 70, 10); fs(ctx, "#2f9e44", 5)
    text(ctx, "NORTH ZONE", 960, 380, 46, "#ffffff", fam="Inter ExtraBold")
    # barbed wire
    for x in range(-400, W+400, 40):
        ctx.arc(x, 262, 18, math.pi, 2*math.pi); ctx.set_line_width(3); setc(ctx, "#495057"); ctx.stroke()
    ctx.rectangle(-400, 840, W+800, 400); setc(ctx, "#8e8a80"); ctx.fill()

def bg_tent(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#d9e2d0"); ctx.fill()
    ctx.move_to(-400, 140); ctx.line_to(960, -60); ctx.line_to(W+400, 140); ctx.line_to(W+400, 820); ctx.line_to(-400, 820); ctx.close_path()
    fs(ctx, "#cdd8c2", 6)
    for x in (-60, 960, 1980):
        line(ctx, x, -60 if x == 960 else 140, x, 820, 10, "#9aa58e")
    # cots
    for x in (200, 1250):
        rrect(ctx, x, 700, 470, 60, 10); fs(ctx, "#6f8f6a", 5)
        line(ctx, x + 30, 760, x + 30, 820, 8, OUT); line(ctx, x + 440, 760, x + 440, 820, 8, OUT)
    # medical table
    rrect(ctx, 820, 640, 280, 30, 6); fs(ctx, "#e9ecef", 5)
    line(ctx, 840, 670, 840, 820, 6, OUT); line(ctx, 1080, 670, 1080, 820, 6, OUT)
    for k in range(4):
        rrect(ctx, 840 + k*60, 590, 30, 50, 6); fs(ctx, "#a5d8ff" if k % 2 else "#ffc9c9", 3)
    ctx.arc(960, 40, 26, 0, 2*math.pi); setc(ctx, "#fff3bf"); ctx.fill()
    ctx.rectangle(-400, 820, W+800, 400); fs(ctx, "#b8ad94", 5)

def bg_camp(ctx):
    sky(ctx, "#f2b48a", "#fbe6c8", 600)
    ctx.rectangle(-400, 200, W+800, 200); fs(ctx, "#a9a296", 6)
    for i in range(7):
        x = -150 + i*330
        ctx.move_to(x, 760); ctx.line_to(x + 140, 540); ctx.line_to(x + 280, 760); ctx.close_path(); fs(ctx, "#8fa27a" if i % 2 else "#a3b38c", 5)
        ctx.move_to(x + 110, 760); ctx.line_to(x + 140, 640); ctx.line_to(x + 170, 760); ctx.close_path(); setc(ctx, "#4a4f45"); ctx.fill()
    ctx.rectangle(-400, 760, W+800, 500); fs(ctx, "#c9b994", 5)
    # lamp posts with light
    for x in (420, 1500):
        line(ctx, x, 900, x, 420, 8, OUT)
        g = cairo.RadialGradient(x, 420, 5, x, 420, 160); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.9); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.arc(x, 420, 160, 0, 2*math.pi); ctx.set_source(g); ctx.fill()

engine.BGS.update(dict(foggy=bg_foggy, checkpoint=bg_checkpoint, gate=bg_gate, tent=bg_tent, camp=bg_camp))

def fog(ctx, t, amount=1.0):
    rng = random.Random(5)
    for i in range(int(26*amount)):
        x = (rng.uniform(-300, W+300) + t*rng.uniform(20, 60)) % (W + 600) - 300
        y = rng.uniform(300, 1000); r = rng.uniform(160, 340)
        g = cairo.RadialGradient(x, y, 10, x, y, r); g.add_color_stop_rgba(0, 0.95, 0.96, 0.96, 0.55*amount); g.add_color_stop_rgba(1, 0.95, 0.96, 0.96, 0)
        ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source(g); ctx.fill()

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "fog":
        fog(ctx, t, fx[1] if len(fx) > 1 else 1.0)
    elif k == "redeyes":   # ("redeyes", n, seed)
        rng = random.Random(fx[2] if len(fx) > 2 else 1)
        for i in range(fx[1]):
            x = rng.uniform(100, W-100); y = rng.uniform(500, 800)
            if (t*1.5 + i*0.37) % 2 < 1.7:
                for dx in (-12, 12):
                    ctx.arc(x + dx, y, 7, 0, 2*math.pi); setc(ctx, "#ff2d2d", 0.9); ctx.fill()
    elif k == "searchlight":
        a = -0.5 + 0.5*math.sin(t*0.8)
        x0, y0 = fx[1], fx[2]
        ctx.move_to(x0, y0); ctx.line_to(x0 + 1600*math.cos(a + 1.3) - 120, y0 + 1600*math.sin(a + 1.3)); ctx.line_to(x0 + 1600*math.cos(a + 1.3) + 120, y0 + 1600*math.sin(a + 1.3)); ctx.close_path()
        setc(ctx, "#fff9db", 0.35); ctx.fill()
    elif k == "barrow":   # wheelbarrow ("barrow", x, y)
        x, y = fx[1] if not isinstance(fx[1], tuple) else lerp(fx[1][0], fx[1][1], min(1, t/d)), fx[2]
        ctx.move_to(x - 160, y - 120); ctx.line_to(x + 120, y - 120); ctx.line_to(x + 60, y - 40); ctx.line_to(x - 120, y - 40); ctx.close_path(); fs(ctx, "#5a7a8f", 6)
        ctx.arc(x + 90, y - 20, 30, 0, 2*math.pi); fs(ctx, "#3b3f45", 5)
        line(ctx, x - 160, y - 110, x - 260, y - 60, 8, OUT)
    elif k == "silhouette":
        x, y = fx[1], fx[2]
        setc(ctx, "#2b2a33", 0.45)
        ctx.arc(x, y - 430, 70, 0, 2*math.pi); ctx.fill()
        rrect(ctx, x - 80, y - 360, 160, 260, 50); ctx.fill()
        rrect(ctx, x - 60, y - 120, 50, 120, 20); ctx.fill(); rrect(ctx, x + 10, y - 120, 50, 120, 20); ctx.fill()
    elif k == "prints":
        for i in range(9):
            x = 300 + i*170; y = 900 - i*12
            ctx.save(); ctx.translate(x, y + (20 if i % 2 else -20)); ctx.scale(1, 0.45)
            rrect(ctx, -28, -50, 56, 100, 24); setc(ctx, "#6b5a48", 0.8); ctx.fill(); ctx.restore()
            for k2 in range(3):
                ctx.save(); ctx.translate(x + 60 + k2*14, y + 50 - k2*6); ctx.scale(1, 0.5)
                ctx.arc(0, 0, 10, 0, 2*math.pi); setc(ctx, "#6b5a48", 0.8); ctx.fill(); ctx.restore()
    elif k == "leash":
        line(ctx, fx[1], fx[2], fx[1] + 120, fx[2] + 30, 6, "#e03131")
        line(ctx, fx[1] + 140, fx[2] + 30, fx[1] + 220, fx[2] + 10, 6, "#e03131")
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title11(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "gate"); ctx.restore()
    setc(ctx, "#1e2a33", 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 11", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE NORTH ZONE", 0, 125, 100, "#ffffff", OUT, 14)
    rrect(ctx, -360, 175, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, OUT); ctx.stroke()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 225, 44, "#ffffff")
    ctx.restore()

def c_fogfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "FOG IS A CLOUD ON THE GROUND")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.8)
    for i in range(5):
        x = -420 + i*120; y = lerp(-220, 60, fr)
        ctx.arc(x, y, 70, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#ced4da"); ctx.stroke()
    ctx.rectangle(-600, 130, 1200, 30); fs(ctx, "#a9c98a", 5)
    PER(ctx, 330, 130, 0.6, "niko", "stand", "shock", 1, ph=t*2)
    text(ctx, "cold ground cools the air", 300, -200, 40, OUT, fam="Inter ExtraBold")
    text(ctx, "water vapor -> tiny droplets", 300, -140, 36, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_soundfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY SOUND CARRIES ON COLD, STILL MORNINGS")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    ctx.rectangle(-600, -240, 1200, 150); setc(ctx, "#ffd8a8", 0.7); ctx.fill()
    text(ctx, "warm air above", 0, -150, 38, "#e8590c", fam="Inter ExtraBold")
    ctx.rectangle(-600, -90, 1200, 230); setc(ctx, "#d0ebff", 0.8); ctx.fill()
    text(ctx, "cold air near the ground", 0, 110, 38, "#1c7ed6", fam="Inter ExtraBold")
    fr = P(t, d, 0.05, 0.85)
    ctx.move_to(-520, 120)
    n = 40
    for i in range(1, int(n*fr) + 1):
        x = -520 + i*26; y = 120 - 180*math.sin(i/n*math.pi)
        ctx.line_to(x, y)
    ctx.set_line_width(8); setc(ctx, "#e03131"); ctx.stroke()
    text(ctx, "sound bends back DOWN", 0, 220, 44, "#c92a2a")
    ctx.restore()

def c_quarantine(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHERE \"QUARANTINE\" COMES FROM")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    # ship
    y = 40 + 8*math.sin(t*2)
    ctx.move_to(-560, y); ctx.line_to(-260, y); ctx.line_to(-300, y + 70); ctx.line_to(-520, y + 70); ctx.close_path(); fs(ctx, "#8f5a4a", 6)
    line(ctx, -410, y, -410, y - 200, 8, OUT)
    ctx.move_to(-405, y - 190); ctx.line_to(-300, y - 60); ctx.line_to(-405, y - 60); ctx.close_path(); fs(ctx, "#f4f1ea", 5)
    ctx.rectangle(-600, 110, 520, 60); setc(ctx, "#74c0fc", 0.7); ctx.fill()
    text(ctx, "VENICE, 1300s", -400, -230, 40, OUT, fam="Inter ExtraBold")
    text(ctx, "quaranta giorni", 250, -120, 64, "#1c7ed6")
    text(ctx, "= forty days", 250, -40, 54, OUT)
    if t/d > 0.45:
        text(ctx, "ships waited 40 days", 250, 80, 40, "#c92a2a", fam="Inter ExtraBold")
        text(ctx, "before anyone came ashore", 250, 140, 40, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_question11(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "WHO TOOK THE DOG?", 0, -240, 96, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("JACKSON", "#ffd8a8"), ("COLONEL BROOKS", "#ff8787"), ("SOMEONE ELSE", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 250, -120, 500, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 58 if len(lbl) < 10 else 46, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title11=c_title11, fogfact=c_fogfact, soundfact=c_soundfact, quarantine=c_quarantine, question11=c_question11))
