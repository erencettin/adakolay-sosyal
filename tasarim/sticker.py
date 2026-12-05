# ada'kolay uygulaması tanıtım stickeri (baskı için). 80x110 mm kemer (arch) şekilli, 3 mm taşma payı.
# Çıktı: ../sticker/adakolay-sticker-baski.pdf (vektör, taşma payı dahil), -kesim.pdf (kesim çizgisi), -onizleme.png
import asyncio, base64, os, segno
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','sticker'); os.makedirs(OUT,exist_ok=True)
PLAY='https://play.google.com/store/apps/details?id=com.adakolay.adakolay'
APPS='https://apps.apple.com/tr/app/adakolay/id6807188880?l=tr'
def qr(u): return segno.make(u,error='m',micro=False).svg_inline(dark='#171412',light='#ffffff',border=0,scale=1,omitsize=True)
gp='data:image/png;base64,'+base64.b64encode(open(f'{D}/rozetler/google-play.png','rb').read()).decode()
ap='data:image/svg+xml;base64,'+base64.b64encode(open(f'{D}/rozetler/app-store.svg','rb').read()).decode()
B=3  # taşma payı mm
def html(bleed=True,shape_only=False):
    b=B if bleed else 0
    W,H=80+2*b,110+2*b
    R1,R2=40+b,8+b
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {H}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}mm;height:{H}mm;background:transparent}}
.art{{position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;background:#171412;border-radius:{R1}mm {R1}mm {R2}mm {R2}mm;overflow:hidden;font-family:'Poppins',sans-serif;color:#fff}}
.c{{position:absolute;left:{b}mm;top:{b}mm;width:80mm;height:110mm}}
.sun{{position:absolute;left:{b+61}mm;top:{b+46}mm;width:12mm;height:12mm;border-radius:50%;background:#FF5A2D}}
.frame{{position:absolute;left:{b+2.4}mm;top:{b+2.4}mm;width:{80-4.8}mm;height:{110-4.8}mm;border:.45mm solid #FF5A2D;border-radius:37.6mm 37.6mm 5.6mm 5.6mm;opacity:.85}}
.sun2{{position:absolute;left:-22mm;top:36mm;width:44mm;height:44mm;border-radius:50%;background:#241c18}}
.logo{{position:absolute;top:10.5mm;left:0;right:0;text-align:center;font-weight:700;font-size:6.6mm;letter-spacing:-.04em}}.logo b{{color:#FF5A2D}}
.logo.on{{}}
h1{{position:absolute;top:21mm;left:0;right:0;text-align:center;font-weight:700;font-size:6.3mm;line-height:1.14;letter-spacing:-.03em}}h1 span{{color:#FF5A2D}}
.sub{{position:absolute;top:40.5mm;left:7mm;right:7mm;text-align:center;font-size:2.55mm;line-height:1.5;color:#e9e2db;font-weight:500}}
.sub i{{color:#FF5A2D;font-style:normal;padding:0 .8mm}}
.panel{{position:absolute;left:5.5mm;right:5.5mm;top:53mm;bottom:5mm;background:#F8F5F2;border-radius:6mm;padding:3.6mm 3mm 0;display:flex;gap:2.2mm;flex-wrap:wrap;align-content:flex-start}}
.col{{width:calc(50% - 1.1mm);display:flex;flex-direction:column;align-items:center;gap:2.1mm}}
.col img{{height:7.4mm;display:block}}
.card{{width:28.4mm;height:28.4mm;background:#fff;border:.35mm solid #171412;border-radius:3mm;padding:1.6mm}}
.card svg{{display:block;width:100%;height:100%}}
.cap{{width:100%;text-align:center;font-size:2.7mm;font-weight:700;color:#171412;margin-top:.4mm;letter-spacing:-.01em}}.cap b{{color:#FF5A2D}}
.wave{{position:absolute;left:0;right:0;bottom:0;height:5mm}}
</style></head><body><div class="art"><div class="sun2"></div><div class="frame"></div><div class="sun"></div>
<div class="c">
<div class="logo">ada<b>'kolay</b></div>
<h1>Adanın her şeyi<br><span>tek uygulamada.</span></h1>
<div class="sub">Bülten<i>•</i>Topluluk<i>•</i>Tarifeler<br>İlanlar<i>•</i>Yerel hizmetler</div>
<div class="panel">
<div class="col"><img src="{gp}"><div class="card">{qr(PLAY)}</div></div>
<div class="col"><img src="{ap}" style="height:7.0mm;margin-top:.2mm"><div class="card">{qr(APPS)}</div></div>
<div class="cap">Kamerayı okut, <b>hemen indir.</b></div>
</div></div></div></body></html>'''
def cut():
    return '''<!doctype html><html><head><meta charset="utf-8"><style>@page{size:80mm 110mm;margin:0}html,body{margin:0;width:80mm;height:110mm}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="80mm" height="110mm" viewBox="0 0 80 110"><path d="M0 40 A40 40 0 0 1 80 40 L80 102 A8 8 0 0 1 72 110 L8 110 A8 8 0 0 1 0 102 Z" fill="none" stroke="#FF00FF" stroke-width=".25"/></svg></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.set_content(html(True)); await pg.wait_for_timeout(500)
        await pg.pdf(path=f'{OUT}/adakolay-sticker-baski.pdf',width=f'{80+2*B}mm',height=f'{110+2*B}mm',print_background=True)
        await pg.set_content(cut()); await pg.pdf(path=f'{OUT}/adakolay-sticker-kesim-cizgisi.pdf',width='80mm',height='110mm',print_background=True)
        # önizleme: kesilmiş şekil, şeffaf zemin, ~600 dpi
        px=lambda mm:round(mm/25.4*96)
        pv=await b.new_page(viewport={'width':px(80),'height':px(110)},device_scale_factor=6.25)
        await pv.set_content(html(False)); await pv.wait_for_timeout(500)
        await pv.screenshot(path=f'{OUT}/adakolay-sticker-onizleme.png',omit_background=True)
        await b.close()
asyncio.run(main())
