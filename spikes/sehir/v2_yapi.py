# --- ünlü yapılar (bina.npz içine; pencere dokusu malzemeden) ve renkli ekler
def hx(la,lo): x,y=xy(lo,la); return float(x),float(y)
bs=lambda bit,h:bit-(1.2+h/120)
def tz(b0,h,k): # gövde k oranına ne zaman erişir
    q=np.linspace(0,1,400); return b0+(1.2+h/120)*float(np.interp(k,q*q*(3-2*q),q))
# John Hancock: 100 kat, 344 m, yukarı daralan gövde + çapraz çelik
x,y=hx(41.8988,-87.6230); a=kut(x,y,HW:=80.8,HD:=50.3); u=kut(x,y,48.8,30.5); HB=bs(1969,344); ekle(a,344,HB,3000,3,.5,0,u,ky=1969); ekle(ic(u,.8),350,HB,3000,3,.5,344)
SY=(.028,.028,.032)
for f in range(4):
    A0,A1,U0,U1=a[f],a[(f+1)%4],u[f],u[(f+1)%4]; dis=np.array([[0,-1],[1,0],[0,1],[-1,0]][f],float)*.7
    ks=[0,.19,.37,.535,.685,.82] if f%2==0 else [0,.19,.37,.535,.685,.82]
    ks=ks+[.94]
    P_=lambda s_,k:np.r_[(A0+(A1-A0)*s_)*(1-k)+(U0+(U1-U0)*s_)*k+dis,k*344]
    for k0,k1 in zip(ks[:-1],ks[1:]):
        for s0,s1_ in ((0,1),(1,0)):
            p,q=P_(s0,k0),P_(s1_,k1); e=np.array([1,0,0]) if f%2==0 else np.array([0,1,0]); d3=np.r_[dis*.9,0]
            ekk(np.stack([p-e*1.3,p+e*1.3,p+e*1.3+d3,p-e*1.3+d3,q-e*1.3,q+e*1.3,q+e*1.3+d3,q-e*1.3+d3]),SY,tz(HB,344,k1)-.4)
        p,q=P_(0,k1),P_(1,k1); ekir(p[:2],q[:2],1.6,p[2]-1.3,p[2]+1.3,SY,tz(HB,344,k1)-.4)
for sx_ in (-11,11):
    for q in range(6): ekut(x+sx_,y,3.4-q*.4,3.4-q*.4,350+q*18,368+q*18,(.75,.75,.75) if q%2 else (.6,.05,.04),1969+q*.05)
# Board of Trade: yan kanatlar, kule, bakır piramit
x,y=-188.,-476.; ekle(kut(x,y-67,58,58),95,bs(1980,95),3000,4,.3,ky=1980); ekle(kut(x,y,53,73),50,bs(1929.9,50),3000,2,.1,ky=1930)
for q in (-17.5,17.5): ekle(kut(x+q,y+4,18,60),104,bs(1930,104),3000,2,.1,50,ky=1930)
ekle(kut(x,y-6,22,44),148,bs(1930.2,148),3000,2,.1,50,ky=1930); ekle(kut(x,y-6,17,34),160,bs(1930.2,160),3000,2,.1,148,ky=1930); ekut(x,y-6,17,34,160,181,(.13,.27,.22),1930.2,k=.12); ekut(x,y-6,1.6,1.6,180,190,(.6,.6,.55),1930.4)
# önceki Board of Trade (1885-1929), saat kulesi 1895'te indi
ekle(kut(x,y,50,60),38,1884.8,1929,2,.75,cati=9); ekle(kut(x,y+26,11,11),80,1885,1895,2,.75,38); ekut(x,y+26,11,11,80,98,(.10,.10,.11),1885.2,1895,k=.05)
# Tribune Tower
x,y=hx(41.8904,-87.6237); ekle(kut(x,y,31,42),92,bs(1924.4,92),3000,2,.45,ky=1925); ekle(cok(x,y,13,8,math.pi/8),124,bs(1924.7,124),3000,2,.45,92,ky=1925); ekle(cok(x,y,8.5,8,math.pi/8),141,bs(1924.8,141),3000,2,.45,124,ky=1925)
for t in range(8):
    c,s_=math.cos(t*math.pi/4+math.pi/8),math.sin(t*math.pi/4+math.pi/8); ekir((x+17*c,y+17*s_),(x+9*c,y+9*s_),1.6,92,112,(.40,.36,.29),1924.8,zq0=112,zq1=127); ekut(x+16.5*c,y+16.5*s_,2,2,92,118,(.42,.38,.31),1924.8,k=.3)
