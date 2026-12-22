"""Keson filmi ortak kütüphanesi: malzemeler, kesit seti (ahşap Brooklyn / demir kaplı New York), dış mekân, kamera, çizim ayarı.
y=0 kesit düzlemi, birim metre, su yüzü z=0. Kullanım: import temel as T; T.ayar("ny", kare_sayisi); T.kesit(...)."""
import bpy,os,sys,math,random
from mathutils import Vector as V,Matrix as M,noise
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import poz; K=poz.K; R=random.Random(7); FPS=24
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S=bpy.context.scene; S.render.fps=FPS; COL=S.collection
SON=48; TIP="ny"; ZT=-23.9; TAV=-21.; TUST=-14.3; YAT=-11.; XS,XG,DER=-13.5,13.5,9.5; TX=9.2; BOS=None; KUL=9.5
def ayar(tip,son,**k):
    """tip: ny (78,5 ft, 22 kat) | bk (44,5 ft, 15 kat). BOS=(x0,x1): önü açık baca aralığı."""
    global SON,TIP,ZT,TAV,TUST,YAT
    SON,TIP=son,tip; ZT,kat,YAT=(-23.9,22,-11.) if tip=="ny" else (-13.56,15,-5.2); ZT=k.pop("zt",ZT); TAV=ZT+2.9; TUST=TAV+kat*.305; S.frame_end=son; globals().update(k)
# ---------- malzeme
def doku(ad,olc,renk=(1,1,1),kab=1.,puruz=(0,1),nem=0,kabart=.6,cev=0,mes=.03):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n["Principled BSDF"]
    g=n.new("ShaderNodeNewGeometry"); mp=n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1/olc,)*3; mp.inputs["Rotation"].default_value=(0,0,0) if not cev else (0,math.pi/2,0)
    tc=n.new("ShaderNodeTexCoord"); l.new(tc.outputs["Object"],mp.inputs["Vector"])
    d=f"{K}/varlik/tex/{ad.split('#')[0]}/"
    def im(x,ren):
        f=[q for q in os.listdir(d) if q.startswith(x)][0]; t=n.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(d+f,check_existing=True); t.projection="BOX"; t.projection_blend=.15
        if not ren: t.image.colorspace_settings.name="Non-Color"
        l.new(mp.outputs[0],t.inputs[0]); return t
    c=im("Diffuse",1); r=im("Rough",0); h=im("Displacement",0)
    v=n.new("ShaderNodeMix"); v.data_type="RGBA"; v.blend_type="MULTIPLY"; v.inputs[0].default_value=1; l.new(c.outputs[0],v.inputs[6]); v.inputs[7].default_value=(*renk,1)
    son=v.outputs[2]
    oi=n.new("ShaderNodeObjectInfo"); mr=n.new("ShaderNodeMapRange"); mr.inputs[3].default_value=.62; mr.inputs[4].default_value=1.25; l.new(oi.outputs["Random"],mr.inputs[0])
    sc=n.new("ShaderNodeVectorMath"); sc.operation="SCALE"; l.new(son,sc.inputs[0]); l.new(mr.outputs[0],sc.inputs["Scale"]); son=sc.outputs[0]
    pr=n.new("ShaderNodeMapRange"); pr.inputs[3].default_value,pr.inputs[4].default_value=puruz; l.new(r.outputs[0],pr.inputs[0]); ps=pr.outputs[0]
    if nem:   # ıslak lekeler: koyulaşır, parlar
        nz=n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=.7; nz.inputs["Detail"].default_value=6; l.new(g.outputs["Position"],nz.inputs["Vector"])
        cr=n.new("ShaderNodeMapRange"); cr.inputs[1].default_value=.62-nem*.25; cr.inputs[2].default_value=.68-nem*.15; l.new(nz.outputs["Fac"],cr.inputs[0])
        a=n.new("ShaderNodeMix"); a.data_type="RGBA"; a.blend_type="MULTIPLY"; l.new(cr.outputs[0],a.inputs[0]); l.new(son,a.inputs[6]); a.inputs[7].default_value=(.42,.42,.45,1); son=a.outputs[2]
        q=n.new("ShaderNodeMix"); l.new(cr.outputs[0],q.inputs[0]); l.new(ps,q.inputs[2]); q.inputs[3].default_value=.16; ps=q.outputs[0]
    l.new(son,b.inputs["Base Color"]); l.new(ps,b.inputs["Roughness"])
    bu=n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=kabart; bu.inputs["Distance"].default_value=mes; l.new(h.outputs[0],bu.inputs["Height"]); l.new(bu.outputs[0],b.inputs["Normal"])
    return m
