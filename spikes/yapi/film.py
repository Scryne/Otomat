"""Sahne başına kurucu. bash bl.sh film.py KOD [yüzde] [örnek] [on:kareler]  ör: film.py oda_bk 50 24 on:1,40,90"""
import sys,os,json,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import temel as T,poz,bpy
from temel import V,M,R,noise,FPS
K=T.K; ARG=sys.argv[sys.argv.index("--")+1:]; KOD=ARG[0]
Z=json.load(open(K+("/zaman.json" if os.path.exists(K+"/zaman.json") else "/zaman_taslak.json"),encoding="utf-8")); I=[z["kod"] for z in Z]
def sinir(i): return 0. if i<=0 else Z[-1]["son"]+3.0 if i>=len(Z) else (Z[i-1]["son"]+Z[i]["bas"])/2
i=I.index(KOD if KOD!="kapak" else "bugun"); BAS,BIT=sinir(i),sinir(i+1); N=round(BIT*FPS)-round(BAS*FPS); SN=N/FPS
soz=lambda q:max(0,min(1,q))   # 0..1
ETIKET=[]   # (metin, dünya noktası, 0..1 baş, 0..1 son, renk, hiza)
def etiket(m,p,a=0.,b=1.,renk="b",hiza="lm"): ETIKET.append((m,tuple(p),a,b,renk,hiza))
def anahtar(o,yol,degerler,idx=-1):
    """degerler: (0..1, değer) listesi; yumuşak ara."""
    for a,v in degerler:
        f=1+a*(N-1)
        if idx>=0: getattr(o,yol)[idx]=v; o.keyframe_insert(yol,index=idx,frame=f)
        else: setattr(o,yol,v); o.keyframe_insert(yol,frame=f)
def su_kutu(x0,x1,z0,seviye,y0=.08,y1=None):
    """odadaki su: seviye (0..1, z) anahtarları."""
    m=saydam("icsu",(.010,.10,.12),.70,.70)
    y=T.duz("icsuyuz",(.006,.045,.055),.05); n=y.node_tree.nodes; l=y.node_tree.links; b=n["Principled BSDF"]; b.inputs["Alpha"].default_value=.86; b.inputs["Emission Color"].default_value=(.01,.10,.12,1); b.inputs["Emission Strength"].default_value=.28; g=n.new("ShaderNodeNewGeometry"); z=n.new("ShaderNodeTexNoise"); z.noise_dimensions="4D"; z.inputs["Scale"].default_value=1.9; z.inputs["Detail"].default_value=4; l.new(g.outputs["Position"],z.inputs["Vector"]); bu=n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.55; bu.inputs["Distance"].default_value=.12; l.new(z.outputs["Fac"],bu.inputs["Height"]); l.new(bu.outputs[0],b.inputs["Normal"])
    for f in(1,N): z.inputs["W"].default_value=f/FPS*.7; z.inputs["W"].keyframe_insert("default_value",frame=f)
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name="icsu"; o.data.materials.append(m); o.data.materials.append(y)
    for p_ in o.data.polygons: p_.material_index=int(p_.normal.z>.5)
    for v in o.data.vertices: v.co.z+=.5
    y1=y1 or T.DER-.03; o.location=((x0+x1)/2,(y0+y1)/2+.03,z0); o.scale=(x1-x0,y1-y0,1)
    for a,z in seviye: o.scale.z=max(.001,z-z0); o.keyframe_insert("scale",frame=1+a*(N-1))
    return o
def dunya_ata(kaydir,ek=(),ic=None):
    """keson sabit kalır, yer/su/kamera birlikte kayar → keson batıyor görünür. ic: oda zemininin kayması (kesonun altındaki yatak)."""
    e=poz.bos("dunya"); e2=poz.bos("iczemin")
    for o in list(bpy.data.objects):
        ad=o.name.split(".")[0]
        if o.parent is not None or o in(e,e2): continue
        if ad in("dis","dolgu","yatak","suon","suarka","suyuz")+tuple(ek): o.parent=e
        elif ic is not None and ad in("zemin","kesit"): o.parent=e2
    for q,L in((e,kaydir),(e2,[(a,z+ic) for a,z in kaydir] if ic is not None else [])):
        for a,z in L: q.location=(0,0,z); q.keyframe_insert("location",frame=1+a*(N-1))
    return e
def fon(gunes=True): T.dunya(); T.golge()
NYK=dict(); 
def ny(**k): T.ayar("ny",N,**k)
def bk(**k): T.ayar("bk",N,**k)
F={}
def gorunur(kok,a,b):
    """kök ve altındakiler yalnız a..b (0..1) arasında görünür."""
    for o in [kok]+list(kok.children_recursive):
        for f,g in((1,a>0),(1+round(a*N),False),(1+round(b*N),b<1)):
            if f<=N: o.hide_render=g; o.keyframe_insert("hide_render",frame=f)
def sahne(f): F[f.__name__]=f; return f
# ================= 0 açılış
@sahne
def inis():
    ny(); T.oda(); T.ust(); fon(); z=T.ZT; t=T.TAV
    T.kamera([(0,(-7.5,-30,5.2),(-3.4,0,5.0),30),(.22,(-6.8,-29,3.2),(-3.0,0,2.2),30),(.76,(-1.6,-15,t+1.2),(-1.0,0,t+.2),28),(1,(-1.0,-9.0,z+1.75),(-.7,3,z+1.35),27)])
@sahne
def oda_ny():
    ny(); T.oda(); fon(); z=T.ZT; T.alan((-9.5,-1.5,z+2.3),(-12.5,5,z+1.2),150,1.6,(1,.74,.48)).visible_camera=False
    T.kesmeler([(0,[(0,(-9.,1.0,z+1.7),(-13.4,5.5,z+1.5),26),(1,(-8.4,.8,z+1.7),(-13.4,5.2,z+1.5),26)],None),
     (.24,[(0,(.6,.6,z+.9),(-1.4,5.5,z+3.1),24),(1,(.9,.7,z+.9),(-1.2,5.5,z+3.1),24)],None),
     (.47,[(0,(-.9,3.2,z+2.0),(-1.7,4.4,z+2.28),50),(1,(-.8,3.1,z+2.0),(-1.7,4.4,z+2.28),50)],(-1.7,4.4,z+2.28)),
     (.68,[(0,(3.4,.55,z+.42),(2.4,2.6,z+.12),34),(1,(3.1,.5,z+.36),(2.35,2.6,z+.08),34)],(2.45,2.4,z+.1))])
@sahne
def oda_ny_yakin():
    ny(); T.oda(); fon(); z=T.ZT; T.alan((-11.0,1.2,z+1.9),(-13,3.6,z+.1),60,.8,(1,.76,.50)).visible_camera=False
    T.kesmeler([(0,[(0,(-4.3,-2.2,z+.42),(-2.8,2.6,z+.92),27),(1,(-3.9,-1.7,z+.46),(-2.75,2.6,z+.92),27)],(-2.9,2.6,z+.9)),
     (.52,[(0,(-10.6,2.0,z+.62),(-13.4,3.8,z+.05),30),(1,(-11.2,2.3,z+.50),(-13.5,3.7,z-.02),30)],None)])
@sahne
def kesit_ny():
    ny(); T.oda(); T.ust(); fon(); z=T.ZT
    T.kamera([(0,(1.7,-4.6,z+1.35),(.8,3.2,z+1.15),29),(1,(-1.5,-44,-11.0),(-1.0,0,-13.2),30)])
    etiket("RIVER",(13.5,0,-5.5),.50); etiket("RIVERBED",(15.8,0,-13.6),.56); etiket("NO FLOOR",(0,0,-25.6),.63,1,"a","mm")
# ================= 1 neden
@sahne
def yatak():
    bk(); T.su(); 
    T.izgara("dis",lambda u,v:(-60+u*120,.02+.06*noise.noise(V((u*30,v*30,2))),(T.YAT+.5*noise.noise(V((-6+u*8,0,5))))*(1-v)+(T.ZT-9)*v),260,100,T.KESIT2); T.izgara("yatak",lambda u,v:(-60+u*120,.02+v*60,T.YAT+.5*noise.noise(V((-6+u*8,v*6,5)))),160,60,T.KESIT2)
    fon(); T.kamera([(0,(-3,-17,1.4),(-2,0,-2.6),30),(1,(1.5,-13,-3.4),(1.5,0,-5.6),32)])
# ================= 3 kutu
@sahne
def batis():
    bk(KUL=2.2); T.SUKES=(T.XS-1.3,T.XG+1.3); T.oda(isci=[],esyali=False); T.ust(); fon(); z=T.ZT
    for o in bpy.data.objects:
        if o.name.split(".")[0]=="yatak":   # yatak yüzeyi odanın içinden geçmesin
            for v in o.data.vertices:
                if T.XS-1.2<v.co.x<T.XG+1.2 and v.co.y<T.DER+.4: v.co.z-=2.5
    e=dunya_ata([(0,-10.4),(.44,-8.36),(1,-8.36)],("kiyi",),8.36)
    T.kamera([(0,(-6,-34,-4.5),(-1,0,-9.0),30),(.44,(-3,-30,-7.5),(0,0,-10.6),30),(1,(1,-17,-10.4),(.5,0,-12.0),30)])
    su_kutu(T.XS+.02,T.XG-.02,z-2.6,[(0,T.TAV-.02),(.50,T.TAV-.02),(.86,z-.25),(1,z-.6)])
    etiket("AIR",(-5.5,0,z+1.7),.72,1,"a","mm"); etiket("AIR",(6.5,0,z+1.7),.72,1,"a","mm")
@sahne
def kazi():
    bk(KUL=6.4); T.SUKES=(T.XS-1.3,T.XG+1.3); T.oda(); T.ust(); fon(); z=T.ZT
    d=[(0,-6.6),(.12,-6.6),(.20,-6.0),(.36,-5.9),(.44,-5.1),(.60,-5.0),(.68,-4.1),(.84,-4.0),(.92,-3.1),(1,-3.0)]
    for o in bpy.data.objects:
        if o.name.split(".")[0]=="yatak":   # yatak yüzeyi odanın içinden geçmesin
            for v in o.data.vertices:
                if T.XS-1.2<v.co.x<T.XG+1.2 and v.co.y<T.DER+.4: v.co.z-=6
        if o.type=="MESH" and o.name.split(".")[0]=="dolgu":   # yan dolgu odanın içine taşmasın
            for v in o.data.vertices:
                w=o.matrix_world@v.co
                if T.XS-.35<w.x<T.XG+.35: v.co.x+=(T.XS-.35 if w.x<0 else T.XG+.35)-w.x
    e=dunya_ata(d,("kiyi",))
    # taş sıraları sırayla belirir
    L=sorted({round(o.location.z,2) for o in bpy.data.objects if o.data and o.name.startswith("k") and o.data.name.startswith("k") and o.data.materials and o.data.materials[0]==T.TAS and o.location.z>-2.4})
    for o in list(bpy.data.objects):
        if o.data and getattr(o.data,"materials",None) and o.data.materials and o.data.materials[0]==T.TAS and round(o.location.z,2) in L:
            q=L.index(round(o.location.z,2))/max(1,len(L)-1); f=1+(.06+.86*q+.02*R.random())*(N-1); s=o.scale.copy(); z0=o.location.z
            o.scale=(0,0,0); o.keyframe_insert("scale",frame=f-1); o.scale=s; o.keyframe_insert("scale",frame=f); o.location.z=z0+.9; o.keyframe_insert("location",frame=f); o.location.z=z0; o.keyframe_insert("location",frame=f+9)
    T.kamera([(0,(-2,-27,-.6),(0,0,-2.6),29),(.55,(0,-24,-1.2),(0,0,-3.6),29),(1,(3,-30,-1.0),(1,0,-3.4),29)]).parent=e
# ================= 5 oda
@sahne
def oda_bk():
    bk(); T.oda(); fon(); z=T.ZT
    T.kesmeler([(0,[(0,(-11,-2.2,z+1.5),(-6,4,z+1.2),24),(1,(-8.2,-1.6,z+1.45),(-4,4,z+1.15),24)],None),
     (.42,[(0,(3.35,1.15,z+1.30),(2.55,2.75,z+1.12),50),(1,(3.2,1.2,z+1.28),(2.5,2.75,z+1.1),50)],(2.6,2.6,z+1.2)),
     (.70,[(0,(1.65,2.2,z+1.66),(.8,3.95,z+1.58),48),(1,(1.55,2.25,z+1.66),(.8,3.95,z+1.60),48)],(.8,3.85,z+1.55))])
