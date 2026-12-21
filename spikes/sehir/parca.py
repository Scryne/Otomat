import json,requests
I="41.862,-87.65,41.905,-87.605"
q=f'way["building:part"]({I});relation["building:part"]({I});way["building"]["start_date"]({I});'
for u in ["https://maps.mail.ru/osm/tools/overpass/api/interpreter","https://overpass-api.de/api/interpreter"]:
    try:
        j=requests.post(u,data={"data":f"[out:json][timeout:50];({q});out geom;"},headers={"User-Agent":"city-model/1.0"},timeout=55).json(); assert j["elements"]
        json.dump(j,open("calisma/sehir/chicago/ham/osm_parca.json","w")); print("parca",len(j["elements"]),sum("height" in e.get("tags",{}) for e in j["elements"]),sum("start_date" in e.get("tags",{}) for e in j["elements"])); break
    except Exception as e: print(u,repr(e)[:80])
j=json.load(open("calisma/sehir/chicago/ham/osm_yuksek.json"))
for e in sorted(j["elements"],key=lambda e:-float(e["tags"].get("height","0").split()[0].replace("'","") or 0))[:14]: print({k:v for k,v in e["tags"].items() if k in("name","height","building:levels","start_date","min_height")})
j=json.load(open("calisma/sehir/chicago/ham/osm_su.json"))
for e in j["elements"][:200]:
    n=len(e.get("geometry",[])) or sum(len(m.get("geometry",[])) for m in e.get("members",[]))
    if n>80: print(e["type"],e["id"],n,{k:v for k,v in e["tags"].items() if k in("name","natural","water")})
