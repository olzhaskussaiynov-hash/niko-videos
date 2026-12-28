# Универсальный рендерер «список-рилс» для @montazh.claude: стили 1 (тёмный салатовый), 2 (светлая студия), 4 (мягкий моушн).
# Использование: python3 rlist.py <модуль_конфига> [preview]
# Конфиг: STYLE, LANG, LINES, SUBS, SCENES (hook / пункты / cta), озвучка в vo_<модуль>/ (lumean.py).
# Выход: v_<модуль>.mp4 (без звука) + tl_<модуль>.json (cuts, T, pops) для mixlist.py.
import sys, os, json, math, subprocess, importlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.getcwd())
NAME = sys.argv[1]; PREVIEW = len(sys.argv) > 2
C = importlib.import_module(NAME); ST = C.STYLE
W, H, FPS = 1080, 1920, 30
IN = "/usr/share/fonts/opentype/inter/"; LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
_fc = {}
def F(name, size):
    k = (name, size)
    if k not in _fc:
        if name == "lora":
            f = ImageFont.truetype(LORA, size)
            try: f.set_variation_by_axes([500])
            except Exception: pass
        else: f = ImageFont.truetype(IN + name, size)
        _fc[k] = f
    return _fc[k]
def fit(t, name, size, maxw):
    while size > 20 and F(name, size).getlength(t) > maxw: size -= 3
    return F(name, size)
def ease(p): p = min(max(p, 0), 1); return 1 - (1 - p) ** 3
def back(p):
    p = min(max(p, 0), 1); c = 1.70158; return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2

# ---------- палитры ----------
if ST == 1:
    BGC = (10, 13, 18); INK = (245, 247, 250); SOFT = (140, 150, 162); ACC = (198, 255, 61); ACC_T = (11, 15, 20); BAD = (255, 84, 84)
    TF, LF, SF = "Inter-Black.otf", "Inter-ExtraBold.otf", "Inter-SemiBold.otf"
elif ST == 2:
    INK = (17, 17, 17); SOFT = (110, 112, 118); ACC = (255, 90, 60); ACC_T = (255, 255, 255); BAD = (255, 90, 60); BLUE = (61, 139, 255)
    TF, LF, SF = "Inter-Black.otf", "Inter-ExtraBold.otf", "Inter-SemiBold.otf"
else:
    INK = (38, 60, 64); SOFT = (120, 138, 140); ACC = (84, 140, 122); TERRA = (214, 140, 112); ACC_T = (255, 255, 255); BAD = TERRA
    TF, LF, SF = "InterDisplay-SemiBold.otf", "InterDisplay-SemiBold.otf", "InterDisplay-Medium.otf"

