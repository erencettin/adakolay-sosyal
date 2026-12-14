# adakolaypos POST üretici (BalkanPOS tarzı: koyu zemin + turuncu vurgu + Windows pencere çerçevesinde gerçek ekran).
# Kullanım: python3 build_post.py [anahtar ...]   Çıktı: OUT (varsayılan ./out) altında 2160x2700 JPG (HD, 4:5).
# İçerik: aşağıdaki P sözlüğüne yeni gönderi ekle. Metin kaynağı pos.adakolay.com; telefon numarası YAZMA.
import asyncio, os, sys
from playwright.async_api import async_playwright
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get('OUT',H+'/out'); os.makedirs(OUT,exist_ok=True)
CSS=open(H+'/stil.css').read()
def ic(p): return f'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#FF5A2D" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
I={'wifi':'<path d="M2 2l20 20"/><path d="M8.5 16.4a5 5 0 0 1 7 0"/><path d="M2 8.8a15 15 0 0 1 4.2-2.6"/><path d="M10.7 5.1A15 15 0 0 1 22 8.8"/><path d="M5 12.9a10 10 0 0 1 3.2-2"/><path d="M12 20h.01"/>',
'okc':'<path d="M6 2h12v20l-3-2-3 2-3-2-3 2z"/><path d="M9 7h6M9 11h6M9 15h4"/>','phone':'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
'kitchen':'<path d="M4 15h16v2a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z"/><path d="M6 15a6 6 0 0 1 12 0"/><path d="M12 6V4"/>','split':'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20a6 6 0 0 1 12 0M15 15a5 5 0 0 1 6 5"/>',
'chart':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>','backup':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>','multi':'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>'}
def card(i,t,s): return f'<div class=card><div class=ic>{ic(I[i])}</div><b>{t}</b><span>{s}</span></div>'
def win(img,title="ada'kolay Restoran"): return f'<div class=win><div class=tb><span>{title}</span><div class=ctl><i>&#8211;</i><i>&#9633;</i><i>&#10005;</i></div></div><img src="file://{H}/ekran/{img}"></div>'
def head(pill): return f'<div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>{pill}</div></div>'
G='<div class=glow style="width:760px;height:760px;right:-320px;top:-300px;background:radial-gradient(circle,rgba(255,90,45,.28),rgba(255,90,45,0) 70%)"></div>'
FOOT='<div class=foot><span>DM veya yorum yapın</span><span>pos.adakolay.com</span></div>'
def chips(*a,bottom=148): return f'<div class=chips style="bottom:{bottom}px">'+''.join(f'<div>{x}</div>' for x in a)+'</div>'
P={}
P['ozellik']=f'''<div class=c>{G}{head('Restoran · Kafe')}<h1>Restoranınız için<br><em>8 güçlü özellik.</em></h1><div class=sub>Windows kasada çalışır, internet kesilse de satış sürer.</div>
<div class=cards>{card('wifi','İnternetsiz satış','Bağlantı kesilse de kasa durmaz.')}{card('okc','ÖKC ve TSM','Yazar kasa entegrasyonu hazır.')}{card('phone','Garson telefonda','Sipariş doğrudan mutfağa gider.')}{card('kitchen','Mutfak ekranı','Mutfak yazıcısı ve ekran birlikte.')}{card('split','Hesabı kişi başı böl','Nakit, kart, yemek kartı.')}{card('chart','19 rapor','Gün sonu ve satış raporları.')}{card('backup','Günlük otomatik yedek','Verileriniz her gün yedeklenir.')}{card('multi','Çoklu kasa','Kasalar tek veritabanına bağlanır.')}</div>
{chips('Ücretsiz deneme','Kart bilgisi istenmez','Mevcut cihazlar bağlanır',bottom=140)}{FOOT}</div>'''
P['ekran']=f'''<div class=c>{G}{head('Aylık ₺719’dan · KDV dahil')}<h1>Satış, masa ve ürün<br><em>tek ekranda.</em></h1><div class=sub>Biten ürünü kasadan kapatın, her yerde tükendi görünür.</div>{win('tukendi.png')}
<div class=list><div class=li><div>İnternet kesilse de satış sürer</div></div><div class=li><div>Garson telefonundan sipariş</div></div><div class=li><div>Mutfak ekranı ve yazıcı</div></div><div class=li><div>ÖKC ve TSM desteği</div></div></div>{FOOT}</div>'''
P['fiyat']=f'''<div class=c>{G}{head('Fiyatlar')}<h1>Fiyat net,<br><em>sürpriz yok.</em></h1><div class=sub>Tüm fiyatlara KDV dahildir. Paketler şube başınadır.</div>
<div style="padding:0 64px;margin-top:34px;display:flex;flex-direction:column;gap:22px;position:relative;z-index:2">
<div class=pcard><div class=lbl>ADA'KOLAY RESTORAN · 3 PAKET</div><div class=price style="margin-top:14px">₺719<small>/ay'dan</small></div><div class=note>Yıllık ödemede ₺7.199'dan</div></div>
<div class=pcard><div class=lbl>ADA'KOLAY QR MENÜ</div><div style="display:flex;align-items:baseline;gap:22px;margin-top:14px"><div class=price>₺199<small>/ay</small></div><div style="font-size:34px;color:#8f857e;text-decoration:line-through">₺249</div></div><div class=note>Yıllık ₺1.992 · %20 kampanya, ilk alıma özel, 1 Ocak 2027'ye kadar</div></div></div>
{chips('Ücretsiz deneme','Kart bilgisi istenmez','Deneme verisi korunur',bottom=140)}{FOOT}</div>'''
async def main(only):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        for k,v in P.items():
            if only and k not in only: continue
            f=f'{OUT}/{k}.html'; open(f,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{v}')
            await pg.goto('file://'+f); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/{k}.png'); Image.open(f'{OUT}/{k}.png').convert('RGB').save(f'{OUT}/{k}.jpg',quality=95); os.remove(f'{OUT}/{k}.png'); os.remove(f)
            print(k)
        await b.close()
asyncio.run(main(sys.argv[1:]))
