# İşletme vitrin stickeri: "Bu işletme ada'kolay uygulamasını kullanıyor". YUVARLAK, çap 100 mm, 3 mm taşma payı.
# Çıktı: ../sticker/adakolay-sticker-isletme-baski.pdf, -kesim-cizgisi.pdf, -onizleme.png
import asyncio, os, base64, segno
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','sticker'); os.makedirs(OUT,exist_ok=True)
LOGO=open(os.path.join(D,'logo_beyaz.svgpath')).read().split('\n',1)[1]
PLAY='https://play.google.com/store/apps/details?id=com.adakolay.adakolay'
APPS='https://apps.apple.com/tr/app/adakolay/id6807188880?l=tr'
def qrs(u,x,y,sz):
    return segno.make(u,error='m',micro=False).svg_inline(dark='#171412',light='#ffffff',border=0,scale=1,omitsize=True).replace('<svg ',f'<svg x="{x}" y="{y}" width="{sz}" height="{sz}" ',1)
gp='data:image/png;base64,'+base64.b64encode(open(f'{D}/rozetler/google-play.png','rb').read()).decode()
ap='data:image/svg+xml;base64,'+base64.b64encode(open(f'{D}/rozetler/app-store.svg','rb').read()).decode()
B=3; S=100; ORG,DK='#FF5A2D','#171412'
import json
LG=json.load(open(os.path.join(D,'logo_ayri.json')))
THEMES={
 # açık: uygulama ikonu gibi beyaz zemin, siyah "ada" + turuncu "'kolay"
 'acik':dict(bg='#FFFFFF',edge='#FF5A2D',edge2='#FFD6C2',txt=DK,ada=DK,kol=ORG,pill=DK,pilltxt='#FFFFFF',badge=ORG,tick='#FFFFFF'),
 # koyu: siyah zemin, beyaz "ada" + turuncu "'kolay"
 'koyu':dict(bg=DK,edge='#FF5A2D',edge2='#3a302a',txt='#FFFFFF',ada='#FFFFFF',kol=ORG,pill=ORG,pilltxt=DK,badge=ORG,tick='#FFFFFF'),
}
def html(bleed=True,th='acik'):
    t=THEMES[th]; b=B if bleed else 0; W=S+2*b; sw=2*B if bleed else 0
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {W}mm;margin:0}}*{{margin:0;padding:0}}html,body{{width:{W}mm;height:{W}mm;background:transparent;overflow:hidden}}
svg{{display:block;font-family:'Poppins',sans-serif}}</style></head><body>
<svg width="{W}mm" height="{W}mm" viewBox="{-b} {-b} {W} {W}" xmlns="http://www.w3.org/2000/svg">
<circle cx="50" cy="50" r="50" fill="{t['bg']}" stroke="{t['bg']}" stroke-width="{sw}"/>
<circle cx="50" cy="50" r="47.4" fill="none" stroke="{t['edge']}" stroke-width=".9"/>
<circle cx="50" cy="50" r="45.4" fill="none" stroke="{t['edge2']}" stroke-width=".35"/>
<circle cx="50" cy="19.5" r="6.2" fill="{t['badge']}"/>
<path d="M46.9 19.7l2.3 2.3 4-4.6" fill="none" stroke="{t['tick']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="50" y="35" text-anchor="middle" font-weight="700" font-size="4.3" fill="{t['txt']}" letter-spacing="1.1">BU İŞLETME</text>
<g transform="translate(20.5 40.6) scale({59/LG['w']:.6f})"><path fill-rule="evenodd" fill="{t['ada']}" d="{LG['ada']}"/><path fill-rule="evenodd" fill="{t['kol']}" d="{LG['kolay']}"/></g>
<rect x="16" y="62" width="68" height="10.8" rx="5.4" fill="{t['pill']}"/>
<text x="50" y="68.75" text-anchor="middle" font-weight="700" font-size="3.55" fill="{t['pilltxt']}" letter-spacing=".55">UYGULAMASINI KULLANIYOR</text>
</svg></body></html>'''
def html_t(bleed=True):
    b=B if bleed else 0; W=S+2*b; sw=2*B if bleed else 0
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{W}mm {W}mm;margin:0}}*{{margin:0;padding:0}}html,body{{width:{W}mm;height:{W}mm;background:transparent;overflow:hidden}}
svg{{display:block;font-family:'Poppins',sans-serif}}</style></head><body>
<svg width="{W}mm" height="{W}mm" viewBox="{-b} {-b} {W} {W}" xmlns="http://www.w3.org/2000/svg">
<defs><path id="ta" d="M 9.7 50 A 40.3 40.3 0 0 1 90.3 50"/><path id="ba" d="M 6.2 50 A 43.8 43.8 0 0 0 93.8 50"/></defs>
<circle cx="50" cy="50" r="50" fill="{ORG}" stroke="{ORG}" stroke-width="{sw}"/>
<circle cx="50" cy="50" r="47.6" fill="none" stroke="#FFD6C2" stroke-width=".6"/>
<circle cx="50" cy="50" r="36.4" fill="#FFD6C2"/><circle cx="50" cy="50" r="34.8" fill="#FFF8F2"/>
<circle cx="50" cy="27" r="3.7" fill="{ORG}"/><path d="M48.2 27.1l1.4 1.4 2.5-2.9" fill="none" stroke="#fff" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(28 33.3) scale({44/LG['w']:.6f})"><path fill-rule="evenodd" fill="{DK}" d="{LG['ada']}"/><path fill-rule="evenodd" fill="{ORG}" d="{LG['kolay']}"/></g>
<rect x="26.5" y="48" width="22" height="22" rx="2.6" fill="#fff" stroke="#FFD6C2" stroke-width=".5"/>{qrs(PLAY,27.7,49.2,19.6)}
<rect x="51.5" y="48" width="22" height="22" rx="2.6" fill="#fff" stroke="#FFD6C2" stroke-width=".5"/>{qrs(APPS,52.7,49.2,19.6)}
<image href="{gp}" x="29.2" y="72.4" width="16.6" height="4.9" preserveAspectRatio="xMidYMid meet"/>
<image href="{ap}" x="54.4" y="72.4" width="16.6" height="4.9" preserveAspectRatio="xMidYMid meet"/>
<text font-weight="900" font-size="5" fill="#fff" letter-spacing="1.4" text-anchor="middle"><textPath href="#ta" startOffset="50%">BU İŞLETME</textPath></text>
<text font-weight="900" font-size="5" fill="#fff" letter-spacing="1.1" text-anchor="middle"><textPath href="#ba" startOffset="50%">UYGULAMASINI KULLANIYOR</textPath></text>
</svg></body></html>'''
def cut():
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:{S}mm {S}mm;margin:0}}html,body{{margin:0;width:{S}mm;height:{S-.1}mm;overflow:hidden}}svg{{display:block}}</style></head><body>
<svg xmlns="http://www.w3.org/2000/svg" width="{S}mm" height="{S}mm" viewBox="0 0 {S} {S}"><circle cx="50" cy="50" r="49.9" fill="none" stroke="#FF00FF" stroke-width=".25"/></svg></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for th,nm in (('turuncu','isletme-turuncu'),):
            await pg.set_content(html_t(True)); await pg.wait_for_timeout(600)
            await pg.pdf(path=f'{OUT}/adakolay-sticker-{nm}-baski.pdf',width=f'{S+2*B}mm',height=f'{S+2*B}mm',print_background=True)
            px=lambda mm:round(mm/25.4*96)
            pv=await b.new_page(viewport={'width':px(S),'height':px(S)},device_scale_factor=6.25)
            await pv.set_content(html_t(False)); await pv.wait_for_timeout(600)
            await pv.screenshot(path=f'{OUT}/adakolay-sticker-{nm}-onizleme.png',omit_background=True)
        await pg.set_content(cut()); await pg.pdf(path=f'{OUT}/adakolay-sticker-isletme-kesim-cizgisi.pdf',width=f'{S}mm',height=f'{S}mm',print_background=True)
        await b.close()
asyncio.run(main())
