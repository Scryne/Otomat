"""İşçi hareketleri. Alet bir yay gibi çözülür (uç P, sap sonu H), eller alete IK ile bağlanır, parmaklar sapı kavrar.
Yerel uzay: işçi -Y yönüne bakar, zemin z=0. kur(ad,yer,yon,hareket,faz) her kare için anahtar yazar."""
import bpy,os,math
from mathutils import Vector as V,Matrix as M,Quaternion as Q
K=os.path.dirname(os.path.abspath(__file__))
# (an, P uç, H sap sonu, leğen (x,y,z), öne eğilme°, burulma°, alet yuvarlanma°)
KAZ=[(0,(.10,-.98,.16),(-.12,-.24,.90),(0,.02,-.15),44,4,0),(.55,(.10,-1.06,-.10),(-.06,-.42,.74),(.02,-.05,-.21),56,2,0),
 (.85,(.10,-1.08,-.13),(-.06,-.36,.66),(.02,-.04,-.24),58,2,0),(1.25,(.12,-1.12,.12),(-.14,-.20,.62),(0,.02,-.22),52,0,0),
 (1.75,(.40,-1.0,.62),(-.26,-.26,.84),(-.02,.04,-.12),36,10,0),(2.15,(1.02,-.52,.98),(-.02,-.38,.96),(.04,.03,-.07),20,34,55),
 (2.45,(.98,-.55,.92),(-.04,-.37,.95),(.04,.03,-.07),21,32,80),(3.1,(.10,-.98,.16),(-.12,-.24,.90),(0,.02,-.15),44,4,0)]
KAZMA=[(0,(.0,-.95,.35),(-.02,-.28,.90),(0,.02,-.11),40,0,0),(.75,(-.22,-.05,1.98),(-.05,-.42,1.22),(0,.05,-.03),0,-10,0),
 (1.0,(-.20,.05,1.98),(-.05,-.42,1.26),(0,.06,-.03),-4,-11,0),(1.35,(.0,-1.02,.02),(-.02,-.36,.74),(0,-.02,-.20),54,2,0),
 (1.55,(.0,-1.02,.0),(-.02,-.36,.74),(0,-.02,-.21),55,2,0),(2.0,(.0,-.90,.12),(-.02,-.26,.80),(0,.0,-.18),50,0,0),(2.6,(.0,-.95,.35),(-.02,-.28,.90),(0,.02,-.11),40,0,0)]
MATKAP=[(0,(-.02,-.42,2.42),(0,-.40,1.32),(0,.0,-.04),-6,0,0),(.5,(-.02,-.42,2.47),(0,-.40,1.37),(0,.0,-.02),-7,2,0),(1.,(-.02,-.42,2.42),(0,-.40,1.32),(0,.0,-.04),-6,0,0)]
ELSIZ=('tut','dur','egil','otur')
def ara(L,t):
    t=t%L[-1][0]
    for a,b in zip(L,L[1:]):
        if t<=b[0]: break
    u=(t-a[0])/(b[0]-a[0]); u=u*u*(3-2*u); f=lambda x,y:V(x).lerp(V(y),u); s=lambda i:a[i]+(b[i]-a[i])*u
    return f(a[1],b[1]),f(a[2],b[2]),f(a[3],b[3]),s(4),s(5),s(6)
_gl={}
def model(ad,tur="mod"):
    """glTF'yi bir kez al, sonra aynı ağları paylaşan kopya ver (tek boş nesneye bağlı)."""
    if ad not in _gl:
        o=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{K}/varlik/mod/{ad}/{ad}.gltf"); bpy.context.view_layer.update()
        _gl[ad]=[(q.data,q.matrix_world.copy()) for q in set(bpy.data.objects)-o if q.type=="MESH"]
        for q in set(bpy.data.objects)-o: bpy.data.objects.remove(q)
    e=bpy.data.objects.new(ad,None); e.empty_display_size=.1; bpy.context.scene.collection.objects.link(e)
    for d,m in _gl[ad]:
        q=bpy.data.objects.new(ad+"_p",d); q.matrix_world=m; q.parent=e; bpy.context.scene.collection.objects.link(q)
    return e
def bos(ad,ust=None):
    e=bpy.data.objects.new(ad,None); e.empty_display_size=.05; bpy.context.scene.collection.objects.link(e); e.parent=ust; e.rotation_mode="QUATERNION"; return e