def jeoloji(ad,R0,R1,R2,katman=.55,egim=.03,catlak=None,cakil=0.,isima=.10):
    """işlemsel kesit toprağı/kayası: eğimli katmanlar, çakıllar ya da çatlaklar; tekrarsız."""
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n["Principled BSDF"]; b.inputs["Roughness"].default_value=.9; g=n.new("ShaderNodeNewGeometry")
    def gur(olc,det=6,boz=0.,rough=.55):
        mp=n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=olc; mp.inputs["Rotation"].default_value=(0,egim,0); l.new(g.outputs["Position"],mp.inputs[0]); z=n.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=1; z.inputs["Detail"].default_value=det; z.inputs["Distortion"].default_value=boz; z.inputs["Roughness"].default_value=rough; l.new(mp.outputs[0],z.inputs["Vector"]); return z.outputs["Fac"]
    k=gur((.035,.035,katman),5,.4); r=n.new("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(*R0,1); e[1].position=.66; e[1].color=(*R2,1); q=e.new(.5); q.color=(*R1,1); l.new(k,r.inputs[0]); son=r.outputs[0]
    f=gur((1.7,1.7,2.6),9,0,.68); mr=n.new("ShaderNodeMapRange"); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.45; mr.inputs[4].default_value=1.5; l.new(f,mr.inputs[0]); sc=n.new("ShaderNodeVectorMath"); sc.operation="SCALE"; l.new(son,sc.inputs[0]); l.new(mr.outputs[0],sc.inputs["Scale"]); son=sc.outputs[0]; yuk=f
    if cakil or catlak:
        vo=n.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value=1.; mp=n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1.9,1.9,2.6) if cakil else catlak; mp.inputs["Rotation"].default_value=(0,0 if cakil else .35,0); l.new(g.outputs["Position"],mp.inputs[0]); l.new(mp.outputs[0],vo.inputs["Vector"]); a=n.new("ShaderNodeMapRange"); x=n.new("ShaderNodeMix"); x.data_type="RGBA"
        if cakil: vo.inputs["Randomness"].default_value=1; sp=n.new("ShaderNodeSeparateColor"); l.new(vo.outputs["Color"],sp.inputs[0]); gt=n.new("ShaderNodeMath"); gt.operation="LESS_THAN"; gt.inputs[1].default_value=cakil; l.new(sp.outputs[0],gt.inputs[0]); a.inputs[1].default_value=.36; a.inputs[2].default_value=.26; l.new(vo.outputs["Distance"],a.inputs[0]); mu=n.new("ShaderNodeMath"); mu.operation="MULTIPLY"; l.new(a.outputs[0],mu.inputs[0]); l.new(gt.outputs[0],mu.inputs[1]); x.inputs[7].default_value=(R2[0]*1.5,R2[1]*1.55,R2[2]*1.7,1); l.new(mu.outputs[0],x.inputs[0])
        else: vo.feature="DISTANCE_TO_EDGE"; a.inputs[1].default_value=.014; a.inputs[2].default_value=.0; l.new(vo.outputs["Distance"],a.inputs[0]); x.inputs[7].default_value=(R0[0]*.55,R0[1]*.55,R0[2]*.55,1); l.new(a.outputs[0],x.inputs[0])
        l.new(son,x.inputs[6]); son=x.outputs[2]
    l.new(son,b.inputs["Base Color"]); l.new(son,b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=isima; bu=n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.7; bu.inputs["Distance"].default_value=.12; l.new(yuk,bu.inputs["Height"]); l.new(bu.outputs[0],b.inputs["Normal"]); return m
def anakaya(): return jeoloji("kaya",(.17,.19,.22),(.27,.30,.34),(.40,.43,.47),katman=.30,egim=.42,catlak=(.16,.16,.42),isima=.22)
def duz(ad,renk,p=.6,metal=0,isik=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*renk,1); b.inputs["Roughness"].default_value=p; b.inputs["Metallic"].default_value=metal
    if isik: b.inputs["Emission Color"].default_value=(*renk,1); b.inputs["Emission Strength"].default_value=isik
    return m
CAMUR=doku("brown_mud_rocks_01",2.0,(.62,.58,.55),nem=.45,kabart=1.,mes=.07)
KESIT=jeoloji("zeminkesit",(.060,.038,.022),(.125,.082,.046),(.21,.145,.082),katman=1.1,cakil=.10,isima=.12); KESIT2=jeoloji("toprak",(.055,.040,.030),(.115,.080,.055),(.19,.14,.095),cakil=.07)
KERES=doku("dark_wooden_planks#k",1.7,(1.15,.72,.44),kabart=.5); KOYU=doku("dark_wooden_planks",1.8,(.72,.66,.60),kabart=.6); BEYAZ=doku("raw_plank_wall",2.2,(.66,.62,.56),kabart=.6)
TAS=bpy.data.materials.new("tas"); TAS.use_nodes=True
def granit(m):
    n=m.node_tree.nodes; l=m.node_tree.links; b=n["Principled BSDF"]; g=n.new("ShaderNodeNewGeometry"); oi=n.new("ShaderNodeObjectInfo")
    a=n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value=28; a.inputs["Detail"].default_value=4; k=n.new("ShaderNodeTexNoise"); k.inputs["Scale"].default_value=1.3; k.inputs["Detail"].default_value=9; k.inputs["Roughness"].default_value=.7
    for q in(a,k): l.new(g.outputs["Position"],q.inputs["Vector"])
    r=n.new("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.10,.10,.105,1); e[1].position=.64; e[1].color=(.36,.35,.335,1); l.new(a.outputs["Fac"],r.inputs[0])
    x=n.new("ShaderNodeMath"); x.operation="MULTIPLY_ADD"; x.inputs[1].default_value=1.3; l.new(k.outputs["Fac"],x.inputs[0]); t=n.new("ShaderNodeMapRange"); t.inputs[3].default_value=.05; t.inputs[4].default_value=.55; l.new(oi.outputs["Random"],t.inputs[0]); l.new(t.outputs[0],x.inputs[2])
    v=n.new("ShaderNodeVectorMath"); v.operation="SCALE"; l.new(r.outputs[0],v.inputs[0]); l.new(x.outputs[0],v.inputs["Scale"]); l.new(v.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.8
    u=n.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.9; u.inputs["Distance"].default_value=.08; l.new(k.outputs["Fac"],u.inputs["Height"]); l.new(u.outputs[0],b.inputs["Normal"])
granit(TAS); DEMIR=doku("rusty_metal_02",1.5,(.42,.36,.33),kabart=.3)
# kereste alın yüzü: halka deseni
UC=bpy.data.materials.new("uc"); UC.use_nodes=True
n=UC.node_tree.nodes; l=UC.node_tree.links; tc=n.new("ShaderNodeTexCoord"); oi=n.new("ShaderNodeObjectInfo"); ad=n.new("ShaderNodeVectorMath"); ad.operation="MULTIPLY_ADD"
ad.inputs[1].default_value=(1,.0,1); l.new(tc.outputs["Object"],ad.inputs[0]); cx=n.new("ShaderNodeCombineXYZ"); m1=n.new("ShaderNodeMath"); m1.operation="MULTIPLY_ADD"; m1.inputs[1].default_value=.3; m1.inputs[2].default_value=-.15; l.new(oi.outputs["Random"],m1.inputs[0]); l.new(m1.outputs[0],cx.inputs[0]); l.new(m1.outputs[0],cx.inputs[2]); l.new(cx.outputs[0],ad.inputs[2])
w=n.new("ShaderNodeTexWave"); w.wave_type="RINGS"; w.rings_direction="Y"; w.inputs["Scale"].default_value=11; w.inputs["Distortion"].default_value=2.2; w.inputs["Detail"].default_value=3; l.new(ad.outputs[0],w.inputs["Vector"])
cr=n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(.105,.058,.032,1); cr.color_ramp.elements[1].color=(.26,.155,.085,1); l.new(w.outputs[0],cr.inputs[0])
mr=n.new("ShaderNodeMapRange"); mr.inputs[3].default_value=.55; mr.inputs[4].default_value=1.2; l.new(oi.outputs["Random"],mr.inputs[0]); sc=n.new("ShaderNodeVectorMath"); sc.operation="SCALE"; l.new(cr.outputs[0],sc.inputs[0]); l.new(mr.outputs[0],sc.inputs["Scale"])
b=n["Principled BSDF"]; l.new(sc.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.85
# ---------- parçalar
_ku={}
def kutu(x0,x1,y0,y1,z0,z1,mat,pah=.012,kay=0,uc=None):
    if BOS and mat in (KERES,KOYU,TAS) and z1>TAV-.05 and x1>BOS[0] and x0<BOS[1] and y0<BOS[2]:
        o=None
        if x0<BOS[0]-.03: o=kutu(x0,BOS[0]-.001,y0,y1,z0,z1,mat,pah,kay,uc)
        if x1>BOS[1]+.03: o=kutu(BOS[1]+.001,x1,y0,y1,z0,z1,mat,pah,kay,uc)
        return o
    b=(round(x1-x0,3),round(y1-y0,3),round(z1-z0,3)); a=(b,mat.name,pah,uc and uc.name)
    if a not in _ku:
        me=bpy.data.meshes.new("k"); import bmesh; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1,matrix=M.Diagonal((*b,1)))
        if pah: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=pah,segments=2,affect="EDGES",profile=.5)
        if uc:
            for f in bm.faces:
                if f.normal.y<-.9: f.material_index=1
        bm.to_mesh(me); bm.free(); me.materials.append(mat); me.materials.append(uc) if uc else 0; _ku[a]=me
    o=bpy.data.objects.new("k",_ku[a]); o.location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2); COL.objects.link(o); return o
B=.305
def tavan():
    """22 kat, birbirine dik 12×12 inç kereste; önde alın yüzleri görünür."""
    k=0; z=TAV
    while z<TUST-.05:   # tavan katları
        if k%2:
            x=XS-1.4
            while x<XG+1.4: kutu(x+.004,x+B-.004,R.uniform(-.012,.012),2.2 if k!=1 else DER,z+.004,z+B-.004,KERES,uc=UC); x+=B
        else:
            y=0
            for j in range(4 if k else 32):
                x=XS-1.4-R.uniform(0,3)
                while x<XG+1.4: u=R.uniform(4,7); kutu(max(x,XS-1.4),min(x+u,XG+1.4)-.01,y+.004,y+B-.004,z+.004,z+B-.004,KOYU if not k else KERES); x+=u
                y+=B
        z+=B; k+=1
def duvar(x,yon):
    """V kesitli dış duvar: üstte kalın, altta demir çarık. yon=+1 → iç yüz sağda."""
    kat=int(2.9/B); 
    for i in range(kat+1):
        z=TAV-(i+1)*B; g=max(.32,1.4-1.15*i/kat); a,b_=(x-g,x) if yon>0 else (x,x+g)
        if z<ZT-.25: break
        t=a
        while t<b_-.02: kutu(t+.003,min(t+B,b_)-.003,R.uniform(-.01,.01),.9,z+.004,z+B-.004,KERES,uc=UC); t+=B
        kutu(a,b_,.9,DER,z+.004,z+B-.004,KERES)
    a,b_=(x-.30,x+.03) if yon>0 else (x-.03,x+.30); kutu(a,b_,-.02,DER,ZT-.42,ZT-.02+.12,DEMIR,.02)
    y=.5
    while y<DER:   # iç dikmeler
        kutu(x-.02,x+.2,y,y+.22,ZT-.1,TAV,KOYU) if yon>0 else kutu(x-.2,x+.02,y,y+.22,ZT-.1,TAV,KOYU); y+=1.9
HAVUZ=(6.4,3.0)
def h(x,y):
    """zemin yüksekliği: orta çukur, kenarda eşik, gürültü."""
    a=.32*noise.noise(V((x*.45,y*.45,3)))+.12*noise.noise(V((x*1.5,y*1.5,9)))+.04*noise.noise(V((x*5,y*5,1)))
    k=min(1,max(0,(min(x-XS,XG-x))/1.6)); a=a*k+.05
    a-=.22*math.exp(-((x-2.7)**2+(y-2.0)**2)/.9)+.18*math.exp(-((x+3.0)**2+(y-2.1)**2)/1.0); a+=.45*math.exp(-((x+.9)**2+(y-5.6)**2)/1.8)
    a-=(1.2 if BOS is None or not BOS else 1.35)*math.exp(-(((x-HAVUZ[0])**2+(y-HAVUZ[1])**2)/(2.9 if BOS else .75))**2)
    return ZT+a
def izgara(ad,f,nx,ny,mat):
    me=bpy.data.meshes.new(ad); me.from_pydata([f(i/nx,j/ny) for j in range(ny+1) for i in range(nx+1)],[],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)])
    me.materials.append(mat); me.shade_smooth(); o=bpy.data.objects.new(ad,me); COL.objects.link(o); return o
def zemin():
    izgara("zemin",lambda u,v:(lambda x,y:(x,y,h(x,y)))(XS-.05+u*(XG-XS+.1),v*DER),420,240,CAMUR)
    izgara("kesit",lambda u,v:(lambda x:(x,-.001+.05*noise.noise(V((x*2,v*8,0)))*(v>0)*(v<1),(h(x,0) if XS<x<XG else ZT-.05)*(1-v)+(ZT-9)*v))(XS-.35+u*(XG-XS+.7),),300,40,KESIT).rotation_euler=(0,0,0)
    # dış toprak: keson yanı, nehir yatağına kadar
    def dis(x0,x1): izgara("dis",lambda u,v:(x0+u*(x1-x0),.02+.06*noise.noise(V((u*30,v*30,2))),(YAT+.5*noise.noise(V((-6+(x0+u*(x1-x0)+60)/15,0,5))))*(1-v)+(ZT-9)*v),160,120,KESIT2)
    dis(-60,XS-1.38); dis(XG+1.38,60)
    for a,b in((XS-1.8,XS-.28),(XG+.28,XG+1.8)): izgara('dolgu',lambda u,v:(a+u*(b-a),.4,(TUST+.3)*(1-v)+(ZT-9)*v),4,4,KESIT2)
    for a,b in((XS-1.8,-TX+.3),(TX-.3,XG+1.8)): izgara('dolgu',lambda u,v:(a+u*(b-a),.05+.06*noise.noise(V((u*9,v*9,2))),(YAT+.5*noise.noise(V((-6+(a+u*(b-a)+60)/15,0,5))))*(1-v)+(TUST-.02)*v),60,50,KESIT2)
    izgara("yatak",lambda u,v:(-60+u*120,.02+v*60,YAT+.5*noise.noise(V((-6+u*8,v*6,5)))),160,60,KESIT2)