@sahne
def kaya():
    bk(); L=[a for a in T.ISCI if a[1]>-9 and a[1]<9 and not(a[1]==-5.4)]; C_=T.oda(isci=[("b",-10.1,2.9,-1.3,"kazma",.2,1,1.05),("c",-10.3,5.0,-1.9,"kazma",1.4,.95,1.02),("a",-9.4,5.9,-2.2,"kaz",.4,1,1.03),("c",-8.3,3.3,.9,"egil",.4,1,1.03),("a",-7.4,4.7,1.2,"egil",1.4,1,1.03)]+L[2:5]); fon(); z=T.ZT
    for n_,c_ in enumerate(C_[:5]): gorunur(c_[0],0 if n_<3 else .66,.66 if n_<3 else 1)
    P=[]
    for x,y,s,a in((-12.0,3.4,15,0),(-11.9,1.6,7,2),(-12.2,5.6,9,4)): e=poz.model("rock_07"); e.scale=(s,s,s*.85); e.location=(x,y,z-.35); e.rotation_euler=(.1,.1,a); P.append(e)
    k=.80; f=1+k*(N-1); i=T.isik((-11.4,2.6,z+.5),0,(1,.75,.45),.3)
    for a,g in((k-.004,0),(k,9000),(k+.02,3500),(k+.07,0)): i.data.energy=g; i.data.keyframe_insert("energy",frame=1+a*(N-1))
    d=bpy.data.materials["nem"].node_tree.nodes["Volume Scatter"].inputs["Density"]
    for a,g in((0,.017),(k,.017),(k+.04,.16),(1,.12)): d.default_value=g; d.keyframe_insert("default_value",frame=1+a*(N-1))
    for j in range(70):
        q=poz.model("rock_07"); s=R.uniform(.5,2.2); p=V((-12+R.uniform(-.5,.9),2.8+R.uniform(-1.4,1.6),z+R.uniform(.1,.9))); v=V((R.uniform(1,8),R.uniform(-4,3),R.uniform(.5,5)))
        q.scale=(0,0,0); q.keyframe_insert("scale",frame=f-1); q.scale=(s,)*3; q.keyframe_insert("scale",frame=f)
        for g in range(0,N-int(f)+2):
            t=g/FPS; w=p+v*min(t,1.2)*1.0+V((0,0,-4.9*t*t)); w.z=max(w.z,z+.05); q.location=w; q.rotation_euler=(t*v.y*2*(w.z>z+.06),t*v.x,0); q.keyframe_insert("location",frame=f+g); q.keyframe_insert("rotation_euler",frame=f+g)
    P[0].scale=(15,15,12.7); P[0].keyframe_insert("scale",frame=f-1); P[0].scale=(7,7,6); P[0].keyframe_insert("scale",frame=f)
    T.alan((-8.2,1.2,z+2.4),(-12,3.4,z+.6),190,1.2,(1,.76,.50)).visible_camera=False
    T.kesmeler([(0,[(0,(-8.3,.75,z+1.45),(-11.9,3.6,z+.75),24),(1,(-8.7,1.0,z+1.35),(-12.0,3.6,z+.72),24)],None),(.66,[(0,(-6.7,.7,z+1.55),(-11.4,3.6,z+.95),25),(1,(-6.5,.6,z+1.55),(-11.4,3.6,z+.95),25)],None)])
# ================= 6 baca
def kova(x,y,yolz,ac):
    """çift çeneli kepçe: yolz (0..1,z), ac (0..1, açı)."""
    ko=poz.bos("kova"); ko.location=(x,y,0); C=[]
    for s in(-1,1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.52,depth=.85,vertices=40,rotation=(1.5708,0,0)); o=bpy.context.object; bpy.ops.object.transform_apply(rotation=True); import bmesh; b=bmesh.new(); b.from_mesh(o.data)
        bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_outer=True); bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,0),plane_no=(-s,0,0),clear_outer=True); b.to_mesh(o.data); b.free()
        q=o.modifiers.new("k","SOLIDIFY"); q.thickness=.035; o.data.materials.append(T.DEMIR); o.parent=ko; C.append((o,s))
        for a,g in ac: o.rotation_euler=(0,-s*math.radians(g),0); o.keyframe_insert("rotation_euler",frame=1+a*(N-1))
    for dx in(-.3,.3): bpy.ops.mesh.primitive_cylinder_add(radius=.025,depth=.95,location=(dx*.55,0,.42),rotation=(0,-dx*1.1,0)); o=bpy.context.object; o.data.materials.append(T.DEMIR); o.parent=ko
    bpy.ops.mesh.primitive_cylinder_add(radius=.018,depth=40,location=(0,0,20.85)); o=bpy.context.object; o.data.materials.append(T.DEMIR); o.parent=ko
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(0,0,.86)); o=bpy.context.object; o.data.materials.append(T.DEMIR); o.parent=ko
    for a,z in yolz: ko.location.z=z; ko.keyframe_insert("location",frame=1+a*(N-1))
    return ko
def baca(x=0.,r=1.05,su=True):
    """kesilmiş su bacası: arka yarım boru, içinde su, altta havuz. y=0 kesit; önde boş aralık BOS."""
    z0=T.ZT-.55; z1=T.KUL+.8; import bmesh
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=z1-z0,location=(0,0,0),vertices=64,end_fill_type="NOTHING"); o=bpy.context.object; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,0),plane_no=(0,-1,0),clear_outer=True); b.to_mesh(o.data); b.free(); o.location=(x,.02,(z0+z1)/2); o.data.materials.append(T.DEMIR); q=o.modifiers.new("k","SOLIDIFY"); q.thickness=.05; q.offset=1; bpy.ops.object.shade_smooth()
    if su:
        m=bpy.data.materials.new("bacasu"); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); em=n.new("ShaderNodeEmission"); em.inputs[0].default_value=(.012,.085,.092,1); em.inputs[1].default_value=1.0; tr=n.new("ShaderNodeBsdfTransparent"); mx=n.new("ShaderNodeMixShader"); mx.inputs[0].default_value=.42; ou=n.new("ShaderNodeOutputMaterial"); l.new(tr.outputs[0],mx.inputs[1]); l.new(em.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],ou.inputs[0])
        sv=T.ZT-.16; T.izgara("bacasu",lambda u,v:(x-r+u*2*r,-.03,sv+v*(-.25-sv)),2,2,m)
        def hs(u,v): xx=x-2.4+u*4.8; al=min(sv,T.h(xx,0)); return (xx,-.03,al+(sv-al)*v)
        T.izgara("havuzsu",hs,120,6,m); y_=saydam("havuzyuz",(.06,.40,.43),.55,.75); T.izgara("havuzyuz",lambda u,v:(x-2.4+u*4.8,-.02+v*2.6,sv),2,2,y_)
        ck=saydam("cizgi",(.6,.95,1),.9,1.0); T.izgara("cizgi",lambda u,v:(x-1.5+u*3.0,-.035,sv-.010+v*.020),2,2,ck)
def baca_set(**k):
    bk(BOS=(-1.1,1.1,1.25),HAVUZ=(0,.2),KUL=k.pop("KUL",3.2)); T.oda(saftli=False,isci=k.pop("isci",[("a",2.7,2.4,1.2,"kaz",.3,.95,1.03),("b",-2.9,2.2,-1.1,"kaz",1.4,1.,1.05),("c",-5.4,3.3,.55,"kaz",1.6,1.05,1.02),("d",4.6,4.4,.25,"tut",.0,1,1.04),("b",6.8,3.4,.4,"kazma",1.1,.9,1.),("a",-8.2,4.4,2.6,"kaz",2.,.9,1.03)]),lamba=[l for l in T.LAMBA if abs(l[0])>1.8]+[(-2.0,3.4,85)]); baca(); 
@sahne
def saft1():
    baca_set(); T.ust(); fon(); z=T.ZT; kova(0,.50,[(0,T.KUL+4),(.45,T.KUL+3.6),(1,-1.2)],[(0,30),(1,30)])
    T.kamera([(0,(-3.4,-6.5,z+1.4),(-1.2,1.5,z+1.1),27),(.40,(-1.6,-11,z+3.4),(-.2,0,z+3.0),28),(1,(.8,-23,-3.6),(0,0,-4.6),29)])
    etiket("OPEN AT THE TOP",(1.5,0,T.KUL+.5),.70,1,"a")
@sahne
def saft2():
    baca_set(); T.ust(); fon(); z=T.ZT; kova(0,.50,[(0,-1.2),(1,-6.5)],[(0,30),(1,30)])
    T.kamera([(0,(1.0,-19,-4.6),(0,0,-5.6),29),(.45,(.8,-12,-7),(0,0,-8.0),29),(1,(1.4,-6.4,z+1.0),(.1,0,z+.55),28)])
    etiket("WATER",(0,-.62,-6.2),.16,.55,"b","mm"); etiket("AIR",(3.0,0,z+2.2),.70,1,"a","mm"); etiket("POOL",(0,-.62,z-.95),.70,1,"b","mm")
@sahne
def saft3():
    baca_set(); T.ust(); fon(); z=T.ZT; kova(0,.50,[(0,-6.5),(.40,z+.9),(.50,z-.72),(.62,z-.75),(.70,z+.1),(1,-6.0)],[(0,30),(.50,30),(.62,0),(1,0)])
    T.kamera([(0,(1.4,-6.4,z+1.0),(.1,0,z+.55),28),(.6,(1.0,-5.6,z+.75),(.1,0,z+.25),28),(1,(-1.8,-15,z+3.8),(0,0,z+3.4),29)])
    etiket("AIR PUSHES DOWN",(2.0,0,z+1.15),.08,.40,"a"); etiket("WATER STAYS UP",(1.5,-.6,-5.4),.72,1,"b")
# ================= 7 kazalar
@sahne
def patlama2():
    bk(); T.oda(isci=[]); fon(); z=T.ZT; su_kutu(T.XS+.02,T.XG-.02,z-1.2,[(0,z-1.1),(.04,z-.5),(.30,z+1.15),(.5,z+1.3),(1,z+1.25)])
    for l in bpy.data.lights:
        if l.type=="POINT" and l.energy>10:
            l.animation_data_clear(); g=l.energy; s=R.uniform(.05,.25)
            for a,k in((0,1),(s,1),(s+.01,.1),(s+.03,.8),(s+.05,.25),(1,.35)): l.energy=g*k; l.keyframe_insert("energy",frame=1+a*(N-1))
    k=T.kamera([(0,(-6,-3.2,z+1.7),(-9,3.2,z+1.0),24),(.5,(-4,-5,z+2.0),(-4,3.2,z+1.5),25),(1,(-1,-15,z+4),(0,0,z+3.4),28)])
    for f in range(1,N+1):   # sarsıntı
        a=.22*math.exp(-f/FPS/1.1); k.delta_location=(a*noise.noise(V((f*.9,0,0))),0,a*noise.noise(V((f*.9,7,0)))); k.keyframe_insert("delta_location",frame=f)
def yangin_ekle(cx,cz,anah,cy=.0):
    """kereste malzemelerine gürültülü köz: yarıçap anahtarları (0..1, r)."""
    for m in(T.KERES,T.UC,T.KOYU):
        n=m.node_tree.nodes; l=m.node_tree.links; b=n["Principled BSDF"]; g=n.new("ShaderNodeNewGeometry"); s=n.new("ShaderNodeVectorMath"); s.operation="SUBTRACT"; s.inputs[1].default_value=(cx,cy,cz); l.new(g.outputs["Position"],s.inputs[0]); q=n.new("ShaderNodeVectorMath"); q.operation="MULTIPLY"; q.inputs[1].default_value=(.55,.35,1); l.new(s.outputs[0],q.inputs[0]); u=n.new("ShaderNodeVectorMath"); u.operation="LENGTH"; l.new(q.outputs[0],u.inputs[0])
        z=n.new("ShaderNodeTexNoise"); z.noise_dimensions="4D"; z.inputs["Scale"].default_value=2.6; z.inputs["Detail"].default_value=7; z.inputs["Roughness"].default_value=.68; l.new(g.outputs["Position"],z.inputs["Vector"])
        for f,w in((1,0),(N,N/FPS*.55)): z.inputs["W"].default_value=w; z.inputs["W"].keyframe_insert("default_value",frame=f)
        a=n.new("ShaderNodeMath"); a.operation="SUBTRACT"
        for k,r in anah: a.inputs[0].default_value=r; a.inputs[0].keyframe_insert("default_value",frame=1+k*(N-1))
        l.new(u.outputs["Value"],a.inputs[1]); c=n.new("ShaderNodeMath"); c.operation="MULTIPLY_ADD"; l.new(z.outputs["Fac"],c.inputs[0]); c.inputs[1].default_value=3.9; mn=n.new("ShaderNodeMath"); mn.operation="MINIMUM"; mn.inputs[1].default_value=.42; l.new(a.outputs[0],mn.inputs[0]); l.new(mn.outputs[0],c.inputs[2]); e=n.new("ShaderNodeMapRange"); e.inputs[1].default_value=2.05; e.inputs[2].default_value=3.25; e.inputs[4].default_value=1; l.new(c.outputs[0],e.inputs[0])
        r=n.new("ShaderNodeValToRGB"); p=r.color_ramp.elements; p[0].color=(0,0,0,1); p[1].color=(1,.27,.018,1); o=p.new(.5); o.color=(.50,.035,.001,1); l.new(e.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs["Emission Color"]); nx=n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["True Normal"],nx.inputs[0]); lt=n.new("ShaderNodeMath"); lt.operation="LESS_THAN"; lt.inputs[1].default_value=-.5; l.new(nx.outputs[1],lt.inputs[0]); ks=n.new("ShaderNodeMath"); ks.operation="LESS_THAN"; ks.inputs[1].default_value=.12; py=n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"],py.inputs[0]); l.new(py.outputs[1],ks.inputs[0]); cp=n.new("ShaderNodeMath"); cp.operation="MULTIPLY"; l.new(lt.outputs[0],cp.inputs[0]); l.new(ks.outputs[0],cp.inputs[1]); gc=n.new("ShaderNodeMath"); gc.operation="MULTIPLY"; gc.inputs[1].default_value=1.45; l.new(cp.outputs[0],gc.inputs[0]); l.new(gc.outputs[0],b.inputs["Emission Strength"])   # yalnız kesit yüzünde görünür
