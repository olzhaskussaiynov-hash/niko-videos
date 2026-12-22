import json,sys,subprocess,numpy as np
lang=sys.argv[1]; SR=44100; tl=json.load(open(f"tl_{lang}.json")); T=tl["T"]; L=int(T*SR)+SR
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).copy()
v=np.zeros(L,np.float32); s=np.zeros(L,np.float32)
import os; S=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets","sfx")+"/"
clk=load(S+"mechanical/mechanical-ratchet-heavy.wav")[:int(0.4*SR)]; wh=load(S+"whooshes/whoosh-medium-soft.wav")
def add(b,x,t,g): a=int(t*SR); e=min(L,a+len(x)); b[a:e]+=x[:e-a]*g
for i,c in enumerate(tl["cuts"]):
    add(v,load(f"vo_{lang}/{i:03d}.wav"),c+0.15,1.0)
    if i>0: add(s,wh,max(c-0.1,0),0.3)
    if 1<=i<=7: add(s,clk,c+0.3,0.35)
m=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"music.mp3")); m=np.tile(m,3)[:L]
env=np.convolve(np.abs(v),np.ones(13000)/13000,"same"); duck=np.clip(1-env*6,0.45,1)
e=int(T*SR); mix=(v+s+m*0.13*duck)[:e]; mix[-SR:]*=np.linspace(1,0,SR)
np.stack([mix,mix],1).astype(np.float32).tofile("t.f32")
subprocess.run(["ffmpeg","-v","error","-y","-i",f"v9_{lang}.mp4","-f","f32le","-ar",str(SR),"-ac","2","-i","t.f32","-af","loudnorm=I=-14:TP=-1.5","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",f"plugins7_{lang}.mp4"],check=True)