# ---------- фоны ----------
def bg_static():
    if ST == 1:
        a = np.zeros((H, W, 3), np.float32); a[:] = BGC
        g = np.zeros((H // 4, W // 4, 3), np.float32)
        cv2.circle(g, (60, 90), 110, (40, 70, 20), -1); cv2.circle(g, (230, 400), 120, (15, 45, 55), -1)
        g = cv2.GaussianBlur(g, (0, 0), 55); a += cv2.resize(g, (W, H)) * 0.7
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
        for y in range(30, H, 60):
            for x in range(30, W, 60): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(40, 48, 58))
        return im
    if ST == 2:
        yy = np.linspace(0, 1, H)[:, None, None]
        a = (np.array([214, 215, 219]) * (1 - yy) + np.array([228, 229, 232]) * yy) * np.ones((1, W, 1))
        im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
        fy = int(H * 0.6)
        for x in range(0, W, 70): d.line((x, 0, x, fy), fill=(200, 201, 205), width=1)
        for y in range(0, fy, 70): d.line((0, y, W, y), fill=(200, 201, 205), width=1)
        d.rectangle((0, fy, W, H), fill=(232, 233, 236))
        for k in range(-12, 13):  # перспектива пола
            d.line((W / 2 + k * 40, fy, W / 2 + k * 260, H), fill=(208, 209, 213), width=1)
        y, s = fy, 18
        while y < H: d.line((0, y, W, y), fill=(208, 209, 213), width=1); y += s; s *= 1.25
        a = np.array(im).astype(np.float32)
        yy, xx = np.mgrid[:H, :W]; r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
        a *= (1.04 - 0.18 * r)[..., None]
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return None
BG0 = bg_static()
BLOBS = [((168, 200, 186), 0.25, 0.25), ((186, 208, 228), 0.75, 0.35), ((246, 212, 190), 0.3, 0.7), ((216, 208, 238), 0.7, 0.8), ((206, 224, 200), 0.5, 0.5)]
NOISE = np.random.RandomState(3).normal(0, 4, (H, W, 1)).astype(np.float32)
def bg(t):
    if BG0 is not None: return BG0.copy()
    sw, sh = 135, 240
    a = np.zeros((sh, sw, 3), np.float32); a[:] = (243, 240, 234)
    yy, xx = np.mgrid[:sh, :sw]
    for i, (c, cx, cy) in enumerate(BLOBS):
        x = (cx + 0.12 * math.sin(t * 0.1 * 2 + i * 1.7)) * sw; y = (cy + 0.08 * math.cos(t * 0.1 * 2 + i)) * sh
        m = np.exp(-(((xx - x) / 45) ** 2 + ((yy - y) / 55) ** 2))[..., None]
        a = a * (1 - m * 0.85) + np.array(c) * m * 0.85
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC) + NOISE
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------- спрайты ----------
def spr_text(t, font, col, stroke=0, sc=(0, 0, 0)):
    w = int(font.getlength(t)) + 30 + 2 * stroke; h = int(font.size * 1.45) + 2 * stroke
    im = Image.new("RGBA", (max(w, 4), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((15 + stroke, h // 2), t, font=font, fill=col, anchor="lm", stroke_width=stroke, stroke_fill=sc)
    return im
def spr_pill(t, font, fill, col, padx=34, h=None):
    h = h or int(font.size * 1.7); w = int(font.getlength(t)) + 2 * padx
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=fill); d.text((w // 2, h // 2), t, font=font, fill=col, anchor="mm")
    return im
def shadowed(im, blur=30, off=24, alpha=90):
    pad = blur * 2
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad + off), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); m = im.split()[3].point(lambda v: v * alpha // 255)
    sh.paste((0, 0, 0, 255), (pad, pad + off), m); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(sh); out.alpha_composite(im, (pad, pad)); out.info["pad"] = pad
    return out
def check_icon(d, cx, cy, r, ok):
    col = ACC if ok else BAD
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    ic = ACC_T if ST == 1 else (255, 255, 255)
    if ok: d.line([(cx - r * .45, cy + r * .02), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .35)], fill=ic, width=max(4, r // 5), joint="curve")
    else:
        q = r * .38; d.line((cx - q, cy - q, cx + q, cy + q), fill=ic, width=max(4, r // 5)); d.line((cx - q, cy + q, cx + q, cy - q), fill=ic, width=max(4, r // 5))
def spr_row(ok, t, w=860):
    h = 118
    if ST == 1:
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=(22, 28, 36, 240), outline=(58, 68, 82), width=2)
        check_icon(d, 62, h // 2, 30, ok); d.text((118, h // 2), t, font=fit(t, LF, 48, w - 150), fill=INK, anchor="lm")
        return im
    if ST == 2:
        im = Image.new("RGBA", (w, 74), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse((6, 25, 30, 49), fill=ACC); d.text((52, 37), t, font=fit(t, LF, 46, w - 70), fill=(240, 240, 242), anchor="lm")
        return im
    im = Image.new("RGBA", (w, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    check_icon(d, 42, 60, 32, ok); d.text((100, 60), t, font=fit(t, LF, 62, w - 120), fill=INK, anchor="lm")
    return im
def spr_glass(w, h, r=56):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=(255, 255, 255, 140), outline=(255, 255, 255, 220), width=3)
    return shadowed(im, 34, 22, 40)
def spr_tile(sz, glyph, big=None):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    g = np.linspace(0, 1, sz)[:, None, None]; arr = (np.array([42, 43, 47]) * (1 - g) + np.array([17, 18, 20]) * g) * np.ones((1, sz, 1))
    body = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); m = Image.new("L", (sz, sz), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, sz - 1, sz - 1), int(sz * .22), fill=255); im.paste(body, (0, 0), m)
    d = ImageDraw.Draw(im)
    hl = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); ImageDraw.Draw(hl).ellipse((-sz * .3, -sz * .9, sz * 1.3, sz * .35), fill=(255, 255, 255, 22))
    hl.putalpha(Image.fromarray(np.minimum(np.array(hl.split()[3]), np.array(m)))); im.alpha_composite(hl)
    d.rounded_rectangle((2, 2, sz - 3, sz - 3), int(sz * .22), outline=(255, 255, 255, 30), width=3)
    c = sz // 2; A = ACC; s = sz / 320
    if big: d.text((c, c + 6), big, font=F("Inter-Black.otf", int(sz * .62)), fill=A, anchor="mm")
    elif glyph == "cut":
        for k in (-1, 1): d.ellipse((c - 70 * s - 28 * s, c + k * 55 * s - 28 * s, c - 70 * s + 28 * s, c + k * 55 * s + 28 * s), outline=A, width=int(12 * s))
        d.line((c - 45 * s, c - 40 * s, c + 90 * s, c + 40 * s), fill=A, width=int(14 * s)); d.line((c - 45 * s, c + 40 * s, c + 90 * s, c - 40 * s), fill=A, width=int(14 * s))
    elif glyph == "cc":
        d.rounded_rectangle((c - 105 * s, c - 70 * s, c + 105 * s, c + 70 * s), int(22 * s), outline=A, width=int(12 * s))
        d.text((c, c), "CC", font=F("Inter-Black.otf", int(80 * s)), fill=A, anchor="mm")
    elif glyph == "zoom":
        d.ellipse((c - 85 * s, c - 85 * s, c + 45 * s, c + 45 * s), outline=A, width=int(16 * s)); d.line((c + 35 * s, c + 35 * s, c + 95 * s, c + 95 * s), fill=A, width=int(22 * s))
        d.line((c - 50 * s, c - 20 * s, c + 10 * s, c - 20 * s), fill=A, width=int(12 * s)); d.line((c - 20 * s, c - 50 * s, c - 20 * s, c + 10 * s), fill=A, width=int(12 * s))
    elif glyph == "wave":
        for k, hh in enumerate([40, 90, 130, 70, 110, 50, 85]): x = c - 105 * s + k * 35 * s; d.rounded_rectangle((x - 9 * s, c - hh * s / 2, x + 9 * s, c + hh * s / 2), int(9 * s), fill=A)
    elif glyph == "level":
        for k in range(5): x = c - 100 * s + k * 50 * s; d.rounded_rectangle((x - 16 * s, c - 60 * s, x + 16 * s, c + 80 * s), int(8 * s), fill=A if k else (90, 92, 98))
        d.line((c - 125 * s, c - 60 * s, c + 125 * s, c - 60 * s), fill=(255, 255, 255), width=int(5 * s))
    elif glyph == "split":
        d.rounded_rectangle((c - 115 * s, c - 95 * s, c + 115 * s, c - 45 * s), int(14 * s), fill=A)
        for k in (-1, 0, 1): d.rounded_rectangle((c + k * 80 * s - 32 * s, c + 5 * s, c + k * 80 * s + 32 * s, c + 100 * s), int(12 * s), fill=(240, 240, 242))
    elif glyph == "speed":  # спид-рамп: шевроны
        for k in range(3): x = c - 80 * s + k * 55 * s; d.line((x, c - 60 * s, x + 50 * s, c, x, c + 60 * s), fill=A if k == 2 else (240, 240, 242), width=int(18 * s), joint="curve")
    elif glyph == "freeze":  # стоп-кадр: пауза
        for k in (-1, 1): d.rounded_rectangle((c + k * 45 * s - 22 * s, c - 75 * s, c + k * 45 * s + 22 * s, c + 75 * s), int(10 * s), fill=A)
    elif glyph == "glitch":  # глитч: сдвинутые полосы
        for k, (dx, ww) in enumerate([(-30, 170), (25, 140), (-10, 200), (40, 120), (-40, 160)]):
            y = c - 85 * s + k * 36 * s; x0 = c - ww * s / 2 + dx * s
            d.rectangle((x0 - 8 * s, y, x0 + ww * s - 8 * s, y + 22 * s), fill=(61, 200, 255)); d.rectangle((x0, y, x0 + ww * s, y + 22 * s), fill=A if k % 2 else (240, 240, 242))
    elif glyph == "cover":  # обложка: рамка 3:4 внутри 9:16
        d.rounded_rectangle((c - 60 * s, c - 105 * s, c + 60 * s, c + 105 * s), int(14 * s), outline=(240, 240, 242), width=int(8 * s))
        d.rounded_rectangle((c - 60 * s, c - 80 * s, c + 60 * s, c + 80 * s), int(8 * s), outline=A, width=int(12 * s))
    elif glyph == "vert":  # горизонт → вертикаль 9:16
        d.rounded_rectangle((c - 125 * s, c - 40 * s, c - 5 * s, c + 30 * s), int(10 * s), outline=(240, 240, 242), width=int(8 * s))
        d.rounded_rectangle((c + 30 * s, c - 100 * s, c + 110 * s, c + 100 * s), int(14 * s), outline=A, width=int(12 * s))
        d.line((c - 10 * s, c + 70 * s, c + 20 * s, c + 70 * s), fill=A, width=int(10 * s))
    elif glyph == "gif":  # GIF-плашка
        d.rounded_rectangle((c - 110 * s, c - 75 * s, c + 110 * s, c + 75 * s), int(26 * s), outline=A, width=int(12 * s))
        d.text((c, c + 2 * s), "GIF", font=F("Inter-Black.otf", int(88 * s)), fill=A, anchor="mm")
    elif glyph == "merge":  # склейка клипов
        for k, col in enumerate([(240, 240, 242), A, (240, 240, 242)]):
            x = c - 120 * s + k * 82 * s; d.rounded_rectangle((x, c - 55 * s, x + 74 * s, c + 55 * s), int(12 * s), fill=col)
        d.line((c - 120 * s, c + 90 * s, c + 120 * s, c + 90 * s), fill=A, width=int(10 * s))
    elif glyph and glyph.startswith("zone_"):  # кадр 9:16 с подсвеченной зоной (t верх / b низ / r право / c центр)
        x0, y0, x1, y1 = c - 62 * s, c - 110 * s, c + 62 * s, c + 110 * s; z = glyph[5:]
        if z == "t": d.rectangle((x0, y0, x1, y0 + 31 * s), fill=BAD)
        if z == "b": d.rectangle((x0, y1 - 77 * s, x1, y1), fill=BAD)
        if z == "r": d.rectangle((x1 - 28 * s, y0, x1, y1), fill=BAD)
        if z == "c": d.rectangle((x0 + 10 * s, y0 + 36 * s, x1 - 32 * s, y1 - 82 * s), fill=(61, 200, 120))
        d.rounded_rectangle((x0, y0, x1, y1), int(14 * s), outline=(240, 240, 242), width=int(8 * s))
    return shadowed(im, 40, 30, 110)
def spr_window(title, w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    g = np.linspace(0, 1, h)[:, None, None]; arr = (np.array([30, 31, 34]) * (1 - g) + np.array([14, 15, 17]) * g) * np.ones((1, w, 1))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 28, fill=255)
    im.paste(Image.fromarray(arr.astype(np.uint8)).convert("RGBA"), (0, 0), m); d = ImageDraw.Draw(im)
    for k, c in enumerate([ACC, (90, 92, 98), (90, 92, 98)]): d.ellipse((30 + k * 34, 26, 52 + k * 34, 48), fill=c)
    d.text((w // 2, 37), title, font=F("Inter-SemiBold.otf", 30), fill=(150, 152, 158), anchor="mm")
    return shadowed(im, 36, 28, 100)
def spr_stamp(t):
    f = F("Inter-Black.otf", 58); w = int(f.getlength(t)) + 70; h = 104
    im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, w + 9, h + 9), 18, fill=ACC, outline=(255, 255, 255), width=6); d.text((w // 2 + 10, h // 2 + 10), t, font=f, fill=(255, 255, 255), anchor="mm")
    return im.rotate(8, expand=True, resample=Image.BICUBIC)

def paste(fr, sp, x, y, a=1.0, center=False, scale=1.0):
    if a <= 0.01 or sp is None: return
    pad = sp.info.get("pad", 0)
    if scale != 1.0:
        p2 = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BILINEAR)
        x += (sp.width - p2.width) / 2; y += (sp.height - p2.height) / 2; sp = p2; pad = int(pad * scale)
    if center: x -= sp.width / 2; y -= sp.height / 2
    else: x -= pad; y -= pad
    if a < 0.999:
        sp = sp.copy(); al = np.array(sp.split()[3]).astype(np.float32) * a; sp.putalpha(Image.fromarray(al.astype(np.uint8)))
    fr.alpha_composite(sp, (int(round(x)), int(round(y))))

# ---------- тайминги ----------
VO = f"vo_{NAME}"; durs = json.load(open(f"{VO}/durs.json"))
segs = [0.15 + d + 0.35 for d in durs]; segs[-1] += 1.2
cuts = list(np.cumsum([0] + segs[:-1])); TOT = sum(segs)
def word_times(i):
    ws = C.SUBS[i].split(); wt = [len(w) + 2 for w in ws]; tot = sum(wt); out = []; t = 0.15
    for w, k in zip(ws, wt): d = durs[i] * k / tot; out.append((w, t, t + d)); t += d
    return out
WT = [word_times(i) for i in range(len(durs))]
def chunks(wt, maxw=4, maxc=24):
    res, cur = [], []
    for w in wt:
        if cur and (len(cur) >= maxw or sum(len(x[0]) + 1 for x in cur) + len(w[0]) > maxc): res.append(cur); cur = []
        cur.append(w)
        if w[0][-1] in ".!?—:" and len(cur) >= 2: res.append(cur); cur = []
    if cur: res.append(cur)
    return res
CH = [chunks(w) for w in WT]
SUBY = 1430 if ST != 4 else 1420

def draw_subs(fr, i, t):
    if ST == 2:
        for w, a, b in WT[i]:
            if a <= t < b + 0.12 or (a <= t and w == WT[i][-1][0] and t < b + 0.3):
                ww = w.strip("«»,.:;!?").upper()
                if ww in ("—", "-", ""): continue
                sp = cache(("w2", ww), lambda: spr_text(ww, fit(ww, "Inter-Black.otf", 92, 820), (17, 17, 17)))
                paste(fr, sp, W / 2, SUBY, 1.0, center=True, scale=0.9 + 0.1 * ease((t - a) / 0.12)); return
        return
    for ch in CH[i]:
        a, b = ch[0][1], ch[-1][2]
        if a <= t < b + 0.15:
            cur = max([k for k, w in enumerate(ch) if w[1] <= t] or [0])
            f = F("Inter-ExtraBold.otf", 64) if ST == 1 else F("InterDisplay-SemiBold.otf", 56)
            words = [w[0] for w in ch]; sp_w = f.getlength(" ")
            total = sum(f.getlength(w) for w in words) + sp_w * (len(words) - 1)
            if total > 880: f = F(f.path.split("/")[-1], int(f.size * 880 / total)); sp_w = f.getlength(" "); total = sum(f.getlength(w) for w in words) + sp_w * (len(words) - 1)
            im = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (W - total) / 2
            for k, w in enumerate(words):
                wl = f.getlength(w)
                if ST == 1:
                    if k == cur: d.rounded_rectangle((x - 12, 80 - f.size * .68, x + wl + 12, 80 + f.size * .68), 14, fill=ACC); d.text((x, 80), w, font=f, fill=ACC_T, anchor="lm")
                    else: d.text((x, 80), w, font=f, fill=(255, 255, 255), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0))
                else:
                    if ch[k][1] <= t:
                        rise = 10 * (1 - ease((t - ch[k][1]) / 0.3))
                        d.text((x, 80 + rise), w, font=f, fill=ACC if k == cur else INK, anchor="lm")
                x += wl + sp_w
            paste(fr, im, 0, SUBY - 80); return

_c = {}
def cache(k, fn):
    if k not in _c: _c[k] = fn()
    return _c[k]
def ent(t, d, dur=0.4): return ease((t - d) / dur)

# ---------- сцены ----------
def scene(fr, si, t, T):
    S = C.SCENES[si]; kind = S.get("kind", "item"); hook0 = (si == 0)
    def A(d):  # обложка: на первой сцене всё видно сразу
        return 1.0 if hook0 else ent(t, d)
    def DY(d, px=40): return 0 if hook0 else px * (1 - ent(t, d))
    fl = 6 * math.sin(T * 1.4)  # лёгкое плавание
    if kind == "hook":
        if ST == 1:
            paste(fr, cache("hk_big", lambda: spr_text(S["big"], F("Inter-Black.otf", 560), ACC)), 40, 330 + fl, scale=0.94 + 0.06 * back(t / 0.5))
            for k, ln in enumerate(S["title"]):
                paste(fr, cache(("hk_t", k), lambda: spr_text(ln, fit(ln, TF, 120, 560), INK)), 400, 470 + k * 140)
            paste(fr, cache("hk_s", lambda: spr_text(S["sub"], fit(S["sub"], LF, 58, 860), SOFT)), 55, 1000)
            paste(fr, cache("hk_g", lambda: spr_pill(S["tag"].upper(), fit(S["tag"].upper(), "Inter-Black.otf", 46, 760), ACC, ACC_T)), 70, 1110)
        elif ST == 2:
            for k, ln in enumerate(S["title"]):
                paste(fr, cache(("hk_t", k), lambda: spr_text(ln, fit(ln, TF, 120, 880), INK)), W / 2, 380 + k * 130, center=True)
            g = Image.new("RGBA", (700, 700), (0, 0, 0, 0));
            glow = cache("glow", lambda: Image.new("RGBA", (700, 700), (0, 0, 0, 0)))
            if "glow2" not in _c:
                gg = Image.new("RGBA", (700, 700), (0, 0, 0, 0)); ImageDraw.Draw(gg).ellipse((150, 150, 550, 550), fill=ACC + (90,)); _c["glow2"] = gg.filter(ImageFilter.GaussianBlur(90))
            paste(fr, _c["glow2"], W / 2, 860, center=True)
            paste(fr, cache("hk_tile", lambda: spr_tile(380, S.get("glyph"), S.get("big"))), W / 2, 860 + fl, center=True, scale=0.95 + 0.05 * back(t / 0.5))
            st = cache("hk_st", lambda: spr_stamp(S["tag"])); paste(fr, st, min(560, 930 - st.width), 1040 + fl)
            paste(fr, cache("hk_s", lambda: spr_text(S["sub"], fit(S["sub"], LF, 58, 860), SOFT)), W / 2, 1300, center=True)
        else:
            for k, ln in enumerate(S["title"]):
                f = fit(ln, TF, 104, 900) if k == 0 else fit(ln, "lora", 96, 900)
                paste(fr, cache(("hk_t", k), lambda: spr_text(ln, f, INK if k == 0 else ACC)), W / 2, 330 + k * 125, center=True)
            paste(fr, cache("hk_gl", lambda: spr_glass(820, 560)), 130, 660 + fl)
            paste(fr, cache("hk_big", lambda: spr_text(S["big"], fit(S["big"], "InterDisplay-SemiBold.otf", 300, 740), TERRA)), W / 2, 870 + fl, center=True)
            paste(fr, cache("hk_s", lambda: spr_text(S["sub"], fit(S["sub"], "lora", 62, 740), INK)), W / 2, 1080 + fl, center=True)
            paste(fr, cache("hk_g", lambda: spr_pill(S["tag"], fit(S["tag"], "InterDisplay-SemiBold.otf", 44, 700), ACC, (255, 255, 255))), W / 2, 1290, center=True)
        return
    if kind == "cta":
        typed = "МОНТАЖ"[:int(min(6, max(0, (t - 0.9) / 0.12)))] + ("|" if int(t * 2) % 2 == 0 else " ")
        if ST == 1:
            paste(fr, cache("ct1", lambda: spr_text(S["c1"], fit(S["c1"], TF, 100, 880), INK)), 55, 440 + DY(0), A(0))
            paste(fr, cache("ct2", lambda: spr_text(S["c2"], fit(S["c2"], TF, 100, 880), ACC)), 55, 560 + DY(.15), A(.15))
            paste(fr, cache("ct3", lambda: spr_text(S["c3"], F(LF, 54), SOFT)), 55, 780, A(.5))
            box = Image.new("RGBA", (860, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(box)
            d.rounded_rectangle((0, 0, 859, 169), 34, fill=(22, 28, 36, 240), outline=ACC, width=5); d.text((50, 85), typed, font=F("Inter-Black.otf", 100), fill=ACC, anchor="lm")
            paste(fr, box, 70, 870, A(.6)); paste(fr, cache("ct4", lambda: spr_text("→ " + S["c4"], fit("→ " + S["c4"], LF, 52, 860), INK)), 55, 1080, A(1.8))
        elif ST == 2:
            paste(fr, cache("ct1", lambda: spr_text(S["c1"], fit(S["c1"], TF, 110, 880), INK)), W / 2, 420, A(0), center=True)
            paste(fr, cache("ct2", lambda: spr_text(S["c2"], fit(S["c2"], TF, 84, 880), ACC)), W / 2, 540, A(.15), center=True)
            paste(fr, cache("ctw", lambda: spr_window(S["c3"], 860, 300)), 110, 700 + DY(.4), A(.4))
            tx = Image.new("RGBA", (800, 150), (0, 0, 0, 0)); ImageDraw.Draw(tx).text((20, 75), typed, font=F("Inter-Black.otf", 104), fill=(245, 245, 247), anchor="lm")
            paste(fr, tx, 150, 800 + DY(.4), A(.6))
            st = cache("ct4", lambda: spr_stamp(S["c4"].upper())); paste(fr, st, 470, 1120, A(1.8), center=True)
        else:
            paste(fr, cache("ct1", lambda: spr_text(S["c1"], fit(S["c1"], TF, 104, 900), INK)), W / 2, 330 + DY(0), A(0), center=True)
            paste(fr, cache("ct2", lambda: spr_text(S["c2"], fit(S["c2"], "lora", 96, 900), ACC)), W / 2, 455 + DY(.2), A(.2), center=True)
            paste(fr, cache("ctg", lambda: spr_glass(820, 470)), 130, 640 + fl + DY(.4), A(.4))
            paste(fr, cache("ct3", lambda: spr_text(S["c3"], F(SF, 54), SOFT)), W / 2, 740 + fl, A(.5), center=True)
            tx = spr_text(typed, F("InterDisplay-SemiBold.otf", 120), ACC); paste(fr, tx, W / 2, 880 + fl, A(.6), center=True)
            paste(fr, cache("ct4", lambda: spr_text(S["c4"], fit(S["c4"], "lora", 58, 760), TERRA)), W / 2, 1020 + fl, A(1.8), center=True)
        return
    # ---- пункт ----
    rows = S.get("rows", [])
    if ST == 1:
        paste(fr, cache(("lb", si), lambda: spr_pill(S["label"], F("Inter-Black.otf", 46), ACC, ACC_T)), W / 2, 330, A(0), center=True, scale=0.85 + 0.15 * back(t / 0.35))
        for k, ln in enumerate(S["title"]):
            if ln: paste(fr, cache(("tt", si, k), lambda: spr_text(ln, fit(ln, TF, 130, 880), INK)), 55 - 60 * (1 - A(.05 + .08 * k)), 440 + k * 150, A(.05 + .08 * k))
        for k, (ok, tx) in enumerate(rows):
            d0 = 0.45 + 0.5 * k
            paste(fr, cache(("rw", si, k), lambda: spr_row(ok, tx)), 70 + 80 * (1 - A(d0)), 800 + k * 150, A(d0))
        if S.get("note"): paste(fr, cache(("nt", si), lambda: spr_text(("дереккөз: " if C.LANG == "kk" else "источник: ") + S["note"], F(SF, 34), SOFT)), 70, 1110, A(1.5))
    elif ST == 2:
        paste(fr, cache(("lb", si), lambda: spr_pill(S["label"], F("Inter-Black.otf", 44), ACC, (255, 255, 255))), W / 2, 320, A(0), center=True)
        for k, ln in enumerate(S["title"]):
            if ln: paste(fr, cache(("tt", si, k), lambda: spr_text(ln, fit(ln, TF, 120, 880), INK)), W / 2, 440 + DY(.1), A(.1), center=True)
        if "glow2" not in _c:
            gg = Image.new("RGBA", (700, 700), (0, 0, 0, 0)); ImageDraw.Draw(gg).ellipse((150, 150, 550, 550), fill=ACC + (90,)); _c["glow2"] = gg.filter(ImageFilter.GaussianBlur(90))
        paste(fr, _c["glow2"], W / 2, 720, A(.2) * 0.8, center=True)
        paste(fr, cache(("tl", si), lambda: spr_tile(300, S["glyph"])), W / 2, 720 + fl, A(.2), center=True, scale=0.8 + 0.2 * back((t - .2) / .4))
        wh = 110 + 84 * len(rows)
        paste(fr, cache(("wn", si), lambda: spr_window(S["win"], 860, wh)), 110, 930 + DY(.5), A(.5))
        for k, (ok, tx) in enumerate(rows):
            paste(fr, cache(("rw", si, k), lambda: spr_row(ok, tx, 780)), 150, 1010 + k * 84 + DY(.5), A(.8 + .45 * k))
    else:
        for k, ln in enumerate([S["label"] + " · " + S["title"][0], S["italic"]]):
            f = fit(ln, TF, 104, 900) if k == 0 else fit(ln, "lora", 84, 900)
            col = INK if k == 0 else (ACC if si % 2 else TERRA)
            dd = 0.1 + 0.35 * k; p = ent(t, dd, 0.7)
            sp = cache(("tt", si, k), lambda: spr_text(ln, f, col))
            if p < 1:  # проявление из размытия
                sp = sp.filter(ImageFilter.GaussianBlur(8 * (1 - p)))
            paste(fr, sp, W / 2, 330 + k * 125 + 40 * (1 - p), p, center=True)
        gh = 260 + 140 * len(rows)
        paste(fr, cache(("gl", si), lambda: spr_glass(820, gh)), 130, 680 + fl + 30 * (1 - ent(t, .5, .7)), ent(t, .5, .7))
        paste(fr, cache(("num", si), lambda: spr_text(S["label"], F("InterDisplay-SemiBold.otf", 140), TERRA)), 175, 700 + fl, ent(t, .7, .6))
        for k, (ok, tx) in enumerate(rows):
            paste(fr, cache(("rw", si, k), lambda: spr_row(ok, tx, 740)), 175, 900 + k * 140 + fl, ent(t, 1.0 + .5 * k, .6))

def render():
    out = f"v_{NAME}.mp4"
    enc = None
    if not PREVIEW:
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    prev = None; XF = {1: 0.0, 2: 0.25, 4: 0.45}[ST]; shots = []
    for si, du in enumerate(segs):
        n = int(round(du * FPS)); t0 = cuts[si]
        frames = range(n) if not PREVIEW else [0, int(min(n - 1, 2.2 * FPS)), n - 2]
        last = None
        for k in frames:
            t = k / FPS; T = t0 + t
            fr = bg(T).convert("RGBA")
            if ST == 1:
                ImageDraw.Draw(fr).rectangle((0, 0, int(W * T / TOT), 7), fill=ACC)
            scene(fr, si, t, T); draw_subs(fr, si, t)
            if ST == 4:
                a0 = min(1, T / 0.5) if si == 0 and False else 1
                if T > TOT - 0.6: fr = Image.blend(fr, Image.new("RGBA", fr.size, (243, 240, 234, 255)), min(1, (T - (TOT - 0.6)) / 0.6))
            arr = np.array(fr.convert("RGB"))
            if prev is not None and t < XF and si > 0:
                p = ease(t / XF); arr = (prev.astype(np.float32) * (1 - p) + arr * p).astype(np.uint8)
            if PREVIEW: shots.append(arr)
            else: enc.stdin.write(arr.tobytes())
            last = arr
        prev = last
    if PREVIEW:
        sm = [cv2.resize(a, (270, 480)) for a in shots]
        while len(sm) % 6: sm.append(np.zeros_like(sm[0]))
        rows = [np.hstack(sm[i:i + 6]) for i in range(0, len(sm), 6)]
        Image.fromarray(np.vstack(rows)).save(f"sheet_{NAME}.jpg", quality=85)
        Image.fromarray(shots[0]).save(f"cover_{NAME}.jpg", quality=90)
        print("sheet", len(shots)); return
    enc.stdin.close(); enc.wait()
    pops = [cuts[si] + 0.6 + 0.55 * k for si, S in enumerate(C.SCENES) for k in range(len(S.get("rows", [])))]
    json.dump({"cuts": [float(c) for c in cuts], "T": float(TOT), "pops": pops, "style": ST}, open(f"tl_{NAME}.json", "w"))
    print(NAME, round(TOT, 1))
render()
