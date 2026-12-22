"""Poly Haven (CC0) indirici: python ph.py tex|mod çözünürlük ad..."""
import json,sys,urllib.request as u,os
from concurrent.futures import ThreadPoolExecutor as T
tur,coz,adlar=sys.argv[1],sys.argv[2],sys.argv[3:]
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),"varlik")
def al(a): return u.urlopen(u.Request(a,headers={"User-Agent":"asset-fetch/1.0"}),timeout=50).read()
def in_(a,y):
    os.makedirs(os.path.dirname(y),exist_ok=True)
    if not os.path.exists(y): open(y,"wb").write(al(a))
def bir(ad):
    try:
        f=json.loads(al(f"https://api.polyhaven.com/files/{ad}")); d=os.path.join(K,tur,ad)
        if tur=="tex":
            for m in ("Diffuse","nor_gl","Rough","Displacement","AO"):
                if m in f:
                    q=f[m].get(coz) or f[m]["1k"]; q=q.get("jpg") or q["png"]; in_(q["url"],os.path.join(d,m+os.path.splitext(q["url"])[1]))
        else:
            g=f["gltf"][coz]["gltf"]; in_(g["url"],os.path.join(d,ad+".gltf"))
            for r,q in g["include"].items():
                p=os.path.normpath(os.path.join(d,r))
                assert p.startswith(os.path.normpath(d)); in_(q["url"],p)
        return ad+" tamam"
    except Exception as e: return f"{ad} HATA {type(e).__name__} {e}"
print(*T(6).map(bir,adlar),sep="\n")
