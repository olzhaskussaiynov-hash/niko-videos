import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card

PER = pastel.person

def hills(ctx, off, y0, col, amp, step, seed):
    rng = random.Random(seed)
    xs = [(i*step) for i in range(-3, int((W+1200)/step)+3)]
    for i, x in enumerate(xs):
        r_ = amp*(0.7 + 0.6*rng.random())
        xx = (x - off) % (W + 1200 + 6*step) - 600
        ctx.arc(xx, y0, r_, math.pi, 2*math.pi); fs(ctx, col, 4)

def landscape(ctx, t, speed=1.0):
    sky(ctx, "#a9c4cf", "#eef0e4", 600)
    hills(ctx, t*80*speed, 600, "#a6c49a", 200, 260, 1)
    ctx.rectangle(-400, 600, W+800, 200); fs(ctx, "#c9d98f", 4)
    hills(ctx, t*300*speed, 680, "#86ad72", 90, 160, 2)
    for i in range(16):
        x = (i*170 - t*900*speed) % (W + 600) - 300
        line(ctx, x, 560 + (i*37) % 120, x + 120, 560 + (i*37) % 120, 3, "#ffffff")

def boxcar_roof(ctx, y=720):
    for i in range(-1, 5):
        x = i*520 - 60
        rrect(ctx, x, y, 500, 50, 8); fs(ctx, "#8f5a4a", 6)
        for k in range(1, 8):
            line(ctx, x + k*62, y + 6, x + k*62, y + 44, 3, OUT)
        rrect(ctx, x + 180, y - 14, 140, 18, 5); fs(ctx, "#6b5a48", 4)
    ctx.rectangle(-400, y + 50, W + 800, 400); fs(ctx, "#7a4a3c", 6)

def bg_roof(ctx):
    sky(ctx, "#a9c4cf", "#eef0e4", 600)
    ctx.rectangle(-400, 600, W+800, 200); fs(ctx, "#c9d98f", 4)
    boxcar_roof(ctx)