@sahne
def yangin1():
    bk(); T.oda(isci=[("a",2.6,2.95,.12,"kaz",.3,.95,1.03),("c",-5.9,4.3,.55,"kaz",1.6,1.05,1.02)]); fon(); z=T.ZT; t=T.TAV
    e=poz.model("wooden_crate_02"); e.location=(-2.75,2.05,z-.02); e.rotation_euler=(0,0,.2); e.scale=(1.1,1.1,1.35); zk=z+.60
    kk,A_,al_=poz.kur("d",(-2.75,2.05,zk),.35,"dur",0,1,kareler=range(1,N+1),boy=1.04,eller={"l":(V((.20,-.30,1.88)),V((1,0,0)))}); bpy.context.view_layer.update(); w_=kk.matrix_world@V((.20,-.33,1.90)); mumcuk(*w_)
    yangin_ekle(w_.x,t+.6,[(0,-3),(.38,-2.2),(1,1.7)]); i=T.isik((w_.x,1.2,t-.15),0,(1,.42,.12),.3)
    for a,g in((0,0),(.35,6),(.6,45),(1,25)): i.data.energy=g; i.data.keyframe_insert("energy",frame=1+a*(N-1))
    T.kamera([(0,(-1.5,-.5,z+1.95),(-2.6,1.9,z+2.25),36),(.40,(-1.9,-2.6,z+2.35),(-2.6,1.6,t-.1),31),(1,(-1.6,-10.5,t+1.9),(-1.8,0,t+1.9),29)])
@sahne
def yangin2():
    bk(); C=T.oda(isci=[("b",-3.2,1.5,.1,"matkap",0,1,1.05),("a",-.9,1.9,-.3,"matkap",.9,.95,1.03),("d",.9,2.6,.4,"tut",0,1,1.04),("c",-5.6,2.4,.55,"matkap",1.6,1.05,1.02)]); fon(); z=T.ZT; t=T.TAV
    yangin_ekle(-2.0,t+1.0,[(0,1.5),(1,2.5)]); 
    kz=T.duz("kozdelik",(1,.30,.03),.5,0,9); kz.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,.26,.02,1)
    for x_,y_ in((-3.62,1.12),(-3.1,1.35),(-2.55,1.05),(-1.15,1.52),(-.7,1.2),(-1.75,1.7),(-2.2,2.3),(-5.3,2.02),(-3.9,2.2)): bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,location=(x_,y_,t+.012)); bpy.context.object.data.materials.append(kz); T.isik((x_,y_,t-.07),5,(1,.36,.08),.03,titre=.6)
    T.isik((-2.2,1.3,z+1.0),20,(1,.60,.32),.4)
    d=bpy.data.materials["nem"].node_tree.nodes["Volume Scatter"].inputs["Density"]; d.default_value=.045
    T.kesmeler([(0,[(0,(-1.6,-2.3,z+1.2),(-2.4,2.2,z+1.95),28),(1,(-2.4,-1.9,z+1.2),(-2.8,2.2,z+2.05),28)],None),(.50,[(0,(1.5,-9.8,t+1.5),(-1,0,t+1.4),29),(1,(-.5,-12.5,t+.9),(-1,0,t+.8),29)],None)])
@sahne
def yangin3():
    bk(); T.oda(isci=[]); T.ust(); fon(); z=T.ZT; t=T.TAV; yangin_ekle(-2.0,t+1.0,[(0,2.5),(.50,2.3),(.92,-3.5),(1,-4)])
    su_kutu(T.XS+.02,T.XG-.02,z-1.2,[(0,z-.6),(.55,t-.02),(1,t-.02)])
    for m_ in bpy.data.materials:
        if m_.name.startswith("alev"):
            q_=m_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; v_=q_.default_value
            for a,k in((0,1),(.30,.9),(.42,0)): q_.default_value=v_*k; q_.keyframe_insert("default_value",frame=1+a*(N-1))
    for l in list(bpy.data.lights):
        if l.type=="POINT":
            l.animation_data_clear(); g=l.energy
            for a,k in((0,1),(.30,.8),(.42,0),(1,0)): l.energy=g*k; l.keyframe_insert("energy",frame=1+a*(N-1))
    T.kamera([(0,(-1,-9,t+.6),(-1,0,t+.2),28),(1,(0,-25,-4.4),(0,0,-6.4),29)])
# ================= 8-10 New York
@sahne
def ny_kutu():
    ny(); T.oda(); T.ust(); fon(); T.kamera([(0,(-6,-33,-5.0),(-2,0,-7.5),30),(1,(1,-30,-15.5),(.5,0,-17.0),30)])
    etiket("22 LAYERS OF TIMBER",(-13.2,0,T.TUST-.6),.52,1,"b"); etiket("IRON LINING",(-2,0,T.ZT-1.3),.70,1,"a","mm")
@sahne
def derin():
    ny(); T.oda(); T.ust(); fon(); z=T.ZT; T.kamera([(0,(3,-22,-3),(1,0,-4.5),29),(.55,(1.5,-15,z+3.6),(.4,0,z+3.0),28),(1,(.9,-4.2,z+1.4),(.8,3.6,z+1.25),29)])
@sahne
def karar():
    ny(); T.oda(isci=[("e",.55,2.9,.15,"dur",0,1,1.03),("d",2.0,4.2,-.4,"tut",.3,1,1.04),("b",-1.9,4.9,.7,"dur",1.,1,1.05),("c",-3.6,3.9,.9,"dur",2.,1,1.02),("a",3.9,5.3,-.8,"dur",3.,1,1.03)]); fon(); z=T.ZT
    T.kesmeler([(0,[(0,(1.35,1.15,z+.42),(.55,2.85,z+.10),34),(1,(1.2,1.0,z+.50),(.55,2.85,z+.22),34)],None),(.42,[(0,(.1,-1.6,z+1.55),(.6,3.3,z+1.35),32),(1,(.35,.3,z+1.62),(.58,3.1,z+1.50),36)],(.55,2.85,z+1.6))])
@sahne
def beton():
    ny(); T.oda(isci=[]); T.ust(); fon(); z=T.ZT
    q=T.jeoloji("beton",(.17,.165,.155),(.24,.235,.22),(.32,.31,.29),katman=.9,egim=0,cakil=.30,isima=.16)
    o=su_kutu(T.XS+.02,T.XG-.02,z-1.,[(0,z-.5),(.12,z+.05),(.80,T.TAV-.01),(1,T.TAV-.01)]); o.data.materials[0]=q; o.data.materials[1]=q
    T.kamera([(0,(2,-10,z+2.2),(1,0,z+1.7),28),(1,(0,-22,z+5.6),(0,0,z+4.9),29)]); etiket("CONCRETE",(0,-.1,z+1.4),.70,1,"b","mm")
# ================= dış mekân
SABAH=dict(gok=((.0,(.86,.62,.42)),(.10,(.55,.56,.58)),(.5,(.13,.24,.42))),guc=.95,gunes=(4.2,(1,.80,.60),62,-60))
AKSAM=dict(gok=((.0,(.95,.42,.16)),(.12,(.50,.30,.27)),(.5,(.045,.09,.19))),guc=.9,gunes=(3.2,(1,.58,.32),74,-60))
GECE=dict(gok=((.0,(.07,.065,.11)),(.12,(.022,.03,.065)),(.5,(.006,.010,.026))),guc=1.,gunes=(.35,(.55,.68,1),50,-60))
def dis(hv=SABAH,isikli=.10,filo=True):
    T.ayar("ny",N); T.nehir_genis(**hv); T.kiyilar(isikli=isikli)
    if filo:
        for x,y,yon,v,tur in((-120,-190,.08,5,"v"),(95,-60,3.05,5,"v"),(-60,150,1.4,2.2,"y"),(40,-330,1.65,2.0,"y"),(150,260,-1.5,2.4,"y"),(-150,420,1.5,2,"y"),(10,560,-1.7,2,"y")):
            o=(T.vapur if tur=="v" else T.yelkenli)(x,y,yon) if tur=="v" else T.yelkenli(x,y,1.,yon); d=V((math.cos(yon),math.sin(yon),0))
            o.location=V((x,y,0)); o.keyframe_insert("location",frame=1); o.location=V((x,y,0))+d*v*SN; o.keyframe_insert("location",frame=N)
            if tur=="v": T.duman(o,(-10,0,20),17,3.4)
@sahne
def nehir():
    dis(); T.kamera([(0,(-40,-430,26),(-10,0,6),30),(1,(20,-300,40),(5,60,4),30)],f=22,el=.2)
    etiket("NEW YORK",(-330,40,34),.18,1,"b","mm"); etiket("BROOKLYN",(330,40,34),.24,1,"b","mm")
def hayal_mat(a0=.0,a1=.30,b0=0.,b1=1.):
    m=bpy.data.materials.new("hayal"); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); e=n.new("ShaderNodeEmission"); e.inputs[0].default_value=(.45,.82,1,1); e.inputs[1].default_value=1.5; t=n.new("ShaderNodeBsdfTransparent"); x=n.new("ShaderNodeMixShader"); lw=n.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.35; mr=n.new("ShaderNodeMapRange"); mr.inputs[3].default_value=.10; mr.inputs[4].default_value=.75; l.new(lw.outputs["Facing"],mr.inputs[0]); k=n.new("ShaderNodeMath"); k.operation="MULTIPLY"; l.new(mr.outputs[0],k.inputs[0])
    for f,v in((a0,b0),(a1,b1)): k.inputs[1].default_value=v; k.inputs[1].keyframe_insert("default_value",frame=1+f*(N-1))
    l.new(k.outputs[0],x.inputs[0]); l.new(t.outputs[0],x.inputs[1]); l.new(e.outputs[0],x.inputs[2]); o=n.new("ShaderNodeOutputMaterial"); l.new(x.outputs[0],o.inputs[0]); return m
@sahne
def kopru_hayal():
    dis(); m=hayal_mat(.03,.34); T.kopru(m); m2=hayal_mat(.18,.5); T.kule(-T.KX,hayal=m2); T.kule(T.KX,hayal=m2)
    T.kamera([(0,(20,-300,40),(5,60,4),30),(.55,(4,-520,72),(0,0,44),29),(1,(-8,-640,88),(0,0,42),30)],f=22,el=.2)
    etiket("1,595 ft  /  486 m",(0,0,30),.40,1,"a","mm"); etiket("276 ft  /  84 m",(-T.KX,-21,92),.62,1,"a","mm")
@sahne
def kopru_yuk():
    ny(); T.su(); T.ust(); fon()
    T.izgara("dis",lambda u,v:(-60+u*120,.02+.06*noise.noise(V((u*30,v*30,2))),(T.YAT+.5*noise.noise(V((-6+u*8,0,5))))*(1-v)-52*v),260,160,T.KESIT2); T.izgara("yatak",lambda u,v:(-60+u*120,.02+v*60,T.YAT+.5*noise.noise(V((-6+u*8,v*6,5)))),160,60,T.KESIT2)
    e=poz.bos("agir"); e.rotation_mode="XYZ"; n0=set(bpy.data.objects); T.TUST=T.YAT-.4; T.KUL=11.; T.tas()
    for o in set(bpy.data.objects)-n0: o.parent=e; o.location.z-=T.YAT; o.location.y-=.12
    for o in bpy.data.objects:
        if o.name.startswith("direk") : o.hide_render=True
    for a,z,r in((0,T.YAT,0),(.10,T.YAT,0),(.50,T.YAT-3.2,-.075),(1,T.YAT-3.6,-.085)): e.location=(0,0,z); e.rotation_euler=(0,r,0); e.keyframe_insert("location",frame=1+a*(N-1)); e.keyframe_insert("rotation_euler",frame=1+a*(N-1))
    # sert zemin katmanı
    m=T.anakaya(); T.izgara("kaya",lambda u,v:(-60+u*120,-.30+.10*noise.noise(V((u*20,v*20,8))),(-32.4+1.6*noise.noise(V((u*7,0,8))))*(1-v)-52*v),260,80,m)
    T.kamera([(0,(-5,-36,-1),(0,0,-3.5),30),(.45,(-3,-31,-7),(0,0,-8.5),30),(1,(2,-44,-22),(0,0,-23.0),30)]); etiket("MUD AND SAND",(0,0,-23),.55,1,"b","mm"); etiket("HARD GROUND",(0,-.2,-36),.70,1,"a","mm")
