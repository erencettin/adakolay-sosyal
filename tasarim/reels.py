# KURALLAR (kullanıcı onayladı):
# - "Çok yakında" / "haberdar ol" etiketi veya ifadesi KULLANMA. Uygulama Google Play ve App Store'da YAYINDA; CTA: "Linke tıkla, indir".
# - Reels'te ZOOM (zoompan) ve titreme/kayma YOK: sahneler sabit kareler, yalnızca sahneler arası yumuşak geçiş.
# - "etkinlik" ifadesi kullanma (uygulamada yok). Telifli müzik kullanma.
# ada'kolay reels üretici: sahneleri HTML olarak çizer (Playwright), ffmpeg ile zoom + geçişli MP4 yapar.
# Kullanım: python3 reels.py  (çıktı: ../2026-12-01/reel_*.mp4 ve reel_*_cover.jpg)
import asyncio, os, subprocess, sys, shutil
from playwright.async_api import async_playwright
OUT=os.environ.get('OUT','../2026-12-01'); os.makedirs(OUT,exist_ok=True)
TMP='/tmp/reelwork'; os.makedirs(TMP,exist_ok=True)
CSS='''*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;overflow:hidden}
.s{position:relative;width:1080px;height:1920px;padding:170px 80px 330px;display:flex;flex-direction:column;overflow:hidden}
.logo{font-weight:700;font-size:50px;letter-spacing:-.04em}.logo b{color:#FF5A2D}
.blob{position:absolute;border-radius:50%}
.top{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2}
.dots{display:flex;gap:12px}.dots i{width:14px;height:14px;border-radius:50%;background:currentColor;opacity:.25}.dots i.on{opacity:1;background:#FF5A2D;width:40px;border-radius:9px}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center;position:relative;z-index:2}
.tile{width:300px;height:300px;border-radius:84px;display:flex;align-items:center;justify-content:center;margin-bottom:64px;box-shadow:0 14px 0 rgba(0,0,0,.14)}
.kick{display:inline-block;align-self:flex-start;font-weight:600;font-size:32px;padding:14px 30px;border-radius:99px;background:#FF5A2D;color:#fff;margin-bottom:34px}
h1{font-weight:700;font-size:112px;line-height:1.06;letter-spacing:-.035em}
@keyframes up{from{opacity:0;transform:translateY(70px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes pop{from{opacity:0;transform:scale(.55)}65%{transform:scale(1.07)}to{opacity:1;transform:scale(1)}}
.tile{animation:pop .65s cubic-bezier(.2,.8,.2,1) .05s both}.kick{animation:up .5s cubic-bezier(.2,.8,.2,1) .25s both}
h1{animation:up .65s cubic-bezier(.2,.8,.2,1) .35s both}p{animation:up .6s cubic-bezier(.2,.8,.2,1) .6s both}
.it{animation:fade .45s ease-out both}
.it{display:flex;align-items:center;gap:26px;border-radius:30px;padding:24px 32px;margin-top:18px;font-weight:600;font-size:44px;letter-spacing:-.02em}
.it .n{min-width:64px;height:64px;border-radius:50%;background:#FF5A2D;color:#fff;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}
.sm .tile{width:190px;height:190px;border-radius:54px;margin-bottom:36px}.sm h1{font-size:96px}.sm p{font-size:40px;margin-top:22px}
p{font-size:44px;line-height:1.38;margin-top:34px;max-width:900px}
'''
IC={
'desk':'<rect x="10" y="14" width="60" height="40" rx="6" fill="#fff"/><rect x="28" y="60" width="24" height="6" rx="3" fill="#fff"/>',
'disk':'<path d="M14 12h42l10 10v46H14z" fill="#fff"/><rect x="24" y="12" width="26" height="20" fill="#FF5A2D"/><rect x="24" y="44" width="32" height="22" rx="3" fill="#cfc8c2"/>',
'mega':'<path d="M14 34h12l30-16v44L26 46H14z" fill="#fff"/><rect x="22" y="46" width="10" height="18" rx="4" fill="#fff"/>',
'chat':'<path d="M12 16h56a8 8 0 0 1 8 8v28a8 8 0 0 1-8 8H38L22 72V60h-10a8 8 0 0 1-8-8V24a8 8 0 0 1 8-8z" fill="#fff"/><g fill="#FF5A2D"><circle cx="28" cy="38" r="5"/><circle cx="42" cy="38" r="5"/><circle cx="56" cy="38" r="5"/></g>',
'ferry':'<rect x="26" y="30" width="30" height="14" rx="4" fill="#fff"/><rect x="34" y="20" width="16" height="12" rx="3" fill="#fff"/><path d="M12 46h56l-8 14H22z" fill="#fff"/><path d="M6 68q8-6 17 0t17 0 17 0 17 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>',
'tag':'<path d="M30 12h30a8 8 0 0 1 8 8v30a8 8 0 0 1-2 5L42 68a8 8 0 0 1-11 0L12 49a8 8 0 0 1 0-11L28 14a8 8 0 0 1 2-2z" fill="#fff"/><circle cx="54" cy="26" r="6" fill="#FF5A2D"/>',
'cross':'<path d="M40 12v56M12 40h56" stroke="#fff" stroke-width="16" stroke-linecap="round"/>',
'bar':'<g fill="#fff"><rect x="10" y="14" width="6" height="52"/><rect x="22" y="14" width="3" height="52"/><rect x="30" y="14" width="8" height="52"/><rect x="44" y="14" width="3" height="52"/><rect x="52" y="14" width="6" height="52"/><rect x="64" y="14" width="6" height="52"/></g>',
'wifi':'<g stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"><path d="M10 32a42 42 0 0 1 60 0"/><path d="M22 44a26 26 0 0 1 36 0"/><path d="M34 56a10 10 0 0 1 12 0"/><path d="M14 68L66 12" stroke="#FF5A2D" stroke-width="8"/></g>',
'phone':'<rect x="24" y="8" width="32" height="64" rx="9" fill="#fff"/><rect x="31" y="18" width="18" height="6" rx="3" fill="#FF5A2D"/><rect x="31" y="30" width="18" height="6" rx="3" fill="#cfc8c2"/><rect x="31" y="42" width="18" height="6" rx="3" fill="#cfc8c2"/>',
'recv':'<path d="M18 8h44v64l-7-6-7 6-8-6-8 6-7-6-7 6z" fill="#fff"/><g fill="#FF5A2D"><rect x="26" y="20" width="28" height="6" rx="3"/></g><g fill="#cfc8c2"><rect x="26" y="34" width="28" height="6" rx="3"/><rect x="26" y="46" width="20" height="6" rx="3"/></g>',
'coin':'<circle cx="40" cy="40" r="30" fill="#fff"/><text x="40" y="52" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="38" fill="#FF5A2D">₺</text>',
'qr':'<g fill="#fff"><rect x="10" y="10" width="24" height="24" rx="4"/><rect x="46" y="10" width="24" height="24" rx="4"/><rect x="10" y="46" width="24" height="24" rx="4"/><rect x="46" y="46" width="10" height="10"/><rect x="60" y="60" width="10" height="10"/><rect x="46" y="62" width="8" height="8"/></g><g fill="#FF5A2D"><rect x="17" y="17" width="10" height="10"/><rect x="53" y="17" width="10" height="10"/><rect x="17" y="53" width="10" height="10"/></g>',
'check':'<path d="M16 42l16 16 32-36" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
'sun':'<circle cx="40" cy="40" r="16" fill="#fff"/><g stroke="#fff" stroke-width="6" stroke-linecap="round"><path d="M40 8v8M40 64v8M8 40h8M64 40h8M17 17l6 6M57 57l6 6M63 17l-6 6M23 57l-6 6"/></g>',
'drop':'<path d="M40 8C28 26 18 38 18 50a22 22 0 0 0 44 0C62 38 52 26 40 8z" fill="#fff"/><path d="M30 52a10 10 0 0 0 9 10" stroke="#FF5A2D" stroke-width="5" fill="none" stroke-linecap="round"/>',
'cart':'<path d="M8 14h12l8 36h32l8-26H24" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="34" cy="62" r="6" fill="#fff"/><circle cx="56" cy="62" r="6" fill="#fff"/>',
'pin':'<path d="M40 74C24 52 18 42 18 32a22 22 0 0 1 44 0c0 10-6 20-22 42z" fill="#fff"/><circle cx="40" cy="32" r="9" fill="#FF5A2D"/>',
'moon':'<path d="M52 10a30 30 0 1 0 18 46A24 24 0 0 1 52 10z" fill="#fff"/>',
}
# tema: (bg, fg, blob, tile, soluk_metin)
T={'dark':('#171412','#fff','#2a2420','#FF5A2D','#c9c2bc'),'cream':('#F8F5F2','#171412','#FBD5C5','#FF5A2D','#5a504a'),
 'sea':('#0E3B47','#fff','#0F6B78','#FF5A2D','#CFE3E6'),'sand':('#F3E5D8','#171412','#FFCDA0','#FF5A2D','#5a504a'),
 'teal':('#E3F3F4','#0E3B47','#BFE3E6','#0E6F7C','#41666d'),'orange':('#FF5A2D','#fff','#E84A1F','#171412','#FFE3DA')}
