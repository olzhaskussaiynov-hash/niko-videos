import sys, os, json, subprocess, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render2 import timeline, _is

SR = 44100
SFX = "/home/claude/niko-videos/assets/sfx"
MUS = "/home/claude/niko-videos/assets/music"

def load(path, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()

def sfxf(cat, sid):
    return f"{SFX}/{cat}/{sid}.wav"

def rms(x):
    return float(np.sqrt(np.mean(x**2)) + 1e-9)

# ---------- synthesized sounds
def knock():
    n = int(0.16*SR); t = np.arange(n)/SR
    env = np.exp(-t*38)
    body = np.sin(2*np.pi*95*t)*env + 0.6*np.sin(2*np.pi*190*t)*np.exp(-t*60)
    noise = np.random.default_rng(1).normal(0, 1, n)*np.exp(-t*120)*0.5
    x = (body + noise)*0.9
    return np.stack([x, x], 1).astype(np.float32)

def heartbeat(bpm=70, dur=4.0):
    n = int(dur*SR); out = np.zeros(n, np.float32)
    per = 60/bpm
    tt = 0.0
    while tt < dur:
        for off, amp in ((0, 1.0), (0.22, 0.7)):
            s = int((tt+off)*SR); m = int(0.12*SR)
            if s + m < n:
                t = np.arange(m)/SR
                out[s:s+m] += amp*np.sin(2*np.pi*55*t)*np.exp(-t*30)
        tt += per
    return np.stack([out, out], 1)

def scuff(dur=0.35, seed=0):
    n = int(dur*SR); t = np.arange(n)/SR
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1, n)
    # crude lowpass
    k = 40
    x = np.convolve(x, np.ones(k)/k, mode="same")
    env = np.sin(np.pi*t/dur)**2
    x = x*env*3
    return np.stack([x, x], 1).astype(np.float32)

def siren(dur=4.0):
    t = np.arange(int(dur*SR))/SR
    f = 700 + 250*np.sin(2*np.pi*0.8*t)
    ph = 2*np.pi*np.cumsum(f)/SR
    x = 0.25*np.sin(ph)*np.minimum(1, t/0.5)*np.minimum(1, (dur-t)/0.5)
    return np.stack([x*0.8, x], 1).astype(np.float32)

def clinks(n=4, spread=0.12):
    out = np.zeros(int((n*spread+0.5)*SR), np.float32)
    rng = np.random.default_rng(3)
    for i in range(n):
        s = int(i*spread*SR); m = int(0.3*SR)
        t = np.arange(m)/SR
        f = rng.uniform(2200, 3400)
        out[s:s+m] += 0.4*np.sin(2*np.pi*f*t)*np.exp(-t*18) + 0.2*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*25)
    return np.stack([out, out], 1)

