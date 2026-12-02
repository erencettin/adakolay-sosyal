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