def bg_boxcar(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#9c7a5a"); ctx.fill()
    for x in range(-400, W+400, 80):
        line(ctx, x, -400, x, 820, 4, "#86664a")
    # door opening
    rrect(ctx, 620, 170, 680, 560, 6); setc(ctx, "#cfe2e8"); ctx.fill()
    ctx.rectangle(-400, 800, W+800, 400); fs(ctx, "#6e5440", 6)
    for i, (x, w_, h_) in enumerate(((100, 220, 160), (180, 160, 120), (1450, 260, 190), (1600, 180, 120))):
        rrect(ctx, x, 800 - h_ - (120 if i % 2 else 0), w_, h_, 8); fs(ctx, "#c4a77d", 5)
        line(ctx, x + 10, 800 - h_ - (120 if i % 2 else 0) + 10, x + w_ - 10, 800 - (120 if i % 2 else 0) - 10, 3, "#a68a62")
    rrect(ctx, 1350, 720, 300, 90, 30); fs(ctx, "#5aa9b5", 5)
    for k in range(4):
        rrect(ctx, 300 + k*50, 690, 36, 110, 10); fs(ctx, "#a5d8ff", 3)
    # painted rule on the wall
    text(ctx, "3 MIN", 360, 300, 50, "#f4f1ea", fam="Inter ExtraBold")
    text(ctx, "3 DAYS", 360, 370, 50, "#f4f1ea", fam="Inter ExtraBold")
    text(ctx, "3 WEEKS", 360, 440, 50, "#f4f1ea", fam="Inter ExtraBold")

def bg_tunnel(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#1d1f26"); ctx.fill()
    cx, cy = W/2, 520
    for i in range(8):
        k = 1 - i*0.12
        ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
        ctx.arc(0, 0, 900, math.pi, 2*math.pi); ctx.line_to(900, 700); ctx.line_to(-900, 700); ctx.close_path()
        ctx.restore(); setc(ctx, "#2a2d36" if i % 2 else "#252830"); ctx.fill()
    ctx.rectangle(-400, 820, W+800, 400); setc(ctx, "#2b2a2f"); ctx.fill()
    for xx in range(-400, W+400, 60):
        rrect(ctx, xx, 840, 30, 20, 3); setc(ctx, "#3a3436"); ctx.fill()
    line(ctx, -400, 850, W+400, 850, 5, "#4a4f55"); line(ctx, -400, 880, W+400, 880, 5, "#4a4f55")
    for i in range(5):
        line(ctx, 100 + i*400, 200, 300 + i*400, 220, 4, "#35383f")

def bg_station(ctx):
    sky(ctx, "#f2b48a", "#fbe6c8", 650)
    for i in range(8):
        ctx.arc(-200 + i*330, 640, 230, math.pi, 2*math.pi); fs(ctx, "#b7c99a" if i % 2 else "#a5bb88", 4)
    # mountain + tunnel mouth left
    ctx.move_to(-400, 800); ctx.line_to(-100, 250); ctx.line_to(500, 800); ctx.close_path(); fs(ctx, "#9a8f86", 6)
    ctx.arc(80, 800, 150, math.pi, 2*math.pi); ctx.close_path(); setc(ctx, "#1d1f26"); ctx.fill()
    ctx.rectangle(-400, 640, W+800, 600); fs(ctx, "#c9d98f", 5)
    # station building
    rrect(ctx, 1150, 430, 560, 300, 4); fs(ctx, "#e8dcc6", 6)
    ctx.move_to(1110, 440); ctx.line_to(1430, 330); ctx.line_to(1750, 440); ctx.close_path(); fs(ctx, "#5a7a8f", 6)
    for wx in (1210, 1350, 1560):
        ctx.rectangle(wx, 520, 90, 110); fs(ctx, "#9fb7c3", 5)
    rrect(ctx, 1260, 380, 340, 56, 8); fs(ctx, "#2f9e44", 5)
    text(ctx, "NORTH ZONE 12 MI", 1430, 420, 34, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(-400, 790, W+800, 30); fs(ctx, "#b9b2a6", 5)
    ctx.rectangle(-400, 820, W+800, 400); setc(ctx, "#8a8478"); ctx.fill()

engine.BGS.update(dict(roof2=bg_roof, boxcar=bg_boxcar, tunnel2=bg_tunnel, station=bg_station))

_held = engine.draw_held
def draw_held(ctx, hold, x, y, s, f):
    if hold == "flashlight":
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.3*f)
        rrect(ctx, -12*s, -10*s, 70*s*f if f > 0 else 70*s, 22*s, 6*s); fs(ctx, "#495057", 4*s)
        ctx.restore()
    else:
        _held(ctx, hold, x, y, s, f)
engine.draw_held = draw_held

_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "land":          # moving landscape behind roof
        landscape(ctx, t, fx[1] if len(fx) > 1 else 1.0)
        boxcar_roof(ctx)
    elif k == "doorview":     # moving landscape inside door opening
        ctx.save(); rrect(ctx, 620, 170, 680, 560, 6); ctx.clip()
        ctx.translate(620, 170); ctx.scale(680/W, 560/H*1.4); ctx.translate(0, -150)
        landscape(ctx, t, fx[1] if len(fx) > 1 else 1.0)
        ctx.restore()
        rrect(ctx, 620, 170, 680, 560, 6); ctx.set_line_width(10); setc(ctx, OUT); ctx.stroke()
    elif k == "tunnelmouth":  # ("tunnelmouth", s0, s1)
        s = lerp(fx[1], fx[2], min(1, t/d)**2)
        ctx.save(); ctx.translate(1500, 720); ctx.scale(s, s)
        ctx.move_to(-700, 0); ctx.line_to(-200, -560); ctx.line_to(200, -620); ctx.line_to(700, 0); ctx.close_path(); fs(ctx, "#9a8f86", 6)
        ctx.arc(0, 0, 220, math.pi, 2*math.pi); ctx.close_path(); setc(ctx, "#15161b"); ctx.fill()
        ctx.restore()
    elif k == "beam":         # flashlight cone ("beam", x, y, dir)
        x, y, dr = fx[1], fx[2], fx[3]
        sw = 0.08*math.sin(t*3)
        g = cairo.RadialGradient(x, y, 10, x, y, 900)
        g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.75); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.0)
        ctx.move_to(x, y); ctx.line_to(x + dr*900, y - 300 + sw*500); ctx.line_to(x + dr*900, y + 300 + sw*500); ctx.close_path()
        ctx.set_source(g); ctx.fill()
    elif k == "dot":          # daylight at tunnel end ("dot", r0, r1)
        r = lerp(fx[1], fx[2], min(1, t/d))
        g = cairo.RadialGradient(W/2, 560, 1, W/2, 560, r*1.8)
        g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(0.55, 1, 1, 0.95, 0.9); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
        ctx.arc(W/2, 560, r*1.8, 0, 2*math.pi); ctx.set_source(g); ctx.fill()
    elif k == "black":
        setc(ctx, "#000000", fx[1] if len(fx) > 1 else 1.0); ctx.rectangle(-500, -500, W+1000, H+1000); ctx.fill()
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title10(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); landscape(ctx, t); boxcar_roof(ctx); ctx.restore()
    setc(ctx, "#1e2a33", 0.35); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-80); ctx.scale(kk, kk)
    text(ctx, "DAY 10", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE TRAIN", 0, 125, 100, "#ffffff", OUT, 14)
    rrect(ctx, -360, 175, 720, 70, 20); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, OUT); ctx.stroke()
    text(ctx, "ZOMBIE APOCALYPSE", 0, 225, 44, "#ffffff")
    ctx.restore()

