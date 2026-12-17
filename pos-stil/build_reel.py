# adakolaypos REEL üretici (post ile aynı stil): sahneler HTML -> PNG (1080x1920) -> ffmpeg yumuşak geçiş (xfade).
# KURAL: zoom/titreme/kayma YOK (sabit kareler + yalnızca geçiş); telifli müzik YOK; telefon numarası YOK.
# Kullanım: OUT=../2026-12-17 python3 build_reel.py <reel_adı>   (REELS sözlüğüne yeni reel ekle)
# Çıktı: OUT/<ad>.mp4 (1080x1920, 30fps, H.264) ve OUT/<ad>_cover.jpg. Müzik: MUSIC_FILE=... ortam değişkeni (isteğe bağlı).
import asyncio, os, sys, subprocess
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get('OUT',H+'/out'); os.makedirs(OUT,exist_ok=True)
TMP=os.environ.get('TMP','/tmp/posreel'); os.makedirs(TMP,exist_ok=True)
CSS='''*{box-sizing:border-box;margin:0;padding:0}:root{--o:#FF5A2D;--d:#171412;--d2:#262220}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;background:var(--d);color:#fff;overflow:hidden}
.s{position:relative;width:1080px;height:1920px;padding:170px 72px 300px;display:flex;flex-direction:column;overflow:hidden;background:var(--d)}
.glow{position:absolute;width:900px;height:900px;right:-380px;top:-340px;border-radius:50%;background:radial-gradient(circle,rgba(255,90,45,.3),rgba(255,90,45,0) 70%)}
.logo{font-weight:700;font-size:54px;letter-spacing:-.04em;position:relative;z-index:2}.logo b{color:var(--o)}
.kick{display:inline-block;align-self:flex-start;background:var(--o);color:#fff;font-weight:600;font-size:30px;padding:13px 30px;border-radius:99px;letter-spacing:.04em;text-transform:uppercase;margin-top:60px;position:relative;z-index:2}
h1{font-weight:700;font-size:104px;line-height:1.06;letter-spacing:-.035em;margin-top:34px;position:relative;z-index:2}h1 em{font-style:normal;color:var(--o)}
.sub{font-size:44px;line-height:1.35;color:#CFC7C1;margin-top:28px;position:relative;z-index:2}
.win{position:relative;z-index:2;margin-top:54px;border-radius:22px;overflow:hidden;background:#1e1e1e;box-shadow:0 40px 90px rgba(0,0,0,.6),0 0 0 2px #4a4440}
.tb{height:60px;background:#2b2b2b;display:flex;align-items:center;justify-content:space-between;padding-left:24px;font-size:25px;color:#d8d8d8;font-weight:500}
.tb .ctl{display:flex;height:100%}.tb .ctl i{width:80px;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:26px;color:#e8e8e8}.tb .ctl i:last-child{background:#c42b1c}
.win img{display:block;width:100%}
.ls{margin-top:46px;display:flex;flex-direction:column;gap:22px;position:relative;z-index:2}
.li{display:flex;gap:22px;align-items:center;background:var(--d2);border:2px solid #3a3430;border-radius:28px;padding:28px 34px;font-size:46px;font-weight:600;letter-spacing:-.02em}
.li:before{content:'✓';color:var(--o);font-size:52px;font-weight:700}
.price{font-weight:700;font-size:170px;letter-spacing:-.05em;line-height:1;margin-top:46px;position:relative;z-index:2}.price small{font-size:52px;font-weight:500;color:#CFC7C1;letter-spacing:0;margin-left:12px}
.foot{position:absolute;left:0;right:0;bottom:0;height:230px;background:var(--o);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font-weight:700;font-size:54px}.foot small{font-size:40px;font-weight:600;opacity:.95}
'''
def logo(): return '<div class=logo>ada<b>\'kolay</b></div>'
def win(img,t="ada'kolay Restoran"): return f'<div class=win><div class=tb><span>{t}</span><div class=ctl><i>&#8211;</i><i>&#9633;</i><i>&#10005;</i></div></div><img src="file://{H}/ekran/{img}"></div>'
FOOT='<div class=foot><span>DM veya yorum yapın</span><small>pos.adakolay.com</small></div>'
def hook(kick,h1,sub=''): return f'<div class=s><div class=glow></div>{logo()}<div class=kick>{kick}</div><h1>{h1}</h1>'+(f'<div class=sub>{sub}</div>' if sub else '')+'</div>'
def screen(kick,h1,img,items=()): return f'<div class=s><div class=glow></div>{logo()}<div class=kick>{kick}</div><h1 style="font-size:88px">{h1}</h1>{win(img)}'+(('<div class=ls>'+''.join(f'<div class=li>{x}</div>' for x in items)+'</div>') if items else '')+'</div>'
def cta(h1,price='',small='',sub=''): return f'<div class=s><div class=glow></div>{logo()}<h1 style="margin-top:90px">{h1}</h1>'+(f'<div class=price>{price}<small>{small}</small></div>' if price else '')+(f'<div class=sub>{sub}</div>' if sub else '')+f'{FOOT}</div>'
# (sahne_html, süre_sn) listesi. Örnek reel: gerçek ekranla 3 sahne.
REELS={
'ornek_tukendi':[
 (hook('Restoran','Biten ürün<br><em>tek dokunuşla</em><br>tükendi.','Kasadan kapatın, garson telefonunda ve QR Menü’de de görünür.'),3.5),
 (screen('Tükendi / Satış durumu','Tüm menü<br>tek ekranda.','tukendi.png',['Kategoriye göre listele','Tek dokunuşla tükendi yap']),4.5),
 (cta('Fiyat net,<br><em>sürpriz yok.</em>','₺719','/ay’dan · KDV dahil','Ücretsiz deneme, kart bilgisi istenmez.'),4),
]}

