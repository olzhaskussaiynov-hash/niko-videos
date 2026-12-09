import math, random, cairo
import engine, scenes2, pastel, cards7, extra8, extra9, extra10, extra11, extra12, extra13
from engine import *
from scenes2 import cam, P, CARDS
from pastel import fs, OUT, sky
from cards7 import card_bg, card
from extra12 import pine, snowground, snow

engine.KINDS['soldier'] = dict(body="#5c7a3d", head="#ffffff", shoe="#2b2a33", cap="#3d5226")
engine.KINDS['cook'] = dict(body="#f8f9fa", head="#ffffff", shoe="#495057", hair="#c92a2a", coat=True)

def bag(ctx, x, y, r, col="#2b2a33"):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.8); ctx.arc(0, 0, r, 0, 2*math.pi); ctx.restore(); fs(ctx, col, 5)
    line(ctx, x - 10, y - r*0.8, x + 12, y - r*0.8 - 22, 5, OUT)

def truck(ctx, x, y, s=1.0, f=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*f, s)
    rrect(ctx, -420, -330, 560, 290, 14); fs(ctx, "#2f9e44", 7)            # box
    for i in range(4): line(ctx, -380 + i*120, -310, -380 + i*120, -60, 4, "#237032")
    rrect(ctx, 150, -250, 220, 210, 18); fs(ctx, "#2f9e44", 7)             # cab
    rrect(ctx, 200, -225, 130, 80, 10); fs(ctx, "#a5d8ff", 5)
    for wx in (-300, 0, 260):
        ctx.arc(wx, -30, 58, 0, 2*math.pi); fs(ctx, "#2b2a33", 6); ctx.arc(wx, -30, 22, 0, 2*math.pi); fs(ctx, "#adb5bd", 4)
    text(ctx, "WASTE", -140, -180, 54, "#ffffff", OUT, 6)
    ctx.restore()

# ---------------------------------------------------------------- backgrounds
def bg_trashyard(ctx):
    sky(ctx, "#f1a98b", "#fde3cf", 520)
    ctx.rectangle(-400, 200, 1100, 640); fs(ctx, "#a9a298", 7)            # wall with service gate
    for y in range(240, 840, 70): line(ctx, -400, y, 700, y, 3, "#948d82")
    rrect(ctx, 200, 430, 360, 410, 8); fs(ctx, "#495057", 7)
    for xx in range(230, 560, 45): line(ctx, xx, 440, xx, 830, 5, "#343a40")
    text(ctx, "SERVICE GATE", 380, 400, 40, "#2b2a33", fam="Inter ExtraBold")
    for i in range(7): pine(ctx, 900 + i*170, 600, 200, "#7fa08f")
    snowground(ctx, 840)
    rng = random.Random(3)
    for i in range(22):                                                  # trash heap
        x = 1050 + rng.uniform(-260, 380); y = 840 - rng.uniform(0, 170)*(1 - abs(x - 1100)/700)
        bag(ctx, x, y, rng.uniform(45, 75), rng.choice(["#2b2a33", "#364fc7", "#2f9e44", "#343a40"]))

