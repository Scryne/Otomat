"""Keson sahnesi: nehir yüzeyinden taş kule ve ahşap tavan boyunca, tabanı olmayan odaya iniş. y=0 kesit düzlemi, birim metre, su yüzü z=0.
python: bash bl.sh sahne.py kareler[1,50,...|a-b] [yüzde] [örnek]"""
import bpy,os,sys,math,random
from mathutils import Vector as V,Matrix as M,noise
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import poz; K=poz.K; R=random.Random(7)
ARG=sys.argv[sys.argv.index("--")+1:]; FPS=24; SON=552
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S=bpy.context.scene; S.render.fps=FPS; S.frame_end=SON; COL=S.collection
ZT=-23.9; TAV=ZT+2.9; TUST=TAV+6.7; YAT=-11.0   # taban (78,5 ft), tavan altı (9,5 ft oda), tavan üstü (22 kat kereste), nehir yatağı (temsilî)
XS,XG,DER=-13.5,13.5,9.5; TX=9.2      # oda sol/sağ duvarı, derinlik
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
def duz(ad,renk,p=.6,metal=0,isik=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*renk,1); b.inputs["Roughness"].default_value=p; b.inputs["Metallic"].default_value=metal
    if isik: b.inputs["Emission Color"].default_value=(*renk,1); b.inputs["Emission Strength"].default_value=isik
    return m
CAMUR=doku("brown_mud_rocks_01",2.0,(.62,.58,.55),nem=.45,kabart=1.,mes=.07)
KESIT=doku("excavated_soil_wall",3.2,(.36,.37,.36),kabart=1.); KESIT2=doku("dry_riverbed_rock",4.,(.42,.37,.33),kabart=1.)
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
    while z<TUST-.05:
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
def h(x,y):
    """zemin yüksekliği: orta çukur, kenarda eşik, gürültü."""
    a=.32*noise.noise(V((x*.45,y*.45,3)))+.12*noise.noise(V((x*1.5,y*1.5,9)))+.04*noise.noise(V((x*5,y*5,1)))
    k=min(1,max(0,(min(x-XS,XG-x))/1.6)); a=a*k+.05
    a-=.22*math.exp(-((x-2.7)**2+(y-2.0)**2)/.9)+.18*math.exp(-((x+3.0)**2+(y-2.1)**2)/1.0); a+=.45*math.exp(-((x+.9)**2+(y-5.6)**2)/1.8)
    a-=1.2*math.exp(-(((x-6.4)**2+(y-3.0)**2)/.75)**2)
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
    while z<9.5:
        y1=.62; x=-TX+(.55 if i%2 else 0); x1=TX
        kutu(-TX,-TX+.54,0,1.2,z,z+y1-.015,TAS,.03) if i%2 else 0
        while x<x1: u=R.choice((1.1,1.35,1.6)); u=u if x+u<x1-.7 else x1-x; o=kutu(x,x+u-.015,R.uniform(-.035,.02),1.2,z,z+y1-.015,TAS,.03); x+=u
        z+=y1; i+=1
    kutu(-TX+.1,TX-.1,.6,14,TUST,z-.3,TAS,0)
def saft():
    """su bacası: üstü açık, altı su dolu çukura dalan demir boru."""
    bpy.ops.mesh.primitive_cylinder_add(radius=.95,depth=TUST-ZT+1.4,location=(6.4,3.0,(TUST+ZT-.7)/2-.1),vertices=96); o=bpy.context.object; o.data.materials.append(DEMIR); bpy.ops.object.shade_smooth_by_angle()
    for z in (ZT+.75,ZT+1.75,ZT+2.7):
        bpy.ops.mesh.primitive_torus_add(major_radius=.97,minor_radius=.05,location=(6.4,3.0,z),major_segments=96); bpy.context.object.data.materials.append(DEMIR)
        for a in range(28):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.024,location=(6.4+.99*math.cos(a*.2244),3+.99*math.sin(a*.2244),z+.10),segments=10,ring_count=6) if z<ZT+1 else 0
            bpy.context.object.data.materials.append(DEMIR) if z<ZT+1 else 0
    m=duz("havuz",(.02,.028,.03),.05); bpy.ops.mesh.primitive_plane_add(size=5,location=(6.2,2.6,ZT-.16)); bpy.context.object.data.materials.append(m)
