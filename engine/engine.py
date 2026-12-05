import cairo, math, random

W, H = 1920, 1080
FLOOR = 880

def rgb(h, a=1.0):
    h = h.lstrip('#')
    return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

def setc(ctx, col, a=None):
    c = rgb(col) if isinstance(col, str) else col
    if a is not None:
        c = (c[0], c[1], c[2], a)
    ctx.set_source_rgba(*c)

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(x):
    x = clamp(x)
    return x*x*(3-2*x)

def ease_out(x):
    x = clamp(x)
    return 1-(1-x)**3

def back_out(x):
    x = clamp(x)
    c1 = 1.70158; c3 = c1+1
    return 1 + c3*(x-1)**3 + c1*(x-1)**2

def lerp(a, b, t):
    return a + (b-a)*t

def rrect(ctx, x, y, w, h, r):
    r = min(r, w/2, h/2)
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0)
    ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi)
    ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

def line(ctx, x1, y1, x2, y2, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(w)
    setc(ctx, col)
    ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke()

def font(ctx, size, fam="Inter Black"):
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text_w(ctx, s):
    return ctx.text_extents(s).x_advance

def text(ctx, s, x, y, size, col="#ffffff", stroke=None, sw=0, align="center", fam="Inter Black", alpha=1.0):
    font(ctx, size, fam)
    ext = ctx.text_extents(s)
    if align == "center":
        x0 = x - ext.x_advance/2
    elif align == "right":
        x0 = x - ext.x_advance
    else:
        x0 = x
    ctx.new_path()
    ctx.move_to(x0, y)
    ctx.text_path(s)
    if stroke:
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_width(sw)
        setc(ctx, stroke, alpha)
        ctx.stroke_preserve()
    setc(ctx, col, alpha)
    ctx.fill()
    ctx.new_path()

# ---------------------------------------------------------------- characters
KINDS = {
    "niko":    dict(body="#3fa34d", head="#ffffff", shoe="#e03131", cap="#e03131"),
    "guard":   dict(body="#2b3a67", head="#ffffff", shoe="#222222", cap="#1d2747", badge=True),
    "cashier": dict(body="#f08c00", head="#ffffff", shoe="#333333", hair="#5c3b1e"),
    "granny":  dict(body="#9c36b5", head="#ffffff", shoe="#444444", hair="#c9c9c9", bun=True),
    "guy":     dict(body="#fab005", head="#ffffff", shoe="#1c7ed6", phones=True),
    "woman":   dict(body="#1098ad", head="#ffffff", shoe="#333333", hair="#2b2b2b"),
    "zombie":  dict(body="#6b5b4b", head="#9bb48a", shoe="#3a3a3a", zombie=True),
    "tema":    dict(body="#f76707", head="#ffffff", shoe="#f1f3f5", cap="#1c7ed6"),
    "sci":     dict(body="#f8f9fa", head="#ffffff", shoe="#495057", hair="#343a40", glasses=True, coat=True),
    "vetrova": dict(body="#f8f9fa", head="#ffffff", shoe="#862e9c", hair="#495057", bun=True, glasses=True, coat=True),
    "igor":    dict(body="#f8f9fa", head="#ffffff", shoe="#495057", hair="#8d5524", coat=True),
    "zigor":   dict(body="#f8f9fa", head="#9bb48a", shoe="#495057", hair="#8d5524", coat=True, zombie=True),
    "palych":  dict(body="#6b5b4b", head="#ffffff", shoe="#3a3a3a", hair="#adb5bd"),
    "zwoman":  dict(body="#c2255c", head="#9bb48a", shoe="#333333", hair="#2b2b2b", zombie=True),
    "doctor":  dict(body="#38d9a9", head="#ffffff", shoe="#333333", hair="#343a40"),
    "mira":    dict(body="#f8f9fa", head="#ffffff", shoe="#c2255c", hair="#1a1a1a", glasses=True, coat=True),
    "zgranny": dict(body="#9c36b5", head="#9bb48a", shoe="#444444", hair="#c9c9c9", bun=True, zombie=True),
    "zguard":  dict(body="#2b3a67", head="#9bb48a", shoe="#222222", cap="#1d2747", zombie=True, badge=True),
}

def pose_angles(pose, ph):
    """angles from vertical-down, positive = forward (facing dir). returns dict"""
    A = dict(th1=0.08, sh1=0.0, th2=-0.08, sh2=0.0, ua1=0.18, la1=0.1, ua2=-0.12, la2=-0.05,
             lean=0.0, bob=0.0, tilt=0.0, crouch=0.0)
    s = math.sin(ph)
    if pose == "walk":
        A.update(th1=0.42*s, th2=-0.42*s, sh1=-0.35*max(0, -s), sh2=-0.35*max(0, s),
                 ua1=-0.35*s, ua2=0.35*s, la1=0.3, la2=0.3, bob=abs(math.cos(ph))*6, lean=0.05)
    elif pose == "tiptoe":
        s = math.sin(ph*0.7)
        A.update(th1=0.25*s, th2=-0.25*s, sh1=-0.5*max(0, -s), sh2=-0.5*max(0, s),
                 ua1=0.9, la1=1.4, ua2=0.7, la2=1.6, bob=abs(math.cos(ph*0.7))*4, lean=0.15, crouch=18)
    elif pose == "run":
        A.update(th1=0.8*s, th2=-0.8*s, sh1=-0.9*max(0, -s)-0.2, sh2=-0.9*max(0, s)-0.2,
                 ua1=-0.9*s, ua2=0.9*s, la1=1.2, la2=1.2, bob=abs(math.cos(ph))*12, lean=0.25)
    elif pose == "zwalk":
        s = math.sin(ph*0.6)
        jerk = 0.08*math.sin(ph*3.1)
        A.update(th1=0.3*s, th2=-0.3*s, sh1=-0.2*max(0, -s), sh2=-0.15*max(0, s),
                 ua1=1.45+jerk, la1=0.05, ua2=1.3-jerk, la2=0.1, lean=0.12+jerk, tilt=0.35+jerk*2,
                 bob=abs(math.cos(ph*0.6))*5)
    elif pose == "zstand":
        A.update(ua1=1.4, la1=0.05, ua2=1.25, la2=0.1, lean=0.1, tilt=0.3+0.05*math.sin(ph))
    elif pose == "freeze":
        tr = 0.02*math.sin(ph*9)
        A.update(th1=0.12, th2=-0.12, ua1=0.25+tr, la1=0.6, ua2=-0.25-tr, la2=-0.6, bob=0)
    elif pose == "scared":
        tr = 0.03*math.sin(ph*11)
        A.update(th1=0.15, th2=-0.18, ua1=2.3+tr, la1=2.9, ua2=2.1-tr, la2=2.8, lean=-0.12)
    elif pose == "crouch":
        A.update(th1=1.3, sh1=-1.4, th2=1.1, sh2=-1.6, ua1=1.0, la1=1.8, ua2=0.8, la2=1.9,
                 crouch=70, lean=0.25)
    elif pose == "sit":   # sitting on floor, knees up
        A.update(th1=1.95, sh1=-1.6, th2=1.8, sh2=-1.5, ua1=0.9, la1=0.9, ua2=0.7, la2=0.9,
                 lean=-0.08)
    elif pose == "hug":   # sitting hugging knees
        A.update(th1=2.15, sh1=-1.95, th2=2.05, sh2=-1.9, ua1=1.25, la1=0.45, ua2=1.15, la2=0.5,
                 lean=0.12)
    elif pose == "phone":
        A.update(ua1=0.5, la1=2.4, ua2=-0.1, la2=0.0, tilt=0.25)
    elif pose == "reach":
        A.update(ua1=1.4, la1=1.4, ua2=0.1, la2=0.2, lean=0.05)
    elif pose == "carry":
        A.update(th1=0.3*s, th2=-0.3*s, sh1=-0.3*max(0, -s), sh2=-0.3*max(0, s),
                 ua1=0.6, la1=1.6, ua2=0.5, la2=1.7, bob=abs(math.cos(ph))*5)
    elif pose == "wave":
        A.update(ua1=2.6, la1=2.6+0.5*math.sin(ph*4), ua2=-0.1, la2=-0.05)
    elif pose == "point":
        A.update(ua1=1.55, la1=1.55, ua2=-0.1, la2=0.0)
    elif pose == "think":
        A.update(ua1=0.6, la1=2.7, ua2=0.9, la2=1.6, tilt=-0.12)
    elif pose == "lie":
        pass
    elif pose == "arms_up":
        A.update(ua1=2.8, la1=2.9, ua2=2.7, la2=2.9)
    elif pose == "breathe":
        b = 0.5+0.5*math.sin(ph*0.6)
        A.update(th1=1.95, sh1=-1.6, th2=1.8, sh2=-1.5, ua1=0.5, la1=1.6, ua2=0.4, la2=1.5,
                 lean=-0.08-0.05*b)
    return A

def draw_face(ctx, hx, hy, r, face, f, kind, ph):
    k = KINDS[kind]
    z = k.get("zombie")
    ex = r*0.36; ey = -r*0.02
    lx, rx = hx + f*r*0.18 - ex, hx + f*r*0.18 + ex
    eyr = r*0.32
    sq = {"scared": 1.25, "shock": 1.35, "sleepy": 0.35, "happy": 0.9}.get(face, 1.0)
    blink = 1.0
    if not z and (ph % 5.3) < 0.13:
        blink = 0.1
    for exx in (lx, rx):
        ctx.save()
        ctx.translate(exx, hy+ey)
        ctx.scale(1, sq*blink)
        ctx.arc(0, 0, eyr, 0, 2*math.pi)
        ctx.restore()
        if z:
            setc(ctx, "#2b2f26"); ctx.fill()
        else:
            setc(ctx, "#ffffff"); ctx.fill_preserve() if False else ctx.fill()
            ctx.save(); ctx.translate(exx, hy+ey); ctx.scale(1, sq*blink)
            ctx.arc(0, 0, eyr, 0, 2*math.pi); ctx.restore()
            ctx.set_line_width(r*0.06); setc(ctx, "#1a1a1a"); ctx.stroke()
        # pupil
        pr = eyr*(0.38 if face not in ("shock", "scared") else 0.26)
        if z:
            pr = eyr*0.22
        px = exx + f*eyr*0.3
        if blink > 0.5:
            ctx.arc(px, hy+ey, pr, 0, 2*math.pi)
            setc(ctx, "#f1f3c4" if z else "#111111"); ctx.fill()
    # eyebrows
    if not z:
        bw = r*0.3; by = hy+ey - eyr*sq - r*0.12
        ang = {"scared": -0.35, "worried": -0.3, "shock": -0.05, "determined": 0.35,
               "angry": 0.45, "happy": -0.1, "neutral": 0.0, "sleepy": 0.0, "think": 0.2}.get(face, 0)
        for i, exx in enumerate((lx, rx)):
            sgn = -1 if i == 0 else 1
            a = ang*sgn
            dy = -r*0.12 if face in ("shock", "scared") else 0
            line(ctx, exx-bw/2*math.cos(a), by+dy+bw/2*math.sin(a), exx+bw/2*math.cos(a), by+dy-bw/2*math.sin(a),
                 r*0.09, "#1a1a1a")
    # mouth
    mx = hx + f*r*0.18; my = hy + r*0.48
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if z:
        ctx.move_to(mx-r*0.3, my)
        for i in range(1, 7):
            ctx.line_to(mx-r*0.3+i*r*0.1, my + (r*0.07 if i % 2 else -r*0.05))
        ctx.set_line_width(r*0.07); setc(ctx, "#2b2f26"); ctx.stroke()
        return
    if face in ("happy",):
        ctx.arc(mx, my-r*0.12, r*0.24, 0.15*math.pi, 0.85*math.pi)
        ctx.set_line_width(r*0.08); setc(ctx, "#1a1a1a"); ctx.stroke()
    elif face in ("shock", "scared"):
        ctx.save(); ctx.translate(mx, my+r*0.02); ctx.scale(0.8, 1.15 if face == "shock" else 0.8)
        ctx.arc(0, 0, r*0.15, 0, 2*math.pi); ctx.restore()
        setc(ctx, "#3b1c1c"); ctx.fill()
    elif face in ("worried",):
        ctx.arc(mx, my+r*0.16, r*0.2, 1.2*math.pi, 1.8*math.pi)
        ctx.set_line_width(r*0.08); setc(ctx, "#1a1a1a"); ctx.stroke()
    elif face == "determined":
        line(ctx, mx-r*0.18, my, mx+r*0.18, my-r*0.03, r*0.08, "#1a1a1a")
    elif face == "sleepy":
        line(ctx, mx-r*0.12, my, mx+r*0.12, my, r*0.07, "#1a1a1a")
    elif face == "shh":
        ctx.arc(mx, my, r*0.07, 0, 2*math.pi); setc(ctx, "#3b1c1c"); ctx.fill()
    else:
        ctx.arc(mx, my-r*0.05, r*0.16, 0.2*math.pi, 0.8*math.pi)
        ctx.set_line_width(r*0.08); setc(ctx, "#1a1a1a"); ctx.stroke()

def person(ctx, x, yf, s=1.0, kind="niko", pose="stand", face="neutral", f=1, ph=0.0, hold=None, rot=0.0):
    """x,yf = feet position. s = scale (1.0 ~ 330px tall)."""
    k = KINDS[kind]
    A = pose_angles(pose, ph)
    ctx.save()
    if rot:
        ctx.translate(x, yf); ctx.rotate(rot); ctx.translate(-x, -yf)
    L1, L2 = 78*s, 74*s      # thigh, shin
    T = 112*s                # torso
    U1, U2 = 60*s, 56*s      # arms
    R = 50*s                 # head radius
    lw = 9*s
    def fdy(a1, a2):
        return math.cos(a1)*L1 + math.cos(a1+a2)*L2
    drop_ = max(fdy(A["th1"], A["sh1"]), fdy(A["th2"], A["sh2"]), 12*s)
    hipx, hipy = x, yf - drop_ - A["bob"]*s*0.5
    lean = A["lean"]
    shx = hipx + f*math.sin(lean)*T
    shy = hipy - math.cos(lean)*T

    def limb(px, py, a1, a2, l1, l2):
        kx = px + f*math.sin(a1)*l1; ky = py + math.cos(a1)*l1
        ex = kx + f*math.sin(a1+a2)*l2 if False else kx + f*math.sin(a2+a1*0+a1)*0
        a2t = a1 + a2
        ex = kx + f*math.sin(a2t)*l2; ey = ky + math.cos(a2t)*l2
        return kx, ky, ex, ey

    # back leg, back arm first
    legs = [(A["th2"], A["sh2"]), (A["th1"], A["sh1"])]
    arms = [(A["ua2"], A["la2"]), (A["ua1"], A["la1"])]
    feet = []
    def draw_legs():
        feet = []
        for i, (a1, a2) in enumerate(legs):
            kx, ky, ex, ey = limb(hipx, hipy, a1, a2, L1, L2)
            col = "#1a1a1a" if i == 1 else "#333333"
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_width(lw*1.4)
            setc(ctx, col)
            ctx.move_to(hipx, hipy); ctx.line_to(kx, ky); ctx.line_to(ex, ey); ctx.stroke()
            feet.append((ex, ey, i))
        for ex, ey, i in feet:
            shoe(ex, ey, i)
    def shoe(ex, ey, i):
        ctx.save(); ctx.translate(ex + f*12*s, ey+2*s)
        ctx.scale(1, 0.55)
        ctx.arc(0, 0, 22*s, 0, 2*math.pi); ctx.restore()
        setc(ctx, k["shoe"]); ctx.fill_preserve()
        ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        if kind == "niko":
            line(ctx, ex-6*s+f*10*s, ey+9*s, ex+f*34*s, ey+9*s, 4*s, "#ffffff")
    seated = pose in ("sit", "hug", "breathe")
    if not seated:
        draw_legs()

    def arm(a1, a2, back):
        kx, ky, ex, ey = limb(shx, shy+10*s, math.pi - (math.pi - a1) if False else a1, a2, U1, U2)
        ctx.set_line_width(lw*1.2)
        setc(ctx, "#333333" if back else "#1a1a1a")
        ctx.move_to(shx, shy+10*s); ctx.line_to(kx, ky); ctx.line_to(ex, ey); ctx.stroke()
        # sleeve
        sx = shx + (kx-shx)*0.55; sy = shy+10*s + (ky-shy-10*s)*0.55
        ctx.set_line_width(lw*3.0)
        setc(ctx, k["body"])
        ctx.move_to(shx, shy+10*s); ctx.line_to(sx, sy); ctx.stroke()
        ctx.arc(ex, ey, 7*s, 0, 2*math.pi); setc(ctx, "#1a1a1a"); ctx.fill()
        return ex, ey
    hb = arm(*arms[0], True)
    # torso capsule
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(58*s)
    setc(ctx, "#1a1a1a")
    ctx.move_to(hipx, hipy-8*s); ctx.line_to(shx, shy+16*s); ctx.stroke()
    ctx.set_line_width(52*s)
    setc(ctx, k["body"])
    ctx.move_to(hipx, hipy-8*s); ctx.line_to(shx, shy+16*s); ctx.stroke()
    if k.get("zombie"):
        # torn spots
        for (dx, dy) in ((-8, 30), (6, 70)):
            ctx.arc(lerp(shx, hipx, dy/112)+dx*s, shy+dy*s, 6*s, 0, 2*math.pi)
            setc(ctx, "#3b2f25"); ctx.fill()
        ctx.arc(lerp(shx, hipx, 0.6)-f*4*s, lerp(shy, hipy, 0.6), 5*s, 0, 2*math.pi)
        setc(ctx, "#8a1c1c"); ctx.fill()
    if seated:
        draw_legs()
    if kind == "niko":
        # hoodie pocket + strings
        line(ctx, shx-6*s, shy+22*s, shx-8*s, shy+48*s, 3*s, "#ffffff")
        line(ctx, shx+6*s, shy+22*s, shx+4*s, shy+48*s, 3*s, "#ffffff")
    if k.get("coat"):
        ctx.set_line_width(52*s); setc(ctx, "#1a1a1a", 0.0)
        line(ctx, shx, shy+20*s, hipx, hipy-4*s, 3*s, "#adb5bd")
        rrect(ctx, lerp(shx, hipx, 0.6) + f*4*s, lerp(shy, hipy, 0.6), 16*s, 14*s, 2*s); setc(ctx, "#adb5bd"); ctx.fill()
        rrect(ctx, shx + f*6*s - 9*s, shy+30*s, 18*s, 24*s, 3*s); setc(ctx, "#4dabf7"); ctx.fill()
    if kind == "tema":
        line(ctx, shx-4*s, shy+24*s, shx-4*s, shy+46*s, 3*s, "#ffffff")
    if k.get("badge"):
        ctx.arc(shx+f*8*s, shy+38*s, 7*s, 0, 2*math.pi); setc(ctx, "#ffd43b"); ctx.fill()
    if kind == "cashier":
        rrect(ctx, shx-14*s, shy+30*s, 28*s, 14*s, 3*s); setc(ctx, "#ffffff"); ctx.fill()
    # head
    hx = shx + f*math.sin(lean+A["tilt"]*0.3)*(R+6*s)
    hy = shy - R*0.95
    ctx.save()
    ctx.translate(hx, hy); ctx.rotate(f*A["tilt"]*0.35); ctx.translate(-hx, -hy)
    if k.get("bun"):
        ctx.arc(hx - f*R*0.55, hy - R*0.75, R*0.38, 0, 2*math.pi); setc(ctx, k["hair"]); ctx.fill()
    ctx.arc(hx, hy, R, 0, 2*math.pi)
    setc(ctx, k["head"]); ctx.fill_preserve()
    ctx.set_line_width(5*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    if k.get("hair"):
        ctx.arc(hx, hy, R*1.0, math.pi*1.05, math.pi*1.95)
        ctx.close_path(); setc(ctx, k["hair"]); ctx.fill()
        ctx.arc(hx - f*R*0.75, hy - R*0.05, R*0.28, 0, 2*math.pi); setc(ctx, k["hair"]); ctx.fill()
    draw_face(ctx, hx, hy, R, face, f, kind, ph)
    if k.get("glasses"):
        for exx in (hx + f*R*0.18 - R*0.36, hx + f*R*0.18 + R*0.36):
            ctx.arc(exx, hy - R*0.02, R*0.38, 0, 2*math.pi)
            ctx.set_line_width(4*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        line(ctx, hx + f*R*0.18 - R*0.0, hy - R*0.05, hx + f*R*0.18, hy - R*0.05, 4*s, "#1a1a1a")
    if k.get("cap"):
        ctx.arc(hx, hy - R*0.18, R*1.02, math.pi*1.04, math.pi*1.96)
        ctx.close_path(); setc(ctx, k["cap"]); ctx.fill_preserve()
        ctx.set_line_width(4*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        # visor
        ctx.save(); ctx.translate(hx + f*R*0.95, hy - R*0.28); ctx.scale(1, 0.28)
        ctx.arc(0, 0, R*0.6, 0, 2*math.pi); ctx.restore()
        setc(ctx, k["cap"]); ctx.fill_preserve(); ctx.set_line_width(4*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        ctx.arc(hx, hy - R*1.18, R*0.1, 0, 2*math.pi); setc(ctx, k["cap"]); ctx.fill()
    if k.get("phones"):
        ctx.arc(hx, hy, R*1.12, math.pi*1.1, math.pi*1.9)
        ctx.set_line_width(7*s); setc(ctx, "#222222"); ctx.stroke()
        rrect(ctx, hx - f*R*0.2 - 12*s, hy - 16*s, 24*s, 34*s, 8*s); setc(ctx, "#222222"); ctx.fill()
    ctx.restore()
    hf = arm(*arms[1], False)
    if hold:
        draw_held(ctx, hold, hf[0], hf[1], s, f)
    ctx.restore()
    return dict(head=(hx, hy), hand=hf, hand_back=hb, R=R)

def draw_held(ctx, what, x, y, s, f):
    if what == "phone":
        rrect(ctx, x-14*s, y-36*s, 28*s, 50*s, 6*s); setc(ctx, "#1a1a1a"); ctx.fill()
        rrect(ctx, x-10*s, y-31*s, 20*s, 38*s, 3*s); setc(ctx, "#74c0fc"); ctx.fill()
    elif what == "phone_off":
        rrect(ctx, x-14*s, y-36*s, 28*s, 50*s, 6*s); setc(ctx, "#1a1a1a"); ctx.fill()
    elif what == "milk":
        milk(ctx, x, y-10*s, s*0.9)
    elif what == "bottles":
        for i in range(3):
            bottle(ctx, x + (i-1)*20*s, y+10*s, s*0.6)
    elif what == "honey":
        honey_jar(ctx, x, y-6*s, s*0.6)
    elif what == "vial":
        vial(ctx, x, y-14*s, s*0.8)
    elif what == "syringe":
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.6*f)
        rrect(ctx, -8*s, -50*s, 16*s, 50*s, 3*s); setc(ctx, "#e7f5ff"); ctx.fill_preserve()
        ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        rrect(ctx, -6*s, -30*s, 12*s, 28*s, 2*s); setc(ctx, "#94d82d"); ctx.fill()
        line(ctx, 0, -50*s, 0, -72*s, 2*s, "#868e96")
        ctx.restore()
    elif what == "bandage":
        ctx.arc(x, y, 14*s, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill_preserve()
        ctx.set_line_width(3*s); setc(ctx, "#c92a2a"); ctx.stroke()
    elif what == "box":
        rrect(ctx, x-50*s, y-60*s, 100*s, 70*s, 6*s); setc(ctx, "#d9a066"); ctx.fill_preserve()
        ctx.set_line_width(4*s); setc(ctx, "#7a5530"); ctx.stroke()
        line(ctx, x, y-60*s, x, y-40*s, 8*s, "#b07a45")
    elif what == "cheese":
        ctx.move_to(x-20*s, y); ctx.line_to(x+20*s, y); ctx.line_to(x+20*s, y-22*s); ctx.close_path()
        setc(ctx, "#ffd43b"); ctx.fill_preserve(); ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    elif what == "mop":
        line(ctx, x, y-120*s, x+f*20*s, y+150*s, 7*s, "#9c6644")
        for i in range(7):
            line(ctx, x+f*20*s, y+150*s, x+f*(20+(i-3)*9)*s, y+200*s, 6*s, "#dee2e6")
    elif what == "soap":
        rrect(ctx, x-24*s, y-16*s, 48*s, 30*s, 10*s); setc(ctx, "#ffc9de"); ctx.fill_preserve()
        ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    elif what == "diary":
        rrect(ctx, x-30*s, y-40*s, 60*s, 80*s, 6*s); setc(ctx, "#7f4f24"); ctx.fill_preserve()
        ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        rrect(ctx, x-16*s, y-24*s, 36*s, 18*s, 3*s); setc(ctx, "#f8f1e3"); ctx.fill()
    elif what == "tape":
        ctx.arc(x, y, 18*s, 0, 2*math.pi); setc(ctx, "#c9a227"); ctx.fill_preserve(); ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        ctx.arc(x, y, 8*s, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill()
    elif what == "keycard":
        rrect(ctx, x-22*s, y-30*s, 44*s, 60*s, 6*s); setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        rrect(ctx, x-22*s, y-30*s, 44*s, 16*s, 4*s); setc(ctx, "#2b8a3e"); ctx.fill()
    elif what == "jerry":
        rrect(ctx, x-34*s, y-10*s, 68*s, 80*s, 8*s); setc(ctx, "#e03131"); ctx.fill_preserve(); ctx.set_line_width(4*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        line(ctx, x-10*s, y-10*s, x+20*s, y-24*s, 8*s, "#1a1a1a")
    elif what == "clock":
        ctx.arc(x, y, 26*s, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill_preserve(); ctx.set_line_width(4*s); setc(ctx, "#1a1a1a"); ctx.stroke()
        line(ctx, x, y, x, y-16*s, 4*s, "#1a1a1a"); line(ctx, x, y, x+12*s, y, 4*s, "#1a1a1a")
    elif what == "can":
        tin(ctx, x, y, s*0.5)

def milk(ctx, x, y, s):
    ctx.move_to(x-22*s, y-20*s); ctx.line_to(x-22*s, y+40*s); ctx.line_to(x+22*s, y+40*s)
    ctx.line_to(x+22*s, y-20*s); ctx.line_to(x, y-42*s); ctx.close_path()
    setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, x-22*s, y, 44*s, 18*s, 2*s); setc(ctx, "#4dabf7"); ctx.fill()

def bottle(ctx, x, y, s, col="#74c0fc"):
    rrect(ctx, x-16*s, y-70*s, 32*s, 80*s, 10*s); setc(ctx, col, 0.9); ctx.fill_preserve()
    ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, x-7*s, y-86*s, 14*s, 18*s, 3*s); setc(ctx, "#1c7ed6"); ctx.fill()
    rrect(ctx, x-16*s, y-45*s, 32*s, 18*s, 2*s); setc(ctx, "#ffffff"); ctx.fill()

def honey_jar(ctx, x, y, s):
    rrect(ctx, x-30*s, y-40*s, 60*s, 70*s, 14*s); setc(ctx, "#f59f00"); ctx.fill_preserve()
    ctx.set_line_width(4*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, x-33*s, y-56*s, 66*s, 18*s, 5*s); setc(ctx, "#e8590c"); ctx.fill_preserve()
    ctx.set_line_width(4*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, x-20*s, y-20*s, 40*s, 26*s, 4*s); setc(ctx, "#fff3bf"); ctx.fill()

def tin(ctx, x, y, s, col="#c92a2a"):
    rrect(ctx, x-26*s, y-60*s, 52*s, 60*s, 6*s); setc(ctx, "#adb5bd"); ctx.fill_preserve()
    ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, x-26*s, y-46*s, 52*s, 32*s, 2*s); setc(ctx, col); ctx.fill()

# ---------------------------------------------------------------- background pieces
def shelf_unit(ctx, x, y, w, h, rng, theme="mixed"):
    rrect(ctx, x, y, w, h, 6); setc(ctx, "#ced4da"); ctx.fill()
    rrect(ctx, x, y, w, h, 6); ctx.set_line_width(4); setc(ctx, "#495057"); ctx.stroke()
    rows = 4
    rh = h/rows
    pal = {"mixed": ["#e03131", "#f08c00", "#fab005", "#37b24d", "#1c7ed6", "#ae3ec9", "#f783ac", "#20c997"],
           "water": ["#74c0fc", "#a5d8ff", "#4dabf7", "#d0ebff"],
           "chem":  ["#ffffff", "#ffd8a8", "#b2f2bb", "#a5d8ff", "#eebefa"],
           "cans":  ["#c92a2a", "#f08c00", "#2f9e44", "#e8590c"]}[theme]
    for r in range(rows):
        sy = y + (r+1)*rh
        xx = x+10
        while xx < x+w-30:
            if theme == "water":
                bw = 30; bh = rh*0.8
                rrect(ctx, xx, sy-bh-6, bw, bh, 8); setc(ctx, rng.choice(pal), 0.95); ctx.fill_preserve()
                ctx.set_line_width(2); setc(ctx, "#1864ab"); ctx.stroke()
                rrect(ctx, xx+9, sy-bh-18, 12, 14, 3); setc(ctx, "#1c7ed6"); ctx.fill()
                xx += bw+6
            elif theme == "cans":
                bw = 38; bh = rh*0.42
                for st in range(2):
                    rrect(ctx, xx, sy-6-(st+1)*bh, bw, bh-3, 4); setc(ctx, "#adb5bd"); ctx.fill()
                    rrect(ctx, xx, sy-6-(st+1)*bh+bh*0.25, bw, bh*0.45, 1); setc(ctx, rng.choice(pal)); ctx.fill()
                xx += bw+5
            else:
                bw = rng.randint(28, 58); bh = rh*rng.uniform(0.5, 0.82)
                rrect(ctx, xx, sy-bh-6, bw, bh, 4); setc(ctx, rng.choice(pal)); ctx.fill_preserve()
                ctx.set_line_width(2); setc(ctx, "#343a40"); ctx.stroke()
                rrect(ctx, xx+5, sy-bh*0.6-6, bw-10, bh*0.25, 2); setc(ctx, "#ffffff", 0.7); ctx.fill()
                xx += bw+5
        # shelf board
        rrect(ctx, x-4, sy-8, w+8, 14, 3); setc(ctx, "#868e96"); ctx.fill()
        # price tags
        for px in range(int(x)+30, int(x+w)-40, 120):
            rrect(ctx, px, sy-4, 36, 18, 2); setc(ctx, "#ffe066"); ctx.fill()

def store_wall(ctx, rng, dark=False):
    g = cairo.LinearGradient(0, 0, 0, FLOOR)
    g.add_color_stop_rgba(0, *rgb("#e9ecef")); g.add_color_stop_rgba(1, *rgb("#dee2e6"))
    ctx.rectangle(0, 0, W, FLOOR); ctx.set_source(g); ctx.fill()
    # ceiling lamps
    for lx in range(140, W, 420):
        rrect(ctx, lx, 30, 240, 26, 10); setc(ctx, "#fff9db"); ctx.fill_preserve()
        ctx.set_line_width(3); setc(ctx, "#adb5bd"); ctx.stroke()
    # floor
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#c3b9a5"); ctx.fill()
    for i in range(0, W, 120):
        line(ctx, i, FLOOR, i-200, H, 2, "#a89f8b")
    for j, yy in enumerate((FLOOR+40, FLOOR+100, FLOOR+180)):
        line(ctx, 0, yy, W, yy, 2, "#a89f8b")
    line(ctx, 0, FLOOR, W, FLOOR, 6, "#868e96")

def sign(ctx, x, y, label, col="#e03131"):
    font(ctx, 34, "Inter Black")
    w = text_w(ctx, label) + 50
    line(ctx, x-w/3, 0, x-w/3, y, 3, "#868e96"); line(ctx, x+w/3, 0, x+w/3, y, 3, "#868e96")
    rrect(ctx, x-w/2, y, w, 60, 10); setc(ctx, col); ctx.fill()
    text(ctx, label, x, y+43, 34, "#ffffff")

def bg_aisle(ctx, theme="mixed", label="GROCERY", seed=1):
    rng = random.Random(seed)
    store_wall(ctx, rng)
    sign(ctx, W/2, 92, label)
    for i, x in enumerate((-80, 560, 1200)):
        shelf_unit(ctx, x+40, 250, 600, FLOOR-250, rng, theme)

def bg_entrance(ctx):
    rng = random.Random(3)
    store_wall(ctx, rng)
    # glass doors region
    gx, gy, gw, gh = 620, 210, 860, FLOOR-210
    g = cairo.LinearGradient(0, gy, 0, gy+gh)
    g.add_color_stop_rgba(0, *rgb("#0b1736")); g.add_color_stop_rgba(1, *rgb("#26345c"))
    ctx.rectangle(gx, gy, gw, gh); ctx.set_source(g); ctx.fill()
    # parking outside: lamp, car
    line(ctx, gx+120, gy+gh, gx+120, gy+120, 8, "#495057")
    ctx.arc(gx+150, gy+120, 26, 0, 2*math.pi); setc(ctx, "#ffe066"); ctx.fill()
    rg = cairo.RadialGradient(gx+150, gy+130, 10, gx+150, gy+200, 260)
    rg.add_color_stop_rgba(0, *rgb("#ffe066", 0.35)); rg.add_color_stop_rgba(1, *rgb("#ffe066", 0))
    ctx.rectangle(gx, gy, gw, gh); ctx.set_source(rg); ctx.fill()
    # car silhouette
    rrect(ctx, gx+480, gy+gh-120, 300, 80, 24); setc(ctx, "#101a33"); ctx.fill()
    rrect(ctx, gx+540, gy+gh-170, 170, 70, 28); setc(ctx, "#101a33"); ctx.fill()
    ctx.rectangle(gx, gy+gh-30, gw, 30); setc(ctx, "#3d4560"); ctx.fill()
    # door frames
    ctx.set_line_width(16); setc(ctx, "#868e96")
    ctx.rectangle(gx, gy, gw, gh); ctx.stroke()
    line(ctx, gx+gw/2, gy, gx+gw/2, gy+gh, 12, "#868e96")
    # glass reflections
    for ox in (60, 480):
        ctx.move_to(gx+ox, gy+gh-40); ctx.line_to(gx+ox+80, gy+40); ctx.line_to(gx+ox+120, gy+40)
        ctx.line_to(gx+ox+40, gy+gh-40); ctx.close_path(); setc(ctx, "#ffffff", 0.07); ctx.fill()
    # shutter box on top
    rrect(ctx, gx-30, gy-50, gw+60, 50, 6); setc(ctx, "#495057"); ctx.fill()
    text(ctx, "ENTRANCE", gx+gw/2, gy-12, 30, "#ffe066")
    # checkout on the left
    rrect(ctx, 80, FLOOR-170, 420, 170, 10); setc(ctx, "#495057"); ctx.fill()
    rrect(ctx, 80, FLOOR-190, 420, 30, 8); setc(ctx, "#343a40"); ctx.fill()
    rrect(ctx, 380, FLOOR-260, 90, 70, 8); setc(ctx, "#212529"); ctx.fill()
    # a shelf on the right
    shelf_unit(ctx, 1560, 300, 330, FLOOR-300, rng, "mixed")

def bg_checkout(ctx):
    rng = random.Random(5)
    store_wall(ctx, rng)
    shelf_unit(ctx, 60, 300, 520, FLOOR-300, rng, "mixed")
    shelf_unit(ctx, 1380, 300, 520, FLOOR-300, rng, "mixed")
    # counter
    rrect(ctx, 620, FLOOR-200, 700, 200, 12); setc(ctx, "#495057"); ctx.fill()
    rrect(ctx, 600, FLOOR-224, 740, 34, 10); setc(ctx, "#343a40"); ctx.fill()
    rrect(ctx, 1140, FLOOR-300, 110, 80, 8); setc(ctx, "#212529"); ctx.fill()
    rrect(ctx, 1152, FLOOR-290, 86, 50, 4); setc(ctx, "#40c057"); ctx.fill()
    text(ctx, "CHECKOUT 1", 970, FLOOR-120, 40, "#ffe066")
    # TV mount
    line(ctx, 960, 0, 960, 120, 10, "#495057")

TV = (640, 120, 640, 360)  # x,y,w,h of tv screen in checkout bg

def bg_storage(ctx):
    rng = random.Random(9)
    ctx.rectangle(0, 0, W, FLOOR); setc(ctx, "#cfc6b4"); ctx.fill()
    for yy in range(0, FLOOR, 90):
        line(ctx, 0, yy, W, yy, 2, "#bfb5a1")
    ctx.rectangle(0, FLOOR, W, H-FLOOR); setc(ctx, "#8d8576"); ctx.fill()
    line(ctx, 0, FLOOR, W, FLOOR, 6, "#5c564b")
    # bulb
    line(ctx, 960, 0, 960, 70, 4, "#333333")
    # metal shelving with boxes
    for sx in (120, 1000):
        for r in range(4):
            yy = 260 + r*150
            rrect(ctx, sx, yy, 520, 14, 3); setc(ctx, "#6c757d"); ctx.fill()
            bx = sx+10
            while bx < sx+480:
                bw = rng.randint(70, 130); bh = rng.randint(60, 120)
                rrect(ctx, bx, yy-bh, bw, bh, 4); setc(ctx, rng.choice(["#d9a066", "#c78b4f", "#e3b37b"])); ctx.fill_preserve()
                ctx.set_line_width(3); setc(ctx, "#7a5530"); ctx.stroke()
                line(ctx, bx+bw*0.5, yy-bh, bx+bw*0.5, yy-bh+bh*0.3, 6, "#b07a45")
                bx += bw+8
        line(ctx, sx+6, 200, sx+6, FLOOR, 10, "#495057"); line(ctx, sx+514, 200, sx+514, FLOOR, 10, "#495057")
    # door to hall (right side, at 1600)
    door(ctx, 1640, FLOOR)
    # emergency exit left (at 700)
    rrect(ctx, 690, FLOOR-430, 230, 430, 6); setc(ctx, "#5c7f67"); ctx.fill_preserve()
    ctx.set_line_width(6); setc(ctx, "#2b3d31"); ctx.stroke()
    rrect(ctx, 710, FLOOR-230, 190, 26, 6); setc(ctx, "#adb5bd"); ctx.fill()
    rrect(ctx, 730, FLOOR-500, 150, 54, 8); setc(ctx, "#2f9e44"); ctx.fill()
    text(ctx, "EXIT", 805, FLOOR-461, 30, "#ffffff")

def door(ctx, x, yf, w=240, h=460):
    rrect(ctx, x-14, yf-h-14, w+28, h+14, 6); setc(ctx, "#5c564b"); ctx.fill()
    rrect(ctx, x, yf-h, w, h, 4); setc(ctx, "#9c7a54"); ctx.fill_preserve()
    ctx.set_line_width(4); setc(ctx, "#5c4026"); ctx.stroke()
    rrect(ctx, x+30, yf-h+40, w-60, 150, 6); ctx.set_line_width(4); setc(ctx, "#7d5f3f"); ctx.stroke()
    rrect(ctx, x+30, yf-h+230, w-60, 190, 6); ctx.stroke()
    ctx.arc(x+30, yf-h*0.47, 14, 0, 2*math.pi); setc(ctx, "#ced4da"); ctx.fill()
    rrect(ctx, x+20, yf-h*0.47-6, 50, 12, 6); setc(ctx, "#adb5bd"); ctx.fill()

DOOR_HANDLE = (1640+30, FLOOR-460*0.47)

def bg_fridge(ctx):
    rng = random.Random(11)
    store_wall(ctx, rng)
    sign(ctx, W/2, 92, "DAIRY", "#1c7ed6")
    for i in range(5):
        x = 80 + i*360
        rrect(ctx, x, 230, 340, FLOOR-230, 10); setc(ctx, "#495057"); ctx.fill()
        rrect(ctx, x+14, 250, 312, FLOOR-280, 6); setc(ctx, "#d0ebff"); ctx.fill()
        for r in range(4):
            yy = 330 + r*140
            for j in range(5):
                milk(ctx, x+50+j*60, yy, 0.75) if (r+j+i) % 3 else tin(ctx, x+50+j*60, yy+30, 0.6, "#ffd43b")
            line(ctx, x+14, yy+38, x+326, yy+38, 5, "#adb5bd")
        rrect(ctx, x+150, 250, 40, FLOOR-280, 4); setc(ctx, "#ffffff", 0.18); ctx.fill()
        rrect(ctx, x+300, 500, 12, 120, 6); setc(ctx, "#adb5bd"); ctx.fill()

def bg_door_close(ctx):
    # close-up of storage door from inside
    ctx.rectangle(0, 0, W, H); setc(ctx, "#cfc6b4"); ctx.fill()
    for yy in range(0, H, 90):
        line(ctx, 0, yy, W, yy, 2, "#bfb5a1")
    x, w = 560, 800
    rrect(ctx, x-40, 40, w+80, H, 8); setc(ctx, "#5c564b"); ctx.fill()
    rrect(ctx, x, 80, w, H, 6); setc(ctx, "#9c7a54"); ctx.fill_preserve()
    ctx.set_line_width(8); setc(ctx, "#5c4026"); ctx.stroke()
    rrect(ctx, x+80, 160, w-160, 360, 10); ctx.set_line_width(8); setc(ctx, "#7d5f3f"); ctx.stroke()
    rrect(ctx, x+80, 600, w-160, 420, 10); ctx.stroke()
    ctx.arc(x+110, 560, 34, 0, 2*math.pi); setc(ctx, "#ced4da"); ctx.fill()
    rrect(ctx, x+90, 545, 150, 30, 15); setc(ctx, "#adb5bd"); ctx.fill()
    # gap under the door
    ctx.rectangle(x, H-24, w, 24); setc(ctx, "#1a1a1a"); ctx.fill()

CLOSE_HANDLE = (560+165, 560)

def bg_dark_grid(ctx):
    g = cairo.RadialGradient(W/2, H/2, 100, W/2, H/2, 1200)
    g.add_color_stop_rgba(0, *rgb("#17203a")); g.add_color_stop_rgba(1, *rgb("#070a14"))
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    for x in range(0, W, 80):
        line(ctx, x, 0, x, H, 1, "#1f2a48")
    for y in range(0, H, 80):
        line(ctx, 0, y, W, y, 1, "#1f2a48")

BGS = dict(aisle=lambda c: bg_aisle(c, "mixed", "GROCERY", 1),
           chem=lambda c: bg_aisle(c, "chem", "HOUSEHOLD", 2),
           water=lambda c: bg_aisle(c, "water", "WATER & DRINKS", 4),
           cans=lambda c: bg_aisle(c, "cans", "CANNED FOOD", 6),
           entrance=bg_entrance, checkout=bg_checkout, storage=bg_storage,
           fridge=bg_fridge, doorclose=bg_door_close, grid=bg_dark_grid)

_cache = {}
def get_bg(name):
    if name not in _cache:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(surf)
        BGS[name](c)
        _cache[name] = surf
    return _cache[name]

def paint_bg(ctx, name):
    ctx.set_source_surface(get_bg(name), 0, 0)
    ctx.paint()

# ---------------------------------------------------------------- lighting & fx
def darkness(ctx, amount, exit_glow=None, tint="#050816"):
    if amount <= 0:
        return
    setc(ctx, tint, amount)
    ctx.rectangle(-200, -200, W+400, H+400); ctx.fill()
    if exit_glow:
        x, y = exit_glow
        rg = cairo.RadialGradient(x, y, 10, x, y, 330)
        rg.add_color_stop_rgba(0, *rgb("#40c057", 0.45*amount)); rg.add_color_stop_rgba(1, *rgb("#40c057", 0))
        ctx.rectangle(x-400, y-400, 800, 800); ctx.set_source(rg); ctx.fill()
        rrect(ctx, x-80, y-28, 160, 56, 8); setc(ctx, "#2f9e44"); ctx.fill()
        text(ctx, "EXIT", x, y+12, 30, "#d3f9d8")

def vignette(ctx, strength=0.6, col="#000000"):
    rg = cairo.RadialGradient(W/2, H/2, H*0.35, W/2, H/2, H*0.95)
    rg.add_color_stop_rgba(0, *rgb(col, 0)); rg.add_color_stop_rgba(1, *rgb(col, strength))
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()

def tunnel(ctx, cx, cy, r, strength=0.95):
    rg = cairo.RadialGradient(cx, cy, r*0.6, cx, cy, r*1.4)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0, 0, 0, strength)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()

def red_flash(ctx, a):
    if a > 0:
        setc(ctx, "#e03131", a); ctx.rectangle(0, 0, W, H); ctx.fill()

def white_flash(ctx, a):
    if a > 0:
        setc(ctx, "#ffffff", a); ctx.rectangle(0, 0, W, H); ctx.fill()

def beam(ctx, x, y, ang, length=900, spread=0.32, a=0.5):
    ctx.move_to(x, y)
    ctx.line_to(x+math.cos(ang-spread)*length, y+math.sin(ang-spread)*length)
    ctx.line_to(x+math.cos(ang+spread)*length, y+math.sin(ang+spread)*length)
    ctx.close_path()
    lg = cairo.LinearGradient(x, y, x+math.cos(ang)*length, y+math.sin(ang)*length)
    lg.add_color_stop_rgba(0, *rgb("#fff3bf", a)); lg.add_color_stop_rgba(1, *rgb("#fff3bf", 0))
    ctx.set_source(lg); ctx.fill()

def sfx_text(ctx, s, x, y, size, t, col="#ffe066", rot=-0.08):
    """pop-in comic text, t in 0..1+"""
    k = back_out(clamp(t*3))
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    text(ctx, s, 0, size*0.35, size, col, "#1a1a1a", size*0.16)
    ctx.restore()

# ---------------------------------------------------------------- overlays
def clock_badge(ctx, s, t, label=None, big=False):
    k = back_out(clamp(t*2.5))
    if big:
        ctx.save(); ctx.translate(W/2, H*0.42); ctx.scale(k, k)
        rrect(ctx, -330, -120, 660, 220, 30); setc(ctx, "#0b0f1a", 0.92); ctx.fill_preserve()
        ctx.set_line_width(6); setc(ctx, "#e03131"); ctx.stroke()
        text(ctx, s, 0, 55, 150, "#ff6b6b", fam="Inter Black")
        if label:
            text(ctx, label, 0, 150, 44, "#ffffff", "#000000", 8)
        # blinking dot
        if int(t*2) % 2 == 0:
            ctx.arc(-290, -80, 14, 0, 2*math.pi); setc(ctx, "#e03131"); ctx.fill()
        ctx.restore()
    else:
        ctx.save(); ctx.translate(60, 50); ctx.scale(k, k)
        rrect(ctx, 0, 0, 230, 80, 16); setc(ctx, "#0b0f1a", 0.85); ctx.fill_preserve()
        ctx.set_line_width(4); setc(ctx, "#e03131"); ctx.stroke()
        ctx.arc(32, 40, 10, 0, 2*math.pi); setc(ctx, "#e03131" if int(t*2) % 2 == 0 else "#5c1a1a"); ctx.fill()
        text(ctx, s, 135, 58, 50, "#ff6b6b")
        ctx.restore()

def day_badge(ctx):
    rrect(ctx, W-250, 50, 190, 64, 14); setc(ctx, "#0b0f1a", 0.75); ctx.fill_preserve()
    ctx.set_line_width(3); setc(ctx, "#ffe066"); ctx.stroke()
    text(ctx, "DAY 1", W-155, 96, 36, "#ffe066")

def card(ctx, t, title, w=1300, h=720, y=None, col="#f8f1e3"):
    """draws a cream card popping in; returns (x0,y0,w,h,k) in screen space"""
    k = back_out(clamp(t*2.8))
    cx, cy = W/2, (y if y else H/2-40)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -w/2+10, -h/2+14, w, h, 34); setc(ctx, "#000000", 0.35); ctx.fill()
    rrect(ctx, -w/2, -h/2, w, h, 34); setc(ctx, col); ctx.fill_preserve()
    ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    if title:
        font(ctx, 58)
        tw = text_w(ctx, title) + 70
        rrect(ctx, -tw/2, -h/2-40, tw, 84, 20); setc(ctx, "#e03131"); ctx.fill_preserve()
        ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
        text(ctx, title, 0, -h/2+22, 58, "#ffffff")
    ctx.restore()
    return cx, cy, k

# ---------------------------------------------------------------- icons
def heart(ctx, x, y, s, col="#e03131"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 30)
    ctx.curve_to(-70, -20, -40, -80, 0, -45)
    ctx.curve_to(40, -80, 70, -20, 0, 30)
    ctx.close_path(); ctx.restore()
    setc(ctx, col); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()

def eye_icon(ctx, x, y, s, pupil=0.3):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s*0.6)
    ctx.arc(0, 0, 100, 0, 2*math.pi); ctx.restore()
    setc(ctx, "#ffffff"); ctx.fill_preserve(); ctx.set_line_width(7); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(x, y, 52*s, 0, 2*math.pi); setc(ctx, "#4c9a6a"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(x, y, 50*s*pupil+6*s, 0, 2*math.pi); setc(ctx, "#111111"); ctx.fill()
    ctx.arc(x-16*s, y-16*s, 9*s, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill()

def brain(ctx, x, y, s, col="#f783ac"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for (dx, dy, r) in ((-50, -10, 55), (0, -40, 58), (50, -10, 55), (-25, 30, 50), (30, 30, 50)):
        ctx.arc(dx, dy, r, 0, 2*math.pi); setc(ctx, col); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_width(6/s if s < 1 else 6); setc(ctx, "#a61e4d")
    ctx.move_to(0, -90); ctx.curve_to(10, -40, -10, 20, 0, 75); ctx.stroke()
    for (a, b) in ((-70, -30), (60, -20), (-50, 40), (50, 45)):
        ctx.arc(a, b, 22, 0.2, 2.4); ctx.stroke()
    ctx.restore()

def lungs(ctx, x, y, s):
    for sg in (-1, 1):
        ctx.save(); ctx.translate(x+sg*34*s, y); ctx.scale(s*0.7, s)
        ctx.arc(0, 0, 55, 0, 2*math.pi); ctx.restore()
        setc(ctx, "#ff8787"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    line(ctx, x, y-90*s, x, y-20*s, 12*s, "#1a1a1a")

def house(ctx, x, y, s):
    ctx.move_to(x-70*s, y); ctx.line_to(x, y-70*s); ctx.line_to(x+70*s, y); ctx.close_path()
    setc(ctx, "#e8590c"); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.rectangle(x-52*s, y, 104*s, 70*s); setc(ctx, "#ffd8a8"); ctx.fill_preserve(); ctx.stroke()
    ctx.rectangle(x-15*s, y+25*s, 30*s, 45*s); setc(ctx, "#8d5524"); ctx.fill()

def drop(ctx, x, y, s, col="#339af0"):
    ctx.move_to(x, y-70*s)
    ctx.curve_to(x+60*s, y, x+50*s, y+50*s, x, y+50*s)
    ctx.curve_to(x-50*s, y+50*s, x-60*s, y, x, y-70*s)
    setc(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()

def pyramid(ctx, x, y, s):
    ctx.move_to(x-140*s, y); ctx.line_to(x, y-130*s); ctx.line_to(x+140*s, y); ctx.close_path()
    setc(ctx, "#e9c46a"); ctx.fill_preserve(); ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.move_to(x, y-130*s); ctx.line_to(x+40*s, y); ctx.line_to(x+140*s, y); ctx.close_path()
    setc(ctx, "#c9a227"); ctx.fill()
    for i in range(1, 5):
        yy = y - i*26*s
        line(ctx, x-140*s+i*28*s, yy, x+140*s-i*28*s, yy, 3, "#8c6d1f")

def timer_ring(ctx, x, y, r, frac, label, col="#e03131", sub=None):
    ctx.arc(x, y, r, 0, 2*math.pi); setc(ctx, "#ffffff"); ctx.fill_preserve()
    ctx.set_line_width(8); setc(ctx, "#1a1a1a"); ctx.stroke()
    if frac > 0:
        ctx.set_line_width(r*0.22); setc(ctx, col)
        ctx.arc(x, y, r*0.82, -math.pi/2, -math.pi/2 + 2*math.pi*clamp(frac)); ctx.stroke()
    text(ctx, label, x, y+r*0.22, r*0.55, "#1a1a1a")
    if sub:
        text(ctx, sub, x, y+r+60, 40, "#1a1a1a")

def zzz(ctx, x, y, t):
    for i in range(3):
        tt = (t*0.7 + i/3) % 1
        text(ctx, "z", x+tt*60+i*10, y-tt*120, 40+i*12, "#4dabf7", "#1a1a1a", 6, alpha=1-tt)

def subscribe_button(ctx, x, y, k=1.0, pressed=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rrect(ctx, -270, -60, 540, 120, 60); setc(ctx, "#868e96" if pressed else "#e03131"); ctx.fill_preserve()
    ctx.set_line_width(6); setc(ctx, "#1a1a1a"); ctx.stroke()
    text(ctx, "SUBSCRIBE" if not pressed else "SUBSCRIBED", 0, 18, 50, "#ffffff")
    ctx.restore()


def vial(ctx, x, y, s, glow=True, label=True):
    if glow:
        rg = cairo.RadialGradient(x, y, 5, x, y, 70*s)
        rg.add_color_stop_rgba(0, *rgb("#94d82d", 0.45)); rg.add_color_stop_rgba(1, *rgb("#94d82d", 0))
        ctx.rectangle(x-80*s, y-80*s, 160*s, 160*s); ctx.set_source(rg); ctx.fill()
    rrect(ctx, x-18*s, y-30*s, 36*s, 56*s, 8*s); setc(ctx, "#e7f5ff", 0.9); ctx.fill_preserve()
    ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, x-15*s, y-8*s, 30*s, 31*s, 6*s); setc(ctx, "#94d82d"); ctx.fill()
    rrect(ctx, x-20*s, y-44*s, 40*s, 16*s, 4*s); setc(ctx, "#e03131"); ctx.fill_preserve()
    ctx.set_line_width(3*s); setc(ctx, "#1a1a1a"); ctx.stroke()

def rat(ctx, x, y, s, f=1, ph=0.0, evil=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(f*s, s)
    # tail
    ctx.move_to(-40, -8); ctx.curve_to(-80, -10, -90, 20+6*math.sin(ph*5), -120, 0)
    ctx.set_line_width(5); setc(ctx, "#f3a5b5"); ctx.stroke()
    ctx.save(); ctx.scale(1.0, 0.62); ctx.arc(0, -30, 46, 0, 2*math.pi); ctx.restore()
    setc(ctx, "#ced4da"); ctx.fill_preserve(); ctx.set_line_width(4); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.move_to(30, -38); ctx.line_to(72, -18); ctx.line_to(30, -4); ctx.close_path()
    setc(ctx, "#ced4da"); ctx.fill_preserve(); ctx.set_line_width(4); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(72, -18, 5, 0, 2*math.pi); setc(ctx, "#f783ac"); ctx.fill()
    ctx.arc(28, -44, 13, 0, 2*math.pi); setc(ctx, "#f3a5b5"); ctx.fill_preserve(); ctx.set_line_width(3); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.arc(46, -26, 5.5, 0, 2*math.pi); setc(ctx, "#e03131" if evil else "#111111"); ctx.fill()
    for lx in (-22, 22):
        line(ctx, lx, -8, lx + 4*math.sin(ph*12), 4, 4, "#1a1a1a")
    ctx.restore()

def cage(ctx, x, y, w=220, h=150, open_=0.0):
    rrect(ctx, x, y, w, h, 8); setc(ctx, "#e9ecef", 0.35); ctx.fill()
    ctx.set_line_width(4); setc(ctx, "#868e96")
    for gx in range(int(x)+12, int(x+w), 22):
        ctx.move_to(gx, y); ctx.line_to(gx, y+h); ctx.stroke()
    rrect(ctx, x, y, w, h, 8); ctx.set_line_width(6); setc(ctx, "#495057"); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.5*open_)
    rrect(ctx, 0, -10, w, 14, 4); setc(ctx, "#495057"); ctx.fill(); ctx.restore()
    rrect(ctx, x+w/2-26, y+h-26, 52, 20, 4); setc(ctx, "#ffd43b"); ctx.fill()

def van(ctx, x, y, s=1.0, f=1, ph=0.0, label="GenVita", col="#f8f9fa"):
    ctx.save(); ctx.translate(x, y); ctx.scale(f*s, s)
    rrect(ctx, -200, -170, 300, 150, 16); setc(ctx, col); ctx.fill_preserve()
    ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.move_to(100, -150); ctx.line_to(170, -110); ctx.line_to(190, -20); ctx.line_to(100, -20); ctx.close_path()
    setc(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    ctx.move_to(110, -138); ctx.line_to(160, -108); ctx.line_to(168, -80); ctx.line_to(110, -80); ctx.close_path()
    setc(ctx, "#74c0fc"); ctx.fill()
    ctx.restore()
    if label:
        ctx.save(); ctx.translate(x - f*50*s, y - 100*s); ctx.scale(s, s)
        text(ctx, label, 0, 12, 36, "#2b8a3e"); ctx.restore()
    for wx in (-130, 120):
        ctx.arc(x + f*wx*s, y - 18*s, 34*s, 0, 2*math.pi); setc(ctx, "#212529"); ctx.fill()
        ctx.arc(x + f*wx*s, y - 18*s, 14*s, 0, 2*math.pi); setc(ctx, "#adb5bd"); ctx.fill()
        line(ctx, x + f*wx*s, y-18*s, x + f*wx*s + 12*s*math.cos(ph*8), y - 18*s + 12*s*math.sin(ph*8), 4*s, "#495057")

def car(ctx, x, y, s=1.0, f=1, col="#1c7ed6"):
    ctx.save(); ctx.translate(x, y); ctx.scale(f*s, s)
    rrect(ctx, -180, -90, 360, 70, 22); setc(ctx, col); ctx.fill_preserve(); ctx.set_line_width(5); setc(ctx, "#1a1a1a"); ctx.stroke()
    rrect(ctx, -100, -150, 200, 70, 24); setc(ctx, col); ctx.fill_preserve(); ctx.stroke()
    rrect(ctx, -84, -138, 76, 50, 8); setc(ctx, "#a5d8ff"); ctx.fill()
    rrect(ctx, 8, -138, 76, 50, 8); setc(ctx, "#a5d8ff"); ctx.fill()
    for wx in (-110, 110):
        ctx.arc(wx, -18, 30, 0, 2*math.pi); setc(ctx, "#212529"); ctx.fill()
    ctx.restore()
