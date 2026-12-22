import json,re,math,time,numpy as np
from PIL import Image,ImageDraw,ImageFilter
Image.MAX_IMAGE_PIXELS=None
T0=time.time(); H="calisma/sehir/chicago/ham/"; M="calisma/sehir/chicago/model2/"
LA0,LO0=41.8820,-87.6300; KX=111320*math.cos(math.radians(LA0)); KY=111050
X0,Y0,W,N=-8500.,-8000.,16000.,8192; P=N/W
xy=lambda lo,la:((np.asarray(lo)-LO0)*KX,(np.asarray(la)-LA0)*KY)
px=lambda x,y:np.stack([(np.asarray(x)-X0)*P,N-(np.asarray(y)-Y0)*P],-1)
rng=np.random.default_rng(1871)
def yk(n): return json.load(open(H+f"osm_{n}.json"))["elements"]
def geo(g): return xy([p["lon"] for p in g if p],[p["lat"] for p in g if p])
def halka(w):
    w=[list(map(tuple,np.round(np.stack(a,-1),2))) for a in w if len(a[0])>1]; o=[]
    while w:
        r=w.pop()
        d=True
        while d and r[0]!=r[-1]:
            d=False
            for i,s in enumerate(w):
                if s[0]==r[-1]: r+=s[1:]
                elif s[-1]==r[-1]: r+=s[::-1][1:]
                elif s[-1]==r[0]: r=s+r[1:]
                elif s[0]==r[0]: r=s[::-1]+r[1:]
                else: continue
                w.pop(i); d=True; break
        o.append(np.array(r))
    return o
# --- raster
su=Image.new("L",(N,N)); ds=ImageDraw.Draw(su); kiyi=Image.new("L",(N,N)); dk=ImageDraw.Draw(kiyi)
def pl(a): return [tuple(p) for p in px(a[:,0],a[:,1])]
for e in yk("su"):
    if e["type"]=="way":
        a=np.stack(geo(e["geometry"]),-1); 
        if e["tags"].get("natural")=="coastline": dk.line(pl(a),255,3); continue
        if len(a)>2 and np.allclose(a[0],a[-1]): ds.polygon(pl(a),255)
        else: dk.line(pl(a),255,3)
    else:
        R=halka([geo(m["geometry"]) for m in e["members"] if m.get("geometry") and m["role"]!="inner"]); I=halka([geo(m["geometry"]) for m in e["members"] if m.get("geometry") and m["role"]=="inner"])
        for r in R:
            if len(r)<3: continue
            if np.allclose(r[0],r[-1]): ds.polygon(pl(r),255)
            else: dk.line(pl(r),255,3)
        for r in I:
            if len(r)>2 and np.ptp(r[:,0])<4e4: ds.polygon(pl(r),0)
k=np.asarray(kiyi); 
g=np.zeros((N,N),bool)
suA=np.maximum(np.asarray(su),g*255).astype(np.uint8); print("su oran",(suA>0).mean(),"göl",g.mean())
yol=Image.new("L",(N,N)); d=ImageDraw.Draw(yol); G=dict(motorway=26,trunk=24,primary=20,secondary=17,tertiary=13,residential=9)
for e in yk("yol"):
    x,y=geo(e["geometry"]); 
    if e["tags"].get("tunnel")=="yes": continue
    d.line([tuple(p) for p in px(x,y)],255,max(3,round(G[e["tags"]["highway"]]*P)))
park=Image.new("L",(N,N)); d=ImageDraw.Draw(park)
for e in yk("yesil"):
    for r in ([np.stack(geo(e["geometry"]),-1)] if e["type"]=="way" else halka([geo(m["geometry"]) for m in e["members"] if m.get("geometry") and m["role"]!="inner"])):
        if len(r)>2: d.polygon(pl(r),255)
