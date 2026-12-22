s=open("calisma/sehir/sahne.py",encoding="utf-8").read()
def d(a,b):
    global s
    assert a in s,a[:90]; s=s.replace(a,b)
d('chicago/model")','chicago/model2")')
d('IA,IB=gorsel("maskA.png"),gorsel("maskB.png")','IA,IB,IC=gorsel("maskA.png"),gorsel("maskB.png"),gorsel("maskC.png")')
d('PE=[];Y=[];FT=[]','PE=[];Y=[];FT=[];GE=[];HA=[];DO=[]')
d('def gorsel(ad)','def degis(a,L): x=a.n("ShaderNodeValue"); x.outputs[0].default_value=0; L.append(x); return x.outputs[0]\ndef gorsel(ad)')
# zemin: ray, gece sokak ışığı, dolgu vurgusu
d('Bb,_,_=maske(a,IB)\ndec','Bb,_,_=maske(a,IB); Cc,_,_=maske(a,IC); gc=degis(a,GE); dv=degis(a,DO); hr=degis(a,HA)\ndec')
d('ak,yk=ates(a,Bb,ft,pos); iz=','z=a.mix(a.m("MULTIPLY",a.m("MULTIPLY",a.step(Cc[0],.12,.3),a.step(a.m("SUBTRACT",yy,yer),2.,6.)),a.step(yy,1851.,3.)),z,(.075,.058,.045))\nz=a.mix(a.m("MULTIPLY",hr,.75),z,(.035,.038,.045)); dm=a.m("MULTIPLY",dv,a.m("GREATER_THAN",Bb[1],.02)); z=a.mix(a.m("MULTIPLY",dm,.85),z,(.80,.33,.03))\nak,yk=ates(a,Bb,ft,pos); iz=')
d('a.b(p.inputs["Emission Color"],(1.,.16,.012,1.)); a.b(p.inputs["Emission Strength"],a.m("MULTIPLY",ak,3.2))','sk=a.m("MULTIPLY",a.m("MULTIPLY",a.m("MULTIPLY",gc,a.step(yy,1885.,20.)),a.m("MULTIPLY",Aa[1],sehir)),a.m("MULTIPLY_ADD",a.step(a.gur(pos,2.6,2),.5,.2),1.1,.12)); a.b(p.inputs["Emission Color"],a.mix(a.m("GREATER_THAN",sk,.001),(1.,.16,.012),(1.,.52,.18))); a.b(p.inputs["Emission Strength"],a.m("ADD",a.m("MULTIPLY",ak,3.2),a.m("MULTIPLY",sk,.55)))')
d('(.012,.055,.075),(.02,.085,.10)','(.010,.050,.062),(.018,.078,.085)')
# bina: palet, gece pencere, yıl haritası
d('R4=rampa([(.16,.23,.28),(.24,.31,.35),(.42,.43,.42),(.10,.16,.20),(.31,.36,.39)])','R4=rampa([(.20,.25,.27),(.46,.42,.35),(.50,.49,.46),(.12,.16,.18),(.33,.35,.34),(.40,.33,.26),(.24,.30,.29),(.58,.56,.52)])')
d('(.05,.085,.11))','(.055,.075,.085))')
d('ak,yk=ates(a,Bb,ft,pos); renk=a.mix(a.m("MULTIPLY",yk,a.m("LESS_THAN",yy,1872.6)),renk,(.012,.01,.009)); a.b(p.inputs["Base Color"],renk)','''ak,yk=ates(a,Bb,ft,pos); renk=a.mix(a.m("MULTIPLY",yk,a.m("LESS_THAN",yy,1872.6)),renk,(.012,.01,.009)); hr=degis(a,HA); gc=degis(a,GE); kyy=a.at("ky").outputs["Fac"]
yr=a.n("ShaderNodeValToRGB"); el=yr.color_ramp.elements; YR=[(1870,(.30,.012,.02)),(1895,(.62,.07,.02)),(1920,(.80,.30,.02)),(1945,(.62,.62,.10)),(1970,(.05,.50,.30)),(1995,(.02,.30,.66)),(2024,(.36,.12,.72))]
while len(el)>1: el.remove(el[-1])
el[0].position=0; el[0].color=(*YR[0][1],1)
for yy_,c_ in YR[1:]: k_=el.new((yy_-1870)/154); k_.color=(*c_,1)
a.b(yr.inputs[0],a.m("DIVIDE",a.m("SUBTRACT",kyy,1870.),154.)); renk=a.mix(hr,renk,a.mix(a.m("GREATER_THAN",kyy,1.),(.10,.10,.105),yr.outputs[0])); a.b(p.inputs["Base Color"],renk)
hc=a.n("ShaderNodeCombineXYZ"); a.b(hc.inputs[0],a.m("FLOOR",a.m("DIVIDE",u,a.m("SUBTRACT",2.9,a.m("MULTIPLY",mo,1.3))))); a.b(hc.inputs[1],a.m("FLOOR",a.m("DIVIDE",zm,a.m("ADD",3.7,a.m("MULTIPLY",mo,.2))))); a.b(hc.inputs[2],a.m("MULTIPLY",sd,97.)); wn=a.n("ShaderNodeTexWhiteNoise"); a.b(wn.inputs[0],hc.outputs[0]); wr=wn.outputs[0]; cdu=a.n("ShaderNodeCameraData"); uzk=a.step(a.m("MULTIPLY",cdu.outputs["View Distance"],1.),190.,300.)
pis=a.m("MULTIPLY",a.m("MULTIPLY",cam,gc),a.m("MULTIPLY",a.m("GREATER_THAN",wr,.70),a.step(yy,1880.,15.)))''')
d('a.b(p.inputs["Emission Color"],(1.,.17,.014,1.)); a.b(p.inputs["Emission Strength"],a.m("MULTIPLY",ak,5.)); pus(a,o,p.outputs[0]); MB=m','a.b(p.inputs["Emission Color"],a.mix(a.m("GREATER_THAN",pis,.001),(1.,.17,.014),a.mix(a.step(wr,.8,.02),(1.,.50,.17),(1.,.78,.50)))); a.b(p.inputs["Emission Strength"],a.m("ADD",a.m("MULTIPLY",ak,5.),a.m("MULTIPLY",pis,a.m("MULTIPLY",a.m("MAXIMUM",a.m("MULTIPLY_ADD",wr,1.7,-.62),.16),a.m("MULTIPLY_ADD",a.m("FRACT",a.m("MULTIPLY",sd,37.)),1.0,.12))))); pus(a,o,p.outputs[0]); MB=m')
d('dict(kl=D["kl"][fm],sd=D["sd"][fm])','dict(kl=D["kl"][fm],sd=D["sd"][fm],ky=D["ky"][fm])')
# renkli ek yapılar + tekneler + tren
d('# --- ağaçlar: tek ağda','''EK=np.load(KOK+"ek.npz"); EV=EK["v"]; ne=len(EV)
m,a,o,p,yy,ft=malz("ek"); r_=a.at("renk"); a.b(p.inputs["Base Color"],a.mix(a.m("MULTIPLY",degis(a,HA),.8),r_.outputs["Color"],(.09,.09,.095))); p.inputs["Roughness"].default_value=.7; pus(a,o,p.outputs[0]); ME=m
def kutular(ad,v,renk): 
    n=len(v); f=(KF[None]+np.arange(n)[:,None,None]*8).astype("i4").ravel(); ob=kur(ad,(v.reshape(-1,3)*S).astype("f4"),f,np.full(n*6,4),{},None,ME); q=ob.data.attributes.new("renk","FLOAT_COLOR","FACE"); q.data.foreach_set("color",np.repeat(np.c_[renk,np.ones(n)],6,0).astype("f4").ravel()); return ob
ekO=kutular("ek",EV,EK["renk"])
def tekne(tip):
    v=[];r=[]
    def k(w,d_,z0,z1,c,x=0,y=0,t=1.,tx=None): 
        b=np.array([[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]]); b0=b*(w,d_)*(1,1)+(x,y); b1=b*((w if tx is None else tx),d_*t)+(x,y); v.append(np.r_[np.c_[b0,np.full(4,z0)],np.c_[b1,np.full(4,z1)]]); r.append(c)
    BZ=(.82,.80,.72); KA=(.13,.075,.04)
    if tip==0: # uskuna
        k(30,6,0,3,KA,tx=36,t=1.15)
        for x in (-9,2,12): k(.6,.6,3,30,(.2,.13,.07),x)
        for x,g,h_ in ((-12,10,22),(-2,10,24),(8.5,9,22)): v.append(np.array([[x-g/2,-.15,5],[x+g/2,-.15,5],[x+g/2,.15,5],[x-g/2,.15,5],[x+g/2-3.4,-.15,5+h_],[x+g/2,-.15,3+h_],[x+g/2,.15,3+h_],[x+g/2-3.4,.15,5+h_]],float)); r.append(BZ)
        v.append(np.array([[14,-.12,5],[24,-.12,4],[24,.12,4],[14,.12,5],[12.6,-.12,24],[13,-.12,24],[13,.12,24],[12.6,.12,24]],float)); r.append(BZ)
    elif tip==1: # buharlı
        k(58,11,0,4.5,(.06,.06,.065),tx=62,t=1.05); k(46,9.5,4.5,8,(.78,.75,.68)); k(34,8,8,11,(.78,.75,.68)); k(4,4,11,20,(.50,.08,.04),-2); k(4.2,4.2,18.5,20,(.05,.05,.05),-2); k(.5,.5,4,22,(.3,.2,.1),20)
    elif tip==2: # yelkenli
        k(11,3,0,1.6,(.85,.85,.85),tx=13); v.append(np.array([[-4,-.1,2.5],[1,-.1,2.5],[1,.1,2.5],[-4,.1,2.5],[.6,-.1,17],[1,-.1,17],[1,.1,17],[.6,.1,17]],float)); r.append((.92,.92,.90))
    elif tip==3: # gezi teknesi
        k(30,8,0,2.6,(.85,.85,.86),tx=32); k(22,6.6,2.6,5,(.10,.14,.18)); k(24,7.4,5,5.6,(.85,.85,.86))
    elif tip==4: # kano
        k(6,1.1,0,.8,(.35,.2,.09),tx=7.5); k(.6,.6,.8,1.9,(.2,.12,.08),-1.2); k(.6,.6,.8,1.9,(.2,.12,.08),1.3)
    else: # L treni (4 vagon)
        for q in range(4): k(13.6,2.9,7.4,11,(.36,.13,.05) if tip==5 else (.62,.64,.66),(q-1.5)*14.4); k(12.6,3.0,8.8,10.1,(.05,.06,.07),(q-1.5)*14.4)
    return np.array(v),np.array(r)
BIC={t:tekne(t) for t in range(7)}; FILO=[]; rt=np.random.default_rng(31)
def ll(la,lo): return np.array([(lo+87.63)*111320*math.cos(math.radians(41.882)),(la-41.882)*111050])
NEH=np.array([ll(*q) for q in ((41.8884,-87.6080),(41.8886,-87.6150),(41.8885,-87.6205),(41.8888,-87.6243),(41.8878,-87.6278),(41.8871,-87.6320),(41.8871,-87.6365),(41.8866,-87.6383))])
DON=np.array([ll(*q) for q in ((41.8857,-87.6262),(41.8769,-87.6262),(41.8769,-87.6338),(41.8857,-87.6338),(41.8857,-87.6262))])
def yolda(P,u): 
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=u%1*L[-1]; i=min(np.searchsorted(L,q,"right")-1,len(P)-2); e=(P[i+1]-P[i])/(L[i+1]-L[i]); return P[i]+e*(q-L[i]),math.atan2(e[1],e[0]),L[-1]
def filo(tip,n,y0,y1,yol,olc=1.):
    ob0=None
    for q in range(n):
        if ob0 is None: v,r=BIC[tip]; ob0=kutular(f"t{tip}",v*olc,r); ob=ob0
        else: ob=bpy.data.objects.new(f"t{tip}",ob0.data); sc.collection.objects.link(ob)
        if yol=="gol":
            a_=rt.uniform(0,2*math.pi); hz=rt.uniform(5,9)*(1 if rt.random()<.5 else -1); ob["u"]=0.; FILO.append((ob,y0+rt.random()*3,y1+rt.random()*6,"gol",(rt.uniform(900,3600),rt.uniform(-3800,3600)),(rt.normal(0,.35)+(1.35 if rt.random()<.5 else -1.8),hz)))
        else: FILO.append((ob,y0+rt.random()*4*(yol!="don"),y1+rt.random()*4,yol,q/n+rt.random()*.05,None))
BIC_S=kutular('sabit',*BIC[1]); BIC_S.hide_render=True; filo(4,5,1700,1834,"neh",1.6); filo(0,4,1834,1888,"neh"); filo(0,26,1832,1894,"gol",1.25); filo(1,12,1852,1938,"gol",1.25); filo(1,3,1866,1946,"neh"); filo(2,44,1930,3000,"gol",1.35); filo(3,5,1962,3000,"neh",1.1); filo(5,8,1897.0,1948,"don",1.); filo(6,7,1950,3000,"don",1.)
_su=np.array(IA.pixels[:],"f4").reshape(8192,8192,-1)[::8,::8,0]>.5; _dl=np.array(IB.pixels[:],"f4").reshape(2048,2048,-1)[::2,::2,1]*240+1800
ob_=bpy.data.objects.new('eastland',BIC_S.data); sc.collection.objects.link(ob_); xy_=ll(41.88722,-87.6318); ob_.location=(xy_[0]*S,xy_[1]*S,.15); ob_.rotation_euler=(1.35,0,.02); ob_.scale=(1.35,1.35,1.35)
def suda(p,y): i,j=int(np.clip((p[1]+8000)*.064,0,1023)),int(np.clip((p[0]+8500)*.064,0,1023)); return bool(_su[i,j]) or _dl[i,j]>y
def yuzdur(y,t):
    ob_.hide_render=not 1914.7<=y<=1916.2; ob_.rotation_euler=(1.38*float(yum((y-1915.55)/.14)),0,.02)
    for ob,y0,y1,yol,u0,p in FILO:
        g=y0<=y<=y1; ob.hide_render=not g
        if not g: continue
        if yol=="gol": a_,hz=p; x_=u0[0]+math.cos(a_)*hz*t%1800; y_=((u0[1]+math.sin(a_)*hz*t+4000)%8000)-4000; x_=900+(u0[0]-900+math.cos(a_)*hz*t)%2700; pk=np.array([x_,y_]); r_=a_ if hz>0 else a_+math.pi
        else:
            P=NEH if yol=="neh" else DON; _,_,L_=yolda(P,0); pk,r_,_=yolda(P,u0+t*(3.2 if yol=="neh" else 13)/L_)
        if yol=='gol' and not all(suda(pk+np.array(o_),y) for o_ in ((0,0),(70,0),(-70,0),(0,70),(0,-70))): ob.hide_render=True; continue
        ob.location=(pk[0]*S,pk[1]*S,.02+(math.sin(t*1.3+y0*9)*.012 if yol!="don" else 0)); ob.rotation_euler=(0 if yol=="don" else math.sin(t*1.1+y1*7)*.03,0,r_)
# --- ağaçlar: tek ağda''')
d('a.b(p.inputs["Roughness"],a.m("SUBTRACT",rough','gc=degis(a,GE); gg=a.n("ShaderNodeNewGeometry"); vs=a.n("ShaderNodeVectorMath",operation="SCALE"); a.b(vs.inputs[0],gg.outputs["Position"]); vs.inputs["Scale"].default_value=2.443; vf=a.n("ShaderNodeVectorMath",operation="FLOOR"); a.b(vf.inputs[0],vs.outputs[0]); wn=a.n("ShaderNodeTexWhiteNoise"); a.b(wn.inputs[0],vf.outputs[0]); a.b(p.inputs["Emission Color"],(1.,.66,.34,1.)); a.b(p.inputs["Emission Strength"],a.m("MULTIPLY",a.m("MULTIPLY",gc,cm),a.m("MULTIPLY",a.m("GREATER_THAN",wn.outputs[0],.68),.55))); a.b(p.inputs["Roughness"],a.m("SUBTRACT",rough')
d('es=lambda x:np.clip(x,0,1)','EH=EV[:,:,2]; EKH=EH.min(1)>3; eson=[None]\nes=lambda x:np.clip(x,0,1)')
d('    kt,ct,an=K["sears"]','''    if eson[0]!=y:
        eson[0]=y; s_=np.where(EKH,(y>=EK["y0"]+.35)*1.,yum((y-EK["y0"])/.9))*yum((EK["y1"]+.7-y)/.7); al_=s_<=.004; z_=np.where(al_[:,None],-30,EH*s_[:,None]); ve=EV.copy(); ve[:,:,2]=z_; ekO.data.vertices.foreach_set("co",(ve*S).astype("f4").ravel()); ekO.data.update()
    yuzdur(y,K.get("t",K["no"]/24))
    for n in GE: n.outputs[0].default_value=K.get("isik",0)
    for n in HA: n.outputs[0].default_value=K.get("harita",0)
    for n in DO: n.outputs[0].default_value=K.get("dolgu",0)
    kt,ct,an=K["sears"]''')
