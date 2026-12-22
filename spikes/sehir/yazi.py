# kareler + renk + yazı katmanı -> ffmpeg. Kullanım: yazi.py kareler cikti.mp4 [ses.wav] | yazi.py kareler --ornek n1,n2 kontak.jpg
import json,sys,subprocess,math,numpy as np
from multiprocessing import Pool
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
F="otomat/varliklar/fontlar/"; L=json.load(open("calisma/sehir/film.json")); FPS=30; W,H=1920,1080
f=lambda a,b:ImageFont.truetype(F+a,b)
NF=[(1833,350),(1840,4470),(1850,29963),(1860,112172),(1870,298977),(1880,503185),(1890,1099850),(1900,1698575),(1910,2185283),(1920,2701705),(1930,3376438),(1940,3396808),(1950,3620962),(1960,3550404),(1970,3366957),(1980,3005072),(1990,2783726),(2000,2896016),(2010,2695598),(2020,2746388),(2026,2746388)]
def nufus(y):
    n=math.exp(np.interp(y,[a for a,_ in NF],[math.log(b) for _,b in NF])); k=10**max(1,len(str(int(n)))-3); return f"{int(round(n/k)*k):,}"
OLAY=[(8.4,12.2,"INCORPORATED IN AUGUST 1833","A frontier town of 350 people beside the Chicago River"),(12.9,17.4,"THE CANAL OPENS, 1848","It links the Great Lakes to the Mississippi River system"),(21.7,29.7,"THE GREAT CHICAGO FIRE","17,500 buildings destroyed. About 100,000 people homeless"),
(31.6,35.6,"THE CITY REBUILDS","By 1880, more than half a million people live here"),(36.6,41.2,"HOME INSURANCE BUILDING, 1885","Often called the first skyscraper: 10 stories, 42 m (138 ft)"),(45.2,48.8,"PEAK POPULATION, 1950","3.6 million people, a number Chicago has never reached again"),
(50.4,60.6,"SEARS TOWER","Nine steel tubes, bundled into one. First beam: June 1971"),(61.8,66.4,"THE TALLEST BUILDING ON EARTH","It holds the title for nearly 25 years. Today: Willis Tower")]
yum=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
pen=lambda t,a,b,g=.45:yum((t-a)/g)*yum((b-t)/g)
gol=np.zeros((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W]; gol=np.clip((yy-H*.66)/(H*.34),0,1)**1.3*.62; GOL=Image.fromarray((gol*255).astype(np.uint8))
def yaz(im,xy,s,fo,a,capa="ls",renk=(255,255,255),ar=0):
    if a<=.01: return
    k=Image.new("L",(W,H)); d=ImageDraw.Draw(k)
    if ar:
        w=sum(d.textlength(c,font=fo)+ar for c in s)-ar; x=xy[0]-(w if capa[0]=="r" else w/2 if capa[0]=="m" else 0)
        for c in s: d.text((x,xy[1]),c,255,font=fo,anchor="l"+capa[1]); x+=d.textlength(c,font=fo)+ar
    else: d.text(xy,s,255,font=fo,anchor=capa)
    b=k.getbbox()
    if not b: return
    b=(max(0,b[0]-24),max(0,b[1]-24),min(W,b[2]+24),min(H,b[3]+24)); m=k.crop(b); im.paste((0,0,0),b,m.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*min(255,v*1.25)/max(v,1)*a))); im.paste(renk,b,m.point(lambda v:int(v*a)))