def scene(th,i,n,kick,title,body,icon=None,items=None,outro=False):
    bg,fg,bl,tile,soft=T[th]
    dots=''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n))
    lc=fg
    ic=f'<div class=tile style="background:{tile}"><svg width="170" height="170" viewBox="0 0 80 80">{IC[icon]}</svg></div>' if icon else ''
    k=f'<div class=kick style="{"background:#171412" if th=="orange" else ""}">{kick}</div>' if kick else ''
    light=th in('cream','sand','teal')
    cb='rgba(23,20,18,.07)' if light else 'rgba(255,255,255,.13)'
    if th=='orange': cb='rgba(23,20,18,.18)'
    its=''.join(f'<div class=it style="background:{cb};animation-delay:{.8+j*.18:.2f}s"><div class=n style="{"background:#171412" if th=="orange" else ""}">{j+1}</div><div>{t}</div></div>' for j,t in enumerate(items)) if items else ''
    if items: ic=ic.replace('width="170" height="170"','width="110" height="110"')
    return f'''<html><head><style>{CSS}</style></head><body><div class=s style="background:{bg};color:{fg}">
<div class=blob style="width:1100px;height:1100px;right:-480px;top:-300px;background:{bl}"></div>
<div class=blob style="width:800px;height:800px;left:-380px;bottom:-250px;background:{bl};opacity:.6"></div>
<div class=top><div class=logo style="color:{lc}">ada<b{' style="color:#171412"' if th=="orange" else ''}>'kolay</b></div><div class=dots style="color:{fg}">{dots}</div></div>
<div class="mid{' sm' if items else ''}">{ic}{k}<h1>{title}</h1><p style="color:{soft}">{body}</p>{its}</div></div></body></html>'''
O='<span style="color:#FF5A2D">'; Z='</span>'; OT='<span style="color:#0E6F7C">'; K='<span style="color:#171412">'
REELS={
'reel_app_adalilar':[
 ('cream','Adalılar için',f'Vapur saati, ilan, eczane... {O}hepsi ayrı yerde mi?{Z}','Adalar uygulaması bunları tek yerde toplar. Hızlı tur:','sun'),
 ('dark','1 · Bülten',f'Adanda olanı {O}ilk sen{Z} öğren.','Yalnızca seçtiğin adadan gelir:','mega',['Duyurular','Kesintiler','Anketler']),
 ('cream','2 · Topluluk',f'Adanın sesi, {O}bir akışta.{Z}','Komşularınla aynı akışta:','chat',['Soru sor','Fotoğraf ve video paylaş','Komşularınla birlikte takip et']),
 ('sea','3 · Tarifeler',f'Vapura {O}3 adımda{Z} bak.','Şehir Hatları ve Mavi Marmara seferleri:','ferry',['Kalkış iskelesini seç','Varış iskelesini seç','En yakın seferleri gör']),
 ('sand','4 · İlanlar',f'Adada ikinci el, {O}bir dokunuş.{Z}','Ada içinde alım-satım:','tag',['İlanını ver','Satıcıya telefonla ulaş']),
 ('teal','5 · Yerel hizmetler',f'Eczaneden ustaya, {OT}ada bir arada.{Z}','Çalışma saatleri aynı yerde:','cross',['Nöbetçi eczane ve veteriner','Berber ve usta']),
 ('orange','Şimdi indir',f'Linke tıkla, {K}hemen indir.{Z}','Google Play ve App Store\'da "adakolay"','check')],
'reel_app_bir_gun':[
 ('sand','Adada bir gün',f'Bir günün {O}ada hali.{Z}','Sabahtan akşama ada\'kolay yanında.','sun'),
 ('sea','Sabah · Tarifeler',f'Vapura {O}yetişecek misin?{Z}','Tarifeler modülünde:','ferry',['Kalkış ve varış iskelesini seç','En yakın seferleri gör','Kalkışa kalan süre kilit ekranında']),
 ('teal','Öğlen · Yerel hizmetler',f'Nöbetçi eczane {OT}hangisi?{Z}','Yerel hizmetlerde aynı yerde:','cross',['Nöbetçi eczane','Veteriner, berber, usta','Çalışma saatleri']),
 ('dark','Akşam · Bülten',f'Adada olanı {O}kaçırma.{Z}','Yalnızca seçtiğin adadan:','mega',['Duyurular ve kesintiler','Anketler']),
 ('cream','Akşam · Topluluk',f'Komşularınla {O}konuş.{Z}','Topluluk akışında:','chat',['Soru sor','Fotoğraf ve video paylaş']),
 ('orange','Şimdi indir',f'Hepsi {K}tek uygulamada.{Z}','Linke tıkla, indir · Google Play ve App Store','check')],
'reel_pos_kasa':[
 ('dark','Kasa programı',f'Kasa programında {O}ne aramalı?{Z}','Restoran, kafe ve market için 5 şey:','recv'),
 ('cream','1 · Barkodlu satış',f'Okut, sat, {O}stoğu izle.{Z}','Market için tek ekran:','bar',['Barkodu okut','Satışı yap','Stoğu takip et']),
 ('dark','2 · QR menü',f'Menü masada, {O}sipariş cebinde.{Z}','Masadaki QR kodla:','qr',['Müşteri menüyü açar','Garson çağırır','Sipariş verir']),
 ('cream','3 · ÖKC / TSM',f'Yasal entegrasyon {O}hazır.{Z}','ÖKC/TSM entegrasyonu ile çalışır; ayrıca Türkçe destek var.','check'),
 ('dark','4 · İnternet kesilse',f'Satış {O}durmaz.{Z}','Veritabanı kasa bilgisayarında durur:','wifi',['İnternet gitse de satış sürer','Günlük otomatik yedek alınır']),
 ('cream','5 · Ödeme',f'Ödeme tek adisyonda {O}bölünür.{Z}','Dört yöntem bir arada:','coin',['Nakit ve kart','Yemek kartı ve döviz']),
 ('orange','Ücretsiz dene',f'Kart bilgisi {K}istenmez.{Z}','Ücretsiz demo için DM · adakolay.com','check')],
'reel_pos_akis':[
 ('dark','Restoran akışı',f'Sipariş masada başlar, {O}kasada biter.{Z}','Masadan kasaya 3 adım:','recv'),
 ('cream','1 · Masa',f'Garson siparişi {O}telefondan{Z} alır.','Masada, kağıt kalem olmadan:','phone',['Garson masaya gider','Siparişi telefondan girer']),
 ('dark','2 · Mutfak',f'Adisyon {O}mutfağa{Z} düşer.','Sipariş anında iletilir:','recv',['Mutfak yazıcısına fiş çıkar','Mutfak ekranında görünür']),
 ('cream','3 · Kasa',f'Ödeme tek adisyonda {O}bölünür.{Z}','Hesabı istediğin gibi ayır:','coin',['Nakit ve kart','Yemek kartı ve döviz']),
 ('dark','Bonus',f'İnternet kesilse de {O}satış sürer.{Z}','Günlük otomatik yedek de var.','wifi'),
 ('orange','Ücretsiz dene',f'Kart bilgisi {K}istenmez.{Z}','Ücretsiz demo için DM · adakolay.com','check')],
}
REELS['reel_app_gunluk']=[
 ('cream','Adada günlük ihtiyaç',f'Hepsi tek yerden {O}gelse?{Z}','Yemek, market, su-tüp, ortak sepet ve canlı takip.','sun'),
 ('dark','1 · Yemek ve market',f'Adanın dükkânları {O}kapında.{Z}','Restoranlar, fırınlar ve marketler:','cart',['Adadan sipariş ver','Kapıda nakit ya da kartla öde']),
 ('sea','2 · Su ve tüp',f'Damacana ve tüp, {O}birkaç dokunuşta.{Z}','Sipariş ver, saati sen seç:','drop',['Damacana ve tüp seç','Teslim saatini sen seç']),
 ('sand','3 · Ortak sepet',f'Arkadaşlarınla {O}tek sipariş.{Z}','Herkes kendi ürününü ekler:','chat',['Arkadaşlarınla birleş','Herkes kendi ürününü ekler','Kimin ne ödeyeceği hazır']),
 ('teal','4 · Canlı takip',f'Siparişin {OT}kilit ekranında.{Z}','4 adımı canlı gör:','pin',['Alındı, hazırlanıyor','Yolda, teslim','Tahmini varış ve kalan süre']),
 ('sea','Üç adımda',f'Adanı seç, {O}sipariş ver, takip et.{Z}','Teslimat, bülten ve tarifeler adana göre gelir.','check'),
 ('orange','Şimdi indir',f'Linke tıkla, {K}hemen indir.{Z}','Google Play ve App Store\'da "adakolay"','check')]
