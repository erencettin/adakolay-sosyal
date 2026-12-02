import asyncio, os
from playwright.async_api import async_playwright
OUT=os.environ.get('OUT','../2026-12-01'); os.makedirs(OUT,exist_ok=True)
CSS='''
*{box-sizing:border-box;margin:0;padding:0}
:root{--o:#FF5A2D;--d:#171412;--c:#F8F5F2;--p:#FBD5C5}
body{width:1080px;font-family:'Poppins',sans-serif;overflow:hidden}
.c{position:relative;width:1080px;display:flex;flex-direction:column;overflow:hidden}
.post .c{height:1350px;padding:76px 72px 70px}
.story .c{height:1920px;padding:190px 80px 250px}
.logo{font-weight:700;font-size:50px;letter-spacing:-.04em}
.logo b{color:var(--o);font-weight:700}
.hd{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2}
.pill{background:var(--o);color:#fff;font-weight:600;font-size:28px;padding:14px 28px;border-radius:99px;letter-spacing:.01em}
h1{font-weight:700;font-size:92px;line-height:1.08;letter-spacing:-.03em;position:relative;z-index:2}
.story h1{font-size:104px}
.sub{font-size:34px;line-height:1.4;font-weight:400;position:relative;z-index:2;margin-top:26px;max-width:880px}
.blob{position:absolute;border-radius:50%;z-index:0}
.vis{position:relative;z-index:2;flex:1;margin-top:20px}
.story .vis{justify-content:center!important;gap:34px!important}
.story .ckt{font-size:56px!important}
.post .soon{display:none}
.c>*:not(.vis){flex-shrink:0}
.chip{display:inline-block;font-weight:600;font-size:34px;padding:18px 34px;border-radius:99px}
'''
def logo(color): return f'<div class="logo" style="color:{color}">ada<b>\'kolay</b></div>'
D={}
# 1 TARIFELER (teal, ferry illustration)
D['tarifeler']=lambda: f'''
<div class=c style="background:#0E3B47;color:#fff">
<div class=blob style="width:900px;height:900px;right:-300px;top:-380px;background:#0F6B78"></div>
<div class=hd>{logo('#fff')}<div class=pill>TARİFELER</div></div>
<div style="height:70px"></div>
<h1>Vapur saati<br>cebinde.</h1>
<svg viewBox="0 0 936 520" style="position:absolute;left:0;bottom:0;width:1080px;z-index:1">
 <circle cx="720" cy="170" r="110" fill="#FF5A2D"/>
 <g transform="translate(120,150)">
  <rect x="120" y="50" width="330" height="90" rx="14" fill="#F8F5F2"/>
  <rect x="190" y="-10" width="190" height="68" rx="12" fill="#F8F5F2"/>
  <rect x="255" y="-70" width="60" height="70" rx="8" fill="#FF5A2D"/><rect x="249" y="-80" width="72" height="18" rx="6" fill="#171412"/>
  <g fill="#0E3B47"><rect x="150" y="76" width="44" height="34" rx="8"/><rect x="214" y="76" width="44" height="34" rx="8"/><rect x="278" y="76" width="44" height="34" rx="8"/><rect x="342" y="76" width="44" height="34" rx="8"/><rect x="406" y="76" width="28" height="34" rx="8"/><rect x="214" y="6" width="40" height="32" rx="8"/><rect x="278" y="6" width="40" height="32" rx="8"/><rect x="342" y="6" width="22" height="32" rx="8"/></g>
  <path d="M70 140 H520 L470 210 H130 Z" fill="#171412"/><rect x="95" y="150" width="400" height="10" fill="#FF5A2D"/>
 </g>
 <path d="M0 360 q58 -34 117 0 t117 0 t117 0 t117 0 t117 0 t117 0 t117 0 t117 0 V520 H0Z" fill="#0F6B78"/>
 <path d="M0 410 q58 -34 117 0 t117 0 t117 0 t117 0 t117 0 t117 0 t117 0 t117 0 V520 H0Z" fill="#14808E"/>
</svg><div class=sub style="color:#CFE3E6">Şehir Hatları ve Mavi Marmara seferleri tek yerde. Kalkışa kalan süre kilit ekranında.</div>
<div class=vis>
<div style="position:absolute;left:0;top:0;display:flex;gap:16px;flex-wrap:wrap">
<span class=chip style="background:#fff;color:#0E3B47">Şehir Hatları</span><span class=chip style="background:#fff;color:#0E3B47">Mavi Marmara</span></div>
</div></div>'''
ICON={'x':'<path d="M40 14v52M14 40h52" stroke="#fff" stroke-width="14" stroke-linecap="round"/>',
 'paw':'<g fill="#fff"><circle cx="20" cy="34" r="8"/><circle cx="34" cy="20" r="8"/><circle cx="48" cy="20" r="8"/><circle cx="62" cy="34" r="8"/><ellipse cx="41" cy="52" rx="18" ry="14"/></g>',
 'cut':'<g stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"><circle cx="20" cy="58" r="10"/><circle cx="60" cy="58" r="10"/><path d="M26 50L58 12M54 50L22 12"/></g>',
 'wr':'<g stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"><path d="M18 62L48 32"/><path d="M46 14a16 16 0 0 0 20 20l-8-2-6-8z" fill="#fff"/></g>'}
