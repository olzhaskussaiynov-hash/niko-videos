import os, sys, json, time, wave, subprocess, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib; LINES=importlib.import_module(os.environ.get("SCRIPT","script")).LINES

BASE = "https://api.lumean.app/api/public"
KEY = open(os.path.expanduser("~/.lumean_key")).read().strip()
HD = {"X-API-KEY": KEY, "Content-Type": "application/json"}
VOICE = "ZHIn0jcgR6VIvVAXkwWV"  # Bryan
out = ""+os.environ.get("VODIR","vo")+""
os.makedirs(out, exist_ok=True)
speed = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
only = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None

def req(method, path, **kw):
    for i in range(6):
        try:
            r = requests.request(method, BASE+path, headers=HD, timeout=60, **kw)
            return r.json()
        except Exception as e:
            time.sleep(2+i*2)
    raise RuntimeError(path)

tpl = req("POST", "/templates", json={"service_key": "elevenlabs", "name": f"v3999-ru-{int(time.time())}",
    "config": {"tts_settings": {"mode": "mode_v1", "model_id": "eleven_v4", "language_code": os.environ.get("LANG_CODE","ru"),
    "voice_id": VOICE, "advanced_voice_settings": True,
    "voice_settings": {"stability": 0.45, "similarity_boost": 0.75, "style": 0.35, "use_speaker_boost": True, "speed": speed}}}})
tid = tpl["data"]["id"]

todo = list(range(len(LINES))) if only is None else only
pending = {}
def submit(i):
    r = req("POST", "/orders", json={"template_id": tid, "input_text": LINES[i][0]})
    if not r.get("success"):
        print("submit fail", i, r); return None
    return r["data"]["id"]

def fetch(i, oid):
    while True:
        r = req("GET", f"/orders/{oid}")
        st = r["data"].get("status")
        if st in ("completed", "result_delivered"):
            path = r["data"]["result"]["files"][0]
            u = req("POST", "/storage/url", json={"path": path, "download": True})
            url = u["data"]["url"] if isinstance(u["data"], dict) else u["data"]
            for k in range(6):
                try:
                    b = requests.get(url, timeout=120).content
                    break
                except Exception:
                    time.sleep(3)
            open(f"{out}/{i:03d}.mp3", "wb").write(b)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{out}/{i:03d}.mp3", "-ar", "44100", "-ac", "1",
                            f"{out}/{i:03d}.wav"], check=True)
            return True
        if st in ("failed", "error", "cancelled"):
            print("fail", i, r["data"]); return False
        time.sleep(1.5)

q = list(todo)
active = {}
while q or active:
    while q and len(active) < 6:
        i = q.pop(0); oid = submit(i)
        if oid: active[i] = oid
        else:
            q.insert(0, i)
            if not active:
                time.sleep(5)
            break
    if not active:
        continue
    # poll oldest
    i = min(active)
    fetch(i, active.pop(i))
    print("done", i, flush=True)

durs = []
for i in range(len(LINES)):
    with wave.open(f"{out}/{i:03d}.wav") as wf:
        durs.append(wf.getnframes()/wf.getframerate())
json.dump(durs, open(f"{out}/durs.json", "w"))
print(len(durs), round(sum(durs), 1))