def tas():
    z=TUST; i=0
    while z<KUL-.05:
        y1=.62; x=-TX+(.55 if i%2 else 0); x1=TX
        kutu(-TX,-TX+.54,0,1.2,z,z+y1-.015,TAS,.03) if i%2 else 0
        while x<x1: u=R.choice((1.1,1.35,1.6)); u=u if x+u<x1-.7 else x1-x; o=kutu(x,x+u-.015,R.uniform(-.035,.02),1.2,z,z+y1-.015,TAS,.03); x+=u
        z+=y1; i+=1
    kutu(-TX+.1,TX-.1,.6 if not BOS else BOS[2]+.05,14,TUST,z-.3,TAS,0)
def saft(x=6.4,y=3.0):
    """su bacası: üstü açık, altı su dolu çukura dalan demir boru."""
    bpy.ops.mesh.primitive_cylinder_add(radius=.95,depth=TUST-ZT+1.4,location=(x,y,(TUST+ZT-.7)/2-.1),vertices=96); o=bpy.context.object; o.data.materials.append(DEMIR); bpy.ops.object.shade_smooth_by_angle()
    for z in (ZT+.75,ZT+1.75,ZT+2.7):
        bpy.ops.mesh.primitive_torus_add(major_radius=.97,minor_radius=.05,location=(x,y,z),major_segments=96); bpy.context.object.data.materials.append(DEMIR)
        for a in range(28):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.024,location=(x+.99*math.cos(a*.2244),y+.99*math.sin(a*.2244),z+.10),segments=10,ring_count=6) if z<ZT+1 else 0
            bpy.context.object.data.materials.append(DEMIR) if z<ZT+1 else 0
    m=duz("havuz",(.02,.028,.03),.05); bpy.ops.mesh.primitive_plane_add(size=5,location=(x-.2,y-.4,ZT-.16)); bpy.context.object.data.materials.append(m)
SUKES=None; OLC=0; YAKIN=("oda_ny","oda_bk","karar","sonda","vurgun1","emily","mum","kum","yangin1","kilit3")   # yüz ve doku yakın planı: 2K doku
def su():
    """kesit önünde yarı saydam su yüzü (derinlikle koyulaşır), arkada karanlık su, üstte dalgalı yüzey."""
    def renk(m,al):
        m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); g=n.new("ShaderNodeTexCoord"); s=n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Object"],s.inputs[0]); r=n.new("ShaderNodeMapRange"); r.inputs[1].default_value=YAT-1; r.inputs[2].default_value=0; l.new(s.outputs[2],r.inputs[0])
        c=n.new("ShaderNodeValToRGB"); e=c.color_ramp.elements; e[0].color=(.0015,.007,.010,1); e[1].color=(.030,.105,.108,1); q=e.new(.6); q.color=(.007,.032,.038,1); l.new(r.outputs[0],c.inputs[0]); em=n.new("ShaderNodeEmission"); l.new(c.outputs[0],em.inputs[0]); 
        k=n.new("ShaderNodeMapping"); k.inputs["Scale"].default_value=(.22,0,.05); k.inputs["Rotation"].default_value=(0,.35,0); l.new(g.outputs["Object"],k.inputs[0]); z=n.new("ShaderNodeTexNoise"); z.inputs["Detail"].default_value=3; l.new(k.outputs[0],z.inputs["Vector"]); y=n.new("ShaderNodeMapRange"); y.inputs[1].default_value=.35; y.inputs[2].default_value=.68; y.inputs[3].default_value=.8; y.inputs[4].default_value=2.1; l.new(z.outputs["Fac"],y.inputs[0]); l.new(y.outputs[0],em.inputs[1])
        o=n.new("ShaderNodeOutputMaterial")
        if al<1: t=n.new("ShaderNodeBsdfTransparent"); x=n.new("ShaderNodeMixShader"); x.inputs[0].default_value=al; l.new(t.outputs[0],x.inputs[1]); l.new(em.outputs[0],x.inputs[2]); l.new(x.outputs[0],o.inputs[0])
        else: l.new(em.outputs[0],o.inputs[0])
        return m
    mo,ma=renk(bpy.data.materials.new("suon"),.5),renk(bpy.data.materials.new("suarka"),1)
    for x0,x1 in(((-60,SUKES[0]),(SUKES[1],60)) if SUKES else ((-60,60),)):   # SUKES: kesonun önü/içi susuz kalsın
        izgara("suon",lambda u,v:(x0+u*(x1-x0),-.35,-.02*(1-v)+(YAT-.6)*v),60,8,mo)
        izgara("suarka",lambda u,v:(x0+u*(x1-x0),1.25+0*v,-.1*(1-v)+(YAT-1)*v),4,4,ma)
    m=duz("suyuz",(.012,.04,.05),.06); n=m.node_tree.nodes; l=m.node_tree.links; nz=n.new("ShaderNodeTexNoise"); nz.noise_dimensions="4D"; nz.inputs["Scale"].default_value=.9; nz.inputs["Detail"].default_value=5; g=n.new("ShaderNodeNewGeometry"); l.new(g.outputs["Position"],nz.inputs["Vector"])
    nz.inputs["W"].default_value=0; nz.inputs["W"].keyframe_insert("default_value",frame=1); nz.inputs["W"].default_value=9; nz.inputs["W"].keyframe_insert("default_value",frame=SON)
    bu=n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.7; bu.inputs["Distance"].default_value=.35; l.new(nz.outputs["Fac"],bu.inputs["Height"]); l.new(bu.outputs[0],n["Principled BSDF"].inputs["Normal"])
    izgara("suyuz",lambda u,v:(-300+u*600,-.36+v*600,0),4,4,m)
def ust():
    """yüzey: 1872 kıyısı siluetleri, vinç direkleri, iskele."""
    sil=duz("kiyi",(.05,.042,.045),.9); pen=duz("pencere",(1,.55,.2),.5,0,3)
    x=-170
    while x<170:
        g=R.uniform(5,13); yk=R.uniform(5,11); y=R.uniform(150,185); kutu(x,x+g,y,y+10,0,yk,sil,0)
        for _ in range(R.randint(0,3)): a=x+R.uniform(.5,g-1.2); z=R.uniform(2,yk-1.5); kutu(a,a+.6,y-.1,y,z,z+1,pen,0)
        x+=g+R.uniform(-.5,1.5)
    for x,yk in((-95,38),(62,46)): kutu(x,x+4,150,154,0,yk*.6,sil,0); bpy.ops.mesh.primitive_cone_add(radius1=2.9,depth=yk*.5,vertices=4,location=(x+2,152,yk*.6+yk*.25),rotation=(0,0,.785)); bpy.context.object.data.materials.append(sil)
    for _ in range(46): x=R.uniform(-150,150); kutu(x,x+.35,146,146.3,0,R.uniform(14,24),sil,0); z=R.uniform(9,13); kutu(x-2.6,x+2.9,146,146.2,z,z+.22,sil,0)
    dir_=duz("direk",(.10,.065,.04),.8)
    def cub(a,b,r,m=dir_):
        a,b=V(a),V(b); bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(b-a).length,location=(a+b)/2,vertices=12); o=bpy.context.object; o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler(); o.data.materials.append(m)
    for x in(-5.2,3.2): cub((x,2.2,9.6),(x,2.2,19),.16); cub((x,2.2,10.4),(x-5.2,1.4,17.2),.11); cub((x,2.2,19),(x-5.2,1.4,17.2),.03); cub((x-5.2,1.4,17.2),(x-5.2,1.4,11.6),.022); cub((x,2.2,19),(x+6,7,9.6),.022); cub((x,2.2,19),(x-2,9,9.6),.022)
    kutu(-11.0,-9.8,.8,2.0,10.95,11.6,TAS,.03)
def isik(yer,guc,renk=(1,.66,.38),r=.06,kapa=False,titre=0):
    d=bpy.data.lights.new("i","POINT"); d.energy=guc; d.color=renk; d.shadow_soft_size=r; o=bpy.data.objects.new("i",d); o.location=yer; COL.objects.link(o)
    if titre:
        for f in range(1,SON+1,3): d.energy=guc*(1+titre*noise.noise(V((f*.09,yer[0]*3,0)))); d.keyframe_insert("energy",frame=f)
    return o