def row(ic,t,col): return f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:34px;padding:26px 34px;box-shadow:0 8px 0 rgba(23,20,18,.07)"><svg width="86" height="86" viewBox="0 0 80 80"><rect width="80" height="80" rx="24" fill="{col}"/>{ICON[ic]}</svg><div style="font-weight:600;font-size:46px;letter-spacing:-.02em;flex:1">{t}</div><div style="font-size:50px;color:#FF5A2D">→</div></div>'
D['yerel']=lambda: f'''
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:760px;height:760px;left:-300px;bottom:-300px;background:#FBD5C5"></div>
<div class=hd>{logo('#171412')}<div class=pill>YEREL HİZMETLER</div></div>
<div style="height:60px"></div>
<h1>Eczaneden<br>ustaya, ada<br>bir arada.</h1>
<div class=vis style="display:flex;flex-direction:column;justify-content:flex-end;gap:20px;margin-top:40px">
{row('x','Nöbetçi eczane','#FF5A2D')}{row('paw','Veteriner','#0F6B78')}{row('cut','Berber','#171412')}{row('wr','Usta','#FF5A2D')}
<div style="font-size:30px;color:#6b625b;margin-top:6px">Çalışma saatleri aynı yerde.</div></div></div>'''
def tag(t,rot,bg,fg,x,y,fs=40): return f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);background:{bg};color:{fg};font-weight:600;font-size:{fs}px;padding:20px 38px;border-radius:99px;box-shadow:0 8px 0 rgba(23,20,18,.12)">{t}</div>'
D['ilan']=lambda: f'''
<div class=c style="background:#F3E5D8;color:#171412">
<div class=blob style="width:1000px;height:1000px;right:-380px;top:-300px;background:#FFCDA0"></div>
<div class=hd>{logo('#171412')}<div class=pill style="background:#171412">İLANLAR</div></div>
<div style="height:60px"></div>
<h1>Adada ikinci el,<br>bir dokunuş.</h1>
<div class=sub style="color:#5a504a">Ada içinde ilan ver, satıcıya telefonla ulaş.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-evenly;align-items:center">
<svg viewBox="0 0 470 340" style="width:560px;transform:rotate(-7deg)"><path d="M130 30H410a40 40 0 0 1 40 40V270a40 40 0 0 1-40 40H130L20 170Z" fill="#FF5A2D"/><circle cx="108" cy="170" r="17" fill="#F3E5D8"/><text x="170" y="165" font-family="Poppins" font-weight="700" font-size="72" fill="#fff">İKİNCİ</text><text x="170" y="245" font-family="Poppins" font-weight="700" font-size="72" fill="#171412">EL</text></svg>
<div style="position:relative;width:936px;height:250px">
{tag('Bisiklet &amp; elektrikli',-4,'#fff','#171412',0,0,38)}
{tag('İkinci el eşya',4,'#171412','#fff',500,20,38)}
<svg viewBox="0 0 300 190" style="position:absolute;left:650px;top:115px;width:270px;transform:rotate(4deg)" fill="none" stroke-linecap="round" stroke-linejoin="round"><g stroke="#171412" stroke-width="10"><circle cx="60" cy="130" r="42"/><circle cx="240" cy="130" r="42"/><path d="M90 52h32M190 46h30M205 70L240 130"/></g><path d="M60 130L105 60 205 70 125 130Z M105 60L125 130" stroke="#FF5A2D" stroke-width="10"/><path d="M205 70L190 46" stroke="#FF5A2D" stroke-width="10"/></svg>
{tag('Telefonla ara',3,'#fff','#FF5A2D',230,150,36)}
</div>
</div>
<div class=soon style="align-self:center;font-weight:600;font-size:40px;background:#171412;color:#fff;padding:20px 44px;border-radius:99px">Çok yakında 🧡</div>
</div></div>'''
def ck(t): return f'<div style="display:flex;align-items:center;gap:22px;font-size:44px;font-weight:600;letter-spacing:-.02em" class="ckt"><svg width="64" height="64" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#FF5A2D"/><path d="M18 33l10 10 19-21" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>{t}</div>'
D['trial']=lambda: f'''
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:900px;height:900px;right:-420px;bottom:-380px;background:#6B2D1B"></div>
<div class=hd>{logo('#fff')}<div class=pill>ÜCRETSİZ DENE</div></div>
<div style="height:60px"></div>
<h1>Kart bilgisi<br>istemeden<br>dene.</h1>
<div class=vis style="display:flex;flex-direction:column;justify-content:flex-end;gap:26px;margin-top:40px">
<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 20px">{ck('Restoran')}{ck('Market')}{ck('QR Menü')}{ck('Garson')}{ck('ÖKC / TSM')}</div>
<div style="display:flex;gap:16px;flex-wrap:wrap;margin-top:18px"><span class=chip style="background:#2a2420;font-size:30px">Windows 10 ve 11</span><span class=chip style="background:#2a2420;font-size:30px">Türkçe destek</span><span class=chip style="background:#fff;color:#171412;font-size:30px">adakolay.com</span></div></div></div>'''