def bg_truckin(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#1e1f26"); ctx.fill()
    for y in range(-200, H + 200, 90): line(ctx, -400, y, W+400, y, 3, "#2b2d38")
    ctx.move_to(1500, 0); ctx.line_to(1560, 0); ctx.line_to(1300, H); ctx.line_to(1150, H); ctx.close_path(); setc(ctx, "#ffd8a8", 0.25); ctx.fill()
    rng = random.Random(8)
    for i in range(30):
        bag(ctx, rng.uniform(-100, W + 100), rng.uniform(820, 1150), rng.uniform(60, 110), rng.choice(["#343a40", "#2b2a33", "#364fc7", "#2f9e44"]))

def bg_motorpool(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#ced4da"); ctx.fill()
    ctx.rectangle(-400, -400, W+800, 560); setc(ctx, "#adb5bd"); ctx.fill()
    for x in range(-400, W + 400, 260): line(ctx, x, -400, x, 160, 8, "#868e96")
    text(ctx, "MOTOR POOL", W/2, 230, 70, "#2b2a33", fam="Inter ExtraBold")
    rrect(ctx, 100, 320, 400, 300, 10); fs(ctx, "#868e96", 6)            # tool wall
    for i in range(6): line(ctx, 150 + i*60, 360, 150 + i*60, 470 + (i % 3)*30, 10, "#e03131" if i % 2 else "#495057")
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#868e96", 5)
    for x in range(-400, W + 400, 200): line(ctx, x, 860, x - 120, 1300, 3, "#7a828a")
    # jeep
    ctx.save(); ctx.translate(1420, 860)
    rrect(ctx, -300, -230, 600, 170, 20); fs(ctx, "#5c7a3d", 7); rrect(ctx, -160, -340, 300, 120, 12); fs(ctx, "#a5d8ff", 6)
    for wx in (-190, 190): ctx.arc(wx, -50, 62, 0, 2*math.pi); fs(ctx, "#2b2a33", 6)
    ctx.restore()

def bg_mess(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#fff4e6"); ctx.fill()
    for x in range(-400, W + 400, 80):
        for y in range(-400, 600, 80): ctx.rectangle(x + 2, y + 2, 76, 76); setc(ctx, "#ffe8cc"); ctx.fill()
    text(ctx, "MESS HALL", 500, 120, 60, "#c92a2a", fam="Inter ExtraBold")
    rrect(ctx, 1300, 180, 420, 680, 14); fs(ctx, "#dee2e6", 7)           # freezer door
    rrect(ctx, 1640, 460, 40, 160, 10); fs(ctx, "#868e96", 5)
    text(ctx, "WALK-IN", 1500, 300, 46, "#1c7ed6", fam="Inter ExtraBold"); text(ctx, "FREEZER", 1500, 360, 46, "#1c7ed6", fam="Inter ExtraBold")
    ctx.rectangle(-400, 620, 1600, 60); fs(ctx, "#adb5bd", 6)            # counter
    ctx.rectangle(-400, 680, 1600, 180); fs(ctx, "#ced4da", 6)
    for i, x in enumerate((100, 380, 660, 940)):
        rrect(ctx, x - 90, 470, 180, 150, 20); fs(ctx, ["#868e96", "#e03131", "#495057", "#fab005"][i], 6)
        line(ctx, x - 110, 500, x - 90, 500, 10, OUT); line(ctx, x + 90, 500, x + 110, 500, 10, OUT)
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#e9ecef", 5)

def bg_freezer(ctx):
    ctx.rectangle(-400, -400, W+800, H+800); setc(ctx, "#d0ebff"); ctx.fill()
    for x in (250, 700, 1150, 1600):
        line(ctx, x - 200, 200, x + 200, 200, 10, "#868e96")
        for j in range(3): rrect(ctx, x - 160 + j*110, 230, 90, 150, 10); fs(ctx, "#ffc9c9", 5)
    for y in (520, 700):
        line(ctx, -400, y, W+400, y, 10, "#adb5bd")
        for x in range(-300, W + 300, 240): rrect(ctx, x, y - 120, 200, 120, 8); fs(ctx, "#f1f3f5", 5)
    rng = random.Random(4)
    for i in range(60):
        x = rng.uniform(0, W); y = rng.uniform(0, H)
        line(ctx, x - 8, y, x + 8, y, 3, "#ffffff"); line(ctx, x, y - 8, x, y + 8, 3, "#ffffff")
    ctx.rectangle(-400, 860, W+800, 600); fs(ctx, "#a5d8ff", 5)

def bg_radiotower(ctx):
    sky(ctx, "#748ffc", "#ffd8a8", 900)
    for x0, x1 in ((760, 860), (1160, 1060)):
        line(ctx, x0, 1100, x1, -200, 14, "#495057")
    for y in range(-200, 1100, 110):
        fr = (1100 - y)/1300
        xl = 760 + 100*fr; xr = 1160 - 100*fr
        line(ctx, xl, y, xr, y - 110, 6, "#868e96"); line(ctx, xr, y, xl, y - 110, 6, "#868e96")
    for y in range(-200, 1100, 46): line(ctx, 920, y, 1000, y, 7, "#e03131")      # ladder rungs
    line(ctx, 920, -200, 920, 1100, 8, "#c92a2a"); line(ctx, 1000, -200, 1000, 1100, 8, "#c92a2a")
    for i in range(6): pine(ctx, -200 + i*160, 980, 160, "#7fa08f")
    snowground(ctx, 1000)

def bg_towertop(ctx):
    sky(ctx, "#748ffc", "#ffd8a8", 700)
    for i in range(14):                                                 # the base far below
        x = -200 + i*170; h = 60 + (i*37 % 50)
        ctx.rectangle(x, 760 - h, 130, h); fs(ctx, "#adb5bd", 4)
        ctx.rectangle(x - 10, 760 - h - 14, 150, 18); setc(ctx, "#ffffff"); ctx.fill()
    ctx.rectangle(-400, 760, W+800, 200); setc(ctx, "#e9ecef"); ctx.fill()
    ctx.save(); ctx.translate(1500, 800); ctx.scale(1, 0.35); ctx.arc(0, 0, 150, 0, 2*math.pi); ctx.restore(); fs(ctx, "#868e96", 5)
    text(ctx, "H", 1500, 815, 50, "#ffffff", fam="Inter ExtraBold")
    ctx.rectangle(-400, 860, W+800, 60); fs(ctx, "#495057", 6)             # platform
    for x in range(-400, W + 400, 90): line(ctx, x, 860, x, 700, 6, "#495057")
    line(ctx, -400, 700, W+400, 700, 8, "#495057")
    ctx.rectangle(-400, 920, W+800, 600); setc(ctx, "#343a40"); ctx.fill()
    for x in (300, 1650):                                                  # loudspeaker horns
        line(ctx, x, 860, x, 420, 10, OUT)
        ctx.move_to(x, 420); ctx.line_to(x + 140, 340); ctx.line_to(x + 140, 500); ctx.close_path(); fs(ctx, "#ced4da", 6)

def bg_helipad(ctx):
    sky(ctx, "#91a7ff", "#ffe8cc", 560)
    ctx.rectangle(-400, 260, W+800, 340); fs(ctx, "#a9a298", 6)
    for y in range(300, 600, 70): line(ctx, -400, y, W+400, y, 3, "#948d82")
    for x in (200, 1720):
        line(ctx, x, 600, x, 180, 10, OUT); rrect(ctx, x - 60, 130, 120, 70, 10); fs(ctx, "#ffe066", 5)
    ctx.rectangle(-400, 600, W+800, 800); fs(ctx, "#dee2e6", 5)
    ctx.save(); ctx.translate(W/2, 900); ctx.scale(1, 0.32); ctx.arc(0, 0, 640, 0, 2*math.pi); ctx.restore(); fs(ctx, "#adb5bd", 8)
    ctx.save(); ctx.translate(W/2, 900); ctx.scale(1, 0.32); ctx.arc(0, 0, 560, 0, 2*math.pi); ctx.restore(); ctx.set_line_width(14); setc(ctx, "#fab005"); ctx.stroke()
    text(ctx, "H", W/2, 960, 150, "#ffffff", fam="Inter ExtraBold")

engine.BGS.update(dict(trashyard=bg_trashyard, truckin=bg_truckin, motorpool=bg_motorpool, mess=bg_mess, freezer=bg_freezer,
                       radiotower=bg_radiotower, towertop=bg_towertop, helipad=bg_helipad))

# ---------------------------------------------------------------- fx
_old = scenes2.do_fx
def do_fx(ctx, t, d, fx):
    k = fx[0]
    if k == "truck":        # ("truck", x, y, s, f)
        truck(ctx, fx[1], fx[2], fx[3], fx[4])
    elif k == "truckmove":  # ("truckmove", x0, x1, y, s, f)
        fr = P(t, d, 0, 1); truck(ctx, fx[1] + (fx[2] - fx[1])*fr, fx[3] + math.sin(t*14)*3, fx[4], fx[5])
    elif k == "bags":       # ("bags", y) foreground bags hiding people
        rng = random.Random(11)
        for i in range(16):
            bag(ctx, -100 + i*140 + rng.uniform(-30, 30), fx[1] + rng.uniform(-20, 40), rng.uniform(80, 120), rng.choice(["#343a40", "#2b2a33", "#364fc7"]))
    elif k == "beam":       # ("beam", x, y, a0, a1) flashlight beam sweeping
        fr = P(t, d, 0, 1); a = fx[3] + (fx[4] - fx[3])*fr
        ctx.move_to(fx[1], fx[2]); ctx.line_to(fx[1] + math.cos(a - 0.18)*1500, fx[2] + math.sin(a - 0.18)*1500)
        ctx.line_to(fx[1] + math.cos(a + 0.18)*1500, fx[2] + math.sin(a + 0.18)*1500); ctx.close_path()
        setc(ctx, "#fff3bf", 0.45); ctx.fill()
    elif k == "battery":    # ("battery", x, y, pct)
        x, y = fx[1], fx[2]; pct = fx[3]*(1 - 0.0*t)
        rrect(ctx, x - 160, y - 90, 320, 180, 20); fs(ctx, "#2b2a33", 7)
        rrect(ctx, x + 160, y - 35, 30, 70, 8); fs(ctx, "#2b2a33", 5)
        fr = min(1, P(t, d, 0, 0.4))
        w = 280*(1 - (1 - pct)*fr)
        rrect(ctx, x - 140, y - 70, w, 140, 12); setc(ctx, "#e03131" if pct < 0.5 else "#51cf66"); ctx.fill()
        text(ctx, f"{int(round(100 - (100 - pct*100)*fr))}%", x, y + 20, 70, "#ffffff", OUT, 6)
    elif k == "wind":       # rotor downwash: horizontal snow streaks
        rng = random.Random(int(t*15))
        for i in range(40):
            y = rng.uniform(100, H - 100); x = rng.uniform(-300, W); L_ = rng.uniform(150, 500)
            line(ctx, x, y, x + L_, y + rng.uniform(-20, 20), rng.uniform(3, 7), "#ffffff")
    elif k == "liftoff":    # ("liftoff", x, y0, y1, s)
        fr = P(t, d, 0.15, 1)
        _old(ctx, t, d, ("heli", fx[1] + fr*300, fx[2] + (fx[3] - fx[2])*fr*fr, fx[4]))
    elif k == "paper":      # ("paper", x0, y0, x1, y1) a note falling and swinging
        fr = P(t, d, 0, 0.8); x = fx[1] + (fx[3] - fx[1])*fr + math.sin(t*4)*60; y = fx[2] + (fx[4] - fx[2])*fr
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t*4)*0.5)
        rrect(ctx, -60, -40, 120, 80, 6); fs(ctx, "#ffffff", 5); line(ctx, -40, -10, 40, -10, 4, "#868e96"); line(ctx, -40, 12, 20, 12, 4, "#868e96")
        ctx.restore()
    elif k == "note":       # ("note", text1, text2) close-up of the note
        rrect(ctx, W/2 - 520, 230, 1040, 560, 20); fs(ctx, "#fffdf5", 9)
        for y in range(330, 760, 70): line(ctx, W/2 - 470, y, W/2 + 470, y, 3, "#d0ebff")
        if t > 0.3: text(ctx, fx[1], W/2, 420, 64, "#1c3d7a", fam="Inter ExtraBold")
        if t > 1.0: text(ctx, fx[2], W/2, 560, 64, "#c92a2a", fam="Inter ExtraBold")
    elif k == "mic":        # ("mic", x, y) radio with sound waves (bigger)
        _old(ctx, t, d, ("radio", fx[1], fx[2]))
    else:
        _old(ctx, t, d, fx)
scenes2.do_fx = do_fx

# ---------------------------------------------------------------- cards
def c_title14(ctx, t, d):
    ctx.save(); cam(ctx, t, d, 1.0, 1.06); paint_bg(ctx, "wallout"); ctx.restore()
    snow(ctx, t, 0.5)
    setc(ctx, "#1e2a33", 0.4); ctx.rectangle(0, 0, W, H); ctx.fill()
    kk = back_out(clamp(t*3))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(kk, kk)
    text(ctx, "DAY 14", 0, 0, 230, "#ffe066", OUT, 20)
    text(ctx, "THE BROADCAST", 0, 125, 110, "#ffffff", OUT, 14)
    ctx.restore()

def c_batteryfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "WHY CARS DIE IN THE COLD")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.7)
    for i, (lab, pct, col) in enumerate((("80°F", 1.0, "#51cf66"), ("32°F / 0°C", 0.65, "#fab005"), ("0°F / -18°C", 0.40, "#e03131"))):
        if i/3 > fr: break
        x = -420 + i*420
        rrect(ctx, x - 150, -150, 300, 150, 18); fs(ctx, "#2b2a33", 6)
        rrect(ctx, x - 130, -130, 260*pct, 110, 10); setc(ctx, col); ctx.fill()
        text(ctx, f"{int(pct*100)}%", x, -60, 60, "#ffffff", OUT, 5)
        text(ctx, lab, x, 60, 46, OUT, fam="Inter ExtraBold")
    if t/d > 0.55: text(ctx, "battery strength (AAA)", 0, 220, 46, "#1c7ed6", fam="Inter ExtraBold")
    ctx.restore()

