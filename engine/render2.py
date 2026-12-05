import sys, os, json, math, subprocess, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
from scenes2 import run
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
    t = LEAD
    for i, ((txt, sc), d) in enumerate(zip(LINES, durs)):
        ex = 0.0
        if txt.startswith("Knock") or "open up" in txt: ex = 0.7
        if _is(sc.get("card"), ("title", "question", "sub", "choice", "peephole")): ex = 0.8
        if _is(sc.get("card"), ("sub",)): ex = 2.0
        if sc.get("clock"): ex = max(ex, 0.1)
        seg = d + GAP + ex
        start = t if i else 0
        tl.append(dict(i=i, spec=sc, text=txt, vstart=t, vdur=d, start=start, end=t+seg))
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

def badge2(ctx):
    rrect(ctx, W-270, 50, 210, 64, 14); setc(ctx, "#0b0f1a", 0.75); ctx.fill_preserve()
    ctx.set_line_width(3); setc(ctx, "#ffe066"); ctx.stroke()
    text(ctx, f"DAY {DAY}", W-165, 96, 36, "#ffe066")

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
    if seg["i"] > 4 and not _is(seg["spec"].get("card"), ("question", "sub", "title", "choice", "peephole")):
        badge2(ctx)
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
