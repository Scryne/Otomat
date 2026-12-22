# kareler + renk + yazı/etiket katmanı -> ffmpeg. yazi2.py kareler cikti.mp4 [ses.wav] | yazi2.py kareler --ornek n1,n2 kontak.jpg
import json,sys,subprocess,math,os,functools,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
F="otomat/varliklar/fontlar/"; L=json.load(open("calisma/sehir/film2.json")); FPS=24; W,H=1920,1080; KX=111320*math.cos(math.radians(41.882))
f=functools.lru_cache(None)(lambda a,b:ImageFont.truetype(F+a,b)); BB,BS,BM,BR="BarlowCondensed-Bold.ttf","BarlowCondensed-SemiBold.ttf","Barlow-Medium.ttf","Barlow-Regular.ttf"; AM=(255,184,77)
NF=[(1833,350),(1840,4470),(1850,29963),(1860,112172),(1870,298977),(1880,503185),(1890,1099850),(1900,1698575),(1910,2185283),(1920,2701705),(1930,3376438),(1940,3396808),(1950,3620962),(1960,3550404),(1970,3366957),(1980,3005072),(1990,2783726),(2000,2896016),(2010,2695598),(2020,2746388),(2027,2746388)]
def nufus(y):
    n=math.exp(np.interp(y,[a for a,_ in NF],[math.log(b) for _,b in NF])); k=10**max(1,len(str(int(n)))-3); return f"{int(round(n/k)*k):,}"