Image.fromarray(np.stack([suA,np.asarray(yol),np.asarray(park)],-1)).save(M+"maskA.png",compress_level=1)
# --- zaman alanları (1/4 çözünürlük)
n=N//4; gx,gy=np.meshgrid(X0+(np.arange(n)+.5)*W/n, Y0+W-(np.arange(n)+.5)*W/n)
def gur(s,sd):
    a=np.random.default_rng(sd).random((s,s)).astype(np.float32); return np.asarray(Image.fromarray(a).resize((n,n),Image.BICUBIC))*2-1
nz=gur(40,1)*.6+gur(120,2)*.4
cx,cy=xy(-87.6345,41.8865); R=np.hypot((gx-cx)*1.12,gy-cy)/1000
def yer_f(r): return np.interp(r,[0,.35,.9,1.8,3.2,4.8,7,10],[1832,1836,1845,1855,1867,1881,1893,1908])
yer=yer_f(R*(1+nz*.16))+nz*5
KL=np.array([(41.80,-87.583),(41.838,-87.6090),(41.853,-87.6175),(41.867,-87.6232),(41.8758,-87.6240),(41.8865,-87.6222),(41.890,-87.6195),(41.9005,-87.6245),(41.911,-87.6285),(41.925,-87.635),(41.965,-87.645)])
kx,ky=xy(KL[:,1],KL[:,0]); dog=gx-np.interp(gy,ky,kx)
dolgu=np.where(dog>0,1874+np.clip(dog/750,0,1)*50+nz*4,1800)
px1,py1=xy(-87.6125,41.8902); px2,py2=xy(-87.5960,41.8928); dolgu=np.where((gx>px1)&(gx<px2)&(gy>py1)&(gy<py2),1914.4+nz*.3,dolgu)
nx1,ny1=xy(-87.6115,41.8520); nx2,ny2=xy(-87.6035,41.8668); dolgu=np.where((gx>nx1)&(gx<nx2)&(gy>ny1)&(gy<ny2),1926+nz*2,dolgu)
ray=Image.new("L",(N,N)); dr=ImageDraw.Draw(ray)
for e in yk("ray"):
    t=e["tags"]
    if t.get("tunnel") or t["railway"]!="rail": continue
    x,y=geo(e["geometry"]); dr.line([tuple(p) for p in px(x,y)],255,3)
