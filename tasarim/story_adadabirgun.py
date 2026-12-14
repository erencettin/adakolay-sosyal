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
.s{{position:relative;width:1080px;height:1920px;background:#F8F5F2;color:#171412;padding:140px 80px 0;overflow:hidden}}
.b{{position:absolute;border-radius:50%}}
.lg{{position:relative;z-index:2;font-weight:700;font-size:50px;letter-spacing:-.04em;text-align:center}}.lg b{{color:#FF5A2D}}
.card{{position:relative;z-index:2;margin:50px auto 0;width:860px;height:520px;border-radius:80px;background:#fff;box-shadow:0 40px 80px rgba(23,20,18,.14),0 0 0 14px rgba(255,255,255,.6)}}
.card img{{width:100%;height:100%;object-fit:contain;padding:30px}}
.link{{position:relative;z-index:2;width:6px;height:50px;background:#FF5A2D;border-radius:3px;margin:28px auto 0}}
.kick{{position:relative;z-index:2;display:block;width:max-content;margin:0 auto;font-weight:600;font-size:32px;padding:14px 34px;border-radius:99px;background:#FF5A2D;color:#fff}}
h1{{position:relative;z-index:2;font-weight:700;font-size:84px;line-height:1.08;letter-spacing:-.035em;margin-top:34px;text-align:center}}h1 span{{color:#FF5A2D}}
.row{{position:relative;z-index:2;display:flex;gap:16px;margin-top:54px;justify-content:center}}
.row div{{display:flex;align-items:center;gap:14px;background:#171412;color:#fff;border-radius:99px;padding:24px 36px;font-weight:600;font-size:38px}}.row i{{width:16px;height:16px;border-radius:50%;background:#FF5A2D}}
p{{position:relative;z-index:2;font-size:40px;margin-top:46px;color:#5a504a;text-align:center}}
.bdg{{position:absolute;z-index:2;left:80px;right:80px;bottom:190px;display:flex;gap:24px;align-items:center;justify-content:center}}.bdg img{{height:96px}}
</style></head><body><div class=s>
<div class=b style="width:1100px;height:1100px;right:-520px;top:-380px;background:#FBD5C5"></div>
<div class=b style="width:900px;height:900px;left:-450px;bottom:-300px;background:#FBD5C5;opacity:.7"></div>
<div class=lg>ada<b>'kolay</b></div>
<div class=card><img src="{logo}"></div>
<div class=link></div>
<div class=kick>Bülten</div>
<h1>Artık <span>ada'kolay Bülten'den</span> ulaşabilirsin.</h1>
<div class=row><div><i></i>Duyuru</div><div><i></i>Etkinlik</div><div><i></i>Anket</div></div>
<p>Adanı seç, adandan gelenleri gör.</p>
{badges()}
</div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(OUT,'adadabirgun_bulten_story.jpg'),type='jpeg',quality=93); await b.close()
asyncio.run(main())
