# kapak: aynı kameradan yıllar, eğik bölme. Çıktı: yayin/kapak_a.jpg (iki yıl), kapak_b.jpg (yangınlı üçlü)
import sys; sys.path.insert(0,"calisma/sehir")
import yazi2 as y,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1920,1080; F="otomat/varliklar/fontlar/BarlowCondensed-Bold.ttf"
def al(n,gun=True,par=1.1):
    im=Image.open(f"calisma/sehir/cikti/kapak/{n:05d}.jpg").convert("RGB")
    if gun: im=im.point([int(round(v)) for c in y.LUT for v in c])
    return ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.18)).enhance(1.4)).enhance(par)
def yaz(im,x,yy,s,b,renk=(255,255,255)):
    f=ImageFont.truetype(F,b); k=Image.new("L",(W,H)); ImageDraw.Draw(k).text((x,yy),s,255,font=f,anchor="ms",stroke_width=10)
    im.paste((0,0,0),(0,0),k.filter(ImageFilter.GaussianBlur(10))); im.paste((8,10,16),(0,0),k); ImageDraw.Draw(im).text((x,yy),s,renk,font=f,anchor="ms")
def bol(ims,xs):
    t=ims[0].copy()
    for im,x in zip(ims[1:],xs):
        m=Image.new("L",(W,H)); ImageDraw.Draw(m).polygon([(x+90,0),(W,0),(W,H),(x-90,H)],255); t.paste(im,(0,0),m)
    d=ImageDraw.Draw(t)
    for x in xs: d.line([(x+90,-5),(x-90,H+5)],(255,255,255),12)
    return t
a=bol([al(5),al(7)],[800]); yaz(a,400,330,"1834",330,(255,196,92)); yaz(a,1400,330,"2026",330); a.resize((1280,720),Image.LANCZOS).save("calisma/sehir/yayin/kapak_a.jpg",quality=93)
kay=lambda im,dx:im.transform((W,H),Image.AFFINE,(1,0,-dx,0,1,0),Image.BICUBIC)
f=al(6,False,1.25); s=al(7); p=al(5)
b=bol([kay(p,-560).crop((0,0,W,H)),kay(f,-480),s.crop((0,0,W,H))],[620,1210]); yaz(b,320,250,"1834",230,(255,196,92)); yaz(b,930,250,"1871",230,(255,120,60)); yaz(b,1590,250,"2026",230); b.resize((1280,720),Image.LANCZOS).save("calisma/sehir/yayin/kapak_b.jpg",quality=93)
k=Image.new("RGB",(1280,900)); k.paste(a.resize((1280,720)).resize((640,360)),(0,0)); k.paste(b.resize((640,360)),(640,0)); k.paste(a.resize((800,450)),(0,380)); k.paste(a.resize((168,94)),(850,400)); k.paste(b.resize((168,94)),(1040,400)); k.save(sys.argv[1])