LAMBA=((-5.9,1.9,85),(-1.7,4.4,95),(2.0,1.5,80),(4.4,5.6,80),(-5.2,7.4,70),(8.6,4.6,70),(-10.6,3.0,85),(11.2,2.6,75))
def lambalar(L=None):
    al=duz("alev",(1,.60,.24),.5,0,15)
    for x,y,g in(LAMBA if L is None else L):
        z=TAV-.62; kutu(x-.012,x+.012,y-.012,y+.012,z+.15,TAV,DEMIR,0); bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(x,y,z),segments=32,ring_count=20); bpy.ops.object.shade_smooth(); o=bpy.context.object; o.scale.z=1.55; o.data.materials.append(al); o.visible_shadow=False
        bpy.ops.mesh.primitive_cone_add(radius1=.17,radius2=.03,depth=.10,location=(x,y,z+.2),vertices=32); bpy.context.object.data.materials.append(DEMIR); isik((x,y,z-.02),g,titre=.35)
def esya():
    for ad,x,y,a,s in(("wine_barrel_01",-7.2,3.9,.4,1),("wine_barrel_01",-7.3,4.8,1.4,1),("wooden_crate_02",4.3,3.7,.5,1),("wooden_bucket_02",-1.0,1.35,.2,.8),("wooden_bucket_02",4.7,2.3,1,.8),("wooden_ladder",-6.9,7.6,1.2,1.7)):
        e=poz.model(ad); e.location=(x,y,h(x,y)-.02); e.rotation_euler=(0,0,a); e.scale=(s,)*3
        if ad[0]=="s": e.location.z+=.75; e.rotation_euler=(0,-.22,1.57)
    for i in range(230):
        x,y=R.uniform(XS+.3,XG-.3),R.uniform(.05,DER); 
        if (x-HAVUZ[0])**2+(y-HAVUZ[1])**2<1.8: continue
        ad=R.choice(("rock_07","rock_07","rock_09")); e=poz.model(ad); s=R.uniform(.4,1.6)*(1 if ad=="rock_07" else 2); e.location=(x,y,h(x,y)-.03*s); e.rotation_euler=(R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(0,6)); e.scale=(s,)*3
    for x in(-8.6,8.9):
        for y in(.4,3.2,6.0,8.8): kutu(x-.16,x+.16,y,y+.32,ZT-.5,TAV,KOYU,.02)
    for x,y,s in((-.6,3.0,.62),(3.7,7.4,.9),(-4.6,5.4,.55),(1.1,6.6,.7)): e=poz.model("rock_07"); s*=5.5; e.location=(x,y,h(x,y)-.03*s); e.rotation_euler=(.1,0,R.uniform(0,6)); e.scale=(s,s,s*1.1)
def topak(kok,faz,hiz):
    """kürekten savrulan toprak: atış anında uçar, yere düşer."""
    T=poz.KAZ[-1][0]; me=[]
    for i in range(4): bpy.ops.mesh.primitive_ico_sphere_add(radius=1,subdivisions=3); o=bpy.context.object; o.data.materials.append(CAMUR); [setattr(v,"co",v.co*(1+.45*noise.noise(v.co*1.4+V((i*7,0,0))))) for v in o.data.vertices]; me.append(o.data); bpy.data.objects.remove(o)
    for i in range(26):
        o=bpy.data.objects.new("top",R.choice(me)); COL.objects.link(o); o.parent=kok; s=R.uniform(.012,.05); d0=V((R.uniform(-.09,.09),R.uniform(-.09,.09),R.uniform(.0,.06))); v=V((R.uniform(1.0,2.0),R.uniform(-.3,.7),R.uniform(.6,1.7)))
        for f in range(1,SON+1):
            t=(f/FPS*hiz+faz)%T; Pu,H,*_=poz.ara(poz.KAZ,t); ek=(H-Pu).normalized(); uc=H-ek*.98
            if t<.9 or t>2.95: g=0; p=uc
            elif t<2.12: g=min(1,(t-.9)/.25); p=uc+d0+V((0,0,.03))
            else:
                if t<2.95: q=(t-2.12)/hiz; Pu,H,*_=poz.ara(poz.KAZ,2.12); ek=(H-Pu).normalized(); p=H-ek*.98+d0+v*q+V((0,0,-4.9*q*q)); g=1; p.z=max(p.z,.02)
            o.location=p; o.scale=(s*g,)*3; o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
ISCI=(("a",2.6,2.95,.12,"kaz",.3,.95,1.03),("b",-2.9,3.1,-.35,"kazma",0,1.,1.05),("c",-5.4,3.3,.55,"kaz",1.6,1.05,1.02),("d",.75,4.0,.25,"tut",.0,1,1.04),("c",4.6,7.2,-2.3,"kazma",1.1,.9,1.0),("b",-2.2,7.6,2.6,"kaz",2.,.9,1.03),("a",1.9,8.2,1.2,"kazma",.6,1.05,1.),("d",-10.4,4.2,.5,"kaz",.9,.95,1.04),("b",10.3,4.4,-.4,"kazma",1.7,.95,1.03))
def isciler(L=None):
    kr=range(1,SON+1); C=[]
    for ad,x,y,yon,har,faz,hiz,boy in(ISCI if L is None else L):
        ay=min(h(x-.15,y),h(x+.15,y),h(x,y-.2)); k,A,al=poz.kur(ad,(x,y,ay-.01),yon,har,faz,hiz,kareler=kr,boy=boy); C.append((k,A,al))
        if har=="kaz" and y<5: topak(k,faz,hiz)
        if har=="tut": fener(al)
    return C
def fener(al):
    for q in al.children_recursive: q.visible_shadow=False
    i=isik((0,0,.12),15,titre=.3); i.parent=al; cm=duz("cam",(1,.50,.18),.5,0,1.6)
    for a_,b_ in((.206,.085),(.085,.206)): bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.18)); q=bpy.context.object; q.scale=(a_,b_,.17); q.parent=al; q.visible_shadow=False; q.data.materials.append(cm)
def hava():
    """odada lamba ışığını taşıyan ince nem."""
    m=bpy.data.materials.new("nem"); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); v=n.new("ShaderNodeVolumeScatter"); v.inputs["Density"].default_value=.017; v.inputs["Color"].default_value=(1,.93,.85,1); v.inputs["Anisotropy"].default_value=.35; o=n.new("ShaderNodeOutputMaterial"); l.new(v.outputs[0],o.inputs["Volume"])
    kutu(XS,XG,.02,DER-.02,ZT-1,TAV-.01,m,0)
def dunya():
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; bg=n["Background"]
    tc=n.new("ShaderNodeTexCoord"); s=n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Generated"],s.inputs[0]); c=n.new("ShaderNodeValToRGB"); e=c.color_ramp.elements; e[0].position=.0; e[0].color=(.02,.035,.05,1); y0=e.new(.004); y0.color=(.95,.42,.16,1); e[1].position=.5; e[1].color=(.045,.10,.20,1); q=e.new(.12); q.color=(.55,.33,.27,1); l.new(s.outputs[2],c.inputs[0]); l.new(c.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.9
    d=bpy.data.lights.new("gun","SUN"); d.energy=3.4; d.color=(1,.62,.36); d.angle=.03; o=bpy.data.objects.new("gun",d); o.rotation_euler=(math.radians(66),0,math.radians(-48)); COL.objects.link(o)
def golge():
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-60.02,-.06)); o=bpy.context.object; o.scale=(400,120,1); o.data.materials.append(duz("g",(0,0,0))); o.visible_camera=o.visible_glossy=o.visible_diffuse=False
    a=bpy.data.lights.new("dolgu","AREA"); a.shape="RECTANGLE"; a.size=46; a.size_y=30; a.energy=9500; a.color=(.80,.88,1); o=bpy.data.objects.new("dolgu",a); o.location=(-14,-34,-6); o.rotation_euler=(V((0,0,-17))-o.location).to_track_quat("-Z","Y").to_euler(); o.visible_camera=False; COL.objects.link(o)
def yol(T_,D,t):
    """tekdüze olmayan aralıklı, aşmasız yumuşak eğri."""
    if len(T_)==1: return D[0]
    i=max(0,min(len(T_)-2,sum(t>=x for x in T_)-1)); e=[(D[j+1]-D[j])/(T_[j+1]-T_[j]) for j in range(len(T_)-1)]
    def eg(j):
        if j in(0,len(T_)-1): return 0 if len(T_)>2 else e[0]*.55
        a,b=e[j-1],e[j]; return 0 if a*b<=0 else 2*a*b/(a+b)
    H_=T_[i+1]-T_[i]; u=max(0,min(1,(t-T_[i])/H_)); return D[i]*(2*u**3-3*u*u+1)+eg(i)*H_*(u**3-2*u*u+u)+D[i+1]*(3*u*u-2*u**3)+eg(i+1)*H_*(u**3-u*u)