def cerceve(x,y):
    """x tam, y dikleştirilmiş, z=x×y sütunlu dönüş."""
    x=x.normalized(); y=(y-x*y.dot(x)).normalized(); z=x.cross(y); return M((x,y,z)).transposed()
def yerel(b,R):
    r=b.matrix_local.to_3x3(); return (r.inverted()@R@r).to_quaternion()
def kur(ad,yer,yon,hareket,faz=0.,hiz=1.,kareler=range(1,481),fps=24,boy=1.,eller=None):
    with bpy.data.libraries.load(K+"/karakter.blend") as (g,h): h.collections=["isci_"+ad]
    c=h.collections[0]; bpy.context.scene.collection.children.link(c)
    A=[o for o in c.objects if o.type=="ARMATURE"][0]; kok=bos("kok_"+ad); kok.location=yer; kok.rotation_quaternion=Q((0,0,1),yon); kok.scale=(boy,)*3
    A.parent=kok; A.location=(0,0,0); B=A.data.bones; P=A.pose.bones
    for p in P: p.rotation_mode="QUATERNION"
    # ayaklar
    ay={"l":(V((.17,-.30,0)),.18),"r":(V((-.19,.20,0)),-.45)} if hareket not in ELSIZ else {"l":(V((.15,-.52,0)),.15),"r":(V((-.15,-.46,0)),-.15)} if hareket=="otur" else {"l":(V((.13,-.06,0)),.2),"r":(V((-.13,.06,0)),-.3)}
    for y,(p,d) in ay.items():
        h_=B["foot_"+y].head_local; e=bos("ayak_"+y,kok); e.location=V((p.x,p.y,h_.z)); e.rotation_quaternion=(M.Rotation(d,3,"Z")@B["foot_"+y].matrix_local.to_3x3()).to_quaternion()
        d_=bos("diz_"+y,kok); d_.location=(p.x*1.6,-1.6,.6)
        k=P["calf_"+y].constraints.new("IK"); k.target=e; k.pole_target=d_; k.chain_count=2; k.pole_angle=kutup(B,"thigh_"+y,"calf_"+y,V((0,-1,0)))
        k=P["foot_"+y].constraints.new("COPY_ROTATION"); k.target=e
    # eller
    el={}
    for y in "lr":
        w=B["hand_"+y].head_local; f=(B["middle_01_"+y].head_local-w); u=(B["index_01_"+y].head_local-B["pinky_01_"+y].head_local)
        F=cerceve(u,f); el[y]=(F,B["hand_"+y].matrix_local.to_3x3(),f.length)
        e=bos("el_"+y,kok); d=bos("dirsek_"+y,kok)
        k=P["lowerarm_"+y].constraints.new("IK"); k.target=e; k.pole_target=d; k.chain_count=2; k.pole_angle=kutup(B,"upperarm_"+y,"lowerarm_"+y,V((0,1,-.3)))
        k=P["hand_"+y].constraints.new("COPY_ROTATION"); k.target=e
        el[y]+=(e,d)
        # avuç yönü: başparmak tarafından bağımsız, parmak ucu bükülme yönü
        uc=B["middle_03_"+y].tail_local-B["middle_01_"+y].head_local; n=F.col[2]; s=1 if uc.dot(n)>0 else -1
        el[y]+=(s,)
        if hareket not in ELSIZ or (hareket=="tut" and y=="l") or (eller and y in eller):
            for pr in("index","middle","ring","pinky"):
                for i,a in ((1,48),(2,62),(3,45)):
                    b=P[f"{pr}_0{i}_{y}"]; b.rotation_quaternion=yerel(B[b.name],M.Rotation(math.radians(a)*s,3,F.col[0]))
            for i,a in ((1,20),(2,30),(3,30)):
                b=P[f"thumb_0{i}_{y}"]; b.rotation_quaternion=yerel(B[b.name],M.Rotation(math.radians(a)*s,3,F.col[0]))
    if hareket in("dur","egil","otur"): alet=bos("yok",kok)
    elif hareket=="matkap": alet=bos("matkap",kok); bpy.ops.mesh.primitive_cylinder_add(radius=.016,depth=1.25,location=(0,0,-.02)); q=bpy.context.object; q.parent=alet; q.data.materials.append(bpy.data.materials.get("rusty_metal_02") or bpy.data.materials.new("m"))
    else: alet=model({"kaz":"rusted_spade_01","kazma":"picke_dirty_01","tut":"wooden_lantern_01"}[hareket]); alet.parent=kok; alet.rotation_mode="QUATERNION"
    LL={"kaz":KAZ,"kazma":KAZMA,"matkap":MATKAP}.get(hareket); eski={}; kay=None; asim=0
    def yaz(o,yol,deg,f):
        if yol=="rotation_quaternion":
            n=(o.id_data.name,o.name); 
            if n in eski and eski[n].dot(deg)<0: deg=-deg
            eski[n]=deg.copy()
        setattr(o,yol,deg); o.keyframe_insert(yol,frame=f)
    for f in kareler:
        t=f/fps*hiz+faz; nef=math.sin(t*1.9)
        if LL: Pu,H,pel,eg,bur,yuv=ara(LL,t)
        else: Pu,H,pel,eg,bur,yuv=None,None,V((.012*math.sin(t*.7),0,-.015)),3+nef,6*math.sin(t*.45),0
        if hareket=="dur": bur*=.6
        if hareket=="egil": q_=.5+.5*math.sin(t*1.3); pel=V((0,.10,-.20-.03*q_)); eg=54+7*q_; bur=5*math.sin(t*.8)
        if hareket=="otur": pel=V((0,.02,-.46)); eg=6+nef*.6; bur=2*math.sin(t*.3)
        Rp=M.Rotation(math.radians(bur*.35),3,"Z")@M.Rotation(math.radians(eg*.45),3,"X")
        W=M.Translation(pel)@M.Translation(B["pelvis"].head_local)@Rp.to_4x4()@M.Translation(-B["pelvis"].head_local)
        p=P["pelvis"]; yaz(p,"location",B["pelvis"].matrix_local.to_3x3().inverted()@pel,f); yaz(p,"rotation_quaternion",yerel(B["pelvis"],Rp),f)
        for b,w in(("spine_01",.18),("spine_02",.18),("spine_03",.24)):
            R=M.Rotation(math.radians(bur*.21),3,"Z")@M.Rotation(math.radians(eg*w+nef*.6),3,"X"); yaz(P[b],"rotation_quaternion",yerel(B[b],R),f); W=W@M.Translation(B[b].head_local)@R.to_4x4()@M.Translation(-B[b].head_local)
        yaz(P["head"],"rotation_quaternion",yerel(B["head"],M.Rotation(math.radians(-eg*.25+(4 if LL else 2)),3,"X")@M.Rotation(math.radians(0 if LL else 22*math.sin(t*.4)),3,"Z")),f)
        if LL:
            ek=(H-Pu).normalized(); boyA=1.08; Pu=H-ek*boyA
            # alet: +Z sapa (H) doğru; yüzey normali yukarı bakar, atışta yuvarlanır
            yan=ek.cross(V((0,0,1))).normalized(); R=M.Rotation(math.radians(yuv),3,ek)@cerceve(yan,ek.cross(yan)).to_3x3()
            Z=M((R.col[0],-R.col[1] if False else ek.cross(R.col[0]),ek)).transposed()
            if hareket in("kaz","matkap"): yaz(alet,"location",Pu+ek*.5,f)
            else:
                Z=Z@M.Rotation(math.pi,3,"X")@M.Rotation(math.pi/2,3,"Z"); yaz(alet,"location",Pu+ek*.72,f)
            yaz(alet,"rotation_quaternion",Z.to_quaternion(),f)
            tut={"r":H-ek*.07,"l":H-ek*(.56 if hareket=="kaz" else .42)}
        elif hareket!="tut": tut={k:v[0] for k,v in (eller or {}).items()}; ek=V((1,0,0))
        else:
            L=V((.36+.01*math.sin(t*.7),-.42,1.34+.01*nef)); ek=V((.55,-.8,0)).normalized()
            yaz(alet,"location",L-V((0,0,.50)),f); yaz(alet,"rotation_quaternion",Q((1,0,0),.05*math.sin(t*2.1))@Q((0,0,1),math.atan2(ek.y,ek.x)),f)
            tut={"l":L}
        for y,(F,Rh,uz,e,d,s) in el.items():
            omuz=W@B["upperarm_"+y].head_local
            yaz(d,"location",omuz+W.to_3x3()@V((.45 if y=="l" else -.45,.8,-.45)),f)
            if y not in tut:
                sg=1 if y=="l" else -1
                if hareket=="egil": hp=V((sg*.13,-.30,.80)); g=V((-sg*.9,-.2,-.1)); ux=V((0,-.2,1))
                elif hareket=="otur": hp=V((sg*.17,-.34,.60)); g=V((0,-1,-.2)); ux=V((-sg,0,0))
                else: hp=V((sg*.27,-.06+.02*math.sin(t*.6+sg),.86)); g=V((0,-.15,-1)); ux=V((0,-1,0))
                yaz(e,"location",hp,f); hed=cerceve(ux,g); yaz(e,"rotation_quaternion",(hed@F.inverted()@Rh).to_quaternion(),f); continue
            G=tut[y]
            if LL and y=="l":  # sol el, kolun yetiştiği en uzak noktaya kadar sapta kayar
                u_=.56 if hareket=="kaz" else .42
                while u_>.16 and ((H-ek*u_)-omuz).length>.485: u_-=.01
                kay=kay*.6+u_*.4 if kay else u_; G=H-ek*kay
            asim=max(asim,(G-omuz).length); g=(G-omuz); g=(g-ek*g.dot(ek)).normalized()
            # avuç sapa bakar: parmaklar g'ye dik gelir, avuç normali g yönünde
            eks=ek if (y=="l") else ek
            if not LL: ek=V((1,0,0)) if hareket!='tut' else ek; eks=-ek
            en=None
            for us in(eks,-eks):
                nz=g*s; fy=nz.cross(us); aday=cerceve(us,fy)
                puan=fy.dot(V((-1 if y=="l" else 1,0,-.35)))
                if en is None or puan>en[0]: en=(puan,aday,fy)
            _,hed,fy=en
            yaz(e,"location",G-g*.035-fy.normalized()*uz*.95,f); yaz(e,"rotation_quaternion",(hed@F.inverted()@Rh).to_quaternion(),f)
    print('ERISIM',ad,hareket,round(asim,2)); return kok,A,alet