def stp(n,t,s,bg,fg): return f'<div class=stpi style="background:{bg};color:{fg}"><div class=num>{n}</div><div><div class=st>{t}</div><div class=ss>{s}</div></div></div>'
def bars():
    import random; r=random.Random(7); x=0; out=''
    while x<560:
        w=r.choice([6,6,10,14,20]); g=r.choice([6,8,12])
        out+=f'<rect x="{x}" y="0" width="{w}" height="190"/>'; x+=w+g
    return out
D['barkod']=lambda: f"""
<style>.stp{{display:flex;gap:18px;align-items:stretch}}.story .stp{{flex-direction:column;gap:26px}}
.stpi{{flex:1;display:flex;align-items:center;gap:20px;border-radius:34px;padding:26px 26px}}.story .stpi{{padding:36px 40px;gap:30px}}
.num{{font-weight:700;font-size:64px;line-height:1;color:#FF5A2D;min-width:50px}}.story .num{{font-size:90px;min-width:70px}}
.st{{font-weight:700;font-size:38px;letter-spacing:-.02em}}.story .st{{font-size:56px}}.ss{{font-size:25px;opacity:.75;margin-top:4px}}.story .ss{{font-size:34px}}</style>
<div class=c style="background:#FF5A2D;color:#fff">
<div class=blob style="width:900px;height:900px;left:-380px;bottom:-420px;background:#E84A1F"></div>
<div class=hd>{logo('#fff').replace("<b>","<b style='color:#171412'>")}<div class=pill style="background:#171412">MARKET · BARKOD</div></div>
<div style="height:50px"></div>
<h1>Barkodu okut,<br><span style="color:#171412">satış tamam.</span></h1>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-evenly;gap:30px">
<div style="background:#fff;border-radius:40px;padding:44px 52px;position:relative;box-shadow:0 12px 0 rgba(23,20,18,.18);align-self:center;width:100%">
<svg viewBox="0 0 560 190" style="width:100%;display:block" fill="#171412">{bars()}<rect x="-20" y="86" width="600" height="8" rx="4" fill="#FF5A2D"/></svg>
<div style="font-weight:600;font-size:30px;color:#171412;letter-spacing:.3em;margin-top:18px;text-align:center">8 690000 123456</div></div>
<div class=stp>{stp('1','Okut','Barkodlu satış','#fff','#171412')}{stp('2','Sat','Tek ekranda','#171412','#fff')}{stp('3','İzle','Stok takibi','#fff','#171412')}</div>
</div><div style="position:relative;z-index:2;text-align:center;font-weight:600;font-size:34px;margin-top:22px">Ücretsiz demo için DM · adakolay.com</div></div>"""