REELS['reel_app_yayinda']=[
 ('dark','Yayında',f'Adalar için uygulama {O}artık yayında.{Z}','Google Play ve App Store\'da ada\'kolay.','check'),
 ('cream','1 · Yemek ve market',f'Adanın dükkânları {O}kapınızda.{Z}','Restoran, fırın ve market siparişi:','cart',['Adanın işletmelerinden sipariş','Kapıda nakit ya da kartla ödeme']),
 ('dark','2 · Canlı takip',f'Siparişin her adımı {O}kilit ekranında.{Z}','Sipariş durumu anlık görünür:','pin',['Alındı, hazırlanıyor','Yolda, teslim','Tahmini varış ve kalan süre']),
 ('sea','3 · Vapur tarifeleri',f'Kalkışa kalan süre {O}elinizin altında.{Z}','Şehir Hatları ve Mavi Marmara seferleri tek yerde:','ferry',['Seferleri takip edin','Geri sayım kilit ekranında']),
 ('cream','4 · Su, tüp, ortak sepet',f'Günlük ihtiyaçlar {O}birkaç dokunuşta.{Z}','Pratik siparişler:','drop',['Damacana ve tüp, saati siz seçin','Ortak sepette herkes kendi ürününü ekler']),
 ('teal','5 · Adadan haberler',f'Duyuru, eczane, {OT}ikinci el.{Z}','Adaya dair her şey aynı uygulamada:','mega',['Belediye duyuruları ve kesintiler','Nöbetçi eczane ve yerel hizmetler','İkinci el ilanlar']),
 ('orange','Şimdi indir',f'Linke tıkla, {K}hemen indir.{Z}','Google Play ve App Store · Kınalıada, Burgazada, Heybeliada, Büyükada','check')]
REELS['reel_app_moduller']=[
 ('cream','Adalar uygulaması',f'Adaya dair {O}her şey burada.{Z}','Bülten, Topluluk, İlanlar ve Yerel hizmetler.','sun'),
 ('dark','1 · Bülten',f'Adanda olanı {O}ilk sen{Z} öğren.','Yalnızca seçtiğin adadan:','mega',['Duyurular ve kesintiler','Anketler']),
 ('cream','2 · Topluluk',f'Adanın sesi, {O}bir akışta.{Z}','Komşularınla aynı akışta:','chat',['Soru sor','Fotoğraf ve video paylaş']),
 ('sand','3 · İlanlar',f'Adada al, {O}adada sat.{Z}','İkinci el alım-satım:','tag',['İlanını ver','Satıcıya telefonla ulaş']),
 ('teal','4 · Yerel hizmetler',f'Eczaneden ustaya, {OT}ada bir arada.{Z}','Çalışma saatleriyle tek listede:','cross',['Nöbetçi eczane','Veteriner, berber, usta']),
 ('orange','Şimdi indir',f'Linke tıkla, {K}hemen indir.{Z}','Google Play ve App Store\'da "adakolay"','check')]
REELS['reel_pos_sorun_cozum']=[
 ('dark','İşletme sahipleri için',f'Kasada bu sorunlar {O}tanıdık mı?{Z}','4 sorun, 4 çözüm. Hızlı tur:','recv'),
 ('cream','Sorun 1 · İnternet gitti',f'Satış {O}durmasın.{Z}','İnternet kesilse de kasa çalışır:','wifi',['Satış devam eder','Günlük otomatik yedek alınır']),
 ('dark','Sorun 2 · Sipariş kaybolur',f'Mutfak siparişi {O}anında{Z} görsün.','Garson telefondan girer:','phone',['Mutfak yazıcısına fiş çıkar','Mutfak ekranında görünür']),
 ('cream','Sorun 3 · Hesap ayrılmaz',f'Hesap {O}istediğin gibi{Z} bölünür.','Tek adisyonda ödeme yöntemleri:','coin',['Nakit ve kart','Yemek kartı ve döviz']),
 ('dark','Sorun 4 · Stok karışık',f'Okut, sat, {O}stoğu izle.{Z}','Marketiniz için barkodlu satış:','bar',['Barkodu okut','Satışı yap','Stoğu takip et']),
 ('orange','Ücretsiz dene',f'Kart bilgisi {K}istenmez.{Z}','Ücretsiz demo için DM · adakolay.com','check')]
