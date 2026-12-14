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
.s{{position:relative;width:1080px;height:1920px;background:#171412;color:#fff;overflow:hidden}}
.b{{position:absolute;border-radius:50%}}
.lg{{position:absolute;z-index:3;top:150px;left:80px;font-weight:700;font-size:54px;letter-spacing:-.04em}}.lg b{{color:#FF5A2D}}
.tag{{position:absolute;z-index:3;top:160px;right:80px;font-weight:600;font-size:30px;padding:12px 28px;border-radius:99px;background:#FF5A2D}}
.wrap{{position:absolute;z-index:3;left:80px;top:300px;width:920px;height:600px;transform:rotate(-3deg)}}
.wrap .sh{{position:absolute;inset:0;border-radius:80px;background:#FF5A2D;transform:translate(18px,20px)}}
.wrap .cd{{position:absolute;inset:0;border-radius:80px;background:#fff;overflow:hidden}}.wrap img{{width:100%;height:100%;object-fit:contain;padding:30px}}
.nm{{position:absolute;z-index:3;left:80px;right:80px;top:1010px;font-weight:600;font-size:40px;color:#FFB08F;letter-spacing:.02em}}
h1{{position:absolute;z-index:3;left:80px;right:80px;top:1080px;font-weight:700;font-size:92px;line-height:1.06;letter-spacing:-.035em}}h1 span{{color:#FF5A2D}}
p{{position:absolute;z-index:3;left:80px;right:80px;top:1470px;font-size:40px;color:#c9c2bc}}
.bdg{{position:absolute;z-index:3;left:80px;bottom:190px;display:flex;gap:24px;align-items:center}}.bdg img{{height:96px}}
</style></head><body><div class=s>
<div class=b style="width:1100px;height:1100px;right:-520px;top:-380px;background:#2a2420"></div>
<div class=b style="width:900px;height:900px;left:-450px;bottom:-330px;background:#2a2420"></div>
<div class=lg>ada<b>'kolay</b></div><div class=tag>Bülten</div>
<div class=wrap><div class=sh></div><div class=cd><img src="{logo}"></div></div>
<div class=nm>adada bir gün · Neslihan &amp; Yıldız</div>
<h1>Duyuru, etkinlik ve anketler artık <span>ada'kolay Bülten'de.</span></h1>
<p>Adanı seç, adandan gelenleri gör.</p>
{badges()}
</div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(OUT,'adadabirgun_bulten_story.jpg'),type='jpeg',quality=93); await b.close()
asyncio.run(main())
