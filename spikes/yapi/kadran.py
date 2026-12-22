"""Basınç göstergesi kadranı (0-50 psi) → varlik/kadran.png"""
import math,os; K=os.path.dirname(os.path.abspath(__file__)); en=50
from PIL import Image as Im,ImageDraw as D_,ImageFont as F_
I=Im.new("RGB",(1024,1024),(232,222,198)); d=D_.Draw(I); f=F_.truetype(K+"/../../otomat/varliklar/fontlar/BarlowCondensed-SemiBold.ttf",92); f2=F_.truetype(K+"/../../otomat/varliklar/fontlar/Barlow-Medium.ttf",46); ac=lambda q:math.radians(225-270*q/en)
for q in range(0,en+1):
    a=ac(q); u=(430,350 if q%10==0 else 385 if q%5==0 else 402); d.line([(512+u[0]*math.cos(a),512-u[0]*math.sin(a)),(512+u[1]*math.cos(a),512-u[1]*math.sin(a))],fill=(28,22,18),width=9 if q%10==0 else 4)
    if q%10==0: d.text((512+285*math.cos(a),512-285*math.sin(a)),str(q),font=f,fill=(28,22,18),anchor="mm")
d.text((512,690),"POUNDS PER",font=f2,fill=(60,45,35),anchor="mm"); d.text((512,742),"SQUARE INCH",font=f2,fill=(60,45,35),anchor="mm"); y=K+"/varlik/kadran.png"; I.save(y)
