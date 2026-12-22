import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.argv=sys.argv[:sys.argv.index("--")+1]+["kum"]
import film,bpy; film.F["kum"]()
L=[]
for i in bpy.data.images:
    if i.users and i.size[0]: b=(4 if i.is_float else 1)*(4 if i.depth not in(8,16) else 1); L.append((i.size[0]*i.size[1]*b/1e6,i.name,i.size[0],i.depth,i.is_float,i.users))
L.sort(reverse=True); print("TOPLAM_MB",round(sum(l[0] for l in L)),len(L))
for l in L[:22]: print("IMG",round(l[0]),*l[1:])
v=sum(len(o.data.vertices) for o in bpy.data.objects if o.type=="MESH"); print("NESNE",len(bpy.data.objects),"MESH",len(bpy.data.meshes),"KOSE",sum(len(m.vertices) for m in bpy.data.meshes),"TOPLU",v)
for m in sorted(bpy.data.meshes,key=lambda m:-len(m.vertices))[:8]: print("M",m.name,len(m.vertices),m.users)
