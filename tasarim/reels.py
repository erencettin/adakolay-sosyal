# ada'kolay reels üretici: sahneleri HTML olarak çizer (Playwright), ffmpeg ile zoom + geçişli MP4 yapar.
# Kullanım: python3 reels.py  (çıktı: ../2026-12-01/reel_*.mp4 ve reel_*_cover.jpg)
import asyncio, os, subprocess, sys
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
.it{display:flex;align-items:center;gap:26px;border-radius:30px;padding:24px 32px;margin-top:18px;font-weight:600;font-size:44px;letter-spacing:-.02em}
.it .n{min-width:64px;height:64px;border-radius:50%;background:#FF5A2D;color:#fff;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}
.sm .tile{width:190px;height:190px;border-radius:54px;margin-bottom:36px}.sm h1{font-size:96px}.sm p{font-size:40px;margin-top:22px}
p{font-size:44px;line-height:1.38;margin-top:34px;max-width:900px}
'''
IC={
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
    its=''.join(f'<div class=it style="background:{cb}"><div class=n style="{"background:#171412" if th=="orange" else ""}">{j+1}</div><div>{t}</div></div>' for j,t in enumerate(items)) if items else ''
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
 ('dark','1 · Bülten',f'Adanda olanı {O}ilk sen{Z} öğren.','Yalnızca seçtiğin adadan gelir:','mega',['Duyurular','Kesintiler','Anketler ve etkinlikler']),
 ('cream','2 · Topluluk',f'Adanın sesi, {O}bir akışta.{Z}','Komşularınla aynı akışta:','chat',['Soru sor','Fotoğraf ve video paylaş','Komşularınla birlikte takip et']),
 ('sea','3 · Tarifeler',f'Vapura {O}3 adımda{Z} bak.','Şehir Hatları ve Mavi Marmara seferleri:','ferry',['Kalkış iskelesini seç','Varış iskelesini seç','En yakın seferleri gör']),
 ('sand','4 · İlanlar',f'Adada ikinci el, {O}bir dokunuş.{Z}','Ada içinde alım-satım:','tag',['İlanını ver','Satıcıya telefonla ulaş']),
 ('teal','5 · Yerel hizmetler',f'Eczaneden ustaya, {OT}ada bir arada.{Z}','Çalışma saatleri aynı yerde:','cross',['Nöbetçi eczane ve veteriner','Berber ve usta']),
 ('orange','Çok yakında',f'Haberdar olmak için {K}takip et.{Z}','ada\'kolay · Adalar uygulaması','check')],
'reel_app_bir_gun':[
 ('sand','Adada bir gün',f'Bir günün {O}ada hali.{Z}','Sabahtan akşama ada\'kolay yanında.','sun'),
 ('sea','Sabah · Tarifeler',f'Vapura {O}yetişecek misin?{Z}','Tarifeler modülünde:','ferry',['Kalkış ve varış iskelesini seç','En yakın seferleri gör','Kalkışa kalan süre kilit ekranında']),
 ('teal','Öğlen · Yerel hizmetler',f'Nöbetçi eczane {OT}hangisi?{Z}','Yerel hizmetlerde aynı yerde:','cross',['Nöbetçi eczane','Veteriner, berber, usta','Çalışma saatleri']),
 ('dark','Akşam · Bülten',f'Adada olanı {O}kaçırma.{Z}','Yalnızca seçtiğin adadan:','mega',['Duyurular ve kesintiler','Anketler ve etkinlikler']),
 ('cream','Akşam · Topluluk',f'Komşularınla {O}konuş.{Z}','Topluluk akışında:','chat',['Soru sor','Fotoğraf ve video paylaş']),
 ('orange','Çok yakında',f'Hepsi {K}tek uygulamada.{Z}','ada\'kolay · Haberdar olmak için takip et','check')],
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
REELS['reel_app_gunluk']=[ # 12-05
 ('cream','Adada günlük ihtiyaç','Yemek, market, su-tüp... <span style="color:#FF5A2D">hepsi tek yerde olsa?</span>','Adalar uygulamasında şunlar da var.','sun'),
 ('dark','Yemek ve market','Yemek ve market <span style="color:#FF5A2D">ada\'da.</span>','Yemek-market bölümü.','cart'),
 ('sea','Su ve tüp','Su ve tüp <span style="color:#FF5A2D">ada\'da.</span>','Su-tüp bölümü.','drop'),
 ('sand','Ortak sepet','Ortak <span style="color:#FF5A2D">sepet.</span>','Adalar uygulamasında ortak sepet özelliği de var.','chat'),
 ('teal','Canlı takip','Canlı <span style="color:#0E6F7C">takip.</span>','Adalar uygulamasında canlı takip de var.','pin'),
 ('orange','Çok yakında','Haberdar olmak için <span style="color:#171412">takip et.</span>','ada\'kolay · Adalar uygulaması','check')]
ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]
if ONLY: REELS={k:v for k,v in REELS.items() if k in ONLY}
D=3.6; X=0.5
async def render():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for name,sc in REELS.items():
            for i,s in enumerate(sc):
                th,kick,title,body,icon,*ex=s
                await pg.set_content(scene(th,i,len(sc),kick,title,body,icon,ex[0] if ex else None)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=f'{TMP}/{name}_{i}.png')
        await b.close()
def video(name,n):
    clips=[]
    for i in range(n):
        c=f'{TMP}/{name}_{i}.mp4'
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{TMP}/{name}_{i}.png','-vf',f"zoompan=z='1+0.0005*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(D*30)}:s=1080x1920:fps=30,format=yuv420p",'-c:v','libx264','-preset','veryfast','-crf','20',c],check=True); clips.append(c)
    inp=sum([['-i',c] for c in clips],[]); f='';last='[0:v]'
    for i in range(1,n):
        off=i*(D-X); f+=f"{last}[{i}:v]xfade=transition=fade:duration={X}:offset={off:.2f}[v{i}];"; last=f'[v{i}]'
    subprocess.run(['ffmpeg','-y','-v','error']+inp+['-filter_complex',f.rstrip(';'),'-map',last,'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart','-r','30',f'{OUT}/{name}.mp4'],check=True)
    from PIL import Image
    Image.open(f'{TMP}/{name}_0.png').convert('RGB').save(f'{OUT}/{name}_cover.jpg',quality=92)
asyncio.run(render())
for k,v in REELS.items(): video(k,len(v)); print(k)
