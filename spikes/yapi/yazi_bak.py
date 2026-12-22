# etiketli/yazılı her sahneden, her yazının göründüğü anın karesi → cikti/yazi.jpg
import sys; sys.argv=[sys.argv[0],"onizle"]; import film_montaj as M; from PIL import Image,ImageDraw
L=[]
for k,(a,b) in M.B.items():
    N=b-a; E=M.ETK[k]["L"]; t=sorted({round((e["a"]+min(1,e["b"]))/2,2) for e in E}|{round((s0+s1)/2,2) for _,_,s0,s1 in M.YER.get(k,[])}); u=[]
    for q in t:
        if not u or q-u[-1]>.12: u.append(q)
    eksik=[len(e["yer"]) for e in E if len(e["yer"])<N]
    if eksik: print("KISA",k,N,eksik)
    L+=[(k,max(1,round(q*N))) for q in u]
W=5; s=Image.new("RGB",(W*480,-(-len(L)//W)*270))
for j,(k,i) in enumerate(L): im=M.cerceve(k,i).resize((480,270),3); ImageDraw.Draw(im).text((4,2),f"{k} {i}",fill=(0,255,0)); s.paste(im,(j%W*480,j//W*270))
s.save("cikti/yazi.jpg"); print(len(L),"kare")
