"""Tek yapı / inşaat hikâyesi türünün son 180 gündeki talebi: izlenme ve tarih sıralı arama, kanal ölçümü."""
import datetime as dt, json, re, statistics as st
from otomat.yayin import youtube
yt=youtube.servis()
S=(dt.datetime.now(dt.UTC)-dt.timedelta(days=180)).strftime("%Y-%m-%dT%H:%M:%SZ")
Q=["how the Brooklyn Bridge was built 3D animation","how it was built 3D animation history bridge","how was this built engineering story 3D animation",
   "how they built it 1800s construction animation","engineering disaster 3D animation explained","caisson underwater construction animation"]
ids={}
for q in Q:
    for o in ("viewCount","date"):
        for i in yt.search().list(part="id",q=q,type="video",order=o,publishedAfter=S,maxResults=50,relevanceLanguage="en").execute()["items"]:
            ids.setdefault(i["id"]["videoId"],(q,o))
def sure(s):
    h,m,x=[int(v or 0) for v in re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",s or "PT0S").groups()]; return h*3600+m*60+x
def vid(l):
    r=[]
    for i in range(0,len(l),50):
        for v in yt.videos().list(part="snippet,statistics,contentDetails",id=",".join(l[i:i+50])).execute()["items"]:
            r.append(dict(id=v["id"],k=v["snippet"]["channelId"],ad=v["snippet"]["channelTitle"],b=v["snippet"]["title"],t=v["snippet"]["publishedAt"][:10],iz=int(v["statistics"].get("viewCount",0)),s=sure(v["contentDetails"].get("duration"))))
    return r
V=[v for v in vid(list(ids)) if v["s"]>=120]
json.dump(V,open("calisma/yapi/pazar.json","w",encoding="utf-8"),ensure_ascii=False)
print(len(ids),"uzun:",len(V))
for v in sorted(V,key=lambda v:-v["iz"])[:45]: print(v["iz"],v["s"],v["t"],v["ad"][:24],"|",v["b"][:80],v["id"])
K={}
kl=list({v["k"] for v in V})
for i in range(0,len(kl),50):
    for c in yt.channels().list(part="snippet,statistics,contentDetails",id=",".join(kl[i:i+50])).execute()["items"]:
        if c["snippet"]["publishedAt"]>="2026-01": K[c["id"]]=c
print("2026 kanallari",len(K))
R=[]
for k,c in K.items():
    try: p=yt.playlistItems().list(part="contentDetails",playlistId=c["contentDetails"]["relatedPlaylists"]["uploads"],maxResults=30).execute()["items"]
    except Exception: continue
    u=[v["iz"] for v in vid([x["contentDetails"]["videoId"] for x in p]) if v["s"]>=120]
    if u: R.append((st.median(u),max(u),len(u),c["snippet"]["publishedAt"][:10],c["snippet"]["title"]))
R.sort(reverse=True)
print("olculen",len(R),"medyan>=10K",sum(r[0]>=10000 for r in R),">=1K",sum(r[0]>=1000 for r in R))
for r in R[:40]: print(r)
