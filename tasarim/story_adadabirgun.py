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
.s{{position:relative;width:1080px;height:1920px;background:#171412;color:#fff;padding:170px 80px 250px;display:flex;flex-direction:column;overflow:hidden}}
.b{{position:absolute;border-radius:50%}}
.lg{{font-weight:700;font-size:50px;letter-spacing:-.04em;position:relative;z-index:2}}.lg b{{color:#FF5A2D}}
.card{{position:relative;z-index:2;margin:70px auto 0;width:920px;height:560px;border-radius:90px;background:#fff;overflow:hidden;box-shadow:0 18px 0 rgba(255,90,45,.9)}}
.card img{{width:100%;height:100%;object-fit:contain;padding:36px}}
.kick{{position:relative;z-index:2;align-self:flex-start;margin-top:80px;font-weight:600;font-size:32px;padding:14px 30px;border-radius:99px;background:#FF5A2D}}
h1{{position:relative;z-index:2;font-weight:700;font-size:92px;line-height:1.06;letter-spacing:-.035em;margin-top:30px}}h1 span{{color:#FF5A2D}}
.row{{position:relative;z-index:2;display:flex;gap:18px;margin-top:40px}}
.row div{{flex:1;background:rgba(255,255,255,.13);border-radius:30px;padding:26px 10px;text-align:center;font-weight:600;font-size:40px}}
p{{position:relative;z-index:2;font-size:42px;line-height:1.35;margin-top:36px;color:#c9c2bc}}
.bdg{{position:absolute;z-index:2;left:80px;right:80px;bottom:130px;display:flex;gap:24px;align-items:center;justify-content:center}}.bdg img{{height:96px}}
</style></head><body><div class=s>
<div class=b style="width:1100px;height:1100px;right:-480px;top:-300px;background:#2a2420"></div>
<div class=b style="width:800px;height:800px;left:-380px;bottom:-250px;background:#2a2420;opacity:.7"></div>
<div class=lg>ada<b>'kolay</b></div>
<div class=card><img src="{logo}"></div>
<div class=kick>Bülten</div>
<h1>Duyuru ve anketler artık <span>ada'kolay Bülten'de.</span></h1>
<div class=row><div>Duyurular</div><div>Kesintiler</div><div>Anketler</div></div>
<p>Adanı seç, yalnızca adandan gelenleri gör.</p>
{badges()}
</div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(OUT,'adadabirgun_bulten_story.jpg'),type='jpeg',quality=93); await b.close()
asyncio.run(main())
