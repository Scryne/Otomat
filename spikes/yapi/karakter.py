"""1870'ler işçileri: MPFB (CC0) gövde + kıyafet + iskelet. Çıktı: karakter.blend (koleksiyon başına bir işçi)."""
import bpy,os,sys,importlib,random
K=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(K,"blkul/extensions/.user/user_default/mpfb/data")
import addon_utils
M="bl_ext.user_default.mpfb"
if M not in bpy.context.preferences.addons: addon_utils.enable(M,default_set=False)
HS=importlib.import_module(M+".services.humanservice").HumanService
TS=importlib.import_module(M+".services.targetservice").TargetService
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
def mh(tur,ad):
    d=os.path.join(D,tur,ad); return os.path.join(d,[f for f in os.listdir(d) if f.endswith(".mhclo")][0])
def boya(o,renk,kir=.5):
    """Kıyafet dokusunu soluk iş kumaşına çevir: doku parlaklığı × renk × kir lekesi."""
    if not o.data.materials: 
        y=bpy.data.materials.new(o.name); y.use_nodes=True; o.data.materials.append(y)
    for s in o.material_slots:
        m=s.material; 
        if not m or not m.node_tree: continue
        n=m.node_tree.nodes; l=m.node_tree.links
        b=[x for x in n if x.type=="BSDF_PRINCIPLED"]
        if not b: continue
        b=b[0]; g=b.inputs["Base Color"]
        bw=n.new("ShaderNodeRGBToBW"); 
        if g.links: l.new(g.links[0].from_socket,bw.inputs[0]); kay=bw.outputs[0]
        else: kay=None
        mr=n.new("ShaderNodeMapRange"); mr.inputs[1].default_value=0; mr.inputs[2].default_value=.6; mr.inputs[3].default_value=.45; mr.inputs[4].default_value=1.15
        if kay: l.new(kay,mr.inputs[0])
        else: mr.inputs[0].default_value=.4
        nz=n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=6; nz.inputs["Detail"].default_value=8
        tc=n.new("ShaderNodeTexCoord"); l.new(tc.outputs["Object"],nz.inputs["Vector"])
        r=n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.42; r.color_ramp.elements[1].position=.62
        l.new(nz.outputs["Fac"],r.inputs[0])
        mx=n.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.inputs[6].default_value=(*renk,1); mx.inputs[7].default_value=(.055,.038,.024,1)
        ml=n.new("ShaderNodeMath"); ml.operation="MULTIPLY"; ml.inputs[1].default_value=kir; l.new(r.outputs[0],ml.inputs[0]); l.new(ml.outputs[0],mx.inputs[0])
        v=n.new("ShaderNodeVectorMath"); v.operation="SCALE"; l.new(mx.outputs[2],v.inputs[0]); l.new(mr.outputs[0],v.inputs["Scale"]); l.new(v.outputs[0],g)
        b.inputs["Roughness"].default_value=.92
        for q in ("Specular IOR Level",): b.inputs[q].default_value=.2