def tersane(kay):
    T.ayar("bk",N); T.nehir_genis(**SABAH); T.kiyilar(isikli=.04,bos=70); d=T.duz("kizak",(.20,.13,.08),.8); E=.075; e=poz.bos("kz"); e.rotation_mode="XYZ"
    # rampa: -x yönünde nehre iner
    for y in(-12,-4,4,12): T.kutu(0,150,y-.7,y+.7,-.9,0,d,.02).parent=e
    for i in range(38): T.kutu(i*4,i*4+.6,-15,15,-1.5,-.9,d,.02).parent=e
    e.location=(232,0,-2.6); e.rotation_euler=(0,-E,0); T.izgara("toprak",lambda u,v:(250+u*160,-60+v*120,-1.6+u*160*E-1.2+.3*noise.noise(V((u*30,v*30,0)))),80,60,T.KESIT)
    k=T.keson_dis(); k.rotation_mode="XYZ"
    for f in range(1,N+1):
        s=kay((f-1)/(N-1)); x=300-s; z=-2.6+(x-232)*E+.15; yuz=-1.75
        if x-20<232: q=soz((252-x)/55); z=z*(1-q)+yuz*q; r=-E*(1-q)+.05*math.sin(f/FPS*1.6)*q*math.exp(-q*1.2)
        else: r=-E
        k.location=(x,0,z); k.rotation_euler=(0,r,0); k.keyframe_insert("location",frame=f); k.keyframe_insert("rotation_euler",frame=f)
    return k
@sahne
def kutu():
    T.ayar("bk",N); T.nehir_genis(**SABAH); T.kiyilar(isikli=.04,bos=70); k=T.keson_dis(290,0,9.2); T.izgara("toprak",lambda u,v:(272+u*160,-80+v*160,2.5+.25*noise.noise(V((u*30,v*30,0)))),80,60,T.KESIT); d=T.duz("destek",(.20,.13,.08),.8)
    for x in(268,281,299,312):
        for y in(-13,13): [T.kutu(x-(.95 if q%2 else .8),x+(.95 if q%2 else .8),y-(.8 if q%2 else .95),y+(.8 if q%2 else .95),2.3+q*.4,2.68+q*.4,T.KERES,.02) for q in range(17)]
    T.isik((290,0,6),2600,(1,.86,.7),1.5)
    for ad,x,y,yon in(("a",273,-19,.5),("d",276,-20.5,-.3),("c",302,-18.5,-.6)): poz.kur(ad,(x,y,2.55),yon,"dur",x*.3,1,kareler=range(1,N+1))
    T.kamera([(0,(270,-31,3.4),(289,0,9.6),24),(.5,(280,-40,5.5),(290,0,10.2),26),(1,(262,-56,24),(289,0,9),30)],f=22)
    etiket("168 ft  /  51 m",(290,-15.5,15.4),.40,.92,"a","mm"); etiket("NO BOTTOM",(290,-12,6.2),.12,.38,"a","mm")
@sahne
def kizak():
    k=tersane(lambda t:120*soz(t/.98)**1.75); m=T.duz("kopuk",(.80,.86,.88),.6); L=T.R
    t0=SN*.40
    for n_,b0,b1,vz in((60000,.010,.040,1.),(16000,.03,.075,.6)):   # ön kenar suya girince iki yana ve ileri sıçrama
        P=[];Q=[];TT=[]
        for _ in range(n_):
            q=L.random(); y=L.uniform(-16,16); yan=L.random()<.45; y=math.copysign(15.8,y) if yan else y
            tq=.47+q*.33; P.append((274.4-120*soz(tq/.98)**1.75+(L.uniform(-.8,0) if not yan else L.uniform(0,max(.5,min(26,q*40)))),y,-.2)); TT.append(tq*SN+L.random()*.10); g=(1-.55*q)*vz
            vk=120*1.75/.98*soz(tq/.98)**.75/SN; Q.append((-vk*L.uniform(.92,1.25) if not yan else L.uniform(-3,1),(math.copysign(1,y)*L.uniform(1.5,7)*g if yan else L.uniform(-1.5,1.5)),L.uniform(1.5,9.5)*g))
        T.sacma(P,Q,TT,[L.uniform(b0,b1) for _ in P],m,taban=-1.)
    T.kamera([(0,(236,-62,13),(292,0,4),30),(1,(182,-74,17),(208,0,1.5),30)],f=22,el=.08)
@sahne
def tas_diz():
    T.ayar("bk",N); T.nehir_genis(**SABAH); T.kiyilar(isikli=.04,bos=60); x0=205; k=T.keson_dis(x0,0,-3.9); d=T.duz("direk",(.15,.10,.06),.8)
    r=T.R
    for i in range(6):
        for s in range(3):
            y=-9+i*3.1
            for j in range(12):
                x=x0-15+j*2.5+(s%2)*1.1
                if s==2 and (j>5 or i<2): continue
                T.kutu(x,x+2.42,y,y+3.02,.55+s*.95,1.46+s*.95,T.TAS,.04)
    for yy in(-13.6,13.6): T.silindir((x0+4,yy,.5),(x0+4,yy,17),.3,d); T.silindir((x0+4,yy,1.4),(x0-5.5,yy*.55,14),.2,d); T.silindir((x0+4,yy,17),(x0-5.5,yy*.55,14),.045,d,6)
    b=poz.bos("blok"); T.kutu(-1.2,1.2,-1.5,1.5,-.46,.46,T.TAS,.04).parent=b; T.silindir((0,0,.46),(0,0,13),.04,d,6).parent=b; b.location=(x0-5.5,-7.5,8); anahtar(b,"location",[(0,V((x0-5.5,-7.5,7.2))),(.85,V((x0-5.5,-7.5,3.1))),(1,V((x0-5.5,-7.5,2.95)))])
    for ad,x,y,yon,h_ in(("a",-2.6,-8.4,1.6,"dur"),("c",-8.6,-9.2,-1.5,"dur"),("b",1.6,-7.6,1.9,"dur"),("d",-5.2,-3.9,0,"tut"),("a",7,-10.6,.4,"kazma")): poz.kur(ad,(x0+x,y,2.42 if h_!="kazma" and x>-9 and y>-9.3 else .52+(1.9 if x<0 else 0)),yon,h_,x,1,kareler=range(1,N+1))
    T.kamera([(0,(x0-20,-29,8.5),(x0-3,-4,2.4),32),(1,(x0-15,-22,6.2),(x0-4.4,-5.5,2.8),34)],f=11)
# ================= 2 bardak
def saydam(ad,renk,alfa,isima=0.,kenar=None):
    """kırılmasız saydam malzeme; kenar verilirse kenara doğru (Facing) yoğunlaşır."""
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); t=n.new("ShaderNodeBsdfTransparent"); e=n.new("ShaderNodeEmission"); e.inputs[0].default_value=(*renk,1); e.inputs[1].default_value=isima; x=n.new("ShaderNodeMixShader"); x.inputs[0].default_value=alfa
    if kenar is not None: lw=n.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; p=n.new("ShaderNodeMath"); p.operation="POWER"; p.inputs[1].default_value=3.2; l.new(lw.outputs["Facing"],p.inputs[0]); r=n.new("ShaderNodeMapRange"); r.inputs[3].default_value=alfa; r.inputs[4].default_value=kenar; l.new(p.outputs[0],r.inputs[0]); l.new(r.outputs[0],x.inputs[0])
    l.new(t.outputs[0],x.inputs[1]); l.new(e.outputs[0],x.inputs[2]); o=n.new("ShaderNodeOutputMaterial"); l.new(x.outputs[0],o.inputs[0]); return m
SUZ=.70   # akvaryum su seviyesi
def tezgah():
    T.ayar("bk",N); m=T.doku("dark_wooden_planks#masa",.55,(.75,.6,.48),kabart=.3); T.kutu(-3,3,-1,3,-.1,0,m,.01); T.duz_dunya((.010,.014,.019),1.)
    # arka yüz: içinden ışık geçen su, üstte aydınlık altta koyu, hafif dalgalı ışık ağı
    q=bpy.data.materials.new("arkasu"); q.use_nodes=True; n=q.node_tree.nodes; l=q.node_tree.links; n.clear(); g=n.new("ShaderNodeNewGeometry"); sx=n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"],sx.inputs[0]); r=n.new("ShaderNodeMapRange"); r.inputs[2].default_value=SUZ; l.new(sx.outputs[2],r.inputs[0]); c=n.new("ShaderNodeValToRGB"); c.color_ramp.elements[0].color=(.004,.035,.045,1); c.color_ramp.elements[1].color=(.045,.24,.27,1); l.new(r.outputs[0],c.inputs[0])
    v=n.new("ShaderNodeTexVoronoi"); v.voronoi_dimensions="4D"; v.feature="SMOOTH_F1"; v.inputs["Scale"].default_value=7; l.new(g.outputs["Position"],v.inputs["Vector"])
    for f in(1,N): v.inputs["W"].default_value=f/FPS*.35; v.inputs["W"].keyframe_insert("default_value",frame=f)
    w=n.new("ShaderNodeMath"); w.operation="POWER"; w.inputs[1].default_value=2.5; l.new(v.outputs["Distance"],w.inputs[0]); w2=n.new("ShaderNodeMath"); w2.operation="MULTIPLY_ADD"; w2.inputs[1].default_value=1.3; w2.inputs[2].default_value=.85; l.new(w.outputs[0],w2.inputs[0]); e=n.new("ShaderNodeEmission"); l.new(c.outputs[0],e.inputs[0]); l.new(w2.outputs[0],e.inputs[1]); o=n.new("ShaderNodeOutputMaterial"); l.new(e.outputs[0],o.inputs[0])
    T.izgara("arka",lambda u,v:(-.62+u*1.24,.815,.004+v*(SUZ-.004)),2,2,q); on=saydam("onsu",(.03,.17,.19),.16,1.)
    T.izgara("on",lambda u,v:(-.62+u*1.24,.125,.004+v*(SUZ-.004)),2,2,on)
    y=T.duz("yuzey",(.03,.16,.18),.06); b=y.node_tree.nodes["Principled BSDF"]; b.inputs["Alpha"].default_value=.55; b.inputs["Emission Color"].default_value=(.10,.42,.46,1); b.inputs["Emission Strength"].default_value=.35; nz=y.node_tree.nodes.new("ShaderNodeTexNoise"); nz.noise_dimensions="4D"; nz.inputs["Scale"].default_value=11; bu=y.node_tree.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.25; bu.inputs["Distance"].default_value=.02; y.node_tree.links.new(nz.outputs["Fac"],bu.inputs["Height"]); y.node_tree.links.new(bu.outputs[0],b.inputs["Normal"])
    for f in(1,N): nz.inputs["W"].default_value=f/FPS*.6; nz.inputs["W"].keyframe_insert("default_value",frame=f)
    T.izgara("yuzey",lambda u,v:(-.62+u*1.24,.125+v*.69,SUZ),2,2,y); hat=saydam("hat",(.55,.95,1),.75,1.1); T.kutu(-.62,.62,.121,.124,SUZ-.002,SUZ+.002,hat,0)
    k=T.duz("cerceve",(.42,.26,.09),.3,1)
    for x in(-.64,.64):
        for yy in(.10,.84): T.kutu(x-.012,x+.012,yy-.012,yy+.012,0,.86,k,.003)
    for z in(.006,.86):
        for yy in(.10,.84): T.kutu(-.65,.65,yy-.012,yy+.012,z-.012,z+.012,k,.003)
        for x in(-.64,.64): T.kutu(x-.012,x+.012,.10,.84,z-.012,z+.012,k,.003)
    for a in(T.alan((-1.6,-.6,1.9),(0,.45,.45),46,.7,(1,.82,.60)),T.alan((1.7,.0,1.5),(0,.45,.45),30,.8,(.60,.80,1)),T.alan((0,.46,2.3),(0,.46,.4),24,.5,(.85,.97,1))): a.visible_camera=False
