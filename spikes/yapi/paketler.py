import re,html,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as T
P="dress01 dress02 dress03 skirts01 skirts02 suits01 hair01 hair02 hair03 bodyparts01 bodyparts03 bodyparts05 suits03".split()
def f(p):
    try: s=u.urlopen(f"https://static.makehumancommunity.org/assets/assetpacks/{p}.html",timeout=25).read().decode("utf-8","ignore")
    except Exception as e: return p,[],[str(e)]
    l=re.findall(r'href="?([^" >]+\.zip)',s)
    a=[]
    for r in re.findall(r"<tr>(.*?)</tr>",s,re.S):
        h=[re.sub(r"\s+"," ",html.unescape(re.sub("<[^>]+>","",c))).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>",r,re.S)]
        if len(h)>4: a.append(h[2]+"["+h[-1]+"]")
    return p,l,a
for p,l,a in T(8).map(f,P): print("##",p,l[:2],"\n  "," ".join(a)[:1500])
