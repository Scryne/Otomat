"""Bütün sahneler → cikti/keson_film.mp4. python film_montaj.py [ses|onizle]
ses: yalnız ses; onizle: eksik karelerde on2 önizlemesi kullanır. Kareler cikti/film/<kod>/, etiketler cikti/etiket/<kod>.json."""
import json,subprocess,sys,wave,re; import numpy as np; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont,ImageFilter
K=Path(__file__).parent; SR=48000; FPS=24; Z=json.loads((K/"zaman.json").read_text(encoding="utf-8")); I=[z["kod"] for z in Z]; MOD=sys.argv[1] if len(sys.argv)>1 else ""
SONT=Z[-1]["son"]+3.; sinir=lambda i:0. if i<=0 else SONT if i>=len(Z) else (Z[i-1]["son"]+Z[i]["bas"])/2
B={k:(round(sinir(i)*FPS),round(sinir(i+1)*FPS)) for i,k in enumerate(I)}; SON=B[I[-1]][1]; T=SON/FPS; n=int(T*SR); rg=np.random.default_rng(3); t=np.arange(n)/SR
at=lambda k,o=0.:(B[k][0]+o*(B[k][1]-B[k][0]))/FPS
def oku(p,sr=SR): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(p),"-f","f32le","-ac","1","-ar",str(sr),"-"],capture_output=True,check=True).stdout,np.float32).copy()
def bant(x,a,b):
    m=len(x); h=2**14 if m>2**14 else 2**9
    h=-(-m//h)*h   # hızlı FFT uzunluğu
    F=np.fft.rfft(x,h); f=np.fft.rfftfreq(h,1/SR); F*=1/(1+(f/b)**4)*(1-1/(1+(f/max(a,1))**4)); return np.fft.irfft(F,h)[:m]
nr=lambda x:x/max(1e-9,np.abs(x).max()); egri=lambda *p:np.interp(t,[a for a,_ in p],[b for _,b in p])
def pay(L,g=.5):
    """L: {kod: düzey}; sahnelerde açık, sınırlarda g sn yumuşak."""
    e=np.zeros(n)
    for k,v in L.items(): a,b=at(k),at(k,1); e=np.maximum(e,v*np.clip(np.minimum((t-a+g)/g,(b+g-t)/g),0,1))
    return e
OD="oda_ny oda_ny_yakin oda_bk kaya saft1 saft2 saft3 kum sonda karar".split(); DIS="nehir kopru_hayal kutu kizak tas_diz patlama1 vurgun1 emily son".split()
gr=lambda:rg.standard_normal(n)
def ortam():
    neh=nr(bant(gr(),150,900))*(1+.4*np.sin(t*1.3))*pay({**{k:.085 for k in DIS},"inis":.05,"kizak":.13,"pencere":.02})
    der=nr(bant(gr(),25,120))*pay({"inis":.26,"kesit_ny":.26,"yatak":.24,"kopru_yuk":.24,"batis":.20,"kazi":.18,"derin":.28,"beton":.2,"bugun":.24,"ny_kutu":.24,"denge":.2,"saft2":.16,"sonda":.16,"son":.08},1.)
    hav=nr(bant(gr(),700,3200))*(1+.25*np.sin(2*np.pi*.8*t))*pay({**{k:.030 for k in OD},"mum":.018,"yangin1":.03,"yangin2":.03,"beton":.02,"kilit3":.02})
    su=nr(bant(gr(),200,2600)*(1+.8*np.clip(bant(gr(),.5,9)*4,-1,1)))*(pay({"bardak1":.0,"bardak4":.05,"bardak3":.025,"yangin3":.16,"patlama2":.22,"denge":.05,"kilit3":0}))
    ate=nr(bant(gr(),90,700))*(1+.6*np.clip(bant(gr(),.3,6)*5,-1,1))*pay({"yangin1":.07,"yangin2":.13},.8)
    return neh+der+hav+su+ate
olay=np.zeros(n+SR*6)
def koy(an,x):
    i=int(an*SR)
    if 0<=i<n: m=min(len(x),len(olay)-i); olay[i:i+m]+=x[:m]
def zarf(sn,a,d): q=np.arange(int(sn*SR))/SR; return q,np.clip(q/max(a,1e-4),0,1)*np.exp(-np.clip(q-a,0,None)*d)
def vur(an,g,tur):
    q=np.arange(int(.45*SR))/SR; m=len(q)
    if tur=="kazma": x=sum(a*np.sin(2*np.pi*f*q+rg.uniform(0,6))*np.exp(-q*d) for f,a,d in((1830*rg.uniform(.94,1.06),.25,38),(3120,.14,55),(170,.8,30)))+bant(rg.standard_normal(m),300,3500)*np.exp(-q*45)*1.2
    elif tur=="kaz": x=bant(rg.standard_normal(m),900,5200)*np.exp(-((q-.10)/.075)**2)*1.1
    else: x=bant(rg.standard_normal(m),180,1600)*np.exp(-q*16)*.8
    koy(an,x*g)
def bum(an,g,f=46,sn=3.): q,e=zarf(sn,.006,1.7); koy(an,(np.sin(2*np.pi*(f*q+18*np.exp(-q*9)/9))*e+bant(rg.standard_normal(len(q)),30,420)*e*np.exp(-q*2.2)*1.4)*g)
def met(an,g,f=210,d=5.): q,e=zarf(2.2,.001,d); koy(an,(sum(a*np.sin(2*np.pi*f*r*q+rg.uniform(0,6)) for r,a in((1,.6),(2.76,.4),(5.4,.25),(8.9,.12)))*e+bant(rg.standard_normal(len(q)),200,2500)*np.exp(-q*40)*.7)*g)
def fis(an,sn,g,a=1500,b=9000,ka=.1): q=np.arange(int(sn*SR))/SR; e=np.clip(q/ka,0,1)*np.clip((sn-q)/.25,0,1); koy(an,nr(bant(rg.standard_normal(len(q)),a,b))*e*g)
def fos(an,sn,g): q=np.arange(int(sn*SR))/SR; e=np.clip(q/.25,0,1)*np.exp(-np.clip(q-.6,0,None)*1.1); koy(an,nr(bant(rg.standard_normal(len(q)),110,2400))*e*g)
def damla(an,g): q=np.arange(int(.12*SR))/SR; f=rg.uniform(420,1100); koy(an,np.sin(2*np.pi*(f*q+f*2.2*q*q))*np.exp(-q*34)*g)
def olaylar():
    for k in OD+["mum","beton"]:
        if k in("beton",): continue
        g=.5 if k in("mum","saft1","karar","sonda") else 1.
        a,b=at(k),at(k,1)
        if k=="karar": continue
        for faz,hiz,s,tur in((0,1,.10,"kazma"),(1.1,.9,.05,"kazma"),(.3,.95,.09,"kaz"),(1.6,1.05,.09,"kaz")):
            c=2.6 if tur=="kazma" else 3.1
            for j in range(40):
                for o,tt in(((1.35,"kazma"),) if tur=="kazma" else ((.45,"kaz"),(2.5,"dok"))):
                    x=a+(j*c+o-faz)/hiz
                    if a<x<b-.1: vur(x,s*g*rg.uniform(.7,1)*(.8 if tt=="dok" else 1),tt)
    bum(at("kaya",.80),.55,58,3.4); bum(at("patlama1",.20),.60,38,5); fos(at("patlama1",.20),min(7,at("patlama1",1)-at("patlama1",.2)),.30); bum(at("patlama2",.01),.5,34,4)
    fos(at("kizak",.40),5,.26); q=np.arange(int((at("kizak",.5)-at("kizak"))*SR))/SR; koy(at("kizak"),nr(bant(rg.standard_normal(len(q)),60,500)*(1+.7*np.sign(np.sin(2*np.pi*7*q))*.3))*np.linspace(.02,.16,len(q)))
    met(at("kilit2",.86),.30,150); met(at("kilit3",.90),.28,130); fis(at("kilit3",.02),(at("kilit3",.78)-at("kilit3",.02)),.075)
    met(at("saft3",.62),.16,240); met(at("tas_diz",.93),.10,95,14); bum(at("tas_diz",.93),.16,60,1.)
    for k,a,b,m,g in(("bardak1",.60,1.,14,.05),("bardak4",.05,.95,90,.05),("bardak3",.2,.9,16,.03),("denge",.72,1,60,.05),("saft3",.36,.5,18,.05)):
        for _ in range(m): damla(rg.uniform(at(k,a),at(k,b)),g*rg.uniform(.4,1))
    fos(at("bardak1",.62),1.6,.06); fis(at("mum",.36),.7,.05,500,4000,.25); q,e=zarf(.12,.001,60); koy(at("sise",.30),np.sin(2*np.pi*900*q)*e*.35); fis(at("sise",.30),2.6,.10,2500,12000,.02)
    fis(at("kum",.30),at("kum",.58)-at("kum",.30),.10,600,7000); fis(at("kum",.58),at("kum",1)-at("kum",.58)-.1,.16,500,7000)
    for _ in range(170): x=rg.uniform(at("yangin1",.3),at("yangin2",1)); q,e=zarf(.05,.0004,rg.uniform(90,220)); koy(x,bant(rg.standard_normal(len(q)),900,9000)*e*rg.uniform(.05,.22))
    for j in range(9): x=at("emily",.56+.40*j/9)+.35; x<at("emily",1)-.2 and bum(x,.10*rg.uniform(.6,1),70,1.6)
    m=at("vurgun2",.3); q=np.arange(int(.05*SR))/SR
    for j in range(5): koy(at("vurgun1",.4)+j*1.15,np.sin(2*np.pi*52*np.arange(int(.22*SR))/SR)*np.exp(-np.arange(int(.22*SR))/SR*16)*.18)
def muzik():
    """bölüm → parça; geçişler 2,5 sn çapraz."""
    P=json.loads((K/"muzik.json").read_text(encoding="utf-8")); top=np.zeros(n)
    for j,(kod,ad,bas,g) in enumerate(P):
        a=at(kod); b=at(P[j+1][0]) if j+1<len(P) else T; x=oku(K/f"../../modeller/muzik/{ad}.mp3")[int(bas*SR):]; ge=2.5; i0=max(0,int((a-(ge/2 if j else 0))*SR)); i1=min(n,int((b+ge/2)*SR)); m=i1-i0
        while len(x)<m: h=int(3*SR); w=np.linspace(0,1,h); x=np.concatenate([x[:-h],x[-h:]*(1-w)+x[:h]*w,x[h:]])
        x=x[:m]; r=np.sqrt(np.mean(x**2)); e=np.clip(np.minimum(np.arange(m)/(ge*SR) if j else np.arange(m)/(1.2*SR),(m-np.arange(m))/(ge*SR)),0,1); top[i0:i1]+=x/r*.045*g*np.sin(e*np.pi/2)
    return top
def ses():
    a=oku(K/"ses_film/anlatim.wav"); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13; anl=np.zeros(n); anl[:min(n,len(a))]=a[:n]; olaylar(); od=olay.copy()
    for d,g in((.013,.40),(.029,.32),(.047,.24),(.083,.17),(.131,.10),(.21,.06)): i=int(d*SR); od[i:]+=olay[:-i]*g
    kis=1-.42*np.clip(bant(np.abs(anl),.0001,3)*14,0,1); m=anl+(ortam()+od[:n]+muzik())*kis; m*=np.interp(t,[0,.12,T-1.5,T],[0,1,1,0]); m=np.tanh(m*1.05)
    with wave.open(str(K/"cikti/film_ses.wav"),"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m,-1,1)*32767).astype(np.int16).tobytes())
YZ=K/"../../otomat/varliklar/fontlar"; yf=lambda a,b:ImageFont.truetype(str(YZ/a),b)
F1,F2,F3,F4=yf("Barlow-Medium.ttf",30),yf("BarlowCondensed-Bold.ttf",120),yf("Barlow-Regular.ttf",34),yf("BarlowCondensed-SemiBold.ttf",46); F5=yf("BarlowCondensed-Bold.ttf",92)
KEH,BEY=(255,196,120),(255,248,236)
gor=lambda q,a,b,g=.4:max(0,min(1,(q-a)/g,(b-q)/g))
def yaz(d,xy,m,f,al,renk=BEY,an="ls"):
    x,y=xy; g=int(170*al); [d.text((x+a,y+b),m,font=f,fill=(0,0,0,g//2),anchor=an) for a,b in((2,2),(-1,1),(1,-1))]; d.text((x,y),m,font=f,fill=(*renk,int(255*al)),anchor=an)
YER=json.loads((K/"yazilar.json").read_text(encoding="utf-8"))   # kod: [[üst, alt, baş 0..1, son 0..1]...] sol alt köşe
def kare(kod,i,N):
    p=K/f"cikti/film/{kod}/{i:04d}.jpg"
    if p.exists(): return Image.open(p).convert("RGB")
    if MOD!="onizle": raise SystemExit(f"KARE YOK {p}")
    L=sorted((K/"cikti/on2").glob(f"{kod}_*.jpg")); L=[x for x in L if re.fullmatch(kod+r"_\d{4}\.jpg",x.name)]
    return Image.open(min(L,key=lambda x:abs(int(x.stem[-4:])-i))).convert("RGB").resize((1920,1080)) if L else Image.new("RGB",(1920,1080),(20,24,30))
def goruntu(cikis,crf="17"):
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","24","-i","-","-i",str(K/"cikti/film_ses.wav"),"-af","loudnorm=I=-14:TP=-1.5:LRA=9","-ar","48000","-c:v","libx264","-crf",crf,"-preset","medium" if crf=="17" else "ultrafast","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-movflags","+faststart","-t",str(T),str(cikis)],stdin=subprocess.PIPE)
    for k,(a,b) in B.items():
        N=b-a; E=K/f"cikti/etiket/{k}.json"; E=json.loads(E.read_text()) if E.exists() else dict(L=[])
        for i in range(1,N+1):
            q=(i-1)/FPS; D=N/FPS; im=kare(k,i,N); x=np.asarray(im,np.float32); kk=np.clip(np.asarray(im.resize((240,135)),np.float32)-175,0,None)
            if kk.max()>0: x=x+np.asarray(Image.fromarray(kk.astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)).resize((1920,1080),3),np.float32)*.8
            g=min(1,(a+i)/12,(SON-a-i)/30) if a==0 or b==SON else 1; im=Image.fromarray(np.clip(x*max(0,g),0,255).astype(np.uint8)); O=Image.new("RGBA",im.size); d=ImageDraw.Draw(O); var=0
            for e in E["L"]:
                al=gor(q,e["a"]*D+(0.001 if e["a"]==0 else 0),e["b"]*D+(.4 if e["b"]>=1 else 0))
                if al>0 and i<=len(e["yer"]): yaz(d,e["yer"][i-1],e["m"],F4,al,KEH if e["r"]=="a" else BEY,e["h"]); var=1
            for u,alt,s0,s1 in YER.get(k,[]):
                al=gor(q,s0*D,s1*D+(.4 if s1>=1 else 0))
                if al>0: yaz(d,(96,936),u,F5 if len(u)<12 else F4,al,KEH); alt and yaz(d,(96,984),alt,F3,al); var=1
            if var: im.paste(O,(0,0),O)
            p.stdin.write(im.tobytes())
    p.stdin.close(); return p.wait()
if __name__=="__main__":
    print("süre",round(T,2),"kare",SON); ses()
    if MOD!="ses": sys.exit(goruntu(K/("cikti/onizleme.mp4" if MOD=="onizle" else "cikti/keson_film.mp4"),"28" if MOD=="onizle" else "17"))
