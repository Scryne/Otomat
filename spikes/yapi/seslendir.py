import sys,json; from pathlib import Path
sys.path.insert(0,"calisma/yapi"); from senaryo import S; from otomat.film import anlatim as A
y,z,k=A.seslendir([(b,t) for _,b,t in S],"UK_George",Path("calisma/yapi/ses_film").resolve(),motor="ming")
json.dump([dict(kod=s[0],bolum=s[1],metin=s[2],bas=a.bas,son=a.son) for s,a in zip(S,z)],open("calisma/yapi/zaman.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
json.dump(k,open("calisma/yapi/ses_denetim.json","w",encoding="utf-8"),ensure_ascii=False,indent=1); print("TAMAM",z[-1].son)