def c_pointfact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "DOGS UNDERSTAND POINTING")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    fr = P(t, d, 0.05, 0.6)
    line(ctx, -500, -40, -500 + 400*fr, -40, 14, OUT)
    ctx.arc(-500 + 400*fr + 20, -40, 24, 0, 2*math.pi); fs(ctx, "#ffd8a8", 5)
    rrect(ctx, 0, -140, 200, 160, 20); fs(ctx, "#ffe066", 6); text(ctx, "?", 100, -40, 90, OUT)
    text(ctx, "puppies do it at 6 weeks", 0, 120, 56, "#2b8a3e", fam="Inter ExtraBold")
    if t/d > 0.5: text(ctx, "wolves are much worse at it", 0, 220, 44, "#c92a2a", fam="Inter ExtraBold")
    ctx.restore()

def c_radiofact(ctx, t, d):
    card_bg(ctx, t, d)
    cx, cy, k = card(ctx, t, "HOW TO MAKE A RADIO REACH FARTHER")
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    line(ctx, -600, 150, 600, 150, 6, OUT)
    ctx.move_to(-450, 150); ctx.line_to(-300, -60); ctx.line_to(-150, 150); ctx.close_path(); fs(ctx, "#b2f2bb", 6)
    line(ctx, -620, 100, -100, 100, 6, "#e03131"); text(ctx, "X", -330, 60, 60, "#e03131")
    line(ctx, 200, 150, 200, -150, 10, OUT)
    fr = P(t, d, 0.2, 0.7)
    for i in range(3):
        ctx.arc(200, -150, 50 + i*60 + fr*40, -0.6, 0.6); ctx.set_line_width(6); setc(ctx, "#2b8a3e"); ctx.stroke()
    text(ctx, "walkie-talkies need line of sight", 0, 240, 44, OUT, fam="Inter ExtraBold")
    if t/d > 0.5: text(ctx, "GO HIGHER", 380, -180, 64, "#2b8a3e")
    ctx.restore()

def c_question14(ctx, t, d):
    card_bg(ctx, t, d)
    k = back_out(clamp(t*2.5))
    ctx.save(); ctx.translate(W/2, H/2-60); ctx.scale(k, k)
    text(ctx, "WHAT DO WE DO?", 0, -240, 96, "#ffffff", OUT, 12)
    for i, (lbl, c_) in enumerate((("CHASE THE HELICOPTER", "#ff8787"), ("VACCINE FROM TOMMY", "#ffd8a8"), ("HIDE THE DOG AND WAIT", "#a5d8ff"))):
        x = -560 + i*560
        rrect(ctx, x - 250, -120, 500, 190, 36); fs(ctx, c_, 8); text(ctx, lbl, x, 10, 36, OUT)
    text(ctx, "WRITE IN THE COMMENTS", 0, 230, 56, "#ffe066", OUT, 9)
    ctx.restore()

CARDS.update(dict(title14=c_title14, batteryfact=c_batteryfact, pointfact=c_pointfact, radiofact=c_radiofact, question14=c_question14))