def rainsnd(dur, k=6):
    n = int(dur*SR); rng = np.random.default_rng(int(dur*100) % 97)
    x = rng.normal(0, 1, n).astype(np.float32)
    x = np.convolve(x, np.ones(k)/k, mode="same")
    x = x/ (np.abs(x).max()+1e-6) * 0.35
    fi = min(n//3, int(0.15*SR)); env = np.ones(n, np.float32); env[:fi] = np.linspace(0, 1, fi); env[-fi:] = np.linspace(1, 0, fi)
    x *= env
    return np.stack([x, np.roll(x, 300)], 1)

def thunder(dur=2.5):
    n = int(dur*SR); t = np.arange(n)/SR; rng = np.random.default_rng(5)
    x = rng.normal(0, 1, n)
    x = np.convolve(x, np.ones(400)/400, mode="same")
    x = x/(np.abs(x).max()+1e-6) * np.exp(-t*1.6) * np.minimum(1, t/0.03)
    return np.stack([x, x], 1).astype(np.float32)

def bark():
    n = int(0.22*SR); t = np.arange(n)/SR; rng = np.random.default_rng(3)
    f0 = 520 - 900*t
    x = np.sin(2*np.pi*np.cumsum(f0)/SR) * 0.6 + rng.normal(0, 0.35, n)
    x = np.convolve(x, np.ones(6)/6, mode="same") * np.exp(-t*12) * np.minimum(1, t/0.01)
    return np.stack([x, x], 1).astype(np.float32)

def drone(dur):
    t = np.arange(int(dur*SR))/SR
    x = 0.2*np.sin(2*np.pi*55*t) + 0.12*np.sin(2*np.pi*82.5*t + np.sin(2*np.pi*0.2*t))
    x *= np.minimum(1, t/1.5)*np.minimum(1, (dur-t)/1.5)
    return np.stack([x, x], 1).astype(np.float32)

def build(voice, out):
    tl = timeline(voice)
    total = tl[-1]["end"] + 0.2
    N = int(total*SR)
    V = np.zeros((N, 2), np.float32)
    # voice
    vmask = np.zeros(N, np.float32)
    for s in tl:
        x = load(f"/home/claude/work/vo_{voice}/{s['i']:03d}.wav")
        x = x / (np.max(np.abs(x)) + 1e-6) * 0.7
        a = int(s["vstart"]*SR); b = min(N, a+len(x))
        V[a:b] += x[:b-a]
        vmask[a:b] = 1
    # duck envelope
    k = int(0.25*SR)
    sm = np.convolve(vmask, np.ones(k)/k, mode="same")
    duck = 1.0 - 0.55*np.clip(sm, 0, 1)

    # music sections: (first line idx, file, gain)
    def idx(prefix):
        for s in tl:
            if s["text"].replace("\u0301", "").startswith(prefix):
                return s["i"]
        raise KeyError(prefix)
    import script as _sc
    if getattr(_sc, "MUSIC", None):
        sections = [(0 if p is None else idx(p), n) for p, n in _sc.MUSIC]
    else:
        cyc = ["Night Attack", "Hidden Truth", "Dark Hallway", "Horror Mytery"]
        sections = [(i, cyc[(i // 9) % 4]) for i in range(0, len(tl) - 2, 9)] + [(len(tl) - 2, "Horror Suspense")]
    M = np.zeros((N, 2), np.float32)
    starts = [tl[i]["start"] for i, _ in sections] + [total]
    for j, (i, name) in enumerate(sections):
        a, b = starts[j], starts[j+1]
        x = load(f"{MUS}/{name}.mp3")
        x = x / rms(x) * 0.05
        L = int((b-a+1.0)*SR)
        reps = int(np.ceil(L/len(x)))
        x = np.concatenate([x]*reps)[:L]
        fi = int(0.8*SR)
        env = np.ones(L, np.float32)
        env[:fi] = np.linspace(0, 1, fi); env[-fi:] = np.linspace(1, 0, fi)
        x = x*env[:, None]
        sa = int(a*SR); sb = min(N, sa+L)
        M[sa:sb] += x[:sb-sa]
    M *= duck[:, None]
    D = np.zeros((N, 2), np.float32)
    # sfx events
    E = np.zeros((N, 2), np.float32)
    def add(t, x, g=1.0):
        sa = int(t*SR)
        if sa < 0 or sa >= N:
            return
        sb = min(N, sa+len(x))
        E[sa:sb] += x[:sb-sa]*g
    cache = {}
    def f(cat, sid):
        key = (cat, sid)
        if key not in cache:
            x = load(sfxf(cat, sid)); cache[key] = x
        return cache[key]
    prevcard = False
    for s in tl:
        sp = s["spec"]; t0 = s["start"]; d = s["end"]-s["start"]; txt = s["text"].replace("\u0301", "")
        iscard = "card" in sp
        if iscard and not prevcard:
            add(t0, f("whooshes", "whoosh-medium-soft"), 0.5); add(t0+0.15, f("pops", "pop-medium-in"), 0.5)
        prevcard = iscard
        if _is(sp.get("card"), ("title",)):
            add(t0, f("reverse-whooshes", "reverse-whoosh-long-strong"), 0.6); add(t0+0.32*d, f("cinematic-hits", "cinematic-drum-big"), 0.7)
        if any(p[0] == "rain" for p in sp.get("post", [])):
            add(t0, rainsnd(d+0.3), 0.5)
        if any(p[0] == "flash" for p in sp.get("fx", [])):
            add(t0+0.05, thunder(), 0.9)
        if any(p[0] == "water" for p in sp.get("post", [])):
            add(t0, rainsnd(d+0.3, 260), 0.45)
        dogs = [p for p in sp.get("post", []) if p[0] == "dog" and p[5] == "bark"]
        if dogs:
            for kk in (0.1, 0.32):
                add(t0 + kk*d, bark(), 0.8)
        if any(p[0] == "fire" for p in sp.get("post", [])):
            add(t0, rainsnd(d+0.2, 2)*0.6, 0.35)
        if any(p[0] == "steam" for p in sp.get("post", [])):
            add(t0, rainsnd(d+0.2, 1), 0.25)
        if any(p[0] in ("land", "doorview") for p in sp.get("pre", [])):
            add(t0, rainsnd(d+0.2, 80)*1.5, 0.35)
        if "Smash! Wee-woo" in txt:
            add(t0 + 0.3, siren(d + 2.0), 0.4)
        if sp.get("clock"):
            add(t0, f("time", "time-clock"), 0.5)
        if txt.startswith("Knock. Knock. Knock."):
            for kk in (0.05, 0.35, 0.65):
                add(t0 + kk*d, knock(), 0.9)
        if txt.startswith(("Bang-bang-bang", "Bang!", "Knock-knock-knock")) or "Bang-bang-bang" in txt:
            for kk in (0.02, 0.09, 0.16):
                add(t0 + kk*d, knock(), 1.0)
        if "Vroooom" in txt or "VROOM" in str(sp.get("fx", "")):
            add(t0 + 0.5*d, f("booms-and-bass", "bass-rumble-medium"), 0.6)
        if "open up" in txt:
            add(t0, f("booms-and-bass", "bass-rumble-medium"), 0.4)
        if sp.get("alarm"):
            add(t0, siren(d), 0.35)
        if sp.get("chat"):
            n = len(sp["chat"])
            for q in range(n):
                add(t0 + (0.05 + q*0.8/n)*d, f("pops", "pop-small-in"), 0.4)
        if sp.get("shake"):
            add(t0, f("whooshes", "whoosh-fast-hard"), 0.3)
        for fx in sp.get("fx", []) + sp.get("post", []) + sp.get("pre", []) + sp.get("over", []):
            k = fx[0]
            if k == "fstamp":
                add(t0 + 0.05, f("whooshes", "whoosh-fast-hard"), 0.35); add(t0 + 0.25, f("cinematic-hits", "cinematic-metal-big"), 0.3)
                continue
            if k == "t":
                w = fx[1]; dl = fx[5] if len(fx) > 5 else 0
                tt = t0 + dl*d
                if "CHOMP" in w: add(tt, f("impacts", "impact-heavy-hard"), 0.7)
                elif "CLICK" in w: add(tt, f("mechanical", "mechanical-switch-heavy"), 0.8)
                elif "CRASH" in w:
                    add(t0 + 0.05*d, f("mechanical", "mechanical-ratchet-heavy"), 0.7); add(tt, f("mechanical", "mechanical-shutter-heavy"), 0.8)
                elif "BOOM" in w or "BANG" in w or "CLANG" in w or "SMASH" in w: add(tt, f("impacts", "impact-heavy-hard"), 0.6); add(tt+0.4, f("impacts", "impact-heavy-hard"), 0.5)
                elif "SHUFFLE" in w: add(tt, scuff(0.4, int(tt) % 7), 0.7)
                elif "RING!" == w: add(tt, f("time", "time-alarm"), 0.4) if False else add(tt, clinks(4, 0.1), 0.5)
                elif "clink" in w: add(tt, clinks(3, 0.2), 0.6)
                elif "RIIII" in w or "RIIING" in w: add(tt, clinks(14, 0.05), 0.9)
                elif "MISTAKE" in w or "LOCKDOWN" in w or "CLOSED" in w: add(tt, f("cinematic-hits", "cinematic-metal-big"), 0.45)
                elif "POP" in w: add(tt, f("pops", "pop-medium-in"), 0.7)
                elif "tap-tap" in w:
                    add(tt, knock(), 0.4); add(tt+0.25, knock(), 0.4)
                elif "wee-woo" in w: add(t0, siren(d), 0.5)
                else: add(tt, f("pops", "pop-small-in"), 0.35)
            elif k == "tag":
                add(t0 + 0.3, f("whooshes", "whoosh-medium-soft"), 0.35)
            elif k == "heartbeat":
                add(t0, heartbeat(95, d), 0.6)
            elif k == "lights_off":
                add(t0 + fx[1]*d, f("digital", "digital-power-down"), 0.8)
            elif k == "bite":
                add(t0 + fx[1]*d, f("impacts", "impact-deep-hard"), 0.5)
            elif k == "msg":
                add(t0 + (fx[2] if len(fx) > 2 else 0)*d, f("notifications", "notification-error-clear") if False else f("pops", "pop-medium-in"), 0.5)
            elif k == "steam":
                add(t0, f("whooshes", "whoosh-medium-soft"), 0.4)
            elif k in ("van", "car") and isinstance(fx[1], tuple):
                add(t0, f("whooshes", "whoosh-fast-hard"), 0.35)
        if _is(sp.get("card"), ("sub",)):
            add(t0 + 0.65*d, f("interface", "click-button-firm"), 0.6); add(t0 + 0.66*d, f("celebration", "celebration-popper"), 0.4)
    mix = V + M + D + E*0.8
    mix = np.clip(mix, -1, 1)
    tmp = out + ".raw.wav"
    import wave
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix*32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", str(SR), "-c:a", "aac", "-b:a", "192k", out], check=True)
    print("audio", round(total, 1))

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
