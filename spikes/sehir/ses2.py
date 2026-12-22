# 486 sn'lik film müziği: 11 bölüm (ACE-Step), çapraz geçiş, bölüm başına aynı düzey, yangın ve ortam sesi
import json,subprocess,wave,sys,numpy as np
from pathlib import Path
K=Path("calisma/sehir/chicago/muzik2").absolute(); K.mkdir(parents=True,exist_ok=True); SR=48000; SURE=486; N=SURE*SR
O="cinematic orchestral documentary score, high production quality, wide stereo, instrumental, no vocals"
B=[("a",0,14.5,"grand majestic opening, full orchestra swell, soaring strings and horns, awe, then dissolving into shimmer, "+O,90,1.05),
("b",12.5,46,"quiet wilderness at dawn, solo wooden flute, soft low strings, sparse piano, open air, gentle, "+O,72,.72),
("c",44.5,103,"hopeful pioneer theme, fiddle and acoustic strings, light hand percussion, steadily building momentum, "+O,104,.9),
("d",100.3,121,"urgent dark tension, pounding low drums, brass swells, fast string ostinato, disaster, "+O,124,1.08),
("e",118.5,161,"solemn cello melody turning to resolve, warm strings, slow rising hope, rebuilding, "+O,80,.82),
("f",155.2,224,"industrious gilded age theme, driving pizzicato strings, rhythmic percussion, proud brass melody, "+O,116,.95),
("g",218.6,275,"elegant roaring twenties mood, muted trumpet and orchestra, brushed drums, sophisticated, bright, "+O,108,.92),
("h",271.0,347,"nostalgic mid century theme, vibraphone, warm strings, clarinet, relaxed forward motion, "+O,96,.85),
("i",344.2,380,"epic construction build, relentless staccato strings, big drums, rising brass, climbing to a huge climax, "+O,120,1.1),
("j",378,439,"modern uplifting orchestral electronic hybrid, pulsing synth arpeggio, strings, optimistic, spacious, "+O,112,.92),
("k",437,486,"serene warm finale, piano and lush strings, reflective, city lights at night, gentle resolving ending, "+O,76,.88)]
json.dump({"isler":[dict(istem=p,bpm=b,sure=round(t1-t0+4),tohum=40+i,hedef=str(K/f"{a}.wav")) for i,(a,t0,t1,p,b,_) in enumerate(B)]},open(K/"is.json","w"))
A=Path.home()/"ace-step"; r=subprocess.run([str(A/".venv/Scripts/python.exe"),"-I",str(Path("otomat/trend/muzik_isci.py").absolute()),str(K/"is.json")],cwd=A,capture_output=True,text=True,encoding="utf-8",errors="replace"); print(r.stdout[-160:],r.stderr[-400:] if r.returncode else "")
if r.returncode: sys.exit(1)
def oku(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
top=np.zeros((N,2),np.float32)
for a,t0,t1,_,_,kz in B:
    x=oku(K/f"{a}.wav"); g=np.abs(x).max(1); b=int(np.argmax(g>.01)); x=x[b:]; n=min(int((t1-t0)*SR),len(x),N-int(t0*SR)); x=x[:n]; bl=SR//2; e=np.sqrt(np.array([(x[i:i+bl]**2).mean() for i in range(0,n,bl)])); r_=np.sqrt((x**2).mean())
    ek_=np.convolve(np.pad(np.repeat(e,1),6,"edge"),np.hanning(15)[1:-1]/np.hanning(15).sum(),"valid")[:len(e)]; kz_=np.clip((r_/(ek_+1e-6))**.5,.7,2.); x=x*np.interp(np.arange(n),np.arange(len(e))*bl+bl/2,kz_)[:,None].astype("f4") # yavaş düzey dengesi
    print(a,"sn",round(n/SR,1),"istenen",round(t1-t0,1),"rms",round(float(r_),3),"en sessiz yarım sn oranı",round(float(np.sort(e)[len(e)//20]/r_),2))
    t=np.arange(n)/SR; z=np.clip(t/(.05 if t0==0 else 1.5),0,1)*np.clip((n/SR-t)/(4 if t1==SURE else 1.8),0,1); i=int(t0*SR); top[i:i+n]+=x/(r_+1e-9)*.11*kz*np.sin(z[:,None]*np.pi/2)
g=np.random.default_rng(3)
def gurultu(sn,kes,us=1.): n=int(sn*SR); f=np.fft.rfftfreq(n,1/SR); w=np.fft.irfft(np.fft.rfft(g.standard_normal((n,2)),axis=0)*(1/(1+(f/kes)**2)**us)[:,None],n,axis=0); return w/np.abs(w).max()
def ekle(x,t0,gi,ci,kz): n=len(x); t=np.arange(n)/SR; z=np.clip(t/gi,0,1)*np.clip((n/SR-t)/ci,0,1); i=int(t0*SR); m=min(n,N-i); top[i:i+m]+=(x*z[:,None]*kz)[:m]
f=gurultu(17,170); n=len(f); c=np.zeros((n,2))
for i in g.integers(0,n-900,2600): c[i:i+800]+=(g.standard_normal(800)*np.exp(-np.arange(800)/g.uniform(30,160))*g.uniform(.02,.16))[:,None]*g.uniform(.3,1,2)
ekle(f*.30+c,102.6,1.5,3.5,1.); ekle(gurultu(6,500),6.4,2.4,2.4,.16); ekle(gurultu(33,420),12.5,3,4,.05); ekle(gurultu(20,90),347,3,3,.12)
top*=np.clip((SURE-np.arange(N)/SR)/2.2,0,1)[:,None]; top/=max(1,np.abs(top).max()/.95)
y=wave.open(str(K/"ham.wav"),"wb"); y.setnchannels(2); y.setsampwidth(2); y.setframerate(SR); y.writeframes((np.clip(top,-1,1)*32767).astype("<i2").tobytes()); y.close()
subprocess.run(["ffmpeg","-v","error","-y","-i",str(K/"ham.wav"),"-af","loudnorm=I=-14:TP=-1.2:LRA=11","-ar","48000",str(K/"son.wav")],check=True); print("ses tamam")
