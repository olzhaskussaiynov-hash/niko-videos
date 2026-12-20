import sys, os, json, math, subprocess, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes2 import run
import scenes2
import pastel, cards7, glob, importlib, sys, re as _re
sys.path.insert(0, "/home/claude/work")
for _m in sorted(glob.glob("/home/claude/work/extra*.py"), key=lambda p: int(_re.findall(r"\d+", os.path.basename(p))[0])):
    importlib.import_module(os.path.basename(_m)[:-3])
from script import LINES
DAY = int(open("/home/claude/work/day.txt").read().strip())

FPS = 30
GAP = 0.15
EXTRA = {"hook_knock": 0.6, "scream": 0.5, "blackout": 0.8, "click": 0.4, "title_card": 0.8, "knock2": 0.6,
         "hook_voice": 0.4, "voice2": 0.6, "who": 0.8, "steps": 0.5, "clock_0213": 0.4, "comment": 1.0,
         "subscribe": 2.0, "wait_count": 0.8, "rule3_order": 0.6, "hook_question": 0.5, "dark_blind": 0.5,
         "shutter": 0.6, "cans_ring": 0.5}
LEAD = 0.25  # silence before first line

def _is(card, prefixes):
    if not card:
        return False
    return any(card == p or (card.startswith(p) and card[len(p):].rstrip("b").isdigit()) for p in prefixes)

def timeline(voice):
    durs = json.load(open(f"/home/claude/work/vo_{voice}/durs.json"))
    tl = []
    _day = [None]
    t = LEAD
    for i, ((txt, sc), d) in enumerate(zip(LINES, durs)):
        ex = 0.0
        if txt.startswith("Knock") or "open up" in txt: ex = 0.7
        if _is(sc.get("card"), ("title", "question", "sub", "choice", "peephole")): ex = 0.8
        if _is(sc.get("card"), ("sub",)): ex = 2.0
        if sc.get("clock"): ex = max(ex, 0.1)
        seg = d + GAP + ex
        start = t if i else 0
        if sc.get("day"): _day[0] = sc["day"]
        tl.append(dict(i=i, spec=sc, text=txt, vstart=t, vdur=d, start=start, end=t+seg, day=_day[0]))
        t += seg
    return tl

def clean(s):
    return s.replace("́", "")

def chunks(txt, vdur, maxc=38):
    words = clean(txt).split()
    tot = sum(len(w)+1 for w in words)
    acc = 0; wt = []
    for w in words:
        a = acc/tot*vdur; acc += len(w)+1; b = acc/tot*vdur
        wt.append((w, a, b))
    out = []; cur = []; ln = 0
    for w in wt:
        if cur and (ln + len(w[0]) + 1 > maxc*2 or (ln > maxc*0.9 and cur[-1][0][-1] in ".?!,")):
            out.append(cur); cur = []; ln = 0
        cur.append(w); ln += len(w[0]) + 1
    if cur:
        out.append(cur)
    return out

def draw_subs(ctx, seg, t):
    lt = t - seg["vstart"]
    if lt < -0.05:
        return
    chs = chunks(seg["text"], seg["vdur"])
    cur = chs[-1]
    for c in chs:
        if lt <= c[-1][2] + 0.05:
            cur = c; break
    # split chunk into up to 2 lines
    font(ctx, 54, "Inter ExtraBold")
    lines_ = [[]]; w = 0
    total = text_w(ctx, " ".join(x[0] for x in cur))
    limit = min(1650, total/2 + 160) if total > 1500 else 1600
    for x in cur:
        ww = text_w(ctx, x[0] + " ")
        if lines_[-1] and w + ww > limit:
            lines_.append([]); w = 0
        lines_[-1].append(x); w += ww
    lh = 70
    by = H - 60 - lh*len(lines_)
    maxw = max(text_w(ctx, " ".join(x[0] for x in l)) for l in lines_)
    rrect(ctx, W/2 - maxw/2 - 36, by - 16, maxw + 72, lh*len(lines_) + 30, 22)
    setc(ctx, "#000000", 0.62); ctx.fill()
    for li, l in enumerate(lines_):
        s = " ".join(x[0] for x in l)
        x0 = W/2 - text_w(ctx, s)/2
        y = by + 54 + li*lh
        for (wd, a, b) in l:
            col = "#ffe066" if lt >= a else "#ffffff"
            ctx.move_to(x0, y); ctx.text_path(wd)
            ctx.set_line_width(6); setc(ctx, "#000000"); ctx.stroke_preserve()
            setc(ctx, col); ctx.fill()
            x0 += text_w(ctx, wd + " ")

def badge2(ctx, day=None):
    if day is None:
        return
    rrect(ctx, W-330, 48, 270, 92, 18); setc(ctx, "#0b0f1a", 0.72); ctx.fill_preserve()
    ctx.set_line_width(3); setc(ctx, "#ffe066"); ctx.stroke()
    text(ctx, f"DAY {day}", W-225 - (14 if day >= 100 else 0), 98, 40 if day < 100 else 36, "#ffe066")
    rrect(ctx, W-305, 114, 220, 12, 6); setc(ctx, "#ffffff", 0.25); ctx.fill()
    rrect(ctx, W-305, 114, max(12, 220*min(day, 100)/100), 12, 6); setc(ctx, "#ffe066"); ctx.fill()
    text(ctx, "/ 100", W-100, 96, 24, "#ffffff")