def kamera(N,odak=None,f=5.6,el=.03):
    """N: (0..1 zaman payı, konum, bakış, mercek). odak: sabit odak noktası."""
    c=bpy.data.cameras.new("k"); o=bpy.data.objects.new("k",c); COL.objects.link(o); S.camera=o; o.rotation_mode="QUATERNION"; c.dof.use_dof=f<20; c.dof.aperture_fstop=f; c.clip_start=.02; c.clip_end=3000
    T_=[a[0]*(SON-1)/FPS for a in N]; sr=R.uniform(0,90)
    for k in range(1,SON+1):
        t=(k-1)/FPS; p=V([yol(T_,[a[1][q] for a in N],t) for q in range(3)]); b=V([yol(T_,[a[2][q] for a in N],t) for q in range(3)])
        p+=V((noise.noise(V((t*.5+sr,0,0))),0,noise.noise(V((t*.5+sr,5,0)))))*el
        o.location=p; o.rotation_quaternion=(b-p).to_track_quat("-Z","Y"); c.lens=yol(T_,[a[3] for a in N],t); c.dof.focus_distance=((V(odak) if odak else b)-p).length
        for q in("location","rotation_quaternion"): o.keyframe_insert(q,frame=k)
        c.keyframe_insert("lens",frame=k); c.dof.keyframe_insert("focus_distance",frame=k)
    return o
def kesmeler(SG,f=5.6,el=.03):
    """SG: [(0..1 başlangıç, [(0..1 yerel zaman, konum, bakış, mercek)...], odak|None)] tek kamerada sert kesme."""
    c=bpy.data.cameras.new("k"); o=bpy.data.objects.new("k",c); COL.objects.link(o); S.camera=o; o.rotation_mode="QUATERNION"; c.dof.use_dof=True; c.dof.aperture_fstop=f; c.clip_start=.02; c.clip_end=3000
    bas=[int(round(s[0]*SON))+1 for s in SG]+[SON+1]
    for i,(_,N,od) in enumerate(SG):
        a,b_=bas[i],bas[i+1]-1; n=max(1,b_-a); T_=[q[0]*n/FPS for q in N]; sr=R.uniform(0,90)
        for k in range(a,b_+1):
            t=(k-a)/FPS; p=V([yol(T_,[q[1][j] for q in N],t) for j in range(3)]); b=V([yol(T_,[q[2][j] for q in N],t) for j in range(3)])
            p+=V((noise.noise(V((t*.5+sr,0,0))),0,noise.noise(V((t*.5+sr,5,0)))))*el
            o.location=p; o.rotation_quaternion=(b-p).to_track_quat("-Z","Y"); c.lens=yol(T_,[q[3] for q in N],t); c.dof.focus_distance=((V(od) if od else b)-p).length
            for z in((k-.45,) if k==a and i else ())+(k,)+((k+.45,) if k==b_ else ()):
                for q in("location","rotation_quaternion"): o.keyframe_insert(q,frame=z)
                c.keyframe_insert("lens",frame=z); c.dof.keyframe_insert("focus_distance",frame=z)
    return o
CILA=[0]
def cila():
    if CILA[0]: return
    CILA[0]=1
    for m in bpy.data.materials:
        if m.name.startswith('rock_') and m.node_tree:
            b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
            for l in list(b.inputs['Roughness'].links): m.node_tree.links.remove(l)
            b.inputs['Roughness'].default_value=.72
    tx=bpy.data.textures.new('kirisik','CLOUDS'); tx.noise_scale=.11; tx.noise_depth=2
    for o in bpy.data.objects:
        if 'shirt' in o.name and o.type=='MESH':
            q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; q=o.modifiers.new('d','DISPLACE'); q.texture=tx; q.texture_coords='LOCAL'; q.strength=.045; q.mid_level=.32
# ---------- set kurucuları
def levha():
    """New York odası: yangına karşı demir levha kaplama, perçin sıraları."""
    P_=doku("rusty_metal_02#levha",2.2,(.52,.55,.56),kabart=.25,puruz=(.45,.8)); me=None
    def per(x,y,z):
        nonlocal me
        if me is None: bpy.ops.mesh.primitive_uv_sphere_add(radius=.02,segments=8,ring_count=5); q=bpy.context.object; me=q.data; me.materials.append(P_); bpy.data.objects.remove(q)
        o=bpy.data.objects.new("per",me); o.location=(x,y,z); COL.objects.link(o)
    x=XS+.02
    while x<XG-.1:
        w_=min(1.8,XG-x)
        for z0,z1 in((ZT-.6,ZT+1.45),(ZT+1.45,TAV-.02)): kutu(x+.004,x+w_-.004,DER-.05,DER-.02,z0+.004,z1-.004,P_,.006)
        for k in range(9): per(x+.06,DER-.055,ZT+.1+k*.33)
        y=.02
        while y<DER-.1: kutu(x+.004,x+w_-.004,y,min(y+2.36,DER)-.006,TAV-.03,TAV-.004,P_,.006); y+=2.4
        x+=w_
def boru_kum(x,y,ust=None):
    ust=ust or 3; bpy.ops.mesh.primitive_cylinder_add(radius=.07,depth=ust-ZT-.35,location=(x,y,(ust+ZT+.35)/2),vertices=24); o=bpy.context.object; o.data.materials.append(DEMIR); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cone_add(radius1=.16,radius2=.07,depth=.3,location=(x,y,ZT+.3),vertices=24); bpy.context.object.data.materials.append(DEMIR)
    bpy.ops.mesh.primitive_torus_add(major_radius=.11,minor_radius=.014,location=(x,y-.14,ZT+1.35),rotation=(1.57,0,0)); bpy.context.object.data.materials.append(DEMIR)
def oda(isci=None,lamba=None,nem=.017,esyali=True,saftli=True):
    """kesit setinin tamamı."""
    tavan(); duvar(XS,1); duvar(XG,-1); zemin(); tas(); su(); lambalar(lamba)
    if saftli: saft(*HAVUZ)
    kutu(XS-.2,XG+.2,DER,DER+.3,ZT-1,TAV,BEYAZ,0); y=2.4
    while y<DER: kutu(XS,XG,y,y+.26,TAV-.24,TAV-.002,KOYU); y+=2.4
    if TIP=="ny": levha()
    if esyali: esya()
    C=isciler(isci); cila()
    if nem: hava(); bpy.data.materials["nem"].node_tree.nodes["Volume Scatter"].inputs["Density"].default_value=nem
    return C
def ciz(kod,yuzde=100,ornek=28,kareler=None,on=False,bulanik=True,poz_=.35):
    import time,ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)   # düşük öncelik: makine kullanılırken yavaşlatmasın
    poz.cycles(S,ornek); c=S.cycles; c.max_bounces=3; c.diffuse_bounces=2; c.volume_bounces=0; c.transparent_max_bounces=8; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.sample_clamp_indirect=3; c.caustics_reflective=c.caustics_refractive=False
    r=S.render; r.use_simplify=True; r.simplify_subdivision_render=6; c.texture_limit_render="2048" if kod in YAKIN else "1024"; r.resolution_x,r.resolution_y=1920,1080; r.resolution_percentage=yuzde; S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=poz_; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; r.use_motion_blur=bulanik and (not on or OLC); r.motion_blur_shutter=.4
    for f in kareler or range(1,SON+1):
        y=f"{K}/cikti/{'on2' if on else 'film'}/{kod}{'_' if on else '/'}{f:04d}.jpg"
        if not on and os.path.exists(y): continue
        t=time.time(); S.frame_set(f); r.filepath=y; bpy.ops.render.render(write_still=True); print("KARE",kod,f,round(time.time()-t,1),flush=True)
# ---------- dış mekân
def nehir_genis(gok=((.0,(.95,.42,.16)),(.12,(.55,.33,.27)),(.5,(.045,.10,.20))),guc=.9,gunes=(3.4,(1,.62,.36),66,-48),dalga=.7):
    """kesitsiz nehir: su düzlemi, iki kıyı, gökyüzü."""
    m=duz("suyuz2",(.012,.035,.045),.07); n=m.node_tree.nodes; l=m.node_tree.links; g=n.new("ShaderNodeNewGeometry"); bu=n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=dalga; bu.inputs["Distance"].default_value=.35; mt=n.new("ShaderNodeMath"); mt.operation="ADD"
    for sc,q in((.55,0),(.09,1)):
        z=n.new("ShaderNodeTexNoise"); z.noise_dimensions="4D"; z.inputs["Scale"].default_value=sc; z.inputs["Detail"].default_value=5; l.new(g.outputs["Position"],z.inputs["Vector"]); l.new(z.outputs["Fac"],mt.inputs[q])
        for f in(1,SON): z.inputs["W"].default_value=f/FPS*.38; z.inputs["W"].keyframe_insert("default_value",frame=f)
    l.new(mt.outputs[0],bu.inputs["Height"]); l.new(bu.outputs[0],n["Principled BSDF"].inputs["Normal"])
    izgara("suyuz2",lambda u,v:(-3000+u*6000,-3000+v*6000,0),2,2,m)
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new("ShaderNodeTexCoord"); s=n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Generated"],s.inputs[0]); c=n.new("ShaderNodeValToRGB"); e=c.color_ramp.elements
    e[0].position,e[0].color=gok[0][0],(*gok[0][1],1); e[1].position,e[1].color=gok[-1][0],(*gok[-1][1],1)
    for p,r in gok[1:-1]: q=e.new(p); q.color=(*r,1)
    # ince bulut
    mp=n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1.6,1.6,9); l.new(tc.outputs["Generated"],mp.inputs[0]); nz=n.new("ShaderNodeTexNoise"); nz.inputs["Detail"].default_value=7; nz.inputs["Scale"].default_value=1.7; l.new(mp.outputs[0],nz.inputs["Vector"]); r=n.new("ShaderNodeMapRange"); r.inputs[1].default_value=.52; r.inputs[2].default_value=.8; r.inputs[4].default_value=.5; l.new(nz.outputs["Fac"],r.inputs[0])
    x=n.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[7].default_value=(gok[0][1][0]*.9,gok[0][1][1]*1.05,gok[0][1][2]*1.35,1); l.new(r.outputs[0],x.inputs[0]); l.new(s.outputs[2],c.inputs[0]); l.new(c.outputs[0],x.inputs[6]); l.new(x.outputs[2],n["Background"].inputs[0]); n["Background"].inputs[1].default_value=guc
    d=bpy.data.lights.new("gun","SUN"); d.energy=gunes[0]; d.color=gunes[1]; d.angle=.02; o=bpy.data.objects.new("gun",d); o.rotation_euler=(math.radians(gunes[2]),0,math.radians(gunes[3])); COL.objects.link(o)
