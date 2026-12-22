"""Yayın paketi → keson.json (başlık, açıklama, bölümler, etiketler, 9 dil). Zamanlar zaman.json'dan."""
import json,re; from pathlib import Path; K=Path(__file__).parent; Z=json.loads((K.parent/"zaman.json").read_text(encoding="utf-8")); I=[z["kod"] for z in Z]
B=[("inis","A room with no floor"),("nehir","The river and the plan"),("yatak","A glass turned upside down"),("kutu","A box built like a ship"),("kilit1","The airlock"),("oda_bk","Inside the caisson"),("saft1","The hole that was never closed"),("patlama1","The blowout"),("yangin1","The fire in the ceiling"),("ny_kutu","Going deeper in New York"),("vurgun1","The caisson disease"),("sonda","The decision to stop"),("pencere","The window and Emily Roebling"),("bugun","What the tower stands on today")]
sn=lambda k:(lambda i:0 if i==0 else int((Z[i-1]["son"]+Z[i]["bas"])/2))(I.index(k)); S=[sn(k) for k,_ in B]; assert S[0]==0 and all(b-a>=10 for a,b in zip(S,S[1:])),S
A="""In 1872, men were digging in a room 78 feet (24 m) below New York's East River. It had walls, a ceiling and lamps, but no floor. This is how the towers of the Brooklyn Bridge were built, and why the river stayed out.

CHAPTERS
{b}

ACCURACY
Dimensions, dates and depths follow the sources below. The riverbed profile, the width of the cutaway, the shoreline, the number of men in each scene and their faces are illustrative. Sources disagree on the thickness of the New York caisson roof, so only the number of timber layers is given.

SOURCES
American Heritage, STRUCTURE magazine, Engineers Ireland, History.com, Wikipedia (Brooklyn Bridge, caisson, decompression sickness, Washington Roebling, Emily Warren Roebling), NYC DOT traffic counts (2024 daily average)

HOW IT IS MADE
Every scene is a 3D reconstruction made in Blender. The narrator is a synthetic voice.
Music by Kevin MacLeod (incompetech.com), CC BY 4.0 (creativecommons.org/licenses/by/4.0): Lightless Dawn, Heroic Age, Investigations, Spellbound, Volatile Reaction, Darkling, Heartbreaking, Gymnopedie No 1
3D assets: MakeHuman community (work shirt by Elvaerwyn, CC BY; newsboy cap by jujube), Poly Haven (CC0)

#BrooklynBridge #Engineering #History"""
D=dict(
tr=("Nehrin Altındaki Bu Odanın Zemini Yoktu. Neden Su Basmadı?","1872'de işçiler, New York'taki East River'ın 24 metre altında bir odada kazı yapıyordu. Odanın duvarları, tavanı ve lambaları vardı ama zemini yoktu. Brooklyn Köprüsü'nün kuleleri böyle yapıldı."),
es=("Esta sala bajo un río no tenía suelo. ¿Por qué no se inundó?","En 1872, unos hombres cavaban en una sala a 24 metros bajo el East River de Nueva York. Tenía paredes, techo y lámparas, pero no tenía suelo. Así se construyeron las torres del puente de Brooklyn."),
pt=("Esta sala sob um rio não tinha chão. Por que não inundou?","Em 1872, homens escavavam numa sala 24 metros abaixo do East River, em Nova York. Ela tinha paredes, teto e lâmpadas, mas não tinha chão. Foi assim que ergueram as torres da Ponte do Brooklyn."),
de=("Dieser Raum unter einem Fluss hatte keinen Boden. Warum lief er nicht voll?","1872 gruben Männer in einem Raum 24 Meter unter dem East River in New York. Er hatte Wände, eine Decke und Lampen, aber keinen Boden. So entstanden die Türme der Brooklyn Bridge."),
fr=("Cette salle sous un fleuve n'avait pas de sol. Pourquoi n'a-t-elle pas été inondée ?","En 1872, des hommes creusaient dans une salle à 24 mètres sous l'East River, à New York. Elle avait des murs, un plafond et des lampes, mais pas de sol. C'est ainsi qu'ont été bâties les tours du pont de Brooklyn."),
it=("Questa stanza sotto un fiume non aveva pavimento. Perché non si allagò?","Nel 1872 alcuni uomini scavavano in una stanza 24 metri sotto l'East River di New York. Aveva pareti, soffitto e lampade, ma non il pavimento. Così furono costruite le torri del ponte di Brooklyn."),
pl=("Ten pokój pod rzeką nie miał podłogi. Dlaczego go nie zalało?","W 1872 roku ludzie kopali w pomieszczeniu 24 metry pod nowojorską East River. Miało ściany, strop i lampy, ale nie miało podłogi. Tak powstały wieże Mostu Brooklińskiego."),
ja=("川底の下にあるこの部屋には床がなかった。なぜ水没しなかったのか?","1872年、ニューヨークのイースト川の下24メートルの部屋で、男たちが地面を掘っていました。壁も天井もランプもありましたが、床はありませんでした。ブルックリン橋の塔はこうして建てられました。"),
ko=("강 밑의 이 방에는 바닥이 없었다. 왜 물에 잠기지 않았을까?","1872년, 뉴욕 이스트강 아래 24미터의 방에서 사람들이 땅을 파고 있었습니다. 벽과 천장, 등불은 있었지만 바닥은 없었습니다. 브루클린 다리의 탑은 이렇게 세워졌습니다."))
ek="\n\nMusic: Kevin MacLeod (incompetech.com), CC BY 4.0. 3D: MakeHuman community (Elvaerwyn, CC BY; jujube), Poly Haven (CC0)."
import sys; sys.path.insert(0,str(K.parent)); from senaryo import BASLIK
P=dict(baslik=BASLIK,baslik_yedek=["The Room Under the Brooklyn Bridge Had No Floor","They Built a Bridge From a Room With No Floor"],aciklama=A.format(b="\n".join(f"{s//60}:{s%60:02d} {t}" for s,(_,t) in zip(S,B))),etiketler=["brooklyn bridge","caisson","how it was built","engineering history","underwater construction","new york history","washington roebling","emily roebling","decompression sickness","the bends","civil engineering","3d animation"],sentetik_beyan=True,cocuklara_ozel=False,diller={k:dict(baslik=a,aciklama=b+ek) for k,(a,b) in D.items()})
assert len(P["baslik"])<=100 and all(len(v["baslik"])<=100 for v in P["diller"].values()) and len(P["aciklama"])<5000
(K/"keson.json").write_text(json.dumps(P,ensure_ascii=False,indent=1),encoding="utf-8"); print("paket",len(P["aciklama"]),len(P["diller"]),"dil",len(B),"bölüm")
