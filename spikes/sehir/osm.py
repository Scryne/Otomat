import json,requests,time
from concurrent.futures import ThreadPoolExecutor
B="41.80,-87.74,41.97,-87.56"; I="41.855,-87.665,41.92,-87.60"
Q={"su":f'way["natural"="water"]({B});relation["natural"="water"]({B});way["natural"="coastline"]({B});',
"yol":f'way["highway"~"^(motorway|trunk|primary|secondary|tertiary|residential)$"]({B});',
"yuksek":f'way["building"]["height"]({I});way["building"]["building:levels"]({I});relation["building"]["height"]({I});'}
U=["https://overpass-api.de/api/interpreter","https://overpass.private.coffee/api/interpreter","https://maps.mail.ru/osm/tools/overpass/api/interpreter"]
def al(t):
    i,(ad,q)=t; h=[]
    for d in range(3):
        u=U[(i+d)%3]
        try:
            r=requests.post(u,data={"data":f"[out:json][timeout:50];({q});out geom;"},headers={"User-Agent":"city-model/1.0"},timeout=55)
            j=r.json(); assert j["elements"]; json.dump(j,open(f"calisma/sehir/chicago/ham/osm_{ad}.json","w")); return ad,len(j["elements"]),u
        except Exception as e: h.append((u[8:30],getattr(locals().get("r"),"status_code",None),repr(e)[:60]))
    return ad,h
with ThreadPoolExecutor(3) as p:
    for x in p.map(al,enumerate(Q.items())): print(x)