_BK={}
def cephe(renk,isikli):
    """1870'ler tuğla cephe: pencere ızgarası (dünya konumundan), bazıları ışıklı."""
    k=(renk,isikli)
    if k in _BK: return _BK[k]
    m=duz("cephe",renk,.85); n=m.node_tree.nodes; l=m.node_tree.links; b=n["Principled BSDF"]; g=n.new("ShaderNodeNewGeometry"); tc=n.new("ShaderNodeTexCoord"); sx=n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"],sx.inputs[0]); nn=n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Normal"],nn.inputs[0])
    M_=lambda op,a,b_=None:(lambda q:(setattr(q,"operation",op),l.new(a,q.inputs[0]) if hasattr(a,"links") else setattr(q.inputs[0],"default_value",a),(l.new(b_,q.inputs[1]) if hasattr(b_,"links") else setattr(q.inputs[1],"default_value",b_)) if b_ is not None else 0,q.outputs[0])[-1])(n.new("ShaderNodeMath"))
    yat=M_("ADD",sx.outputs[0],sx.outputs[1]); u=M_("DIVIDE",yat,2.1); v=M_("DIVIDE",sx.outputs[2],3.3); fu=M_("FRACT",u); fv=M_("FRACT",v)
    p=M_("MULTIPLY",M_("MULTIPLY",M_("GREATER_THAN",fu,.30),M_("LESS_THAN",fu,.68)),M_("MULTIPLY",M_("GREATER_THAN",fv,.28),M_("LESS_THAN",fv,.78))); p=M_("MULTIPLY",p,M_("LESS_THAN",M_("ABSOLUTE",nn.outputs[2]),.3))
    cx=n.new("ShaderNodeCombineXYZ"); l.new(M_("FLOOR",u),cx.inputs[0]); l.new(M_("FLOOR",v),cx.inputs[1]); wn=n.new("ShaderNodeTexWhiteNoise"); wn.noise_dimensions="2D"; l.new(cx.outputs[0],wn.inputs["Vector"]); y=M_("MULTIPLY",p,M_("LESS_THAN",wn.outputs["Value"],isikli))
    x=n.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=(*renk,1); x.inputs[7].default_value=(.02,.022,.028,1); l.new(p,x.inputs[0]); l.new(x.outputs[2],b.inputs["Base Color"]); b.inputs["Emission Color"].default_value=(1,.55,.22,1); l.new(M_("MULTIPLY",y,2.2),b.inputs["Emission Strength"]); _BK[k]=m; return m
def kiyilar(yakin=-1,isikli=.16,uzak=True,bos=0,tekne=True):
    """doğu-batı kıyıları x=±(243+...) — köprü ekseni x boyunca; Manhattan -x, Brooklyn +x."""
    r=random.Random(4); RK=((.20,.075,.05),(.16,.085,.06),(.22,.16,.12),(.11,.07,.06),(.24,.20,.17)); cati=duz("cati",(.05,.045,.045),.9); rih=duz("rihtim",(.10,.075,.055),.9)
    for s in(-1,1):
        kutu(*( (-3000,-268) if s<0 else (268,3000)),-2600,2600,-4,2.2,rih,0)
        for sira in range(16):
            x=s*(300+sira*34); y=-1100
            while y<1100:
                g=r.uniform(8,20); yk=r.uniform(9,19)+(4 if s<0 else 0)
                if abs(y+g/2)>24 and abs(y)<1100 and not(s>0 and sira<4 and abs(y+g/2)<bos): a=(x,x+s*r.uniform(18,28)); kutu(min(a),max(a),y,y+g-.3,2,2+yk,cephe(r.choice(RK),isikli),0); kutu(min(a)-.3,max(a)+.3,y-.1,y+g-.2,2+yk,2.7+yk,cati,0)
                y+=g+(r.uniform(6,12) if r.random()<.15 else 0)
        for j in range(5):   # kilise kuleleri
            x=s*r.uniform(380,800); y=r.uniform(-900,900); h_=r.uniform(24,40); kutu(x-3.5,x+3.5,y-3.5,y+3.5,2,h_,cephe(RK[3],0),0); bpy.ops.mesh.primitive_cone_add(radius1=4.8,depth=h_*.8,vertices=4,location=(x,y,h_*1.4),rotation=(0,0,.785)); bpy.context.object.data.materials.append(cati)
        for j in range(34):   # iskeleler ve yelkenli direkleri
            y=-1000+j*60+r.uniform(-12,12)
            if abs(y)<45 or (s>0 and abs(y)<bos*1.9): continue
            a=(s*268,s*r.uniform(205,238)); kutu(min(a),max(a),y-5,y+5,-2,1.9,rih,0)
            if r.random()<.75 and tekne: yelkenli(s*r.uniform(222,250),y+13,r.uniform(.7,1.15),1.57 if r.random()<.5 else -1.57,False)
_SIL={}
def silindir(a,b,r_,m,k=10):
    """birim silindir ağı paylaşılır, ölçek nesnede (bpy.ops çok nesnede yavaşlıyor)."""
    a,b=V(a),V(b); q=(k,m.name)
    if q not in _SIL:
        v=[(math.cos(2*math.pi*i/k),math.sin(2*math.pi*i/k),z) for z in(-.5,.5) for i in range(k)]; me=bpy.data.meshes.new("sil"); me.from_pydata(v,[],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]); me.materials.append(m)
        for p in me.polygons: p.use_smooth=len(p.vertices)==4 and k>8
        _SIL[q]=me
    o=bpy.data.objects.new("sil",_SIL[q]); o.location=(a+b)/2; o.scale=(r_,r_,(b-a).length); o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler(); COL.objects.link(o); return o
_YL={}
def birlestir(L,ad):
    for o in L: o.data=o.data.copy()
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o=bpy.context.object; d=o.data; bpy.data.objects.remove(o); return d
def tekne_govde(L,G,H,m):
    v=[];f=[]; n=14
    for i in range(n+1):
        t=i/n; w=G/2*(math.sin(math.pi*min(1,max(0,.12+.80*t)))**.55); x=(t-.5)*L; sh=.35*H*(2*t-1)**2
        v+=[(x,-w,H+sh),(x,-w*.8,0),(x,0,-H*.6),(x,w*.8,0),(x,w,H+sh)]
    for i in range(n):
        for j in range(4): a=i*5+j; f.append((a,a+1,a+6,a+5))
        f.append((i*5+4,i*5,i*5+5,i*5+9))
    f+= [(0,1,2,3,4),tuple(n*5+j for j in(4,3,2,1,0))]
    me=bpy.data.meshes.new("govde"); me.from_pydata(v,[],f); me.materials.append(m); o=bpy.data.objects.new("govde",me); COL.objects.link(o); return o
def yelkenli(x,y,s,yon,yelken=True):
    k="y" if yelken else "d"
    if k not in _YL:
        g=duz("tekne",(.035,.028,.025),.6); d=duz("direk2",(.14,.085,.05),.7); b=duz("bez",(.62,.55,.44),.9); L=[tekne_govde(34,7.5,2.6,g)]
        for px,h_ in((-9,24),(1,28),(10,25)):
            L.append(silindir((px,0,1),(px,0,h_),.22,d))
            for q,w in((.45,6.5),(.66,5.2),(.84,3.8)):
                L.append(silindir((px,-w,h_*q),(px,w,h_*q),.11,d))
                if yelken:
                    o=izgara("bez",lambda u,v,px=px,w=w,q=q,h_=h_:(px+.5+1.3*math.sin(math.pi*u)*math.sin(math.pi*v),(-w+2*w*u)*(1+.12*v),h_*(q-.19*v)),8,6,b); L.append(o)
            for a in(-3.4,3.4): L.append(silindir((px,0,h_*.9),(px-1.5,a,2.6),.035,d,5))
        _YL[k]=birlestir(L,k)
    o=bpy.data.objects.new("yelkenli",_YL[k]); o.location=(x,y,0); o.scale=(s,)*3; o.rotation_euler=(0,0,yon); COL.objects.link(o); return o