def su():
    """kesit önünde yarı saydam su yüzü (derinlikle koyulaşır), arkada karanlık su, üstte dalgalı yüzey."""
    def renk(m,al):
        m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); g=n.new("ShaderNodeNewGeometry"); s=n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"],s.inputs[0]); r=n.new("ShaderNodeMapRange"); r.inputs[1].default_value=YAT-1; r.inputs[2].default_value=0; l.new(s.outputs[2],r.inputs[0])
        c=n.new("ShaderNodeValToRGB"); e=c.color_ramp.elements; e[0].color=(.0015,.007,.010,1); e[1].color=(.030,.105,.108,1); q=e.new(.6); q.color=(.007,.032,.038,1); l.new(r.outputs[0],c.inputs[0]); em=n.new("ShaderNodeEmission"); l.new(c.outputs[0],em.inputs[0]); 
        k=n.new("ShaderNodeMapping"); k.inputs["Scale"].default_value=(.22,0,.05); k.inputs["Rotation"].default_value=(0,.35,0); l.new(g.outputs["Position"],k.inputs[0]); z=n.new("ShaderNodeTexNoise"); z.inputs["Detail"].default_value=3; l.new(k.outputs[0],z.inputs["Vector"]); y=n.new("ShaderNodeMapRange"); y.inputs[1].default_value=.35; y.inputs[2].default_value=.68; y.inputs[3].default_value=.8; y.inputs[4].default_value=2.1; l.new(z.outputs["Fac"],y.inputs[0]); l.new(y.outputs[0],em.inputs[1])
        o=n.new("ShaderNodeOutputMaterial")
        if al<1: t=n.new("ShaderNodeBsdfTransparent"); x=n.new("ShaderNodeMixShader"); x.inputs[0].default_value=al; l.new(t.outputs[0],x.inputs[1]); l.new(em.outputs[0],x.inputs[2]); l.new(x.outputs[0],o.inputs[0])
        else: l.new(em.outputs[0],o.inputs[0])
        return m
    izgara("suon",lambda u,v:(-60+u*120,-.35,-.02*(1-v)+(YAT-.6)*v),60,8,renk(bpy.data.materials.new("suon"),.5))
    izgara("suarka",lambda u,v:(-60+u*120,1.25+0*v,-.1*(1-v)+(YAT-1)*v),4,4,renk(bpy.data.materials.new("suarka"),1))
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
def lambalar():
    al=duz("alev",(1,.72,.42),.5,0,38)
    for x,y,g in((-5.9,1.9,85),(-1.7,4.4,95),(2.0,1.5,80),(4.4,5.6,80),(-5.2,7.4,70),(8.6,4.6,70),(-10.6,3.0,85),(11.2,2.6,75)):
        z=TAV-.62; kutu(x-.012,x+.012,y-.012,y+.012,z+.15,TAV,DEMIR,0); bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(x,y,z),segments=16,ring_count=8); o=bpy.context.object; o.scale.z=1.7; o.data.materials.append(al); o.visible_shadow=False
        bpy.ops.mesh.primitive_cone_add(radius1=.17,radius2=.03,depth=.10,location=(x,y,z+.2),vertices=32); bpy.context.object.data.materials.append(DEMIR); isik((x,y,z-.02),g,titre=.35)