OLAY=[(13.2,19.2,"A RIVER MEETS A LAKE","Potawatomi country. By 1790, Jean Baptiste Point du Sable farms at the river mouth"),(20.2,25.8,"FORT DEARBORN, 1803","The US Army builds a log fort beside the river"),(27.2,32.4,"AUGUST 15, 1812","The garrison is attacked after leaving the fort. The fort is burned, then rebuilt"),
(39.6,44.8,"THE FIRST STREET PLAN, 1830","James Thompson maps a town of fewer than 100 people"),(45.4,50.8,"A TOWN IN 1833, A CITY IN 1837","About 350 people live here when it becomes a town"),(62.4,70.4,"THE CANAL AND THE RAILROAD, 1848","The canal links the Great Lakes to the Mississippi. The first railroad starts the same year"),
(75,82.6,"LIFTING THE CITY","In the 1850s and 1860s, whole brick buildings are raised on jackscrews above the mud"),(86.5,93.6,"BOOM TOWN","From 30,000 people in 1850 to nearly 300,000 in 1870"),(103.4,117.4,"THE GREAT CHICAGO FIRE","About 17,000 buildings destroyed. More than 100,000 people homeless"),
(127,134.4,"THE WATER TOWER, 1869","The only public building in the burned zone to survive the fire"),(137.5,144.8,"THE CITY REBUILDS","By 1880, more than half a million people live here"),(149,157.6,"HOME INSURANCE BUILDING, 1885","Often cited as the world's first skyscraper: 10 stories, 42 m (138 ft)"),
(163.6,170.8,"MASONIC TEMPLE, 1892","21 stories. Chicago's tallest building from 1895 into the 1920s"),(172,178.4,"THE WORLD'S FAIR, 1893","More than 27 million people visit the fairgrounds, south of this view"),(183,190.6,"THE LOOP, 1897","Elevated trains circle downtown. They still do"),(191.8,198.8,"THE RIVER RUNS BACKWARD, 1900","A new canal turns the Chicago River away from Lake Michigan"),
(201.6,207.8,"THE PLAN OF CHICAGO, 1909","Daniel Burnham's plan calls for wider streets, parks and a new lakefront"),(208.6,213.8,"THE EASTLAND, JULY 24, 1915","A steamer capsizes at its dock in the river. 844 people are killed"),(216.4,222.4,"NAVY PIER, 1916","1,010 m (3,300 ft) long, reaching out into Lake Michigan"),(224.6,229.6,"MICHIGAN AVENUE BRIDGE, 1920","It opens the north bank to the towers that follow"),
(230.4,237.4,"WRIGLEY BUILDING, 1921","White terra cotta, 130 m (425 ft) tall"),(239,246.4,"TRIBUNE TOWER, 1925","141 m (462 ft), with a crown inspired by Rouen Cathedral"),(248.6,254.8,"BUCKINGHAM FOUNTAIN, 1927","Grant Park stands largely on land taken from the lake"),(257,262.6,"MERCHANDISE MART, 1930","The largest building in the world when it opens"),(264.6,271.6,"BOARD OF TRADE, 1930","184 m (605 ft). Chicago's tallest building until 1965"),
(275.6,283,"A CENTURY OF PROGRESS, 1933","The city's second world's fair draws 48 million visitors in two years"),(295.6,303.6,"PEAK POPULATION, 1950","3.6 million people, a number Chicago has never reached again"),(314.6,323.4,"MARINA CITY, 1963","Two 65-story towers, the tallest apartment buildings in the world when finished"),(331,341.4,"JOHN HANCOCK CENTER, 1969","100 stories, 344 m (1,128 ft). The X-braces are part of the structure"),
(347.6,364.6,"SEARS TOWER","Nine steel tubes, bundled into one. First beam: June 1971"),(369.4,377.4,"THE TALLEST BUILDING ON EARTH","It holds the title for nearly 25 years. Today: Willis Tower"),(384.4,391.4,"THE FLOOD BELOW, 1992","The river breaks into an old tunnel. 250 million gallons fill downtown basements"),(396.8,403,"MILLENNIUM PARK, 2004","A 24.5-acre park (9.9 ha) opens at the edge of downtown"),
(404.6,411.8,"TRUMP TOWER, 2009","423 m (1,388 ft) with its spire"),(417.6,425.2,"ST. REGIS CHICAGO, 2020","365 m (1,198 ft). The tallest building in the world designed by a woman"),(429,436.8,"CHICAGO TODAY","From fewer than 100 people to 2.7 million in under 200 years"),(455,466.6,"LAND MADE SINCE 1833","Fill, including rubble from the 1871 fire, moved the shore east (1833 line approximate)"),(475.4,483.6,"WHICH CITY SHOULD GROW NEXT?","Tell us in the comments")]
DON=[(1780,"POTAWATOMI COUNTRY"),(1803,"FRONTIER POST"),(1833,"FRONTIER TOWN"),(1848,"BOOM TOWN"),(1871.77,"THE GREAT FIRE"),(1871.81,"REBUILDING"),(1885,"THE FIRST SKYSCRAPERS"),(1909,"THE CITY PLANNED"),(1920,"THE ROARING TWENTIES"),(1930,"THE DEPRESSION YEARS"),(1941,"WAR AND POSTWAR"),(1958,"THE MODERN CITY"),(1974,"AGE OF THE SUPERTALLS"),(2000,"THE GLOBAL CITY")]
# ad, enlem, boylam, tepe yüksekliği, ilk yıl, son yıl, öncelik (küçük = önemli), en çok uzaklık
E=[("CHICAGO RIVER",41.8886,-87.6215,3,1700,1838,4,2600),("LAKE MICHIGAN",41.8800,-87.6090,3,1700,1870,3,4200),("LAKE MICHIGAN",41.8800,-87.5990,3,1925,3000,6,4200),("DU SABLE'S FARM",41.8897,-87.6232,9,1788,1801,1,2500),("KINZIE HOUSE",41.8897,-87.6232,9,1804,1833,3,1600),("FORT DEARBORN",41.88765,-87.62455,16,1803.8,1812.6,1,2500),("FORT DEARBORN",41.88765,-87.62455,16,1816.8,1855,1,2300),("WOLF POINT",41.8872,-87.6378,8,1822,1862,3,2300),
("NORTH BRANCH",41.8925,-87.6420,3,1800,1868,6,2500),("SOUTH BRANCH",41.8820,-87.6382,3,1800,1868,6,2500),("LAKE STREET",41.8857,-87.6310,10,1836,1866,5,1900),("NORTH SIDE",41.8960,-87.6300,14,1850,1900,5,2900),("WEST SIDE",41.8830,-87.6500,14,1850,1900,5,3400),("SOUTH SIDE",41.8700,-87.6290,14,1850,1900,5,3400),
("WHERE THE FIRE BEGAN",41.8692,-87.6417,8,1870.5,1871.81,1,3600),("WATER TOWER",41.89717,-87.62442,47,1869,1871.76,3,2600),("WATER TOWER",41.89717,-87.62442,47,1871.84,3000,3,1500),("STATE STREET",41.8815,-87.6278,20,1876,1912,6,1700),("HOME INSURANCE BUILDING",41.8796,-87.6318,45,1885.2,1931,1,1700),("THE ROOKERY",41.87908,-87.63211,50,1888.6,1935,3,1000),("MONADNOCK BUILDING",41.8775,-87.62944,66,1892.5,1945,3,1100),("AUDITORIUM",41.87611,-87.62528,73,1889.8,1945,3,1500),
("MASONIC TEMPLE",41.8848,-87.62735,92,1892.5,1938.6,1,1700),("THE LOOP 'L'",41.8769,-87.6300,12,1897.6,1925,2,1000),("GRANT PARK",41.8745,-87.6200,8,1902,3000,5,2400),("LINCOLN PARK",41.9200,-87.6330,8,1880,3000,6,3600),("NAVY PIER",41.8917,-87.6060,30,1916.2,3000,3,3000),("DUSABLE BRIDGE",41.88886,-87.62436,14,1920.5,3000,4,900),
("WRIGLEY BUILDING",41.8894,-87.6248,130,1921.8,3000,2,1300),("TRIBUNE TOWER",41.8904,-87.6237,141,1925.2,3000,2,1300),("35 EAST WACKER",41.8866,-87.6269,161,1927.2,1999,4,1100),("CARBIDE & CARBON",41.8866,-87.6247,153,1929.6,1999,4,1000),("PALMOLIVE BUILDING",41.8998,-87.6237,172,1930,1990,4,1700),("CIVIC OPERA",41.8825,-87.6375,171,1930,1998,4,1500),("SOLDIER FIELD",41.8623,-87.6167,32,1924.9,3000,3,2300),("FIELD MUSEUM",41.8663,-87.6170,28,1921.5,3000,3,2300),("ADLER PLANETARIUM",41.8663,-87.6068,22,1930.5,3000,4,2300),
("BUCKINGHAM FOUNTAIN",41.87579,-87.61894,34,1927.6,3000,2,1300),("MERCHANDISE MART",41.8884,-87.6355,70,1930.4,3000,2,1500),("BOARD OF TRADE",41.8777,-87.63227,190,1930.6,3000,2,1500),("WORLD'S FAIR 1933",41.8590,-87.6085,45,1933.2,1935.2,1,3000),("PRUDENTIAL BUILDING",41.8848,-87.6232,183,1956,1999,3,1900),("MARINA CITY",41.8880,-87.6288,179,1963.6,3000,2,1500),("DALEY CENTER",41.88393,-87.6302,198,1965.8,1999,3,1500),("LAKE POINT TOWER",41.89167,-87.61222,197,1968.6,3000,4,2100),
("JOHN HANCOCK CENTER",41.8988,-87.6230,352,1969.3,3000,2,3400),("AON CENTER",41.88528,-87.62139,346,1974,3000,3,3400),("WILLIS TOWER",41.8789,-87.6358,446,2009.6,3000,1,4200),("SEARS TOWER",41.8789,-87.6358,446,1974.4,2009.5,1,4200),("CROWN FOUNTAIN & CLOUD GATE",41.8827,-87.6233,14,2006.6,3000,4,1100),("MILLENNIUM PARK",41.8832,-87.6220,40,2004.6,3000,3,1700),("TRUMP TOWER",41.8889,-87.6264,423,2009.4,3000,2,3400),("AQUA",41.8864,-87.6200,262,2010.2,3000,4,1500),("ST. REGIS",41.8871,-87.6173,365,2020.6,3000,2,3400)]
yum=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x))); pen=lambda t,a,b,g=.45:yum((t-a)/g)*yum((b-t)/g)
G=np.array([(np.clip((np.arange(H)-H*.64)/(H*.36),0,1)**1.3*.66*255)]*2).T.astype(np.uint8); GOL=Image.fromarray(np.repeat(G[:,:1],W,1)); UST=Image.fromarray(np.repeat((np.clip(1-np.arange(H)/210,0,1)**1.4*.34*255).astype(np.uint8)[:,None],W,1))
def izdus(K,la,lo,z):
    v=np.array([(lo+87.63)*KX,(la-41.882)*111050,z])-K["kam"]; n=np.array(K["hedef"])-K["kam"]; n/=np.linalg.norm(n); x=np.cross(n,[0,0,1]); x/=np.linalg.norm(x); y=np.cross(x,n); d=v@n
    if d<20: return None
    o=K["mm"]/36*W/d; return W/2+(v@x)*o,H/2-(v@y)*o,float(np.linalg.norm(v))
