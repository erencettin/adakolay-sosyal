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
.s{{position:relative;width:1080px;height:1920px;background:linear-gradient(180deg,#FFFFFF 0%,#FFF6EC 45%,#FBDDC6 100%);color:#171412;overflow:hidden}}
.ring{{position:absolute;border-radius:50%;border:2px solid rgba(255,90,45,.22)}}
.sun{{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,170,90,.35),rgba(255,90,45,.08) 60%,transparent 72%)}}
.wave{{position:absolute;left:0;bottom:0;width:1080px;height:520px}}
.lg{{position:absolute;z-index:3;top:150px;left:80px;font-weight:700;font-size:54px;letter-spacing:-.04em}}.lg b{{color:#FF5A2D}}
.tag{{position:absolute;z-index:3;top:160px;right:80px;font-weight:600;font-size:30px;padding:12px 28px;border-radius:99px;background:#FF5A2D;color:#fff}}
.logo{{position:absolute;z-index:3;left:140px;top:330px;width:800px;mix-blend-mode:multiply}}
.rule{{position:absolute;z-index:3;left:490px;width:100px;height:6px;border-radius:3px;background:#FF5A2D;top:1090px}}
h1{{position:absolute;z-index:3;left:80px;right:80px;top:1150px;text-align:center;font-weight:700;font-size:74px;line-height:1.1;letter-spacing:-.035em}}h1 span{{color:#FF5A2D}}
p{{position:absolute;z-index:3;left:80px;right:80px;top:1490px;text-align:center;font-size:36px;color:#5a504a}}
.bdg{{position:absolute;z-index:3;left:0;right:0;bottom:190px;display:flex;gap:24px;align-items:center;justify-content:center}}.bdg img{{height:96px}}
</style></head><body><div class=s>
<div class=sun style="width:1300px;height:1300px;left:-110px;top:-60px"></div>
<div class=ring style="width:1000px;height:1000px;left:40px;top:90px"></div>
<div class=ring style="width:1240px;height:1240px;left:-80px;top:-30px"></div>
<svg class=wave viewBox="0 0 1080 520"><path d="M0 330q135-70 270 0t270 0 270 0 270 0V520H0z" fill="#F7C9A8" opacity=".55"/><path d="M0 400q135-60 270 0t270 0 270 0 270 0V520H0z" fill="#FF5A2D" opacity=".16"/></svg>
<div class=lg>ada<b>'kolay</b></div><div class=tag>Bülten</div>
<img class=logo src="{logo}">
<div class=rule></div>
<h1>adada bir gün duyuru, etkinlik ve anketleri artık <span>ada'kolay'da.</span></h1>
<p>Adanı seç, adandan gelenleri gör.</p>
{badges()}
</div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.set_content(html); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(OUT,'adadabirgun_bulten_story.jpg'),type='jpeg',quality=93); await b.close()
asyncio.run(main())
