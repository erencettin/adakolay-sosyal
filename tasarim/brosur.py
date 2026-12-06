# ada'kolay ESNAF BROŞÜRÜ: A4 dikey, ön + arka (2 sayfalık PDF), 3 mm taşma payı.
# Ön: uygulamada online sipariş (yemek/market) – nasıl katılırsın, ne veriyoruz. Arka: ada'kolay POS.
# Çıktı: ../brosur/adakolay-esnaf-brosur-baski.pdf, -on-onizleme.png, -arka-onizleme.png
import asyncio, os, ast, re, segno
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','brosur'); os.makedirs(OUT,exist_ok=True)
BASVURU='https://partner.adakolay.com/basvuru'
POS='https://pos.adakolay.com'
ORG,DK,CR,PE='#FF5A2D','#171412','#FFF8F2','#FFD6C2'
A5=os.environ.get('A5')=='1'; SC=148/210 if A5 else 1.0   # A5: A4 tasarımı 0.7048 oranında küçültülür (yazılar ~8 pt altına inmez)
B=3/SC; W,H=210,297; SFX='-a5' if A5 else ''
def qr(u): return segno.make(u,error='m',micro=False).svg_inline(dark=DK,light='#ffffff',border=0,scale=1,omitsize=True)
src=open(f'{D}/reels.py',encoding='utf-8').read()
IC=ast.literal_eval(re.search(r"\nIC=(\{.*?\n\})\n",src,re.S).group(1))
S='fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
UT=f'<g {S}><path d="M24 12v20a6 6 0 0 0 12 0V12M30 12v56"/><path d="M54 68V12c-9 6-10 22-10 30h10"/></g>'
CUP=f'<g {S}><path d="M14 30h40v16a14 14 0 0 1-14 14H28a14 14 0 0 1-14-14z"/><path d="M54 34h5a8 8 0 0 1 0 16h-5"/><path d="M26 12v8M40 12v8"/></g>'
QRI=f'<g {S}><rect x="12" y="12" width="22" height="22" rx="3"/><rect x="46" y="12" width="22" height="22" rx="3"/><rect x="12" y="46" width="22" height="22" rx="3"/><path d="M46 48h8v8M68 46v22H54M46 68h2"/></g>'
PHN=f'<g {S}><rect x="22" y="8" width="36" height="64" rx="8"/><path d="M34 62h12"/></g>'
BAR=f'<g {S}><path d="M16 66V44M34 66V30M52 66V48M68 66V16"/></g>'
SHIELD=f'<g {S}><path d="M40 10 64 20v18c0 16-10 26-24 32C26 64 16 54 16 38V20z"/><path d="M29 40l8 8 15-16"/></g>'
BIKE=f'<g {S}><circle cx="20" cy="54" r="10"/><circle cx="60" cy="54" r="10"/><path d="M20 54l12-24h16l12 24M32 30h-8M44 54l-8-24"/></g>'
CHAT=IC['chat'].replace('#FF5A2D',DK); TAG=IC['tag'].replace('#FF5A2D',DK)
def ic(inner,bg=ORG,sz=14):
    return f'<div class="ic" style="background:{bg};width:{sz}mm;height:{sz}mm"><svg viewBox="0 0 80 80">{inner}</svg></div>'