FP=[(-87.6435,41.8688),(-87.632,41.8692),(-87.632,41.8735),(-87.624,41.8745),(-87.60,41.8745),(-87.60,41.925),(-87.638,41.925),(-87.641,41.912),(-87.645,41.905),(-87.6465,41.898),(-87.6395,41.8885),(-87.6385,41.879),(-87.6455,41.8735)]
im=Image.new("L",(n,n)); q=np.array([xy(*p) for p in FP]); ImageDraw.Draw(im).polygon([tuple(p/4) for p in px(q[:,0],q[:,1])],255)
ox,oy=xy(-87.6417,41.8692); yan=np.clip(np.hypot(gx-ox,gy-oy)/6300+nz*.035,.02,1); yumus=np.asarray(im.filter(ImageFilter.GaussianBlur(9))).astype(float)/255; yangin=np.where((yumus+gur(260,7)*.32+nz*.12)>.5,yan,0)
en=lambda a:np.clip((a-1800)/240*255,0,255).astype(np.uint8)
Image.fromarray(np.stack([en(yer),en(dolgu),(yangin*255).astype(np.uint8)],-1)).save(M+"maskB.png")
Image.fromarray(np.stack([np.asarray(ray)]*3,-1)).resize((N//2,N//2),Image.BOX).save(M+"maskC.png")
def orn(A,x,y): i=np.clip(((Y0+W-np.asarray(y))*n/W).astype(int),0,n-1); j=np.clip(((np.asarray(x)-X0)*n/W).astype(int),0,n-1); return A[i,j]
def orS(x,y): i=np.clip(((Y0+W-np.asarray(y))*P).astype(int),0,N-1); j=np.clip(((np.asarray(x)-X0)*P).astype(int),0,N-1); return suA[i,j]>0
print("raster",round(time.time()-T0,1))
# --- binalar
def sade(a):
    if np.allclose(a[0],a[-1],atol=.05): a=a[:-1]
    if len(a)<3: return None
    k=np.hypot(*(a-np.roll(a,1,0)).T)>.4; a=a[k]
    if len(a)<3: return None
    u=a-np.roll(a,1,0); v=np.roll(a,-1,0)-a; c=np.abs(u[:,0]*v[:,1]-u[:,1]*v[:,0])/(np.hypot(*u.T)*np.hypot(*v.T)+1e-9); a=a[c>.06]
    if len(a)<3: return None
    s=np.sum(a[:,0]*np.roll(a[:,1],-1)-np.roll(a[:,0],-1)*a[:,1])/2
    return (a,s) if s>0 else (a[::-1],-s)
num=lambda s:float(m.group()) if (m:=re.search(r"[\d.]+",str(s or ""))) and m.group()!="." else 0.
def olc(s): v=num(s); return v*.3048 if re.search(r"ft|'",str(s)) else v
B=[]
for r in json.load(open(H+"bina.json")):
    for poly in (r.get("the_geom") or {}).get("coordinates",[]):
        a=np.array(poly[0]); x,y=xy(a[:,0],a[:,1]); cx0,cy0=x.mean(),y.mean()
        if cx0<-6200 or abs(cy0)>6200: continue
        s=sade(np.stack([x,y],-1))
        if s is None or s[1]<(32 if math.hypot(cx0,cy0)<3500 else 60): continue
        yy=num(r.get("year_built")); B.append([s[0],s[1],s[0].mean(0),yy if 1833<=yy<=2026 else 0,num(r.get("stories")) or num(r.get("no_stories")),r.get("bldg_name1","") or ""])
C=np.array([b[2] for b in B]); yil=np.array([b[3] for b in B]); kat=np.array([b[4] for b in B]); al=np.array([b[1] for b in B]); print("bina",len(B),round(time.time()-T0,1))
# OSM yükseklikleri: hücre bazlı en yakın eşleme
O=[]
for e in yk("yuksek"):
    g=e.get("geometry") or next((m["geometry"] for m in e.get("members",[]) if m.get("role")=="outer" and m.get("geometry")),None)
    if not g: continue
    x,y=geo(g); t=e["tags"]; h=olc(t.get("height")) or num(t.get("building:levels"))*3.8; O.append((x.mean(),y.mean(),h,num(t.get("start_date")[:4]) if t.get("start_date") else 0))
O=np.array(O); huc={}
for i,o in enumerate(O): huc.setdefault((int(o[0]//40),int(o[1]//40)),[]).append(i)
hO=np.zeros(len(B)); 
for i,(x,y) in enumerate(C):
    a,b=int(x//40),int(y//40); c=[j for u in(-1,0,1) for v in(-1,0,1) for j in huc.get((a+u,b+v),())]
    if c:
        dd=np.hypot(O[c,0]-x,O[c,1]-y); j=dd.argmin()
        if dd[j]<max(6,.25*math.sqrt(al[i])):
            hO[i]=O[c[j],2]
            if O[c[j],3]>1833: yil[i]=O[c[j],3]
# eksik yıl/kat: aynı 150 m hücredeki bilinenlerden örnekle
def doldur(v,s):
    hc={}; ky=np.floor(C/s).astype(int)
    for i in np.flatnonzero(v>0): hc.setdefault(tuple(ky[i]),[]).append(v[i])
    for i in np.flatnonzero(v<=0):
        l=hc.get(tuple(ky[i])); 
        if l: v[i]=l[rng.integers(len(l))]
bil=(yil>0).mean(); tah=yil<=0; 
for s in(150,400,1500): doldur(yil,s); doldur(kat,s)
pk_=np.asarray(park)[np.clip(N-(C[:,1]-Y0)*P,0,N-1).astype(int),np.clip((C[:,0]-X0)*P,0,N-1).astype(int)]>0; bk=np.array([b[4]>0 for b in B]); kat=np.where(pk_&~bk,np.minimum(kat,2),kat); print("parkta katı bilinmeyen",(pk_&~bk).sum()); kat=np.clip(kat,1,110); h=np.where(hO>2,hO,kat*3.7+1); h=np.where((al<90)&(h>18)&(hO<=2),7,h)
print("yıl bilinen oran",round(bil,2),"OSM yükseklik",(hO>2).sum(),round(time.time()-T0,1))
sx,sy=xy(-87.63585,41.87888); sears=np.hypot(C[:,0]-sx,C[:,1]-sy)<62
print("Sears bölgesi",[(B[i][5],round(h[i]),yil[i],round(al[i])) for i in np.flatnonzero(sears)])
PR={}
def icinde(P,q):
    x,y=q; a=P; b=np.roll(P,-1,0); c=(a[:,1]>y)!=(b[:,1]>y); return (c&(x<(b[:,0]-a[:,0])*(y-a[:,1])/np.where(c,b[:,1]-a[:,1],1)+a[:,0])).sum()%2==1
for e in yk("parca"):
    t=e["tags"]
    if "building:part" not in t: continue
    g=[e["geometry"]] if e.get("geometry") else [m["geometry"] for m in e.get("members",[]) if m.get("role")=="outer" and m.get("geometry")]
    hh=olc(t.get("height")) or num(t.get("building:levels"))*3.8; mh=olc(t.get("min_height")) or num(t.get("building:min_level"))*3.8
    if hh<=mh or hh<3: continue
    for w in g:
        q=sade(np.stack(geo(w),-1))
        if q is None: continue
        c=q[0].mean(0)
        for i in np.argsort(np.hypot(*(C-c).T))[:6]:
            if icinde(B[i][0],c): PR.setdefault(int(i),[]).append((q[0],hh,mh,q[1])); break
PR={i:l for i,l in PR.items() if sum(x[3] for x in l if x[2]<4)>.45*al[i]}; print("parçalı yapı",len(PR),"parça",sum(map(len,PR.values())))
for i,l in PR.items(): h[i]=max(h[i],max(x[1] for x in l))
esik=np.interp(h,[30,42,65,100,150,190,240],[1883,1889,1903,1920,1923,1928,1965]); kotu=(h>30)&(yil<esik-np.where(tah,0,14)); u=rng.random(len(h)); yil=np.where(kotu,np.where((h<100)&(u<.35),1922+u*20,1962+u*50),yil)
print("imkânsız yıl",kotu.sum(),"kayıtlı",[(B[i][5],round(h[i]),int(B[i][3])) for i in np.flatnonzero(kotu&~tah)][:20]); print("1850-1931 en yüksek",sorted([(round(h[i]),int(yil[i]),B[i][5]) for i in np.flatnonzero((yil<1932)&(h>95))],reverse=True)[:14])
V=[];F=[];FL=[];zb=[];top=[];vh=[];va=[];vb=[];fk=[];fs=[];uv=[];nv=0
fy=[]
parkA=np.asarray(park)>0
def ekle(a,hh,y0,y1,kl,sd,mh=0.,ust=None,cati=0.,ky=0.):
    global nv
    m=len(a); u=a if ust is None else ust; tepe=cati>0 and m==4; tv_=[a,u]; th=[np.full(m,hh),np.full(m,hh)]; tt=[np.zeros(m),np.ones(m)]
    i=np.arange(m); j=(i+1)%m; L=np.hypot(*(a[j]-a[i]).T); c=np.r_[0,np.cumsum(L)]
    F.append(np.stack([i,j,j+m,i+m],-1).ravel()+nv); uv.append(np.stack([c[:-1],c[1:],c[1:],c[:-1]],-1).ravel()); nf=[4]*m
    if tepe:
        k=0 if L[0]<=L[1] else 1; o=np.arange(4); q=[(o[(k+r)%4]) for r in range(4)]; r1=(u[q[0]]+u[q[1]])/2; r2=(u[q[2]]+u[q[3]])/2; tv_.append(np.stack([r1,r2])); th.append(np.full(2,hh+cati)); tt.append(np.ones(2)); q=[x+4 for x in q]
        fl_=[[q[0],q[1],8],[q[1],q[2],9,8],[q[2],q[3],9],[q[3],q[0],8,9]]; F.append(np.array(sum(fl_,[]))+nv); nf+=[3,4,3,4]; uv.append(np.zeros(14))
    else: F.append(i+m+nv); nf.append(m); uv.append(np.zeros(m))
    n_=sum(map(len,tv_)); V.extend(tv_); top.extend(tt); vh.extend(th); zb.append(np.full(n_,mh)); va.append(np.full(n_,y0)); vb.append(np.full(n_,y1)); FL.append(np.array(nf)); fk.append(np.full(len(nf),kl)); fs.append(np.full(len(nf),sd)); fy.append(np.full(len(nf),ky)); nv+=n_
def kut(x,y,w,d): return np.array([[x-w/2,y-d/2],[x+w/2,y-d/2],[x+w/2,y+d/2],[x-w/2,y+d/2]],float)
def cok(x,y,r,n,f=0): t=np.arange(n)*2*math.pi/n+f; return np.stack([x+r*np.cos(t),y+r*np.sin(t)],-1)
def ic(a,k): c=(a.min(0)+a.max(0))/2; return c+(a-c)*k
# renkli ek yapılar: kutu listesi (8 köşe), renk, yıl aralığı
EV=[];ER=[];E0=[];E1=[];EI=[]
KU=np.array([[0,0],[1,0],[1,1],[0,1]],float)
def ekk(p8,renk,y0,y1=3000.,isik=0.): EV.append(np.asarray(p8,float)); ER.append(renk); E0.append(y0); E1.append(y1); EI.append(isik)
def ekut(x,y,w,d,z0,z1,renk,y0,y1=3000.,k=1.,isik=0.): a=kut(x,y,w,d); u=ic(a,k); ekk(np.r_[np.c_[a,np.full(4,z0)],np.c_[u,np.full(4,z1)]],renk,y0,y1,isik)
def ekir(p,q,w,z0,z1,renk,y0,y1=3000.,zq0=None,zq1=None,isik=0.): # p->q doğrultusunda kiriş
    p,q=np.asarray(p,float),np.asarray(q,float); e=(q-p)/(np.hypot(*(q-p))+1e-9); n=np.array([-e[1],e[0]])*w/2; zq0=z0 if zq0 is None else zq0; zq1=z1 if zq1 is None else zq1
    t=[p-n,q-n,q+n,p+n]; ekk(np.r_[np.c_[t,[z0,zq0,zq0,z0]],np.c_[t,[z1,zq1,zq1,z1]]],renk,y0,y1,isik)
yerB=orn(yer,C[:,0],C[:,1]); dolB=orn(dolgu,C[:,0],C[:,1]); yanB=orn(yangin,C[:,0],C[:,1]); mer=np.hypot(C[:,0]-300,C[:,1]); onc=0
LM={k:xy(lo,la) for k,(la,lo) in dict(hancock=(41.8988,-87.6230),cbot=(41.87806,-87.63222),tribune=(41.8904,-87.6237),wrigley=(41.88956,-87.62478),su=(41.89717,-87.62442)).items()}
RL=dict(hancock=45,cbot=38,tribune=26,wrigley=30,su=16); unlu=np.zeros(len(B),bool)
for k_,(x_,y_) in LM.items():
    m_=np.hypot(C[:,0]-x_,C[:,1]-y_)<RL[k_]; j_=np.flatnonzero(m_|np.array([(abs(C[q_,0]-x_)<150 and abs(C[q_,1]-y_)<150 and icinde(B[q_][0],(x_,y_))) for q_ in range(len(B))])); unlu[j_]=True
    unlu|=np.hypot(C[:,0]-917,C[:,1]+690)<75
    if k_=="cbot": unlu|=np.hypot(C[:,0]+188,C[:,1]+505)<48
    print("ünlü",k_,[(B[q_][5],round(h[q_]),int(yil[q_]),round(al[q_]),np.ptp(B[q_][0],0).round().tolist()) for q_ in j_])
yil[np.array([b[5]=="MERCHANDISE MART" for b in B])]=1928.4
YSK=[(*xy(-87.6318,41.8796),36,1884,1931),(*xy(-87.62735,41.8848),38,1891,1939),(*xy(-87.62442,41.89717),42,1868,3000),(-188.,-476.,46,1884,3000),(*xy(-87.62455,41.88765),58,1803,1856),(*xy(-87.62478,41.88956),44,1920,3000),(*xy(-87.6237,41.8904),36,1923,3000),(*xy(-87.6230,41.8988),62,1965,3000)]
for i,b in enumerate(B):
    if sears[i] or unlu[i]: continue
    ky=b[3] if b[3]>0 and not kotu[i] else 0.
    y=yil[i]+rng.random()
    if yanB[i]>0 and y<1872 and "WATER" not in b[5].upper(): y=1873+rng.random()*8
    hh=h[i]; kl=0 if (hh<11 and y<1915 and rng.random()<.45) else 1 if y<1935 and hh<45 else 2 if y<1950 else 3 if y<1985 else 4
    if hh<13 and y>1935: kl=1
    y=max(y,dolB[i]+2)
    if i in PR:
        sd=rng.random()
        for (pa,ph,pm,_) in PR[i]: ekle(pa,ph,y,3000,kl,sd,pm,ky=ky)
    else:
        sd=rng.random(); a=b[0]
        if 55<hh and 1915<y<1941 and al[i]>500:
            ekle(a,hh*.52,y,3000,kl,sd,ky=ky); ekle(ic(a,.80),hh*.80,y,3000,kl,sd,hh*.52,ky=ky); ekle(ic(a,.56),hh,y,3000,kl,sd,hh*.80,ky=ky)
            if rng.random()<.5: ekle(ic(a,.40),hh+14,y,3000,kl,sd,hh,ic(a,.04),ky=ky)
        else:
            ekle(a,hh,y,3000,kl,sd,cati=rng.uniform(2.2,4) if len(a)==4 and hh<11 and al[i]<230 and (kl==0 or rng.random()<.35) else 0,ky=ky)
            if hh>24 and al[i]>260: ekle(ic(a,.45),hh+rng.uniform(3.5,7),y,3000,kl,sd*.5+.4,hh,ky=ky)
            elif al[i]>900 and mer[i]<4000:
                c_=(a.min(0)+a.max(0))/2; w_=np.ptp(a,0)
                for _ in range(rng.integers(2,5)):
                    p_=c_+(rng.random(2)-.5)*w_*.55
                    if icinde(a,p_): ekle(kut(*p_,rng.uniform(4,10),rng.uniform(4,9)),hh+rng.uniform(1.8,3.6),y,3000,kl,rng.random(),hh,ky=ky)
    y00=max(yerB[i]+rng.normal(0,3),dolB[i]+3)
    if y-y00<8 or mer[i]>4200: continue
    a=b[0]; k=np.argmax(np.hypot(*(np.roll(a,-1,0)-a).T)); e=np.roll(a,-1,0)[k]-a[k]; e/=np.hypot(*e); f=np.array([-e[1],e[0]]); Q=(a-a[0])@np.stack([e,f],1); lo,hi=Q.min(0),Q.max(0)
    merk=mer[i]<1100
    for don in range(2):
        s0,s1=(y00,min(y,1871.8 if yanB[i]>0 else y00+rng.uniform(28,60))) if don==0 else (max(1872+rng.random()*3.5 if yanB[i]>0 else 0,s1+.6,y00),y)
        if s1-s0<4: 
            continue
        gw,gd=(9,15) if don==0 else (20,30) if merk else (12,20)
        nx=max(1,int((hi[0]-lo[0])//gw)); ny=max(1,int((hi[1]-lo[1])//gd))
        if nx*ny>60: q=math.sqrt(60/(nx*ny)); nx=max(1,int(nx*q)); ny=max(1,int(ny*q))
        dx,dy=(hi-lo)/(nx,ny)
        for ix in range(nx):
            for iy in range(ny):
                if rng.random()<(.3 if don==0 else .1): continue
                p=lo+np.array([(ix+.5)*dx,(iy+.5)*dy]); c=a[0]+p[0]*e+p[1]*f
                w2=min(dx,gw*1.6)*rng.uniform(.33,.46); d2=min(dy,gd*1.6)*rng.uniform(.33,.46)
                q=np.array([c-w2*e-d2*f,c+w2*e-d2*f,c+w2*e+d2*f,c-w2*e+d2*f])
                hb=rng.uniform(4,8.5) if don==0 else (rng.uniform(12,24) if merk else rng.uniform(6,13))
                if don==1 and merk and rng.random()<.12: hb=rng.uniform(30,55)
                yy0=max(s0+rng.random()*min(5 if don and yanB[i]>0 else 14,(s1-s0)*.5),float(orn(dolgu,c[0],c[1]))+2.5)
                if parkA[int(np.clip(N-(c[1]-Y0)*P,0,N-1)),int(np.clip((c[0]-X0)*P,0,N-1))] and float(orn(dolgu,c[0],c[1]))>1801: continue
                if any(math.hypot(c[0]-x_,c[1]-y_)<r_ and yy0<b1_ and s1>b0_ for x_,y_,r_,b0_,b1_ in YSK): continue
                if yy0>s1-2 or (orS(c[0],c[1])): continue
                ekle(q,hb,yy0,s1,0 if don==0 else 1 if hb<28 else 2,rng.random(),cati=rng.uniform(2,3.8) if hb<13 and rng.random()<(.9 if don==0 else .5) else 0); onc+=1
print("MART",[(B[q][5],round(h[q]),int(yil[q]),C[q].round().tolist()) for q in np.flatnonzero((np.hypot(C[:,0]+456,C[:,1]-711)<110)&(al>2500))]); print("184m",[(C[q].round().tolist(),B[q][5],int(yil[q]),round(al[q])) for q in np.flatnonzero((h>183)&(h<185))]); exec(open("spikes/sehir/v2_yapi.py",encoding="utf-8").read())
z=lambda l,t:np.concatenate(l).astype(t)
np.savez(M+"bina.npz",v=z(V,"f4"),top=z(top,"f4"),h=z(vh,"f4"),zb=z(zb,"f4"),y0=z(va,"f4"),y1=z(vb,"f4"),loops=z(F,"i4"),fl=z(FL,"i4"),kl=z(fk,"f4"),sd=z(fs,"f4"),ky=z(fy,"f4"),uv=z(uv,"f4"))
print("öncül",onc,"köşe",nv,"yüz",sum(map(len,FL)),round(time.time()-T0,1))
i=rng.integers(0,n,(60000,2)); i2=rng.integers(0,n,(900000,2)); sb=np.asarray(Image.fromarray(suA).resize((n,n),Image.BOX).filter(ImageFilter.GaussianBlur(26))).astype(float)/255; kr=sb[i2[:,0],i2[:,1]]; ormn=gur(90,11)[i2[:,0],i2[:,1]]*.6+gur(300,12)[i2[:,0],i2[:,1]]*.4; r2=np.hypot(gx[0,i2[:,1]],gy[i2[:,0],0]); i2=i2[(kr>.03)&(kr<.6)&(ormn>.05)&(r2<4800)&(dog[i2[:,0],i2[:,1]]<0)][:26000]; print("orman",len(i2)); i=np.r_[i,i2]; tx=gx[0,i[:,1]]; ty=gy[i[:,0],0]; pk=np.asarray(park)[np.clip((i[:,0]*4),0,N-1),np.clip(i[:,1]*4,0,N-1)]>0; ok=~orS(tx,ty)&(np.hypot(tx,ty)<6500); np.savez(M+"agac.npz",x=tx[ok],y=ty[ok],park=pk[ok],yer=orn(yer,tx,ty)[ok],dol=orn(dolgu,tx,ty)[ok])
o=np.stack([suA,np.asarray(yol),np.asarray(park)],-1)[::8,::8].copy(); o2=np.asarray(Image.open(M+"maskB.png"))[::2,::2]; Image.fromarray(np.hstack([o,o2])).save(M+"onizleme.png")
