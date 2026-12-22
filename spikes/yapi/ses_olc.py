"""Karışım denetimi: anlatım/zemin farkı, kopuk vurgu, whisper sözleri (parça parça)."""
import json,sys,wave,numpy as np,re; from faster_whisper import WhisperModel
w=wave.open("cikti/film_ses.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; SR=48000
Z=json.load(open("zaman.json",encoding="utf-8")); rms=lambda a:20*np.log10(np.sqrt(np.mean(a**2))+1e-9)
print("tepe",round(20*np.log10(np.abs(x).max()),1)); ara=[]
for a,b in zip(Z,Z[1:]):
    s=rms(x[int(a["bas"]*SR):int(a["son"]*SR)]); g=x[int((a["son"]+.1)*SR):int((b["bas"]-.05)*SR)]; ara.append((round(s-rms(g),1) if len(g)>2000 else None,a["kod"],round(s,1)))
print("söz-ara farkı en düşük",sorted([q for q in ara if q[0] is not None])[:10]); print("söz düzeyi",min(q[2] for q in ara),max(q[2] for q in ara))
P=int(sys.argv[1]) if len(sys.argv)>1 else 0; m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=4); y=np.interp(np.arange(0,len(x),3),np.arange(len(x)),x).astype(np.float32)
nor=lambda t:re.sub(r"[^a-z0-9 ]","",t.lower().replace("-"," ")).split(); L=Z[P::3]
for z in L:
    d=" ".join(s.text for s in m.transcribe(y[int(max(0,z["bas"]-.15)*16000):int((z["son"]+.2)*16000)],language="en",beam_size=1)[0]); A,B=nor(z["metin"]),nor(d); import difflib; f=1-difflib.SequenceMatcher(None,A,B).ratio()
    if f>.12: print(z["kod"],round(f,2),d)