KIYAFET={ # ad: (ten, yaş, kas, kilo, boy, [(tür, ad, renk, kir)], saç)
 "a":("middleage_caucasian_male",.62,.8,.5,.5,[("clothes","elvs_male_shirt_untucked_bd1",(.42,.36,.27),.7),("clothes","toigo_wool_pants",(.075,.06,.05),.6),("clothes","toigo_ankle_boots_male",(.05,.032,.02),.6),("clothes","jujube_newsboy_cap",(.09,.075,.06),.4)],"short02"),
 "b":("young_caucasian_male",.5,.85,.45,.5,[("clothes","toigo_wool_pants",(.10,.085,.07),.7),("clothes","toigo_ankle_boots_male",(.045,.03,.02),.6)],"short01"),
 "c":("middleage_african_male",.55,.8,.5,.52,[("clothes","toigo_basic_tucked_t-shirt",(.35,.30,.23),.75),("clothes","toigo_wool_pants",(.06,.065,.075),.6),("clothes","toigo_ankle_boots_male",(.05,.032,.02),.6)],"short04"),
 "d":("old_caucasian_male",.8,.6,.55,.5,[("clothes","elvs_male_shirt_untucked_bd1",(.17,.075,.055),.6),("clothes","toigo_wool_pants",(.085,.07,.05),.6),("clothes","toigo_ankle_boots_male",(.04,.028,.02),.6),("clothes","fedora01",(.07,.055,.04),.5)],None),
 "e":("young_caucasian_male2",.56,.6,.5,.55,[("clothes","toigo_male_suit_3",(.055,.052,.055),.25),("clothes","toigo_ankle_boots_male",(.03,.022,.018),.4),("clothes","wdg_scruffy_beard",None,0)],"short02"),
 "g":("old_caucasian_male",.82,.5,.55,.52,[("clothes","toigo_male_double-breasted_suit",(.09,.085,.08),.15),("clothes","toigo_ankle_boots_male",(.03,.022,.018),.3),("clothes","wdg_scruffy_beard",(.30,.29,.28),0)],"short01"),
 "f":("young_caucasian_female",.56,.5,.45,.5,[("clothes","toigo_fisherman_sweater",(.10,.028,.035),.1),("clothes","toigo_long_full_skirt",(.075,.022,.028),.1),("clothes","toigo_ankle_boots_female",(.03,.02,.02),.2)],"rehmanpolanski_hair_bun_brown"),
}
for i,(ad,(ten,yas,kas,kilo,boy,kiy,sac)) in enumerate(KIYAFET.items()):
    md=TS.get_default_macro_info_dict(); md.update(gender=0.0 if 'female' in ten else 1.0,age=yas,muscle=kas,weight=kilo,height=boy,proportions=.6)
    r="african" if "african" in ten else "caucasian"; md["race"]={k:float(k==r) for k in ("asian","caucasian","african")}
    once=set(bpy.data.objects)
    h=HS.create_human(macro_detail_dict=md,feet_on_ground=True); h.name="isci_"+ad
    arm=HS.add_builtin_rig(h,"game_engine"); arm.name="iskelet_"+ad
    HS.set_character_skin(os.path.join(D,"skins",ten,[f for f in os.listdir(os.path.join(D,"skins",ten)) if f.endswith(".mhmat")][0]),h,skin_type="MAKESKIN")
    for t,x,renk,kir in kiy:
        try: o=HS.add_mhclo_asset(mh(t,x),h,asset_type="Clothes",subdiv_levels=0); renk and boya(o,renk,kir); (lambda q:(setattr(q,'strength',.014),setattr(q,'mid_level',0)))(o.modifiers.new('d','DISPLACE')) if 'sweater' in x else 0
        except Exception as e: print("KIYAFET HATA",x,type(e).__name__,e)
    for t,x in ([("hair",sac)] if sac else [])+[("eyes","low-poly"),("eyebrows","eyebrow001")]:
        try: HS.add_mhclo_asset(mh(t,x),h,asset_type=t.capitalize(),subdiv_levels=0)
        except Exception as e: print("PARCA HATA",x,type(e).__name__,e)
    c=bpy.data.collections.new("isci_"+ad); bpy.context.scene.collection.children.link(c)
    for o in set(bpy.data.objects)-once:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    print("ISCI",ad,[o.name for o in c.objects],round(h.dimensions.z,2))
    if i==0: print("KEMIK",[b.name for b in arm.data.bones])
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(K,"karakter.blend"),compress=True)
# deneme karesi
for i,a in enumerate(KIYAFET): bpy.data.objects["iskelet_"+a].location.x=i*1.05-3.1
s=bpy.context.scene; s.render.engine="CYCLES"; s.cycles.samples=48; s.cycles.use_denoising=True
p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="OPTIX"; p.get_devices()
for d in p.devices: d.use=d.type=="OPTIX"
s.cycles.device="GPU"; s.render.resolution_x,s.render.resolution_y=1280,720
c=bpy.data.objects.new("k",bpy.data.cameras.new("k")); s.collection.objects.link(c); s.camera=c; c.location=(0,-8.2,1.2); c.rotation_euler=(1.5,0,0); c.data.lens=40
for loc,e,r in (((-3,-3,3),250,(1,.7,.4)),((3,2,2.5),200,(.5,.75,1)),((0,-5,2),60,(1,.9,.8))):
    L=bpy.data.lights.new("l","AREA"); L.energy=e; L.color=r; L.size=1; o=bpy.data.objects.new("l",L); o.location=loc; s.collection.objects.link(o)
    import mathutils; o.rotation_euler=(mathutils.Vector((0,0,1))-o.location).to_track_quat("-Z","Y").to_euler()
s.render.filepath=os.path.join(K,"cikti/karakter.png"); bpy.ops.render.render(write_still=True)
