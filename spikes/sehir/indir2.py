import json,requests,sys,time,re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
H=Path("calisma/sehir/chicago/ham"); UA={"User-Agent":"city-model/1.0"}
B="41.81,-87.73,41.96,-87.58"; I="41.855,-87.665,41.92,-87.60"
Q={"ray":f'way["railway"~"^(rail|subway|light_rail)$"]({B});',
"kopru":f'way["bridge"]["highway"~"^(motorway|trunk|primary|secondary|tertiary|residential|unclassified)$"]({I});way["man_made"="bridge"]({I});',
"iskele":f'way["man_made"~"^(pier|breakwater)$"]({B});relation["man_made"="pier"]({B});',
"adli":f'way["building"]["name"]({I});relation["building"]["name"]({I});'}
U=["https://maps.mail.ru/osm/tools/overpass/api/interpreter","https://overpass-api.de/api/interpreter","https://overpass.private.coffee/api/interpreter"]
def al(t):
    i,(ad,q)=t; h=[]
    if (H/f"osm_{ad}.json").exists(): return ad,"var"
    for d in range(4):
        u=U[(i+d)%3]
        try:
            j=requests.post(u,data={"data":f"[out:json][timeout:50];({q});out geom;"},headers=UA,timeout=60).json(); assert j["elements"]
            json.dump(j,open(H/f"osm_{ad}.json","w")); return ad,len(j["elements"])
        except Exception as e: h.append(repr(e)[:70]); time.sleep(2)
    return ad,h
S="""Fort Dearborn|Jean Baptiste Point du Sable|Battle of Fort Dearborn|Timeline of Chicago history|Illinois and Michigan Canal|Galena and Chicago Union Railroad|Raising of Chicago|Union Stock Yards|Chicago Water Tower|Great Chicago Fire|Home Insurance Building|Auditorium Building (Chicago)|Masonic Temple (Chicago)|South Side Elevated Railroad|The Loop (CTA)|World's Columbian Exposition|Chicago Sanitary and Ship Canal|Burnham Plan of Chicago|SS Eastland|Navy Pier|DuSable Bridge|Wrigley Building|Tribune Tower|Soldier Field|Buckingham Fountain|Merchandise Mart|Chicago Board of Trade Building|Century of Progress|Prudential Plaza (Chicago)|Marina City|Richard J. Daley Center|875 North Michigan Avenue|Willis Tower|Aon Center (Chicago)|Chicago flood|Millennium Park|Trump International Hotel and Tower (Chicago)|St. Regis Chicago|Chicago|History of Chicago|Grant Park (Chicago)|Rookery Building|Monadnock Building|Lincoln Park|Demographics of Chicago|Field Museum|Lake Point Tower|Palmer House (Chicago)|Streeterville|Field Building (Chicago)|Carbide & Carbon Building|Crain Communications Building|Great Lakes|Chicago Harbor Light|Illinois Central Railroad|Tacoma Building (Chicago)|O'Hare International Airport|Aqua (skyscraper)""".split("|")
def wk(s):
    f=H/"wiki"/(re.sub(r"[^\w]+","_",s)+".txt")
    if f.exists(): return s,"var"
    for d in range(4):
        try:
            r=requests.get("https://en.wikipedia.org/w/api.php",params=dict(action="query",prop="extracts|coordinates",explaintext=1,redirects=1,format="json",titles=s),headers=UA,timeout=30)
            if r.status_code==429: time.sleep(5*(d+1)); continue
            p=next(iter(r.json()["query"]["pages"].values())); assert p.get("extract"),"boş"
            f.write_text(p["title"]+"\nKOORD "+json.dumps(p.get("coordinates"))+"\n"+p["extract"],encoding="utf-8"); return s,len(p["extract"])
        except Exception as e: h=repr(e)[:60]; time.sleep(1)
    return s,"HATA"
with ThreadPoolExecutor(4) as p, ThreadPoolExecutor(3) as w:
    a=p.map(al,enumerate(Q.items())); b=w.map(wk,S); print(*a,sep="\n"); print([x for x in b if x[1] in("HATA",) or (isinstance(x[1],int) and x[1]<800)])
