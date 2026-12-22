import json
B=[(0,"Chicago today"),(12,"A river meets a lake"),(20,"Fort Dearborn, 1803"),(45,"Town and city, 1833-1837"),(62,"Canal and railroad, 1848"),(75,"Lifting the city"),(103,"The Great Chicago Fire, 1871"),(127,"The Water Tower survives"),(149,"Home Insurance Building, 1885"),(183,"The Loop, 1897"),(208,"The Eastland and Navy Pier"),(230,"Wrigley Building and Tribune Tower"),(264,"Board of Trade, 1930"),(275,"World's fair, 1933"),(314,"Marina City, 1963"),(331,"John Hancock Center, 1969"),(347,"Building the Sears Tower, 1971-1973"),(396,"Millennium Park to St. Regis"),(438,"Every building by the year it was built"),(455,"Land made since 1833")]
A="""Watch Chicago grow from a river mouth on the prairie to a city of towers, building by building.

The model holds about 72,000 real building footprints. For 72% of them the construction year comes from city records or OpenStreetMap; the other years are estimated from neighbouring buildings. Vanished buildings, early houses and the 1933 fairgrounds are modelled to show the scale of the period, not exact replicas. The 1833 shoreline and the edge of the 1871 fire are approximate.

CHAPTERS
{b}

DATA
City of Chicago Building Footprints (data.cityofchicago.org)
© OpenStreetMap contributors, ODbL (openstreetmap.org/copyright)
Population: US decennial census, interpolated between counts
Events and heights checked against Wikipedia

HOW IT IS MADE
3D scene and animation in Blender from the data above, no AI-generated images. Music generated with ACE-Step.

Which city should grow next?

#Chicago #3D #Timelapse"""
D=dict(tr=("CHICAGO'nun Büyümesini İzle: 3D'de Bina Bina 230 Yıl","Chicago'nun nehir ağzındaki bir çayırdan kuleler şehrine dönüşümü, bina bina. Yaklaşık 72.000 gerçek bina taban alanı; %72'sinin yapım yılı kayıtlardan, kalanı tahmin. Yıkılmış yapılar temsilîdir."),
es=("Mira crecer CHICAGO edificio a edificio: 230 años en 3D","Chicago, de una pradera junto al río a una ciudad de torres, edificio a edificio. Unas 72.000 huellas de edificios reales; el 72 % con año de construcción registrado, el resto estimado. Los edificios desaparecidos son una recreación."),
pt=("Veja CHICAGO crescer prédio a prédio: 230 anos em 3D","Chicago, de uma pradaria na foz do rio a uma cidade de torres, prédio a prédio. Cerca de 72.000 edifícios reais; 72% com ano de construção registrado, os demais estimados. Edifícios desaparecidos são uma recriação."),
de=("CHICAGO wächst Haus für Haus: 230 Jahre in 3D","Chicago von der Prärie an der Flussmündung zur Stadt der Türme, Haus für Haus. Rund 72.000 echte Gebäudegrundrisse; bei 72 % ist das Baujahr verzeichnet, der Rest ist geschätzt. Verschwundene Gebäude sind nachempfunden."),
fr=("CHICAGO grandit immeuble par immeuble : 230 ans en 3D","Chicago, d'une prairie au bord de la rivière à une ville de tours, immeuble par immeuble. Environ 72 000 bâtiments réels ; année de construction connue pour 72 %, estimée pour les autres. Les bâtiments disparus sont une reconstitution."),
it=("Guarda crescere CHICAGO palazzo per palazzo: 230 anni in 3D","Chicago, da una prateria alla foce del fiume a città di torri, palazzo per palazzo. Circa 72.000 edifici reali; per il 72% l'anno di costruzione è registrato, per gli altri è stimato. Gli edifici scomparsi sono una ricostruzione."),
pl=("Zobacz, jak rośnie CHICAGO, budynek po budynku: 230 lat w 3D","Chicago: od prerii u ujścia rzeki do miasta wieżowców, budynek po budynku. Około 72 000 rzeczywistych budynków; dla 72% rok budowy pochodzi z rejestrów, dla reszty jest szacowany. Nieistniejące budynki są rekonstrukcją."),
ja=("シカゴの成長を3Dで:230年を建物ひとつずつ","川辺の草原から高層ビルの街へ。約7万2千棟の実在する建物をもとに、シカゴの230年を3Dで再現。72%は記録された建築年、残りは推定です。失われた建物は想定復元です。"),
ko=("시카고의 성장을 3D로: 건물 하나하나로 보는 230년","강가의 초원에서 고층 도시로. 약 7만 2천 채의 실제 건물을 바탕으로 시카고의 230년을 3D로 재현했습니다. 72%는 기록된 건축 연도, 나머지는 추정입니다. 사라진 건물은 재구성한 것입니다."))
sn=lambda s:f"{s//60}:{s%60:02d}"
P=dict(baslik="Watch CHICAGO Grow Building by Building: 230 Years in 3D",aciklama=A.format(b="\n".join(f"{sn(s)} {t}" for s,t in B)),etiketler=["chicago","chicago history","3d timelapse","city growth","great chicago fire","sears tower","willis tower","urban history","architecture","blender","evolution of chicago","skyscrapers"],diller={k:dict(baslik=a,aciklama=b+"\n\n© OpenStreetMap contributors, City of Chicago") for k,(a,b) in D.items()})
assert len(P["baslik"])<=100 and all(len(v["baslik"])<=100 for v in P["diller"].values()) and len(P["aciklama"])<5000 and all(y[0]-x[0]>=8 for x,y in zip(B,B[1:]))
json.dump(P,open("calisma/sehir/yayin/chicago.json","w",encoding="utf-8"),ensure_ascii=False,indent=1); print("paket",len(P["aciklama"]),len(P["diller"]),"dil")