# Wrigley: beyaz terra cotta, saatli güney kulesi, kuzey yapısı
BE=(.66,.64,.58); x,y=hx(41.88956,-87.62478); ekle(kut(x-4,y-14,42,34),62,bs(1920.9,62),3000,2,.45,ky=1921); ekle(kut(x-4,y-20,17,17),104,bs(1921.1,104),3000,2,.45,62,ky=1921)
ekut(x-4,y-20,14,14,104,113,BE,1921.2); ekut(x-4,y-20,11,11,113,122,BE,1921.3,k=.8); ekut(x-4,y-20,7,7,122,130,BE,1921.4,k=.1)
for dx,dy in ((0,-7.2),(0,7.2),(-7.2,0),(7.2,0)): ekut(x-4+dx,y-20+dy,6 if dy else .6,6 if dx else .6,105.5,111.5,(.05,.05,.05),1921.3)
ekle(kut(x-4,y+26,46,32),70,bs(1924.3,70),3000,2,.45,ky=1924)
# Water Tower (1869; yangından kurtuldu)
KT=(.52,.45,.31); x,y=hx(41.89717,-87.62442); ekut(x,y,14,14,0,12,KT,1868.5); ekut(x,y,10,10,12,22,KT,1868.6); ekut(x,y,5.5,5.5,22,43,KT,1868.8,k=.8); ekut(x,y,5,5,43,47,(.12,.2,.17),1869,k=.1)
for i_ in (-1,1):
    for j_ in (-1,1): ekut(x+i_*6.3,y+j_*6.3,2,2,0,17,KT,1868.6,k=.7); ekut(x+i_*4.4,y+j_*4.4,1.5,1.5,12,27,KT,1868.7,k=.7)
