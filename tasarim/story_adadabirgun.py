# "adada bir gün" ortak duyuru story'si (adakolayapp): duyuru ve anketlere ada'kolay Bülten'den ulaşılır.
import asyncio, os, base64, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get('OUT',os.path.join(HERE,'..','2026-12-14'))
def badges():
    # resmî rozetler (gorsel_build.badge_row ile aynı dosyalar)
    d=os.path.join(HERE,'rozetler'); o=''
    for n in ('google-play','app-store'):
        for e in ('svg','png'):
            p=os.path.join(d,f'{n}.{e}')
            if os.path.exists(p):
                o+='<img src="data:%s;base64,%s">'%('image/svg+xml' if e=='svg' else 'image/png',base64.b64encode(open(p,'rb').read()).decode()); break
    return '<div class=bdg>'+o+'</div>'
logo='data:image/jpeg;base64,'+base64.b64encode(open(os.path.join(OUT,'adadabirgun_logo.jpg'),'rb').read()).decode()
html=f'''<html><head><style>
*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;height:1920px;font-family:'Poppins',sans-serif;overflow:hidden}}
.s{{position:relative;width:1080px;height:1920px;background:linear-gradient(180deg,#FFF6EA 0%,#FFE9D2 38%,#FFF6EA 62%);color:#171412;overflow:hidden}}
.sun{{position:absolute;left:90px;top:-10px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,#FFD58F 0%,rgba(255,213,143,.55) 38%,rgba(255,213,143,0) 70%)}}
.lg{{position:absolute;z-index:3;top:150px;left:0;right:0;text-align:center;font-weight:700;font-size:46px;letter-spacing:-.04em}}.lg b{{color:#FF5A2D}}
.logo{{position:absolute;z-index:3;left:90px;top:250px;width:900px;mix-blend-mode:multiply}}
h1{{position:absolute;z-index:3;left:70px;right:70px;top:850px;font-weight:700;font-size:86px;line-height:1.07;letter-spacing:-.035em;text-align:center}}h1 span{{color:#FF5A2D}}
.waves{{position:absolute;left:0;bottom:0;width:1080px;height:760px;z-index:1}}
.row{{position:absolute;z-index:3;left:0;right:0;top:1400px;display:flex;gap:16px;justify-content:center}}
.row div{{display:flex;align-items:center;gap:14px;border:3px solid rgba(255,255,255,.55);color:#fff;border-radius:99px;padding:20px 34px;font-weight:600;font-size:38px;background:rgba(255,255,255,.1)}}.row i{{width:16px;height:16px;border-radius:50%;background:#FFB347}}
p{{position:absolute;z-index:3;left:0;right:0;top:1500px;font-size:42px;font-weight:500;text-align:center;color:#fff}}
.bdg{{position:absolute;z-index:3;left:80px;right:80px;bottom:190px;display:flex;gap:24px;align-items:center;justify-content:center}}.bdg img{{height:96px}}
</style></head><body><div class=s>
<div class=sun></div>
<div class=lg>ada<b>'kolay</b> Bülten</div>
<img class=logo src="{logo}">
<h1><span>Duyuru, etkinlik</span> ve anketler artık Bülten'de.</h1>
<svg class=waves viewBox="0 0 1080 760" preserveAspectRatio="none">
<path d="M0 120 C180 40 320 40 540 110 S900 190 1080 90 V760 H0Z" fill="#9FD0DC"/>
<path d="M0 220 C200 140 360 150 560 220 S920 290 1080 200 V760 H0Z" fill="#4FA3B8"/>
<path d="M0 330 C220 250 380 260 580 330 S930 390 1080 310 V760 H0Z" fill="#0F6B78"/>
<path d="M0 440 C240 370 400 380 600 440 S940 490 1080 420 V760 H0Z" fill="#0E3B47"/></svg>
<p>Adanı seç, adandan gelenleri gör.</p>
{badges()}
</div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(OUT,'adadabirgun_bulten_story.jpg'),type='jpeg',quality=93); await b.close()
asyncio.run(main())
