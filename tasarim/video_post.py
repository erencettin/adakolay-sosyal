# Video karelerinden adakolaypos carousel postu (1080x1350 @2x). Kullanım: OUT=/abs/klasor python3 video_post.py  (kareler /tmp/w/c_*.png)
import asyncio, os, base64
from playwright.async_api import async_playwright
from PIL import Image
OUT=os.environ['OUT']; os.makedirs(OUT,exist_ok=True)
H=os.path.dirname(os.path.abspath(__file__)); CSS=open(H+'/../pos-stil/stil.css').read()
EXTRA='''.img{position:relative;z-index:2;margin:36px 64px 0;border-radius:22px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 0 1.5px #4a4440}.img img{display:block;width:100%}
.tk{padding:0 64px;margin-top:40px;display:flex;flex-direction:column;gap:22px;position:relative;z-index:2}.tk div{display:flex;gap:18px;font-size:36px;font-weight:600;line-height:1.2}.tk div:before{content:'✓';color:#FF5A2D;font-weight:700;font-size:40px}'''
G='<div class=glow style="width:760px;height:760px;right:-320px;top:-300px;background:radial-gradient(circle,rgba(255,90,45,.28),rgba(255,90,45,0) 70%)"></div>'
S=[('Masalar','Hangi masa boş,<br><em>hangisi dolu?</em>','Liste ya da kroki görünümü.',44,['Boş, dolu, hesap yazıldı','Uzun süredir açık masa ayrı renkte','Liste ya da kroki, sen seç']),
   ('Sipariş','Sipariş kasadan<br><em>böyle girilir.</em>','Porsiyon ve seçenek tek ekranda.',27,['Porsiyon ve seçenek seç','Yarım, bir, bir buçuk','Acılı, acısız']),
   ('Gün sonu','Gün sonu ve<br><em>raporlar.</em>','Satışı saatlik ve ürün bazında gör.',91,['Saatlik satış, ürün satışı','Garson satışı','İptal, ikram, indirim'])]
def uri(t): return 'data:image/png;base64,'+base64.b64encode(open(f'/tmp/w/c_{t}.png','rb').read()).decode()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        for i,(pill,h1,sub,t,tk) in enumerate(S,1):
            html=(f'<style>{CSS}{EXTRA}</style><div class=c>{G}<div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>{pill}</div></div><h1>{h1}</h1><div class=sub>{sub}</div>'
                  f'<div class=img><img src="{uri(t)}"></div><div class=tk>'+''.join(f'<div>{x}</div>' for x in tk)+'</div>'
                  '<div class=foot><span>DM veya yorum yapın</span><span>pos.adakolay.com</span></div></div>')
            await pg.set_content(html); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/_s.png'); Image.open(f'{OUT}/_s.png').convert('RGB').save(f'{OUT}/pos_video_post_{i}.jpg',quality=94); os.remove(f'{OUT}/_s.png'); print(i)
        await b.close()
asyncio.run(main())
