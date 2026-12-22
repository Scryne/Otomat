# 3D şehir (Faz 24)

Sıra (depo kökünden; veri ve çıktı git dışı `calisma/sehir/` altında, Blender `modeller/blender/uyg/`):

1. `indir.py`, `osm.py`, `parca.py`, `indir2.py`: Chicago bina kaydı, OSM katmanları, Wikipedia metinleri
2. `hazirla2.py` (+ `v2_yapi.py` ünlü yapılar, köprü, L, iskele): model → `chicago/model2/`
3. `film2.py`: 486 sn, 24 fps kurgu (yıl, kamera, ışık) → `film2.json`
4. `blender.exe -b --factory-startup --python sahne2.py -- <çıktı> film2.json 1920 24` (var olan kareyi atlar)
5. `ses2.py`: müzik ve ortam sesi; `yazi2.py <kareler> <mp4> <wav>`: renk, etiket, yazı, kodlama

`hazirla/sahne/film/yazi/ses.py` 76 saniyelik ilk örneğin kodudur.
