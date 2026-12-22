import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); a=sys.argv[sys.argv.index("--")+1:]; sys.argv=sys.argv[:sys.argv.index("--")+1]+a[:1]
import film,bpy,poz; T=film.T; film.F[a[0]](); S=T.S; c=S.cycles; T.ciz(a[0],10,2,[1],True); S.render.resolution_percentage=100; c.samples=16; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.4
k=[40]
def d(ad):
    L=[]
    for i in range(3): k[0]+=1; S.frame_set(k[0]); S.render.filepath=f"{T.K}/cikti/olcum/v_{ad}.jpg"; t=time.time(); bpy.ops.render.render(write_still=True); L.append(round(time.time()-t,1))
    print("OLC",ad,L,flush=True)
d("temel"); S.render.use_motion_blur=False; d("bulaniksiz"); S.render.use_motion_blur=True
c.max_bounces=3; c.diffuse_bounces=2; d("sekme2"); c.samples=8; d("ornek8"); c.samples=16
c.use_light_tree=False; d("isikagacsiz"); c.use_light_tree=True
m=[o for o in bpy.data.objects if o.data and getattr(o.data,"materials",None) and any(x and x.name.startswith("nem") for x in o.data.materials)]
for o in m: o.hide_render=True
d("hazesiz")
