# İşletme stickeri, QR'lı: "Bu işletme uygulamasını kullanıyor" + Google Play / App Store QR + resmî rozetler. Yuvarlak 100 mm, 3 mm taşma.
# Çıktı: ../sticker/adakolay-sticker-isletme-qr-baski.pdf, -onizleme.png (kesim çizgisi: adakolay-sticker-isletme-kesim-cizgisi.pdf)
import asyncio, base64, os, json, segno
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','sticker'); os.makedirs(OUT,exist_ok=True)
LG=json.load(open(os.path.join(D,'logo_ayri.json')))
PLAY='https://play.google.com/store/apps/details?id=com.adakolay.adakolay'
APPS='https://apps.apple.com/tr/app/adakolay/id6807188880?l=tr'
ORG,DK='#FF5A2D','#171412'; B=3; S=100
def uri(mime,data): return f'data:{mime};base64,'+base64.b64encode(data).decode()
def qr(u):
    m=[[bool(c) for c in r] for r in segno.make(u,error='m',micro=False,boost_error=False).matrix]; n=len(m)
    d=''.join(f'M{x} {y}h1v1h-1z' for y,r in enumerate(m) for x,v in enumerate(r) if v)
    return n,d
gp=uri('image/png',open(f'{D}/rozetler/google-play.png','rb').read()); ap=uri('image/svg+xml',open(f'{D}/rozetler/app-store.svg','rb').read())
from PIL import Image
gw,gh=Image.open(f'{D}/rozetler/google-play.png').size
BH=4.4
def card(x,y,u,badge,bw):
    return f'''<rect x="{x}" y="{y}" width="17.6" height="17.6" rx="2" fill="#fff" stroke="#FBD5C5" stroke-width=".5"/>
<g transform="translate({x+1.3} {y+1.3}) scale({15/qr(u)[0]:.5f})"><path d="{qr(u)[1]}" fill="{DK}" shape-rendering="crispEdges"/></g>
<image href="{badge}" x="{x+8.8-bw/2}" y="{y+19.2}" width="{bw}" height="{BH}" preserveAspectRatio="xMidYMid meet"/>'''
def html(bleed=True):
    b=B if bleed else 0; W=S+2*b; sw=2*B if bleed else 0
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {W}mm;margin:0}}*{{margin:0;padding:0}}html,body{{width:{W}mm;height:{W}mm;background:transparent;overflow:hidden}}
svg{{display:block;font-family:'Poppins',sans-serif}}</style></head><body>
<svg width="{W}mm" height="{W}mm" viewBox="{-b} {-b} {W} {W}" xmlns="http://www.w3.org/2000/svg">
<defs><path id="ta" d="M 10.4 50 A 39.6 39.6 0 0 1 89.6 50"/><path id="ba" d="M 6.2 50 A 43.8 43.8 0 0 0 93.8 50"/></defs>
<circle cx="50" cy="50" r="50" fill="{ORG}" stroke="{ORG}" stroke-width="{sw}"/>
<circle cx="50" cy="50" r="47.6" fill="none" stroke="#fff" stroke-width=".5" opacity=".85"/>
<circle cx="50" cy="50" r="34.6" fill="#FFF8F4" stroke="#FBD5C5" stroke-width=".7"/>
<circle cx="50" cy="24.6" r="3.4" fill="{ORG}"/><path d="M48.3 24.7l1.4 1.4 2.5-2.9" fill="none" stroke="#fff" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(31 30.4) scale({38/LG['w']:.6f})"><path fill-rule="evenodd" fill="{DK}" d="{LG['ada']}"/><path fill-rule="evenodd" fill="{ORG}" d="{LG['kolay']}"/></g>
{card(30.6,46.4,PLAY,gp,BH*gw/gh)}{card(51.8,46.4,APPS,ap,BH*151.29/40)}
<text font-weight="900" font-size="4.7" fill="#fff" letter-spacing="1.1" text-anchor="middle" stroke="#fff" stroke-width=".18" stroke-linejoin="round"><textPath href="#ta" startOffset="50%">BU İŞLETME</textPath></text>
<text font-weight="900" font-size="4.7" fill="#fff" letter-spacing="1.1" text-anchor="middle" stroke="#fff" stroke-width=".18" stroke-linejoin="round"><textPath href="#ba" startOffset="50%">UYGULAMASINI KULLANIYOR</textPath></text>
</svg></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.set_content(html(True)); await pg.wait_for_timeout(600)
        await pg.pdf(path=f'{OUT}/adakolay-sticker-isletme-qr-baski.pdf',width=f'{S+2*B}mm',height=f'{S+2*B}mm',print_background=True)
        px=lambda mm:round(mm/25.4*96)
        pv=await b.new_page(viewport={'width':px(S),'height':px(S)},device_scale_factor=6.25)
        await pv.set_content(html(False)); await pv.wait_for_timeout(600)
        await pv.screenshot(path=f'{OUT}/adakolay-sticker-isletme-qr-onizleme.png',omit_background=True)
        await b.close()
asyncio.run(main())
