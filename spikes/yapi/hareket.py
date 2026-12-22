"""Biten sahnenin hareket denetimi: python hareket.py kod... → komşu kare farkı (sıçrama/donma), parlaklık titremesi, 6'lı pafta."""
import sys,glob,numpy as np; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
S=[]
for k in sys.argv[1:]:
    F=sorted(glob.glob(f"cikti/film/{k}/*.jpg")); 
    with ThreadPoolExecutor(6) as p: A=np.stack(list(p.map(lambda f:np.asarray(Image.open(f).convert("L").resize((192,108),Image.BOX),np.float32),F)))
    d=np.abs(np.diff(A,axis=0)).mean((1,2)); o=np.median(d)+1e-3; m=A.mean((1,2)); t=np.abs(np.diff(m,2)); s=[int(i)+2 for i in np.where(d>max(6*o,3))[0]]
    print(k,"kare",len(F),"fark ort",round(float(o),2),"sıçrama",s[:8],"donuk",int((d<.02).sum()),"titreme",round(float(np.median(t)),3),"parlaklık",round(float(m.min())),round(float(m.max())),flush=True)
    S+=[F[int(i*(len(F)-1))] for i in(.02,.2,.4,.6,.8,.98)]
I=[Image.open(f).convert("RGB").resize((400,225)) for f in S]; P=Image.new("RGB",(2400,225*(len(I)//6)))
for i,m in enumerate(I): P.paste(m,(i%6*400,i//6*225))
P.save("cikti/hareket.jpg")