import numpy as _np, cv2 as _cv2
_GR = {}
def _grade_tabs(tone):
    if tone in _GR: return _GR[tone]
    x = _np.arange(256, dtype=_np.float32)/255
    # (B, G, R) curves per tone: lift/gamma tints
    T = {"day":   ((0.00, 1.02, 0.98), (0.00, 1.0, 1.0), (0.02, 1.0, 0.97)),
         "dusk":  ((0.05, 1.0, 0.95), (0.00, 1.02, 1.0), (0.02, 1.0, 0.92)),
         "night": ((0.07, 0.95, 0.92), (0.03, 1.02, 1.0), (0.00, 1.08, 1.0)),
         "snow":  ((0.05, 0.95, 0.95), (0.02, 1.0, 1.0), (0.00, 1.04, 1.0)),
         "warm":  ((0.00, 1.06, 1.0), (0.00, 1.0, 1.0), (0.04, 0.96, 0.95))}.get(tone, ((0, 1, 1),)*3)
    luts = []
    for lift, gam, gain in T:
        y = _np.clip((lift + (1-lift)*x**gam*gain/1.0), 0, 1)
        y = y*y*(3-2*y)*0.25 + y*0.75   # gentle S-curve contrast
        luts.append((_np.clip(y, 0, 1)*255).astype(_np.uint8))
    yy, xx = _np.mgrid[0:H, 0:W].astype(_np.float32)
    vs = {"night": 0.5, "dusk": 0.38, "snow": 0.32}.get(tone, 0.26)
    v = 1 - vs*(((xx-W/2)/(W/2))**2*0.8 + ((yy-H/2)/(H/2))**2)
    vig = (_np.clip(v, 0, 1)*255).astype(_np.uint8)
    vig = _cv2.merge([vig, vig, vig])
    _GR[tone] = (luts, vig); return _GR[tone]
_NOISE = [(_np.random.default_rng(i).normal(128, 9, (H//2, W//2)).clip(0, 255).astype(_np.uint8)) for i in range(4)]

def grade(surf, tone, n):
    surf.flush()
    a = _np.ndarray((H, W, 4), _np.uint8, surf.get_data())
    luts, vig = _grade_tabs(tone)
    bgr = a[:, :, :3]
    ch = [_cv2.LUT(bgr[:, :, i].copy(), luts[i]) for i in range(3)]
    img = _cv2.merge(ch)
    small = _cv2.resize(img, (W//4, H//4), interpolation=_cv2.INTER_AREA)
    small = _cv2.GaussianBlur(small, (0, 0), 6)
    bl = _cv2.resize(small, (W, H), interpolation=_cv2.INTER_LINEAR)
    # screen-ish bloom: img + bloom*0.18 on bright areas
    img = _cv2.addWeighted(img, 1.0, _cv2.subtract(bl, (110, 110, 110, 0)), 0.35, 0)
    img = _cv2.multiply(img, vig, scale=1/255)
    nz = _cv2.resize(_NOISE[n % 4], (W, H), interpolation=_cv2.INTER_NEAREST)
    nz3 = _cv2.merge([nz, nz, nz])
    img = _cv2.addWeighted(img, 1.0, nz3, 0.07, -128*0.07)
    a[:, :, :3] = img
    surf.mark_dirty()

def find(tl, t):
    for s in tl:
        if t < s["end"]:
            return s
    return tl[-1]

def frame(tl, t, surf=None):
    if surf is None:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    setc(ctx, "#000000"); ctx.paint()
    seg = find(tl, t)
    lt = t - seg["start"]; d = seg["end"] - seg["start"]
    # punch-in on cut
    pk = 1 + 0.035*(1 - ease(lt/0.3))
    ctx.save()
    ctx.translate(W/2, H/2); ctx.scale(pk, pk); ctx.translate(-W/2, -H/2)
    run(ctx, lt, d, seg["spec"])
    ctx.restore()
    iscard = "card" in seg["spec"]
    if not iscard:
        grade(surf, seg["spec"].get("tone", "day"), int(t*FPS))
        ctx = cairo.Context(surf)
    if seg.get("day") and not iscard:
        badge2(ctx, seg["day"])
    for fx in seg["spec"].get("over", []):
        scenes2.do_fx(ctx, lt, d, fx)
    if not _is(seg["spec"].get("card"), ("title",)):
        draw_subs(ctx, seg, t)
    # fade in/out
    total = tl[-1]["end"]
    if t > total - 0.6:
        setc(ctx, "#000000", clamp((t-(total-0.6))/0.6)); ctx.paint()
    return surf

def render(voice, a, b, out):
    tl = timeline(voice)
    total = tl[-1]["end"]
    n0 = int(a*FPS); n1 = min(int(b*FPS), int(total*FPS))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for n in range(n0, n1):
        frame(tl, n/FPS, surf)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "stills":
        voice = sys.argv[2]
        tl = timeline(voice)
        os.makedirs("/home/claude/work/stills", exist_ok=True)
        for s in tl:
            t = s["start"] + (s["end"]-s["start"])*0.7
            frame(tl, t).write_to_png(f"/home/claude/work/stills/{s['i']:03d}.png")
        print("total", round(tl[-1]["end"], 1))
    elif cmd == "render":
        render(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