def c_rule3(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "THE SURVIVAL RULE OF THREES", 1500, 640)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    items = [("3 MINUTES", "without air", "#e03131"), ("3 HOURS", "without shelter*", "#f08c00"),
             ("3 DAYS", "without water", "#1c7ed6"), ("3 WEEKS", "without food", "#2b8a3e")]
    n = int(clamp(t/d*1.5)*4 + 0.999)
    for i, (a, b, c_) in enumerate(items[:n]):
        x = -540 + i*360
        ctx.arc(x, -40, 120, 0, 2*math.pi); fs(ctx, "#ffffff", 7)
        text(ctx, a.split()[0], x, -30, 110, c_)
        text(ctx, a.split()[1], x, 30, 30, OUT, fam="Inter ExtraBold")
        text(ctx, b, x, 140, 34, OUT, fam="Inter ExtraBold")
    text(ctx, "*in harsh weather.  A rough guide, not a promise.", 0, 250, 30, "#868e96", fam="Inter ExtraBold")
    ctx.restore()

def c_trainstop(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "TRAINS CAN'T STOP FAST")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    line(ctx, -600, 80, 600, 80, 8, OUT)
    fr = P(t, d, 0.05, 0.8)
    x = lerp(-560, 380, fr)
    rrect(ctx, x - 150, -30, 180, 100, 10); fs(ctx, "#5a7a8f", 6)
    rrect(ctx, x - 120, -80, 80, 60, 8); fs(ctx, "#c8dbe3", 5)
    for wx in (x - 120, x):
        ctx.arc(wx, 80, 22, 0, 2*math.pi); fs(ctx, "#3b3f45", 4)
    for i in range(18):
        xx = -560 + i*52
        rrect(ctx, xx, 120, 40, 26, 6); fs(ctx, "#8ce99a" if xx < x else "#e9ecef", 3)
    text(ctx, "55 mph  →  1 MILE+ to stop", 0, -170, 54, "#c92a2a")
    text(ctx, "= about 18 football fields", 0, 230, 44, OUT, fam="Inter ExtraBold")
    ctx.restore()

def c_darkeyes(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "YOUR EYES NEED TIME IN THE DARK")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.85)
    ctx.save(); ctx.translate(-330, -20); ctx.scale(1, 0.62)
    ctx.arc(0, 0, 190, 0, 2*math.pi); ctx.restore(); fs(ctx, "#ffffff", 7)
    ctx.arc(-330, -20, 110, 0, 2*math.pi); fs(ctx, "#74c0fc", 5)
    ctx.arc(-330, -20, lerp(30, 90, fr), 0, 2*math.pi); setc(ctx, OUT); ctx.fill()
    ctx.arc(-300, -50, 18, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill()
    text(ctx, "pupil opens wide", -330, 190, 36, OUT, fam="Inter ExtraBold")
    for i, (lbl, c_) in enumerate((("0 min: blind", "#868e96"), ("10 min: shapes", "#495057"), ("20-30 min: full night vision", "#2b8a3e"))):
        if fr > i*0.33:
            text(ctx, lbl, 280, -120 + i*110, 40, c_, fam="Inter ExtraBold")
    ctx.restore()

def c_question10(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "WHAT DO I TELL JACKSON?", 0, -230, 84, "#ffffff", OUT, 12)
    rrect(ctx, -580, -120, 520, 200, 40); fs(ctx, "#8ce99a", 8); text(ctx, "THE TRUTH", -320, 15, 80, OUT)
    rrect(ctx, 60, -120, 520, 200, 40); fs(ctx, "#ff8787", 8); text(ctx, "A LIE", 320, 15, 90, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title10=c_title10, rule3=c_rule3, trainstop=c_trainstop, darkeyes=c_darkeyes, question10=c_question10))
