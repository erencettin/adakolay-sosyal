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
def scene(th,i,n,kick,title,body,icon=None,outro=False):
    bg,fg,bl,tile,soft=T[th]
    dots=''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n))
    lc=fg
    ic=f'<div class=tile style="background:{tile}"><svg width="170" height="170" viewBox="0 0 80 80">{IC[icon]}</svg></div>' if icon else ''
    k=f'<div class=kick style="{"background:#171412" if th=="orange" else ""}">{kick}</div>' if kick else ''
    return f'''<html><head><style>{CSS}</style></head><body><div class=s style="background:{bg};color:{fg}">
<div class=blob style="width:1100px;height:1100px;right:-480px;top:-300px;background:{bl}"></div>
<div class=blob style="width:800px;height:800px;left:-380px;bottom:-250px;background:{bl};opacity:.6"></div>
<div class=top><div class=logo style="color:{lc}">ada<b{' style="color:#171412"' if th=="orange" else ''}>'kolay</b></div><div class=dots style="color:{fg}">{dots}</div></div>
<div class=mid>{ic}{k}<h1>{title}</h1><p style="color:{soft}">{body}</p></div></div></body></html>'''
REELS={
'reel_app_adalilar':[ # 12-02
 ('cream','Adalılar için','Adada her şey <span style="color:#FF5A2D">tek yerde.</span>','Bülten, topluluk, vapur tarifeleri, ikinci el ilanlar ve yerel hizmetler.','sun'),
 ('dark','Bülten','Adanda olanı <span style="color:#FF5A2D">ilk sen</span> öğren.','Duyurular, kesintiler, anketler ve etkinlikler. Yalnızca seçtiğin adadan gelir.','mega'),
 ('cream','Topluluk','Adanın sesi, <span style="color:#FF5A2D">bir akışta.</span>','Soru sor, fotoğraf ve video paylaş, komşularınla birlikte takip et.','chat'),
 ('sea','Tarifeler','Vapur saati <span style="color:#FF5A2D">cebinde.</span>','Kalkış ve varış iskelesini seç, en yakın seferleri gör.','ferry'),
 ('sand','İlanlar','Adada ikinci el, <span style="color:#FF5A2D">bir dokunuş.</span>','Ada içinde ilan ver, satıcıya telefonla ulaş.','tag'),
 ('teal','Yerel hizmetler','Eczaneden ustaya, <span style="color:#0E6F7C">ada bir arada.</span>','Nöbetçi eczane, veteriner, berber, usta. Çalışma saatleri aynı yerde.','cross'),
 ('orange','Çok yakında','Haberdar olmak için <span style="color:#171412">takip et.</span>','ada\'kolay · Adalar uygulaması','check')],
'reel_app_bir_gun':[ # 12-04
 ('sand','Adada bir gün','Bir günün <span style="color:#FF5A2D">ada hali.</span>','Sabahtan akşama, ada\'kolay yanında.','sun'),
 ('sea','Sabah','Vapura <span style="color:#FF5A2D">yetişecek misin?</span>','Tarifeler modülüyle kalkış ve varış iskelesini seç, en yakın seferleri gör.','ferry'),
 ('teal','Öğlen','Nöbetçi eczane <span style="color:#0E6F7C">hangisi?</span>','Yerel hizmetlerde nöbetçi eczane, veteriner, berber ve usta aynı yerde.','cross'),
 ('cream','Akşam','Adada olanları <span style="color:#FF5A2D">kaçırma.</span>','Bülten: duyurular, kesintiler, anketler ve etkinlikler. Topluluk: komşularınla birlikte takip et.','mega'),
 ('orange','Çok yakında','Hepsi <span style="color:#171412">tek uygulamada.</span>','ada\'kolay · Haberdar olmak için takip et','check')],
'reel_pos_kasa':[ # 12-02
 ('dark','Kasa programı','Kasa programında <span style="color:#FF5A2D">ne aramalı?</span>','Restoran, kafe ve market için tek program.','recv'),
 ('cream','Barkodlu satış','Okut, sat, <span style="color:#FF5A2D">stoğu izle.</span>','Barkodlu satış ve stok takibi tek ekranda.','bar'),
 ('dark','QR menü','Menü masada, <span style="color:#FF5A2D">sipariş cebinde.</span>','Masadaki QR koddan menü açılır; müşteri garson çağırabilir ve sipariş verebilir.','qr'),
 ('cream','ÖKC / TSM','Yasal entegrasyon <span style="color:#FF5A2D">hazır.</span>','ÖKC/TSM entegrasyonu ile çalışır.','check'),
 ('dark','İnternet kesilse','Satış <span style="color:#FF5A2D">durmaz.</span>','Veritabanı kasa bilgisayarında durur. Günlük otomatik yedek de var.','wifi'),
 ('orange','Ücretsiz dene','Kart bilgisi <span style="color:#171412">istenmez.</span>','Ücretsiz demo için DM · adakolay.com','check')],
'reel_pos_akis':[ # 12-04
 ('dark','Restoran akışı','Sipariş masada başlar, <span style="color:#FF5A2D">kasada biter.</span>','3 adımda masadan kasaya.','recv'),
 ('cream','1 · Masa','Garson siparişi <span style="color:#FF5A2D">telefondan</span> alır.','Masada, kağıt kalem olmadan.','phone'),
 ('dark','2 · Mutfak','Adisyon <span style="color:#FF5A2D">mutfağa</span> düşer.','Mutfak yazıcısına ve ekranına gider.','recv'),
 ('cream','3 · Kasa','Ödeme tek adisyonda <span style="color:#FF5A2D">bölünür.</span>','Nakit, kart, yemek kartı, döviz.','coin'),
 ('orange','Ücretsiz dene','Kart bilgisi <span style="color:#171412">istenmez.</span>','Ücretsiz demo için DM · adakolay.com','check')],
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
                th,kick,title,body,icon=s
                await pg.set_content(scene(th,i,len(sc),kick,title,body,icon)); await pg.wait_for_timeout(250)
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
