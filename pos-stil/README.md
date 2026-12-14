# pos-stil: adakolaypos görsel ve reel stili (Eren onaylı, 14 Aralık 2026)
Bundan sonra adakolaypos için üretilen TÜM post, carousel, story ve reel içerikleri bu stilde yapılır (BalkanPOS tarzı).

## Stil kuralları
- Zemin koyu (#171412), vurgu turuncu (#FF5A2D), yazı tipi Poppins. Üstte ada'kolay logosu + sağda segment/fiyat etiketi (pill).
- Başlık kısa ve iddialı, ikinci satır turuncu vurgulu. Altında tek cümlelik alt başlık.
- Ürün ekranı HER ZAMAN gerçek ekran görüntüsüdür (`ekran/`), Windows pencere çerçevesi içinde (başlık çubuğu, – ▢ ✕). Arayüz uydurulmaz.
- Özellikler tikli kısa liste ya da 2x4 beyaz kart ızgarası. Fiyat açık yazılır (KDV dahil).
- Alt şerit turuncu: "DM veya yorum yapın" + pos.adakolay.com. TELEFON NUMARASI YAZILMAZ. Site: pos.adakolay.com (adakolay.com değil).
- Güven satırları: Ücretsiz deneme, kart bilgisi istenmez, mevcut cihazlar bağlanır, deneme verisi korunur.
- Görseller HD: post 2160x2700 (4:5) JPG. Reel 1080x1920, sabit kareler + yumuşak geçiş (zoom/titreme/kayma yok), telifli müzik yok.
- Bir gönderi bir işletme tipine ya da tek bir vaadi anlatır (Restoran/Kafe, QR Menü, Market...).

## İçerik kaynağı (pos.adakolay.com, KDV dahil)
- Restoran: 3 paket, aylık ₺719'dan, yıllık ₺7.199'dan. Market: 3 paket, fiyat sitede görünmüyor (yazma). QR Menü: ₺199/ay (kampanya, eski ₺249), yıllık ₺1.992, %20 indirim, ilk alıma özel, 1 Ocak 2027'ye kadar. Paketler şube başınadır.
- Özellikler: internetsiz satış, ÖKC ve TSM, garson telefon uygulaması, mutfak ekranı/yazıcı, kişi başı hesap bölme, 19 rapor, günlük otomatik yedek, çoklu kasa. Mevcut cihazlar bağlanabilir. Deneme otomatik ücretli plana dönmez.
- Yeni fiyat/özellik iddiası eklemeden önce siteden doğrula.

## Araçlar
- `build_post.py`: `python3 build_post.py ozellik ekran fiyat` (yeni gönderiyi `P` sözlüğüne ekle). Çıktı `OUT` klasörüne (varsayılan `./out`).
- `build_reel.py`: `OUT=../2026-12-17 python3 build_reel.py ornek_tukendi` (yeni reel `REELS` sözlüğüne sahne listesiyle eklenir). Çıktı mp4 + `_cover.jpg`.
- `ekran/`: gerçek POS ekran görüntüleri (pin, masa, tukendi, urun, gecmis, kasa, musteriler, egitim). Masa planında test verisindeki "365 sa" süreleri var, kullanma; temiz görüntü alınınca değiştir.
- Post için kuyruk öğesi: `carousel` listesi + `story` (1080x1920) + caption (Facebook uyarlaması görevde yapılır).

## Hashtag
- Havuzlar ve kullanım kuralı: `hashtag.md` (gönderide #adakolay + konuya uygun 4 etiket; Facebook'ta en fazla 3).
- Alt bilgi: İstanbul içi yerinde kurulum (Eren'in hizmet bölgesi) bio ve içeriklerde kullanılabilir.
