# İşletme vitrin stickeri: "Bu işletme ada'kolay uygulamasını kullanıyor". YUVARLAK, çap 100 mm, 3 mm taşma payı.
# Çıktı: ../sticker/adakolay-sticker-isletme-baski.pdf, -kesim-cizgisi.pdf, -onizleme.png
import asyncio, os
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','sticker'); os.makedirs(OUT,exist_ok=True)
LOGO=open(os.path.join(D,'logo_beyaz.svgpath')).read().split('\n',1)[1]
B=3; S=100; ORG,DK='#FF5A2D','#171412'
def html(bleed=True):
    b=B if bleed else 0; W=S+2*b; sw=2*B if bleed else 0
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {W}mm;margin:0}}*{{margin:0;padding:0}}html,body{{width:{W}mm;height:{W}mm;background:transparent;overflow:hidden}}
svg{{display:block;font-family:'Poppins',sans-serif}}</style></head><body>
<svg width="{W}mm" height="{W}mm" viewBox="{-b} {-b} {W} {W}" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6A38"/><stop offset="1" stop-color="#FF4A1A"/></linearGradient>
</defs>
<circle cx="50" cy="50" r="50" fill="url(#g)" stroke="#FF5A2D" stroke-width="{sw}"/>
<circle cx="50" cy="50" r="47.6" fill="none" stroke="#fff" stroke-width=".5" opacity=".85"/>
<circle cx="50" cy="50" r="39.5" fill="#fff" opacity=".09"/>
<circle cx="50" cy="50" r="39.5" fill="none" stroke="#fff" stroke-width=".35" opacity=".55"/>
<g fill="#fff" opacity=".7"><circle cx="94.20" cy="50.00" r=".38"/><circle cx="94.13" cy="52.52" r=".38"/><circle cx="93.91" cy="55.04" r=".38"/><circle cx="93.55" cy="57.54" r=".38"/><circle cx="93.05" cy="60.01" r=".38"/><circle cx="92.41" cy="62.45" r=".38"/><circle cx="91.63" cy="64.85" r=".38"/><circle cx="90.71" cy="67.21" r=".38"/><circle cx="89.67" cy="69.50" r=".38"/><circle cx="88.49" cy="71.73" r=".38"/><circle cx="87.18" cy="73.90" r=".38"/><circle cx="85.76" cy="75.98" r=".38"/><circle cx="84.22" cy="77.98" r=".38"/><circle cx="82.56" cy="79.89" r=".38"/><circle cx="80.80" cy="81.70" r=".38"/><circle cx="78.94" cy="83.40" r=".38"/><circle cx="76.99" cy="85.00" r=".38"/><circle cx="74.95" cy="86.49" r=".38"/><circle cx="72.82" cy="87.85" r=".38"/><circle cx="70.63" cy="89.09" r=".38"/><circle cx="68.36" cy="90.21" r=".38"/><circle cx="66.04" cy="91.19" r=".38"/><circle cx="63.66" cy="92.04" r=".38"/><circle cx="61.24" cy="92.75" r=".38"/><circle cx="58.78" cy="93.32" r=".38"/><circle cx="56.29" cy="93.75" r=".38"/><circle cx="53.78" cy="94.04" r=".38"/><circle cx="51.26" cy="94.18" r=".38"/><circle cx="48.74" cy="94.18" r=".38"/><circle cx="46.22" cy="94.04" r=".38"/><circle cx="43.71" cy="93.75" r=".38"/><circle cx="41.22" cy="93.32" r=".38"/><circle cx="38.76" cy="92.75" r=".38"/><circle cx="36.34" cy="92.04" r=".38"/><circle cx="33.96" cy="91.19" r=".38"/><circle cx="31.64" cy="90.21" r=".38"/><circle cx="29.37" cy="89.09" r=".38"/><circle cx="27.18" cy="87.85" r=".38"/><circle cx="25.05" cy="86.49" r=".38"/><circle cx="23.01" cy="85.00" r=".38"/><circle cx="21.06" cy="83.40" r=".38"/><circle cx="19.20" cy="81.70" r=".38"/><circle cx="17.44" cy="79.89" r=".38"/><circle cx="15.78" cy="77.98" r=".38"/><circle cx="14.24" cy="75.98" r=".38"/><circle cx="12.82" cy="73.90" r=".38"/><circle cx="11.51" cy="71.73" r=".38"/><circle cx="10.33" cy="69.50" r=".38"/><circle cx="9.29" cy="67.21" r=".38"/><circle cx="8.37" cy="64.85" r=".38"/><circle cx="7.59" cy="62.45" r=".38"/><circle cx="6.95" cy="60.01" r=".38"/><circle cx="6.45" cy="57.54" r=".38"/><circle cx="6.09" cy="55.04" r=".38"/><circle cx="5.87" cy="52.52" r=".38"/><circle cx="5.80" cy="50.00" r=".38"/><circle cx="5.87" cy="47.48" r=".38"/><circle cx="6.09" cy="44.96" r=".38"/><circle cx="6.45" cy="42.46" r=".38"/><circle cx="6.95" cy="39.99" r=".38"/><circle cx="7.59" cy="37.55" r=".38"/><circle cx="8.37" cy="35.15" r=".38"/><circle cx="9.29" cy="32.79" r=".38"/><circle cx="10.33" cy="30.50" r=".38"/><circle cx="11.51" cy="28.27" r=".38"/><circle cx="12.82" cy="26.10" r=".38"/><circle cx="14.24" cy="24.02" r=".38"/><circle cx="15.78" cy="22.02" r=".38"/><circle cx="17.44" cy="20.11" r=".38"/><circle cx="19.20" cy="18.30" r=".38"/><circle cx="21.06" cy="16.60" r=".38"/><circle cx="23.01" cy="15.00" r=".38"/><circle cx="25.05" cy="13.51" r=".38"/><circle cx="27.18" cy="12.15" r=".38"/><circle cx="29.37" cy="10.91" r=".38"/><circle cx="31.64" cy="9.79" r=".38"/><circle cx="33.96" cy="8.81" r=".38"/><circle cx="36.34" cy="7.96" r=".38"/><circle cx="38.76" cy="7.25" r=".38"/><circle cx="41.22" cy="6.68" r=".38"/><circle cx="43.71" cy="6.25" r=".38"/><circle cx="46.22" cy="5.96" r=".38"/><circle cx="48.74" cy="5.82" r=".38"/><circle cx="51.26" cy="5.82" r=".38"/><circle cx="53.78" cy="5.96" r=".38"/><circle cx="56.29" cy="6.25" r=".38"/><circle cx="58.78" cy="6.68" r=".38"/><circle cx="61.24" cy="7.25" r=".38"/><circle cx="63.66" cy="7.96" r=".38"/><circle cx="66.04" cy="8.81" r=".38"/><circle cx="68.36" cy="9.79" r=".38"/><circle cx="70.63" cy="10.91" r=".38"/><circle cx="72.82" cy="12.15" r=".38"/><circle cx="74.95" cy="13.51" r=".38"/><circle cx="76.99" cy="15.00" r=".38"/><circle cx="78.94" cy="16.60" r=".38"/><circle cx="80.80" cy="18.30" r=".38"/><circle cx="82.56" cy="20.11" r=".38"/><circle cx="84.22" cy="22.02" r=".38"/><circle cx="85.76" cy="24.02" r=".38"/><circle cx="87.18" cy="26.10" r=".38"/><circle cx="88.49" cy="28.27" r=".38"/><circle cx="89.67" cy="30.50" r=".38"/><circle cx="90.71" cy="32.79" r=".38"/><circle cx="91.63" cy="35.15" r=".38"/><circle cx="92.41" cy="37.55" r=".38"/><circle cx="93.05" cy="39.99" r=".38"/><circle cx="93.55" cy="42.46" r=".38"/><circle cx="93.91" cy="44.96" r=".38"/><circle cx="94.13" cy="47.48" r=".38"/></g>
<circle cx="50" cy="19.5" r="6.9" fill="#fff" opacity=".28"/><circle cx="50" cy="19.5" r="5.6" fill="#fff"/>
<path d="M46.9 19.7l2.3 2.3 4-4.6" fill="none" stroke="{ORG}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="50" y="35" text-anchor="middle" font-weight="700" font-size="4.3" fill="{DK}" letter-spacing="1.1">BU İŞLETME</text>
<g transform="translate(20.5 40.6) scale({59/2608:.6f})" fill="#fff"><path fill-rule="evenodd" d="{LOGO}"/></g>
<rect x="16" y="60.6" width="68" height="10.8" rx="5.4" fill="{DK}"/>
<text x="50" y="67.35" text-anchor="middle" font-weight="700" font-size="3.55" fill="#fff" letter-spacing=".55">UYGULAMASINI KULLANIYOR</text>
<g fill="#fff" opacity=".85"><circle cx="45.5" cy="80" r=".7"/><circle cx="50" cy="80" r=".7"/><circle cx="54.5" cy="80" r=".7"/></g>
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