def vapur(x,y,yon=0,s=1.):
    """1870'ler yandan çarklı feribot, dumanlı."""
    if "v" not in _YL:
        b=duz("vbeyaz",(.52,.48,.42),.6); k=duz("vkoyu",(.05,.03,.025),.6); c=duz("vcam",(1,.6,.28),.4,0,2.0); L=[tekne_govde(42,12,1.6,k)]
        L+=[kutu(-17,17,-5.6,5.6,1.7,5.0,b,.1),kutu(-14,14,-4.6,4.6,5.0,7.8,b,.1),kutu(-18,18,-6,6,4.95,5.12,k,0),kutu(-15,15,-5,5,7.8,7.95,k,0),kutu(-1.6,1.6,-1.4,1.4,7.95,10,b,.05)]
        for i in range(11): L+=[kutu(-15.4+i*2.8,-14+i*2.8,-5.64,5.64,2.7,4.1,c,0),kutu(-13+i*2.35,-11.8+i*2.35,-4.64,4.64,5.8,7.0,c,0)] 
        L+=[silindir((4,0,7.8),(4,0,14.5),.75,k,20)]
        for a in(-6.3,6.3): bpy.ops.mesh.primitive_cylinder_add(radius=3.4,depth=1.6,location=(-1,a,2.2),rotation=(1.5708,0,0),vertices=32); o=bpy.context.object; o.data.materials.append(b); L.append(o)
        _YL["v"]=birlestir([o.copy() if False else o for o in L],"v")
    o=bpy.data.objects.new("vapur",_YL["v"]); o.location=(x,y,0); o.rotation_euler=(0,0,yon); o.scale=(s,)*3; COL.objects.link(o); return o
def duman(ust,yer,boy=16,r_=3.,yog=.16,renk=(.10,.095,.09)):
    m=bpy.data.materials.new("duman"); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); v=n.new("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value=(*renk,1); tc=n.new("ShaderNodeTexCoord"); z=n.new("ShaderNodeTexNoise"); z.noise_dimensions="4D"; z.inputs["Scale"].default_value=2.2; z.inputs["Detail"].default_value=6; mp=n.new("ShaderNodeMapping"); l.new(tc.outputs["Object"],mp.inputs[0]); l.new(mp.outputs[0],z.inputs["Vector"])
    for f in(1,SON): z.inputs["W"].default_value=f/FPS*.25; z.inputs["W"].keyframe_insert("default_value",frame=f); mp.inputs["Location"].default_value=(f/FPS*.12,0,0); mp.inputs["Location"].keyframe_insert("default_value",frame=f)
    ln=n.new("ShaderNodeVectorMath"); ln.operation="LENGTH"; l.new(tc.outputs["Object"],ln.inputs[0]); a=n.new("ShaderNodeMapRange"); a.inputs[1].default_value=1; a.inputs[2].default_value=.1; l.new(ln.outputs["Value"],a.inputs[0]); b=n.new("ShaderNodeMapRange"); b.inputs[1].default_value=.45; b.inputs[2].default_value=.7; l.new(z.outputs["Fac"],b.inputs[0]); c=n.new("ShaderNodeMath"); c.operation="MULTIPLY"; l.new(a.outputs[0],c.inputs[0]); l.new(b.outputs[0],c.inputs[1]); d=n.new("ShaderNodeMath"); d.operation="MULTIPLY"; d.inputs[1].default_value=yog; l.new(c.outputs[0],d.inputs[0]); l.new(d.outputs[0],v.inputs["Density"]); o=n.new("ShaderNodeOutputMaterial"); l.new(v.outputs[0],o.inputs["Volume"])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=yer); q=bpy.context.object; q.scale=(boy,r_,r_); q.data.materials.append(m); q.parent=ust; return q
KX=243.2   # ana açıklığın yarısı (1.595,5 ft)
def kule(x,boy=84.,hayal=None,yap=1.):
    """iki sivri kemerli granit kule; ayak izi 42,7×18 m → köprü ekseni x, kemerler x yönüne açılır."""
    m=hayal or TAS; a=9.0; b=21.3; dk=38.; ke=62.; L=[]
    ust_=boy*yap
    def blok(x0,x1,y0,y1,z0,z1):
        z1=min(z1,ust_)
        if z1>z0: L.append(kutu(x0,x1,y0,y1,z0,z1,m,0))
    sira=1.55; z=-3.
    while z<ust_:
        e=.0 if z<dk else .9
        for y0,y1 in((-b,-14.4),(-4.9,4.9),(14.4,b)) if z>=dk else ((-b,b),):
            if dk<=z<ke+14:   # kemer üstüne doğru daralan boşluk (sivri kemer)
                q=max(0,(z-ke)/12); gen=9.5/2*max(0,math.sqrt(max(0,1-q**1.7)) if q>0 else 1)
                if y0==-b: y1=-9.65-gen
                elif y0==-4.9: y0,y1=-9.65+gen,9.65-gen
                else: y0=9.65+gen
            blok(x-a+e,x+a-e,y0+(e if y0==-b else 0),y1-(e if y1==b else 0),z+.02,z+sira-.02)
        z+=sira
    for z0,z1,c in((dk-1.2,dk-.2,.5),(boy-7,boy-6,.5),(boy-3,boy-1.6,.9),(boy-1.6,boy,1.4)): blok(x-a-c+.9,x+a+c-.9,-b-c+.9,b+c-.9,z0,z1)
    return L
def halat(x): return 42+ (x/KX)**2*39.   # ana halat (orta nokta ~ tabliye üstü)
def kopru(m_=None,tabliye=True):
    c=m_ or duz("celik",(.16,.115,.085),.6,.3)
    CV={}
    def egri(noktalar,r_):
        if r_ not in CV:
            q=bpy.data.curves.new("h","CURVE"); q.dimensions="3D"; q.bevel_depth=r_; q.bevel_resolution=1; q.materials.append(c); o=bpy.data.objects.new("h",q); COL.objects.link(o); CV[r_]=q
        s=CV[r_].splines.new("POLY"); s.points.add(len(noktalar)-1)
        for i,p in enumerate(noktalar): s.points[i].co=(*p,1)
    td=lambda x:36.5+3.2*(1-min(1,abs(x)/KX)**2)-max(0,abs(x)-KX)*.055
    for y in(-12.6,-4.2,4.2,12.6):
        egri([(x*KX/40,y,halat(x*KX/40)) for x in range(-40,41)],.2)
        for s in(-1,1): egri([(s*(KX+i*7.1),y,81-(i/40)**.92*62) for i in range(41)],.2)
        for i in range(-52,53):
            x=i*KX/53; egri([(x,y,td(x)),(x,y,halat(x))],.032)
        for s in(-1,1):   # eğik germe halatları
            for d_ in range(1,13): x=s*KX; egri([(x,y,78),(x-s*d_*9.5,y,td(x-s*d_*9.5))],.03); egri([(x,y,78),(x+s*d_*9.5,y,td(x+s*d_*9.5))],.03)
    x=-560
    while x<560:
        z=td(x); kutu(x,x+7.9,-13,13,z-.35,z,c,0)
        for y in(-13,-4.4,4.4,13): kutu(x,x+7.9,y-.12,y+.12,z+2.5,z+2.75,c,0); silindir((x,y,z),(x+7.9,y,z+2.6),.07,c,5); kutu(x-.09,x+.09,y-.1,y+.1,z,z+2.7,c,0)
        x+=8
def boru_ada(x,y,yk):
    """inşaat hâlindeki kule adası: ahşap batardo + yarım kule + vinçler."""
    d=duz("batardo",(.12,.08,.05),.85)
    for i in range(44): a=i/44*2*math.pi; q=max(abs(math.cos(a)),abs(math.sin(a))); silindir((x+17*math.cos(a)/q,y+27*math.sin(a)/q,-3),(x+17*math.cos(a)/q,y+27*math.sin(a)/q,2.6+.4*(i%3)),.45,d,8)
    kutu(x-16.5,x+16.5,y-26.5,y+26.5,-3,1.9,d,0); kule(x,yap=yk)
    for q in(-12,12): z=max(2,84*yk); silindir((x,y+q,z),(x,y+q,z+15),.3,d); silindir((x,y+q,z+1.5),(x-10,y+q-3,z+12),.2,d); silindir((x,y+q,z+15),(x-10,y+q-3,z+12),.05,d,5); silindir((x-10,y+q-3,z+12),(x-10,y+q-3,z+4),.05,d,5); kutu(x-10.9,x-9.1,y+q-3.7,y+q-2.3,z+2.9,z+4,TAS,.04)