ekut(x+48,y,30,24,0,11,KT,1868.4)
# Home Insurance (1885-1931)
x,y=hx(41.8796,-87.6318); ekle(kut(x,y,42,29),42.1,bs(1885,42),1931,2,.75); ekle(kut(x,y,43.5,30.5),43.6,bs(1885,43),1931,2,.75,41)
# Masonic Temple (1892-1939): 21 kat, dik çatı
x,y=hx(41.8848,-87.62735); ekle(kut(x,y,34,50),76,bs(1892,76),1939,1,.4); ekle(kut(x,y,34,50),76.2,bs(1892,76),1939,1,.4,76,cati=15)
# Fort Dearborn ve ilk evler
AH=(.23,.155,.085); AK=(.33,.24,.14); x,y=hx(41.88765,-87.62455)
for g0,g1 in ((1803.4,1812.62),(1816.3,1856)):
    w_=62
    for p,q in (((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): ekir((x+p[0]*w_/2,y+p[1]*w_/2),(x+q[0]*w_/2,y+q[1]*w_/2),1.,0,4.4,AH,g0,g1)
    for p in ((-1,1),(1,-1)): ekut(x+p[0]*w_/2,y+p[1]*w_/2,9,9,0,5,AH,g0+.2,g1); ekut(x+p[0]*w_/2,y+p[1]*w_/2,11,11,5,9,AK,g0+.3,g1); ekut(x+p[0]*w_/2,y+p[1]*w_/2,11.6,11.6,9,13,(.14,.10,.07),g0+.4,g1,k=.05)
    for dx,dy,ww,dd in ((-18,0,8,30),(18,2,8,30),(0,19,30,8),(2,-19,22,8)): ekut(x+dx,y+dy,ww,dd,0,5,AK,g0+.3,g1); ekk(np.r_[np.c_[kut(x+dx,y+dy,ww+1,dd+1),np.full(4,5)],np.c_[kut(x+dx,y+dy,.4 if ww<dd else ww,dd if ww<dd else .4),np.full(4,8.6)]],(.13,.095,.065),g0+.35,g1)
    ekut(x,y,.5,.5,0,22,(.6,.55,.5),g0+.5,g1); ekut(x+2.6,y,5,.25,18.5,22,(.5,.04,.04),g0+.5,g1)
EVL=[(41.8897,-87.6232,16,9,1788,1835),(41.8899,-87.6238,8,6,1789,1835),(41.8896,-87.6224,7,6,1789.5,1832)]+[(41.8880+rng.uniform(-.0016,.0016),-87.6375+rng.uniform(-.0022,.0022),rng.uniform(6,11),rng.uniform(5,7),1816+rng.random()*13,1838+rng.random()*8) for _ in range(22)]
for la,lo,w_,d_,g0,g1 in EVL:
    x,y=hx(la,lo)
    if orS(x,y): continue
    ekle(kut(x,y,w_,d_),3.6,g0,g1,0,.95,cati=2.6)
# Kelime: Potawatomi kulübeleri (temsilî yerleşim)
for _ in range(26):
    x,y=hx(41.8868+rng.normal(0,.0016),-87.6405+rng.normal(0,.0022))
    if not orS(x,y): ekle(cok(x,y,2.8,9),2.2,1700,1828+rng.random()*7,0,.95,0,cok(x,y,2.4,9)); ekle(cok(x,y,2.4,9),3.6,1700,1828,0,.95,2.2,cok(x,y,.6,9))
# Navy Pier (1916): iki uzun depo, baş yapı, uçta salon; 1993'te yenilendi
PB=(.42,.25,.17); PC=(.30,.29,.27)
for y0_ in (1048,1112): ekut(2050,y0_,900,26,0,11,PB,1914.6,1993); ekk(np.r_[np.c_[kut(2050,y0_,902,28),np.full(4,11)],np.c_[kut(2050,y0_,902,3),np.full(4,15)]],PC,1914.9,1993)
ekut(1585,1080,34,92,0,16,PB,1914.5); ekut(1585,1050,10,10,16,34,PB,1914.8,k=.8); ekut(1585,1110,10,10,16,34,PB,1914.8,k=.8); ekut(2560,1080,60,86,0,15,PB,1914.8); ekk(np.r_[np.c_[kut(2560,1080,62,88),np.full(4,15)],np.c_[kut(2560,1080,10,40),np.full(4,30)]],PC,1915)
# dönme dolap 1995
for q in range(24):
    a0,a1_=q*math.pi/12,(q+1)*math.pi/12; p,r=np.array([1935+22*math.cos(a0),24+22*math.sin(a0)]),np.array([1935+22*math.cos(a1_),24+22*math.sin(a1_)]); ekk(np.array([[p[0],1003,p[1]-.5],[r[0],1003,r[1]-.5],[r[0],1006,r[1]-.5],[p[0],1006,p[1]-.5],[p[0],1003,p[1]+.5],[r[0],1003,r[1]+.5],[r[0],1006,r[1]+.5],[p[0],1006,p[1]+.5]]),(.75,.75,.78),1995)
    if q%2==0: ekk(np.array([[1934.7,1004,24],[p[0],1004,p[1]],[p[0],1005,p[1]],[1934.7,1005,24],[1935.3,1004,24.6],[p[0]+.4,1004,p[1]+.4],[p[0]+.4,1005,p[1]+.4],[1935.3,1005,24.6]]),(.7,.7,.72),1995)
# Millennium Park: konser sahnesi, kafes ve Cloud Gate
GU=(.62,.64,.67); x,y=hx(41.88325,-87.62185); ekut(x,y,38,16,0,15,(.42,.36,.30),2003.4)
for q in range(9):
    a_=(q-4)*.36; px_,py_=x+math.sin(a_)*30,y-6-math.cos(a_)*4; w_=7.5; b_=kut(px_,py_,w_,2.2); u_=kut(x+math.sin(a_)*41,y-17-abs(q-4)*1.5,w_*1.35,2.2); ekk(np.r_[np.c_[b_,np.full(4,9)],np.c_[u_,np.full(4,30+(4-abs(q-4))*2.4)]],GU,2003.6)
for q in range(-3,4): ekir((x+q*15,y-22),(x+q*13,y-125),.8,14,15,GU,2003.7); ekir((x-46,y-40-(q+3)*13),(x+46,y-40-(q+3)*13),.8,14,15,GU,2003.7)
for q in (-1,1):
    for r_ in range(5): ekut(x+q*47,y-28-r_*22,1,1,0,15,GU,2003.6)
x,y=hx(41.88266,-87.62330)
for z0_,z1_,w0_,k_ in ((3,5.5,11,1.65),(5.5,8,18,1.04),(8,10,18.8,.55)): ekut(x,y,w0_*.65,w0_,z0_,z1_,(.80,.82,.85),2005.5,k=k_)
for q in (-1,1): ekut(x,y+q*7.6,6,4,0,5,(.80,.82,.85),2005.4)
# deniz feneri 1893 kulesi
x,y=hx(41.88936,-87.5906); ekut(x,y,22,16,-1,4,(.4,.38,.35),1917); ekut(x,y,6,6,4,22,(.75,.74,.7),1919,k=.7); ekut(x-6,y,8,8,4,9,(.75,.74,.7),1919); ekut(x,y,4,4,22,26,(.5,.06,.04),1919,k=.4)
# --- köprüler: nehir üstü yol parçaları
KR=(.21,.055,.04); TA=(.45,.42,.36); nk=0; GEC={"Columbus":1982,"DuSable Lake Shore":1937,"Michigan":1920,"Wacker":1926,"Expressway":1960,"Congress":1956,"Orleans":1922,"Franklin":1920,"LaSalle":1928,"Wabash":1930,"Ohio":1961,"Ontario":1961}
for e in yk("kopru"):
    t=e["tags"]; 
    if t.get("highway") is None or not e.get("geometry"): continue
    x_,y_=geo(e["geometry"]); P0=np.stack([x_,y_],-1)
    if not any(orS(*(P0[i]*(1-k)+P0[i+1]*k)) for i in range(len(P0)-1) for k in (0,.25,.5,.75,1)): continue
    ad=t.get("name","") ; w_=G.get(t["highway"],12)*.95; L_=np.hypot(*np.diff(P0,axis=0).T).sum()
    if L_<18 or L_>700: continue
    o_=P0.mean(0); g0=max(float(orn(yer,*o_))+5,1850); g0=next((v for k,v in GEC.items() if k in ad),g0)
    if t["highway"]=="motorway": g0=max(g0,1957)
    if "DuSable" in ad or "Michigan" in ad: g0=max(g0,1920)
    dol_=float(orn(dolgu,*o_)); g0=max(g0,dol_+3 if dol_>1801 else 0); g0=1872.3+rng.random()*2 if 1850<g0<1871 and float(orn(yangin,*o_))>0 and rng.random()<.6 else g0
    for p,q in zip(P0[:-1],P0[1:]):
        if np.hypot(*(q-p))<1: continue
        ekir(p,q,w_,4.6,5.8,(.13,.13,.135),g0); e_=(q-p)/np.hypot(*(q-p)); n_=np.array([-e_[1],e_[0]])*w_/2
        for s_ in (-1,1): ekir(p+n_*s_,q+n_*s_,.9,3.4,7.6,KR,g0)
    if t.get("bridge:movable")=="bascule" or "bascule" in str(t):
        for p in (P0[0],P0[-1]):
            for s_ in (-1,1): c_=p+n_*s_*1.25; ekut(c_[0],c_[1],5,5,0,12,TA,max(g0,1900)); ekut(c_[0],c_[1],5.8,5.8,12,15,(.12,.16,.15),max(g0,1900),k=.2)
    nk+=1
print("köprü",nk)
# --- yükseltilmiş tren (L)
LR=(.075,.085,.075); nl=0
for e in yk("ray"):
    t=e["tags"]
    if t["railway"]!="subway" or t.get("tunnel") or not t.get("bridge"): continue
    x_,y_=geo(e["geometry"]); P0=np.stack([x_,y_],-1); ad=t.get("name",""); o_=P0.mean(0)
    if np.hypot(*o_)>6000: continue
    dong=-700<o_[0]<420 and -620<o_[1]<460; g0=1896.2 if dong else 1893 if o_[1]<-600 else 1899.5
    if "Orange" in ad: g0=1993
    if "Pink" in ad and o_[0]<-3000: g0=1896
    say=0.
    for p,q in zip(P0[:-1],P0[1:]):
        L_=np.hypot(*(q-p))
        if L_<.5: continue
        ekir(p,q,4.2,6.2,7.3,LR,g0+.2); say+=L_
        if say>17:
            say=0; e_=(q-p)/L_; n_=np.array([-e_[1],e_[0]])*3
            for s_ in (-1,1): c_=p+n_*s_; ekut(c_[0],c_[1],.7,.7,0,6.3,LR,g0)
    nl+=1
print("L parçası",nl)
# --- parklar ve sahil: çeşme, müze sırası, 1933 fuarı
x,y=hx(41.87579,-87.61894)
for q,(r_,z0,z1) in enumerate(((42,0,1.2),(15,1.2,3),(9,3,5.5),(5,5.5,8))): ekk(np.r_[np.c_[kut(x,y,r_*2,r_*2),np.full(4,z0)],np.c_[kut(x,y,r_*1.9,r_*1.9),np.full(4,z1)]],(.55,.42,.38) if q else (.5,.47,.42),1926.4+q*.1)
ekut(x,y,3,3,8,34,(.75,.82,.88),1927.2,k=.35)
for i_ in range(46):
    x,y=hx(rng.uniform(41.8535,41.8650),rng.uniform(-87.6105,-87.6060)); 
    if orS(x,y): continue
    r_=[(.75,.28,.05),(.08,.22,.55),(.78,.72,.58),(.7,.55,.08),(.55,.07,.06),(.12,.42,.36)][rng.integers(6)]; w_,d_=rng.uniform(18,55),rng.uniform(16,40); z_=rng.uniform(9,24); ekut(x,y,w_,d_,0,z_,r_,1932.3+rng.random()*.6,1935+rng.random()*.6)
    if rng.random()<.4: ekut(x,y,6,6,z_,z_+rng.uniform(18,42),(.8,.76,.66),1932.8,1935.2,k=.6)
ev=np.stack(EV).astype("f4"); print("ek kutu",len(ev),"Fort suda mı",bool(orS(*hx(41.88765,-87.62455))))
np.savez(M+"ek.npz",v=ev,renk=np.array(ER,"f4"),y0=np.array(E0,"f4"),y1=np.array(E1,"f4"),isik=np.array(EI,"f4"))
