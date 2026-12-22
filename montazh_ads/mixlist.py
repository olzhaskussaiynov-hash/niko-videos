# Звук для rlist.py: голос (vo_<модуль>) + музыка с дакингом + whoosh/pop → final_<модуль>.mp4 (loudnorm -14 LUFS)
import json, sys, os, subprocess, numpy as np
NAME = sys.argv[1]; SR = 44100; tl = json.load(open(f"tl_{NAME}.json")); T = tl["T"]; L = int(T * SR) + SR; ST = tl["style"]
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(D, "..", "assets", "sfx") + "/"
def load(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).copy()
v = np.zeros(L, np.float32); s = np.zeros(L, np.float32)
wh = load(S + "whooshes/whoosh-medium-soft.wav"); pop = load(S + "pops/pop-small-in.wav")
def add(b, x, t, g): a = int(t * SR); e = min(L, a + len(x)); b[a:e] += x[:e - a] * g
for i, c in enumerate(tl["cuts"]):
    add(v, load(f"vo_{NAME}/{i:03d}.wav"), c + 0.15, 1.0)
    if i > 0: add(s, wh, max(c - 0.1, 0), 0.25 if ST != 4 else 0.08)
for p in tl["pops"]: add(s, pop, p, 0.3 if ST != 4 else 0.15)
m = load(os.path.join(D, "music.mp3")); m = np.tile(m, int(L / len(m)) + 2)[:L]
env = np.convolve(np.abs(v), np.ones(13000) / 13000, "same"); duck = np.clip(1 - env * 6, 0.45, 1)
e = int(T * SR); mix = (v + s + m * (0.13 if ST != 4 else 0.10) * duck)[:e]; mix[-SR:] *= np.linspace(1, 0, SR)
np.stack([mix, mix], 1).astype(np.float32).tofile(f"t_{NAME}.f32")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"v_{NAME}.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f"t_{NAME}.f32",
                "-af", "loudnorm=I=-14:TP=-1.5", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"final_{NAME}.mp4"], check=True)
os.remove(f"t_{NAME}.f32"); print("ok", NAME)