def etiket_plani(): # etiketlerin kare başına saydamlığı: çakışma çözümü yapışkan, geçiş yumuşak
    n=len(L); A=np.zeros((n,len(E)),np.float32); fo=f(BS,30); gen=[fo.getlength(e[0])+len(e[0])*1.5+16 for e in E]; acik=set()
    for i in range(0,n,4):
        K=L[i]; t=i/FPS; y=K["yil"]; aday=[]
        if t<13 or K["harita"]>.02 or K["dolgu"]>.02 or t>474: acik=set(); continue
        for j,e in enumerate(E):
            if not e[4]<=y<=e[5]: continue
            q=izdus(K,e[1],e[2],e[3])
            if q is None or q[2]>e[7]*2.5: continue
            X,Y=q[0],q[1]-54; g=gen[j]
            if X-g/2<30 or X+g/2>W-30 or Y<62 or Y>H-262 or (X+g/2>W-470 and Y<230): continue
            if q[2]>e[7]*2.3 and j not in acik: continue
            if 346<t<379 and (abs(X-izdus(K,41.8789,-87.6358,200)[0])<230 or e[6]>3): continue
            aday.append((e[6]-(1.5 if j in acik else 0),q[2],j,(X-g/2,Y-34,X+g/2,Y+12),q[0],q[1]))
        yer=[]; yeni=set()
        for p,d_,j,k,qx,qy in sorted(aday):
            if len(yer)>=11: break
            if any(k[0]<r[2]+4 and k[2]>r[0]-4 and k[1]<r[3]+8 and k[3]>r[1]-8 for r in yer) or any(k[0]-6<a<k[2]+6 and k[1]-60<b<k[3]+4 for a,b in ((0,0),)): continue
            yer+= [k]; yeni.add(j)
        acik=yeni
        for j in yeni: A[i:i+4,j]=1
    w=int(.6*FPS); c=np.hanning(w+2)[1:-1]; c/=c.sum(); return np.stack([np.convolve(A[:,j],c,"same") for j in range(len(E))],1)