# ---------- parçacık (geometry nodes): p0 + v·t − ½g·t², t = kare−başlangıç
def sacma(P,Vh,T0,B_,mat,g=9.81,taban=None,omur=None,tur="kure",oran=1.):
    """P,Vh: konum/hız; T0: doğuş anı (sn); omur verilirse döngülü akış."""
    me=bpy.data.meshes.new("sac"); me.from_pydata([tuple(p) for p in P],[],[])
    for ad,tip,d in(("v","FLOAT_VECTOR",Vh),("t0","FLOAT",T0),("b","FLOAT",B_)):
        a=me.attributes.new(ad,tip,"POINT"); a.data.foreach_set("vector" if tip!="FLOAT" else "value",[c for q in d for c in q] if tip!="FLOAT" else list(d))
    o=bpy.data.objects.new("sac",me); COL.objects.link(o); G=bpy.data.node_groups.new("sac","GeometryNodeTree"); G.interface.new_socket("G",in_out="INPUT",socket_type="NodeSocketGeometry"); G.interface.new_socket("G",in_out="OUTPUT",socket_type="NodeSocketGeometry"); n=G.nodes; l=G.links
    gi=n.new("NodeGroupInput"); go=n.new("NodeGroupOutput"); st=n.new("GeometryNodeInputSceneTime")
    def at(ad,tip): q=n.new("GeometryNodeInputNamedAttribute"); q.data_type=tip; q.inputs[0].default_value=ad; return q.outputs[0]
    def mt(op,a,b=None):
        q=n.new("ShaderNodeMath"); q.operation=op
        for i,x in enumerate((a,b)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: l.new(x,q.inputs[i])
        return q.outputs[0]
    t=mt("MULTIPLY",mt("SUBTRACT",st.outputs["Seconds"],at("t0","FLOAT")),oran); can=mt("GREATER_THAN",t,0.)
    if omur: t=mt("FLOORED_MODULO",t,omur); 
    s1=n.new("ShaderNodeVectorMath"); s1.operation="SCALE"; l.new(at("v","FLOAT_VECTOR"),s1.inputs[0]); l.new(t,s1.inputs["Scale"]); cx=n.new("ShaderNodeCombineXYZ"); l.new(mt("MULTIPLY",mt("MULTIPLY",t,t),-g/2),cx.inputs[2]); ad=n.new("ShaderNodeVectorMath"); l.new(s1.outputs[0],ad.inputs[0]); l.new(cx.outputs[0],ad.inputs[1])
    sp=n.new("GeometryNodeSetPosition"); l.new(gi.outputs[0],sp.inputs[0]); l.new(ad.outputs[0],sp.inputs["Offset"]); son=sp.outputs[0]
    if taban is not None: ps=n.new("GeometryNodeInputPosition"); sx=n.new("ShaderNodeSeparateXYZ"); l.new(ps.outputs[0],sx.inputs[0]); c2=n.new("ShaderNodeCombineXYZ"); l.new(sx.outputs[0],c2.inputs[0]); l.new(sx.outputs[1],c2.inputs[1]); l.new(mt("MAXIMUM",sx.outputs[2],taban),c2.inputs[2]); s2=n.new("GeometryNodeSetPosition"); l.new(son,s2.inputs[0]); l.new(c2.outputs[0],s2.inputs["Position"]); son=s2.outputs[0]
    ic=n.new("GeometryNodeMeshIcoSphere"); ic.inputs["Radius"].default_value=1; ic.inputs["Subdivisions"].default_value=1 if len(P)>8000 else 2; sm=n.new("GeometryNodeSetMaterial"); sm.inputs["Material"].default_value=mat; l.new(ic.outputs[0],sm.inputs[0]); ip=n.new("GeometryNodeInstanceOnPoints"); l.new(son,ip.inputs[0]); l.new(sm.outputs[0],ip.inputs["Instance"])
    b=mt("MULTIPLY",at("b","FLOAT"),can)
    if omur: b=mt("MULTIPLY",b,mt("MINIMUM",1.,mt("MULTIPLY",mt("MINIMUM",t,mt("SUBTRACT",omur,t)),8.)))
    l.new(b,ip.inputs["Scale"]); l.new(ip.outputs[0],go.inputs[0]); q=o.modifiers.new("g","NODES"); q.node_group=G; return o
def cam(ad="cam",renk=(.96,.99,.98),ior=1.45,puruz=0.):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*renk,1); b.inputs["Transmission Weight"].default_value=1; b.inputs["Roughness"].default_value=puruz; b.inputs["IOR"].default_value=ior; return m
def torna(ad,prof,mat,k=96):
    """(r,z) profilini döndürür."""
    v=[(r*math.cos(2*math.pi*i/k),r*math.sin(2*math.pi*i/k),z) for r,z in prof for i in range(k)]; f=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(len(prof)-1) for i in range(k)]
    me=bpy.data.meshes.new(ad); me.from_pydata(v,[],f); me.materials.append(mat); me.shade_smooth(); o=bpy.data.objects.new(ad,me); COL.objects.link(o); return o
def alan(yer,hedef,guc,boy=1.,renk=(1,1,1)):
    d=bpy.data.lights.new("alan","AREA"); d.energy=guc; d.size=boy; d.color=renk; o=bpy.data.objects.new("alan",d); o.location=yer; o.rotation_euler=(V(hedef)-V(yer)).to_track_quat("-Z","Y").to_euler(); COL.objects.link(o); return o
def duz_dunya(renk,g=1.):
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(*renk,1); w.node_tree.nodes["Background"].inputs[1].default_value=g
def gosterge(yer,r_=.32,en=50,deger=((0,0),(1,21)),yon=0):
    """pirinç basınç göstergesi: PIL kadran + ibre (psi)."""
    ac=lambda q:math.radians(225-270*q/en); y=K+"/varlik/kadran.png"   # kadran.py üretir
    e=poz.bos("gos"); e.location=yer; e.rotation_mode="XYZ"; e.rotation_euler=(0,0,yon); m=duz("kadran",(1,1,1),.55); t=m.node_tree.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(y,check_existing=False); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    me=bpy.data.meshes.new("kadran"); q_=[(math.cos(i/96*2*math.pi),math.sin(i/96*2*math.pi)) for i in range(96)]; me.from_pydata([(r_*x,0,r_*y) for x,y in q_],[],[tuple(range(96))]); uv=me.uv_layers.new(name="uv")
    for l_ in me.loops: x,y=q_[l_.vertex_index]; uv.data[l_.index].uv=(.5+x*.5,.5+y*.5)
    me.materials.append(m); p=bpy.data.objects.new("kadran",me); COL.objects.link(p); p.parent=e; pr=duz("pirinc",(.62,.40,.14),.28,1)
    bpy.ops.mesh.primitive_torus_add(major_radius=r_*1.02,minor_radius=r_*.11,major_segments=96,minor_segments=24,rotation=(1.5708,0,0)); q=bpy.context.object; q.data.materials.append(pr); q.parent=e; bpy.ops.object.shade_smooth()
    v=[(r_*1.08*math.cos(i/48*math.pi),0) for i in range(2)]; bpy.ops.mesh.primitive_cylinder_add(radius=r_*1.10,depth=.10,location=(0,.055,0),rotation=(1.5708,0,0),vertices=96); q=bpy.context.object; q.data.materials.append(pr); q.parent=e
    b=poz.bos("ibre",e); b.location=(0,-.022,0); b.rotation_mode="XYZ"; me=bpy.data.meshes.new("i"); me.from_pydata([(-.16*r_,0,-.03*r_),(-.16*r_,0,.03*r_),(.80*r_,0,.006*r_),(.80*r_,0,-.006*r_)],[],[(0,1,2,3)]); me.materials.append(duz("ibre",(.02,.015,.012),.5)); q=bpy.data.objects.new("i",me); COL.objects.link(q); q.parent=b
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.06*r_,location=(0,-.024,0)); q=bpy.context.object; q.data.materials.append(pr); q.parent=e
    for f_ in range(1,SON+1):
        t_=(f_-1)/max(1,SON-1); w=yol([a for a,_ in deger],[c for _,c in deger],t_)+.22*noise.noise(V((f_*.35,0,0))); b.rotation_euler=(0,-ac(w),0); b.keyframe_insert("rotation_euler",frame=f_)
    return e
def keson_dis(x=0,y=0,z=0,ust=None):
    """dışarıdan bütün keson: 168×102 ft, V duvarlar, 5 ara duvar, tavan; tabanı açık."""
    e=ust or poz.bos("kesondis"); a,b,H=25.6,15.5,2.9; n0=set(bpy.data.objects); q=0
    while q<5*.305: 
        yy=-b
        if round(q/.305)%2==0:
            while yy<b: kutu(-a,a,yy+.006,min(yy+.9,b)-.006,H+q+.004,H+q+.3,KERES,.015); yy+=.9
        else:
            xx=-a
            while xx<a: kutu(xx+.006,min(xx+.9,a)-.006,-b,b,H+q+.004,H+q+.3,KERES,.015); xx+=.9
        q+=.305
    for i in range(9):
        g=.35+1.9*(i+1)/9; z0=i*.322
        for s in(-1,1): kutu(-a,a,min(s*b,s*(b-g)),max(s*b,s*(b-g)),z0+.004,z0+.318,KERES,.015); kutu(min(s*a,s*(a-g)),max(s*a,s*(a-g)),-b+g,b-g,z0+.004,z0+.318,KERES,.015)
    for s in(-1,1): kutu(-a-.02,a+.02,min(s*b*1.002,s*(b-.32)),max(s*b*1.002,s*(b-.32)),-.12,.22,DEMIR,.02); kutu(min(s*a*1.002,s*(a-.32)),max(s*a*1.002,s*(a-.32)),-b,b,-.12,.22,DEMIR,.02)
    for i in range(1,6): xx=-a+i*2*a/6; kutu(xx-.35,xx+.35,-b+1,b-1,.25,H,KOYU,.02)
    for o in set(bpy.data.objects)-n0:
        if o is not e: o.parent=e
    e.location=(x,y,z); return e
