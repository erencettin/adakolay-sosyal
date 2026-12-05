# ada'kolay uygulama tanıtım AFİŞİ: A3 dikey (297x420 mm), 3 mm taşma payı. Vektör PDF + PNG önizleme.
import asyncio, base64, os, ast, re, segno
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','afis'); os.makedirs(OUT,exist_ok=True)
PLAY='https://play.google.com/store/apps/details?id=com.adakolay.adakolay'
APPS='https://apps.apple.com/tr/app/adakolay/id6807188880?l=tr'
def qr(u): return segno.make(u,error='m',micro=False).svg_inline(dark='#171412',light='#ffffff',border=0,scale=1,omitsize=True)
gp='data:image/png;base64,'+base64.b64encode(open(f'{D}/rozetler/google-play.png','rb').read()).decode()
ap='data:image/svg+xml;base64,'+base64.b64encode(open(f'{D}/rozetler/app-store.svg','rb').read()).decode()
# ikonlar reels.py içindeki IC sözlüğünden (dosyayı çalıştırmadan okunur)
src=open(f'{D}/reels.py',encoding='utf-8').read()
IC=ast.literal_eval(re.search(r"\nIC=(\{.*?\n\})\n",src,re.S).group(1))
for _k in ('chat','tag'): IC[_k]=IC[_k].replace('#FF5A2D','#171412')
def icon(k,bg,inner=None):
    return f'<div class="ic" style="background:{bg}"><svg viewBox="0 0 80 80">{inner or IC[k]}</svg></div>'
B=3; W,H=297,420
ORG,DK,CR,PE='#FF5A2D','#171412','#FFF8F2','#FFD6C2'
def card(kind,ic,title,tag,items):
    th={'dk':(DK,'#fff',ORG,'#e9e2db',ORG),'cr':('#fff',DK,ORG,'#5a504a',ORG),'or':(ORG,DK,DK,DK,'#fff'),'pe':(PE,DK,ORG,'#5a504a',ORG)}[kind]
    bg,fg,tile,soft,chk=th
    li=''.join(f'<li><i style="background:{chk};color:{bg if chk!="#fff" else ORG}">✓</i><span>{t}</span></li>' for t in items)
    bd='border:.5mm solid rgba(23,20,18,.12);' if kind=='cr' else ''
    return f'''<div class="card" style="background:{bg};color:{fg};{bd}"><div class="ch">{icon(ic,tile)}<div class="tt"><h3>{title}</h3></div></div><ul>{li}</ul></div>'''