def kutup(B,ust,alt,istenen):
    """Blender kutup açısı: üst kemiğin X ekseni ile istenen kutup yönü arasındaki işaretli açı."""
    b=B[ust]; bas=b.head_local; yon_=(B[alt].tail_local-bas); proj=istenen-yon_*(istenen.dot(yon_)/yon_.dot(yon_)); x=b.matrix_local.to_3x3().col[0]; y=yon_.normalized()
    x=(x-y*x.dot(y)).normalized(); proj.normalize(); a=x.angle(proj)
    return -a if x.cross(proj).dot(y)>0 else a
def cycles(s,ornek=48):
    s.render.engine="CYCLES"; s.cycles.samples=ornek; s.cycles.use_denoising=True; s.cycles.denoiser="OPTIX"
    p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="OPTIX"; p.get_devices()
    for d in p.devices: d.use=d.type=="OPTIX"
    s.cycles.device="GPU"; s.render.use_persistent_data=True
if __name__=="__main__":
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    kr=range(1,82); kur("a",(-2.6,0,0),0,"kaz",kareler=kr); kur("b",(0,0,0),.5,"kazma",kareler=kr); kur("c",(2.2,0,0),.9,"kaz",1.5,kareler=kr); kur("d",(3.7,0,0),.2,"tut",kareler=kr)
    s=bpy.context.scene; cycles(s,12); s.render.resolution_x,s.render.resolution_y=960,400
    bpy.ops.mesh.primitive_plane_add(size=20)
    c=bpy.data.objects.new("k",bpy.data.cameras.new("k")); s.collection.objects.link(c); s.camera=c; c.location=(.6,-5.6,1.7); c.rotation_euler=(1.42,0,0); c.data.lens=30
    L=bpy.data.lights.new("l","AREA"); L.energy=700; L.size=3; o=bpy.data.objects.new("l",L); o.location=(-2,-4,5); o.rotation_euler=(.65,0,-.4); s.collection.objects.link(o)
    s.world=s.world or bpy.data.worlds.new("w"); s.world.use_nodes=True; s.world.node_tree.nodes["Background"].inputs[1].default_value=.6
    for f in (1,14,21,31,43,53,60,75): s.frame_set(f); s.render.filepath=f"{K}/cikti/poz/{f:03d}.png"; bpy.ops.render.render(write_still=True)
