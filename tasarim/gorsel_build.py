# KURALLAR (kullanıcı onayladı):
# - "Çok yakında" / "haberdar ol" etiketi veya ifadesi KULLANMA. Uygulama Google Play ve App Store'da YAYINDA; CTA: "Linke tıkla, indir".
# - Gönderi/story'de gerçek Google Play ve App Store rozetleri tasarim/rozetler/ klasöründeki resmî dosyalardan gelir; logoları kodla ÇİZME.
# - "etkinlik" ifadesi kullanma (uygulamada yok). Telifli müzik kullanma.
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
MODS=[('mega','Bülten','Duyurular, kesintiler, anketler','#2A2420','#fff','#c9c2bc'),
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
.bdg{{display:flex;gap:18px;align-items:center}}.bdg span{{background:#fff;color:#171412;font-weight:700;font-size:28px;padding:18px 28px;border-radius:20px;white-space:nowrap}}.bdg img{{height:76px}}
.dl{{display:flex;align-items:center;justify-content:space-between;gap:24px;position:relative;z-index:2}}.dlt{{font-weight:700;font-size:40px;letter-spacing:-.03em;color:#fff}}.dls{{font-size:26px;color:#d9d2cb;margin-top:4px}}
.story .dl{{flex-direction:column;align-items:flex-start;gap:20px}}.story .dlt{{font-size:54px}}.story .dls{{font-size:32px}}.story .bdg span{{font-size:40px;padding:24px 44px}}.story .bdg img{{height:104px}}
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

# --- NASIL KULLANILIR: Bülten, Topluluk, Tarifeler, İlanlar (carousel nk1..nk6 + story nkstory) ---
NK_CSS="""<style>
.nkd{display:flex;gap:12px;align-items:center}.nkd i{width:14px;height:14px;border-radius:50%;background:currentColor;opacity:.25}.nkd i.on{opacity:1;background:#FF5A2D;width:44px;border-radius:9px}
.stepc{position:relative;display:flex;align-items:center;gap:34px;padding:30px 36px;border-radius:38px;box-shadow:0 10px 0 rgba(0,0,0,.14)}
.stepn{flex:none;width:92px;height:92px;border-radius:50%;background:#FF5A2D;color:#fff;font-weight:700;font-size:56px;display:flex;align-items:center;justify-content:center;position:relative;z-index:2}
.stept{font-weight:700;font-size:48px;letter-spacing:-.025em;line-height:1.12}.steps2{font-size:29px;margin-top:6px;opacity:.78}
.flow{display:flex;flex-direction:column;gap:30px;position:relative;z-index:2}
.flow .stepc:not(:last-child)::after{content:"";position:absolute;left:82px;top:100%;width:8px;height:30px;background:#FF5A2D;border-radius:4px;z-index:1}
.swipe{position:relative;z-index:2;font-weight:600;font-size:34px;display:flex;align-items:center;gap:14px}
.bdg{display:flex;gap:18px;align-items:center}.bdg span{background:#fff;color:#171412;font-weight:700;font-size:34px;padding:22px 38px;border-radius:22px;white-space:nowrap}.bdg img{height:100px}
</style>"""
NKT={'bulten':('#171412','#fff','#2A2420','#c9c2bc'),'topluluk':('#F8F5F2','#171412','#fff','#5a504a'),'tarife':('#0E3B47','#fff','#14505e','#CFE3E6'),'ilan':('#F3E5D8','#171412','#fff','#5a504a')}
def nkdots(i,n=6): return '<div class=nkd>'+''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n))+'</div>'
def nk_slide(i,key,ic,name,sub,steps,foot=None):
    bg,fg,card,soft=NKT[key]; lc=fg
    st=''.join(f'<div class=stepc style="background:{card};color:{"#171412" if card in ("#fff",) else fg}"><div class=stepn>{j+1}</div><div><div class=stept>{t}</div>'+(f'<div class=steps2>{d}</div>' if d else '')+'</div></div>' for j,(t,d) in enumerate(steps))
    ft=f'<div style="position:relative;z-index:2;margin-top:34px;align-self:flex-start;background:#FF5A2D;color:#fff;font-weight:600;font-size:32px;padding:16px 32px;border-radius:99px">{foot}</div>' if foot else ''
    return f"""{NK_CSS}<div class=c style="background:{bg};color:{fg}">
<div class=blob style="width:640px;height:640px;right:-300px;top:-380px;background:{'#FF5A2D' if key=='bulten' else '#FFCDA0' if key=='ilan' else '#0F6B78' if key=='tarife' else '#FBD5C5'}"></div>
<div class=hd>{logo(lc)}<div class=pill style="background:{'#fff' if key in('bulten','tarife') else '#171412'};color:{'#171412' if key in('bulten','tarife') else '#fff'}">NASIL KULLANILIR</div></div>
<div style="height:36px"></div>
<div style="display:flex;align-items:center;gap:30px;position:relative;z-index:2"><svg width="150" height="150" viewBox="0 0 80 80"><rect width="80" height="80" rx="24" fill="#FF5A2D"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div><div style="font-weight:700;font-size:86px;letter-spacing:-.04em;line-height:1">{name}</div><div style="font-size:36px;color:{soft};margin-top:10px">{sub}</div></div></div>
<div class=vis style="display:flex;flex-direction:column;justify-content:center;margin-top:40px"><div class=flow>{st}</div>{ft}</div>
<div style="display:flex;justify-content:space-between;align-items:center;color:{fg};position:relative;z-index:2">{nkdots(i)}<div class=swipe>Kaydır <span style="color:#FF5A2D">→</span></div></div></div>"""
IC2['tag2']=IC2['tag']
D['nk1']=lambda: f"""{NK_CSS}<div class=c style="background:#FF5A2D;color:#fff">
<div class=blob style="width:900px;height:900px;left:-420px;bottom:-460px;background:#E84A1F"></div><div class=blob style="width:700px;height:700px;right:-300px;top:-300px;background:#FF7A52"></div>
<div class=hd>{logo('#fff').replace("<b>","<b style='color:#171412'>")}<div class=pill style="background:#171412">ADALAR UYGULAMASI</div></div>
<div style="height:80px"></div>
<h1 style="font-size:104px">Modülleri<br>nasıl<br><span style="color:#171412">kullanırsın?</span></h1>
<div class=sub style="color:#fff">4 modül, 3'er adım. Kaydır, öğren.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:flex-end;gap:18px"><div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">
{''.join(f'<div style="background:#fff;color:#171412;border-radius:30px;padding:22px 26px;display:flex;align-items:center;gap:20px;box-shadow:0 8px 0 rgba(23,20,18,.18)"><svg width="68" height="68" viewBox="0 0 80 80"><rect width="80" height="80" rx="22" fill="#FF5A2D"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div style="font-weight:700;font-size:38px;letter-spacing:-.02em">{n}</div></div>' for ic,n in [('mega','Bülten'),('chat','Topluluk'),('ferry','Tarifeler'),('tag','İlanlar')])}
</div><div class=swipe style="justify-content:flex-end;margin-top:14px;color:#171412">Kaydır <span style="color:#fff">→</span></div></div></div>"""
D['nk2']=lambda: nk_slide(1,'bulten','mega','Bülten','Adanda olanı ilk sen öğren.',[('Adanı seç','O adanın duyuruları gelir'),('Duyuruları ve kesintileri gör','Belediye ve kurum duyuruları'),('Anketlere göz at','Adana dair anketler')])
D['nk3']=lambda: nk_slide(2,'topluluk','chat','Topluluk','Adanın sesi, bir akışta.',[('Akışı aç','Komşularının paylaşımları'),('Soru sor','Fotoğraf ve video paylaş'),('Komşularınla birlikte takip et','')])
D['nk4']=lambda: nk_slide(3,'tarife','ferry','Tarifeler','Vapur saati cebinde.',[('Kalkış iskelesini seç',''),('Varış iskelesini seç',''),('En yakın seferleri gör','Şehir Hatları ve Mavi Marmara')],foot='Kalkışa kalan süre kilit ekranında')
D['nk5']=lambda: nk_slide(4,'ilan','tag','İlanlar','Adada al, adada sat.',[('İlanını ver','Ada içinde ikinci el'),('Adadaki ilanlara göz at',''),('Satıcıya telefonla ulaş','')])
D['nk6']=lambda: f"""{NK_CSS}<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:800px;height:800px;right:-380px;top:-380px;background:#FF5A2D"></div><div class=blob style="width:760px;height:760px;left:-360px;bottom:-380px;background:#2a2420"></div>
<div class=hd>{logo('#fff')}<div class=pill style="background:#fff;color:#171412">ŞİMDİ DENE</div></div>
<div style="height:90px"></div>
<h1 style="font-size:100px">Hepsi<br>tek uygulamada.<br><span style="color:#FF5A2D">Hemen indir.</span></h1>
<div class=sub style="color:#d9d2cb">Bülten, Topluluk, Tarifeler ve İlanlar. Kınalıada, Burgazada, Heybeliada ve Büyükada.</div>
<style>.nk6 .bdg span{{background:#171412!important;color:#fff!important}}</style><div class="vis nk6" style="display:flex;flex-direction:column;justify-content:flex-end;gap:26px"><div style="background:#fff;color:#171412;border-radius:38px;padding:36px 40px;display:flex;flex-direction:column;gap:22px;position:relative;z-index:2"><div style="font-weight:700;font-size:54px;letter-spacing:-.03em">Linke tıkla, indir.</div>{badge_row().replace('class=bdg','class=bdg style="gap:18px"')}<div style="font-size:28px;color:#5a504a">Google Play ve App Store'da "adakolay"</div></div>
<div style="display:flex;justify-content:flex-end">{nkdots(5)}</div></div></div>"""
def nkrow(ic,name,line,bg,fg):
    return f'<div style="background:{bg};color:{fg};border-radius:42px;padding:34px 40px;display:flex;align-items:center;gap:34px;box-shadow:0 12px 0 rgba(0,0,0,.22)"><svg width="120" height="120" viewBox="0 0 80 80" style="flex:none"><rect width="80" height="80" rx="24" fill="#FF5A2D"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div><div style="font-weight:700;font-size:60px;letter-spacing:-.035em;line-height:1">{name}</div><div style="font-size:36px;margin-top:10px;opacity:.82">{line}</div></div></div>'
D['nkstory']=lambda: f"""{NK_CSS}<div class=c style="background:#FF5A2D;color:#fff">
<div class=blob style="width:1000px;height:1000px;right:-480px;bottom:-420px;background:#E84A1F"></div>
<div class=hd>{logo('#fff').replace("<b>","<b style='color:#171412'>")}<div class=pill style="background:#171412">YENİ</div></div>
<div style="height:40px"></div>
<h1 style="font-size:112px">Nasıl<br>kullanılır?</h1>
<div class=sub style="color:#fff;margin-top:18px;font-size:38px">4 modül, her biri birkaç dokunuş.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:center;gap:26px;margin-top:34px">
{nkrow('mega','Bülten','Adanı seç, duyuruları gör','#171412','#fff')}{nkrow('chat','Topluluk','Soru sor, fotoğraf paylaş','#F8F5F2','#171412')}{nkrow('ferry','Tarifeler','İskeleyi seç, seferleri gör','#0E3B47','#fff')}{nkrow('tag','İlanlar','İlan ver, satıcıyı ara','#F3E5D8','#171412')}
<div style="text-align:center;font-weight:700;font-size:44px;margin-top:14px;position:relative;z-index:2">Linke tıkla, indir.</div><div style="display:flex;justify-content:center;position:relative;z-index:2">{badge_row().replace('class=bdg','class=bdg style="gap:24px"')}</div></div></div>"""

# --- POS: ÖKC/TSM (tutarı cihaza ayrıca yazmayın) ---
def pnode(n,t,s2,bg,fg,nb='#FF5A2D',nc='#fff'):
    return f'<div class=pn style="background:{bg};color:{fg}"><div class=pnn style="background:{nb};color:{nc}">{n}</div><div><div class=pnt>{t}</div><div class=pns>{s2}</div></div></div>'
D['okc']=lambda: f"""<style>.pf{{display:flex;gap:18px;align-items:stretch}}.story .pf{{flex-direction:column;gap:20px}}.pn{{flex:1;border-radius:36px;padding:28px 24px 32px;box-shadow:0 10px 0 rgba(0,0,0,.14)}}.story .pn{{padding:30px 40px;display:flex;align-items:center;gap:30px}}.story .pnn{{margin:0!important;flex:none}}.story .gmp{{display:none}}.story .sub{{font-size:34px!important}}
.pnn{{width:64px;height:64px;border-radius:50%;background:#FF5A2D;color:#fff;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center;margin-bottom:18px}}.pnt{{font-weight:700;font-size:38px;letter-spacing:-.03em;line-height:1.08}}.pns{{font-size:27px;margin-top:10px;opacity:.8;line-height:1.3}}
.story .pnt{{font-size:52px}}.story .pns{{font-size:32px}}.arrow{{align-self:center;font-weight:700;font-size:44px;color:#FF5A2D;flex:none}}.story .arrow{{transform:rotate(90deg);margin:-8px 0;font-size:40px}}
.chp{{display:flex;gap:14px;flex-wrap:wrap}}.chp span{{background:#171412;color:#fff;font-weight:600;font-size:30px;padding:16px 30px;border-radius:99px}}.story .chp span{{font-size:36px}}</style>
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:640px;height:640px;right:-300px;top:-360px;background:#FBD5C5"></div>
<div class=hd>{logo('#171412')}<div class=pill>ÖKC · TSM</div></div>
<div style="height:46px"></div>
<h1>Tutarı cihaza<br><span style="color:#FF5A2D">ayrıca yazmayın.</span></h1>
<div class=sub style="color:#5a504a">Kasada Nakit ya da Kart'a basın, satır ve tutar yazar kasaya gitsin.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-evenly;gap:24px;margin-top:26px">
<div class=pf>{pnode('1','Kasada','Nakit ya da Kart\'a bas','#fff','#171412')}<div class=arrow>→</div>{pnode('2','Yazar kasa','Satır ve tutar cihaza gider','#171412','#fff')}<div class=arrow>→</div>{pnode('3','Fiş','Cihazdan çıkar','#FF5A2D','#fff','#fff','#FF5A2D')}</div>
<div><div style="font-weight:700;font-size:34px;margin-bottom:14px">TSM ile ödeme</div><div class=chp><span>Masada</span><span>Kapıda</span><span>Android yazar kasa POS</span></div></div>
<div class=gmp style="font-size:26px;color:#5a504a">GMP-3 bağlantılı yazar kasa POS'larla çalışır. Cihaz desteği marka ve modele göre değişir.</div>
<div style="font-weight:700;font-size:34px;position:relative;z-index:2">Ücretsiz demo için DM · adakolay.com</div></div></div>"""

# --- 4 Aralık: yeni konular (canlı takip: app, günlük yedek: POS) ---
D['yedek']=lambda: f"""
<style>.yk{{display:grid;grid-template-columns:1fr;gap:22px}}.yc{{display:flex;align-items:center;gap:28px;background:#221E1B;border-radius:34px;padding:22px 36px}}
.yc .n{{flex:none;width:72px;height:72px;border-radius:22px;background:#FF5A2D;display:flex;align-items:center;justify-content:center}}.yc .t{{font-weight:700;font-size:44px;letter-spacing:-.025em;color:#fff;line-height:1.12}}.yc .s{{font-size:27px;color:#b9b1aa;margin-top:4px}}
.ring{{width:300px;height:300px;border-radius:50%;border:20px solid #FF5A2D;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#221E1B;position:relative;z-index:2;align-self:center}}
.ring .a svg{{width:110px;height:110px}}.ring .b{{font-weight:700;font-size:36px;color:#fff;letter-spacing:.1em;margin-top:6px}}
.story .ring{{width:560px;height:560px;border-width:32px}}.story .ring .a svg{{width:190px;height:190px}}.story .ring .b{{font-size:56px}}.story .yc .t{{font-size:56px}}.story .yc .s{{font-size:32px}}.story .yc{{padding:40px 44px}}</style>
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:900px;height:900px;left:-460px;bottom:-460px;background:#2a2420"></div>
<div class=blob style="width:640px;height:640px;right:-300px;top:-300px;background:#6B2D1B"></div>
<div class=hd>{logo('#fff')}<div class=pill>GÜNLÜK YEDEK</div></div>
<div style="height:40px"></div>
<h1 style="font-size:88px">Yedeği siz değil,<br><span style="color:#FF5A2D">sistem alır.</span></h1>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-between;gap:30px;margin-top:34px">
<div class=ring><div class=a><svg viewBox="0 0 80 80"><path d="M16 42l16 16 32-36" stroke="#FF5A2D" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class=b>HER GÜN</div></div>
<div class=yk>
<div class=yc><div class=n><svg width="40" height="40" viewBox="0 0 80 80"><path d="M16 42l16 16 32-36" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div><div class=t>Günlük otomatik yedek</div></div></div>
<div class=yc><div class=n><svg width="40" height="40" viewBox="0 0 80 80"><rect x="10" y="16" width="60" height="38" rx="6" fill="#fff"/><rect x="28" y="60" width="24" height="6" rx="3" fill="#fff"/></svg></div><div><div class=t>Veritabanı kasa bilgisayarında</div></div></div>
<div class=yc><div class=n><svg width="40" height="40" viewBox="0 0 80 80"><g stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"><path d="M10 32a42 42 0 0 1 60 0"/><path d="M22 44a26 26 0 0 1 36 0"/><path d="M34 56a10 10 0 0 1 12 0"/></g></svg></div><div><div class=t>İnternet kesilse de satış sürer</div></div></div>
</div>
<div style="text-align:center;font-weight:600;font-size:32px;position:relative;z-index:2">Ücretsiz demo için DM · adakolay.com</div>
</div></div>"""

# KURAL: Uygulamada şu an yalnızca Bülten, Tarifeler, İlanlar, Topluluk, Yerel Hizmetler AÇIK. Sipariş modülleri (yemek-market, su-tüp, ortak sepet, canlı takip) HENÜZ AÇIK DEĞİL: anlatma.
D['adalar']=lambda: f"""
<style>.rule{{width:84px;height:6px;background:#FF5A2D;margin:36px 0 24px;position:relative;z-index:2}}.story .rule{{margin-top:70px}}
.ig{{display:grid;grid-template-columns:1fr 1fr;gap:18px;position:relative;z-index:2}}
.ic{{background:#fff;border:2px solid #E6DDD5;border-radius:26px;padding:30px 34px;display:flex;align-items:center;gap:22px}}
.ic i{{flex:none;width:14px;height:44px;background:#FF5A2D;border-radius:4px}}.ic b{{font-weight:600;font-size:42px;letter-spacing:-.02em}}
.story .ic{{padding:44px 36px}}.story .ic b{{font-size:48px}}
.mr{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;position:relative;z-index:2;border-top:2px solid #E6DDD5;padding-top:30px}}
.mr div{{display:flex;flex-direction:column;align-items:center;gap:12px;font-weight:600;font-size:24px;text-align:center;line-height:1.2}}
.mr svg{{background:#171412;border-radius:18px;padding:12px}}.story .mr div{{font-size:27px}}.story .mr svg{{width:96px;height:96px}}
.dl2{{display:flex;align-items:center;justify-content:space-between;gap:24px;background:#171412;border-radius:30px;padding:26px 36px;position:relative;z-index:2;color:#fff}}
.dl2 .x{{font-weight:700;font-size:38px;letter-spacing:-.03em}}.dl2 .y{{font-size:23px;color:#c9c2bc;margin-top:4px}}.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:68px}}.bdg span{{background:#fff;color:#171412;font-weight:700;font-size:24px;padding:14px 22px;border-radius:14px}}
.story .dl2{{flex-direction:column;align-items:flex-start;padding:44px}}.story .dl2 .x{{font-size:56px}}.story .dl2 .y{{font-size:30px}}.story .bdg img{{height:100px}}</style>
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:760px;height:760px;right:-380px;top:-380px;background:#FBD5C5"></div>
<div class=hd><div class=logo style="font-size:62px">ada<b>'kolay</b></div><div class=pill style="background:#171412">ADALAR UYGULAMASI</div></div>
<div class=rule></div>
<h1 style="font-size:96px;position:relative;z-index:2">Adanı seç,<br><span style="color:#FF5A2D">ilk sen öğren.</span></h1>
<div class=sub style="margin-top:20px;font-size:31px;position:relative;z-index:2">Bülten; duyuruları, kesintileri ve anketleri yalnızca seçtiğin adadan getirir.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-between;gap:26px;margin-top:34px">
<div class=ig><div class=ic><i></i><b>Kınalıada</b></div><div class=ic><i></i><b>Burgazada</b></div><div class=ic><i></i><b>Heybeliada</b></div><div class=ic><i></i><b>Büyükada</b></div></div>
<div class=mr><div><svg width="76" height="76" viewBox="0 0 80 80">{IC2['mega']}</svg>Bülten</div><div><svg width="76" height="76" viewBox="0 0 80 80">{IC2['chat']}</svg>Topluluk</div><div><svg width="76" height="76" viewBox="0 0 80 80">{IC2['ferry']}</svg>Tarifeler</div><div><svg width="76" height="76" viewBox="0 0 80 80">{IC2['tag']}</svg>İlanlar</div><div><svg width="76" height="76" viewBox="0 0 80 80">{IC2['cross']}</svg>Yerel hizmetler</div></div>
<div class=dl2><div><div class=x>Linke tıkla, indir.</div><div class=y>Google Play ve App Store</div></div>{badge_row()}</div>
</div></div>"""

# --- 4 Aralık (3. çalışma): POS bölünmüş ödeme (post: krem 2x2 kartlar; story: koyu dikey akış) ---
PAYIC={
'nakit':'<circle cx="40" cy="40" r="26" fill="#fff"/><text x="40" y="51" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="32" fill="#FF5A2D">₺</text>',
'kart':'<rect x="10" y="20" width="60" height="42" rx="8" fill="#fff"/><rect x="10" y="30" width="60" height="9" fill="#FF5A2D"/><rect x="18" y="48" width="20" height="6" rx="3" fill="#cfc8c2"/>',
'yemek':'<rect x="10" y="20" width="60" height="42" rx="8" fill="#fff"/><path d="M26 28v24M22 28v8a4 4 0 0 0 8 0v-8M50 28c-5 3-6 12-4 16h4z" stroke="#FF5A2D" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
'doviz':'<circle cx="40" cy="40" r="26" fill="#fff"/><text x="40" y="52" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#171412">$</text>'}
PAYS=[('nakit','Nakit'),('kart','Kart'),('yemek','Yemek kartı'),('doviz','Döviz')]
def paytile(ic,t,bg,fg): return f'<div style="background:{bg};color:{fg};border-radius:40px;padding:40px 36px;display:flex;flex-direction:column;gap:26px;box-shadow:0 10px 0 rgba(23,20,18,.10)"><svg width="120" height="120" viewBox="0 0 80 80"><rect width="80" height="80" rx="24" fill="#FF5A2D"/>{PAYIC[ic]}</svg><div style="font-weight:700;font-size:50px;letter-spacing:-.03em">{t}</div></div>'
def payrow(ic,t): return f'<div style="display:flex;align-items:center;gap:34px;background:#2a2420;border-radius:44px;padding:34px 44px"><svg width="120" height="120" viewBox="0 0 80 80"><rect width="80" height="80" rx="24" fill="#FF5A2D"/>{PAYIC[ic]}</svg><div style="font-weight:700;font-size:62px;letter-spacing:-.03em;flex:1">{t}</div><div style="font-size:60px;color:#FF5A2D">✓</div></div>'
D['odeme_p']=lambda: f"""
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:820px;height:820px;right:-330px;top:-330px;background:#FBD5C5"></div>
<div class=hd>{logo('#171412')}<div class=pill>BÖLÜNMÜŞ ÖDEME</div></div>
<div style="height:50px"></div>
<h1>Tek adisyon,<br>dört ödeme<br>yöntemi.</h1>
<div class=sub style="color:#5a504a">Hesabı istediğiniz gibi bölün.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:flex-end;gap:26px;margin-top:34px">
<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px">{paytile('nakit','Nakit','#fff','#171412')}{paytile('kart','Kart','#fff','#171412')}{paytile('yemek','Yemek kartı','#fff','#171412')}{paytile('doviz','Döviz','#171412','#fff')}</div>
<div style="display:flex;gap:16px;flex-wrap:wrap"><span class=chip style="background:#171412;color:#fff;font-size:30px">Ücretsiz demo için DM</span><span class=chip style="background:#fff;color:#171412;font-size:30px">adakolay.com</span></div></div></div>"""
D['odeme_s']=lambda: f"""
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:1000px;height:1000px;left:-460px;bottom:-420px;background:#6B2D1B"></div>
<div class=hd>{logo('#fff')}<div class=pill>RESTORAN</div></div>
<div style="height:70px"></div>
<h1>Hesap<br><span style="color:#FF5A2D">istediğin gibi</span><br>bölünür.</h1>
<div class=sub style="color:#c9c2bc;font-size:42px">Tek adisyonda ödeme yöntemleri:</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:center;gap:26px">{''.join(payrow(a,b) for a,b in PAYS)}
<div style="display:flex;gap:16px;flex-wrap:wrap;margin-top:14px"><span class=chip style="background:#FF5A2D;color:#fff">Ücretsiz demo için DM</span><span class=chip style="background:#fff;color:#171412">adakolay.com</span></div></div></div>"""

# --- 5 modül afişi (kurumsal): post = beyaz satırlı liste (krem), story = renkli kart yığını (koyu) ---
M5=[('mega','Bülten','Duyuru, kesinti, anket','#171412','#2A2420','#fff','#c9c2bc'),
    ('chat','Topluluk','Soru sor, foto ve video paylaş','#FF5A2D','#F8F5F2','#171412','#5a504a'),
    ('ferry','Tarifeler','İskeleni seç, seferleri gör','#0E3B47','#0E3B47','#fff','#CFE3E6'),
    ('tag','İlanlar','Adada al, adada sat','#C98A4B','#F3E5D8','#171412','#5a504a'),
    ('cross','Yerel hizmetler','Eczane, veteriner, berber, usta','#0E6F7C','#E3F3F4','#0E3B47','#41666d')]
M5S=[(a,b,c,('#FF5A2D' if i!=1 else '#171412'),d,e,f) for i,(a,b,c,_,d,e,f) in enumerate(M5)]
IC2['food']='<g stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M24 12v18a6 6 0 0 0 12 0V12M30 12v56"/><path d="M54 68V12c-8 4-12 16-10 28h10"/></g>'
SOON=[('cart','Market'),('food','Yemek')]
PILL='<span style="position:absolute;right:34px;top:50%;transform:translateY(-50%);background:{b};color:{f};font-weight:700;font-size:24px;letter-spacing:.06em;padding:10px 22px;border-radius:99px">YAKINDA</span>'
# (ikon, ad, açıklama, ikon rengi, kart bg, yazı, soluk, pill bg, pill fg)
M7=[('cart','Market','Adandaki marketten online sipariş','#171412','#FF5A2D','#fff','#FFE3DA','#171412','#fff'),
    ('food','Yemek','Adadaki restorandan online sipariş','#FF5A2D','#FBD5C5','#171412','#5a504a','#FF5A2D','#fff')]
def m7row(ic,t,d,col,bg,fg,soft,pb,pf,pill=''):
    return f'<div style="position:relative;display:flex;align-items:center;gap:26px;background:{bg};color:{fg};border-radius:30px;padding:0 30px 0 22px;flex:1;box-shadow:0 8px 0 rgba(23,20,18,.10)"><svg width="72" height="72" viewBox="0 0 80 80" style="flex:none"><rect width="80" height="80" rx="22" fill="{col}"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div><div style="font-weight:700;font-size:40px;letter-spacing:-.03em;line-height:1.1">{t}</div><div style="font-size:24px;color:{soft};margin-top:2px">{d}</div></div>{pill}</div>'
def soonpill(dark): return f'<span style="background:#FF5A2D;color:#fff;font-weight:700;font-size:24px;letter-spacing:.06em;padding:10px 22px;border-radius:99px">YAKINDA</span>'
def soonrow(ic,t): return f'<div style="display:flex;align-items:center;gap:24px;background:transparent;border:3px dashed #d9bfb2;border-radius:30px;padding:0 30px 0 24px;height:84px;flex:none"><svg width="56" height="56" viewBox="0 0 80 80" style="flex:none"><rect width="80" height="80" rx="24" fill="#8a7f78"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div style="flex:1;font-weight:700;font-size:38px;letter-spacing:-.03em;color:#171412">{t}</div>{soonpill(0)}</div>'
def soonrow_s(ic,t): return f'<div style="display:flex;align-items:center;gap:28px;border:3px dashed #5a4a42;border-radius:40px;padding:0 40px;height:100px;flex:none"><svg width="64" height="64" viewBox="0 0 80 80" style="flex:none"><rect width="80" height="80" rx="24" fill="#FF5A2D"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div style="flex:1;font-weight:700;font-size:48px;letter-spacing:-.03em">{t}</div>{soonpill(1)}</div>'
def m5row(ic,t,d,col):
    return f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:34px;padding:0 36px 0 24px;flex:1;box-shadow:0 8px 0 rgba(23,20,18,.07)"><svg width="88" height="88" viewBox="0 0 80 80" style="flex:none"><rect width="80" height="80" rx="24" fill="{col}"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div style="flex:1"><div style="font-weight:700;font-size:44px;letter-spacing:-.03em;line-height:1.1">{t}</div><div style="font-size:28px;color:#5a504a;margin-top:4px">{d}</div></div><div style="font-size:46px;color:#FF5A2D">→</div></div>'
def m5card(ic,t,d,col,bg,fg,soft,pill=''):
    return f'<div style="display:flex;align-items:center;gap:36px;background:{bg};color:{fg};border-radius:46px;padding:0 40px;position:relative;flex:none;height:112px;box-shadow:0 10px 0 rgba(0,0,0,.28)"><svg width="84" height="84" viewBox="0 0 80 80" style="flex:none"><rect width="80" height="80" rx="24" fill="{col}"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div><div style="font-weight:700;font-size:48px;letter-spacing:-.03em;line-height:1.1">{t}</div><div style="font-size:27px;color:{soft};margin-top:4px">{d}</div></div>{pill}</div>'
D['bes_p']=lambda: f"""
<style>.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:70px;width:auto}}.story .bdg{{gap:22px}}.story .bdg img{{height:100px}}</style>
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:800px;height:800px;right:-340px;top:-360px;background:#FBD5C5"></div>
<div class=hd>{logo('#171412')}<div class=pill>ADALAR UYGULAMASI</div></div>
<div style="height:40px"></div>
<h1 style="font-size:74px">Adaya dair her şey<br><span style="color:#FF5A2D">tek uygulamada.</span></h1>
<div class=vis style="display:flex;flex-direction:column;gap:16px;margin-top:34px">
{''.join(m5row(a,b,c,d) for a,b,c,d,*_ in M5)}{''.join(m7row(*m,PILL.format(b=m[7],f=m[8])) for m in M7)}
<div style="display:flex;align-items:center;justify-content:space-between;background:#171412;color:#fff;border-radius:34px;padding:0 36px;height:128px;flex:none;margin-top:6px"><div><div style="font-weight:700;font-size:38px;letter-spacing:-.03em">Linke tıkla, indir.</div><div style="font-size:24px;color:#c9c2bc">Dört ada, tek uygulama</div></div>{badge_row()}</div>
</div></div>"""
D['bes_s']=lambda: f"""
<style>.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:70px;width:auto}}.story .bdg{{gap:22px}}.story .bdg img{{height:100px}}</style>
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:760px;height:760px;right:-470px;top:-470px;background:#FF5A2D"></div>
<div class=blob style="width:900px;height:900px;left:-450px;bottom:-450px;background:#2a2420"></div>
<div class=hd>{logo('#fff')}<div class=pill style="background:#fff;color:#171412">ADALAR UYGULAMASI</div></div>
<div style="height:10px"></div>
<h1 style="font-size:92px">Adaya dair her şey <span style="color:#FF5A2D">tek uygulamada.</span></h1>
<div class=vis style="display:flex;flex-direction:column;gap:16px;margin-top:34px;justify-content:flex-start">
{''.join(m5card(*m) for m in M5S)}{''.join(m5card(m[0],m[1],m[2],m[3],m[4],m[5],m[6],PILL.format(b=m[7],f=m[8])) for m in M7)}
<div style="flex:none;display:flex;flex-direction:column;gap:18px;margin-top:14px"><div style="font-weight:700;font-size:50px;letter-spacing:-.03em">Linke tıkla, indir.</div>{badge_row()}</div>
</div></div>"""


def row2(ic,t,col): return f'<div class=r2><svg width="72" height="72" viewBox="0 0 80 80"><rect width="80" height="80" rx="24" fill="{col}"/>{ICON[ic]}</svg><div class=r2t>{t}</div><div style="font-size:44px;color:#FF5A2D">→</div></div>'
D['yerel2']=lambda: f"""
<style>.r2{{display:flex;align-items:center;gap:26px;background:#fff;border-radius:30px;padding:18px 30px;box-shadow:0 7px 0 rgba(23,20,18,.07)}}.r2t{{font-weight:600;font-size:42px;letter-spacing:-.02em;flex:1}}
.story .r2{{padding:30px 36px}}.story .r2 svg{{width:96px;height:96px}}.story .r2t{{font-size:50px}}
.dl3{{display:flex;align-items:center;justify-content:space-between;gap:24px;background:#171412;border-radius:30px;padding:24px 34px;position:relative;z-index:2;color:#fff;flex:none}}
.dl3 .x{{font-weight:700;font-size:38px;letter-spacing:-.03em}}.dl3 .y{{font-size:23px;color:#c9c2bc;margin-top:4px}}.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:66px}}.bdg span{{background:#fff;color:#171412;font-weight:700;font-size:24px;padding:14px 22px;border-radius:14px}}
.story .dl3{{flex-direction:column;align-items:flex-start;padding:44px}}.story .dl3 .x{{font-size:56px}}.story .dl3 .y{{font-size:30px}}.story .bdg img{{height:100px}}</style>
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:760px;height:760px;right:-380px;top:-380px;background:#FBD5C5"></div>
<div class=hd><div class=logo style="font-size:62px">ada<b>'kolay</b></div><div class=pill>YEREL HİZMETLER</div></div>
<div style="height:44px"></div>
<h1 style="font-size:88px;position:relative;z-index:2">Eczaneden ustaya,<br><span style="color:#FF5A2D">ada bir arada.</span></h1>
<div class=sub style="margin-top:18px;font-size:30px">Çalışma saatleri aynı yerde.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-between;gap:16px;margin-top:30px">
<div style="display:flex;flex-direction:column;gap:16px">{row2('x','Nöbetçi eczane','#FF5A2D')}{row2('paw','Veteriner','#0F6B78')}{row2('cut','Berber','#171412')}{row2('wr','Usta','#FF5A2D')}</div>
<div class=dl3><div><div class=x>Linke tıkla, indir.</div><div class=y>Google Play ve App Store</div></div>{badge_row()}</div></div></div>"""
# --- 5 Aralık: Topluluk (post: koyu, sohbet balonları; story: dikey akış) ---
def bub(t,side,bg,fg): 
    al='flex-start' if side=='l' else 'flex-end'
    return f'<div style="align-self:{al};background:{bg};color:{fg};font-weight:600;font-size:40px;letter-spacing:-.02em;padding:28px 40px;border-radius:44px {"44px 44px 10px" if side=="l" else "10px 44px 44px"};max-width:800px;box-shadow:0 8px 0 rgba(0,0,0,.25)">{t}</div>'
D['topluluk']=lambda: f"""
<style>.story .bb{{gap:34px!important}}.story .bb div{{font-size:44px!important;padding:30px 40px!important}}
.dl4{{display:flex;align-items:center;justify-content:space-between;gap:24px;background:#F8F5F2;border-radius:30px;padding:24px 34px;color:#171412;flex:none;position:relative;z-index:2}}
.dl4 .x{{font-weight:700;font-size:38px;letter-spacing:-.03em}}.dl4 .y{{font-size:23px;color:#5a504a;margin-top:4px}}.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:66px}}.bdg span{{background:#171412;color:#fff;font-weight:700;font-size:24px;padding:14px 22px;border-radius:14px}}
.story .dl4{{flex-direction:column;align-items:flex-start;padding:34px 40px;gap:16px}}.story .dl4 .x{{font-size:50px}}.story .dl4 .y{{font-size:28px;margin-top:0}}.story .bdg img{{height:100px}}</style>
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:900px;height:900px;left:-420px;top:-420px;background:#2a2420"></div>
<div class=blob style="width:700px;height:700px;right:-320px;bottom:-300px;background:#FF5A2D;opacity:.9"></div>
<div class=hd>{logo('#fff')}<div class=pill>TOPLULUK</div></div>
<div style="height:44px"></div>
<h1 style="font-size:96px">Komşuna sormak<br><span style="color:#FF5A2D">bir dokunuş.</span></h1>
<div class=sub style="color:#d9d2cb;margin-top:18px;font-size:30px">Adanın sesi, bir akışta.</div>
<div class="vis bb" style="display:flex;flex-direction:column;justify-content:space-between;gap:16px;margin-top:30px">
<div class=bb style="display:flex;flex-direction:column;gap:20px">{bub('Soru sor','l','#2a2420','#fff')}{bub('Fotoğraf paylaş','r','#FF5A2D','#fff')}{bub('Video paylaş','l','#2a2420','#fff')}{bub('Komşularınla aynı akışta','r','#F8F5F2','#171412')}</div>
<div class=dl4><div><div class=x>Linke tıkla, indir.</div><div class=y>Google Play ve App Store</div></div>{badge_row()}</div></div></div>"""

# --- 6 Aralık: POS "hangi işletmeye ne sağlar" (post+story: üç yatay bant) ---
def band(t,items,bg,fg,ac):
    li=''.join(f'<div style="display:flex;align-items:center;gap:16px;font-weight:600;font-size:36px;letter-spacing:-.02em"><span style="width:14px;height:14px;border-radius:50%;background:{ac};flex:none"></span>{x}</div>' for x in items)
    return f'<div class=bnd style="background:{bg};color:{fg}"><div class=bt>{t}</div><div class=bl>{li}</div></div>'
D['isletme']=lambda: f"""
<style>.bnd{{flex:1;border-radius:36px;padding:4px 44px;min-height:0;display:flex;align-items:center;gap:30px;box-shadow:0 10px 0 rgba(23,20,18,.10)}}.bt{{font-weight:700;font-size:58px;letter-spacing:-.04em;width:310px;flex:none}}.bl{{display:flex;flex-direction:column;gap:10px}}
.story .bnd{{flex-direction:column;align-items:flex-start;justify-content:center;gap:8px;padding:22px 54px}}.story .bt{{width:auto;font-size:60px}}.story .bl{{gap:8px}}.story .bl>div{{font-size:42px!important}}.story h1{{font-size:84px!important}}</style>
<div class=c style="background:#F8F5F2;color:#171412">
<div class=hd>{logo('#171412')}<div class=pill>İŞLETME YAZILIMI</div></div>
<div style="height:34px"></div>
<h1 style="font-size:84px">Restoran, kafe, market.<br><span style="color:#FF5A2D">Tek yazılım.</span></h1>
<div class=vis style="display:flex;flex-direction:column;gap:20px;margin-top:28px">
{band('Restoran',['Masa ve adisyon','Garson telefondan','Mutfak yazıcısı ve ekranı'],'#171412','#fff','#FF5A2D')}
{band('Kafe',['QR menü','Garson çağırma','Bölünmüş ödeme'],'#FF5A2D','#fff','#171412')}
{band('Market',['Barkodlu satış','Stok takibi','ÖKC / TSM entegrasyonu'],'#fff','#171412','#FF5A2D')}
</div>
<div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:26px;position:relative;z-index:2"><span class=chip style="background:#171412;color:#fff;font-size:28px">Windows 10 ve 11</span><span class=chip style="background:#171412;color:#fff;font-size:28px">Türkçe destek</span><span class=chip style="background:#FBD5C5;font-size:28px">Ücretsiz demo için DM · adakolay.com</span></div></div>"""

# --- 6 Aralık: iOS 27 güncelleme duyurusu (yalnızca story; elle paylaşılır, kuyruğa eklenmez) ---
def _apstore():
    p=os.path.join(BADGE_DIR,'app-store.svg'); return 'data:image/svg+xml;base64,'+base64.b64encode(open(p,'rb').read()).decode()
D['ios27_s']=lambda: f"""
<style>.rg{{position:absolute;border-radius:50%;border:3px solid rgba(255,255,255,.16)}}
.sr{{display:flex;align-items:center;gap:30px;padding:26px 0}}.sr+.sr{{border-top:3px solid #FBD5C5}}
.sr .n{{width:76px;height:76px;border-radius:50%;background:#171412;color:#fff;font-weight:700;font-size:42px;display:flex;align-items:center;justify-content:center;flex:none}}
.sr .t{{font-weight:600;font-size:38px;letter-spacing:-.02em;line-height:1.2;color:#171412}}.sr .t b{{color:#FF5A2D;font-weight:700}}</style>
<div class=c style="background:linear-gradient(160deg,#FF6A3D 0%,#FF5A2D 45%,#E84A1F 100%);color:#fff">
<div class=rg style="width:1100px;height:1100px;left:-10px;top:60px"></div><div class=rg style="width:820px;height:820px;left:130px;top:200px"></div><div class=rg style="width:540px;height:540px;left:270px;top:340px"></div>
<div class=hd><div class="logo" style="color:#fff">ada<b style="color:#171412">'kolay</b></div><div class=pill style="background:#171412">GÜNCELLEME</div></div>
<div style="position:relative;z-index:2;display:flex;justify-content:center;margin-top:70px">
 <div style="position:relative;width:330px;height:330px">
  <div style="width:330px;height:330px;border-radius:92px;background:#fff;box-shadow:0 18px 0 rgba(23,20,18,.22);display:flex;align-items:center;justify-content:center"><span style="font-weight:700;font-size:56px;letter-spacing:-.045em;color:#171412">ada<b style="color:#FF5A2D">'kolay</b></span></div>
  <div style="position:absolute;right:-48px;bottom:-40px;width:150px;height:150px;border-radius:50%;background:#171412;border:9px solid #FF5A2D;display:flex;align-items:center;justify-content:center"><svg width="84" height="84" viewBox="0 0 80 80"><g stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M40 62V18M22 36l18-18 18 18"/></g></svg></div>
 </div></div>
<h1 style="font-size:116px;text-align:center;margin-top:78px;line-height:1.04">iOS 27 için<br><span>güncelledik.</span></h1>
<div class=sub style="color:#FFE3DA;font-size:40px;text-align:center;margin:26px auto 0;max-width:860px">Uygulamanın iOS 27'de düzgün çalışması için yeni sürümü yayınladık.</div>
<div style="position:relative;z-index:2;background:#FFF8F2;border-radius:48px;padding:14px 44px;margin-top:48px;box-shadow:0 12px 0 rgba(23,20,18,.18)">
 <div class=sr><div class=n>1</div><div class=t>App Store'u aç</div></div>
 <div class=sr><div class=n>2</div><div class=t>ada'kolay'ı bul, <b>Güncelle</b>'ye dokun</div></div>
</div>
<div style="position:relative;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:20px;margin-top:34px"><div style="font-weight:700;font-size:54px;letter-spacing:-.03em;line-height:1.12;color:#fff">Linke tıkla,<br><span style="color:#171412">güncelle.</span></div><img src="{_apstore()}" style="height:104px"></div>
</div>"""

# --- 6 Aralık: BÜLTEN carousel (ne görürsün / nasıl paylaşırsın) — yalnızca gönderi (nk* = post) ---
def _chip(t,bg='#fff',fg='#171412'): return f'<span style="background:{bg};color:{fg};font-weight:700;font-size:38px;padding:20px 38px;border-radius:99px;box-shadow:0 8px 0 rgba(23,20,18,.16)">{t}</span>'
D['nkb1']=lambda: f"""{NK_CSS}<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:620px;height:620px;right:-300px;top:-330px;background:#FF5A2D"></div><div class=blob style="width:700px;height:700px;left:-330px;bottom:-330px;background:#2a2420"></div>
<div class=hd>{logo('#fff')}<div class=pill style="background:#fff;color:#171412">BÜLTEN</div></div>
<div style="height:70px"></div>
<h1 style="font-size:100px">Bülten'de<br>ne görürsün?<br><span style="color:#FF5A2D">Nasıl paylaşırsın?</span></h1>
<div class=sub style="color:#d9d2cb">Adanın duyuruları, kesintileri ve anketleri tek yerde.</div>
<div class="vis mid1" style="display:flex;flex-direction:column;justify-content:flex-end;gap:26px"><div style="display:flex;gap:16px;flex-wrap:wrap;position:relative;z-index:2">{_chip('Duyuru','#FF5A2D','#fff')}{_chip('Kesinti')}{_chip('Anket')}</div>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2">{nkdots(0)}<div class=swipe>Kaydır <span style="color:#FF5A2D">→</span></div></div></div></div>"""
D['nkb2']=lambda: nk_slide(1,'bulten','mega','Bülten','Bültende ne görürsün?',[('Duyurular','Adanla ilgili duyurular'),('Kesintiler','Adandaki kesinti haberleri'),('Anketler','Adana dair anketler')])
D['nkb3']=lambda: f"""{NK_CSS}<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:700px;height:700px;right:-320px;top:-340px;background:#FBD5C5"></div>
<div class=hd>{logo('#171412')}<div class=pill style="background:#171412;color:#fff">BÜLTEN</div></div>
<div style="height:50px"></div>
<h1 style="font-size:104px;color:#171412">Adanı seç,<br><span style="color:#FF5A2D">ilk sen öğren.</span></h1>
<div class=sub style="color:#5a504a">Bülten yalnızca seçtiğin adadan getirir.</div>
<div class=vis style="display:flex;flex-direction:column;justify-content:center;gap:22px">{''.join(f'<div class=c3 style="background:#fff;border:3px solid #FBD5C5;border-radius:36px;padding:30px 40px;display:flex;align-items:center;gap:30px;box-shadow:0 8px 0 rgba(23,20,18,.08);position:relative;z-index:2"><div style="width:18px;height:62px;background:#FF5A2D;border-radius:6px"></div><div style="font-weight:700;font-size:56px;letter-spacing:-.03em">{n}</div></div>' for n in ['Kınalıada','Burgazada','Heybeliada','Büyükada'])}</div>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;margin-top:26px">{nkdots(2)}<div class=swipe>Kaydır <span style="color:#FF5A2D">→</span></div></div></div>"""
D['nkb4']=lambda: f"""{NK_CSS}<div class=c style="background:#FF5A2D;color:#fff">
<div class=blob style="width:900px;height:900px;left:-420px;bottom:-460px;background:#E84A1F"></div><div class=blob style="width:700px;height:700px;right:-300px;top:-300px;background:#FF7A52"></div>
<div class=hd>{logo('#fff').replace("<b>","<b style='color:#171412'>")}<div class=pill style="background:#171412">PAYLAŞIM</div></div>
<div style="height:70px"></div>
<h1 style="font-size:98px">Adaya<br>duyuracağın<br><span style="color:#171412">bir şey mi var?</span></h1>
<div class=sub style="color:#fff;font-size:42px;max-width:900px">Bülten'de paylaşabilirsin. Bize yaz.</div>
<div class="vis mid1" style="display:flex;flex-direction:column;justify-content:flex-end;gap:26px"><div style="display:flex;gap:16px;flex-wrap:wrap;position:relative;z-index:2">{_chip('Duyuru','#171412','#fff')}{_chip('Kesinti bilgisi')}{_chip('Anket')}</div>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative;z-index:2;color:#fff">{nkdots(3)}<div class=swipe>Kaydır <span style="color:#171412">→</span></div></div></div></div>"""
D['nkb5']=lambda: nk_slide(4,'ilan','mega','Paylaşım',"Bülten'de 3 adımda.",[('Bize yaz','Instagram DM ya da info@adakolay.com'),('Ne duyuracağını ilet','Duyuru, kesinti ya da anket; hangi ada?'),('Adalıya ulaş',"Paylaşımın Bülten'de görünür")])
D['nkb6']=lambda: f"""{NK_CSS}<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:800px;height:800px;right:-380px;top:-380px;background:#FF5A2D"></div><div class=blob style="width:760px;height:760px;left:-360px;bottom:-380px;background:#2a2420"></div>
<div class=hd>{logo('#fff')}<div class=pill style="background:#fff;color:#171412">BİZE YAZ</div></div>
<div style="height:80px"></div>
<h1 style="font-size:104px">Duyurun<br>adalıya<br><span style="color:#FF5A2D">ulaşsın.</span></h1>
<div class=sub style="color:#d9d2cb">Bülten'de paylaşmak için bize yaz:</div>
<div style="display:flex;gap:16px;flex-wrap:wrap;margin-top:28px;position:relative;z-index:2">{_chip('Instagram DM','#FF5A2D','#fff')}{_chip('info@adakolay.com')}</div>
<style>.nk6 .bdg span{{background:#171412!important;color:#fff!important}}</style><div class="vis nk6" style="display:flex;flex-direction:column;justify-content:flex-end;gap:26px"><div style="background:#fff;color:#171412;border-radius:38px;padding:36px 40px;display:flex;flex-direction:column;gap:22px;position:relative;z-index:2"><div style="font-weight:700;font-size:54px;letter-spacing:-.03em">Linke tıkla, indir.</div>{badge_row().replace('class=bdg','class=bdg style="gap:18px"')}<div style="font-size:28px;color:#5a504a">Google Play ve App Store'da "adakolay"</div></div>
<div style="display:flex;justify-content:flex-end">{nkdots(5)}</div></div></div>"""

# Bülten carousel'inin STORY sürümleri (1080x1920; sırayla dokunarak geçilir, "Kaydır"/nokta yok)
import re as _re
def _story(f):
    def g():
        h=f()
        h=_re.sub(r'<div class=nkd>.*?</div>','',h,flags=_re.S); h=_re.sub(r'<div class=swipe>.*?</div>','',h,flags=_re.S)
        return '<style>.story .stept{font-size:60px}.story .steps2{font-size:38px;margin-top:10px}.story .stepn{width:116px;height:116px;font-size:70px}.story .stepc{padding:44px 48px;gap:40px}.story .flow{gap:40px}.story .flow .stepc:not(:last-child)::after{left:104px;height:40px}.story .sub{font-size:42px!important}.story .mid1{justify-content:center!important;gap:40px!important}.story .c3{padding:50px 54px!important}.story .c3>div:last-child{font-size:70px!important}.story .c3>div:first-child{height:80px!important}.story .chip,.story .vis span{font-size:44px!important}</style>'+h
    return g
for _i in range(1,7): D[f'nkb{_i}_s']=_story(D[f'nkb{_i}'])

# --- 7 Aralık: SU & TÜP (post/story: koyu deniz, damacana + tüp kartları, 2 adım) ---
_DAM='<svg viewBox="0 0 160 240" width="100%" style="max-height:100%"><rect x="58" y="6" width="44" height="30" rx="8" fill="#F8F5F2"/><path d="M50 40h60c18 14 30 36 30 70v100a22 22 0 0 1-22 22H42a22 22 0 0 1-22-22V110c0-34 12-56 30-70z" fill="#5CC4D4"/><path d="M34 120h92v50H34z" fill="#0E3B47" opacity=".25"/><path d="M60 150q10 -16 20 0t20 0" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/></svg>'
_TUP='<svg viewBox="0 0 160 240" width="100%" style="max-height:100%"><rect x="56" y="4" width="48" height="22" rx="8" fill="#F8F5F2"/><rect x="72" y="22" width="16" height="22" fill="#F8F5F2"/><path d="M40 46h80a22 22 0 0 1 22 22v140a22 22 0 0 1-22 22H40a22 22 0 0 1-22-22V68a22 22 0 0 1 22-22z" fill="#FF5A2D"/><rect x="18" y="104" width="124" height="14" fill="#171412" opacity=".35"/><rect x="18" y="170" width="124" height="14" fill="#171412" opacity=".35"/></svg>'
def _sutile(svg,t,s2,bg,fg): return f'<div class=sut style="background:{bg};color:{fg}"><div class=sui>{svg}</div><div class=sut1>{t}</div><div class=sut2>{s2}</div></div>'
def _sustep(n,t): return f'<div class=sus><div class=sun>{n}</div><div class=sust>{t}</div></div>'
D['sutup']=lambda: f"""
<style>.sut{{flex:1;border-radius:44px;padding:34px 30px 30px;display:flex;flex-direction:column;align-items:center;gap:14px;box-shadow:0 10px 0 rgba(0,0,0,.22);position:relative;z-index:2;min-height:0}}
.sui{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;width:62%}}.sut1{{font-weight:700;font-size:54px;letter-spacing:-.03em}}.sut2{{font-size:28px;opacity:.8}}
.sus{{display:flex;align-items:center;gap:26px;background:rgba(255,255,255,.10);border-radius:30px;padding:22px 32px;position:relative;z-index:2}}.sun{{min-width:64px;height:64px;border-radius:50%;background:#FF5A2D;color:#fff;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center}}.sust{{font-weight:600;font-size:42px;letter-spacing:-.02em}}
.story .sus{{padding:34px 40px}}.story .sust{{font-size:50px}}.story .sut1{{font-size:62px}}.story .sut2{{font-size:32px}}
.dlw{{display:flex;align-items:center;justify-content:space-between;gap:22px;position:relative;z-index:2;flex:none}}.dlw .x{{font-weight:700;font-size:46px;letter-spacing:-.03em;line-height:1.1}}.story .dlw{{flex-direction:column;align-items:flex-start;gap:26px}}.story .dlw .x{{font-size:64px}}.story .bdg img{{height:104px}}.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:72px}}
.story .vis{{justify-content:flex-start!important}}.su-row{{height:410px!important;flex:none!important}}.story .su-row{{height:560px!important;flex-direction:column!important}}.story .sut{{flex-direction:row!important;justify-content:flex-start!important;gap:40px!important;padding:30px 50px!important}}.story .sui{{width:200px!important;flex:none!important;height:100%!important}}.story .sut1{{font-size:78px!important}}.sut2:empty{{display:none}}</style>
<div class=c style="background:#0E3B47;color:#fff">
<div class=blob style="width:900px;height:900px;left:-420px;top:-420px;background:#0F6B78"></div>
<div class=hd>{logo('#fff')}<div class=pill>SU &amp; TÜP</div></div>
<div style="height:46px"></div>
<h1 style="font-size:96px">Su da tüp de<br><span style="color:#FF5A2D">birkaç dokunuşta.</span></h1>
<div class=vis style="display:flex;flex-direction:column;gap:22px;margin-top:34px">
<div class=su-row style="display:flex;gap:22px;flex:1;min-height:0">{_sutile(_DAM,'Damacana','','#14505e','#fff')}{_sutile(_TUP,'Tüp','','#F8F5F2','#171412')}</div>
{_sustep(1,'Damacana ya da tüpü seç')}{_sustep(2,'Teslim saatini sen seç')}
<div class=dlw><div class=x>Linke tıkla,<br><span style="color:#FF5A2D">indir.</span></div>{badge_row()}</div>
</div></div>"""

# --- 8 Aralık: ORTAK SEPET (app; kum zemin, avatarlar -> tek sepet) ve QR MENÜ PANELİ (POS; ink zemin, panel -> QR) ---
def _av(c,t,x): return f'<div style="width:150px;height:150px;border-radius:50%;background:{c};color:#fff;font-weight:700;font-size:64px;display:flex;align-items:center;justify-content:center;margin-left:{x}px;border:8px solid #F3E5D8;position:relative;z-index:2">{t}</div>'
_CART='<svg viewBox="0 0 80 80" width="150" height="150"><path d="M8 14h12l8 36h32l8-26H24" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="34" cy="62" r="6" fill="#fff"/><circle cx="56" cy="62" r="6" fill="#fff"/></svg>'
def _ostep(n,t): return f'<div style="display:flex;align-items:center;gap:26px;background:#fff;border-radius:32px;padding:24px 34px;box-shadow:0 8px 0 rgba(23,20,18,.08);position:relative;z-index:2"><div style="min-width:64px;height:64px;border-radius:50%;background:#FF5A2D;color:#fff;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center">{n}</div><div class=ost>{t}</div></div>'
D['ortaksepet']=lambda: f"""
<style>.ost{{font-weight:600;font-size:42px;letter-spacing:-.02em;line-height:1.2}}.story .ost{{font-size:50px}}.story .ortr{{flex-direction:column!important;gap:40px!important}}.story .ortr .arw{{transform:rotate(90deg)}}
.odl{{display:flex;align-items:center;justify-content:space-between;gap:22px;position:relative;z-index:2;flex:none}}.odl .x{{font-weight:700;font-size:46px;letter-spacing:-.03em;line-height:1.1}}.story .odl{{flex-direction:column;align-items:flex-start;gap:26px}}.story .odl .x{{font-size:64px}}.story .bdg img{{height:104px}}.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:72px}}</style>
<div class=c style="background:#F3E5D8;color:#171412">
<div class=blob style="width:1000px;height:1000px;right:-480px;top:-420px;background:#FFCDA0"></div>
<div class=hd>{logo('#171412')}<div class=pill>ORTAK SEPET</div></div>
<div style="height:40px"></div>
<h1>Arkadaşlarınla<br><span style="color:#FF5A2D">tek sipariş.</span></h1>
<div class=vis style="display:flex;flex-direction:column;gap:22px;margin-top:30px;justify-content:flex-end">
<div class=ortr style="display:flex;align-items:center;justify-content:space-between;margin:6px 0 10px;position:relative;z-index:2"><div style="display:flex">{_av('#FF5A2D','S',0)}{_av('#171412','A',-40)}{_av('#0E6F7C','M',-40)}</div><svg class=arw width="90" height="60" viewBox="0 0 90 60"><path d="M6 30h66M52 10l22 20-22 20" stroke="#171412" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div style="width:190px;height:190px;border-radius:56px;background:#FF5A2D;display:flex;align-items:center;justify-content:center;box-shadow:0 12px 0 rgba(0,0,0,.14)">{_CART}</div></div>
{_ostep(1,'Arkadaşlarınla tek siparişte birleş')}{_ostep(2,'Herkes kendi ürününü ekler')}{_ostep(3,'Kimin ne ödeyeceği hazır')}
<div class=odl style="margin-top:6px"><div class=x>Linke tıkla,<br><span style="color:#FF5A2D">indir.</span></div>{badge_row()}</div>
</div></div>"""
def _qrimg():
    import qrcode, io, base64
    q=qrcode.QRCode(border=1,box_size=12); q.add_data('https://adakolay.com'); q.make(fit=True)
    im=q.make_image(fill_color='#171412',back_color='white'); bb=io.BytesIO(); im.save(bb,'PNG')
    return '<img src="data:image/png;base64,'+base64.b64encode(bb.getvalue()).decode()+'" style="width:100%;height:auto;image-rendering:pixelated">'
_QRBIG=_qrimg()
def _prow(t,s2): return f'<div class=qpr><div style="width:18px;height:18px;border-radius:50%;background:#FF5A2D;flex:none"></div><div><div class=qpt>{t}</div><div class=qps>{s2}</div></div></div>'
D['qrpanel']=lambda: f"""
<style>.qpr{{display:flex;align-items:center;gap:26px;background:#2a2420;border-radius:30px;padding:26px 34px;position:relative;z-index:2}}.qpt{{font-weight:700;font-size:44px;letter-spacing:-.03em}}.qps{{font-size:28px;color:#c9c2bc;margin-top:2px}}
.qpw{{display:flex;gap:26px;align-items:stretch;position:relative;z-index:2;flex:1;min-height:0}}.qpc{{display:flex;flex-direction:column;gap:18px;flex:1;justify-content:center}}.qpq{{width:340px;flex:none;background:#fff;border-radius:44px;padding:34px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;box-shadow:0 12px 0 rgba(255,90,45,.9)}}.qpq b{{font-size:30px;font-weight:700;letter-spacing:-.02em;color:#171412;text-align:center}}
.story .qpw{{flex-direction:column;flex:none}}.story .qpq{{width:auto;flex-direction:row;padding:40px 50px;gap:40px}}.story .qpq img{{width:340px!important;flex:none}}.story .qpq b{{font-size:48px;text-align:left}}.story .qpt{{font-size:56px}}.story .qps{{font-size:34px}}.story .qpr{{padding:34px 40px}}
.qch{{display:flex;gap:14px;flex-wrap:wrap;position:relative;z-index:2;margin-top:22px}}.story .qch{{margin-top:40px}}.story .qch .chip{{font-size:38px!important}}</style>
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:900px;height:900px;left:-420px;bottom:-460px;background:#2a2420"></div>
<div class=hd>{logo('#fff')}<div class=pill>QR MENÜ</div></div>
<div style="height:36px"></div>
<h1 style="font-size:88px">Menü tek panelde,<br><span style="color:#FF5A2D">misafir uygulamasız.</span></h1>
<div class=vis style="display:flex;flex-direction:column;margin-top:30px">
<div class=qpw><div class=qpc>{_prow('Fotoğraf ve fiyat','Tek panelden yönet')}{_prow('Alerjen bilgisi','Menüde görünür')}{_prow('Çeviri','Tek panelden ekle')}</div><div class=qpq>{_QRBIG}<b>Masaya özel<br>QR menü</b></div></div>
<div class=qch><span class=chip style="background:#FF5A2D;color:#fff;font-size:28px">Uygulama indirmek gerekmez</span><span class=chip style="background:#fff;color:#171412;font-size:28px">Ücretsiz demo için DM · adakolay.com</span></div>
</div></div>"""

# --- 10 Aralık: PATRON PANELİ (POS; turuncu zemin, dev "19" rakamı) ---
D['patron19']=lambda: f"""
<style>.pk{{display:flex;align-items:center;gap:26px;background:#fff;color:#171412;border-radius:36px;padding:30px 40px;box-shadow:0 10px 0 rgba(23,20,18,.18);position:relative;z-index:2}}.pk b{{font-weight:700;font-size:54px;letter-spacing:-.03em;flex:1}}.pk i{{font-style:normal;font-size:50px;color:#FF5A2D;font-weight:700}}
.big{{font-weight:700;font-size:440px;line-height:.82;letter-spacing:-.07em;color:#171412;position:relative;z-index:2}}.bigw{{display:flex;align-items:flex-end;gap:34px;position:relative;z-index:2;margin-top:30px}}.bigt{{font-weight:700;font-size:78px;line-height:1.02;letter-spacing:-.04em;color:#fff;padding-bottom:26px}}
.story .big{{font-size:560px}}.story .bigw{{flex-direction:column;align-items:flex-start;gap:20px;margin-top:40px}}.story .bigt{{font-size:104px;padding-bottom:0}}.story .pk b{{font-size:60px}}.story .pk{{padding:38px 46px}}</style>
<div class=c style="background:#FF5A2D;color:#fff">
<div class=blob style="width:900px;height:900px;right:-380px;top:-420px;background:#FF7A52"></div>
<div class=hd>{logo('#fff').replace('<b>','<b style="color:#171412">')}<div class=pill style="background:#171412">PATRON PANELİ</div></div>
<div class=bigw><div class=big>19</div><div class=bigt>hazır rapor,<br>işletmen<br>cebinde.</div></div>
<div class=vis style="display:flex;flex-direction:column;gap:20px;justify-content:center;margin-top:34px">
<div class=pk style="padding:50px 44px"><b>Ciro</b><i>→</i></div><div class=pk style="padding:50px 44px"><b>Açık masalar</b><i>→</i></div>
<div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:20px"><span class=chip style="background:#171412;color:#fff;font-size:28px">Ücretsiz demo için DM · adakolay.com</span></div></div></div>"""

# --- 12 Aralık: CANLI TAKİP (app; ink zemin, dikey 4 adım ilerleme çizgisi) ve ÜCRETSİZ DENEME (POS; krem zemin, çizili kart) ---
_CT=[('Alındı','Siparişin işletmeye ulaştı',True),('Hazırlanıyor','İşletme siparişini hazırlıyor',True),('Yolda','Tahmini varış saati ve geri sayım',True),('Teslim','Kapında',False)]
def _ctrow(i,t,s2,on):
    c='#FF5A2D' if on else '#3a332e'; tx='#fff' if on else '#b9b1aa'
    ln='' if i==3 else '<div style="position:absolute;left:35px;top:72px;width:6px;height:calc(100% - 20px);background:#FF5A2D;opacity:.55"></div>'
    return f'<div style="position:relative;display:flex;gap:34px;align-items:flex-start;padding-bottom:{0 if i==3 else 34}px">{ln}<div style="min-width:76px;height:76px;border-radius:50%;background:{c};color:#fff;font-weight:700;font-size:40px;display:flex;align-items:center;justify-content:center;position:relative;z-index:2">{i+1}</div><div style="padding-top:2px"><div class=cts style="color:{tx}">{t}</div><div class=ctd>{s2}</div></div></div>'
D['canlitakip']=lambda: f"""
<style>.cts{{font-weight:700;font-size:56px;letter-spacing:-.03em;line-height:1.1}}.ctd{{font-size:30px;color:#b9b1aa;margin-top:4px}}.story .cts{{font-size:70px}}.story .ctd{{font-size:38px}}
.ctw{{background:#221E1B;border-radius:44px;padding:46px 48px;position:relative;z-index:2}}.story .ctw{{padding:64px 60px}}
.ctk{{display:flex;align-items:center;justify-content:space-between;gap:22px;position:relative;z-index:2;flex:none}}.ctk .x{{font-weight:700;font-size:46px;letter-spacing:-.03em;line-height:1.1}}.story .ctk{{flex-direction:column;align-items:flex-start;gap:26px}}.story .ctk .x{{font-size:64px}}.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:72px}}.story .bdg img{{height:104px}}</style>
<div class=c style="background:#171412;color:#fff">
<div class=blob style="width:900px;height:900px;right:-420px;top:-440px;background:#6B2D1B"></div>
<div class=hd>{logo('#fff')}<div class=pill>CANLI TAKİP</div></div>
<div style="height:40px"></div>
<h1 style="font-size:88px">Siparişin nerede?<br><span style="color:#FF5A2D">Kilit ekranında.</span></h1>
<div class=sub style="color:#d8d0c9;font-size:32px">Telefonunu açmadan her adımı gör. Dynamic Island'da da.</div>
<div class=vis style="display:flex;flex-direction:column;gap:26px;justify-content:flex-end;margin-top:24px">
<div class=ctw>{''.join(_ctrow(i,*r) for i,r in enumerate(_CT))}</div>
<div class=ctk><div class=x>Linke tıkla,<br><span style="color:#FF5A2D">indir.</span></div>{badge_row()}</div>
</div></div>"""
_CARD='<svg viewBox="0 0 420 270" style="width:100%;display:block"><rect x="10" y="10" width="400" height="250" rx="34" fill="#171412"/><rect x="10" y="62" width="400" height="56" fill="#FF5A2D"/><rect x="44" y="170" width="150" height="22" rx="11" fill="#6b625b"/><rect x="44" y="208" width="90" height="16" rx="8" fill="#6b625b"/><circle cx="350" cy="196" r="26" fill="#FF5A2D" opacity=".9"/><circle cx="324" cy="196" r="26" fill="#F8F5F2" opacity=".85"/><path d="M40 246L380 30" stroke="#FF5A2D" stroke-width="22" stroke-linecap="round"/></svg>'
def _dk(t,s2): return f'<div class=dkr><svg width="64" height="64" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#FF5A2D"/><path d="M18 33l10 10 19-21" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div><div class=dkt>{t}</div><div class=dks>{s2}</div></div></div>'
D['deneme']=lambda: f"""
<style>.dkr{{display:flex;align-items:center;gap:26px;background:#fff;border-radius:32px;padding:26px 34px;box-shadow:0 8px 0 rgba(23,20,18,.08);position:relative;z-index:2}}.dkt{{font-weight:700;font-size:42px;letter-spacing:-.025em}}.dks{{font-size:27px;color:#6b625b;margin-top:2px}}
.dkc{{width:560px;transform:rotate(-8deg);align-self:center;position:relative;z-index:2;filter:drop-shadow(0 18px 0 rgba(23,20,18,.10))}}.story .dkc{{width:740px;margin-top:40px}}.story .dkt{{font-size:56px}}.story .dks{{font-size:34px}}.story .dkr{{padding:36px 44px}}</style>
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:900px;height:900px;left:-380px;top:-420px;background:#FBD5C5"></div>
<div class=hd>{logo('#171412')}<div class=pill>ÜCRETSİZ DENEME</div></div>
<div style="height:34px"></div>
<h1 style="font-size:96px">Önce dene.<br><span style="color:#FF5A2D">Kart bilgisi yok.</span></h1>
<div class=vis style="display:flex;flex-direction:column;justify-content:space-evenly;gap:20px;margin-top:18px">
<div class=dkc>{_CARD}</div>
{_dk('Kart bilgisi istenmez','Ücretsiz deneme')}{_dk('Türkçe destek','Yanında')}
<div style="display:flex;gap:14px;flex-wrap:wrap;position:relative;z-index:2"><span class=chip style="background:#171412;color:#fff;font-size:28px">Windows 10 ve 11</span><span class=chip style="background:#FF5A2D;color:#fff;font-size:28px">Ücretsiz demo için DM · adakolay.com</span></div>
</div></div>"""

# --- 19 Aralık: GÜNAYDIN (app; krem zemin, büyük turuncu güneş, 3 satırlık sabah akışı) ---
IC2['sun']='<circle cx="40" cy="40" r="15" fill="#fff"/><g stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M40 8v10M40 62v10M8 40h10M62 40h10M17 17l7 7M56 56l7 7M63 17l-7 7M24 56l-7 7"/></g>'
def _sb(ic,t,d): return f'<div class=sbr><svg width="104" height="104" viewBox="0 0 80 80" style="flex:none"><rect width="80" height="80" rx="24" fill="#FF5A2D"/><g transform="translate(8 8) scale(.8)">{IC2[ic]}</g></svg><div><div class=sbt>{t}</div><div class=sbd>{d}</div></div></div>'
D['sabah']=lambda: f"""
<style>.sbr{{display:flex;align-items:center;gap:32px;background:#fff;border-radius:38px;padding:28px 36px;box-shadow:0 10px 0 rgba(23,20,18,.08);position:relative;z-index:2}}.sbt{{font-weight:700;font-size:48px;letter-spacing:-.03em;line-height:1.1}}.sbd{{font-size:29px;color:#5a504a;margin-top:6px;line-height:1.3}}
.story .c{{background:#FF5A2D!important;color:#171412!important}}.story .blob{{display:none}}.story .logo{{color:#171412!important}}.story .logo b{{color:#fff!important}}.story h1 span{{color:#fff!important}}.story .pill{{background:#fff!important;color:#171412!important}}.story .sub{{color:#171412!important;font-size:42px}}.story .sbk .x span{{color:#fff!important}}.story .sbr{{padding:44px 48px;gap:40px}}.sbr{{padding:36px 40px}}.sbr svg{{width:112px;height:112px}}.story .sbt{{font-size:64px}}.story .sbd{{font-size:38px}}.story .sbr svg{{width:140px;height:140px}}
.sbk{{display:flex;align-items:center;justify-content:space-between;gap:22px;position:relative;z-index:2;flex:none}}.sbk .x{{font-weight:700;font-size:46px;letter-spacing:-.03em;line-height:1.1}}.story .sbk{{flex-direction:column;align-items:flex-start;gap:26px}}.story .sbk .x{{font-size:64px}}.bdg{{display:flex;gap:14px;align-items:center}}.bdg img{{height:72px}}.story .bdg img{{height:104px}}</style>
<div class=c style="background:#F8F5F2;color:#171412">
<div class=blob style="width:520px;height:520px;right:-190px;top:-230px;background:#FF5A2D"></div><div class="blob b2" style="width:720px;height:720px;left:-380px;bottom:-330px;background:#FBD5C5"></div>
<div class=hd>{logo('#171412')}<div class=pill style="background:#171412">GÜNAYDIN</div></div>
<div style="height:46px"></div>
<h1 style="font-size:96px">Güne adada<br><span style="color:#FF5A2D">başla.</span></h1>
<div class=sub>Uygulamayı açtığında üç şey seni karşılar.</div>
<div class=vis style="display:flex;flex-direction:column;gap:22px;justify-content:flex-end;margin-top:24px">
{_sb('sun','Hava durumu','İsminin altında seni karşılar.')}{_sb('ferry','Sıradaki sefer','İskeleni seç; Hatırlat ile kalkıştan önce bildirim gelir.')}{_sb('mega','Bülten','Seçtiğin adadan duyuru, kesinti ve anketler.')}
<div class=sbk><div class=x>Linke tıkla,<br><span style="color:#FF5A2D">indir.</span></div>{badge_row()}</div>
</div></div>"""
ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]
def fmts(n):
    # carousel slaytları yalnızca gönderi, nkstory yalnızca story üretir
    if n=='nkstory' or n.endswith('_s'): return (('story',1920),)
    if n.endswith('_p'): return (('post',1350),)
    if n.startswith('nk'): return (('post',1350),)
    return (('post',1350),('story',1920))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,f in D.items():
            if ONLY and n not in ONLY: continue
            for fmt,h in fmts(n):
                await pg.set_viewport_size({'width':1080,'height':h})
                await pg.set_content(f'<html><head><style>{CSS}</style></head><body class="{fmt}">{f()}</body></html>')
                await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'{n}_{fmt}.png')
        await b.close()
asyncio.run(main())
from PIL import Image
for n in D:
    if ONLY and n not in ONLY: continue
    for fmt,_ in fmts(n):
        Image.open(f'{n}_{fmt}.png').convert('RGB').save(f'{OUT}/new_{n}_{fmt}.jpg',quality=93)
