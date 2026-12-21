# kare listesi: zaman, yıl, kamera
import json,numpy as np
FPS=30; SURE=76
def egri(t,T,V): # monoton kübik (taşma yok)
    T=np.array(T,float); V=np.array(V,float); h=np.diff(T); d=np.diff(V)/h; m=np.zeros(len(T))
    for i in range(1,len(T)-1): m[i]=0 if d[i-1]*d[i]<=0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    i=np.clip(np.searchsorted(T,t,"right")-1,0,len(h)-1); s=(t-T[i])/h[i]; return (2*s**3-3*s**2+1)*V[i]+(s**3-2*s**2+s)*h[i]*m[i]+(-2*s**3+3*s**2)*V[i+1]+(s**3-s**2)*h[i]*m[i+1]
YT=[0,4.4,6.8,8.3,14,20.5,21.5,29.6,30.6,37,43,49,50,61.5,63,70,76]; YV=[2026,2026,1833,1833,1851,1871.5,1871.77,1871.8,1872.8,1886,1910,1970.6,1971.43,1973.34,1974.2,2026,2026]
#      t    kamera (m)              hedef              mm  güneş yön/eğim
KP=[(0,(3100,-2300,900),(-100,250,120),32,112,58),(4.4,(2750,-2050,820),(-100,250,120),32,112,58),(8.3,(1750,-1000,430),(-250,480,0),30,116,54),(14,(1650,-1150,520),(-280,470,0),30,120,50),(20.5,(1950,-1650,900),(-330,350,0),32,126,52),
(25,(1900,-1300,760),(-250,650,30),32,126,52),(30,(2050,-800,820),(-250,900,0),32,122,52),(37,(1700,-1200,640),(-300,250,20),32,118,54),(43,(1350,-1450,560),(-300,50,50),32,116,55),(49,(250,-1000,250),(-470,-340,60),30,112,56),(53,(-60,-890,300),(-480,-345,170),28,114,57),(57.5,(-130,-560,430),(-480,-345,290),26,118,58),(61.5,(120,-620,560),(-480,-345,345),26,120,58),(65,(900,-1100,620),(-400,-150,240),29,118,57),(70,(2150,-1500,640),(-200,250,170),32,114,60),(76,(2600,-1250,600),(-150,350,170),32,110,62)]
t=np.arange(SURE*FPS)/FPS; T=[k[0] for k in KP]; yil=egri(t,YT,YV); kol=lambda f:np.stack([egri(t,T,[f(k)[j] for k in KP]) for j in range(3)],-1)
yum=lambda K,w=21:np.apply_along_axis(lambda v:np.convolve(np.pad(v,w//2,"edge"),np.hanning(w+2)[1:-1]/np.hanning(w+2)[1:-1].sum(),"valid"),0,K)
for i_,k_ in enumerate(KP): KP[i_]=(k_[0],k_[1],(k_[2][0],k_[2][1],k_[2][2]-(60 if k_[0]<49 or k_[0]>65 else 15)),*k_[3:])
k,h=yum(kol(lambda k:k[1]),45),yum(kol(lambda k:k[2]),45); mm=egri(t,T,[k[3] for k in KP]); ga=egri(t,T,[k[4] for k in KP]); gy=egri(t,T,[k[5] for k in KP])
ates=np.interp(t,[21.5,29.6],[0.001,1.06]); ates[t<21.5]=0; ates[t>29.6]=1.3; gece=np.interp(t,[20,21.8,28.9,31.2],[0,1,1,0]); gece=gece*gece*(3-2*gece)
kt=np.interp(t,[50,59.5],[0,116]); ct=np.interp(t,[51.2,61],[0,112]); an=np.interp(t,[64,66],[0,8]); g0=t<6.0
L=[]
for i in range(len(t)):
    s=(120,120,9) if t[i]<5.6 and yil[i]>1974 else (0,0,0) if t[i]<50 else (kt[i],ct[i],an[i])
    a=0 if t[i]<21.5 else ates[i]
    L.append(dict(no=i,yil=float(yil[i]),ates=float(a),gece=float(gece[i]),kam=k[i].tolist(),hedef=h[i].tolist(),mm=float(mm[i]),ga=float(ga[i]),gy=float(gy[i]),sears=[float(x) for x in s]))
# başlangıçtaki geri sarımda yangın bölgesi 2026 gibi davranır
for x in L:
    if x["no"]<6.8*FPS and x["yil"]>1872.6: x["ates"]=1.3
json.dump(L,open("calisma/sehir/film.json","w")); json.dump([L[int(s*FPS)] for s in (2,6,11,19,23.5,26.5,34,41,47,53,57,61,64,68,75)],open("calisma/sehir/deneme.json","w"))
