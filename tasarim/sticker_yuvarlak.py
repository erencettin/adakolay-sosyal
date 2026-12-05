# ada'kolay uygulaması tanıtım stickeri: YUVARLAK, çap 100 mm, 3 mm taşma payı (baskı sayfası 106 mm).
# Çıktı: ../sticker/adakolay-sticker-yuvarlak-baski.pdf, -kesim-cizgisi.pdf, -onizleme.png
import asyncio, base64, os, segno
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','sticker'); os.makedirs(OUT,exist_ok=True)
PLAY='https://play.google.com/store/apps/details?id=com.adakolay.adakolay'
APPS='https://apps.apple.com/tr/app/adakolay/id6807188880?l=tr'
def qr(u): return segno.make(u,error='m',micro=False).svg_inline(dark='#171412',light='#ffffff',border=0,scale=1,omitsize=True)
gp='data:image/png;base64,'+base64.b64encode(open(f'{D}/rozetler/google-play.png','rb').read()).decode()
ap='data:image/svg+xml;base64,'+base64.b64encode(open(f'{D}/rozetler/app-store.svg','rb').read()).decode()
IC={'cart':'<path d="M8 14h12l8 36h32l8-26H24" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="62" r="5" fill="#fff"/><circle cx="56" cy="62" r="5" fill="#fff"/>'}
UT='<g fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"><path d="M24 12v20a6 6 0 0 0 12 0V12M30 12v56"/><path d="M54 68V12c-9 6-10 22-10 30h10"/></g>'
B=3; S=100
def html(bleed=True):
    b=B if bleed else 0; W=S+2*b; sw=2*B if bleed else 0
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {W}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}mm;height:{W}mm;background:transparent;overflow:hidden}}
.art{{position:absolute;left:0;top:0;width:{W}mm;height:{W}mm;font-family:'Poppins',sans-serif;color:#fff}}
.bg{{position:absolute;left:0;top:0;width:{W}mm;height:{W}mm}}
.c{{position:absolute;left:{b}mm;top:{b}mm;width:{S}mm;height:{S}mm}}
.t{{position:absolute;left:0;right:0;text-align:center}}
.logo{{top:9.2mm;font-weight:700;font-size:6.2mm;letter-spacing:-.04em}}.logo b{{color:#171412}}
h1{{top:17.6mm;font-weight:700;font-size:5.5mm;line-height:1.14;letter-spacing:-.03em}}h1 span{{color:#171412}}
.sub{{top:31.8mm;font-size:2.4mm;line-height:1.5;color:#fff;font-weight:600}}.sub i{{color:#171412;font-style:normal;padding:0 .7mm}}
.soon{{position:absolute;top:40.8mm;left:0;right:0;display:flex;justify-content:center;gap:2.6mm}}
.chip{{display:flex;align-items:center;gap:1.8mm;border-radius:3.2mm;padding:0 3mm 0 1.2mm;height:8.4mm;color:#fff;white-space:nowrap;background:#171412}}
.chip em{{display:flex;align-items:center;justify-content:center;width:6mm;height:6mm;border-radius:50%;background:#FF5A2D}}.chip em svg{{width:3.6mm;height:3.6mm}}
.chip span{{display:flex;flex-direction:column;line-height:1.2}}.chip strong{{font-size:2.55mm;font-weight:700;letter-spacing:-.01em}}.chip small{{font-size:1.65mm;font-weight:700;letter-spacing:.2em;color:#FF5A2D;text-transform:uppercase}}
.badge{{position:absolute;top:51.6mm}}
.badge img{{height:6.1mm;display:block}}
.card{{position:absolute;top:59mm;width:24mm;height:24mm;background:#fff;border:.3mm solid #171412;border-radius:2.6mm;padding:1.4mm}}
.card svg{{display:block;width:100%;height:100%}}
.cap{{top:85.2mm;font-size:2.55mm;font-weight:700;color:#171412;letter-spacing:-.01em}}.cap b{{color:#FF5A2D}}
</style></head><body><div class="art">
<svg class="bg" viewBox="{-b} {-b} {W} {W}" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="k"><circle cx="50" cy="50" r="50"/></clipPath><clipPath id="k2"><circle cx="50" cy="50" r="45.4"/></clipPath></defs>
<defs><linearGradient id="og" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6A38"/><stop offset="1" stop-color="#FF4A1A"/></linearGradient><clipPath id="top"><rect x="0" y="0" width="100" height="49.6"/></clipPath><clipPath id="bot"><rect x="0" y="49.6" width="100" height="60"/></clipPath></defs>
<circle cx="50" cy="50" r="50" fill="url(#og)" stroke="#FF5A2D" stroke-width="{sw}"/>
<g clip-path="url(#k2)"><rect x="0" y="49.6" width="100" height="60" fill="#F8F5F2"/></g>
<circle cx="50" cy="50" r="47.6" fill="none" stroke="#fff" stroke-width=".45" opacity=".7" clip-path="url(#top)"/>
<circle cx="50" cy="50" r="47.6" fill="none" stroke="#fff" stroke-width=".45" opacity=".7" clip-path="url(#bot)"/>
</svg>
<div class="c">
<div class="t logo">ada<b>'kolay</b></div>
<h1 class="t">Adanın her şeyi<br><span>tek uygulamada.</span></h1>
<div class="t sub">Bülten<i>•</i>Topluluk<i>•</i>Tarifeler<br>İlanlar<i>•</i>Yerel hizmetler</div>
<div class="soon"><div class="chip"><em><svg viewBox="0 0 80 80">{IC['cart']}</svg></em><span><strong>Market siparişi</strong><small>Yakında</small></span></div><div class="chip"><em><svg viewBox="0 0 80 80">{UT}</svg></em><span><strong>Yemek siparişi</strong><small>Yakında</small></span></div></div>
<div class="badge" style="left:25.2mm"><img src="{gp}"></div>
<div class="badge" style="left:52.6mm;top:51.8mm"><img src="{ap}" style="height:5.8mm"></div>
<div class="card" style="left:24mm">{qr(PLAY)}</div><div class="card" style="left:52mm">{qr(APPS)}</div>
<div class="t cap">Kamerayı okut, <b>hemen indir.</b></div>
</div></div></body></html>'''
def cut():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:{S}mm {S}mm;margin:0}}html,body{{margin:0;width:{S}mm;height:{S-.1}mm;overflow:hidden}}svg{{display:block}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="{S}mm" height="{S}mm" viewBox="0 0 {S} {S}"><circle cx="50" cy="50" r="49.9" fill="none" stroke="#FF00FF" stroke-width=".25"/></svg></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.set_content(html(True)); await pg.wait_for_timeout(500)
        await pg.pdf(path=f'{OUT}/adakolay-sticker-yuvarlak-baski.pdf',width=f'{S+2*B}mm',height=f'{S+2*B}mm',print_background=True)
        await pg.set_content(cut()); await pg.pdf(path=f'{OUT}/adakolay-sticker-yuvarlak-kesim-cizgisi.pdf',width=f'{S}mm',height=f'{S}mm',print_background=True)
        px=lambda mm:round(mm/25.4*96)
        pv=await b.new_page(viewport={'width':px(S),'height':px(S)},device_scale_factor=6.25)
        await pv.set_content(html(False)); await pv.wait_for_timeout(500)
        await pv.screenshot(path=f'{OUT}/adakolay-sticker-yuvarlak-onizleme.png',omit_background=True)
        await b.close()
asyncio.run(main())