# --- YAYINDA (Google Play) duyurusu: özellik ızgarası (gönderi) + QR odaklı (story) ---
import qrcode, io, base64
PLAY='https://play.google.com/store/apps/details?id=com.adakolay.adakolay'
def qr_uri():
    q=qrcode.QRCode(border=1,box_size=12,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(PLAY); q.make(fit=True)
    im=q.make_image(fill_color='#171412',back_color='white').convert('RGB'); b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
IC2={'cart':'<path d="M8 14h12l8 36h32l8-26H24" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="34" cy="62" r="6" fill="#fff"/><circle cx="56" cy="62" r="6" fill="#fff"/>',
'drop':'<path d="M40 8C28 26 18 38 18 50a22 22 0 0 0 44 0C62 38 52 26 40 8z" fill="#fff"/>',
'chat':'<path d="M12 16h56a8 8 0 0 1 8 8v28a8 8 0 0 1-8 8H38L22 72V60h-10a8 8 0 0 1-8-8V24a8 8 0 0 1 8-8z" fill="#fff"/><g fill="#FF5A2D"><circle cx="28" cy="38" r="5"/><circle cx="42" cy="38" r="5"/><circle cx="56" cy="38" r="5"/></g>',
'pin':'<path d="M40 74C24 52 18 42 18 32a22 22 0 0 1 44 0c0 10-6 20-22 42z" fill="#fff"/><circle cx="40" cy="32" r="9" fill="#FF5A2D"/>',
'ferry':'<rect x="26" y="30" width="30" height="14" rx="4" fill="#fff"/><rect x="34" y="20" width="16" height="12" rx="3" fill="#fff"/><path d="M12 46h56l-8 14H22z" fill="#fff"/><path d="M6 68q8-6 17 0t17 0 17 0 17 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>',
'mega':'<path d="M14 34h12l30-16v44L26 46H14z" fill="#fff"/><rect x="22" y="46" width="10" height="18" rx="4" fill="#fff"/>'}
def tile(ic,t,s2):
    return f'<div class=ftl><svg width="78" height="78" viewBox="0 0 80 80"><rect width="80" height="80" rx="22" fill="#FF5A2D"/><g transform="translate(10 10) scale(.75)">{IC2[ic]}</g></svg><div><div class=ft>{t}</div><div class=fs>{s2}</div></div></div>'
FEAT=[('cart','Yemek &amp; Market','Kapıda nakit ya da kart'),('drop','Su &amp; Tüp','Saatini sen seç'),('chat','Ortak sepet','Tek siparişte birleş'),('pin','Canlı takip','Kilit ekranında'),('ferry','Vapur tarifeleri','Şehir Hatları, Mavi Marmara'),('mega','Bülten','Duyurular ve kesintiler')]
D['yayinda']=lambda: f"""
<style>.ftl{{display:flex;align-items:center;gap:20px;background:#221E1B;border-radius:28px;padding:22px 24px}}.ft{{font-weight:700;font-size:33px;letter-spacing:-.02em;color:#fff;line-height:1.15}}.fs{{font-size:23px;color:#b9b1aa;margin-top:2px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.story .grid{{display:none}}.sg{{display:none}}.story .sg{{display:flex;flex-wrap:wrap;gap:16px}}.sg span{{background:#2a2420;color:#fff;font-weight:600;font-size:34px;padding:16px 30px;border-radius:99px}}
.row{{display:flex;align-items:center;gap:30px;background:#fff;color:#171412;border-radius:36px;padding:24px 34px}}.bd{{display:flex;flex-direction:column;gap:12px}}.bd span{{background:#171412;color:#fff;font-weight:700;font-size:30px;padding:16px 28px;border-radius:18px;white-space:nowrap;text-align:center}}.arr{{display:none}}.story .arr{{display:block}}
.story .row{{flex-direction:column;padding:56px 44px;gap:30px;text-align:center}}.story .bd{{flex-direction:row;gap:22px}}.story .bd span{{font-size:44px;padding:26px 44px;border-radius:26px}}
.rt1{{font-weight:700;font-size:44px;letter-spacing:-.03em;line-height:1.1}}.story .rt1{{font-size:84px}}.rt2{{font-size:28px;color:#5a504a;margin-top:10px}}.story .rt2{{font-size:38px}}
.story h1{{font-size:112px}}</style>
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:900px;height:900px;right:-520px;top:-500px;background:#FF5A2D"></div>
<div class=blob style="width:700px;height:700px;left:-330px;bottom:-330px;background:#2a2420"></div>
<div class=hd>{logo('#fff')}<div class=pill style="background:#fff;color:#171412">YAYINDA</div></div>
<div style="height:46px"></div>
<h1>Adalar için<br>uygulama<br><span style="color:#FF5A2D">artık yayında.</span></h1>
<div class=sub style="color:#d9d2cb;margin-top:18px">Google Play ve App Store'da ada'kolay. Kınalıada, Burgazada, Heybeliada ve Büyükada.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:flex-end;gap:22px;margin-top:26px">
<div class=grid>{''.join(tile(*f) for f in FEAT)}</div><div class=sg><span>Yemek &amp; Market</span><span>Su &amp; Tüp</span><span>Ortak sepet</span><span>Canlı takip</span><span>Vapur tarifeleri</span><span>Bülten</span><span>Yerel hizmetler</span><span>İkinci el</span></div>
<div class=row><div class=bd><span>Google Play</span><span>App Store</span></div><div><div class=rt1>Linke tıkla, indir.</div><div class=rt2>Google Play ve App Store'da "adakolay"</div></div><svg class=arr width="90" height="90" viewBox="0 0 80 80"><path d="M40 12v48M18 40l22 22 22-22" stroke="#FF5A2D" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>"""

# --- ADALAR UYGULAMASI: dört modül (Bülten, Topluluk, İlanlar, Yerel Hizmetler) ---
BADGE_DIR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rozetler')
def badge_row():
    # Resmî Google Play / App Store rozetleri tasarim/rozetler/google-play.(png|svg) ve app-store.(png|svg) olarak konursa kullanılır;
    # yoksa metin rozeti çıkar. Logoları kodla ÇİZME.
    import glob
    def pick(n):
        for e in ('svg','png'):
            p=os.path.join(BADGE_DIR,f'{n}.{e}')
            if os.path.exists(p): return p
    g,a=pick('google-play'),pick('app-store')
    if g and a:
        def uri(p):
            ext=p.rsplit('.',1)[1]; mt='image/svg+xml' if ext=='svg' else 'image/png'
            return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
        return f'<div class=bdg><img src="{uri(g)}"><img src="{uri(a)}"></div>'
    return '<div class=bdg><span>Google Play</span><span>App Store</span></div>'
IC2['tag']='<path d="M30 12h30a8 8 0 0 1 8 8v30a8 8 0 0 1-2 5L42 68a8 8 0 0 1-11 0L12 49a8 8 0 0 1 0-11L28 14a8 8 0 0 1 2-2z" fill="#fff"/><circle cx="54" cy="26" r="6" fill="#FF5A2D"/>'
IC2['cross']='<path d="M40 12v56M12 40h56" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
MODS=[('mega','Bülten','Duyurular, kesintiler, anketler ve etkinlikler','#2A2420','#fff','#c9c2bc'),
      ('chat','Topluluk','Soru sor, fotoğraf ve video paylaş','#F8F5F2','#171412','#5a504a'),
      ('tag','İlanlar','Adada al, adada sat','#F3E5D8','#171412','#5a504a'),
      ('cross','Yerel hizmetler','Nöbetçi eczane, veteriner, berber, usta','#E3F3F4','#0E3B47','#41666d')]
def mtile(ic,t,d,bg,fg,soft,extra=''):
    return f'<div class=mt style="background:{bg};color:{fg};{extra}"><svg width="92" height="92" viewBox="0 0 80 80"><rect width="80" height="80" rx="24" fill="#FF5A2D"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div class=mn>{t}</div><div class=md style="color:{soft}">{d}</div></div>'
D['moduller']=lambda: f"""
<style>.mt{{border-radius:44px;padding:34px 34px 38px;box-shadow:0 14px 0 rgba(0,0,0,.28);display:flex;flex-direction:column;gap:10px}}
.mn{{font-weight:700;font-size:44px;letter-spacing:-.03em;margin-top:14px}}.md{{font-size:27px;line-height:1.3}}
.mg{{display:grid;grid-template-columns:1fr 1fr;gap:26px}}.mg>div:nth-child(even){{transform:translateY(34px)}}
.story .mg{{grid-template-columns:1fr;gap:26px}}.story .mg>div:nth-child(even){{transform:none}}
.story .mt{{flex-direction:row;align-items:center;flex-wrap:wrap;column-gap:30px;padding:30px 36px}}.story .mt svg{{flex:none}}.story .mn{{margin:0;font-size:56px}}.story .md{{width:100%;font-size:32px}}
.story .mt:nth-child(1){{transform:rotate(-1.6deg) translateX(-10px)}}.story .mt:nth-child(2){{transform:rotate(1.4deg) translateX(14px)}}.story .mt:nth-child(3){{transform:rotate(-1.2deg) translateX(-6px)}}.story .mt:nth-child(4){{transform:rotate(1.6deg) translateX(10px)}}
.bdg{{display:flex;gap:18px;align-items:center}}.bdg span{{background:#fff;color:#171412;font-weight:700;font-size:28px;padding:18px 28px;border-radius:20px;white-space:nowrap}}.bdg img{{height:90px}}
.dl{{display:flex;align-items:center;justify-content:space-between;gap:24px;position:relative;z-index:2}}.dlt{{font-weight:700;font-size:40px;letter-spacing:-.03em;color:#fff}}.dls{{font-size:26px;color:#d9d2cb;margin-top:4px}}
.story .dl{{flex-direction:column;align-items:flex-start;gap:20px}}.story .dlt{{font-size:54px}}.story .dls{{font-size:32px}}.story .bdg span{{font-size:40px;padding:24px 44px}}.story .bdg img{{height:120px}}
.story h1{{font-size:104px}}.post h1{{font-size:90px}}</style>
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:700px;height:700px;right:-330px;top:-390px;background:#FF5A2D"></div>
<div class=blob style="width:760px;height:760px;left:-360px;bottom:-380px;background:#2a2420"></div>
<div class=hd>{logo('#fff')}<div class=pill style="background:#fff;color:#171412">ADALAR UYGULAMASI</div></div>
<div style="height:44px"></div>
<h1>Adaya dair<br>her şey <span style="color:#FF5A2D">burada.</span></h1>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-between;margin-top:36px">
<div class=mg>{''.join(mtile(*m) for m in MODS)}</div>
<div class=dl style="margin-top:56px"><div><div class=dlt>Linke tıkla, indir.</div><div class=dls>Google Play ve App Store'da "adakolay"</div></div>{badge_row()}</div>
</div></div>"""

ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,f in D.items():
            if ONLY and n not in ONLY: continue
            for fmt,h in (('post',1350),('story',1920)):
                await pg.set_viewport_size({'width':1080,'height':h})
                await pg.set_content(f'<html><head><style>{CSS}</style></head><body class="{fmt}">{f()}</body></html>')
                await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'{n}_{fmt}.png')
        await b.close()
asyncio.run(main())
from PIL import Image
for n in D:
    if ONLY and n not in ONLY: continue
    for fmt in('post','story'):
        Image.open(f'{n}_{fmt}.png').convert('RGB').save(f'{OUT}/new_{n}_{fmt}.jpg',quality=93)