# --- Gerçek ekran turu: ekran görüntüleri kırpılarak büyük gösterilir (uydurma arayüz yok) ---
from PIL import Image as _I
def cwin(img,crop,t="ada'kolay Restoran",W=1008):
    x,y,w,h=crop; iw=_I.open(f'{H}/ekran/{img}').width; k=W/w
    return (f'<div class=win style="width:{W}px;margin-left:-36px;flex-shrink:0"><div class=tb><span>{t}</span><div class=ctl><i>&#8211;</i><i>&#9633;</i><i>&#10005;</i></div></div>'
            f'<div style="width:{W}px;height:{int(h*k)}px;overflow:hidden;flex-shrink:0"><img src="file://{H}/ekran/{img}" style="width:{int(iw*k)}px;margin-left:-{int(x*k)}px;margin-top:-{int(y*k)}px;max-width:none"></div></div>')
def real(kick,h1,img,crop,sub='',items=()):
    return (f'<div class=s><div class=glow></div>{logo()}<div class=kick>{kick}</div><h1 style="font-size:92px;margin-top:28px">{h1}</h1>{cwin(img,crop)}'
            +(f'<div class=sub style="font-size:40px">{sub}</div>' if sub else '')
            +(('<div class=ls style="margin-top:34px;gap:16px">'+''.join(f'<div class=li style="font-size:40px;padding:22px 30px">{x}</div>' for x in items)+'</div>') if items else '')+'</div>')
REELS['reel_pos_gercek_ekran']=[
 (hook('Restoran','Kasanız<br><em>böyle görünür.</em>','Gerçek ekranlardan kısa tur.'),3.2),
 (real('Güvenli giriş','PIN ile<br><em>giriş.</em>','pin.png',(560,150,780,760),'Her çalışan kendi PIN kodunu girer.'),3.8),
 (real('Tükendi / Satış durumu','Biten ürünü<br><em>tek dokunuşla</em> kapat.','tukendi.png',(236,60,780,560),'Garson telefonunda, QR Menü’de ve online siparişte de tükendi görünür.'),4.4),
 (real('Ürünler','Menünüz<br><em>tek listede.</em>','urun.png',(236,0,1050,600),'Ürünler kod, ad ve kategoriye göre tek tabloda.'),4.2),
 (real('Geçmiş satışlar','Her fiş<br><em>kayıt altında.</em>','gecmis.png',(264,170,1110,380),'',['Fiş no, masa veya kasiyer ara','Nakit, kart, iptal filtreleri']),4.4),
 (real('Kasa','Kasadaki nakit<br><em>her an belli.</em>','kasa.png',(236,40,880,640),'Nakit akışı ve ödeme yöntemleri tek ekranda.'),4.2),
 (cta('Önce dene,<br><em>kart yok.</em>','','','Ücretsiz deneme, kart bilgisi istenmez. Mevcut cihazlarınız bağlanabilir.'),4),
]
async def main(name):
    sc=REELS[name]; fr=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for i,(h,d) in enumerate(sc):
            f=f'{TMP}/{name}_{i}.html'; open(f,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{h}')
            await pg.goto('file://'+f); await pg.wait_for_timeout(400); png=f'{TMP}/{name}_{i}.png'; await pg.screenshot(path=png); fr.append((png,d))
        await b.close()
    T=0.6; args=[]; fc=[]; 
    for i,(png,d) in enumerate(fr): args+=['-loop','1','-framerate','30','-t',str(d+T),'-i',png]
    cur='[0:v]'; off=0
    for i in range(1,len(fr)):
        off+=fr[i-1][1]; fc.append(f'{cur}[{i}:v]xfade=transition=fade:duration={T}:offset={off}[v{i}]'); cur=f'[v{i}]'
    total=sum(d for _,d in fr)+T
    out=f'{OUT}/{name}.mp4'; m=os.environ.get('MUSIC_FILE')
    cmd=['ffmpeg','-y','-v','error']+args+(['-i',m] if m else [])+['-filter_complex',';'.join(fc),'-map',cur]+(['-map',f'{len(fr)}:a','-af',f'afade=t=out:st={total-1.5}:d=1.5','-c:a','aac','-b:a','128k'] if m else [])+['-t',str(total),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out]
    subprocess.run(cmd,check=True)
    from PIL import Image; Image.open(fr[0][0]).convert('RGB').save(f'{OUT}/{name}_cover.jpg',quality=94); print(out)
asyncio.run(main(sys.argv[1]))
