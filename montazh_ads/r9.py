import sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
lang=sys.argv[1]; W,H,FPS=1080,1920,30
FN="/usr/share/fonts/opentype/inter/"; DJ="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CY=(40,200,255); WHITE=(240,244,248); GREY=(130,140,152)
def f(n,s): return ImageFont.truetype(FN+n,s)
durs=json.load(open(f"vo_{lang}/durs.json"))
T={"ru":dict(t1="бесплатных плагинов",t2="для Claude",t3="без монтажки!",
  items=[("HyperFrames","от HeyGen","описываешь словами → видео"),("Remotion","видео кодом","кадр за кадром"),("Эмиль Ковальски","навыки анимаций","плавно, как в дорогих приложениях"),
  ("taste-skill","≈ 80 000 звёзд","без шаблонного дизайна"),("impeccable","24 команды","проверка · отступы · шрифты"),("frontend-design","Anthropic","официальный навык"),("UI UX Pro Max","192 палитры","74 пары шрифтов")],
  c1="Как я монтирую с ними",c2="с телефона",c3="напиши в директ:",off="официальный"),
 "kz":dict(t1="тегін плагин",t2="Claude үшін",t3="монтаж бағдарламасыз!",
  items=[("HyperFrames","HeyGen-нен","сөзбен сипатта → видео"),("Remotion","кодпен видео","кадр-кадрмен"),("Эмиль Ковальски","анимация дағдылары","қымбат қосымшалардағыдай"),
  ("taste-skill","≈ 80 000 жұлдыз","шаблон дизайнсыз"),("impeccable","24 команда","тексеру · шегініс · қаріп"),("frontend-design","Anthropic","ресми дағды"),("UI UX Pro Max","192 палитра","74 қаріп жұбы")],
  c1="Телефоннан монтажға",c2="қалай қолданамын",c3="директке жаз:",off="ресми")}[lang]
# background
bg=np.zeros((H,W,3),np.float32); bg[:]=(20,16,14)
yy,xx=np.mgrid[:H,:W]; r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.45)/H)**2)
bg*= (1.15-0.9*r)[...,None]; bg+=np.random.RandomState(1).normal(0,3,(H,W,1))
BG=np.clip(bg,0,255).astype(np.uint8)
NC=7; XS=[140+i*(800/6) for i in range(NC)]; SOCK_Y=470
def ease(p): p=min(max(p,0),1); return 1-(1-p)**3
def spring(p):
    p=min(max(p,0),1); c=1.70158; return 1+(c+1)*(p-1)**3+c*(p-1)**2
def draw_static(d, plugged, active, t):
    # socket bar
    d.rounded_rectangle((70,SOCK_Y-10,W-70,SOCK_Y+70),26,fill=(28,32,38),outline=(48,54,64),width=2)
    for i,x in enumerate(XS):
        on=i<plugged
        d.rounded_rectangle((x-30,SOCK_Y+8,x+30,SOCK_Y+40),8,fill=(12,14,18))
        col=CY if on else (60,66,76)
        d.ellipse((x-7,SOCK_Y+48,x+7,SOCK_Y+62),fill=col)
def plug_y(i,plugged,active,t,start):
    hang=300+8*np.sin(t*1.7+i)
    if i<plugged-1 or (i==plugged-1 and active is None): return SOCK_Y-95
    if i==plugged-1: return hang+(SOCK_Y-95-hang)*spring((t-start)/0.35)
    return hang
