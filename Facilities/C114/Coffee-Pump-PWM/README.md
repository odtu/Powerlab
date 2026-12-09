# pwm-kasa

> Bu klasörde yalnızca son tasarım (v3) var: `kasa.py`, yardımcı `cadkit.py`, `overlay.py`, baskı profili ve `out/` içindeki son çıktılar. Aşağıda adı geçen eski sürüm yedekleri (`kasa_v1_backup.py`, `kasa_v2_backup.py`, `kasa_bambu_saved.3mf`) ve deneme baskıları buraya alınmadı.

![Önizleme](out/preview.png)

IRFZ46N / 8 bacaklı entegre / B220K potlu PWM kartı (perfboard, yaklaşık 51 × 24 mm) için TPU kasa.

Devre şeması: [`coffee-pump-timer-circuit.asc`](coffee-pump-timer-circuit.asc) (LTspice).

```
py -3.11 kasa.py
```

Çıktılar `out/` klasörüne yazılır:
- `kasa.3mf`: Bambu projesi, üç parça tek tablada.
- `base.stl`, `lid.stl`, `grommet.stl`: parçalar ayrı ayrı.
- `preview.png`: modelin önizlemesi.

Ölçü kontrolü: `py -3.11 overlay.py <üst_foto.jpg> <yan_foto.jpg>` komutu modeli fotoğraflara ölçekli bindirir ve `out/overlay_board.png`, `out/overlay_side.png` dosyalarını üretir.

## Baskı (2026-12-01, bask1)

- **Yazıcı:** Bambu Lab A1 0.4 ("bumba"). P1S değil.
- **Filament:** Bambu TPU 95A @BBL A1, harici makaradan. TPU 95A AMS lite'tan beslenmez.
- **Plaka ve katman:** Textured PEI plaka, 0.2 mm katman (düğme zarı 0.6 mm = 3 katman).
- **Süre ve ağırlık:** Yaklaşık 2 saat 19 dakika, 26,3 g. Destek yok.
- **Ayarların kaynağı:** `profiles/project_settings.config`, basılan Bambu projesinden alındı.
- **Yedek:** `out/kasa_bambu_saved.3mf`, Bambu Studio'nun kaydettiği orijinal dosya.

## v2 (2026-12-01, bask1'den sonra)

İlk baskıda dört sorun çıktı, v2'de hepsi değişti. `out/kasa_v1_backup.py` dosyası v1 kodunun yedeği.

- **Kasa kelepçeyle eziliyordu, düğmelere basılıyordu:**
  - Baskı artık %100 dolu. Duvar 3,2 mm, tavan 2,4 mm, taban 2,0 mm.
  - Sıkınca yükü taşıyan destekler eklendi. Kapaktaki kolonlar kartın kenarına basıyor, kartın altında tabandaki destekler var. Kolonlar x = 3, 26 ve 34'te üst kenarda, x = 26 ve 40'ta alt kenarda.
  - Sağ kelepçe (x = 59,5) kapakta ve tabanda dolu bir kaburgaya oturuyor. Kaburgada kablo için bir oyuk var.
- **Ped kenarı yırtılmıştı:** v1'de pedin üst kenarındaki kanal yüzünden orada tek katman kalmıştı. Kanal kaldırıldı, ped 0,8 mm oldu ve kenarına 45°'lik bir geçiş eklendi.
- **Basma çubukları kolun ucundan kayıyordu:**
  - Pedler artık çubuğa ortalı. v1'de ped merkezde değildi, ped çökünce çubuk eğilip kolun ucundan kayıyordu.
  - Çubuğun dibinde sert bir disk var. Çubuk x = 46,5'te ve 2 mm uzun basılıyor, kesilerek ayarlanır.
- **Snap tutmuyordu:** Dil 1,4 mm'ye kalınlaştı, çıkıntı 0,5 mm. Kapağı asıl tutan kelepçeler.
- **Süre ve ağırlık:** Yaklaşık 3 saat 26 dakika, 39,9 g.

## v3: telefon kılıfı gibi kapanış, kelepçesiz

- **Kapak deri gibi sarar:** Kapağın 2 mm'lik derisi tabanın duvarının dışından aşağı iner ve tabanın altına 2 mm içe döner. Bu kenar tabanın altındaki bir basamağa oturur, alt yüzey düz kalır. Kenarın tutma yüzü düz (90°), yani çekince v1'deki snap çıkıntısı gibi kayıp kaçmaz. Kapak sadece sol uçtaki başparmak çentiğinden tutulup soyularak çıkar.
- **Kaldırılanlar:** Kapatma kelepçeleri, kelepçe kanalları, dil ve snap çıkıntısı. Sadece içeride, kabloyu tabana bağlayan kelepçe kaldı.
- **Kablo çıkışı:** Grommet'in boynu tabanın duvarından ve deriden birlikte geçer (4,4 mm), flanşı dışarıda kalır. Derideki tek açıklık kablonun altında, boyun genişliğinde (6,6 mm); içini taban doldurur.
- **Duvarlar:** Taban duvarı 2,4 mm, üstüne 2 mm deri biner; toplam 4,4 mm.
- **v2'den kalanlar:** Kolonlar, kaburga, %100 dolgu, geniş basma ayağı ve geniş ped kenarı.
- **Süre ve ağırlık:** Yaklaşık 4 saat 2 dakika, 51,1 g, %100 dolgu.
- **Yedekler:** `out/kasa_v2_backup.py` v2 kodunun yedeği.

## Parçalar

- **Taban (base):** Kart küçük destekler üzerine oturur, potun gövdesi kendi cebine girer.
- **Kabloyu tabana bağlama:** Kablonun altında bir destek çıkıntısı, iki yanında tabandan geçen iki yarık var. Kelepçe yarıklardan geçip kabloyu tabana bağlar.
- **Kapak (lid):** Ters basılır. Tabandaki dile 0.6 mm'lik çıkıntıyla tık diye geçer.
  - Pot mili delikten çıkar. Kapağın içindeki kovan potun dişli boğazına bastırır.
  - Switch'lerin üstünde geniş, 0.6 mm'lik esnek pedler var. Basma çubukları kolun oynak ucuna yakın (x = 48) ve 3 mm uzun basılır; switch'ler kendiliğinden basılmayana kadar kesilerek ayarlanır.
  - LED'lerin üstünde delik ve ışık tüpü var.
- **Kelepçe kanalları:** Kasanın etrafında, x = 26 ve x = 57,6'da iki kanal. 150 mm'lik kelepçeler yeter.
- **Grommet:** Boyuna yarık, kabloya sökmeden geçirilir. İçteki ve dıştaki flanşlar arasındaki boyun duvara oturur, kablo çekilince yük kasaya biner. Konik kısım bükülmeyi yayar; üstündeki kanala bir kelepçe sıkılır.

`(*)` ile işaretli ölçüler fotoğraftan alındı, kumpasla doğrulanmadı. Yan fotoğraftan sonra düzeltilenler: pot gövdesinin alt ucu -9.0 mm, potun dişli boğazının üstü 8.9 mm, LED üstü 5.8 mm.