NOVOICE={'reel_app_moduller','reel_pos_sorun_cozum','reel_app_gunluk'}
# KURAL: adakolayapp'te yalnızca Bülten, Tarifeler, İlanlar, Topluluk, Yerel Hizmetler AÇIK; sipariş modülleri (yemek-market, su-tüp, ortak sepet, canlı takip) HENÜZ AÇIK DEĞİL.
REELS['reel_app_bes_soru']=[
 ('cream','Adalılar için',f'Adada merak ettiklerin, {O}tek uygulamada.{Z}','5 soru, 5 cevap. Hızlı tur:','sun'),
 ('dark','Soru 1 · Kesinti var mı?',f'Adanda olanı {O}ilk sen{Z} öğren.','Bülten, yalnızca seçtiğin adadan gelir:','mega',['Duyurular ve kesintiler','Anketler']),
 ('sea','Soru 2 · Vapur kaçta?',f'Kalkışa kalan süre {O}cebinde.{Z}','Şehir Hatları ve Mavi Marmara seferleri:','ferry',['Kalkış ve varış iskelesini seç','En yakın seferleri gör']),
 ('teal','Soru 3 · Nöbetçi eczane?',f'Eczaneden ustaya, {OT}ada bir arada.{Z}','Yerel hizmetlerde çalışma saatleriyle:','cross',['Nöbetçi eczane ve veteriner','Berber ve usta']),
 ('sand','Soru 4 · Satmak mı istiyorsun?',f'Adada al, {O}adada sat.{Z}','İlanlarda ikinci el alım-satım:','tag',['İlanını ver','Satıcıya telefonla ulaş']),
 ('cream','Soru 5 · Komşuna mı soracaksın?',f'Adanın sesi, {O}bir akışta.{Z}','Toplulukta:','chat',['Soru sor','Fotoğraf ve video paylaş']),
 ('orange','Şimdi indir',f'Linke tıkla, {K}indir.{Z}','Google Play ve App Store\'da "adakolay"','check')]
REELS['reel_pos_gecis_kolay']=[
 ('dark','İşletme sahipleri için',f'Kasa programına geçmek {O}zor mu?{Z}','Başlamak kolay. 4 neden:','recv'),
 ('cream','1 · Önce dene',f'Kart bilgisi {O}istenmez.{Z}','Ücretsiz deneme:','check',['Ücretsiz dene','Kart bilgisi istenmez']),
 ('dark','2 · Kurulum',f'Windows 10 ve 11\'de {O}çalışır.{Z}','Kasa bilgisayarında:','desk',['Windows 10','Windows 11']),
 ('cream','3 · Destek',f'Türkçe destek {O}yanında.{Z}','Takıldığın yerde:','chat',['Türkçe destek','Demo için DM']),
 ('dark','4 · Güvence',f'Yedeği {O}sistem alır.{Z}','Günlük otomatik yedek:','disk',['Günlük otomatik yedek','İnternet kesilse de satış sürer']),
 ('orange','Ücretsiz demo',f'Hemen {K}başla.{Z}','Ücretsiz demo için DM · adakolay.com','check')]
NOVOICE|={'reel_app_bes_soru','reel_pos_gecis_kolay'}
REELS['reel_app_hangi_ada']=[
 ('sea','Hangi adadansın?',f'Kınalıada, Burgazada, Heybeliada, {O}Büyükada.{Z}','Dört adanın uygulaması. Önce adanı seç:','pin'),
 ('dark','1 · Bülten',f'Duyurular {O}adanıza göre{Z} gelir.','Seçtiğin adadan:','mega',['Duyurular ve kesintiler','Anketler']),
 ('sea','2 · Tarifeler',f'İskeleni seç, {O}seferleri gör.{Z}','Şehir Hatları ve Mavi Marmara:','ferry',['Kalkış iskelesini seç','Varış iskelesini seç','En yakın seferleri gör']),
 ('teal','3 · Yerel hizmetler',f'Eczane, veteriner, {OT}berber, usta.{Z}','Çalışma saatleriyle tek listede:','cross',['Nöbetçi eczane','Veteriner, berber, usta']),
 ('sand','4 · İlanlar',f'Adada al, {O}adada sat.{Z}','İkinci el alım-satım:','tag',['İlanını ver','Satıcıya telefonla ulaş']),
 ('cream','5 · Topluluk',f'Komşuna sormak {O}kolay.{Z}','Topluluk akışında:','chat',['Soru sor','Fotoğraf ve video paylaş']),
 ('orange','Şimdi indir',f'Linke tıkla, {K}indir.{Z}','Google Play ve App Store\'da "adakolay"','check')]
NOVOICE|={'reel_app_hangi_ada'}
REELS['reel_pos_qr_menu']=[
 ('dark','Restoran ve kafe sahipleri için',f'Müşteri menü için {O}garson mu bekliyor?{Z}','QR menüyle masada başlayan sipariş. Hızlı tur:','qr'),
 ('cream','1 · QR menü',f'Menü masada, {O}sipariş cebinde.{Z}','Masadaki QR kodla:','qr',['Müşteri menüyü açar','Garson çağırır','Sipariş verir']),
 ('dark','2 · Garson',f'Garson siparişi {O}telefondan{Z} girer.','Kağıt kalem olmadan:','phone',['Garson telefondan girer','Fiş mutfak yazıcısına çıkar','Mutfak ekranında görünür']),
 ('cream','3 · Kasa',f'Hesap {O}istediğin gibi{Z} bölünür.','Tek adisyonda ödeme yöntemleri:','coin',['Nakit ve kart','Yemek kartı ve döviz']),
 ('dark','4 · Güvence',f'İnternet kesilse de {O}satış sürer.{Z}','Günlük otomatik yedek de var:','wifi',['Satış devam eder','Günlük otomatik yedek']),
 ('orange','Ücretsiz dene',f'Kart bilgisi {K}istenmez.{Z}','Ücretsiz demo için DM · adakolay.com','check')]
NOVOICE|={'reel_pos_qr_menu'}
REELS['reel_pos_market']=[
 ('dark','Market sahipleri için',f'Kasada sıra, rafta {O}stok karışık mı?{Z}','Barkodlu satışla market akışı. Hızlı tur:','bar'),
 ('cream','1 · Barkod',f'Okut, sat, {O}stoğu izle.{Z}','Tek ekranda:','bar',['Barkodu okut','Satışı yap','Stoğu takip et']),
 ('dark','2 · ÖKC / TSM',f'Yasal entegrasyon {O}hazır.{Z}','ÖKC/TSM entegrasyonu ile çalışır. Cihaz desteği marka ve modele göre değişir.','check'),
 ('cream','3 · Ödeme',f'Hesap {O}istediğin gibi{Z} ödenir.','Müşteri nasıl isterse:','coin',['Nakit ve kart','Yemek kartı ve döviz']),
 ('dark','4 · İnternet kesilse',f'Satış {O}durmaz.{Z}','Kasa çalışmaya devam eder:','wifi',['İnternet gitse de satış sürer','Günlük otomatik yedek alınır']),
 ('cream','5 · Başlamak kolay',f'Windows 10 ve 11\'de {O}çalışır.{Z}','Takıldığında:','desk',['Windows 10 ve 11','Türkçe destek yanında']),
 ('orange','Ücretsiz dene',f'Kart bilgisi {K}istenmez.{Z}','Ücretsiz demo için DM · adakolay.com','check')]