def bardak(yolz,sev):
    """ters bardak; sev: içeri giren suyun oranı (0..1). Hava cebi sıcak-aydınlık, içerideki su dışarıyla aynı mavi."""
    e=poz.bos("bardak"); e.location=(0,.46,.4); r,h_=.135,.30
    g=saydam("bardakcam",(.80,1,.98),.025,1.15,.85); T.torna("cam",[(r*1.03,0),(r*.93,h_),(r*.9,h_+.012),(.0001,h_+.014)],g).parent=e
    pr=bpy.data.materials.new("camyansi"); pr.use_nodes=True; b=pr.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(0,0,0,1); b.inputs["Roughness"].default_value=.05; b.inputs["Specular IOR Level"].default_value=1.; b.inputs["Alpha"].default_value=.10; T.torna("cam2",[(r*1.035,0),(r*.935,h_),(r*.9,h_+.016)],pr).parent=e
    hv=saydam("hava",(1,.80,.52),.10,.42,.30); a=T.torna("hava",[(r*.995,0),(r*.90,1),(.0001,1)],hv); a.parent=e
    yz=saydam("icyuz",(.45,.92,.98),.62,.95); d=T.torna("icyuz",[(.0001,0),(r,0)],yz); d.parent=e; hk=saydam("ichalka",(.85,1,1),1.,1.8); bpy.ops.mesh.primitive_torus_add(major_radius=r*.99,minor_radius=.0016,major_segments=128); i=bpy.context.object; i.data.materials.append(hk); i.parent=e
    kn=saydam("rim",(.8,.97,1),1.,1.3); bpy.ops.mesh.primitive_torus_add(major_radius=r*1.035,minor_radius=.0018,major_segments=128); q=bpy.context.object; q.data.materials.append(kn); q.parent=e
    mt=T.doku("dark_wooden_planks#mantar",.06,(2.6,1.9,1.2),kabart=.4); c=T.torna("mantar",[(.0001,-.012),(.017,-.012),(.021,.016),(.0001,.016)],mt,32); c.parent=e; c.rotation_mode="XYZ"
    for f in range(1,N+1):
        t=(f-1)/(N-1); e.location.z=T.yol([p[0] for p in yolz],[p[1] for p in yolz],t); e.keyframe_insert("location",frame=f)
        s=T.yol([p[0] for p in sev],[p[1] for p in sev],t); z=s*h_; suda=max(0,min(1,(SUZ+.004-e.location.z)/.004)); a.location.z=z; a.scale=(1,1,(1-s)*(h_-.004)); a.keyframe_insert("location",frame=f); a.keyframe_insert("scale",frame=f)
        w=.0012*noise.noise(V((f*.09,0,0)))
        for o in(d,i): o.location.z=z+w; k=(1-.09*s)*suda; o.scale=(k or .0001,k or .0001,1); o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
        # mantar: su yüzeyinde bekler, bardak üstüne kapanınca içindeki yüzeyle iner
        c.location=(.035,-.03,max(z,min(SUZ-e.location.z,9) if not suda else z)+.004+w); c.rotation_euler=(.10*noise.noise(V((f*.05,0,3))),.12*noise.noise(V((f*.05,4,0))),.6); c.keyframe_insert("location",frame=f); c.keyframe_insert("rotation_euler",frame=f)
    return e
@sahne
def bardak1():
    tezgah(); bardak([(0,1.02),(.30,.98),(.92,.42),(1,.41)],[(0,0),(.62,0),(1,.04)]); T.kamera([(0,(-.35,-1.45,.98),(0,.46,.72),42),(1,(.05,-1.25,.62),(0,.46,.50),44)],f=6,el=.006)
@sahne
def bardak2():
    tezgah(); e=bardak([(0,.41),(1,.37)],[(0,.04),(1,.05)]); T.kamera([(0,(.05,-1.25,.62),(0,.46,.50),44),(1,(.22,-.72,.50),(0,.46,.49),46)],f=6,el=.006); etiket("AIR",(0,.46,.56),.22,1,"a","mm"); etiket("WATER",(.42,.4,.32),.30,1,"b","mm")
@sahne
def bardak3():
    tezgah(); bardak([(0,.37),(.15,.37),(.85,.07),(1,.06)],[(0,.05),(.15,.05),(.9,.33),(1,.34)]); T.kamera([(0,(.22,-.72,.50),(0,.46,.49),46),(1,(-.12,-.70,.27),(0,.46,.20),46)],f=6,el=.006)
@sahne
def bardak4():
    tezgah(); bardak([(0,.06),(1,.06)],[(0,.34),(.15,.34),(.78,.0),(1,.0)]); m=saydam("kabarcik",(.8,1,1),.12,1.2,.95); r=T.R; b=T.duz("hortum",(.10,.05,.035),.5)
    T.silindir((.0,.46,.02),(.0,.46,.20),.007,b,16); T.silindir((.0,.46,.02),(.50,.46,.02),.007,b,16); T.silindir((.50,.46,.02),(.50,.46,1.4),.007,b,16)
    P=[(r.uniform(-.008,.008),.46+r.uniform(-.008,.008),.20) for _ in range(60)]; T.sacma(P,[(r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(.10,.22)) for _ in P],[r.uniform(-1,SN*.7) for _ in P],[r.uniform(.003,.008) for _ in P],m,g=0,omur=.7)
    P=[(.14*math.cos(i),.46+.14*math.sin(i),.06) for i in range(90)]; T.sacma(P,[(r.uniform(-.02,.02),r.uniform(-.02,.02),r.uniform(.22,.40)) for _ in P],[SN*.80+r.uniform(0,2) for _ in P],[r.uniform(.003,.009) for _ in P],m,g=0,omur=1.5)
    T.kamera([(0,(-.12,-.70,.27),(0,.46,.20),46),(1,(.02,-.62,.24),(0,.46,.18),46)],f=6,el=.006); etiket("AIR IN",(.53,.46,.60),.18,.8,"a","lm")
@sahne
def bardak5():
    tezgah(); bardak([(0,.06),(1,.06)],[(0,0),(1,0)]); r=T.R
    T.kamera([(0,(.30,-.40,.20),(0,.46,.12),50),(1,(.06,-.22,.10),(0,.46,.075),50)],f=5,el=.004); etiket("A FLOOR OF AIR",(0,.33,.045),.45,1,"a","mm")
# ================= 4 hava kilidi
def kilit(ustac,altac,buhar=None):
    """kesilmiş demir silindir: üst kapak yukarı, alt kapak aşağı açılır; içinde üç işçi. Zemin z=0, tavan 2.35."""
    T.ayar("bk",N); T.duz_dunya((.006,.008,.011),1.); import bmesh; D=T.doku("rusty_metal_02#kilit",1.4,(.50,.47,.45),kabart=.35); r=1.25
    def yarim(z0,z1,rr,kal):
        bpy.ops.mesh.primitive_cylinder_add(radius=rr,depth=z1-z0,vertices=96,end_fill_type="NOTHING"); o=bpy.context.object; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,0),plane_no=(0,-1,0),clear_outer=True); b.to_mesh(o.data); b.free(); o.location=(0,0,(z0+z1)/2); o.data.materials.append(D); q=o.modifiers.new("k","SOLIDIFY"); q.thickness=kal; q.offset=1; bpy.ops.object.shade_smooth(); return o
    yarim(0,2.35,r,.05); yarim(2.35,6,.55,.04); yarim(-6,0,.55,.04)
    for z in(.0,2.35):   # kat plakaları, ortada delik
        me=bpy.data.meshes.new("p"); k=48; v=[];f=[]
        for i in range(k+1): a=math.pi*i/k; v+=[(.5*math.cos(a),.5*math.sin(a),z),((r+.05)*math.cos(a),(r+.05)*math.sin(a),z)]
        for i in range(k): f.append((2*i,2*i+1,2*i+3,2*i+2))
        me.from_pydata(v,[],f); me.materials.append(D); o=bpy.data.objects.new("p",me); T.COL.objects.link(o); q=o.modifiers.new("k","SOLIDIFY"); q.thickness=.06; q.offset=0
    for z in(.12,.8,1.55,2.23):
        for i in range(25): a=math.pi*(i+.5)/25; bpy.ops.mesh.primitive_uv_sphere_add(radius=.022,segments=10,ring_count=6,location=((r-.01)*math.cos(a),(r-.01)*math.sin(a),z)); bpy.context.object.data.materials.append(D)
    KP=[]
    for z,yon,an in((2.40,1,ustac),(-.05,-1,altac)):
        e=poz.bos("kapak"); e.rotation_mode="XYZ"; e.location=(-.52,.02,z); bpy.ops.mesh.primitive_cylinder_add(radius=.55,depth=.06,location=(.52,0,0),vertices=64); o=bpy.context.object; o.data.materials.append(D); o.parent=e; o.modifiers.new("b","BEVEL").width=.01
        bpy.ops.mesh.primitive_torus_add(major_radius=.17,minor_radius=.018,location=(.52,0,.10*yon)); o=bpy.context.object; o.data.materials.append(D); o.parent=e; bpy.ops.mesh.primitive_cylinder_add(radius=.03,depth=.12,location=(.52,0,.06*yon)); o=bpy.context.object; o.data.materials.append(D); o.parent=e
        for a,g in an: e.rotation_euler=(0,-yon*math.radians(g),0); e.keyframe_insert("rotation_euler",frame=1+a*(N-1))
        KP.append(e)
    # çevre: taş ve kereste kesiti
    z=-6.
    while z<6: 
        M_=T.TAS if z>-1.6 else T.KERES; h_=.62 if z>-1.6 else .305
        for s in(-1,1):
            i0=(r+.10) if -.05<z+h_ and z<2.4 else .62; x=i0
            while x<7: u=T.R.uniform(1.0,1.6) if M_ is T.TAS else (.305 if round(z/.305)%2 else 4); T.kutu(min(s*x,s*(x+u-.012)),max(s*x,s*(x+u-.012)),T.R.uniform(-.02,.02),1.4,z,z+h_-.012,M_,.02,uc=T.UC if M_ is T.KERES and u<1 else None); x+=u
        z+=h_
    for zz in range(-18,20):
        q=zz*.32
        if q<-.2 or q>2.5: T.silindir((-.20,.42,q),(.20,.42,q),.016,D,8)
    for s in(-1,1): T.silindir((s*.2,.42,-6),(s*.2,.42,-.1),.018,D,8); T.silindir((s*.2,.42,2.5),(s*.2,.42,6),.018,D,8)
    T.isik((-.85,.55,1.95),26,(1,.68,.40),.05,titre=.25); al=T.duz("alev",(1,.72,.42),.5,0,30); bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,location=(-.85,.55,1.95)); bpy.context.object.data.materials.append(al); T.alan((-3,-9,4),(0,0,1),420,3,(.65,.80,1)); T.alan((0,-.1,8),(0,.3,2),60,.8,(.7,.85,1)); a=T.isik((0,.2,-3.4),240,(1,.60,.30),.3)
    kr=range(1,N+1)
    for ad,x,y,yon,fz in(("b",-.78,.48,.55,0),("c",.80,.42,-.55,1.7),("a",.30,.92,.05,3.1)): poz.kur(ad,(x,y,.035),yon,"dur",fz,1,kareler=kr,boy=1.03)
    for zz,xx in((.9,1.21),): T.silindir((xx-.12,.30,zz),(xx+.02,.30,zz),.03,D,16); bpy.ops.mesh.primitive_torus_add(major_radius=.09,minor_radius=.012,location=(xx-.14,.30,zz),rotation=(0,1.57,0)); bpy.context.object.data.materials.append(T.duz("vana",(.45,.05,.03),.5))
    T.cila(); return KP
def buhar(t0,t1):
    m=saydam("buhar",(.62,.68,.74),.22,.42); r=T.R; P=[(1.05,.30,.9)]*25000; T.sacma(P,[(r.uniform(-1.9,-.4),r.uniform(-.40,.45),r.uniform(-.40,.60)) for _ in P],[SN*t0+r.random()*SN*(t1-t0) for _ in P],[r.uniform(.0010,.0032) for _ in P],m,g=-.15,omur=.9)
@sahne
def kilit1():
    kilit([(0,105),(1,105)],[(0,0),(1,0)]); T.kamera([(0,(.9,-2.6,4.6),(0,.2,2.2),34),(1,(.4,-3.6,3.3),(0,.2,1.5),32)],f=8,el=.01)
@sahne
def kilit2():
    kilit([(0,105),(.45,105),(.86,0),(1,0)],[(0,0),(1,0)]); T.kamera([(0,(.4,-4.6,2.3),(0,.2,1.3),30),(1,(-.2,-4.9,1.9),(0,.2,1.25),31)],f=8,el=.01); etiket("CLOSED",(.72,0,2.62),.80,1,"a","lm"); etiket("CLOSED",(.72,0,-.28),.12,1,"a","lm")