CSS=f'''
*{{box-sizing:border-box;margin:0;padding:0}}
.pg{{position:relative;width:{W+2*B}mm;height:{H+2*B}mm;overflow:hidden;font-family:'Poppins',sans-serif;break-after:page;page-break-after:always}}
.pg:last-child{{break-after:auto;page-break-after:auto}}
.c{{position:absolute;left:var(--b);top:var(--b);width:{W}mm;height:{H}mm}}
.abs{{position:absolute}}
.logo{{font-weight:700;font-size:9mm;letter-spacing:-.04em;color:#fff;line-height:1}}.logo b{{color:{DK}}}.d .logo b{{color:{ORG}}}
.tag{{background:{DK};color:#fff;font-weight:700;font-size:3.5mm;padding:1.3mm 4mm;border-radius:4mm;letter-spacing:.05em;white-space:nowrap}}
.tag.o{{background:{ORG};color:{DK}}}
h1{{font-family:'Anton';font-weight:400;text-transform:uppercase;line-height:1.06;letter-spacing:.005em;color:#fff}}
h1 span{{color:{DK}}}.d h1 span,h1 .o{{color:{ORG}}}
.lead{{font-family:'DM Sans';font-weight:600;font-size:4.6mm;line-height:1.32;color:#fff}}
h2{{font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:10.5mm;color:{DK};letter-spacing:.01em;line-height:1}}h2 span{{color:{ORG}}}
.grid{{position:absolute;left:14mm;width:182mm;display:grid;grid-template-columns:1fr 1fr;gap:4mm}}
.card{{border-radius:5mm;padding:4.2mm 5mm;display:flex;gap:4mm;align-items:center;height:var(--h)}}
.card.pe{{background:#fff;border:.4mm solid {PE}}}.card.dk{{background:{DK};color:#fff}}.card.or{{background:{ORG};color:{DK}}}.card.cr{{background:#fff;border:.4mm solid {PE}}}
.card h3{{font-weight:700;font-size:5.3mm;letter-spacing:-.02em;line-height:1.12}}
.card p{{font-family:'DM Sans';font-weight:600;font-size:4mm;line-height:1.28;margin-top:.8mm;opacity:.9}}
.num{{font-family:'Anton';font-size:15mm;line-height:1;color:{ORG};width:11mm;text-align:center;flex:none}}.dk .num{{color:{ORG}}}.or .num{{color:#fff}}
.ic{{border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}}.ic svg{{width:62%;height:62%}}
.steps{{display:flex;flex-direction:column;gap:3.8mm}}.rail{{position:absolute;left:6.4mm;top:8mm;bottom:8mm;border-left:.9mm solid {PE}}}
.step{{display:flex;gap:6mm;align-items:center;position:relative}}.step h3{{font-weight:700;font-size:5.6mm;letter-spacing:-.02em;line-height:1.1;color:{DK}}}.step p{{font-family:'DM Sans';font-weight:600;font-size:4.3mm;color:#5a504a;margin-top:.6mm}}
.sn{{width:13.4mm;height:13.4mm;border-radius:50%;background:{ORG};color:#fff;font-family:'Anton';font-size:8.4mm;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 0 0 1.6mm {CR}}}
.band{{position:absolute;left:0;right:0;bottom:0}}
.band h4{{font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:10mm;line-height:1.08;color:#fff;letter-spacing:.01em}}.band h4 span{{color:{DK}}}
.band small{{display:block;font-family:'DM Sans';font-weight:700;font-size:4mm;color:{DK};margin-top:2.2mm}}
.band small.tel{{font-size:4.6mm;margin-top:.8mm;color:#fff}}
.qc{{background:#fff;border-radius:3.2mm;padding:2.2mm;width:var(--q);height:var(--q);border:.4mm solid {DK}}}.qc svg{{display:block;width:100%;height:100%}}
.chk{{display:flex;gap:2.6mm;align-items:center;font-family:'DM Sans';font-weight:700;font-size:4.3mm;color:{DK}}}
.chk i{{width:6mm;height:6mm;border-radius:50%;background:{ORG};flex:none;display:flex;align-items:center;justify-content:center}}.chk i svg{{width:3.6mm;height:3.6mm}}
'''
TEL='0552 091 75 74 · 0531 306 47 34'
CK='<svg viewBox="0 0 20 20"><path d="M4 10.5l4 4 8-9" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def front(bleed):
    b=B if bleed else 0
    steps=[('1','Başvur','Kamerayı okut, işletme bilgilerini gir.'),
           ('2','Menünü kur','Menü, fiyat ve kampanyanı panelden ekle.'),
           ('3','Siparişi kabul et','Sipariş panelde belirir, tek dokunuşla onayla.'),
           ('4','Teslim et','Kurye uygulamasından kendi kuryeni ekle, siparişi ona ver.')]
    st=''.join(f'<div class="step"><div class="sn">{n}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for n,t,d in steps)
    gives=[(ic(IC['ferry'],DK,15),'Dört adada müşteri','Kınalıada, Burgazada, Heybeliada, Büyükada.','or'),
           (ic(BAR,ORG,15),'İşletme paneli','Menü, kampanya, rapor ve yazıcı ayarı.','cr'),
           (ic(BIKE,ORG,15),'Kurye uygulaması','Kendi kuryeni ekle, teslimatı yönet.','cr'),
           (ic(PHN,DK,15),'Canlı sipariş takibi','Müşteri durumu kilit ekranından izler.','or')]
    gv=''.join(f'<div class="card {c}" style="--h:21mm">{i}<div><h3 style="font-size:6mm">{t}</h3></div></div>' for i,t,d,c in gives)
    return f'''<div class="pg" style="--b:{b}mm;background:{CR}"><svg class="abs" style="left:0;top:0" width="{W+2*B}mm" height="{H+2*B}mm" viewBox="0 0 {W+2*B} {H+2*B}" preserveAspectRatio="none"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6A38"/><stop offset="1" stop-color="#FF4A1A"/></linearGradient></defs><rect width="{W+2*B}" height="{B+88}" fill="url(#g)"/><rect y="{H+2*B-42-B}" width="{W+2*B}" height="{42+B}" fill="{ORG}"/></svg>
<div class="c">
<div class="abs logo" style="left:14mm;top:11mm">ada<b>'kolay</b></div>
<div class="abs tag" style="left:14mm;top:25mm">YEMEK VE MARKET İŞLETMELERİNE</div>
<h1 class="abs" style="left:14mm;top:36mm;font-size:19mm">Ada'kolay'da<br><span>yerini al.</span></h1>
<div class="abs lead" style="left:14mm;top:77mm;width:135mm">Online sipariş için başvur, menünü kur.</div>
<div class="abs" style="left:148mm;top:21mm;width:44mm;height:44mm;border-radius:10mm;background:#fff;box-shadow:0 2mm 0 rgba(23,20,18,.22);display:flex;align-items:center;justify-content:center"><span style="font-weight:700;font-size:7mm;letter-spacing:-.045em;color:{DK}">ada<b style="color:{ORG}">'kolay</b></span></div>
<div class="abs" style="left:139mm;top:56mm">{ic(IC['cart'],DK,17)}</div><div class="abs" style="left:182mm;top:12mm">{ic(UT,DK,17)}</div>
<h2 class="abs" style="left:14mm;top:96mm">Nasıl <span>çalışır?</span></h2>
<div class="abs steps" style="left:14mm;top:110mm;width:182mm"><div class="rail"></div>{st}</div>
<h2 class="abs" style="left:14mm;top:185mm">Biz sana <span>ne veriyoruz?</span></h2>
<div class="grid" style="top:200mm">{gv}</div>
<div class="band" style="height:46mm;--q:34mm"><div class="abs" style="left:14mm;top:7mm"><h4>Kamerayı okut,<br><span>hemen başvur.</span></h4><small>partner.adakolay.com/basvuru</small><small class="tel">{TEL}</small></div>
<div class="abs qc" style="left:{W-14-34}mm;top:7mm">{qr(BASVURU)}</div></div>
</div></div>'''
def back(bleed):
    b=B if bleed else 0
    prods=[('pe',ic(UT),'Restoran','Masa, adisyon, mutfak ekranı, paket servis.'),
           ('pe',ic(IC['cart']),'Market','Barkodlu satış, stok, veresiye, etiketli terazi.'),
           ('pe',ic(CUP),'Kafe ve Pastane','Hızlı tezgâh ve paket satış.'),
           ('pe',ic(QRI),'QR Menü','Fotoğraflı menü, garson ve hesap çağırma.'),
           ('pe',ic(PHN),'Garson','Telefondan masada sipariş, fiş mutfağa gider.'),
           ('pe',ic(BAR),'Patron','Ciro ve açık masalar cebinizde.')]
    pr=''.join(f'<div class="card {c}" style="--h:27mm">{i}<div><h3>{t}</h3><p>{d}</p></div></div>' for c,i,t,d in prods)
    chk=['İnternet kesilse de satış sürer','Günlük otomatik yedek','19 hazır rapor','Mevcut cihazlarla çalışır','Yazar kasa (ÖKC) ve TSM bağlantısı','Türkiye\'de geliştirildi']
    ck=''.join(f'<div class="chk"><i>{CK}</i>{t}</div>' for t in chk)
    return f'''<div class="pg" style="--b:{b}mm;background:{CR}"><svg class="abs" style="left:0;top:0" width="{W+2*B}mm" height="{H+2*B}mm" viewBox="0 0 {W+2*B} {H+2*B}" preserveAspectRatio="none"><rect width="{W+2*B}" height="{B+84}" fill="{DK}"/><rect y="{B+84}" width="{W+2*B}" height="1.6" fill="{ORG}"/><rect y="{H+2*B-46-B}" width="{W+2*B}" height="{46+B}" fill="{ORG}"/></svg>
<div class="c d">
<div class="abs logo" style="left:14mm;top:11mm">ada<b>'kolay</b> <span style="font-weight:600;font-size:7mm;color:#fff;letter-spacing:-.02em">POS</span></div>
<div class="abs tag o" style="left:14mm;top:25mm">KASA PROGRAMI · YEMEK VE MARKET</div>
<h1 class="abs" style="left:14mm;top:35mm;font-size:17.5mm">İşletmenizi<br><span class="o" style="color:{ORG}">tek ekrandan</span> yönetin</h1>
<div class="abs lead" style="left:14mm;top:73mm;width:170mm;font-size:4.4mm">Hangi işi yapıyorsanız, ona göre çalışır.</div>
<h2 class="abs" style="left:14mm;top:94mm">Ne <span>var?</span></h2>
<div class="grid" style="top:107mm">{pr}</div>
<h2 class="abs" style="left:14mm;top:200mm">Neden <span>ada'kolay POS?</span></h2>
<div class="abs" style="left:14mm;top:214mm;width:182mm;display:grid;grid-template-columns:1fr 1fr;gap:3.6mm 5mm">{ck}</div>
<div class="band" style="height:48mm;--q:37mm"><div class="abs" style="left:14mm;top:5mm"><h4>Ücretsiz dene,<br><span>kart bilgisi yok.</span></h4><small>pos.adakolay.com · info@adakolay.com</small><small class="tel">{TEL}</small></div>
<div class="abs qc" style="left:{W-14-37}mm;top:5.5mm">{qr(POS)}</div></div>
</div></div>'''
def doc(bleed,which=None):
    pages={'on':front(bleed),'arka':back(bleed)}
    body=''.join(pages[k] for k in (which or ['on','arka']))
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>@page{{size:{(W+2*B)*SC:.3f}mm {(H+2*B)*SC:.3f}mm;margin:0}}html,body{{margin:0}}body{{zoom:{SC}}}{CSS}</style></head><body>{body}</body></html>'
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page()
        await pg.set_content(doc(True)); await pg.wait_for_timeout(800)
        await pg.pdf(path=f'{OUT}/adakolay-esnaf-brosur{SFX}-baski.pdf',width=f'{(W+2*B)*SC:.3f}mm',height=f'{(H+2*B)*SC:.3f}mm',print_background=True)
        for k in ('on','arka'):
            # önizleme: taşma payı olmadan kırp
            pv=await br.new_page(viewport={'width':round((W+2*B)*SC/25.4*96),'height':round((H+2*B)*SC/25.4*96)},device_scale_factor=2.4)
            await pv.set_content(doc(True,[k])); await pv.wait_for_timeout(800)
            await pv.screenshot(path=f'{OUT}/adakolay-esnaf-brosur{SFX}-{k}-onizleme.png')
        await br.close()
asyncio.run(main())
