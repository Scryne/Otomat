# Blender içinde: sahneyi kurar, istenen kareleri çizer. 1 birim = 10 m
import bpy,sys,json,math,time,os,numpy as np
from mathutils import Vector
ar=sys.argv[sys.argv.index("--")+1:]; CIK=os.path.abspath(ar[0]).replace("\\","/"); KARE=json.load(open(ar[1])); GEN=int(ar[2]); ORN=int(ar[3])
KOK=os.path.abspath("calisma/sehir/chicago/model2")+os.sep; S=.1; T0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def ag(o,**k):
    for a,v in k.items():
        try: setattr(o,a,v)
        except Exception as e: print("ATLANDI",a,e)
sc.render.engine="BLENDER_EEVEE"; ag(sc.render,resolution_x=GEN,resolution_y=GEN*9//16,resolution_percentage=100,use_motion_blur=False,film_transparent=False)
ag(sc.render.image_settings,file_format="JPEG",quality=95)
ag(sc.eevee,taa_render_samples=ORN,use_shadows=True,shadow_ray_count=1,shadow_step_count=6,use_raytracing=False,use_fast_gi=True,fast_gi_distance=12,shadow_pool_size="1024")
ag(sc.view_settings,view_transform="AgX",exposure=.42); ag(sc.view_settings,look="AgX - Medium High Contrast")
class A:  # kısa düğüm yazımı
    def __init__(s,nt): s.t=nt
    def n(s,ty,**k):
        x=s.t.nodes.new(ty)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def b(s,sok,v):
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,sok)
        elif v is not None: sok.default_value=v
    def m(s,op,a,b=None,c=None,cl=False):
        x=s.n("ShaderNodeMath",operation=op,use_clamp=cl)
        for i,v in enumerate((a,b,c)):
            if v is not None: s.b(x.inputs[i],v)
        return x.outputs[0]
    def mix(s,f,a,b,bl="MIX"):
        x=s.n("ShaderNodeMix",data_type="RGBA",blend_type=bl); s.b(x.inputs[0],f); r=[i for i in x.inputs if i.type=="RGBA"]
        for q,v in zip(r,(a,b)): s.b(q,(*v,1) if isinstance(v,tuple) and len(v)==3 else v)
        return [o for o in x.outputs if o.type=="RGBA"][0]
    def at(s,ad): return s.n("ShaderNodeAttribute",attribute_name=ad)
    def step(s,a,b,w): # b civarında a için yumuşak geçiş
        x=s.n("ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); s.b(x.inputs[0],a); s.b(x.inputs[1],b if not isinstance(b,(int,float)) else float(b)); s.b(x.inputs[2],s.m("ADD",b,w)); return x.outputs[0]
    def gur(s,v,sc,d=3): x=s.n("ShaderNodeTexNoise"); s.b(x.inputs["Vector"],v); x.inputs["Scale"].default_value=sc; x.inputs["Detail"].default_value=d; return x.outputs[0]
PE=[];Y=[];FT=[];GE=[];HA=[];DO=[]  # yıl ve yangın düğümleri (kare başına güncellenir)
def malz(ad):
    m=bpy.data.materials.new(ad); m.use_nodes=True; m.node_tree.nodes.clear(); a=A(m.node_tree); o=a.n("ShaderNodeOutputMaterial"); p=a.n("ShaderNodeBsdfPrincipled")
    y=a.n("ShaderNodeValue");Y.append(y); f=a.n("ShaderNodeValue");FT.append(f); return m,a,o,p,y.outputs[0],f.outputs[0]
def degis(a,L): x=a.n("ShaderNodeValue"); x.outputs[0].default_value=0; L.append(x); return x.outputs[0]
def gorsel(ad): i=bpy.data.images.load(KOK+ad); i.colorspace_settings.name="Non-Color"; return i
IA,IB,IC=gorsel("maskA.png"),gorsel("maskB.png"),gorsel("maskC.png")
def maske(a,im,ip="Linear"):
    g=a.n("ShaderNodeNewGeometry"); x=a.n("ShaderNodeSeparateXYZ"); a.b(x.inputs[0],g.outputs["Position"]); c=a.n("ShaderNodeCombineXYZ")
    a.b(c.inputs[0],a.m("DIVIDE",a.m("ADD",x.outputs[0],850.),1600.)); a.b(c.inputs[1],a.m("DIVIDE",a.m("ADD",x.outputs[1],800.),1600.))
    t=a.n("ShaderNodeTexImage",image=im,extension="EXTEND",interpolation=ip); a.b(t.inputs[0],c.outputs[0]); s=a.n("ShaderNodeSeparateColor"); a.b(s.inputs[0],t.outputs[0]); return s.outputs,g.outputs["Position"],x.outputs
def ates(a,B,ft,pos): # yangın cephesi ışıması ve yanık
    yb=a.m("GREATER_THAN",B[2],.012); d=a.m("SUBTRACT",ft,B[2]); on=a.m("MULTIPLY",a.step(d,0.,.006),a.m("SUBTRACT",1.,a.step(d,.012,.05)))
    n=a.gur(pos,.55,4); ak=a.m("MULTIPLY",a.m("MULTIPLY",on,yb),a.step(n,.46,.2)); ko=a.m("MULTIPLY",a.m("MULTIPLY",a.step(d,.03,.03),a.m("SUBTRACT",1.,a.step(d,.05,.24))),a.m("MULTIPLY",yb,a.step(a.gur(pos,1.9,3),.55,.12))); ak=a.m("ADD",ak,a.m("MULTIPLY",ko,.16)); return ak,a.m("MULTIPLY",a.step(d,.01,.05),yb)
def pus(a,o,sh): # uzaklık pusu
    c=a.n("ShaderNodeCameraData"); e=a.n("ShaderNodeEmission"); e.inputs[0].default_value=(.50,.66,.86,1); PE.append(e); m=a.n("ShaderNodeMixShader")
    f=a.m("SUBTRACT",1.,a.m("EXPONENT",a.m("MULTIPLY",a.m("POWER",a.m("DIVIDE",c.outputs["View Distance"],1900.),1.7),-1.))); a.b(m.inputs[0],a.m("MULTIPLY",f,.985)); a.b(m.inputs[1],sh); a.b(m.inputs[2],e.outputs[0]); a.b(o.inputs[0],m.outputs[0])
# --- zemin + su
m,a,o,p,yy,ft=malz("zemin"); Aa,pos,_=maske(a,IA); Bb,_,_=maske(a,IB); Cc,_,_=maske(a,IC); gc=degis(a,GE); dv=degis(a,DO); hr=degis(a,HA)
dec=lambda s:a.m("ADD",a.m("MULTIPLY",s,240.),1800.)
yer,dol=dec(Bb[0]),dec(Bb[1]); sehir=a.step(a.m("SUBTRACT",yy,yer),0.,7.); eski=a.m("MULTIPLY",a.step(a.m("SUBTRACT",dol,yy),0.,1.5),a.m("GREATER_THAN",Bb[1],.02))
suM=a.m("MAXIMUM",a.step(Aa[0],.35,.3),eski)
n1,n2=a.gur(pos,.05,6),a.gur(pos,.9,5)
cay=a.mix(a.step(n1,.35,.3),(.075,.105,.030),(.17,.155,.055)); cay=a.mix(a.m("MULTIPLY",n2,.55),cay,(.045,.065,.02)); 
kent=a.mix(n2,(.115,.105,.09),(.18,.17,.15)); eskiK=a.mix(n2,(.16,.125,.08),(.22,.18,.12)); mod=a.step(yy,1885.,50.); kent=a.mix(mod,eskiK,kent)
yolr=a.mix(mod,(.29,.235,.165),(.055,.057,.062)); z=a.mix(sehir,cay,kent); z=a.mix(a.m("MULTIPLY",Aa[1],sehir),z,yolr)
prk=a.m("MULTIPLY",a.m("MULTIPLY",Aa[2],a.m("SUBTRACT",1.,Aa[1])),a.step(yy,1868.,25.)); z=a.mix(prk,z,a.mix(n2,(.035,.075,.018),(.085,.14,.04)))
z=a.mix(a.m("MULTIPLY",a.m("MULTIPLY",a.step(Cc[0],.12,.3),a.step(a.m("SUBTRACT",yy,yer),2.,6.)),a.step(yy,1851.,3.)),z,(.075,.058,.045))
z=a.mix(a.m("MULTIPLY",hr,.75),z,(.035,.038,.045)); dm=a.m("MULTIPLY",dv,a.m("GREATER_THAN",Bb[1],.02)); z=a.mix(a.m("MULTIPLY",dm,.85),z,(.80,.33,.03))
BbY,_,_=maske(a,IB,"Closest"); ak,yk=ates(a,BbY,ft,pos); iz=a.m("MULTIPLY",yk,a.m("SUBTRACT",1.,a.step(yy,1872.5,5.))); z=a.mix(a.m("MULTIPLY",iz,.88),z,(.018,.015,.013))
a.b(p.inputs["Base Color"],z); p.inputs["Roughness"].default_value=.95; sk=a.m("MULTIPLY",a.m("MULTIPLY",a.m("MULTIPLY",gc,a.step(yy,1885.,20.)),a.m("MULTIPLY",Aa[1],sehir)),a.m("MULTIPLY_ADD",a.step(a.gur(pos,2.6,2),.5,.2),1.1,.12)); a.b(p.inputs["Emission Color"],a.mix(a.m("GREATER_THAN",sk,.001),(1.,.16,.012),(1.,.52,.18))); a.b(p.inputs["Emission Strength"],a.m("ADD",a.m("MULTIPLY",ak,3.2),a.m("MULTIPLY",sk,.55)))
w=a.n("ShaderNodeBsdfPrincipled"); a.b(w.inputs["Base Color"],a.mix(n1,(.010,.050,.062),(.018,.078,.085))); w.inputs["Roughness"].default_value=.16; bu=a.n("ShaderNodeBump"); bu.inputs["Strength"].default_value=.10; bu.inputs["Distance"].default_value=.4
wv=a.gur(pos,.7,5); a.b(bu.inputs["Height"],wv); a.b(w.inputs["Normal"],bu.outputs[0]); mx=a.n("ShaderNodeMixShader"); a.b(mx.inputs[0],suM); a.b(mx.inputs[1],p.outputs[0]); a.b(mx.inputs[2],w.outputs[0]); pus(a,o,mx.outputs[0])
bpy.ops.mesh.primitive_plane_add(size=12000); zem=bpy.context.object; zem.data.materials.append(m)
# --- binalar
D=np.load(KOK+"bina.npz"); nv=len(D["v"])
def kur(ad,co,loops,fl,att,uvx,mat):
    me=bpy.data.meshes.new(ad); me.vertices.add(len(co)); me.vertices.foreach_set("co",co.ravel()); me.loops.add(len(loops)); me.loops.foreach_set("vertex_index",loops); me.polygons.add(len(fl))
    me.polygons.foreach_set("loop_start",np.r_[0,np.cumsum(fl)[:-1]].astype("i4"))
    for k,v in att.items(): me.attributes.new(k,"FLOAT","FACE").data.foreach_set("value",v)
    if uvx is not None: me.attributes.new("duv","FLOAT","CORNER").data.foreach_set("value",uvx)
    me.update(calc_edges=True); me.polygons.foreach_set("use_smooth",np.zeros(len(fl),bool)); ob=bpy.data.objects.new(ad,me); sc.collection.objects.link(ob); me.materials.append(mat); return ob
m,a,o,p,yy,ft=malz("bina"); Bb,pos,X=maske(a,IB); g=a.n("ShaderNodeNewGeometry"); nn=a.n("ShaderNodeSeparateXYZ"); a.b(nn.inputs[0],g.outputs["Normal"]); cati=a.m("GREATER_THAN",nn.outputs[2],.5)
kl,sd,u=a.at("kl").outputs["Fac"],a.at("sd").outputs["Fac"],a.at("duv").outputs["Fac"]; zm=a.m("MULTIPLY",X[2],10.)
def rampa(r):
    c=a.n("ShaderNodeValToRGB"); c.color_ramp.interpolation="CONSTANT"; e=c.color_ramp.elements
    while len(e)>1: e.remove(e[-1])
    e[0].position=0; e[0].color=(*r[0],1)
    for i,q in enumerate(r[1:],1): k=e.new(i/len(r)); k.color=(*q,1)
    a.b(c.inputs[0],sd); return c.outputs[0]
R0=rampa([(.34,.25,.16),(.42,.36,.27),(.24,.17,.11),(.5,.46,.38),(.3,.27,.23)]); R1=rampa([(.25,.095,.06),(.31,.14,.085),(.19,.085,.06),(.36,.25,.17),(.28,.17,.12),(.42,.35,.27)])
R2=rampa([(.45,.40,.32),(.36,.31,.25),(.52,.48,.41),(.30,.22,.17),(.41,.38,.34)]); R3=rampa([(.10,.10,.105),(.33,.31,.28),(.055,.055,.06),(.42,.41,.38),(.2,.17,.14)]); R4=rampa([(.20,.25,.27),(.46,.42,.35),(.50,.49,.46),(.12,.16,.18),(.33,.35,.34),(.40,.33,.26),(.24,.30,.29),(.58,.56,.52)])
esk=lambda e:a.m("GREATER_THAN",kl,e); duv=a.mix(esk(.5),R0,R1); duv=a.mix(esk(1.5),duv,R2); duv=a.mix(esk(2.5),duv,R3); duv=a.mix(esk(3.5),duv,R4)
mo=esk(2.5); fr=lambda v,l:a.m("FRACT",a.m("DIVIDE",v,l)); ara=lambda v,l,h:a.m("MULTIPLY",a.m("GREATER_THAN",v,l),a.m("LESS_THAN",v,h))
c1=a.m("MULTIPLY",ara(fr(u,2.9),.28,.72),ara(fr(zm,3.7),.24,.76)); c2=a.m("MULTIPLY",ara(fr(u,1.6),.10,.92),ara(fr(zm,3.9),.20,.97)); cam=a.m("ADD",a.m("MULTIPLY",c1,a.m("SUBTRACT",1.,mo)),a.m("MULTIPLY",c2,mo)); cam=a.m("MULTIPLY",cam,a.m("SUBTRACT",1.,cati))
renk=a.mix(cam,duv,a.mix(mo,(.035,.04,.045),(.055,.075,.085))); ct=a.mix(a.gur(pos,.8,2),a.mix(sd,(.12,.115,.11),(.33,.31,.29)),(.17,.16,.15)); ct=a.mix(a.m("MULTIPLY",a.m("SUBTRACT",1.,esk(.5)),.7),ct,R0); renk=a.mix(cati,renk,ct)
dip=a.n("ShaderNodeMapRange"); a.b(dip.inputs[0],zm); dip.inputs[2].default_value=26; dip.inputs[3].default_value=.55; renk=a.mix(1.,renk,a.mix(dip.outputs[0],(0.,0.,0.),(1.,1.,1.)),"MULTIPLY")
BbY,_,_=maske(a,IB,"Closest"); ak,yk=ates(a,BbY,ft,pos); renk=a.mix(a.m("MULTIPLY",yk,a.m("LESS_THAN",yy,1872.6)),renk,(.012,.01,.009)); hr=degis(a,HA); gc=degis(a,GE); kyy=a.at("ky").outputs["Fac"]
yr=a.n("ShaderNodeValToRGB"); el=yr.color_ramp.elements; YR=[(1870,(.30,.012,.02)),(1895,(.62,.07,.02)),(1920,(.80,.30,.02)),(1945,(.62,.62,.10)),(1970,(.05,.50,.30)),(1995,(.02,.30,.66)),(2024,(.36,.12,.72))]
while len(el)>1: el.remove(el[-1])
el[0].position=0; el[0].color=(*YR[0][1],1)
for yy_,c_ in YR[1:]: k_=el.new((yy_-1870)/154); k_.color=(*c_,1)
a.b(yr.inputs[0],a.m("DIVIDE",a.m("SUBTRACT",kyy,1870.),154.)); renk=a.mix(hr,renk,a.mix(a.m("GREATER_THAN",kyy,1.),(.10,.10,.105),yr.outputs[0])); a.b(p.inputs["Base Color"],renk)
hc=a.n("ShaderNodeCombineXYZ"); a.b(hc.inputs[0],a.m("FLOOR",a.m("DIVIDE",u,a.m("SUBTRACT",2.9,a.m("MULTIPLY",mo,1.3))))); a.b(hc.inputs[1],a.m("FLOOR",a.m("DIVIDE",zm,a.m("ADD",3.7,a.m("MULTIPLY",mo,.2))))); a.b(hc.inputs[2],a.m("MULTIPLY",sd,97.)); wn=a.n("ShaderNodeTexWhiteNoise"); a.b(wn.inputs[0],hc.outputs[0]); wr=wn.outputs[0]; cdu=a.n("ShaderNodeCameraData"); uzk=a.step(a.m("MULTIPLY",cdu.outputs["View Distance"],1.),190.,300.)
pis=a.m("MULTIPLY",a.m("MULTIPLY",cam,gc),a.m("MULTIPLY",a.m("GREATER_THAN",wr,.70),a.step(yy,1880.,15.)))
a.b(p.inputs["Roughness"],a.m("SUBTRACT",.88,a.m("MULTIPLY",cam,.66))); a.b(p.inputs["Metallic"],a.m("MULTIPLY",a.m("MULTIPLY",cam,mo),.55)); a.b(p.inputs["Emission Color"],a.mix(a.m("GREATER_THAN",gc,.001),(1.,.17,.014),a.mix(a.step(wr,.8,.02),(1.,.50,.17),(1.,.78,.50)))); a.b(p.inputs["Emission Strength"],a.m("ADD",a.m("MULTIPLY",ak,5.),a.m("MULTIPLY",a.m("ADD",a.m("MULTIPLY",pis,a.m("SUBTRACT",1.,uzk)),a.m("MULTIPLY",a.m("MULTIPLY",uzk,.42),a.m("MULTIPLY",gc,cam))),a.m("MULTIPLY",a.m("MAXIMUM",a.m("MULTIPLY_ADD",wr,1.7,-.62),.16),a.m("MULTIPLY_ADD",a.m("FRACT",a.m("MULTIPLY",sd,37.)),1.0,.12))))); pus(a,o,p.outputs[0]); MB=m
co=np.zeros((nv,3),"f4"); co[:,:2]=D["v"]*S; D={k:D[k] for k in D.files}; _o=D["y1"]>2900
_k=np.where(_o,np.searchsorted(np.quantile(D["y0"][_o],np.linspace(0,1,19)[1:-1]),D["y0"]),30+np.searchsorted(np.quantile(D["y1"][~_o],np.linspace(0,1,13)[1:-1]),D["y1"]))
_fb=np.r_[0,np.cumsum(D["fl"])[:-1]]; _fk=_k[D["loops"][_fb]]; _lk=np.repeat(_fk,D["fl"]); PARCA=[]
for c_ in np.unique(_k):
    vm=np.flatnonzero(_k==c_); ye=np.full(nv,-1,"i4"); ye[vm]=np.arange(len(vm)); fm=_fk==c_; lm=_lk==c_
    ob=kur(f"bina{c_}",co[vm],ye[D["loops"][lm]],D["fl"][fm],dict(kl=D["kl"][fm],sd=D["sd"][fm],ky=D["ky"][fm]),D["uv"][lm],MB); PARCA.append([ob,vm,None])
print("parça",len(PARCA))
# --- Sears Tower: 9 tüp, gerçek geri çekilmeler
W,KH=22.86,442.1/108; cx,cy=[(-87.63585+87.63)*111320*math.cos(math.radians(41.882)),(41.87888-41.882)*111050]
KATLAR={(0,0):50,(1,0):90,(2,0):66,(0,1):108,(1,1):108,(2,1):90,(0,2):66,(1,2):90,(2,2):50}  # (sütun B→D, satır K→G)
KU=np.array([[0,0,0],[1,0,0],[1,1,0],[0,1,0],[0,0,1],[1,0,1],[1,1,1],[0,1,1]],"f4"); KF=np.array([[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])
class Kutu:
    def __init__(s): s.v=[];s.t0=[];s.k=[]
    def ek(s,lo,hi,t,k): s.v.append(np.asarray(lo)+KU*(np.asarray(hi)-np.asarray(lo)));s.t0.append(t);s.k.append(k)
    def bit(s,ad,mat):
        v=np.concatenate(s.v).astype("f4")*S; n=len(s.v); f=(KF[None]+np.arange(n)[:,None,None]*8).astype("i4").ravel(); ob=kur(ad,v,f,np.full(n*6,4),dict(kl=np.repeat(s.k,6).astype("f4")),None,mat); return ob,v,np.repeat(s.t0,8).astype("f4")
celik=Kutu(); cep=Kutu(); LV=set(range(29,33))|{64,65}|{88,89}|set(range(104,109))
for (i,j),K in KATLAR.items():
    x0,y0=cx+(i-1.5)*W,cy+(.5-j)*W
    for k in range(K):
        z=k*KH; t=k
        for q in range(6):
            d=q*W/5
            for (px_,py_) in ((x0+d,y0),(x0+d,y0+W),(x0,y0+d),(x0+W,y0+d)): celik.ek((px_-.45,py_-.45,z),(px_+.45,py_+.45,z+KH),t,0)
        for lo,hi in (((x0,y0-.35),(x0+W,y0+.35)),((x0,y0+W-.35),(x0+W,y0+W+.35)),((x0-.35,y0),(x0+.35,y0+W)),((x0+W-.35,y0),(x0+W+.35,y0+W))): celik.ek((*lo,z+KH-1),(*hi,z+KH),t,0)
        celik.ek((x0,y0,z+KH-.35),(x0+W,y0+W,z+KH-.05),t+.6,1)
        for (di,dj) in ((-1,0),(1,0),(0,-1),(0,1)):
            if KATLAR.get((i+di,j+dj),0)>k: continue
            e=.62
            if di: xx=x0+(W+e if di>0 else -e); lo,hi=(min(xx,xx-.25*di),y0-e),(max(xx,xx-.25*di),y0+W+e)
            else: yy0=y0+(-e if dj>0 else W+e); lo,hi=(x0-e,min(yy0,yy0+.25*dj)),(x0+W+e,max(yy0,yy0+.25*dj))
            lv=k+1 in LV
            cep.ek((*lo,z+(0 if lv else 1.25)),(*hi,z+KH),t,3 if lv else 2)
            if not lv:
                cep.ek((lo[0]-.12,lo[1]-.12,z),(hi[0]+.12,hi[1]+.12,z+1.25),t,4)
            for q in range(6):
                d=q*W/5
                if di: cep.ek((lo[0]-.3,y0+d-.4,z),(hi[0]+.3,y0+d+.4,z+KH),t,4)
                else: cep.ek((x0+d-.4,lo[1]-.3,z),(x0+d+.4,hi[1]+.3,z+KH),t,4)
    cep.ek((x0-.3,y0-.3,K*KH),(x0+W+.3,y0+W+.3,K*KH+1.2),K,5)
for (i,j) in ((0,1),(1,1)):
    x,y=cx+(i-1)*W,cy; b=108*KH
    for q in range(7): cep.ek((x-2.6+q*.3,y-2.6+q*.3,b+q*12),(x+2.6-q*.3,y+2.6-q*.3,b+q*12+12),200+q,6 if q%2 else 7)
yrenk=lambda y:tuple(float(np.interp(y,[q[0] for q in YR],[q[1][i] for q in YR])) for i in range(3))
def sm(ad,renkler,rough,metal,emi=None):
    m,a,o,p,yy,ft=malz(ad); k=a.at("kl").outputs["Fac"]; r=None
    for e,c in renkler: r=a.mix(a.m("GREATER_THAN",k,e-.5),r or c,c)
    a.b(p.inputs["Base Color"],a.mix(a.m("MULTIPLY",degis(a,HA),a.m("LESS_THAN",k,5.5)),r,yrenk(1973))); p.inputs["Metallic"].default_value=metal; cm=a.m("COMPARE",k,2.,.1); gc=degis(a,GE); gg=a.n("ShaderNodeNewGeometry"); vs=a.n("ShaderNodeVectorMath",operation="SCALE"); a.b(vs.inputs[0],gg.outputs["Position"]); vs.inputs["Scale"].default_value=2.443; vf=a.n("ShaderNodeVectorMath",operation="FLOOR"); a.b(vf.inputs[0],vs.outputs[0]); wn=a.n("ShaderNodeTexWhiteNoise"); a.b(wn.inputs[0],vf.outputs[0]); a.b(p.inputs["Emission Color"],(1.,.66,.34,1.)); a.b(p.inputs["Emission Strength"],a.m("MULTIPLY",a.m("MULTIPLY",gc,cm),a.m("MULTIPLY",a.m("GREATER_THAN",wn.outputs[0],.68),.55))); a.b(p.inputs["Roughness"],a.m("SUBTRACT",rough,a.m("MULTIPLY",cm,rough-.12))); pus(a,o,p.outputs[0]); return m
celO,celV,celT=celik.bit("celik",sm("celik",[(0,(.42,.13,.055)),(1,(.40,.38,.35))],.6,.15)); cepO,cepV,cepT=cep.bit("cephe",sm("cephe",[(2,(.075,.055,.035)),(3,(.012,.012,.013)),(4,(.022,.022,.024)),(5,(.05,.05,.05)),(6,(.8,.8,.8)),(7,(.6,.04,.03))],.42,.5))
print("sears kutu",len(celik.v),len(cep.v))
EK=dict(np.load(KOK+"ek.npz")); EV=EK["v"]; _m=(EK["y0"]>1896)&(EK["y0"]<1897); _c=EV[:,:,:2].mean(1); EK["y0"]=EK["y0"]+np.where(_m,.95*np.mod(np.arctan2(_c[:,1]+22,_c[:,0]-8)/6.28318-.62,1),0).astype("f4"); ne=len(EV)
m,a,o,p,yy,ft=malz("ek"); r_=a.at("renk"); a.b(p.inputs["Base Color"],a.mix(a.m("MULTIPLY",degis(a,HA),a.m("ADD",.8,a.m("MULTIPLY",a.at("hv").outputs["Fac"],.2))),r_.outputs["Color"],a.mix(a.at("hv").outputs["Fac"],(.09,.09,.095),a.at("hr").outputs["Color"]))); p.inputs["Roughness"].default_value=.7; pus(a,o,p.outputs[0]); ME=m
def kutular(ad,v,renk): 
    n=len(v); f=(KF[None]+np.arange(n)[:,None,None]*8).astype("i4").ravel(); ob=kur(ad,(v.reshape(-1,3)*S).astype("f4"),f,np.full(n*6,4),{},None,ME); q=ob.data.attributes.new("renk","FLOAT_COLOR","FACE"); q.data.foreach_set("color",np.repeat(np.c_[renk,np.ones(n)],6,0).astype("f4").ravel()); return ob
ekO=kutular("ek",EV,EK["renk"]); _y=np.floor(EK["y0"]); _y=np.where((_y>=1965)&(_y<=1969),1969,_y); _z=EV[:,:,2].max(1); _hv=np.isin(_y,[u for u in np.unique(_y) if _z[_y==u].max()>40]).astype("f4"); _hr=np.array([[*yrenk(max(q,1870)),1.] for q in _y],"f4")
q=ekO.data.attributes.new("hv","FLOAT","FACE"); q.data.foreach_set("value",np.repeat(_hv,6)); q=ekO.data.attributes.new("hr","FLOAT_COLOR","FACE"); q.data.foreach_set("color",np.repeat(_hr,6,0).ravel())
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
# --- ağaçlar: tek ağda düşük çokgenli taçlar
T=np.load(KOK+"agac.npz"); rg=np.random.default_rng(5); nt=len(T["x"]); r=np.hypot(T["x"],T["y"]); tut=T["park"]|(rg.random(nt)<np.where(T["x"]<-200,.55,.45)); T={k:T[k][tut] for k in T.files}; nt=len(T["x"])
kop=max(1,24000//max(1,T["park"].sum())); TX=np.r_[T["x"],np.repeat(T["x"][T["park"]],kop)+rg.normal(0,28,T["park"].sum()*kop)]; TY=np.r_[T["y"],np.repeat(T["y"][T["park"]],kop)+rg.normal(0,28,T["park"].sum()*kop)]
TP=np.r_[T["park"],np.ones(T["park"].sum()*kop,bool)]; TS=np.r_[T["yer"],np.repeat(T["yer"][T["park"]],kop)]; TD=np.r_[T["dol"],np.repeat(T["dol"][T["park"]],kop)]
mk=np.array(IA.pixels[:],"f4").reshape(8192,8192,-1); ii=np.clip(((TY+8000)*.512).astype(int),0,8191); jj=np.clip(((TX+8500)*.512).astype(int),0,8191); q=(mk[ii,jj,0]<.3)&(mk[ii,jj,1]<.3)&(~TP|(mk[ii,jj,2]>.5)); del mk
TX,TY,TP,TS,TD=[v[q] for v in(TX,TY,TP,TS,TD)]; nt=len(TX)
ic=np.array([[0,0,-1],[.72,-.53,-.45],[-.28,-.85,-.45],[-.89,0,-.45],[-.28,.85,-.45],[.72,.53,-.45],[.28,-.85,.45],[-.72,-.53,.45],[-.72,.53,.45],[.28,.85,.45],[.89,0,.45],[0,0,1]]); fc=np.array([[0,2,1],[1,2,6],[0,3,2],[0,4,3],[0,5,4],[0,1,5],[1,6,10],[2,7,6],[3,8,7],[4,9,8],[5,10,9],[1,10,5],[2,3,7],[3,4,8],[4,5,9],[6,7,11],[7,8,11],[8,9,11],[9,10,11],[10,6,11]])
bo=rg.uniform(3.2,6.5,nt); tv=(ic[None]*(bo[:,None,None]*np.array([1,1,1.15]))*rg.uniform(.8,1.2,(nt,12,1))+np.stack([TX,TY,bo*1.15],-1)[:,None]).reshape(-1,3).astype("f4")*S
mt,a,o,p,yy,ft=malz("agac"); a.b(p.inputs["Base Color"],a.mix(a.at("sd").outputs["Fac"],(.030,.062,.015),(.10,.135,.035))); p.inputs["Roughness"].default_value=.9; pus(a,o,p.outputs[0])
agac=kur("agac",tv,(fc[None]+np.arange(nt)[:,None,None]*12).astype("i4").ravel(),np.full(nt*20,3),dict(sd=np.repeat(rg.random(nt),20).astype("f4")),None,mt); print("ağaç",nt)
# --- ışık, gök, kamera
w=bpy.data.worlds.new("gok"); sc.world=w; w.use_nodes=True; a=A(w.node_tree); w.node_tree.nodes.clear(); wo=a.n("ShaderNodeOutputWorld"); bg=a.n("ShaderNodeBackground"); g=a.n("ShaderNodeTexCoord"); xs=a.n("ShaderNodeSeparateXYZ"); a.b(xs.inputs[0],g.outputs["Generated"])
gz=a.step(xs.outputs[2],-.02,.45); a.b(bg.inputs[0],a.mix(gz,(.60,.68,.78),(.14,.27,.56))); bg.inputs[1].default_value=.75; a.b(wo.inputs[0],bg.outputs[0])
sl=bpy.data.lights.new("gunes","SUN"); ag(sl,energy=6.2,angle=.010,color=(1,.88,.72)); so=bpy.data.objects.new("gunes",sl); sc.collection.objects.link(so)
kc=bpy.data.cameras.new("kam"); kam=bpy.data.objects.new("kam",kc); sc.collection.objects.link(kam); sc.camera=kam; ag(kc,clip_start=.5,clip_end=9000)
EH=EV[:,:,2]; EKH=EH.min(1)>3; eson=[None]
es=lambda x:np.clip(x,0,1); yum=lambda x:(lambda t:t*t*(3-2*t))(es(x))
DB=D["zb"]; DH,D0,D1,DT=D["h"],D["y0"],D["y1"],D["top"]>0; YAN=None
bm=np.array(IB.pixels[:],"f4").reshape(2048,2048,-1)[:,:,2]; bi=np.clip(((D["v"][:,1]+8000)*.128).astype(int),0,2047); bj=np.clip(((D["v"][:,0]+8500)*.128).astype(int),0,2047); YAN=bm[bi,bj]; YAN[D1!=np.clip(D1,1871.5,1872)]=0; YIK=1871.86+.68*np.mod(np.abs(np.sin(D0.astype("f8")*7919.7+D1.astype("f8")*31.3))*43758.5453,1)
ND=900; DN=np.load(KOK+"agac.npz"); rd=np.random.default_rng(9); bg_=np.array(IB.pixels[:],"f4").reshape(2048,2048,-1)[:,:,1]; yv,yu=np.nonzero((bm>.02)&(bg_<.02)); sc_=rd.integers(0,len(yv),ND); PX=(yu[sc_]+.5)/.128-8500; PY=(yv[sc_]+.5)/.128-8000; PB=bm[yv[sc_],yu[sc_]]; PG=rd.random(ND)
m,a,o,p,yy,ft=malz("duman"); m.surface_render_method="BLENDED"; ua,ub,al_=a.at("ku").outputs["Fac"],a.at("kv").outputs["Fac"],a.at("al").outputs["Fac"]
cv=a.n("ShaderNodeCombineXYZ"); a.b(cv.inputs[0],ua); a.b(cv.inputs[1],ub); a.b(cv.inputs[2],a.m("MULTIPLY",a.at("sd").outputs["Fac"],40.)); rr=a.m("SQRT",a.m("ADD",a.m("POWER",a.m("ABSOLUTE",ua),2.),a.m("POWER",a.m("ABSOLUTE",ub),2.))); nn=a.gur(cv.outputs[0],1.5,5)
alf=a.m("MULTIPLY",a.m("MULTIPLY",a.m("SUBTRACT",1.,a.step(a.m("ADD",rr,a.m("MULTIPLY",a.m("SUBTRACT",nn,.5),1.1)),.25,.65)),al_),1.)
em=a.n("ShaderNodeEmission"); a.b(em.inputs[0],a.mix(a.m("MULTIPLY",a.at("is").outputs["Fac"],a.step(nn,.3,.4)),(.075,.062,.058),(.95,.24,.045))); tr=a.n("ShaderNodeBsdfTransparent"); mx=a.n("ShaderNodeMixShader"); a.b(mx.inputs[0],alf); a.b(mx.inputs[1],tr.outputs[0]); a.b(mx.inputs[2],em.outputs[0]); a.b(o.inputs[0],mx.outputs[0])
duman=kur("duman",np.zeros((ND*4,3),"f4"),np.arange(ND*4,dtype="i4"),np.full(ND,4),dict(sd=PG.astype("f4"),al=np.zeros(ND,"f4")),None,m); duman.visible_shadow=False
for ad,kv in (("ku",[-1,1,1,-1]),("kv",[-1,-1,1,1])): duman.data.attributes.new(ad,"FLOAT","CORNER").data.foreach_set("value",np.tile(np.array(kv,"f4"),ND))
duman.data.attributes.new("is","FLOAT","FACE")
def duman_kur(ft,kon,hed):
    yas=(ft-PB)/.30; akt=(yas>0)&(yas<1)&(ft>0); duman.hide_render=bool(not akt.any())
    if not akt.any(): return
    yk_=np.clip(yas,0,1); bo=60+yk_*230+PG*60; c=np.stack([PX+yk_*700,PY+yk_*520,20+yk_**.8*(420+PG*260)],-1); f=np.array(hed,float)-kon; f/=np.linalg.norm(f); sg=np.cross(f,[0,0,1]); sg/=np.linalg.norm(sg); up=np.cross(sg,f)
    uz=-((c-kon)@f); ix=np.argsort(uz); aci=PG*6.28+yk_*1.2; e1=np.cos(aci)[:,None]*sg+np.sin(aci)[:,None]*up; e2=-np.sin(aci)[:,None]*sg+np.cos(aci)[:,None]*up; bb=np.where(akt,bo,0)[:,None]
    q=np.stack([c-e1*bb-e2*bb,c+e1*bb-e2*bb,c+e1*bb+e2*bb,c-e1*bb+e2*bb],1)[ix]; duman.data.vertices.foreach_set("co",(q*S).astype("f4").ravel()); A_=duman.data.attributes
    A_["al"].data.foreach_set("value",(np.where(akt,np.minimum(yk_*9,1)*(1-yk_)**1.1*.27,0))[ix].astype("f4")); A_["is"].data.foreach_set("value",(np.clip(1-yk_*4.5,0,1))[ix].astype("f4")); A_["sd"].data.foreach_set("value",PG[ix].astype("f4")); duman.data.update()
IS=[]
for i in range(26):
    l=bpy.data.lights.new("al","POINT"); l.color=(1,.33,.07); l.shadow_soft_size=4; l.use_shadow=False; ob=bpy.data.objects.new("al",l); sc.collection.objects.link(ob); j=int(np.argmin(np.abs(PB-(.03+i*.036))+rd.random(ND)*.02)); ob.location=(PX[j]*S,PY[j]*S,7); IS.append((ob,PB[j],rd.random()*9))
son={}
for K in KARE:
    if os.path.exists(CIK+"/%05d.jpg"%K["no"]): continue
    y,ft=K["yil"],K["ates"]
    if son.get("y")!=(y,ft):
        dur=1.2+DH/120; s=yum((y-D0)/dur); d=yum((D1+.7-y)/.7); 
        if y<1872.6: d=np.where(YAN>.012,(1-.93*yum((ft-YAN-.02)/.06))*(y<YIK),d); s=np.where(YAN>.012,np.where(ft>0,1,s)*(D0<1871.7),s)
        q=s*d; co[:,2]=np.where(q<=.004,-3,np.where(DT,np.maximum(DH*q,.6),DB*q)*S); 
        for P_ in PARCA:
            z_=co[P_[1],2]
            if P_[2] is not None and np.array_equal(z_,P_[2]): continue
            P_[2]=z_; P_[0].hide_render=bool((z_<=-2.9).all()); P_[0].data.vertices.foreach_set("co",co[P_[1]].ravel()); P_[0].data.update()
        ts=yum((y-np.where(TP,np.maximum(1866,TD+4),0)-0)/12)*np.where(TP,1,1-yum((y-TS+2)/6))*np.where(TP|(TD<1801),1,0); c=np.stack([TX,TY,np.zeros(nt)],-1)*S; t3=tv.reshape(nt,12,3)
        if son.get("ts") is None or not np.array_equal(ts,son["ts"]): agac.data.vertices.foreach_set("co",((t3-c[:,None])*ts[:,None,None]+c[:,None]-np.array([0,0,5])*(ts<.01)[:,None,None]).astype("f4").ravel()); agac.data.update(); son["ts"]=ts
    if eson[0]!=y:
        eson[0]=y; s_=np.where(EKH,(y>=EK["y0"]+.35)*1.,yum((y-EK["y0"])/.9))*yum((EK["y1"]+.7-y)/.7); al_=s_<=.004; z_=np.where(al_[:,None],-30,EH*s_[:,None]); ve=EV.copy(); ve[:,:,2]=z_; ekO.data.vertices.foreach_set("co",(ve*S).astype("f4").ravel()); ekO.data.update()
    yuzdur(y,K.get("t",K["no"]/24))
    for n in GE: n.outputs[0].default_value=K.get("isik",0)
    for n in HA: n.outputs[0].default_value=K.get("harita",0)
    for n in DO: n.outputs[0].default_value=K.get("dolgu",0)
    kt,ct,an=K["sears"]
    if son.get("k")!=(kt,ct,an):
        son["k"]=(kt,ct,an); v=celV.copy(); ust=celT>kt; v[ust]=(cx*S,cy*S,-5); celO.data.vertices.foreach_set("co",v.ravel()); celO.data.update()
        v=cepV.copy(); g_=np.where(cepT>=200,cepT-200>=an,cepT>=ct); v[g_]=(cx*S,cy*S,-5); cepO.data.vertices.foreach_set("co",v.ravel()); cepO.data.update()
    celO.hide_render=kt<=0 or ct>=108; cepO.hide_render=ct<=0
    ge=K.get("gece",0); duman_kur(ft,np.array(K["kam"],float),K["hedef"]); kar=lambda a,b:tuple(x+(y_-x)*ge for x,y_ in zip(a,b))
    ik=K.get('isik',0)
    for e in PE: e.inputs[0].default_value=kar((.60,.68,.78,1),(.16,.20,.34,1)); e.inputs[1].default_value=.70-(.60-(-.012)*ik)*ge; e.inputs[0].default_value=tuple(q*(1-ik)+w_*ik for q,w_ in zip(e.inputs[0].default_value,(.60,.68,.78,1))) if ik else e.inputs[0].default_value
    bg.inputs[1].default_value=.70-(.662-.05*ik)*ge; sl.specular_factor=(1-ge)*K.get("par",1); sl.energy=6.6-(6.35 if K.get("isik",0)>0 else 5.4)*ge; sl.color=kar(K.get("gr",(1,.88,.72)),(.45,.58,1))
    for ob,b_,fz in IS:
        q_=(ft-b_+.02)/.10; g_=max(0,1-abs(q_-.5)*2) if ft>0 else 0; ob.data.energy=9e4*g_*(.85+.15*math.sin(K["no"]*.9+fz)); ob.hide_render=bool(g_<=0)
    for n in Y: n.outputs[0].default_value=y
    for n in FT: n.outputs[0].default_value=ft
    kam.location=Vector(K["kam"])*S; kam.rotation_euler=((Vector(K["hedef"])-Vector(K["kam"]))).to_track_quat("-Z","Y").to_euler(); kc.lens=K.get("mm",35); so.rotation_euler=(math.radians(K.get("gy",54)),0,math.radians(K.get("ga",118)))
    son["y"]=(y,ft); sc.render.filepath=f"{CIK}/{K['no']:05d}.jpg"; t=time.time(); bpy.ops.render.render(write_still=True); print("KARE",K["no"],round(time.time()-t,2),"toplam",round(time.time()-T0,1),flush=True)