@sahne
def kilit3():
    kilit([(0,0),(1,0)],[(0,0),(.80,0),(.90,92),(.93,84),(1,87)]); buhar(.02,.75); g=T.gosterge((-.02,1.0,1.92),.17,50,((0,0),(.05,.5),(.76,20.5),(1,21)))
    T.kesmeler([(0,[(0,(-.1,-5.0,1.8),(0,.2,1.25),32),(1,(.1,-4.3,1.7),(.1,.2,1.25),33)],None),(.30,[(0,(-.16,-.10,1.86),(-.02,1.0,1.92),52),(1,(-.12,.12,1.90),(-.02,1.0,1.92),52)],(-.02,1.0,1.92)),(.70,[(0,(.3,-3.9,1.0),(0,.2,.55),32),(1,(.2,-4.6,.3),(0,.2,.05),32)],None)],f=5,el=.008)
# ================= 5 mum, 6 denge
def mumcuk(x,y,u):
    """elde tutulan yanan mum; u: tabanı."""
    mb=T.duz("mum",(.78,.70,.52),.5); T.torna("mum",[(.0001,-.06),(.014,-.06),(.013,.10),(.0001,.10)],mb,32).location=(x,y,u); al=T.duz("mumalev",(0,0,0),1,0,16); al.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,.50,.13,1)
    f_=T.torna("alev",[(.0001,0),(.006,.006),(.0095,.018),(.0075,.034),(.003,.052),(.0001,.064)],al,32); f_.location=(x,y,u+.11); T.isik((x,y-.04,u+.17),14,(1,.56,.22),.012,titre=.2)
    for f in range(1,N+1): f_.scale=(1.3,1.3,1.5+.3*noise.noise(V((f*.23,0,0)))); f_.rotation_euler=(.10*noise.noise(V((f*.17,3,0))),.12*noise.noise(V((f*.15,6,0))),0); f_.keyframe_insert("scale",frame=f); f_.keyframe_insert("rotation_euler",frame=f)
@sahne
def mum():
    bk(); T.oda(isci=[("a",-.55,2.55,-.35,"dur",0,1,1.03),("b",-3.3,4.6,-.35,"kazma",0,1,1.05),("d",2.4,5.0,.25,"tut",0,1,1.04)]); fon(); z=T.ZT; x,y=.05,1.62; zz=T.h(x,y)
    e=poz.model("wooden_crate_02"); e.location=(x,y+.1,zz-.02); e.rotation_euler=(0,0,1.35); e.scale=(1.35,1.35,2.05); u=zz+.92
    mb=T.duz("mum",(.78,.70,.52),.5); b=mb.node_tree.nodes["Principled BSDF"]; b.inputs["Subsurface Weight"].default_value=.6; T.torna("mum",[(.0001,.0),(.032,.0),(.030,.17),(.022,.176),(.0001,.170)],mb).location=(x,y,u); T.silindir((x,y,u+.165),(x,y,u+.19),.003,T.duz("fitil",(.02,.015,.01),.9),6); pt=T.torna("tabak",[(.0001,0),(.075,.0),(.09,.014),(.086,.016),(.0001,.006)],T.DEMIR); pt.location=(x,y,u-.004)
    al=bpy.data.materials.new("mumalev"); al.use_nodes=True; n=al.node_tree.nodes; b=n["Principled BSDF"]; b.inputs["Base Color"].default_value=(0,0,0,1); b.inputs["Emission Color"].default_value=(1,.50,.13,1); b.inputs["Emission Strength"].default_value=16
    f_=T.torna("alev",[(.0001,0),(.006,.006),(.0095,.018),(.0075,.034),(.003,.052),(.0001,.064)],al); f_.location=(x,y,u+.180); i=T.isik((x,y-.03,u+.235),10,(1,.56,.22),.012)
    KZ=[(0,1),(.40,1),(.425,.0),(.60,.0),(.64,.35),(.70,1.25),(.80,1),(1,1.05)]
    for f in range(1,N+1):
        t=(f-1)/(N-1); a=max(0,T.yol([k[0] for k in KZ],[k[1] for k in KZ],t)); w=1+.16*noise.noise(V((f*.23,0,0))); us=.9*soz((t-.34)/.04)*(t<.425); f_.scale=(max(.001,a),)*2+(max(.001,a*w*(1-.45*us)),); f_.rotation_euler=(us+.10*noise.noise(V((f*.17,3,0))),.12*noise.noise(V((f*.15,6,0))),0); f_.keyframe_insert("scale",frame=f); f_.keyframe_insert("rotation_euler",frame=f); i.data.energy=11*a*w; i.data.keyframe_insert("energy",frame=f)
    r=T.R; m=saydam("mduman",(.62,.58,.52),.035,.55); P=[(x,y,u+.20)]*170; T.sacma(P,[(r.uniform(-.018,.018),r.uniform(-.018,.018),r.uniform(.10,.17)) for _ in P],[SN*.425+r.random()*SN*.20 for _ in P],[r.uniform(.006,.016) for _ in P],m,g=-.02)
    T.kamera([(0,(.30,.42,u+.26),(-.02,1.75,u+.22),46),(1,(.16,.66,u+.24),(-.01,1.75,u+.21),48)],odak=(x,y,u+.2),f=2.8,el=.006)
@sahne
def denge():
    bk(); T.oda(isci=[a for a in T.ISCI if a[1] in(-10.4,-5.4)]); fon(); z=T.ZT; x=T.XS
    su_kutu(x+.02,T.XG-.02,z-1.0,[(0,z-.9),(.30,z-.9),(.50,z+.42),(.60,z+.42),(.72,z-.9),(1,z-.9)]); r=T.R; m=saydam("kabar",(.72,.92,1),.10,.85,.95); P=[(x-.25-r.random()**2*.9,-.12+r.uniform(-.05,.05),z-.45) for _ in range(2600)]
    T.sacma(P,[(-r.uniform(.1,.7),r.uniform(-.03,.02),r.uniform(2.6,4.6)) for _ in P],[SN*.72+r.random()*2.4 for _ in P],[.008+.036*r.random()**2 for _ in P],m,g=0,omur=2.6)
    T.kamera([(0,(x+4.2,-6.6,z+1.5),(x+1.6,.5,z+.9),29),(.6,(x+3.4,-6.4,z+1.3),(x+1.2,.5,z+.8),29),(1,(x+1.4,-13,z+4.2),(x+.2,0,z+3.6),29)]); etiket("TOO LITTLE",(x+2.4,0,z-1.2),.36,.62,"b","lm"); etiket("TOO MUCH",(x+2.4,0,z-1.2),.76,1,"a","lm")
# ================= 7 püskürme
@sahne
def patlama1():
    T.ayar("bk",N); T.nehir_genis(**SABAH); T.kiyilar(isikli=.02); T.boru_ada(T.KX,0,.16); r=T.R; x=T.KX-20; t0=SN*.20; gr=T.duz("camursu",(.30,.29,.27),.8); by=T.duz("kopuk",(.72,.76,.78),.7)
    for n_,m,b0,b1,yay in((150000,by,.03,.13,.085),(70000,gr,.03,.14,.13),(260,gr,.25,.60,.15)):
        P=[(x+r.uniform(-1.6,1.6),r.uniform(-1.6,1.6),-1) for _ in range(n_)]; Q=[]
        for _ in P: v=54*r.random()**.30; a=r.uniform(0,6.283); k=yay*v*r.random()**.6; Q.append((k*math.cos(a)-.8,k*math.sin(a),v))
        T.sacma(P,Q,[t0+r.random()**1.4*SN*.42 for _ in P],[r.uniform(b0,b1) for _ in P],m,taban=-3)
    e=poz.bos("sis"); q=T.duman(e,(x,0,40),16,16,1.3,(.62,.63,.63)); q.scale=(9,9,.5)
    for a,s,z in((0,(.01,.01,.01),0),(.20,(.01,.01,.01),0),(.42,(9,9,62),58),(.75,(17,17,72),64),(1,(26,26,62),52)): q.scale=s; q.location=(x,0,z); q.keyframe_insert("scale",frame=1+a*(N-1)); q.keyframe_insert("location",frame=1+a*(N-1))
    T.kamera([(0,(40,-190,16),(T.KX-22,0,16),36),(.2,(42,-192,15),(T.KX-22,0,18),35),(.5,(36,-205,12),(T.KX-22,0,66),26),(1,(28,-215,12),(T.KX-22,0,70),26)],f=22,el=.12); etiket("500 ft  /  150 m",(T.KX-52,0,146),.55,1,"a","rm")
# ================= 8 kum
@sahne
def kum():
    ny(); z=T.ZT; T.oda(isci=[("a",1.55,2.75,.95,"kaz",.3,.95,1.03),("b",-1.3,2.6,-.95,"kaz",1.4,1.,1.05),("c",.55,4.4,2.6,"kaz",2.2,1.05,1.02),("d",3.6,4.6,.25,"tut",.0,1,1.04),("b",-5.9,4.9,.4,"kazma",1.1,.9,1.)]); T.boru_kum(.15,1.9,T.TAV); fon(); r=T.R; m=T.duz("kum",(.36,.27,.17),.95)
    P=[]; Q=[]
    for _ in range(14000): a=r.uniform(0,6.283); d=r.uniform(.18,.80); P.append((.15+d*math.cos(a),1.9+d*math.sin(a),z+.03+.05*r.random())); Q.append((-d*math.cos(a)/.55,-d*math.sin(a)/.55,r.uniform(.25,.42)/.55*.6))
    T.sacma(P,Q,[SN*.30+r.random()*.55 for _ in P],[r.uniform(.0012,.0052) for _ in P],m,g=-1.4,omur=.55)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(.15,1.9,z-.02)); o=bpy.context.object; o.data.materials.append(T.CAMUR); o.scale=(.85,.85,.24)
    n0=set(bpy.data.objects); X=600   # ikinci plan: yüzeyde püskürme (uzakta kurulu)
    T.kesmeler([(0,[(0,(1.5,-1.9,z+1.35),(.2,2.2,z+.85),28),(1,(.9,-1.2,z+1.05),(.15,2.0,z+.65),30)],None),(.58,[(0,(.7,.45,z+.42),(.15,1.9,z+.28),36),(1,(.62,.7,z+.40),(.15,1.9,z+.36),36)],(.15,1.8,z+.25))]); etiket("SAND PIPE",(.45,1.8,z+1.95),.12,.52,"a","lm")
# ================= 9 vurgun
def iskele_set(hv):
    T.ayar("ny",N); T.nehir_genis(**hv); T.kiyilar(isikli=.22); x0=-T.KX; k=T.doku("dark_wooden_planks#iskele",1.6,(.9,.75,.6),kabart=.5); T.kutu(x0-17,x0+17,-27,27,-3,1.9,k,0); d=T.duz("direk",(.15,.10,.06),.8); T.boru_ada
    T.silindir((x0,0,1.9),(x0,0,2.75),.75,T.DEMIR,48); e=poz.bos("kp"); e.rotation_mode="XYZ"; e.location=(x0-.75,0,2.78); bpy.ops.mesh.primitive_cylinder_add(radius=.76,depth=.07,location=(.75,0,0),vertices=48); o=bpy.context.object; o.data.materials.append(T.DEMIR); o.parent=e; e.rotation_euler=(0,-1.9,0)
    for i in range(4):
        for j in range(3): T.kutu(x0+4+i*1.9,x0+5.8+i*1.9,5+j*0,6.6,1.9+j*.9,2.76+j*.9,T.TAS,.04)
    T.silindir((x0-6,5,1.9),(x0-6,5,17),.26,d); T.silindir((x0-6,5,3),(x0+1,3,14),.18,d); return x0
@sahne
def vurgun1():
    x=iskele_set(AKSAM); kr=range(1,N+1); T.isik((x-1.6,1.6,4.2),70,(1,.62,.34),.06,titre=.2); T.isik((x+2.6,-3.2,4.4),60,(1,.62,.34),.06,titre=.2); T.alan((x-6,-9,6),(x-.5,-.6,2.6),900,3,(1,.74,.55))
    for ad,dx,dy,yon,har,fz in(("b",-.9,-1.6,.4,"egil",0),("c",.35,-1.1,-.9,"dur",1),("a",2.4,.4,.2,"dur",2.4),("d",-2.6,1.2,.8,"tut",0)):
        k,A,al=poz.kur(ad,(x+dx,dy,1.92),yon,har,fz,1,kareler=kr,boy=1.04)
        if har=="tut": T.fener(al)
    T.cila(); T.kesmeler([(0,[(0,(x-2.5,-9.5,3.6),(x,0,3.0),32),(1,(x-1.4,-7.4,3.4),(x,0,2.9),33)],None),(.40,[(0,(x-2.6,-4.4,2.95),(x-.8,-1.5,2.85),38),(1,(x-2.1,-3.9,2.9),(x-.8,-1.5,2.80),40)],(x-.85,-1.8,3.0))],f=4)
