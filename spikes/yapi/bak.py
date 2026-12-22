import bpy,os,glob
from mathutils import Vector
K=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=os.path.join(K,"karakter.blend"))
a=bpy.data.objects["iskelet_a"]
for b in a.data.bones: print("KEM",b.name,b.parent.name if b.parent else "-",[round(x,2) for x in b.head_local],[round(x,2) for x in b.tail_local]) if not any(q in b.name for q in("ring","middle","pinky")) else 0
for g in sorted(glob.glob(K+"/varlik/mod/*/*.gltf")):
    o=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g); bpy.context.view_layer.update()
    for q in set(bpy.data.objects)-o:
        if q.type=="MESH":
            v=[q.matrix_world@Vector(c) for c in q.bound_box]; print("MOD",os.path.basename(g),q.name,len(q.data.polygons),[round(min(x[i] for x in v),2) for i in range(3)],[round(max(x[i] for x in v),2) for i in range(3)])