PL="calisma/sehir/etiket.npy"
def yaz(im,xy,s,fo,a,capa="ls",renk=(255,255,255),ar=0,golge=1.):
    if a<=.01: return
    d0=ImageDraw.Draw(im); w=sum(fo.getlength(c)+ar for c in s)-ar if ar else fo.getlength(s); x0=xy[0]-(w if capa[0]=="r" else w/2 if capa[0]=="m" else 0); hh=fo.size
    b=(int(max(0,x0-24)),int(max(0,xy[1]-hh*1.05-20)),int(min(W,x0+w+26)),int(min(H,xy[1]+hh*.35+22)))
    if b[2]-b[0]<4 or b[3]-b[1]<4: return
    k=Image.new("L",(b[2]-b[0],b[3]-b[1])); d=ImageDraw.Draw(k); x=x0-b[0]; y=xy[1]-b[1]
    if ar:
        for c in s: d.text((x,y),c,255,font=fo,anchor="ls"); x+=fo.getlength(c)+ar
    else: d.text((x,y),s,255,font=fo,anchor="ls")
    im.paste((0,0,0),b,k.filter(ImageFilter.GaussianBlur(max(3,hh*.09))).point(lambda v:int(min(255,v*1.5)*a*golge))); im.paste(renk,b,k.point(lambda v:int(v*a)))
