"""Niko's Diary pipeline driver. Work dir: /home/claude/work (engine files + script.py + extraN.py + day.txt).

python3 make_day.py stills   -> fake durations + contact sheets (QA before voicing)
python3 make_day.py voice    -> Lumean voice (speed 1.2), retries missing lines, trims silence, checks length >= 540 s
python3 make_day.py render   -> 2 parallel render chunks + audio mix + mux + compress (< 95 MB) + QA frames
Exit code != 0 means: something is broken -> do NOT publish, tell the user.
"""
import os, sys, json, glob, subprocess, wave, shutil, time
import numpy as np

WORK = "/home/claude/work"
MIN_LEN = 540.0      # 9:00
MAX_MB = 95          # GitHub hard limit is 100 MB per file
sys.path.insert(0, WORK)
os.chdir(WORK)

def sh(cmd, **kw):
    print("+", cmd, flush=True)
    return subprocess.run(cmd, shell=True, **kw)

def lines():
    import importlib, script
    importlib.reload(script)
    return script.LINES

def sheets(folder, prefix):
    from PIL import Image
    fs = sorted(glob.glob(f"{folder}/*.png"))
    out = []
    for k in range(0, len(fs), 30):
        im = Image.new("RGB", (6*320, 5*180))
        for j, f in enumerate(fs[k:k+30]):
            im.paste(Image.open(f).convert("RGB").resize((320, 180)), ((j % 6)*320, (j//6)*180))
        p = f"{WORK}/{prefix}{k//30}.jpg"; im.save(p); out.append(p)
    print("sheets:", out)

def stills():
    L = lines()
    os.makedirs(f"{WORK}/vo_fake", exist_ok=True)
    json.dump([max(1.0, len(t.split())/2.35) for t, _ in L], open(f"{WORK}/vo_fake/durs.json", "w"))
    words = sum(len(t.split()) for t, _ in L)
    print(f"lines={len(L)} words={words} (need ~1300 words for 9+ min)")
    shutil.rmtree(f"{WORK}/stills", ignore_errors=True)
    r = sh("python3 render2.py stills fake")
    if r.returncode: sys.exit("STILLS FAILED")
    sheets(f"{WORK}/stills", "sheet")

def trim():
    n = len(lines()); durs = []
    os.makedirs(f"{WORK}/vo_raw", exist_ok=True)
    for i in range(n):
        f = f"{WORK}/vo_bryan/{i:03d}.wav"; raw = f"{WORK}/vo_raw/{i:03d}.wav"
        if not os.path.exists(raw):
            shutil.copy(f, raw)
        w = wave.open(raw); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        env = np.abs(x.astype(np.float32)); th = 0.02*env.max()
        idx = np.where(env > th)[0]; a = max(0, idx[0]-int(0.04*sr)); b = min(len(x), idx[-1]+int(0.08*sr))
        o = wave.open(f, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(x[a:b].tobytes()); o.close()
        durs.append((b-a)/sr)
    json.dump(durs, open(f"{WORK}/vo_bryan/durs.json", "w"))
    return durs

def voice():
    n = len(lines())
    for attempt in range(4):
        missing = [i for i in range(n) if not os.path.exists(f"{WORK}/vo_bryan/{i:03d}.wav")]
        if not missing:
            break
        arg = "" if len(missing) == n else ",".join(map(str, missing))
        sh(f"python3 lumean.py 1.2 {arg}".strip())
    missing = [i for i in range(n) if not os.path.exists(f"{WORK}/vo_bryan/{i:03d}.wav")]
    if missing:
        sys.exit(f"VOICE FAILED, missing lines: {missing}")
    trim()
    from render2 import timeline
    total = timeline("bryan")[-1]["end"]
    print(f"TOTAL {total:.1f}s")
    if total < MIN_LEN:
        print(f"TOO SHORT: {total:.1f}s < {MIN_LEN}s -> add action lines, voice only the new ones "
              f"(python3 lumean.py 1.2 i,j,k after renaming old wavs), then run voice again")
        sys.exit(3)

def render():
    from render2 import timeline
    total = timeline("bryan")[-1]["end"]
    if total < MIN_LEN:
        sys.exit(f"TOO SHORT {total:.1f}")
    half = round(total/2, 1)
    p1 = subprocess.Popen(f"python3 render2.py render bryan 0 {half} part1.mp4 > r1.log 2>&1", shell=True)
    p2 = subprocess.Popen(f"python3 render2.py render bryan {half} {total+0.2:.1f} part2.mp4 > r2.log 2>&1", shell=True)
    r = sh("python3 audio2.py bryan audio.m4a")
    p1.wait(); p2.wait()
    if r.returncode or p1.returncode or p2.returncode:
        sys.exit("RENDER/AUDIO FAILED (see r1.log r2.log)")
    open("list.txt", "w").write("file part1.mp4\nfile part2.mp4\n")
    sh("ffmpeg -v error -y -f concat -safe 0 -i list.txt -i audio.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest full.mp4")
    crf = 24
    while True:
        sh(f"ffmpeg -v error -y -i full.mp4 -c:v libx264 -preset veryfast -crf {crf} -pix_fmt yuv420p -c:a copy -movflags +faststart final.mp4")
        mb = os.path.getsize("final.mp4")/1e6
        print(f"final.mp4 crf {crf}: {mb:.1f} MB")
        if mb < MAX_MB or crf >= 32:
            break
        crf += 2
    dur = float(subprocess.run("ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4", shell=True,
                               capture_output=True, text=True).stdout.strip() or 0)
    print(f"final duration {dur:.1f}s")
    if dur < MIN_LEN or mb >= 100:
        sys.exit("FINAL CHECK FAILED")
    os.makedirs("qa", exist_ok=True)
    for k, t in enumerate(np.linspace(2, dur-5, 12)):
        sh(f"ffmpeg -v error -y -ss {t:.1f} -i final.mp4 -frames:v 1 qa/{k:02d}.png")
    sheets(f"{WORK}/qa", "qa_sheet")

if __name__ == "__main__":
    {"stills": stills, "voice": voice, "render": render, "trim": trim}[sys.argv[1]]()
