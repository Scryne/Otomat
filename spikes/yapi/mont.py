"""Kareler + yazı + ses → keson_ornek.mp4. Ses: Ming anlatımı, işlemsel ortam (nehir, basınçlı hava uğultusu, kazma/kürek vuruşları), müzik."""
import re,subprocess,sys,wave,math; import numpy as np; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont
K=Path(__file__).parent; SR=48000; SON=552; T=SON/24; n=int(T*SR); rg=np.random.default_rng(3); t=np.arange(n)/SR
def oku(p,sr=SR):
    r=subprocess.run(["ffmpeg","-v","error","-i",str(p),"-f","f32le","-ac","1","-ar",str(sr),"-"],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
def bant(x,a,b):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); F*=1/(1+(f/b)**4)*(1-1/(1+(f/max(a,1))**4)); return np.fft.irfft(F,len(x))
def egri(*p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
gur=rg.standard_normal(n); nr=lambda x:x/np.abs(x).max()
nehir=nr(bant(gur,150,900))*(1+.5*np.sin(t*1.7))*egri((0,.10),(1.6,.10),(2.4,0),(T,0))
derin=nr(bant(rg.standard_normal(n),25,120))*egri((0,0),(1.6,.05),(2.6,.34),(6.8,.22),(8,.10),(18.2,.10),(20,.30),(T,.30))
hava=nr(bant(rg.standard_normal(n),700,3200))*(1+.25*np.sin(2*np.pi*.8*t))*egri((0,0),(5.4,0),(7.4,.035),(18.2,.035),(19.6,0),(T,0))
oda=np.zeros(n+SR*2)
def vur(an,guc,tur):
    m=int(.45*SR); q=np.arange(m)/SR
    if tur=="kazma": x=sum(a*np.sin(2*np.pi*f*q+rg.uniform(0,6))*np.exp(-q*d) for f,a,d in((1830*rg.uniform(.94,1.06),.25,38),(3120,.14,55),(170,.8,30)))+bant(rg.standard_normal(m),300,3500)*np.exp(-q*45)*1.2
    elif tur=="kaz": x=bant(rg.standard_normal(m),900,5200)*np.exp(-((q-.10)/.075)**2)*1.1
    else: x=bant(rg.standard_normal(m),180,1600)*np.exp(-q*16)*.8
    i=int(an*SR)
    if 0<=i<n: oda[i:i+m]+=x*guc
for faz,hiz,g,tur in((0,1,1.,"kazma"),(1.1,.9,.45,"kazma"),(.6,1.05,.4,"kazma"),(1.7,.95,.35,"kazma"),(.3,.95,.8,"kaz"),(1.6,1.05,.8,"kaz"),(2.,.9,.35,"kaz")):
    c=2.6 if tur=="kazma" else 3.1
    for k in range(20):
        if tur=="kazma": vur((k*c+1.35-faz)/hiz,g*rg.uniform(.7,1),"kazma")
        else: vur((k*c+.45-faz)/hiz,g*rg.uniform(.7,1),"kaz"); vur((k*c+2.5-faz)/hiz,g*.7,"dok")
yk=np.zeros_like(oda)   # tahta odanın kısa yankısı
for d,a in((.013,.5),(.029,.4),(.047,.3),(.083,.22),(.131,.14),(.21,.08)): i=int(d*SR); yk[i:]+=oda[:-i]*a
oda=(oda+yk)[:n]; oda=nr(oda)*egri((0,0),(5.0,0),(7.6,.20),(18.2,.20),(20.6,.05),(T,.04))
s=oku(K/"ses_ming/anlatim.wav"); s=s/np.sqrt(np.mean(s[np.abs(s)>.02]**2))*.13; anl=np.zeros(n); b=int(.45*SR); anl[b:b+len(s)]=s[:n-b]
mz=oku(K/"../../modeller/muzik/Lightless Dawn.mp3")[int(8*SR):][:n]; mz=nr(mz)*egri((0,0),(1.5,.30),(18.6,.24),(20.9,.40),(T-1,.36),(T,0))
kis=1-.45*np.clip(bant(np.abs(anl),0.0001,3)*14,0,1)
mix=anl+(nehir+derin+hava+oda+mz)*kis; mix*=egri((0,0),(.15,1),(T-.5,1),(T,0)); mix=np.tanh(mix*1.05)
with wave.open(str(K/"cikti/ses.wav"),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
if len(sys.argv)>1: sys.exit()
# --- yazı
N=eval(re.search(r"^    N=(\[.*\])$",(K/"sahne.py").read_text(encoding="utf-8"),re.M).group(1),{"ZT":-23.9,"TAV":-21.0})
A=[a[0] for a in N]
def herm(D,q):
    i=max(0,min(len(A)-2,sum(q>=x for x in A)-1)); e=[(D[j+1]-D[j])/(A[j+1]-A[j]) for j in range(len(A)-1)]
    eg=lambda j:0 if j in(0,len(A)-1) or e[j-1]*e[j]<=0 else 2*e[j-1]*e[j]/(e[j-1]+e[j]); H=A[i+1]-A[i]; u=min(1,(q-A[i])/H)
    return D[i]*(2*u**3-3*u*u+1)+eg(i)*H*(u**3-2*u*u+u)+D[i+1]*(3*u*u-2*u**3)+eg(i+1)*H*(u**3-u*u)
def izdus(P,q):
    c=np.array([herm([a[1][k] for a in N],q) for k in range(3)]); h=np.array([herm([a[2][k] for a in N],q) for k in range(3)]); f=h-c; f/=np.linalg.norm(f); r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); d=np.array(P)-c; F=1920*herm([a[3] for a in N],q)/36
    return 960+F*d@r/(d@f),540-F*d@u/(d@f)
V=K/"../../otomat/varliklar/fontlar"; yf=lambda a,b: ImageFont.truetype(str(V/a),b)
F1,F2,F3,F4=yf("Barlow-Medium.ttf",30),yf("BarlowCondensed-Bold.ttf",120),yf("Barlow-Regular.ttf",34),yf("BarlowCondensed-SemiBold.ttf",38)
gor=lambda q,a,b,g=.45:max(0,min(1,(q-a)/g,(b-q)/g))
def yaz(d,xy,m,f,al,renk=(255,248,236),an="ls"):
    x,y=xy; d.text((x+2,y+2),m,font=f,fill=(0,0,0,int(150*al)),anchor=an); d.text((x,y),m,font=f,fill=(*renk,int(255*al)),anchor=an)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","24","-i","-","-i",str(K/"cikti/ses.wav"),"-af","loudnorm=I=-14:TP=-1.5:LRA=9","-ar","48000","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-movflags","+faststart","-t",str(T),str(K/"cikti/keson_ornek.mp4")],stdin=subprocess.PIPE)
for i in range(1,SON+1):
    q=(i-1)/24; im=Image.open(K/f"cikti/kare/{i:04d}.jpg").convert("RGB"); x=np.asarray(im,np.float32)
    k=np.asarray(im.resize((240,135)).convert("RGB"),np.float32); k=np.clip(k-165,0,None); from PIL import ImageFilter
    bl=Image.fromarray(k.astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)).resize((1920,1080),3); x=x+np.asarray(bl,np.float32)*.9   # lamba hâlesi
    im=Image.fromarray(np.clip(x,0,255).astype(np.uint8)); O=Image.new("RGBA",im.size); d=ImageDraw.Draw(O)
    if a:=gor(q,.4,6.9): yaz(d,(96,900),"EAST RIVER, NEW YORK",F1,a,(255,196,120)); yaz(d,(96,944),"Spring 1872",F3,a)
    if a:=gor(q,2.0,9.2):
        z=herm([a_[2][2] for a_ in N],min(q,7.6)); ft=78*max(0,min(1,-z/22.55)); yaz(d,(1824,930),f"{ft:.0f} ft",F2,a,an="rs"); yaz(d,(1824,974),f"{ft*.3048:.0f} m below the surface",F3,a,an="rs")
    for P,m,b in(((13.5,0,-5.5),"RIVER",20.9),((15.8,0,-13.6),"RIVERBED",21.15),((0,0,-25.6),"NO FLOOR",21.4)):
        if a:=gor(q,b,30): X,Y=izdus(P,q); yaz(d,(X,Y),m,F4,a,(255,196,120) if m[0]=="N" else (255,248,236),an="lm" if P[0]>0 else "mm")
    im.paste(O,(0,0),O); p.stdin.write(im.tobytes())
p.stdin.close(); sys.exit(p.wait())