RK=[(1870,(226,72,58)),(1895,(238,126,78)),(1920,(243,178,96)),(1945,(222,212,132)),(1970,(108,204,166)),(1995,(104,172,228)),(2024,(156,138,226))]
def _lut(): # gündüz rengi: S eğrisi + sıcak ışık, serin gölge; gece oranında azalır
    x=np.linspace(0,1,256); e=x+.34*(x-.40)*x*(1-x)*4*.62; w=e**1.15; return [np.clip(e*(1+k*w)+g_*(1-e)**3*e*4,0,1)*255 for k,g_ in ((.070,-.04),(.008,-.01),(-.105,.04))]
LUT=_lut(); ID=np.arange(256.)
def kare(a):
    d,i=a; K=L[i]; t=i/FPS; y=K["yil"]; im=Image.open(f"{d}/{i:05d}.jpg").convert("RGB")
    if im.width!=W: im=im.resize((W,H),Image.BICUBIC)
    g=K["gece"]
    if g>.02: # ışık hâlesi: parlak yerlerin iki ölçekte bulanığı, ekran karışımı
        x=np.asarray(im.resize((W//2,H//2),Image.BILINEAR),np.float32)/255; pr=x*np.clip((x.max(2,keepdims=True)-.34)/.4,0,1); q=Image.fromarray((pr*255).astype(np.uint8)); b1=np.asarray(q.filter(ImageFilter.GaussianBlur(4)),np.float32); b2=np.asarray(q.resize((W//8,H//8),Image.BILINEAR).filter(ImageFilter.GaussianBlur(7)).resize((W//2,H//2),Image.BICUBIC),np.float32)
        im=ImageChops.screen(im,Image.fromarray(np.clip((b1*.55+b2*(1.1 if t>400 else .6))*g*np.array([1.05,.95,.82],np.float32),0,255).astype(np.uint8)).resize((W,H),Image.BICUBIC))
    if K["harita"]<1: qk=(1-g)*(1-K["harita"]*.7); im=im.point([int(round(v)) for c in LUT for v in ID*(1-qk)+c*qk])
    im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.17-.07*g)).enhance(1.24); im=ImageEnhance.Brightness(im).enhance(1.06); im.paste((6,9,16),(0,0),GOL); im.paste((6,9,16),(0,0),UST)
    ust=pen(t,.4,5.4,.6); alt=yum((t-6.2)/.5)*(1-yum((t-484.2)/1))
    yaz(im,(W/2,262),"CHICAGO",f(BB,240),ust,"m",ar=28); yaz(im,(W/2,340),"230 YEARS, BUILDING BY BUILDING",f(BS,48),ust,"m",ar=6)
    if K["harita"]>.01: im.paste((6,9,16),(0,0),GOL.point(lambda v:int(v*.9*min(1,K["harita"]))))
    if AK is not None and AK[i].max()>.02:
        dr=ImageDraw.Draw(im,"RGBA")
        for j in np.flatnonzero(AK[i]>.02):
            e=E[j]; q=izdus(K,e[1],e[2],e[3])
            if q is None: continue
            p=yum(float(AK[i,j])); X,Y=q[0],q[1]; dr.line([(X,Y),(X,Y-50*p)],(255,255,255,int(215*p)),2); dr.ellipse((X-4,Y-4,X+4,Y+4),(*AM,int(255*p))); yaz(im,(X,Y-60),e[0],f(BS,30),p,"m",ar=1.5)
    ye="OCT 1871" if 1871.765<=y<=1871.805 and t>100 else str(int(y)); fy=f(BB,176); yaz(im,(84,H-84),ye,fy,alt); x=84+fy.getlength("OCT 1871" if len(ye)>4 else "2026")+46
    if t>12.5: 
        do=[s for b,s in DON if b<=y][-1]; yaz(im,(88,H-238),do,f(BS,36),alt*yum((t-12.6)/.5)*(1-harita_a(K)),renk=AM,ar=3)
    for a_,b_,s1,s2 in OLAY:
        p=pen(t,a_,b_)
        if p>.01: im.paste(AM,(int(x),H-206,int(x)+5,H-206+int(122*p))); yaz(im,(x+34,H-146+(1-p)*14),s1,f(BB,66),p,ar=1); yaz(im,(x+34,H-92+(1-p)*14),s2,f(BM,35),p)
    s=pen(t,347.6,367.6,.35); nf=alt*(1-pen(t,347.2,368,.35))*(1-harita_a(K))*yum((y-1832.5)/1.2)
    yaz(im,(W-84,92),"POPULATION" if y<2020 else "POPULATION, 2020 CENSUS",f(BS,34),nf,"r",(228,232,238),4); yaz(im,(W-84,166),nufus(max(y,1833)),f(BB,82),nf,"r")
    m=min(K["sears"][0],108)*442.1/108; yaz(im,(W-84,92),"HEIGHT",f(BS,34),s,"r",(228,232,238),4); yaz(im,(W-84,166),f"{m:.0f} m  /  {m*3.28084:,.0f} ft",f(BB,82),s,"r")
    p=yum(K["harita"]*1.0) if 438<t<454 else 0
    if p>.01:
        yaz(im,(x+34-0,H-168),"EVERY BUILDING, BY THE YEAR IT WAS BUILT",f(BB,60),p,ar=1); x0,x1,yb=int(x+36),int(x+36+960),H-138; q=np.linspace(1870,2024,x1-x0); r=np.stack([np.interp(q,[a for a,_ in RK],[c[k] for _,c in RK]) for k in range(3)],-1).astype(np.uint8); im.paste(Image.fromarray(np.repeat(r[None],22,0)),(x0,yb),Image.new("L",(x1-x0,22),int(255*p)))
        for q in (1870,1900,1930,1960,1990,2020): yaz(im,(x0+(q-1870)/154*(x1-x0),yb+58),str(q),f(BS,30),p,"m")
        yaz(im,(x1+24,yb+20),"Grey: no year on record",f(BM,28),p)
    p=yum((t-477)/.8)*(1-yum((t-484.2)/1)); yaz(im,(W-84,H-104),"Data: City of Chicago, © OpenStreetMap contributors, US Census",f(BR,25),p,"r",(225,230,238)); yaz(im,(W-84,H-70),"Undated and vanished buildings are modelled",f(BR,25),p,"r",(225,230,238))
    kk=yum((t-484.4)/1.4)
    return Image.blend(im,Image.new("RGB",(W,H)),kk) if kk>0 else im
def harita_a(K): return min(1,K["harita"]*2)
AK=None
def bas():
    global AK
    AK=np.load(PL)
def bayt(a): return kare(a).tobytes()
if __name__=="__main__":
    np.save(PL,etiket_plani()); bas(); D=sys.argv[1]; print("etiket ort",round(float((AK>.5).sum(1)[320:10400].mean()),1),"hiç görünmeyen",[E[j][0] for j in np.flatnonzero(AK.max(0)<.5)])
    if sys.argv[2]=="--ornek":
        ns=[int(v) for v in sys.argv[3].split(",")]; s=int(sys.argv[5]) if len(sys.argv)>5 else 2; w=1920//s; K=Image.new("RGB",(w*s,w*9//16*-(-len(ns)//s)))
        with Pool(4,bas) as h:
            for j,im in enumerate(h.imap(kare,[(D,n) for n in ns])): K.paste(im.resize((w,w*9//16),Image.LANCZOS),(j%s*w,j//s*(w*9//16)))
        K.save(sys.argv[4],quality=88); sys.exit()
    ses=["-i",sys.argv[3],"-c:a","aac","-b:a","256k","-shortest"] if len(sys.argv)>3 else []
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",*ses,"-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",sys.argv[2]],stdin=subprocess.PIPE)
    with Pool(6,bas) as h:
        for b in h.imap(bayt,[(D,i) for i in range(len(L))],chunksize=2): p.stdin.write(b)
    p.stdin.close(); print("ffmpeg",p.wait())