NOVOICE|={'reel_pos_market'}
REELS['reel_app_reklam']=[
 ('cream','Adalar uygulaması',f'Adada her şey {O}tek uygulamada.{Z}','Kınalıada, Burgazada, Heybeliada ve Büyükada için. Hızlı tur:','sun'),
 ('dark','1 · Bülten',f'Adanda olanı {O}ilk sen{Z} öğren.','Adanı seç, yalnızca o adadan gelsin:','mega',['Duyurular','Kesintiler','Anketler']),
 ('cream','2 · Topluluk',f'Adanın sesi, {O}bir akışta.{Z}','Komşularınla aynı akışta:','chat',['Soru sor','Fotoğraf ve video paylaş']),
 ('sea','3 · Tarifeler',f'Vapuru {O}kaçırma.{Z}','Şehir Hatları ve Mavi Marmara seferleri:','ferry',['Kalkış ve varış iskelesini seç','En yakın seferleri gör','Kalkışa kalan süreyi takip et']),
 ('sand','4 · İlanlar',f'Adada al, {O}adada sat.{Z}','İkinci el alım-satım:','tag',['İlanını ver','Satıcıya telefonla ulaş']),
 ('teal','5 · Yerel hizmetler',f'Eczaneden ustaya, {OT}ada bir arada.{Z}','Çalışma saatleriyle tek listede:','cross',['Nöbetçi eczane','Veteriner, berber, usta']),
 ('dark','Yakında',f'Online yemek ve market {O}geliyor.{Z}','Adanın yemek ve market siparişi de bu uygulamada olacak.','cart'),
 ('sea','Dört ada, tek uygulama',f'Adanı seç, {O}hepsi senin için.{Z}','Kınalıada · Burgazada · Heybeliada · Büyükada','pin'),
 ('orange','Şimdi indir',f'Linke tıkla, {K}indir.{Z}','','check')]
NOVOICE|={'reel_app_reklam'}
REELS['reel_app_ekran']=[
 ('cream','Adalar uygulaması',f'Adada her şey {O}tek uygulamada.{Z}','Kınalıada · Burgazada · Heybeliada · Büyükada','sun'),
 ('dark','1 · Bülten',f'Adanda olanı {O}ilk sen{Z} öğren.','','mega'),
 ('cream','2 · Topluluk',f'Adanın sesi, {O}bir akışta.{Z}','','chat'),
 ('sea','3 · Tarifeler',f'İskeleni seç, {O}seferleri gör.{Z}','','ferry'),
 ('sea','3 · Tarifeler',f'Vapuru {O}kaçırma.{Z}','','ferry'),
 ('sand','4 · İlanlar',f'Adada al, {O}adada sat.{Z}','','tag'),
 ('teal','5 · Yerel hizmetler',f'Eczaneden ustaya, {OT}ada bir arada.{Z}','','cross'),
 ('dark','Yakında',f'Online yemek ve market {O}geliyor.{Z}','Adanın yemek ve market siparişi de bu uygulamada olacak.','cart'),
 ('orange','Şimdi indir',f'Linke tıkla, {K}indir.{Z}','','check')]
NOVOICE|={'reel_app_ekran'}
DUR={'reel_app_ekran':[3.4,3.6,3.6,3.6,3.6,3.6,3.6,3.4,3.8]}
REELS['reel_app_seferler_hatirlatici']=[
 ('dark','Tarifeler',f'Vapura {O}yetişecek misin?{Z}','Seferlere bak, hatırlatıcı kur.','cover'),
 ('cream','1 · İskeleleri seç',f'Nereden, {O}nereye?{Z}','Kalkış ve varış iskelesini seç.','e1'),
 ('orange','2 · Seferi gör',f'Sıradaki vapur, {K}kalkışa kaç dk.{Z}','En yakın seferler firmaya göre listelenir.','e2'),
 ('dark','3 · Hatırlat',f'Ne kadar önce {O}haber verelim?{Z}','5, 10, 15, 30 veya 60 dk önce seç.','e3'),
 ('dark','4 · Kilit ekranında',f'Kalkıştan önce {O}bildirim gelir.{Z}','','lock'),
 ('peach','Hepsi tek yerde',f'Telefonuna bak, {O}vapuru kaçırma.{Z}','Hatırlatıcılarım sekmesinde seferlerini görürsün.','bell'),
 ('orange','Şimdi indir',f'Linke tıkla, {K}indir.{Z}','Google Play ve App Store\'da "adakolay"','check')]
NOVOICE|={'reel_app_seferler_hatirlatici'}
REELS['reel_app_siparis']=[
 ('dark','Adada ihtiyaçların bitmez',f'Yemek, market, su, tüp. {O}Hepsi tek yerde.{Z}','Siparişin yolculuğuna bak:','cart'),
 ('cream','1 · Yemek ve market',f'Adanın lezzetleri {O}kapında.{Z}','Dört adada, uygulamadan sipariş:','cart',['Restoranlar','Fırınlar','Marketler']),
 ('sea','2 · Su ve tüp',f'Saatini {O}sen seç.{Z}','Birkaç dokunuşla:','drop',['Su ve tüp seç','Birkaç dokunuşla sipariş ver','Saatini sen seç']),
 ('sand','3 · Ortak sepet',f'Arkadaşlarınla {O}tek sipariş.{Z}','Siparişte birleşin:','check',['Arkadaşlarınla tek siparişte birleş','Kimin ne ödeyeceği hazır']),
 ('dark','4 · Canlı takip',f'Siparişin {O}kilit ekranında.{Z}','Uygulamayı açmadan izle:','pin',['Siparişin her adımını gör','Kilit ekranından takip et']),
 ('teal','Dört ada',f'Kınalıada, Burgazada, Heybeliada, {OT}Büyükada.{Z}','Adanı seç, siparişini ver.','pin'),
 ('orange','Şimdi indir',f'Linke tıkla, {K}indir.{Z}','Google Play ve App Store\'da "adakolay"','check')]
NOVOICE|={'reel_app_siparis'}
SES={
'reel_app_yayinda':['ada kolay Adalar uygulaması artık Google Play ve App Store\'da.','Adanın restoranları, fırınları ve marketleri kapıya geliyor.','Siparişin her adımı, kilit ekranından canlı takip edilir.','Şehir Hatları ve Mavi Marmara seferleri tek yerde. Kalkışa kalan süre kilit ekranında.','Su, tüp ve ortak sepet de birkaç dokunuşta.','Duyurular, nöbetçi eczane ve ikinci el ilanlar da uygulamada.','Dört adada hizmette. Linke tıklayın, hemen indirin.'],
'reel_app_adalilar':['Vapur saati, ilan, eczane. Hepsi ayrı yerde mi?','Bülten: duyurular, kesintiler, anketler.','Toplulukta soru sor, fotoğraf ve video paylaş.','Tarifelerde iskeleyi seç, en yakın seferleri gör.','İlanlarda adada al, adada sat. Satıcıya telefonla ulaş.','Nöbetçi eczane, veteriner, berber, usta. Hepsi tek listede.','Linke tıklayın, hemen indirin.'],
'reel_app_bir_gun':['Adada bir gün nasıl geçer? Ada kolay yanında.','Sabah vapura yetişecek misin? En yakın seferleri gör.','Öğlen nöbetçi eczane hangisi? Hepsi aynı yerde.','Akşam duyuruları ve kesintileri kaçırma.','Komşularınla sohbet et.','Hepsi tek uygulamada. Linke tıklayın, hemen indirin.'],
'reel_pos_kasa':['Kasa programında nelere bakmalı? Beş şey.','Barkodu okut, satışı yap, stoğu takip et.','Q R menü: müşteri menüyü açar, sipariş verir, garson çağırır.','Ö K C ve T S M entegrasyonu hazır.','İnternet kesilse de satış durmaz.','Ödeme bölünür: nakit, kart, yemek kartı, döviz.','Ücretsiz dene. Kart bilgisi istenmez.'],
'reel_pos_akis':['Sipariş masada başlar, kasada biter.','Masa: garson siparişi telefondan alır.','Mutfak: adisyon yazıcıya ve ekrana düşer.','Kasa: ödeme nakit, kart, yemek kartı veya dövizle bölünür.','İnternet kesilse de satış sürer.','Ücretsiz dene. Kart bilgisi istenmez.'],
'reel_app_gunluk':['Hepsi tek yerden gelse? Yemek, market, su, tüp.','Adanın restoranları, fırınları, marketleri kapında.','Damacana ve tüpü birkaç dokunuşla sipariş et.','Arkadaşlarınla tek siparişte birleş.','Siparişini kilit ekranından canlı takip et.','Adanı seç, sipariş ver, takip et.','Linke tıklayın, hemen indirin.']}
ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]
REELS['reel_pos_mutfak']=[
 ('dark','Restoran ve kafe sahipleri için',f'Sipariş mutfağa {O}nasıl ulaşıyor?{Z}','Garsondan mutfağa tek akış. Hızlı tur:','phone'),
 ('cream','1 · Garson',f'Sipariş masada, {O}telefondan{Z} girilir.','Kağıt kalem olmadan:','phone',['Masa seçilir','Ürünler girilir','Adisyon açılır']),
 ('dark','2 · Mutfak',f'Mutfak siparişi {O}anında{Z} görür.','İki seçenek:','recv',['Mutfak yazıcısından fiş çıkar','Mutfak ekranında görünür']),
 ('cream','3 · Kasa',f'Hesap kasada {O}kapanır.{Z}','Tek adisyonda ödeme:','coin',['Nakit ve kart','Yemek kartı ve döviz']),
 ('dark','4 · Patron',f'Günün özeti {O}cebinde.{Z}','Patron panelinden takip:','desk',['Ciroyu izle','Açık masaları gör']),
 ('orange','Ücretsiz dene',f'Kart bilgisi {K}istenmez.{Z}','Ücretsiz demo için DM · adakolay.com','check')]
