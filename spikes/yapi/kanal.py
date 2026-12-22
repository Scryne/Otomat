"""pazar.json'daki kanalların uzun video medyanı ve Brooklyn videolarının ayrıntısı (tek süreç, toplu istek)."""
import json,re,statistics as st
from otomat.yayin import youtube
yt=youtube.servis()
V=json.load(open("calisma/yapi/pazar.json",encoding="utf-8"))
def sure(s):
    m=re.match(r"P(?:(\d+)D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",s or "")
    if not m: return 0
    d,h,k,x=[int(v or 0) for v in m.groups()]; return d*86400+h*3600+k*60+x
kl=list({v["k"] for v in V}); U={}; C={}
for i in range(0,len(kl),50):
    for c in yt.channels().list(part="snippet,statistics,contentDetails",id=",".join(kl[i:i+50])).execute()["items"]: C[c["id"]]=c
for k,c in C.items():
    try: U[k]=[x["contentDetails"]["videoId"] for x in yt.playlistItems().list(part="contentDetails",playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"],maxResults=20).execute()["items"]]
    except Exception as e: print("yok",c["snippet"]["title"],type(e).__name__)
hep=[x for l in U.values() for x in l]; D={}
for i in range(0,len(hep),50):
    for v in yt.videos().list(part="statistics,contentDetails",id=",".join(hep[i:i+50])).execute()["items"]:
        D[v["id"]]=(int(v["statistics"].get("viewCount",0)),sure(v["contentDetails"].get("duration")))
R=[]
for k,l in U.items():
    a=[D[x][0] for x in l if x in D]; u=[D[x][0] for x in l if x in D and D[x][1]>180]
    c=C[k]; R.append((c["snippet"]["publishedAt"][:10],c["snippet"]["title"][:26],int(c["statistics"].get("subscriberCount",0)),len(a),st.median(a) if a else 0,len(u),st.median(u) if u else 0))
print("acilis | ad | abone | video | medyan | >3dk video | >3dk medyan")
for r in sorted(R,reverse=True): print(*r,sep=" | ")
B=["pp5xtwUhUL0","qWX7rFiCbuw","gsWuMUq3N4I","fn8dv2v5Pkw","U-mOFOKdVDA","ZOaS6NUIIFU","K9JLB_7ZVpU"]
for v in yt.videos().list(part="snippet,statistics",id=",".join(B)).execute()["items"]: print("\n##",v["id"],v["snippet"]["title"],v["statistics"],"\n",v["snippet"]["description"][:500])
