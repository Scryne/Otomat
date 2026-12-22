from otomat.yayin import youtube
yt=youtube.servis()
for kw in ("Inked Engineering","Engineering Uncovered"):
    c=[x for x in yt.search().list(part="snippet",q=kw,type="channel",maxResults=5).execute()["items"] if x["snippet"]["title"].strip()==kw]
    if not c: print("yok",kw); continue
    u="UU"+c[0]["snippet"]["channelId"][2:]
    ids=[x["contentDetails"]["videoId"] for x in yt.playlistItems().list(part="contentDetails",playlistId=u,maxResults=50).execute()["items"]]
    print("##",kw,len(ids))
    for v in yt.videos().list(part="snippet,statistics,contentDetails",id=",".join(ids)).execute()["items"]:
        print(v["snippet"]["publishedAt"][:10],v["contentDetails"]["duration"],v["statistics"].get("viewCount"),v["snippet"]["title"][:90],v["id"])
