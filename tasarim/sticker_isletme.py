# İşletme vitrin stickeri: "Bu işletme ada'kolay uygulamasını kullanıyor". YUVARLAK, çap 100 mm, 3 mm taşma payı.
# Çıktı: ../sticker/adakolay-sticker-isletme-baski.pdf, -kesim-cizgisi.pdf, -onizleme.png
import asyncio, os
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','sticker'); os.makedirs(OUT,exist_ok=True)
B=3; S=100; ORG,DK='#FF5A2D','#171412'
def html(bleed=True):
    b=B if bleed else 0; W=S+2*b; sw=2*B if bleed else 0
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {W}mm;margin:0}}*{{margin:0;padding:0}}html,body{{width:{W}mm;height:{W}mm;background:transparent;overflow:hidden}}
svg{{display:block;font-family:'Poppins',sans-serif}}</style></head><body>
<svg width="{W}mm" height="{W}mm" viewBox="{-b} {-b} {W} {W}" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6A38"/><stop offset="1" stop-color="#FF4A1A"/></linearGradient>
<path id="ta" d="M 8 50 A 42 42 0 0 1 92 50"/><path id="ba" d="M 5.4 50 A 44.6 44.6 0 0 0 94.6 50"/></defs>
<circle cx="50" cy="50" r="50" fill="url(#g)" stroke="#FF5A2D" stroke-width="{sw}"/>
<circle cx="50" cy="50" r="47.6" fill="none" stroke="#fff" stroke-width=".5" opacity=".85"/>
<circle cx="50" cy="50" r="36.5" fill="none" stroke="#fff" stroke-width=".3" opacity=".45"/>
<text font-weight="700" font-size="2.7" fill="{DK}" letter-spacing=".5" text-anchor="middle"><textPath href="#ta" startOffset="50%">• ADADA HAYAT ARTIK KOLAY •</textPath></text>
<text x="50" y="22.2" text-anchor="middle" font-weight="800" font-size="5.6" fill="#fff" letter-spacing=".5">BU İŞLETME</text>
<rect x="30" y="28.6" width="40" height="40" rx="9.4" fill="{DK}" opacity=".22"/>
<rect x="30" y="27" width="40" height="40" rx="9.4" fill="#fff"/>
<text x="50" y="49.6" text-anchor="middle" font-weight="700" font-size="7.3" letter-spacing="-.35" fill="{DK}">ada<tspan fill="{ORG}">'kolay</tspan></text>
<rect x="31.5" y="71" width="37" height="6.4" rx="3.2" fill="{DK}"/>
<text x="50" y="75.3" text-anchor="middle" font-weight="600" font-size="2.55" fill="#fff" letter-spacing=".15">Google Play  •  App Store</text>
<text font-weight="700" font-size="3.1" fill="#fff" letter-spacing=".45" text-anchor="middle" dy="-.3"><textPath href="#ba" startOffset="50%">UYGULAMASINI KULLANIYOR</textPath></text>
</svg></body></html>'''
def cut():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:{S}mm {S}mm;margin:0}}html,body{{margin:0;width:{S}mm;height:{S-.1}mm;overflow:hidden}}svg{{display:block}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="{S}mm" height="{S}mm" viewBox="0 0 {S} {S}"><circle cx="50" cy="50" r="49.9" fill="none" stroke="#FF00FF" stroke-width=".25"/></svg></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.set_content(html(True)); await pg.wait_for_timeout(600)
        await pg.pdf(path=f'{OUT}/adakolay-sticker-isletme-baski.pdf',width=f'{S+2*B}mm',height=f'{S+2*B}mm',print_background=True)
        await pg.set_content(cut()); await pg.pdf(path=f'{OUT}/adakolay-sticker-isletme-kesim-cizgisi.pdf',width=f'{S}mm',height=f'{S}mm',print_background=True)
        px=lambda mm:round(mm/25.4*96)
        pv=await b.new_page(viewport={'width':px(S),'height':px(S)},device_scale_factor=6.25)
        await pv.set_content(html(False)); await pv.wait_for_timeout(600)
        await pv.screenshot(path=f'{OUT}/adakolay-sticker-isletme-onizleme.png',omit_background=True)
        await b.close()
asyncio.run(main())