NOVOICE|={'reel_pos_mutfak'}
if ONLY: REELS={k:v for k,v in REELS.items() if k in ONLY}
X=0.5; FPS=30; ANIM=2.0; VOICE='en-US-AvaMultilingualNeural'
import hashlib, wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import styles; styles.IC.update(IC)

import base64 as _b64
def _rek_scene(th,i,n,kick,title,body,icon=None,items=None):
    h=scene(th,i,n,kick,title,body,icon,items)
    if i==n-1:
        D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rozetler')
        gp='data:image/png;base64,'+_b64.b64encode(open(f'{D}/google-play.png','rb').read()).decode()
        ap='data:image/svg+xml;base64,'+_b64.b64encode(open(f'{D}/app-store.svg','rb').read()).decode()
        b=f'<div style="display:flex;gap:22px;margin-top:50px;position:relative;z-index:2"><img src="{gp}" style="height:120px"><img src="{ap}" style="height:120px"></div><div style="font-size:38px;margin-top:30px;font-weight:600">Google Play ve App Store\'da "adakolay"</div>'
        h=h.replace('</p></div></div></body>','</p>'+b+'</div></div></body>')
    return h
styles.STYLE['reel_app_reklam']=_rek_scene

import io as _io
_EK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ekran','app')
_EKC={}
def _ek(n):
    if n not in _EKC:
        from PIL import Image
        im=Image.open(f'{_EK}/{n}.jpg'); b=_io.BytesIO(); im.save(b,'JPEG',quality=90)
        _EKC[n]=(im.width,im.height,'data:image/jpeg;base64,'+_b64.b64encode(b.getvalue()).decode())
    return _EKC[n]
def _card(n,w,x,y,rot=0,z=2):
    cw,ch,u=_ek(n); h=int(w*ch/cw)
    return f'<img src="{u}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:{z};border-radius:54px;box-shadow:0 34px 70px rgba(0,0,0,.30),0 0 0 6px rgba(255,255,255,.9)">'
def _chip(t,x,y,rot,bg,fg,fs=36,z=6):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);z-index:{z};background:{bg};color:{fg};font-weight:700;font-size:{fs}px;padding:18px 34px;border-radius:99px;box-shadow:0 8px 0 rgba(23,20,18,.18);white-space:nowrap">{t}</div>'
_EKCSS='<style>.tt{position:absolute;left:80px;top:268px;width:920px;z-index:5}.tt .kick{margin-bottom:26px}.tt h1{font-size:92px;animation:none}</style>'
def _ek_scene(th,i,n,kick,title,body,icon=None,items=None):
    h=scene(th,i,n,kick,title,body,icon,items)
    if i>=n-2: return _rek_scene(th,i,n,kick,title,body,icon,items)
    bg,fg,bl,tile,soft=T[th]; dark=th in('dark','sea')
    A=('#FF5A2D','#fff'); B=('#fff','#171412') if dark else ('#171412','#fff')
    ch=lambda t,x,y,r,k=0,fs=36:_chip(t,x,y,r,*(A if k==0 else B),fs=fs)
    L=[]
    if i==0:
        L=[_card('t_sonuc',470,30,800,-8,2),_card('yerel',470,580,800,8,2),_card('bulten',560,260,690,0,3)]
        L.append(f'<div style="position:absolute;left:80px;top:560px;font-size:40px;font-weight:500;color:{soft};z-index:5">{body}</div>')
    elif i==1:
        L=[_card('bulten',620,410,640,3),ch('Duyuru',60,760,-5,0),ch('Haber',90,900,4,1),ch('Anket',60,1040,-4,0),ch('Adanı seç',100,1230,3,1,34)]
    elif i==2:
        L=[ch('Soru sor',70,600,-3,0),ch('Fotoğraf',360,620,3,1),ch('Video',620,600,-3,0),_card('top_feed',500,40,760,-4,2),_card('top_yeni',500,540,860,4,3)]
    elif i==3:
        L=[ch('Şehir Hatları',60,610,-3,1),ch('Mavi Marmara',400,630,3,0),_card('t_bos',500,40,780,-5,2),_card('t_sonuc',540,500,700,4,3)]
    elif i==4:
        L=[_card('t_hat',640,400,640,3)]+[ch(f'{d} dk',70+(k%2)*10,760+k*130,(-4,3,-3,4,-2)[k],k%2,40) for k,d in enumerate((5,10,15,30,60))]+[f'<div style="position:absolute;left:60px;top:1430px;width:320px;font-size:34px;font-weight:600;line-height:1.3;color:{soft};z-index:5">Kalkıştan önce haber verir.</div>']
    elif i==5:
        L=[ch('İlanını ver',70,610,-3,0),ch('Telefonla ulaş',400,630,3,1),_card('ilan1',520,40,790,-4,2),_card('ilan_bike',520,520,740,4,3)]
    elif i==6:
        L=[_card('yerel',620,410,630,-3)]+[ch(t,40+(k%2)*20,720+k*140,(-4,3,-3,4)[k],k%2,32) for k,t in enumerate(('Nöbetçi eczane','Berber / Kuaför','Otel / Pansiyon','Doktor / Klinik'))]
    top=h.split('<div class="mid')[0]
    top=top.replace('</style></head>',_EKCSS[7:-8]+'</style></head>') if False else top
    t=f'<div class=tt><div class=kick>{kick}</div><h1>{title}</h1></div>'
    out=top+t+''.join(L)+'</div></body></html>'
    return out.replace('</style></head>',_EKCSS.replace('<style>','').replace('</style>','')+'</style></head>',1)
