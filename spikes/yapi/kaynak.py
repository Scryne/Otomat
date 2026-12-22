import re,html,sys,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as T
U={"wiki_kopru":"https://en.wikipedia.org/w/index.php?title=Brooklyn_Bridge&action=raw","wiki_keson":"https://en.wikipedia.org/w/index.php?title=Caisson_(engineering)&action=raw","wiki_vurgun":"https://en.wikipedia.org/w/index.php?title=Decompression_sickness&action=raw","wiki_wash":"https://en.wikipedia.org/w/index.php?title=Washington_Roebling&action=raw","wiki_emily":"https://en.wikipedia.org/w/index.php?title=Emily_Warren_Roebling&action=raw",
"sm1":"https://www.structuremag.org/article/brooklyn-bridge-part-1/","sm2":"https://www.structuremag.org/article/brooklyn-bridge-part-2/","ah3":"https://www.americanheritage.com/when-they-built-big-bridge?page=3","ei":"https://www.engineersireland.ie/Engineers-Journal/Civil/brooklyn-bridge-construction-turning-tragedy-into-triumph","eyewit":"https://www.eyewitnesstohistory.com/brooklynbridge.htm","hist":"https://www.history.com/news/brooklyn-bridge-construction-deaths"}
def f(k):
    try: s=u.urlopen(u.Request(U[k],headers={"User-Agent":"Mozilla/5.0 (research reader)"}),timeout=30).read().decode("utf-8","ignore")
    except Exception as e: return k,"HATA "+str(e)
    if not k.startswith("wiki"): s=re.sub(r"(?s)<(script|style|nav|header|footer).*?</\1>"," ",s); s=html.unescape(re.sub(r"<[^>]+>","\n",s))
    s=re.sub(r"(?s)<ref[^>]*?/>|<ref.*?</ref>|\{\{[^{}]*\}\}","",s); s=re.sub(r"\n\s*\n+","\n",s); open(k+".txt","w",encoding="utf-8").write(s); return k,len(s)
print(*T(6).map(f,U),sep="\n")