def esya():
    for ad,x,y,a,s in(("wine_barrel_01",-7.2,3.9,.4,1),("wine_barrel_01",-7.3,4.8,1.4,1),("wooden_crate_02",4.3,3.7,.5,1),("wooden_bucket_02",-1.0,1.35,.2,.8),("wooden_bucket_02",4.7,2.3,1,.8),("wooden_ladder",-6.9,7.6,1.2,1.7)):
        e=poz.model(ad); e.location=(x,y,h(x,y)-.02); e.rotation_euler=(0,0,a); e.scale=(s,)*3
        if ad[0]=="s": e.location.z+=.75; e.rotation_euler=(0,-.22,1.57)
    for i in range(230):
        x,y=R.uniform(XS+.3,XG-.3),R.uniform(.05,DER); 
        if (x-6.4)**2+(y-3)**2<1.8: continue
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
def isciler():
    kr=range(1,SON+1)
    for ad,x,y,yon,har,faz,hiz,boy in(("a",2.6,2.95,.12,"kaz",.3,.95,1.03),("b",-2.9,3.1,-.35,"kazma",0,1.,1.05),("c",-5.4,3.3,.55,"kaz",1.6,1.05,1.02),("d",.75,4.0,.25,"tut",.0,1,1.04),("c",4.6,7.2,-2.3,"kazma",1.1,.9,1.0),("b",-2.2,7.6,2.6,"kaz",2.,.9,1.03),("a",1.9,8.2,1.2,"kazma",.6,1.05,1.),("d",-10.4,4.2,.5,"kaz",.9,.95,1.04),("b",10.3,4.4,-.4,"kazma",1.7,.95,1.03)):
        ay=min(h(x-.15,y),h(x+.15,y),h(x,y-.2)); k,A,al=poz.kur(ad,(x,y,ay-.01),yon,har,faz,hiz,kareler=kr,boy=boy)
        if har=="kaz" and y<5: topak(k,faz,hiz)
        if har=="tut":
            for q in al.children_recursive: q.visible_shadow=False
            i=isik((0,0,.12),15,titre=.3); i.parent=al
            cm=duz('cam',(1,.50,.18),.5,0,1.6)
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
def kamera():
    """an (sn), konum, bakış, mercek"""
    N=[(0,(-7.5,-30,5.2),(-3.4,0,5.0),30),(1.8,(-6.8,-29,3.2),(-3.0,0,2.2),30),(5.6,(-1.6,-15,TAV+1.2),(-1.0,0,TAV+.2),28),(7.6,(-1.0,-9.2,ZT+1.75),(-.7,3,ZT+1.35),27),(11.6,(-2.4,-4.6,ZT+1.6),(-1.4,3.5,ZT+1.25),27),(14.6,(.9,-3.4,ZT+1.1),(1.2,3.2,ZT+.85),29),(17.6,(1.7,-4.6,ZT+1.35),(.8,3.2,ZT+1.15),29),(23,(-1.5,-44,-11.0),(-1.0,0,-13.2),30)]
    c=bpy.data.cameras.new("k"); o=bpy.data.objects.new("k",c); COL.objects.link(o); S.camera=o; o.rotation_mode="QUATERNION"; c.dof.use_dof=True; c.dof.aperture_fstop=5.6; c.clip_end=900
    T=[a[0] for a in N]
    def herm(D,t):   # tekdüze olmayan aralıklı yumuşak eğri (aşmasız eğimler)
        i=max(0,min(len(T)-2,sum(t>=x for x in T)-1)); e=[(D[j+1]-D[j])/(T[j+1]-T[j]) for j in range(len(T)-1)]
        def eg(j):
            if j in(0,len(T)-1): return 0
            a,b=e[j-1],e[j]; return 0 if a*b<=0 else 2*a*b/(a+b)
        H_=T[i+1]-T[i]; u=min(1,(t-T[i])/H_); return D[i]*(2*u**3-3*u*u+1)+eg(i)*H_*(u**3-2*u*u+u)+D[i+1]*(3*u*u-2*u**3)+eg(i+1)*H_*(u**3-u*u)
    for f in range(1,SON+1):
        t=(f-1)/FPS; p=V([herm([a[1][k] for a in N],t) for k in range(3)]); b=V([herm([a[2][k] for a in N],t) for k in range(3)])
        p+=V((noise.noise(V((t*.5,0,0))),0,noise.noise(V((t*.5,5,0)))))*.03
        o.location=p; o.rotation_quaternion=(b-p).to_track_quat("-Z","Y"); c.lens=herm([a[3] for a in N],t); c.dof.focus_distance=(V((b.x,3,b.z))-p).length
        for q in("location","rotation_quaternion"): o.keyframe_insert(q,frame=f)
        c.keyframe_insert("lens",frame=f); c.dof.keyframe_insert("focus_distance",frame=f)
def cila():
    for m in bpy.data.materials:
        if m.name.startswith('rock_') and m.node_tree:
            b=[x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0]
            for l in list(b.inputs['Roughness'].links): m.node_tree.links.remove(l)
            b.inputs['Roughness'].default_value=.72
    tx=bpy.data.textures.new('kirisik','CLOUDS'); tx.noise_scale=.11; tx.noise_depth=2
    for o in bpy.data.objects:
        if 'shirt' in o.name and o.type=='MESH':
            q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; q=o.modifiers.new('d','DISPLACE'); q.texture=tx; q.texture_coords='LOCAL'; q.strength=.045; q.mid_level=.32
tavan(); duvar(XS,1); duvar(XG,-1); zemin(); tas(); saft(); su(); ust(); lambalar(); esya(); isciler(); cila(); hava(); dunya(); golge(); kamera()
kutu(XS-.2,XG+.2,DER,DER+.3,ZT-1,TAV,BEYAZ,0)
y=2.4
while y<DER: kutu(XS,XG,y,y+.26,TAV-.24,TAV-.002,KOYU); y+=2.4
poz.cycles(S,int(ARG[2]) if len(ARG)>2 else 48); S.cycles.max_bounces=5; S.cycles.diffuse_bounces=3; S.cycles.volume_bounces=0; S.cycles.transparent_max_bounces=8; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.cycles.sample_clamp_indirect=3; S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
S.render.resolution_x,S.render.resolution_y=1920,1080; S.render.resolution_percentage=int(ARG[1]) if len(ARG)>1 else 50
S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=.35; S.render.image_settings.file_format="JPEG"; S.render.image_settings.quality=95
S.render.use_motion_blur=len(ARG)>3; S.render.motion_blur_shutter=.4
kl=ARG[0]; kl=range(*[int(x)+i for i,x in enumerate(kl.split("-"))]) if "-" in kl else [int(x) for x in kl.split(",")]
import time; print("KURULDU",len(bpy.data.objects))
for f in kl:
    y=f"{K}/cikti/{'kare' if len(ARG)>3 else 'on'}/{f:04d}.jpg"
    if len(ARG)>3 and os.path.exists(y): continue
    t=time.time(); S.frame_set(f); S.render.filepath=y; bpy.ops.render.render(write_still=True); print("KARE",f,round(time.time()-t,1),flush=True)