@sahne
def vurgun2():
    T.ayar("ny",N); T.duz_dunya((.010,.014,.022),1.); f=T.doku("dark_wooden_planks#zemin",1.5,(.7,.55,.42),kabart=.3); w=T.doku("raw_plank_wall#duvar",2.4,(.40,.40,.36),kabart=.4); T.kutu(-6,6,-3,4,-.1,0,f,0); T.kutu(-6,6,4,4.2,0,3.4,w,0); T.kutu(-6.2,-6,-3,4,0,3.4,w,0); T.kutu(6,6.2,-3,4,0,3.4,w,0); T.kutu(-6,6,-3,4.2,3.4,3.5,f,0); b=T.duz("carsaf",(.50,.47,.41),.95); bt=T.duz("battaniye",(.15,.055,.045),1.); d=T.duz("karyola",(.03,.028,.027),.4,.8); kr=range(1,N+1)
    for i,(x,ad) in enumerate(((-3.3,"b"),(-.2,"c"),(2.9,"a"))):
        T.kutu(x-.48,x+.48,1.75,3.8,.42,.62,b,.06); T.kutu(x-.36,x+.36,3.25,3.72,.60,.76,b,.07)
        for xx in(-.5,.5):
            for yy,h_ in((1.72,.95),(3.84,1.25)): T.silindir((x+xx,yy,0),(x+xx,yy,h_),.022,d,12)
        for yy,h_ in((1.72,.95),(3.84,1.25)):
            T.silindir((x-.5,yy,h_),(x+.5,yy,h_),.018,d,12)
            for q in range(1,6): T.silindir((x-.5+q/6,yy,.45),(x-.5+q/6,yy,h_),.010,d,8)
        k,A,al=poz.kur(ad,(x,1.98,.80),0,"dur",i*1.3,1,kareler=kr,boy=1.0); k.rotation_mode="XYZ"; k.rotation_euler=(-1.5708,0,0); k.location=(x,1.95,.72)
        o=T.izgara("bat",lambda u,v:(x+(u-.5)*1.12,1.70+v*1.32,.70+.17*math.exp(-((u-.5)/.27)**2)+.03*noise.noise(V((u*5,v*6,i*4)))-.55*max(0,abs(u-.5)-.42)*4*.6),50,60,bt)
    k,A,al=poz.kur("g",(1.35,2.3,0),1.15,"tut",0,1,kareler=kr,boy=1.05); T.fener(al); T.isik((-1.75,3.6,2.25),70,(1,.64,.36),.05,titre=.2); T.isik((-4.9,3.3,2.25),60,(1,.64,.36),.05,titre=.2); T.isik((4.4,3.4,2.3),50,(1,.64,.36),.05,titre=.2); T.alan((-3,-2.8,3.2),(0,2.5,.8),330,1.8,(.55,.70,1)); T.cila()
    T.kamera([(0,(-3.9,-1.9,1.75),(-.4,2.6,.85),27),(1,(-1.2,-1.5,1.65),(.9,2.7,.95),29)],f=5); etiket("110 CASES",(-.2,3.9,2.55),.42,.72,"b","mm"); etiket("3 DEATHS",(-.2,3.9,2.25),.72,1,"a","mm")
@sahne
def sise():
    T.ayar("ny",N); T.duz_dunya((.006,.009,.013),1.); m=T.doku("dark_wooden_planks#masa",.45,(.6,.48,.38),kabart=.3); T.kutu(-3,3,-2,3,-.1,0,m,.01); r=T.R
    g=saydam("sisecam",(.42,.85,.66),.05,.75,.80); w=saydam("gazoz",(.95,.36,.05),.45,.46,.85); pk=bpy.data.materials.new("parlak"); pk.use_nodes=True; pb=pk.node_tree.nodes["Principled BSDF"]; pb.inputs["Base Color"].default_value=(0,0,0,1); pb.inputs["Roughness"].default_value=.07; pb.inputs["Specular IOR Level"].default_value=1.; pb.inputs["Alpha"].default_value=.16; dp=[(.0001,.004),(.030,.004),(.034,.010),(.034,.115),(.030,.140),(.016,.172),(.0135,.215),(.0150,.219),(.0150,.227),(.0120,.227),(.0108,.215),(.0132,.172),(.0270,.139),(.0310,.114),(.0310,.013),(.0001,.010)]; T.torna("sise",dp[1:9],g); q_=T.torna("sise2",dp[1:9],pk); q_.scale=(1.012,1.012,1); T.torna("sivi",[(.0001,.0105),(.0311,.0132),(.0311,.114),(.0271,.139),(.0150,.166),(.0001,.166)],w)
    k=T.duz("kapak",(.45,.33,.14),.3,1); o=T.torna("kapak",[(.0001,.012),(.0145,.011),(.0170,.006),(.0172,0)],k); o.location=(0,0,.221); o.rotation_mode="XYZ"; ta=.30
    for a,p,q in((0,(0,0,.221),0),(ta,(0,0,.221),0),(ta+.02,(.012,-.01,.245),.6),(ta+.07,(.10,-.05,.33),4),(ta+.12,(.25,-.08,.30),7)): o.location=p; o.rotation_euler=(q,q*.4,0); o.keyframe_insert("location",frame=1+a*(N-1)); o.keyframe_insert("rotation_euler",frame=1+a*(N-1))
    b=saydam("kab",(1,.90,.70),.30,1.7,.95); P=[]; 
    for _ in range(1500): a=r.uniform(0,6.283); q=.0275*r.random()**.5; P.append((q*math.cos(a),q*math.sin(a),r.uniform(.014,.10)))
    T.sacma(P,[(r.uniform(-.001,.001),r.uniform(-.001,.001),r.uniform(.045,.075)) for _ in P],[SN*(ta+.01)+r.random()*1.3 for _ in P],[r.uniform(.0003,.0011) for _ in P],b,g=0,omur=.72)
    ky=T.duz("kopukg",(.80,.66,.45),.7); P=[(.010*r.uniform(-1,1),.010*r.uniform(-1,1),.224) for _ in range(260)]; T.sacma(P,[(r.uniform(-.06,.06),r.uniform(-.06,.06),r.uniform(.12,.55)) for _ in P],[SN*(ta+.01)+r.random()*.9 for _ in P],[r.uniform(.0008,.0025) for _ in P],ky,g=2.2,taban=.002)
    [setattr(a_,"visible_camera",False) for a_ in(T.alan((-.5,.25,.45),(0,0,.12),6,.12,(1,.80,.55)),T.alan((.5,.15,.35),(0,0,.12),5,.14,(.6,.82,1)),T.alan((-.35,-.6,.5),(0,0,.1),2.4,.2))]; T.alan((0,.9,.25),(0,0,.12),5,.6,(1,.55,.22)).visible_camera=False
    # damar: kırmızı küreler ve kabarcıklar
    X=5.; d=bpy.data.materials.new("damar"); d.use_nodes=True; q=d.node_tree.nodes["Principled BSDF"]; q.inputs["Base Color"].default_value=(.32,.020,.018,1); q.inputs["Subsurface Weight"].default_value=.7; q.inputs["Subsurface Radius"].default_value=(.4,.08,.05); q.inputs["Roughness"].default_value=.35
    o=T.izgara("damar",lambda u,v:(X-3+u*9,(.62+.05*noise.noise(V((u*9,math.cos(v*6.283)*1.2,math.sin(v*6.283)*1.2))))*math.cos(v*6.283),1.5+(.62+.05*noise.noise(V((u*9,math.cos(v*6.283)*1.2,math.sin(v*6.283)*1.2))))*math.sin(v*6.283)),200,80,d)
    al=T.duz("alyuvar",(.45,.018,.014),.35); al.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value=.4; A=T.torna("alyuvar",[(.0001,.010),(.035,.012),(.062,.022),(.078,.014),(.082,0),(.078,-.014),(.062,-.022),(.035,-.012),(.0001,-.010)],al,40); A.location=(99,99,99)
    for i in range(210):
        o=bpy.data.objects.new("al",A.data); T.COL.objects.link(o); a=r.uniform(0,6.283); q=.50*r.random()**.5; y,zz=q*math.cos(a),1.5+q*math.sin(a); x=X-2.5+r.random()*7; v=.55*(1.15-q); e_=[r.uniform(0,6) for _ in range(3)]
        for f in(1,N): o.location=(x+v*(f/FPS-SN*.8),y,zz); o.rotation_euler=[c+f/FPS*.3 for c in e_]; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    kb=saydam("kanb",(1,.84,.78),.14,1.0,.96)
    for i in range(46):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=40,ring_count=24); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(kb); a=r.uniform(0,6.283); q=.42*r.random()**.5; s=r.uniform(.035,.15); x=X-.9+r.random()*3.6; t0=.60+.30*r.random()
        for f,k_ in((0,0),(t0,0),(min(.995,t0+.12),.8),(1,1)): o.scale=(max(.0001,s*k_),)*3; o.keyframe_insert("scale",frame=1+f*(N-1))
        for f in(1,N): o.location=(x+.25*(f/FPS-SN*.8),q*math.cos(a),1.5+q*math.sin(a)); o.keyframe_insert("location",frame=f)
    T.isik((X-1.2,0,1.75),14,(1,.75,.62),.1); T.isik((X+1.6,.1,1.4),26,(1,.62,.50),.15)
    T.kesmeler([(0,[(0,(.07,-.66,.165),(0,0,.135),58),(1,(-.03,-.50,.15),(0,0,.125),58)],(0,-.02,.14)),(.62,[(0,(X-1.55,.0,1.5),(X+1.2,.06,1.5),24),(1,(X-1.25,.02,1.5),(X+1.3,.04,1.5),24)],(X-.5,0,1.5))],f=5,el=.0015)
# ================= 10 karar
@sahne
def sonda():
    ny(); T.oda(isci=[("e",.35,2.6,.12,"dur",0,1,1.03),("d",1.5,3.6,-.3,"tut",.3,1,1.04),("b",-3.0,3.4,.2,"kazma",1.,1,1.05),("c",5.0,4.2,.4,"kaz",.2,1,1.02)]); fon(); z=T.ZT
    m=T.anakaya(); T.izgara("derinkum",lambda u,v:(-60+u*120,.10,(z-8.8)*(1-v)-50*v),8,8,T.KESIT2); T.izgara("kaya",lambda u,v:(-60+u*120,-.30+.10*noise.noise(V((u*20,v*20,8))),(-32.4+1.0*noise.noise(V((u*7,0,8))))*(1-v)-52*v),260,80,m)
    d=T.duz("cubuk",(.55,.50,.45),.35,1); b=poz.bos("cubuk"); T.silindir((0,0,0),(0,0,12),.045,d,16).parent=b; b.location=(-3.4,-.16,z+.2); anahtar(b,"location",[(0,V((-3.4,-.16,z-.6))),(.42,V((-3.4,-.16,z-.6))),(.80,V((-3.4,-.16,-31.7))),(1,V((-3.4,-.16,-31.7)))])
    T.kesmeler([(0,[(0,(.95,.35,z+1.55),(.35,2.6,z+1.45),36),(1,(.75,.62,z+1.60),(.35,2.6,z+1.50),40)],(.35,2.45,z+1.6)),(.38,[(0,(-1,-15,z-.4),(-1,0,z-1.2),29),(1,(0,-25,-28.0),(0,0,-28.6),29)],None)],f=4.5); etiket("SAND AND GRAVEL",(4,0,z-4.2),.60,1,"b","mm"); etiket("SOLID ROCK",(4,-.2,-35.6),.74,1,"a","mm")