def frame_base(plugged,active_start,t):
    im=Image.fromarray(cv2.cvtColor(BG,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im,"RGBA")
    draw_static(d,plugged,None,t)
    for i,x in enumerate(XS):
        y=plug_y(i,plugged,active_start,t,active_start if active_start is not None else 0)
        sw=6*np.sin(t*1.3+i*0.8)*(0 if i<plugged else 1)
        d.line([(x,0),(x+sw*0.5,y*0.5),(x+sw,y)],fill=(34,38,46),width=14)
        on=i<plugged
        d.rounded_rectangle((x+sw-32,y,x+sw+32,y+95),14,fill=(44,50,60),outline=CY if on else (70,78,90),width=3)
        d.rectangle((x+sw-14,y+95,x+sw-8,y+112),fill=(150,160,170)); d.rectangle((x+sw+8,y+95,x+sw+14,y+112),fill=(150,160,170))
        if on: d.ellipse((x+sw-6,y+40,x+sw+6,y+52),fill=CY)
    arr=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
    # glow on lit leds
    if plugged:
        g=np.zeros((H//4,W//4,3),np.uint8)
        for i in range(plugged): cv2.circle(g,(int(XS[i]/4),int((SOCK_Y+55)/4)),10,(255,200,40),-1)
        g=cv2.GaussianBlur(g,(0,0),6); arr=cv2.add(arr,cv2.resize(g,(W,H)))
    return arr
def text_img(t,font,col,maxw=980):
    w=int(font.getlength(t))+20; im=Image.new("RGBA",(max(w,10),font.size+40),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((10,(font.size+40)//2),t,font=font,fill=col,anchor="lm"); return np.array(im)
def fit(t,name,size,maxw=960):
    while f(name,size).getlength(t)>maxw: size-=4
    return f(name,size)
def blend(fr,ov,x,y,a=1.0):
    h,w=ov.shape[:2]; x,y=int(x),int(y)
    if a<=0.01: return
    xa,ya=max(0,x),max(0,y); xb,yb=min(W,x+w),min(H,y+h)
    if xb<=xa or yb<=ya: return
    o=ov[ya-y:yb-y,xa-x:xb-x]; al=o[...,3:4].astype(np.float32)/255*a
    fr[ya:yb,xa:xb]=(fr[ya:yb,xa:xb]*(1-al)+o[...,2::-1]*al).astype(np.uint8)
def mini(i,t,lt):
    im=Image.new("RGBA",(900,380),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,899,379),30,fill=(24,28,34,235),outline=(52,60,72),width=2)
    p=ease(t/0.8)
    if i==0:
        d.text((90,190),"</>",font=f("Inter-Black.otf",90),fill=CY,anchor="mm")
        d.line([(200,190),(200+300*p,190)],fill=WHITE,width=6)
        if p>0.95: d.polygon([(500,190),(480,175),(480,205)],fill=WHITE)
        d.rounded_rectangle((560,90,840,290),20,outline=WHITE,width=4)
        if p>0.6: d.polygon([(680,150),(680,230),(750,190)],fill=CY)
    elif i==1:
        for k,(a,b) in enumerate([(60,330),(360,560),(590,840)]): d.rounded_rectangle((a,140,b,190),12,fill=(40,120,170) if k!=1 else CY)
        for k,(a,b) in enumerate([(60,260),(300,700)]): d.rounded_rectangle((a,220,b,250),10,fill=(70,80,95))
        x=60+780*((t*0.35)%1); d.line([(x,100),(x,290)],fill=WHITE,width=4)
    elif i==2:
        pts=[(80+700*s, 300-230*(1-(1-s)**3)) for s in np.linspace(0,1,40)]; d.line(pts,fill=CY,width=6)
        s=(t*0.6)%1; x=80+700*s; y=300-230*(1-(1-s)**3); d.ellipse((x-14,y-14,x+14,y+14),fill=WHITE)
        d.line([(80,300),(800,300)],fill=(70,80,95),width=2)
    elif i==3:
        n=int(79800*ease(t/1.2)); d.text((450,120),f"★ {n:,}".replace(","," "),font=f("Inter-Black.otf",84),fill=CY,anchor="mm")
        for k in range(3):
            d.rounded_rectangle((120,220+k*45,780,234+k*45),7,fill=(60,68,80)); v=(0.3+0.25*k+0.1*np.sin(t*2+k))
            d.ellipse((120+660*v-14,213+k*45,120+660*v+14,241+k*45),fill=WHITE)
    elif i==4:
        for k,w in enumerate(lt["checks"]):
            if t>0.3+0.4*k:
                y=80+k*85; d.ellipse((80,y,130,y+50),fill=CY); d.text((105,y+27),"✓",font=ImageFont.truetype(DJ,34),fill=(10,14,20),anchor="mm")
                d.text((160,y+25),w,font=f("Inter-ExtraBold.otf",48),fill=WHITE,anchor="lm")
    elif i==5:
        d.text((200,190),"Aa",font=f("Inter-Black.otf",200),fill=WHITE,anchor="mm")
        for k,c in enumerate([(40,200,255),(255,255,255),(255,120,80),(255,200,60),(120,220,140)]):
            if t>0.2*k: d.ellipse((430+k*80,120,490+k*80,180),fill=c)
        d.rounded_rectangle((430,230,780,290),30,fill=(30,90,200)); d.text((605,260),lt["off"],font=f("Inter-ExtraBold.otf",36),fill=WHITE,anchor="mm")
    elif i==6:
        rs=np.random.RandomState(7)
        n=int(96*ease(t/1.0))
        for k in range(n):
            cx=60+(k%16)*36; cy=60+(k//16)*42; c=tuple(int(v) for v in rs.randint(40,255,3))
            d.rounded_rectangle((cx,cy,cx+30,cy+34),6,fill=c)
        d.text((800,120),"192",font=f("Inter-Black.otf",80),fill=CY,anchor="mm"); d.text((800,250),"74 Aa",font=f("Inter-Black.otf",60),fill=WHITE,anchor="mm")
    return np.array(im)
CHECKS={"ru":["аудит","отступы","шрифты"],"kz":["аудит","шегініс","қаріп"]}[lang]
segs=[0.15+d+0.25 for d in durs]
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p",f"v9_{lang}.mp4"],stdin=subprocess.PIPE)
cuts=[];t0=0;cache={}
def C(k,fn):
    if k not in cache: cache[k]=fn()
    return cache[k]
for si,du in enumerate(segs):
    n=int(round(du*FPS)); cuts.append(t0)
    for k in range(n):
        t=k/FPS; T_=t0+t
        if si==0:
            fr=frame_base(0,None,T_)
            s=spring(t/0.4)
            blend(fr,C("seven",lambda:text_img("7",f("Inter-Black.otf",420),WHITE)),90,560,min(1,s))
            blend(fr,C("t1",lambda:text_img(T["t1"],fit(T["t1"],"Inter-Black.otf",78,640),WHITE)),380,700,ease((t-0.2)/0.3))
            blend(fr,C("t2",lambda:text_img(T["t2"],fit(T["t2"],"Inter-Black.otf",78,640),WHITE)),380,800,ease((t-0.35)/0.3))
            blend(fr,C("t3",lambda:text_img(T["t3"],fit(T["t3"],"Inter-BlackItalic.otf",96,940),CY)),70,1080,ease((t-0.8)/0.3))
        elif si<=7:
            i=si-1; fr=frame_base(si,0,t) if False else None
            # plugging animation: plug i drops during first 0.35s
            im_plugged=si
            fr=frame_base(im_plugged,True,t) if False else frame_base(im_plugged-1,None,T_)
            # animate current plug separately
            x=XS[i]; y=300+(SOCK_Y-95-300)*spring(t/0.35)
            if t<0.4:
                pass
            fr=frame_base(im_plugged,None,T_) if t>=0.35 else fr
            if t<0.35:
                im=Image.fromarray(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im)
                d.rounded_rectangle((x-36,280,x+36,y+100),14,fill=(20,16,14)) if False else None
                d.line([(x,0),(x,y)],fill=(34,38,46),width=14)
                d.rounded_rectangle((x-32,y,x+32,y+95),14,fill=(44,50,60),outline=CY,width=3)
                fr=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
            if 0.3<t<0.45:
                g=np.zeros_like(fr); cv2.circle(g,(int(x),SOCK_Y+20),int(90*(t-0.3)/0.15),(255,210,90),-1); fr=cv2.addWeighted(fr,1,cv2.GaussianBlur(g,(0,0),25),0.5,0)
            name,sub,key=T["items"][i]
            blend(fr,C(("n",i),lambda:text_img(f"0{i+1}",f("Inter-Black.otf",54),CY)),70,600,ease((t-0.25)/0.3))
            blend(fr,C(("nm",i),lambda:text_img(name,fit(name,"Inter-Black.otf",104),WHITE)),62,660,ease((t-0.3)/0.3))
            blend(fr,C(("sb",i),lambda:text_img(sub,f("Inter-SemiBold.otf",46),GREY)),70,790,ease((t-0.4)/0.3))
            m=mini(i,max(0,t-0.6),{"checks":CHECKS,"off":T["off"]})
            blend(fr,m,90,900+int(40*(1-ease((t-0.5)/0.4))),ease((t-0.5)/0.4))
            blend(fr,C(("k",i),lambda:text_img(key,fit(key,"Inter-ExtraBold.otf",56),WHITE)),70,1310,ease((t-0.9)/0.3))
        else:
            fr=frame_base(7,None,T_)
            blend(fr,C("c1",lambda:text_img(T["c1"],fit(T["c1"],"Inter-Black.otf",84),WHITE)),70,660,ease(t/0.3))
            blend(fr,C("c2",lambda:text_img(T["c2"],fit(T["c2"],"Inter-Black.otf",84),WHITE)),70,770,ease((t-0.15)/0.3))
            blend(fr,C("c3",lambda:text_img(T["c3"],f("Inter-ExtraBold.otf",54),GREY)),70,960,ease((t-0.5)/0.3))
            im=Image.new("RGBA",(940,170),(0,0,0,0)); d=ImageDraw.Draw(im)
            d.rounded_rectangle((0,0,939,169),30,outline=CY,width=5,fill=(16,30,40,230))
            word="МОНТАЖ"[:int(min(6,max(0,(t-0.8)/0.12)))]
            d.text((50,85),word+("|" if int(t*2)%2==0 else " "),font=f("Inter-Black.otf",96),fill=CY,anchor="lm")
            blend(fr,np.array(im),70,1050,ease((t-0.6)/0.3))
        if k<2 and si>0: fr=cv2.addWeighted(fr,0.8,np.full_like(fr,255),0.2,0)
        enc.stdin.write(fr.tobytes())
    t0+=n/FPS
enc.stdin.close(); enc.wait(); json.dump({"cuts":cuts,"T":t0},open(f"tl_{lang}.json","w")); print(lang,t0)
