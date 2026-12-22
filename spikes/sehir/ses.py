import json,subprocess,sys,wave,os,numpy as np
from pathlib import Path
K=Path("calisma/sehir/chicago/muzik").absolute(); K.mkdir(parents=True,exist_ok=True); SR=48000; N=76*SR
O="cinematic orchestral documentary score, high production quality, instrumental, no vocals"
IS=[("a","wide open prairie dawn, solo piano and soft strings, gentle pulse slowly growing, wonder, hopeful, "+O,92,34,11),("b","urgent dark tension, pounding low drums, brass swells, fast string ostinato, disaster, "+O,120,22,12),("c","determined rising build, staccato strings and driving percussion, brass theme, climbing to a triumphant majestic finale, "+O,112,56,13)]
json.dump({"isler":[dict(istem=i,bpm=b,sure=s,tohum=t,hedef=str(K/f"{a}.wav")) for a,i,b,s,t in IS if not (K/f"{a}.wav").exists()]},open(K/"is.json","w"))
A=Path.home()/"ace-step"; r=subprocess.run([str(A/".venv/Scripts/python.exe"),"-I",str(Path("otomat/trend/muzik_isci.py").absolute()),str(K/"is.json")],cwd=A,capture_output=True,text=True); print(r.stdout[-200:],r.stderr[-400:] if r.returncode else "")
def oku(a): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(K/f"{a}.wav"),"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
top=np.zeros((N,2)); 
def koy(x,bas,son,gi,ci,kz=1.):
    n=min(len(x),int((son-bas)*SR)); x=x[:n]*kz/(np.sqrt((x[:n]**2).mean())+1e-9)*.11; t=np.arange(n)/SR; z=np.clip(t/gi,0,1)*np.clip((n/SR-t)/ci,0,1); i=int(bas*SR); n=min(n,N-i); top[i:i+n]+=x[:n]*np.sin(z[:n,None]*np.pi/2)
koy(oku("a"),0,23.2,.6,1.8); koy(oku("b"),21,31.6,.8,2.); koy(oku("c"),30.4,76,1.2,3.)
# yangın sesi: gürleme + çıtırtı
g=np.random.default_rng(3); n=int(10*SR); w=g.standard_normal((n,2)); f=np.fft.rfftfreq(n,1/SR); G=np.fft.irfft(np.fft.rfft(w,axis=0)*(1/(1+(f/170)**2))[:,None],n,axis=0); G/=np.abs(G).max(); c=np.zeros((n,2)); 
for i in g.integers(0,n-900,1500): c[i:i+800]+=(g.standard_normal(800)*np.exp(-np.arange(800)/g.uniform(30,160))*g.uniform(.02,.16))[:,None]*g.uniform(.3,1,2)
t=np.arange(n)/SR; z=np.clip(t/1.5,0,1)*np.clip((10-t)/3,0,1); i=int(21.4*SR); top[i:i+n]+=(G*.30+c)*z[:,None]
top/=max(1,np.abs(top).max()/.95); y=wave.open(str(K/"ham.wav"),"wb"); y.setnchannels(2); y.setsampwidth(2); y.setframerate(SR); y.writeframes((np.clip(top,-1,1)*32767).astype("<i2").tobytes()); y.close()
subprocess.run(["ffmpeg","-v","error","-y","-i",str(K/"ham.wav"),"-af","loudnorm=I=-14:TP=-1:LRA=11","-ar","48000",str(K/"son.wav")],check=True); print("ses tamam")