styles.STYLE['reel_app_ekran']=_ek_scene
REELS['reel_app_film']=[('ink','','','','sun')]*11
NOVOICE|={'reel_app_film'}
DUR['reel_app_film']=[3.6,3.6,3.6,3.2,3.2,3.2,3.2,3.2,3.6,3.2,3.8]
TRANS={'reel_app_film':['fadeblack','smoothleft','smoothleft','smoothleft','smoothup','smoothleft','smoothleft','smoothleft','circleopen','fade']}
import film
styles.STYLE['reel_app_film']=lambda th,i,n,kick,title,body,icon=None,items=None: film.html(i,n,IC)
REELS['reel_app_ilan']=[('ink','','','','sun')]*7
NOVOICE|={'reel_app_ilan'}
DUR['reel_app_ilan']=[3.4,3.8,3.8,3.8,3.8,3.8,3.8]
TRANS['reel_app_ilan']=['fadeblack','smoothleft','smoothleft','smoothleft','smoothup','fade']
styles.STYLE['reel_app_ilan']=lambda th,i,n,kick,title,body,icon=None,items=None: film.html_ilan(i,n,IC)
# Story için video: aynı sahneler, link çıkartması bölgesi (alt ~270 px) boş
REELS['reel_app_ilan_story']=[('ink','','','','sun')]*7
NOVOICE|={'reel_app_ilan_story'}
DUR['reel_app_ilan_story']=DUR['reel_app_ilan']
TRANS['reel_app_ilan_story']=TRANS['reel_app_ilan']
styles.STYLE['reel_app_ilan_story']=lambda th,i,n,kick,title,body,icon=None,items=None: film.html_ilan(i,n,IC,story=True)
REELS['reel_pos_patron']=[('ink','','','','sun')]*7
NOVOICE|={'reel_pos_patron'}
DUR['reel_pos_patron']=[3.4,3.6,3.4,3.6,3.6,3.4,3.8]
TRANS['reel_pos_patron']=['fadeblack','smoothleft','smoothup','smoothleft','smoothleft','fade']
styles.STYLE['reel_pos_patron']=lambda th,i,n,kick,title,body,icon=None,items=None: film.html_pos(i,n,IC)
REELS['reel_app_hava_acil']=[('ink','','','','sun')]*7
NOVOICE|={'reel_app_hava_acil'}
DUR['reel_app_hava_acil']=[3.6,3.6,3.4,3.6,3.4,3.6,4.0]
TRANS['reel_app_hava_acil']=['fade','smoothleft','smoothleft','fadeblack','smoothleft','smoothleft']
styles.STYLE['reel_app_hava_acil']=lambda th,i,n,kick,title,body,icon=None,items=None: film.html_hava2(i,n,IC)

import film2
REELS['reel_app_yerel']=[('ink','','','','sun')]*7
NOVOICE|={'reel_app_yerel'}
DUR['reel_app_yerel']=[3.6,3.6,3.6,3.6,3.6,3.6,3.8]
TRANS['reel_app_yerel']=['fade','smoothleft','smoothleft','smoothleft','smoothleft','smoothleft']
styles.STYLE['reel_app_yerel']=lambda th,i,n,kick,title,body,icon=None,items=None: film2.html_yerel(i,n,IC)
REELS['reel_pos_internet']=[('ink','','','','sun')]*6
NOVOICE|={'reel_pos_internet'}
DUR['reel_pos_internet']=[4.0,4.2,4.2,4.2,4.2,4.4]
TRANS['reel_pos_internet']=['fadeblack','smoothup','smoothleft','smoothup','smoothleft']
styles.STYLE['reel_pos_internet']=lambda th,i,n,kick,title,body,icon=None,items=None: film2.html_net(i,n,IC)
REELS['reel_app_ortak_sepet']=[
 ('dark','Adada arkadaşlarınla',f'Dört kişi, bir sipariş. {O}Kim ne ödeyecek?{Z}','Ortak sepet bunu kolaylaştırır:','cart'),
 ('cream','1 · Tek sipariş',f'Herkes ayrı değil, {O}birlikte{Z} sipariş.','Arkadaşlarınla tek siparişte birleş.','check'),
 ('sand','2 · Kendi ürünün',f'Herkes {O}kendi ürününü{Z} ekler.','Seçimini sen yap, sepete ekle.','tag'),
 ('sea','3 · Hesap',f'Kimin ne ödeyeceği {O}hazır.{Z}','Ortak sepette hesap hazır.','coin'),
 ('cream','Kısaca',f'Üç adımda {O}ortak sepet.{Z}','Siparişi birlikte ver:','cart',['Tek siparişte birleş','Herkes kendi ürününü ekler','Kimin ne ödeyeceği hazır']),
 ('teal','Dört ada',f'Kınalıada, Burgazada, Heybeliada, {OT}Büyükada.{Z}','Adanı seç, birlikte sipariş ver.','pin'),
 ('orange','Şimdi indir',f'Linke tıkla, {K}indir.{Z}','Google Play ve App Store\'da "adakolay"','check')]
NOVOICE|={'reel_app_ortak_sepet'}
DUR['reel_app_ortak_sepet']=[3.6,3.4,3.4,3.4,4.2,3.4,3.8]
TRANS['reel_app_ortak_sepet']=['fade','smoothleft','smoothleft','smoothleft','smoothleft','smoothleft']
REELS['reel_pos_okc_tsm']=[
 ('dark','Restoran, kafe ve market sahipleri için',f'Tutarı cihaza {O}ikinci kez{Z} mi yazıyorsunuz?','Yazar kasa bağlantısı bunu bitirir:','recv'),
 ('cream','1 · Kasada',f'Nakit ya da Kart\'a {O}basın.{Z}','Kasada ödeme tipini seçince:','coin',['Satır ve tutar cihaza gider','Fiş cihazdan çıkar']),
 ('dark','2 · GMP-3',f'Yazar kasa POS ile {O}bağlantılı.{Z}','ada\'kolay Restoran ve Market, GMP-3 bağlantılı yazar kasa POS\'larla birlikte çalışır.','phone'),
 ('sand','3 · TSM',f'Ödeme masada ya da {O}kapıda.{Z}','TSM ile:','pin',['Android yazar kasa POS\'ta alınır','Masada ya da kapıda']),
 ('cream','Önemli not',f'Cihaz desteği marka ve modele {O}göre değişir.{Z}','Kurulumdan önce modelinizi bize yazın.','check'),
 ('orange','Ücretsiz demo',f'Modelinizi {K}yazın.{Z}','Ücretsiz demo için DM · adakolay.com','check')]
NOVOICE|={'reel_pos_okc_tsm'}
DUR['reel_pos_okc_tsm']=[3.8,4.0,4.2,4.0,4.0,3.8]
TRANS['reel_pos_okc_tsm']=['fade','smoothleft','smoothleft','smoothleft','smoothleft']
if ONLY: REELS={k:v for k,v in REELS.items() if k in ONLY}
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
def tts(text):
    h=hashlib.md5(text.encode()).hexdigest()[:10]; p=f'{TMP}/ses_{h}.mp3'
    if not os.path.exists(p):
        env=dict(os.environ)
        px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
        cmd=[sys.executable,'-m','edge_tts','--voice',VOICE,'--rate=-8%','--text',text,'--write-media',p]+(['--proxy',px] if px else [])
        subprocess.run(cmd,check=True,env=env)
    return p
async def render(name,sc,Ds):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for i,s in enumerate(sc):
            th,kick,title,body,icon,*ex=s
            await pg.set_content(styles.STYLE.get(name,scene)(th,i,len(sc),kick,title,body,icon,ex[0] if ex else None)); await pg.wait_for_timeout(300)
            d=f'{TMP}/{name}_{i}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d,exist_ok=True)
            sp=1.7 if name in NOVOICE else 1.0
            n=0 if name in NOVOICE else int(ANIM/sp*FPS)
            for f in range(n+1):
                await pg.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})",(f/FPS*1000*sp) if name not in NOVOICE else 10000)
                await pg.screenshot(path=f'{d}/{f:03d}.jpg',type='jpeg',quality=93)
            if i==0: await pg.screenshot(path=f'{TMP}/{name}_cover.png')
        await b.close()