# gök/ışık daha nötr
d('(.52,.66,.84),(.10,.25,.60)','(.60,.68,.78),(.14,.27,.56)'); d('kar((.52,.66,.84,1),(.16,.20,.34,1))','kar((.60,.68,.78,1),(.16,.20,.34,1))'); d('color=(1,.86,.68)','color=(1,.88,.72)'); d('kar((1,.86,.68)','kar(K.get("gr",(1,.88,.72))')
d('outputs["View Distance"],1500.)','outputs["View Distance"],1900.)'); d("for e in PE: e.inputs[0]","ik=K.get('isik',0)\n    for e in PE: e.inputs[0]"); d("e.inputs[1].default_value=.70-.60*ge","e.inputs[1].default_value=.70-(.60-(-.012)*ik)*ge; e.inputs[0].default_value=tuple(q*(1-ik)+w_*ik for q,w_ in zip(e.inputs[0].default_value,(.60,.68,.78,1))) if ik else e.inputs[0].default_value"); d('bg.inputs[1].default_value=.70-.662*ge','bg.inputs[1].default_value=.70-(.662-.05*ik)*ge; sl.specular_factor=1-ge')
d('sl.energy=6.2-5.0*ge','sl.energy=6.6-(6.35 if K.get("isik",0)>0 else 5.4)*ge')
d('a.step(n,.46,.2)); return ak,','a.step(n,.46,.2)); ko=a.m("MULTIPLY",a.m("MULTIPLY",a.step(d,.03,.03),a.m("SUBTRACT",1.,a.step(d,.05,.24))),a.m("MULTIPLY",yb,a.step(a.gur(pos,1.9,3),.55,.12))); ak=a.m("ADD",ak,a.m("MULTIPLY",ko,.16)); return ak,')
d('a.m("MULTIPLY",pis,','a.m("MULTIPLY",a.m("ADD",a.m("MULTIPLY",pis,a.m("SUBTRACT",1.,uzk)),a.m("MULTIPLY",a.m("MULTIPLY",uzk,.42),a.m("MULTIPLY",gc,cam))),')
d('a.mix(a.m("GREATER_THAN",pis,.001),','a.mix(a.m("GREATER_THAN",gc,.001),')
d('**1.1*.42','**1.1*.27')
d('    y,ft=K["yil"],K["ates"]','    if os.path.exists(CIK+"/%05d.jpg"%K["no"]): continue\n    y,ft=K["yil"],K["ates"]')
# d8: yangın maskesi keskin örnekleme (kenarda sahte alev çizgisi), yıkıntı tek tek kalkar, L çember boyunca döşenir, Marina City karelerinde su parlaması kapalı
d('def maske(a,im):','def maske(a,im,ip="Linear"):')
d('extension="EXTEND",interpolation="Linear")','extension="EXTEND",interpolation=ip)')
d('ak,yk=ates(a,Bb,ft,pos); iz=','BbY,_,_=maske(a,IB,"Closest"); ak,yk=ates(a,BbY,ft,pos); iz=')
d('ak,yk=ates(a,Bb,ft,pos); renk=','BbY,_,_=maske(a,IB,"Closest"); ak,yk=ates(a,BbY,ft,pos); renk=')
d('*(1-yum((y-1871.85)/.6)),d)','*(y<YIK),d)')
d('YAN[D1!=np.clip(D1,1871.5,1872)]=0','YAN[D1!=np.clip(D1,1871.5,1872)]=0; YIK=1871.86+.68*np.mod(np.abs(np.sin(D0.astype("f8")*7919.7+D1.astype("f8")*31.3))*43758.5453,1)')
d('EK=np.load(KOK+"ek.npz"); EV=EK["v"]','EK=dict(np.load(KOK+"ek.npz")); EV=EK["v"]; _m=(EK["y0"]>1896)&(EK["y0"]<1897); _c=EV[:,:,:2].mean(1); EK["y0"]=EK["y0"]+np.where(_m,.95*np.mod(np.arctan2(_c[:,1]+22,_c[:,0]-8)/6.28318-.62,1),0).astype("f4")')
d('sl.specular_factor=1-ge','sl.specular_factor=(1-ge)*K.get("par",1)')
# d11: yapım yılı haritasında elle modellenmiş kuleler de kendi yılının renginde
d('def sm(ad,renkler,rough,metal,emi=None):','yrenk=lambda y:tuple(float(np.interp(y,[q[0] for q in YR],[q[1][i] for q in YR])) for i in range(3))\ndef sm(ad,renkler,rough,metal,emi=None):')
d('    a.b(p.inputs["Base Color"],r); p.inputs["Metallic"].default_value=metal; cm=','    a.b(p.inputs["Base Color"],a.mix(a.m("MULTIPLY",degis(a,HA),a.m("LESS_THAN",k,5.5)),r,yrenk(1973))); p.inputs["Metallic"].default_value=metal; cm=')
d('a.mix(a.m("MULTIPLY",degis(a,HA),.8),r_.outputs["Color"],(.09,.09,.095))','a.mix(a.m("MULTIPLY",degis(a,HA),a.m("ADD",.8,a.m("MULTIPLY",a.at("hv").outputs["Fac"],.2))),r_.outputs["Color"],a.mix(a.at("hv").outputs["Fac"],(.09,.09,.095),a.at("hr").outputs["Color"]))')
d('ekO=kutular("ek",EV,EK["renk"])','ekO=kutular("ek",EV,EK["renk"]); _y=np.floor(EK["y0"]); _y=np.where((_y>=1965)&(_y<=1969),1969,_y); _z=EV[:,:,2].max(1); _hv=np.isin(_y,[u for u in np.unique(_y) if _z[_y==u].max()>40]).astype("f4"); _hr=np.array([[*yrenk(max(q,1870)),1.] for q in _y],"f4")\nq=ekO.data.attributes.new("hv","FLOAT","FACE"); q.data.foreach_set("value",np.repeat(_hv,6)); q=ekO.data.attributes.new("hr","FLOAT_COLOR","FACE"); q.data.foreach_set("color",np.repeat(_hr,6,0).ravel())')
open("calisma/sehir/sahne2.py","w",encoding="utf-8").write(s)
