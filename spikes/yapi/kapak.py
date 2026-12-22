# kapak seçenekleri → yayin/kapak_{a,b}.jpg (1280x720) + küçük boy denetimi cikti/kapak.jpg
import numpy as np; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
K=Path(__file__).parent; F=lambda b:ImageFont.truetype(str(K/"../../otomat/varliklar/fontlar/BarlowCondensed-Bold.ttf"),b)
def yap(ad,src,kirp,yazi,ok=None,par=1.45,doy=1.3):
    im=Image.open(K/src).convert("RGB").crop(kirp).resize((1280,720),3); im=ImageEnhance.Color(im).enhance(doy); x=np.asarray(im,np.float32)/255; x=1-(1-x)**par; x=np.clip((x-.5)*1.08+.5,0,1); im=Image.fromarray((x*255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(3,70,2)).convert("RGBA")
    h=Image.new("L",im.size,0); d=ImageDraw.Draw(h); [d.text(p,t,font=F(b),fill=255,anchor=a,stroke_width=16,stroke_fill=255) for t,p,b,r,a in yazi]; h=h.filter(ImageFilter.GaussianBlur(16)); z=Image.new("RGBA",im.size,(4,6,10,0)); z.putalpha(h.point(lambda v:int(v*.8))); im.alpha_composite(z); d=ImageDraw.Draw(im)
    if ok:
        (x0,y0),(x1,y1)=ok; v=np.array([x1-x0,y1-y0],float); v/=np.hypot(*v); n=np.array([-v[1],v[0]]); u=np.array([x1,y1],float); t=u-v*46
        for w,r in((26,(10,12,16)),(14,(255,214,60))): e=(w-14)/2; d.line([(x0,y0),tuple(t)],fill=r,width=w); d.polygon([tuple(u+v*e*1.6),tuple(t+n*(34+e*1.4)-v*e),tuple(t-n*(34+e*1.4)-v*e)],fill=r)
    for t,p,b,r,a in yazi: d.text(p,t,font=F(b),fill=r,anchor=a,stroke_width=5,stroke_fill=(8,10,14))
    im.convert("RGB").save(K/f"yayin/kapak_{ad}.jpg",quality=93); return im.convert("RGB")
B=(255,255,255); S=(255,214,60)
L=[yap("a","cikti/film/saft3/0130.jpg",(160,30,1840,975),[("WHY NO FLOOD?",(640,150),190,B,"mb")],((1130,640),(905,560))),
 yap("b","cikti/on2/kapak_0021.jpg",(150,330,1450,1061),[("NO FLOOR",(640,190),210,S,"mb")],((640,700),(640,590)))]
s=Image.new("RGB",(1920,760),(24,24,24))
for i,m in enumerate(L): s.paste(m.resize((640,360),3),(i*640,0)); s.paste(m.resize((168,94),3),(i*640+230,400))
s.save(K/"cikti/kapak.jpg")