def music(dur_s,bpm,seed,out):
    # VARSAYILAN: kullanıcının sağladığı parça, HER reel'de 0:00'dan başlar (telifsiz sentez müzik artık kullanılmaz).
    mf=os.environ.get('MUSIC_FILE') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'muzik_parca','spring_in_my_step_silent_partner.mp3')
    if not os.environ.get('MUSIC_SPLICE') and dur_s>26.5 and mf.endswith('spring_in_my_step_silent_partner.mp3'): os.environ['MUSIC_SPLICE']='24.9,29.43'  # 26. sn sessiz boşluğu atla
    if mf:
        sp=os.environ.get('MUSIC_SPLICE')  # "T1,T2": T1'e kadar çal, T2'den devam et (arada sessiz bölümü atlar)
        if sp:
            t1,t2=[float(v) for v in sp.split(',')]
            fc=f"[0:a]atrim=0:{t1+.3},asetpts=PTS-STARTPTS[a];[0:a]atrim={t2}:{t2+dur_s},asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.3:c1=tri:c2=tri,atrim=0:{dur_s:.2f}[o]"
            subprocess.run(['ffmpeg','-y','-v','error','-i',mf,'-filter_complex',fc,'-map','[o]','-ar','44100','-ac','2',out],check=True); return
        subprocess.run(['ffmpeg','-y','-v','error','-ss',os.environ.get('MUSIC_SS','0'),'-i',mf,'-t',f'{dur_s:.2f}','-ar','44100','-ac','2',out],check=True); return
    try:
        if os.environ.get('MUZIK','pop')=='pop':
            import muzik3; return muzik3.music(dur_s,bpm,seed,out)
        import muzik2; return muzik2.music(dur_s,bpm,seed,out,style=os.environ.get('MUZIK','enerjik'))
    except Exception as e: print('muzik2 yok, eski müzik:',e)
    import numpy as np
    sr=44100; beat=60/bpm; t=np.arange(int(sr*dur_s))/sr; o=np.zeros_like(t)
    def note(f,st,l,a,k='pl'):
        i=int(st*sr); n=min(int(l*sr),len(o)-i)
        if n<=0: return
        tt=np.arange(n)/sr
        if k=='pl': e=np.exp(-tt*5)*(1-np.exp(-tt*200)); w=np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt)
        else: e=np.minimum(tt/.15,1)*np.exp(-tt*1.2); w=np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*1.003*tt)
        o[i:i+n]+=a*e*w
    F=lambda m:440*2**((m-69)/12)
    progs=[[[60,64,67],[57,60,64],[53,57,60],[55,59,62]],[[62,65,69],[58,62,65],[55,58,62],[57,61,64]],[[55,59,62],[52,55,59],[60,64,67],[62,66,69]]]
    pr=progs[seed%3]
    for bb in range(int(dur_s/(beat*4))+1):
        ch=pr[bb%4]; t0=bb*beat*4
        for m in ch: note(F(m-12),t0,beat*4,.05,'pad')
        note(F(ch[0]-24),t0,beat*2,.16); note(F(ch[0]-24),t0+beat*2,beat*2,.12)
        for k in range(8): note(F(ch[k%3]+12+(12 if k%4==3 else 0)),t0+k*beat/2,beat,.09)
        for k in range(4):
            i=int((t0+k*beat)*sr); tt=np.arange(int(.15*sr))/sr
            if i+len(tt)<len(o): o[i:i+len(tt)]+=.22*np.sin(2*np.pi*(120*np.exp(-tt*30)+40)*tt)*np.exp(-tt*18)
    o=o/np.max(np.abs(o))*.55*np.minimum(1,t/.5)*np.minimum(1,(dur_s-t)/1.5)
    with wave.open(out,'w') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype(np.int16).tobytes())
def video(name,n,Ds,starts,vo,total,seed):
    clips=[]
    for i in range(n):
        c=f'{TMP}/{name}_{i}.mp4'; hold=max(Ds[i]-(1/FPS if name in NOVOICE else ANIM),0)
        subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i',f'{TMP}/{name}_{i}/%03d.jpg','-vf',f'tpad=stop_mode=clone:stop_duration={hold:.3f},format=yuv420p','-t',f'{Ds[i]:.3f}','-c:v','libx264','-preset','slow','-crf','12','-r',str(FPS),c],check=True); clips.append(c)
    inp=sum([['-i',c] for c in clips],[]); f='';last='[0:v]'
    for i in range(1,n):
        f+=f"{last}[{i}:v]xfade=transition={(TRANS.get(name) or ['smoothleft']*n)[i-1] if not vo else 'fade'}:duration={X}:offset={starts[i]:.3f}[v{i}];"; last=f'[v{i}]'
    silent=f'{TMP}/{name}_sessiz.mp4'
    subprocess.run(['ffmpeg','-y','-v','error']+inp+['-filter_complex',f.rstrip(';'),'-map',last,'-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv420p','-r',str(FPS),silent],check=True)
    # ses: sahne basina anlatim + ducking'li muzik
    mus=f'{TMP}/{name}_muzik.wav'; music(total,100+seed*4,seed,mus)
    if not vo:
        subprocess.run(['ffmpeg','-y','-v','error','-i',silent,'-i',mus,'-filter_complex',f'[1:a]volume=1.0,loudnorm=I=-16:TP=-1.5,afade=t=out:st={total-1.2:.2f}:d=1.2[out]','-map','0:v','-map','[out]','-c:v','copy','-c:a','aac','-b:a','160k','-t',f'{total:.3f}','-movflags','+faststart',f'{OUT}/{name}_muzikli.mp4'],check=True)
        from PIL import Image
        Image.open(f'{TMP}/{name}_cover.png').convert('RGB').save(f'{OUT}/{name}_cover.jpg',quality=92); return
    vin=sum([['-i',v] for v in vo],[]); parts=''
    for i in range(n): parts+=f"[{i+2}:a]adelay={int((starts[i]+0.4)*1000)}|{int((starts[i]+0.4)*1000)}[a{i}];"
    parts+=''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,asplit=2[v1][v2];[1:a]volume=0.55[m];[m][v1]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=450[md];[md][v2]amix=inputs=2:weights=0.6 1:normalize=0,loudnorm=I=-15:TP=-1.5[out]'
    subprocess.run(['ffmpeg','-y','-v','error','-i',silent,'-i',mus]+vin+['-filter_complex',parts,'-map','0:v','-map','[out]','-c:v','copy','-c:a','aac','-b:a','160k','-t',f'{total:.3f}','-movflags','+faststart',f'{OUT}/{name}_sesli.mp4'],check=True)
    from PIL import Image
    Image.open(f'{TMP}/{name}_cover.png').convert('RGB').save(f'{OUT}/{name}_cover.jpg',quality=92)
for seed,(name,sc) in enumerate(REELS.items()):
    if name in NOVOICE:
        X=0.6; vo=[]; Ds=DUR.get(name) or [3.4 if len(sc)>6 else 3.8]*len(sc)
    else:
        X=0.5; vo=[tts(t) for t in SES[name]]; assert len(vo)==len(sc),name
        Ds=[max(3.6,dur(v)+1.1) for v in vo]
    starts=[0.0]
    for i in range(1,len(sc)): starts.append(starts[-1]+Ds[i-1]-X)
    total=starts[-1]+Ds[-1]
    asyncio.run(render(name,sc,Ds)); video(name,len(sc),Ds,starts,vo,total,seed); print(name,round(total,1),'sn')