cards=[
 card('dk','mega','Bülten','',['Duyuru ve kesintileri gör','Anketlere katıl']),
 card('pe','chat','Topluluk','',['Komşularına soru sor','Fotoğraf ve video paylaş']),
 card('or','ferry','Tarifeler','',['Vapur seferlerini gör','Kalkıştan önce hatırlatıcı kur']),
 card('dk','tag','İlanlar','',['İlan ver, ikinci el al','Satıcıya telefonla ulaş']),
 card('pe','cross','Yerel hizmetler','',['Nöbetçi eczane, veteriner','Berber, usta, çalışma saatleri']),
]
utens='<g fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"><path d="M24 12v20a6 6 0 0 0 12 0V12M30 12v56"/><path d="M54 68V12c-9 6-10 22-10 30h10"/></g>'
soon=f'''<div class="card soon"><div class="stag">YAKINDA</div><div class="srow">{icon('cart',ORG)}<div class="tt"><h3>Online market</h3></div></div><div class="srow">{icon('x',ORG,utens)}<div class="tt"><h3>Online yemek siparişi</h3></div></div></div>'''
def html(bleed=True, fmt='A3'):
    k=1 if fmt=='A3' else 210/297
    b=B if bleed else 0                      # gerçek mm
    PW,PH=round(W*k+2*b,3),round(H*k+2*b,3)  # sayfa (gerçek mm)
    bu=b/k; VW,VH=W+2*bu,H+2*bu              # yerleşim birimi (A3 mm)
    ys=(338,342,346) if fmt=='A3' else (334,337.5,340.5)
    extra='' if fmt=='A3' else '.h2{top:132.5mm!important}.grid{top:157.5mm!important}'
    qb3=f'''<div class="qb" style="left:189mm"><img src="{gp}"><div class="qc">{qr(PLAY)}</div><small>Android için</small></div>
<div class="qb" style="left:240mm"><img src="{ap}" style="height:9.4mm;margin-bottom:3.6mm"><div class="qc">{qr(APPS)}</div><small>iPhone için</small></div>
''' if fmt=='A3' else ''
    qb4=f'''<div class="q4" style="left:{b+112.4}mm;top:{b+244.2}mm"><img src="{gp}" style="height:7mm"><div class="c4">{qr(PLAY)}</div></div>
<div class="q4" style="left:{b+159.2}mm;top:{b+244.2}mm"><img src="{ap}" style="height:6.6mm;margin-bottom:2.4mm"><div class="c4">{qr(APPS)}</div></div>''' if fmt=='A4' else ''
    # yatay hat: tepe katmanları (hero altı) ve alt bant üst kenarı
    def hills(y,amp,ph):
        # 303 genişlikte yumuşak tepeler
        import math
        pts=[(x, y+amp*math.sin((x/297)*2*math.pi*1.6+ph)+amp*.45*math.sin((x/297)*2*math.pi*3.1+ph*2)) for x in range(-3,301,4)]
        return ' '.join(f'{x},{yy:.2f}' for x,yy in pts)
    h1=hills(122,5,0.4); h2=hills(131,5,1.6); h3=hills(139,4,2.7); bt=hills(347,4,0.9)
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{PW}mm {PH}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{PW}mm;height:{PH}mm;overflow:hidden;background:#FFF8F2}}
.pg{{position:absolute;left:0;top:0;width:{PW}mm;height:{PH}mm;overflow:hidden;font-family:'Poppins',sans-serif}}
.bg{{position:absolute;left:0;top:0;width:{PW}mm;height:{PH}mm}}
.c{{position:absolute;left:{b}mm;top:{b}mm;width:{W}mm;height:{H}mm;transform:scale({k});transform-origin:0 0}}
.abs{{position:absolute}}
.appic{{position:absolute;left:218mm;top:46mm;width:48mm;height:48mm;border-radius:11mm;background:#fff;box-shadow:0 2.2mm 0 rgba(23,20,18,.22);display:flex;align-items:center;justify-content:center}}
.appic span{{font-weight:700;font-size:7.8mm;letter-spacing:-.045em;color:{DK}}}.appic b{{color:{ORG}}}
.bub{{position:absolute;width:17mm;height:17mm;border-radius:50%;background:{DK};box-shadow:0 1.2mm 0 rgba(23,20,18,.25);display:flex;align-items:center;justify-content:center}}.bub svg{{width:10.4mm;height:10.4mm}}

.logo{{left:14mm;top:11mm;font-weight:700;font-size:12mm;letter-spacing:-.04em;color:#fff}}.logo b{{color:{DK}}}
.tag{{left:14mm;top:30mm;background:{DK};color:#fff;font-weight:700;font-size:4.8mm;padding:1.6mm 5mm;border-radius:5mm;letter-spacing:.04em}}
h1{{left:14mm;top:40.5mm;font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:31.5mm;line-height:1.08;color:#fff;letter-spacing:.005em}}h1 span{{color:{DK}}}
.lead{{left:14mm;top:102mm;width:200mm;font-family:'DM Sans';font-weight:500;font-size:6.2mm;line-height:1.3;color:#fff;font-weight:600}}
h2{{left:14mm;top:136mm;font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:15mm;color:{DK};letter-spacing:.01em}}h2 span{{color:{ORG}}}
.h2s{{left:14mm;top:141.5mm;font-family:'DM Sans';font-size:5.6mm;color:#5a504a;font-weight:500}}
.grid{{position:absolute;left:14mm;top:159mm;width:269mm;display:grid;grid-template-columns:1fr 1fr;gap:5mm}}
.card{{height:53.5mm;border-radius:6mm;padding:6mm 7mm;position:relative;overflow:hidden}}
.ch{{display:flex;gap:5mm;align-items:center}}.tt{{flex:1}}
.ic{{width:21mm;height:21mm;border-radius:6mm;display:flex;align-items:center;justify-content:center;flex:none}}.ic svg{{width:13.6mm;height:13.6mm}}
h3{{font-weight:700;font-size:9.6mm;letter-spacing:-.02em;line-height:1.1}}
.card p{{font-family:'DM Sans';font-size:5mm;font-weight:600;margin-top:.8mm}}
ul{{list-style:none;margin-top:5.2mm;display:flex;flex-direction:column;gap:2.8mm}}
li{{display:flex;gap:2.6mm;align-items:center;font-family:'DM Sans';font-weight:600;font-size:6mm;line-height:1.2}}
li i{{width:6.2mm;height:6.2mm;border-radius:50%;font-style:normal;font-size:4mm;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none}}
.soon{{background:{CR};border:.7mm dashed {ORG};color:{DK};padding:4mm 6mm}}
.stag{{position:absolute;right:5mm;top:4.5mm;background:{ORG};color:{DK};font-weight:700;font-size:4.4mm;padding:1.2mm 4mm;border-radius:4mm;letter-spacing:.08em}}
.srow{{display:flex;gap:5mm;align-items:center;margin-top:4mm}}.srow:first-of-type{{margin-top:9mm}}
.srow .ic{{width:18mm;height:18mm;border-radius:5.2mm}}.srow .ic svg{{width:12mm;height:12mm}}
.soon p{{color:#5a504a}}.srow h3{{font-size:8mm;white-space:nowrap}}
.cta{{left:14mm;top:357mm;color:#fff}}
.cta h4{{font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:19mm;line-height:1.08;letter-spacing:.005em}}.cta h4 span{{color:{DK}}}
.cta p{{font-family:'DM Sans';font-size:5.8mm;font-weight:600;color:#fff;margin-top:3.5mm;width:150mm;line-height:1.35}}
.qb{{position:absolute;top:351mm;width:40mm}}
.qb img{{height:10mm;display:block;margin:0 auto 3mm}}
.qc{{width:40mm;height:40mm;background:#fff;border-radius:4mm;padding:2.4mm;border:.4mm solid #fff}}.qc svg{{display:block;width:100%;height:100%}}
.q4{{position:absolute;width:38.8mm}}.q4 img{{display:block;margin:0 auto 2mm}}.c4{{width:38.8mm;height:38.8mm;background:#fff;border-radius:3.4mm;padding:2.4mm}}{extra}.c4 svg{{display:block;width:100%;height:100%}}
.qb small{{display:block;text-align:center;color:#fff;font-family:'DM Sans';font-size:4.6mm;font-weight:700;margin-top:2.2mm}}
</style></head><body><div class="pg">
<svg class="bg" viewBox="{-bu} {-bu} {VW} {VH}" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><defs>
<linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6B3B"/><stop offset="1" stop-color="#FF4A1C"/></linearGradient>
<linearGradient id="g2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6B3B"/><stop offset="1" stop-color="#FF4A1C"/></linearGradient></defs>
<rect x="{-bu}" y="{-bu}" width="{VW}" height="{VH}" fill="#FFF8F2"/>
<rect x="{-bu}" y="{-bu}" width="{VW}" height="{131+bu}" fill="#FFC9AE"/>
<rect x="{-bu}" y="{-bu}" width="{VW}" height="{127.5+bu}" fill="#FF8A5C"/>
<rect x="{-bu}" y="{-bu}" width="{VW}" height="{124+bu}" fill="url(#g1)"/>
<circle cx="242" cy="70" r="48" fill="#fff" opacity=".10"/><circle cx="242" cy="70" r="39" fill="none" stroke="#fff" stroke-width=".5" opacity=".55"/><circle cx="242" cy="70" r="48" fill="none" stroke="#fff" stroke-width=".4" opacity=".3"/>
<rect x="{-bu}" y="{ys[0]}" width="{VW}" height="{VH}" fill="#FFC9AE"/>
<rect x="{-bu}" y="{ys[1]}" width="{VW}" height="{VH}" fill="#FF8A5C"/>
<rect x="{-bu}" y="{ys[2]}" width="{VW}" height="{VH}" fill="url(#g2)"/>
</svg>
<div class="c">
<div class="appic"><span>ada<b>'kolay</b></span></div><div class="bub" style="left:233.50mm;top:22.50mm"><svg viewBox="0 0 80 80">{IC["mega"]}</svg></div><div class="bub" style="left:263.99mm;top:37.18mm"><svg viewBox="0 0 80 80">{IC["chat"]}</svg></div><div class="bub" style="left:271.52mm;top:70.18mm"><svg viewBox="0 0 80 80">{IC["ferry"]}</svg></div><div class="bub" style="left:250.42mm;top:96.64mm"><svg viewBox="0 0 80 80">{IC["tag"]}</svg></div><div class="bub" style="left:216.58mm;top:96.64mm"><svg viewBox="0 0 80 80">{IC["cross"]}</svg></div><div class="bub" style="left:195.48mm;top:70.18mm"><svg viewBox="0 0 80 80">{IC["cart"]}</svg></div><div class="bub" style="left:203.01mm;top:37.18mm"><svg viewBox="0 0 80 80">{utens}</svg></div>
<div class="abs logo">ada<b>'kolay</b></div>
<div class="abs tag">ADA'KOLAY UYGULAMASI</div>
<h1 class="abs">Adada hayat<br><span>artık kolay.</span></h1>
<h2 class="abs">Neler <span>yapabilirsin?</span></h2>
<div class="grid">{''.join(cards)}{soon}</div>
<div class="abs cta"><h4>Kamerayı okut,<br><span>hemen indir.</span></h4></div>
{qb3}
</div>{qb4}</div></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for fmt,(w,h) in {'A3':(297,420),'A4':(210,297)}.items():
            pg=await b.new_page()
            await pg.set_content(html(True,fmt)); await pg.wait_for_timeout(700)
            await pg.pdf(path=f'{OUT}/adakolay-afis-{fmt}-baski.pdf',width=f'{w+2*B}mm',height=f'{h+2*B}mm',print_background=True)
            px=lambda mm:round(mm/25.4*96)
            pv=await b.new_page(viewport={'width':px(w),'height':px(h)},device_scale_factor=2 if fmt=='A3' else 3)
            await pv.set_content(html(False,fmt)); await pv.wait_for_timeout(700)
            await pv.screenshot(path=f'{OUT}/adakolay-afis-{fmt}-onizleme.png')
        await b.close()
asyncio.run(main())
