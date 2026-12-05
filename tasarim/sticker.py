# ada'kolay uygulaması tanıtım stickeri (baskı için). 80x110 mm: üstü kemer, altı dalga kenarlı kesim; 3 mm taşma payı.
# Çıktı: ../sticker/adakolay-sticker-baski.pdf (vektör, taşma payı dahil), -kesim-cizgisi.pdf, -onizleme.png
import asyncio, base64, os, segno
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','sticker'); os.makedirs(OUT,exist_ok=True)
PLAY='https://play.google.com/store/apps/details?id=com.adakolay.adakolay'
APPS='https://apps.apple.com/tr/app/adakolay/id6807188880?l=tr'
def qr(u): return segno.make(u,error='m',micro=False).svg_inline(dark='#171412',light='#ffffff',border=0,scale=1,omitsize=True)
gp='data:image/png;base64,'+base64.b64encode(open(f'{D}/rozetler/google-play.png','rb').read()).decode()
ap='data:image/svg+xml;base64,'+base64.b64encode(open(f'{D}/rozetler/app-store.svg','rb').read()).decode()
B=3  # taşma payı mm
def shape(inset=0.0, w=80.0, base=106.2, n=4, amp=3.4):
    """Kemer üst + dalgalı alt kenar. inset: kenardan içeri mm (çerçeve çizgisi için)."""
    x0,x1=inset,w-inset; r=(x1-x0)/2; yb=base-inset; step=(x1-x0)/n
    d=f'M{x0:.3f} {40:.3f} A{r:.3f} {r:.3f} 0 0 1 {x1:.3f} 40 L{x1:.3f} {yb:.3f} '
    # sağdan sola dalga: alternatif tepe/çukur
    x=x1; sgn=-1
    d+=f'Q{x-step/2:.3f} {yb+sgn*amp:.3f} {x-step:.3f} {yb:.3f} '; x-=step
    for _ in range(n-1): d+=f'T{x-step:.3f} {yb:.3f} '; x-=step
    return d+'Z'
def html(bleed=True):
    b=B if bleed else 0
    W,H=80+2*b,110+2*b
    sw=2*B if bleed else 0
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {H}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}mm;height:{H}mm;background:transparent}}
.art{{position:absolute;left:0;top:0;width:{W}mm;height:{H}mm;font-family:'Poppins',sans-serif;color:#fff}}
.bg{{position:absolute;left:0;top:0;width:{W}mm;height:{H}mm}}
.c{{position:absolute;left:{b}mm;top:{b}mm;width:80mm;height:110mm}}
.logo{{position:absolute;top:10.2mm;left:0;right:0;text-align:center;font-weight:700;font-size:6.6mm;letter-spacing:-.04em}}.logo b{{color:#FF5A2D}}
h1{{position:absolute;top:20.5mm;left:0;right:0;text-align:center;font-weight:700;font-size:6.3mm;line-height:1.14;letter-spacing:-.03em}}h1 span{{color:#FF5A2D}}
.sub{{position:absolute;top:37.6mm;left:7mm;right:7mm;text-align:center;font-size:2.55mm;line-height:1.5;color:#e9e2db;font-weight:500}}
.sub i{{color:#FF5A2D;font-style:normal;padding:0 .8mm}}
.soon{{position:absolute;top:47.2mm;left:0;right:0;display:flex;justify-content:center}}
.soon div{{display:flex;align-items:center;gap:1.8mm;border:.3mm solid #FF5A2D;border-radius:5mm;padding:.7mm 3mm .7mm .8mm;font-size:2.45mm;font-weight:600;color:#fff}}
.soon b{{background:#FF5A2D;color:#171412;border-radius:4mm;padding:.8mm 2.2mm;font-size:2.2mm;font-weight:700;letter-spacing:.06em;text-transform:uppercase}}
.soon i{{color:#FF5A2D;font-style:normal;padding:0 .6mm}}
.panel{{position:absolute;left:6mm;right:6mm;top:55.2mm;height:46.5mm;background:#F8F5F2;border-radius:5.5mm;padding:3.2mm 3mm 0;display:flex;gap:2mm;flex-wrap:wrap;align-content:flex-start}}
.col{{width:calc(50% - 1mm);display:flex;flex-direction:column;align-items:center;gap:1.9mm}}
.col img{{height:7.2mm;display:block}}
.card{{width:26.6mm;height:26.6mm;background:#fff;border:.35mm solid #171412;border-radius:2.8mm;padding:1.5mm}}
.card svg{{display:block;width:100%;height:100%}}
.cap{{width:100%;text-align:center;font-size:2.6mm;font-weight:700;color:#171412;margin-top:.3mm;letter-spacing:-.01em}}.cap b{{color:#FF5A2D}}
</style></head><body><div class="art">
<svg class="bg" viewBox="{-b} {-b} {W} {H}" xmlns="http://www.w3.org/2000/svg"><path d="{shape()}" fill="#171412" stroke="#171412" stroke-width="{sw}" stroke-linejoin="round"/>
<path d="{shape(2.4)}" fill="none" stroke="#FF5A2D" stroke-width=".45" opacity=".9"/></svg>
<div class="c">
<div class="logo">ada<b>'kolay</b></div>
<h1>Adanın her şeyi<br><span>tek uygulamada.</span></h1>
<div class="sub">Bülten<i>•</i>Topluluk<i>•</i>Tarifeler<br>İlanlar<i>•</i>Yerel hizmetler</div>
<div class="soon"><div><b>Yakında</b>Online market<i>•</i>Online yemek siparişi</div></div>
<div class="panel">
<div class="col"><img src="{gp}"><div class="card">{qr(PLAY)}</div></div>
<div class="col"><img src="{ap}" style="height:6.8mm;margin-top:.2mm"><div class="card">{qr(APPS)}</div></div>
<div class="cap">Kamerayı okut, <b>hemen indir.</b></div>
</div></div></div></body></html>'''
def cut():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:80mm 110mm;margin:0}}html,body{{margin:0;width:80mm;height:109.9mm;overflow:hidden}}svg{{display:block}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="80mm" height="110mm" viewBox="0 0 80 110"><path d="{shape()}" fill="none" stroke="#FF00FF" stroke-width=".25"/></svg></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.set_content(html(True)); await pg.wait_for_timeout(500)
        await pg.pdf(path=f'{OUT}/adakolay-sticker-baski.pdf',width=f'{80+2*B}mm',height=f'{110+2*B}mm',print_background=True)
        await pg.set_content(cut()); await pg.pdf(path=f'{OUT}/adakolay-sticker-kesim-cizgisi.pdf',width='80mm',height='110mm',print_background=True)
        px=lambda mm:round(mm/25.4*96)
        pv=await b.new_page(viewport={'width':px(80),'height':px(110)},device_scale_factor=6.25)
        await pv.set_content(html(False)); await pv.wait_for_timeout(500)
        await pv.screenshot(path=f'{OUT}/adakolay-sticker-onizleme.png',omit_background=True)
        await b.close()
asyncio.run(main())