def kare(a):
    d,i=a; K=L[i]; t=i/FPS; y=K["yil"]; im=Image.open(f"{d}/{i:05d}.jpg").convert("RGB")
    g=K["gece"]; im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.16-.06*g)).enhance(1.30); im=ImageEnhance.Brightness(im).enhance(1.05); im.paste((6,9,16),(0,0),GOL)
    ust=pen(t,.5,4.6,.6); alt=yum((t-4.6)/.5)
    yaz(im,(W/2,250),"CHICAGO",f("BarlowCondensed-Bold.ttf",230),ust,"ms",ar=26); yaz(im,(W/2,330),"FROM 350 PEOPLE TO A CITY OF TOWERS",f("BarlowCondensed-SemiBold.ttf",46),ust,"ms",ar=5)
    ye="OCT 1871" if 1871.77<=y<=1871.85 else str(int(y)); fy=f("BarlowCondensed-Bold.ttf",176)
    yaz(im,(84,H-84),ye,fy,alt); x=84+fy.getlength("OCT 1871" if len(ye)>4 else "2026")+46
    for a_,b_,s1,s2 in OLAY:
        p=pen(t,a_,b_)
        if p>.01:
            im.paste((255,176,64),(int(x),H-206,int(x)+5,H-206+int(122*p))); yaz(im,(x+34,H-146+(1-p)*14),s1,f("BarlowCondensed-Bold.ttf",66),p,ar=1); yaz(im,(x+34,H-92+(1-p)*14),s2,f("Barlow-Medium.ttf",35),p)
    s=pen(t,50.6,61.2,.35); nf=alt*max(yum((50.5-t)/.35),yum((t-61.3)/.35))
    yaz(im,(W-84,92),"POPULATION" if y<2020 else "POPULATION, 2020 CENSUS",f("BarlowCondensed-SemiBold.ttf",34),nf,"rs",(225,230,238),4); yaz(im,(W-84,166),nufus(y),f("BarlowCondensed-Bold.ttf",82),nf,"rs")
    p=pen(t,36.8,41.1)
    if p>.01:
        q=izdus(K,(-87.6320,41.8795,55)); r=izdus(K,(-87.6320,41.8795,300)); d=ImageDraw.Draw(im); u=(q[0]+(r[0]-q[0])*p,q[1]+(r[1]-q[1])*p); d.line([q,u],(255,176,64),4); d.ellipse((q[0]-7,q[1]-7,q[0]+7,q[1]+7),(255,176,64)); yaz(im,(u[0],u[1]-16),"HOME INSURANCE BUILDING",f("BarlowCondensed-SemiBold.ttf",36),p,"ms",ar=2)
    m=min(K["sears"][0],108)*442.1/108; yaz(im,(W-84,92),"HEIGHT",f("BarlowCondensed-SemiBold.ttf",34),s,"rs",(225,230,238),4); yaz(im,(W-84,166),f"{m:.0f} m  /  {m*3.28084:,.0f} ft",f("BarlowCondensed-Bold.ttf",82),s,"rs")
    p=yum((t-71)/.6); yaz(im,(W-84,H-104),"Data: City of Chicago, © OpenStreetMap contributors",f("Barlow-Regular.ttf",25),p,"rs",(225,230,238)); yaz(im,(W-84,H-70),"Undated and vanished buildings are modelled",f("Barlow-Regular.ttf",25),p,"rs",(225,230,238))
    return im
def izdus(K,g):
    P=np.array([(g[0]+87.63)*111320*math.cos(math.radians(41.882)),(g[1]-41.882)*111050,g[2]]); k=np.array(K["kam"]); z=np.array(K["hedef"])-k; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1]); x/=np.linalg.norm(x); y=np.cross(x,z); v=P-k; o=K["mm"]/36*W/(v@z); return (W/2+(v@x)*o,H/2-(v@y)*o)
def bayt(a): return kare(a).tobytes()
if __name__=="__main__":
    D=sys.argv[1]
    if sys.argv[2]=="--ornek":
        ns=[int(v) for v in sys.argv[3].split(",")]; K=Image.new("RGB",(1920,540*-(-len(ns)//2)))
        for j,n in enumerate(ns): K.paste(kare((D,n)).resize((960,540),Image.LANCZOS),(j%2*960,j//2*540))
        K.save(sys.argv[4],quality=88); sys.exit()
    ses=["-i",sys.argv[3],"-c:a","aac","-b:a","192k","-shortest"] if len(sys.argv)>3 else []
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",*ses,"-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",sys.argv[2]],stdin=subprocess.PIPE)
    with Pool(4) as h:
        for b in h.imap(bayt,[(D,i) for i in range(len(L))],chunksize=2): p.stdin.write(b)
    p.stdin.close(); print("ffmpeg",p.wait())