# ================= 11 pencere
def oda_ev(hv,ilerleme):
    T.ayar("ny",N); T.nehir_genis(**hv); T.kiyilar(isikli=.12); T.kule(-T.KX,yap=ilerleme); T.kule(T.KX,yap=ilerleme)
    ox,oy,oz=430,-250,38   # Brooklyn Heights yönünden köprüye bakan oda
    e=poz.bos("ev"); n0=set(bpy.data.objects); f=T.doku("dark_wooden_planks#evz",1.2,(.55,.38,.28),kabart=.2); w=T.duz("duvarkagidi",(.10,.13,.11),.9); c=T.duz("dograma",(.16,.09,.055),.45); pr=T.duz("perde",(.20,.035,.035),.95)
    T.kutu(-3.4,3.4,-3.6,2.0,-.1,0,f,0)
    for a,b,z0,z1 in((-3.4,-1.15,0,3.3),(1.15,3.4,0,3.3),(-1.15,1.15,0,.55),(-1.15,1.15,2.75,3.3)): T.kutu(a,b,2.0,2.25,z0,z1,w,0)
    T.kutu(-3.6,-3.4,-3.6,2.2,0,3.3,w,0); T.kutu(3.4,3.6,-3.6,2.2,0,3.3,w,0); T.kutu(-3.4,3.4,-3.6,2.2,3.3,3.4,T.duz("tavan",(.42,.39,.34),.9),0)
    for x in(-1.15,0,1.15): T.kutu(x-.045,x+.045,1.98,2.10,.55,2.75,c,.01)
    for z in(.55,1.65,2.75): T.kutu(-1.25,1.25,1.96,2.10,z-.045,z+.045,c,.01)
    T.kutu(-1.4,1.4,1.80,2.06,.47,.53,c,.01)
    for s in(-1,1): T.izgara("perde",lambda u,v:(s*(1.02+u*.62),1.86+.055*math.sin(u*26+v*1.2),.05+v*2.95),90,30,pr)
    for ad,x,y,a,k in(("chinese_console_table",2.4,1.2,0,1),("round_wooden_table_01",-1.75,.35,0,.8)):
        try: q=poz.model(ad); q.location=(x,y,0); q.rotation_euler=(0,0,a); q.scale=(k,)*3
        except Exception as h_: print("YOK",ad,h_)
    for o in set(bpy.data.objects)-n0:
        if o is not e and o.parent is None: o.parent=e
    return e,(ox,oy,oz),pr
def teleskop(e,p,yon):
    pr=T.duz("pirinc",(.62,.40,.14),.25,1); d=T.duz("ayak",(.10,.055,.03),.5); q=poz.bos("tel",e); q.location=p; q.rotation_mode="XYZ"; q.rotation_euler=(0,0,yon)
    for a,b,r_ in((-.42,-.08,.026),(-.10,.26,.034),(.24,.62,.043),(.60,.66,.050)): o=T.silindir((0,a,.02*a),(0,b,.02*b),r_,pr,32); o.parent=q
    for a in(0,2.09,4.19): o=T.silindir((0,0,-.02),(.34*math.cos(a),.34*math.sin(a),-p[2]),.016,d,10); o.parent=q
    return q
def ev_yerlestir(e,yer,bak):
    """odayı, penceresi (+y) hedefe bakacak şekilde dünyaya koy; yerelden dünyaya çevirici döner."""
    a=math.atan2(bak[1]-yer[1],bak[0]-yer[0])-math.pi/2; e.rotation_mode="XYZ"; e.rotation_euler=(0,0,a); e.location=yer; Mx=M.Translation(yer)@M.Rotation(a,4,"Z"); return lambda p:tuple(Mx@V(p)),a
@sahne
def pencere():
    e,yer,pr=oda_ev(AKSAM,.80); L,a=ev_yerlestir(e,yer,(-40,0,40)); teleskop(e,(-.30,1.15,1.24),.05); kr=range(1,N+1)
    k,A,al=poz.kur("e",(-.36,.42,0),math.pi,"otur",0,1,kareler=kr,boy=1.02,eller={"r":(V((-.03,-.50,1.10)),V((1,0,0)))}); k.parent=e
    try: s=poz.model("Rockingchair_01"); s.parent=e; s.location=(-.36,.30,0); s.rotation_euler=(0,0,math.pi)
    except Exception as h_: print("YOK",h_)
    i=T.isik((-1.9,.25,1.35),95,(1,.62,.34),.05,titre=.15); i.parent=e; i=T.isik((2.6,-1.8,2.2),170,(1,.62,.34),.1); i.parent=e
    T.kamera([(0,L((1.55,-2.5,1.75)),L((-.35,1.0,1.18)),27),(1,L((.75,-1.35,1.55)),L((-.28,1.6,1.32)),30)],odak=L((-.3,.6,1.2)),f=6,el=.012)
@sahne
def emily():
    e,yer,pr=oda_ev(AKSAM,1.); T.kopru(); L,a=ev_yerlestir(e,yer,(-40,0,40)); kr=range(1,N+1)
    k,A,al=poz.kur("f",(.42,.95,0),-1.75,"dur",0,1,kareler=kr,boy=1.02,eller={"l":(V((.10,-.30,1.12)),V((1,0,0))),"r":(V((-.10,-.30,1.12)),V((1,0,0)))}); k.parent=e
    g=T.izgara("mektup",lambda u,v:(-.11+u*.22,-.33-.02*math.sin(u*3.1)+v*.05,1.03+v*.27),8,8,T.duz("kagit",(.72,.66,.52),.9)); g.parent=k
    i=T.isik((-1.2,-.3,2.0),75,(1,.66,.40),.10,titre=.12); i.parent=e; i=T.isik((2.4,-1.6,2.2),60,(1,.64,.36),.1); i.parent=e; r=T.R; RK=((1,.45,.15),(1,.80,.45),(.55,.75,1),(1,.25,.18))
    for j in range(9):   # açılış gecesi havai fişekleri
        t0=SN*(.56+.40*j/9); c=V((r.uniform(-190,190),r.uniform(-30,30),r.uniform(120,175))); m=T.duz("fisek",RK[j%4],.5,0,5); Q=[]
        for _ in range(420): v=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*r.uniform(15,21); Q.append(tuple(v))
        T.sacma([tuple(c)]*420,Q,[t0]*420,[r.uniform(.14,.30) for _ in Q],m,g=3.2)
        o=T.isik(tuple(c),0,RK[j%4],2.)
        for d_,g_ in((-.05,0),(0,1.6e6),(.9,2e5),(1.8,0)): o.data.energy=g_; o.data.keyframe_insert("energy",frame=1+(t0+d_)*FPS)
    T.kesmeler([(0,[(0,L((-1.35,-.75,1.62)),L((.35,1.0,1.32)),34),(1,L((-1.05,-.45,1.60)),L((.40,1.0,1.36)),36)],L((.4,.85,1.45))),(.52,[(0,(170,-330,30),(-30,0,64),27),(1,(120,-345,34),(-30,0,68),27)],None)],f=5,el=.012)
    b=T.S.world.node_tree.nodes["Background"].inputs[1]   # ikinci plan gece
    k0=1+round(.52*N)
    for f,v in((1,.9),(k0-1,.9),(k0,.10),(N,.10)): b.default_value=v; b.keyframe_insert("default_value",frame=f)
    d=[l for l in bpy.data.lights if l.type=="SUN"][-1]
    for f,v in((1,3.2),(k0-1,3.2),(k0,.12),(N,.12)): d.energy=v; d.keyframe_insert("energy",frame=f)
# ================= 12 kapanış
@sahne
def bugun():
    ny(KUL=22.); T.oda(isci=[],esyali=False,saftli=False,nem=0,lamba=[]); T.ust(); fon(); z=T.ZT
    for o in bpy.data.objects:
        if o.name.split(".")[0] in("direk",): o.hide_render=True
    q=T.jeoloji("beton",(.17,.165,.155),(.24,.235,.22),(.32,.31,.29),katman=.9,egim=0,cakil=.30,isima=.16); T.kutu(T.XS+.02,T.XG-.02,-.05,T.DER,z-.45,T.TAV,q,0)
    m=T.anakaya(); T.izgara("derinkum",lambda u,v:(-60+u*120,.10,(z-8.8)*(1-v)-50*v),8,8,T.KESIT2); T.izgara("kaya",lambda u,v:(-60+u*120,-.30+.10*noise.noise(V((u*20,v*20,8))),(-32.4+1.0*noise.noise(V((u*7,0,8))))*(1-v)-52*v),260,80,m)
    T.kamera([(0,(0,-46,-34),(0,0,-32),30),(1,(0,-34,-20),(0,0,-19.5),30)]); etiket("ROCK",(9,-.2,-36),.05,.6,"b","mm"); etiket("SAND",(9,0,-28.5),.16,1,"a","mm"); etiket("WOODEN BOX",(0,-.05,-18),.42,1,"a","mm")
@sahne
def son():
    T.ayar("ny",N); T.nehir_genis(**GECE); K0=T.random.Random(9); T.kiyilar(isikli=.34,tekne=False); T.kopru(); T.kule(-T.KX); T.kule(T.KX)
    g=T.cephe((.045,.05,.06),.42)   # bugünün Manhattan silueti
    for i in range(150): x=-K0.uniform(330,1500); y=K0.uniform(-1100,1100); w=K0.uniform(22,48); h_=K0.uniform(50,150)*(1.75 if K0.random()<.16 else 1); abs(y)>40 and T.kutu(x-w,x,y,y+w,0,h_,g,0)
    for i in range(60): x=K0.uniform(330,1200); y=K0.uniform(-1000,1000); w=K0.uniform(20,40); abs(y)>40 and T.kutu(x,x+w,y,y+w,0,K0.uniform(30,110),g,0)
    be=T.duz("far",(1,.86,.62),.5,0,60); kz=T.duz("stop",(1,.06,.03),.5,0,34); dz=T.duz("dizi",(1,.90,.70),.5,0,40); r=T.R; td=lambda x:36.5+3.2*(1-min(1,abs(x)/T.KX)**2)-max(0,abs(x)-T.KX)*.055
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.35,segments=10,ring_count=6); q=bpy.context.object; ME={"far":q.data}; q.data.materials.append(be); ME["stop"]=q.data.copy(); ME["stop"].materials[0]=kz; bpy.data.objects.remove(q)
    for i in range(130):
        s=1 if i%2 else -1; y=s*r.uniform(6.5,11.5); x=r.uniform(-520,520)-s*13*SN/2
        for dx,ad in((2.3*s,"far"),(-2.3*s,"stop")):
            o=bpy.data.objects.new("araba",ME[ad]); o.visible_glossy=False; T.COL.objects.link(o)
            for f in range(1,N+1,12): xx=x+dx+s*13*f/FPS; o.location=(xx,y,td(xx)+.9); o.keyframe_insert("location",frame=f)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.42,segments=10,ring_count=6); q=bpy.context.object; dm=q.data; dm.materials.append(dz); bpy.data.objects.remove(q)
    for y in(-12.6,12.6):
        for i in range(-34,35): x=i*T.KX/34.5; o=bpy.data.objects.new("lam",dm); o.visible_glossy=False; o.location=(x,y,T.halat(x)+.5); T.COL.objects.link(o)
    for s in(-1,1):
        for yy in(-75,75): T.alan((s*T.KX,yy,3),(s*T.KX,0,66),60000,14,(1,.66,.36)).visible_glossy=False
        T.alan((s*(T.KX-70),-20,8),(s*T.KX,0,62),34000,12,(1,.66,.36)).visible_glossy=False
    T.kamera([(0,(-T.KX+30,-62,3.2),(-T.KX,0,22),24),(.40,(-T.KX+70,-120,16),(-T.KX+20,0,38),26),(1,(-14,-500,46),(0,0,50),26)],f=22,el=.1)
@sahne
def kapak():
    """kapak kareleri: on:0,.5,1 → üç açı."""
    bk(); T.oda(); T.ust(); fon(); z=T.ZT; t=T.TAV
    T.kesmeler([(0,[(0,(-2.5,-9.5,z+1.2),(-1.2,0,z+3.6),17),(.2,(-2.5,-9.5,z+1.2),(-1.2,0,z+3.6),17)],None),(.4,[(0,(-4.5,-12,z+2.2),(-1.5,0,z+4.6),20),(1,(-4.5,-12,z+2.2),(-1.5,0,z+4.6),20)],None),(.8,[(0,(-1.5,-15,z+3.5),(-1.0,0,z+5.6),22),(1,(-1.5,-15,z+3.5),(-1.0,0,z+5.6),22)],None)])
if __name__=="__main__":
    F[KOD](); y=int(ARG[1]) if len(ARG)>1 else 100; o=int(ARG[2]) if len(ARG)>2 else 28; on=[a[3:] for a in ARG if a.startswith("on:")]; T.OLC="olc" in ARG
    kr=[max(1,round(float(x)*N)) for x in on[0].split(",")] if on else None
    from bpy_extras.object_utils import world_to_camera_view as W; J=[]; dz=kr or range(1,N+1); q=[[] for _ in ETIKET]
    if ETIKET:   # etiketlerin ekrandaki yeri
        for f in dz:
            T.S.frame_set(f)
            for e,w in zip(ETIKET,q): u=W(T.S,T.S.camera,V(e[1])); w.append([round(u.x*1920,1),round((1-u.y)*1080,1)])
    J=[dict(m=e[0],a=e[2],b=e[3],r=e[4],h=e[5],yer=w) for e,w in zip(ETIKET,q)]
    y_=f"{K}/cikti/{'on2' if on else 'etiket'}"; os.makedirs(y_,exist_ok=True); json.dump(dict(n=N,kare=list(dz),L=J),open(f"{y_}/{KOD}.json","w"))
    T.ciz(KOD,y,o,kr,bool(on))
