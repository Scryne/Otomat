# belirli karede ekrandaki noktalara ışın at, hangi nesne olduğunu yaz: KOD kare x,y ...
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); a=sys.argv[sys.argv.index("--")+1:]; sys.argv=sys.argv[:sys.argv.index("--")+1]+a[:1]
import film,bpy; from mathutils import Vector as V; T=film.T; film.F[a[0]](); S=T.S; S.frame_set(int(a[1])); d=bpy.context.evaluated_depsgraph_get(); c=S.camera; fr=c.data.view_frame(scene=S); M=c.matrix_world; o=M.translation
xs=[v.x for v in fr]; ys=[v.y for v in fr]
for p in a[2:]:
    u,w=map(float,p.split(",")); q=M@V((min(xs)+(max(xs)-min(xs))*u,max(ys)-(max(ys)-min(ys))*w,fr[0].z)); r=(q-o).normalized(); s=o.copy(); L=[]
    for _ in range(4):
        h,k,n,i,ob,m=S.ray_cast(d,s,r)
        if not h: break
        bb=[ob.matrix_world@V(q) for q in ob.bound_box]; L.append((ob.name,(ob.data.materials[0].name if ob.data.materials else ""),[round(x,2) for x in k],[(round(min(q[j] for q in bb),1),round(max(q[j] for q in bb),1)) for j in range(3)])); s=k+r*.01
    print("ISIN",p,L,flush=True)
