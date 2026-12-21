import json,sys,requests
from concurrent.futures import ThreadPoolExecutor
W="within_box(the_geom,41.965,-87.735,41.805,-87.575)"
U="https://data.cityofchicago.org/resource/syp8-uezg.json"
n=int(requests.get(U,params={"$select":"count(*)","$where":W+" AND bldg_statu='ACTIVE'"},timeout=40).json()[0]["count"]); print("bina",n)
def sayfa(o):
    r=requests.get(U,params={"$select":"bldg_id,the_geom,year_built,stories,no_stories,bldg_name1,bldg_sq_fo","$where":W+" AND bldg_statu='ACTIVE'","$order":"bldg_id","$limit":15000,"$offset":o},timeout=90); r.raise_for_status(); return r.json()
def osm(t):
    ad,q=t
    son=None
    for u in ("https://overpass-api.de/api/interpreter","https://overpass.kumi.systems/api/interpreter"):
        try:
            r=requests.post(u,data={"data":f"[out:json][timeout:60];({q});out geom;"},headers={"User-Agent":"city-model/1.0"},timeout=80); r.raise_for_status(); json.dump(r.json(),open(f"osm_{ad}.json","w")); return ad,len(r.json()["elements"])
        except Exception as e: son=repr(e)[:150]
    return ad,son
B="41.80,-87.74,41.97,-87.56"; I="41.855,-87.665,41.92,-87.60"
Q=[("su",f'way["natural"="water"]({B});relation["natural"="water"]({B});way["natural"="coastline"]({B});way["waterway"="riverbank"]({B});'),
("yol",f'way["highway"~"^(motorway|trunk|primary|secondary|tertiary|residential|unclassified)$"]({B});'),
("yesil",f'way["leisure"="park"]({B});relation["leisure"="park"]({B});'),
("yuksek",f'way["building"]["height"]({I});way["building"]["building:levels"]({I});relation["building"]["height"]({I});')]
with ThreadPoolExecutor(6) as p, ThreadPoolExecutor(2) as q:
    o=q.map(osm,Q); S=[x for r in p.map(sayfa,range(0,n,15000)) for x in r]
    json.dump(S,open("bina.json","w"))
    for x in o: print(x)
y=[int(float(x.get("year_built") or 0)) for x in S]; s=[int(float(x.get("stories") or 0)) for x in S]
print(len(S),"yil>0",sum(a>0 for a in y),"kat>0",sum(a>0 for a in s))
import collections; print(sorted(collections.Counter(a//10*10 for a in y).items()))
for x in sorted(S,key=lambda x:-int(float(x.get("stories") or 0)))[:12]: print(x.get("stories"),x.get("year_built"),x.get("bldg_name1"))
