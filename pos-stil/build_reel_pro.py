# Kurumsal reel şablonu (adakolaypos + adakolayapp): tam ekran görüntüsü + vurgu çerçevesi + büyütülmüş detay kartı.
# Kullanım: OUT=../2026-12-17 python3 build_reel_pro.py pos|app   (sabit kareler + yumuşak geçiş; zoom/kayma yok, müzik: Silent Partner)
import asyncio, os, sys, subprocess, base64
from PIL import Image
from playwright.async_api import async_playwright
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); OUT=os.environ.get('OUT',R+'/2026-12-17'); TMP='/tmp/pro'; os.makedirs(TMP,exist_ok=True)
MUSIC=R+'/tasarim/muzik_parca/spring_in_my_step_silent_partner.mp3'
def b64(p): return 'data:%s;base64,%s'%('image/svg+xml' if p.endswith('svg') else 'image/png' if p.endswith('png') else 'image/jpeg',base64.b64encode(open(p,'rb').read()).decode())
CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;overflow:hidden}
.s{position:relative;width:1080px;height:1920px;overflow:hidden}
.dark{background:#171412;color:#fff;--mut:#BDB5AE;--line:rgba(255,255,255,.14)}
.light{background:#F6F2EE;color:#171412;--mut:#5F554E;--line:rgba(23,20,18,.14)}
.dark:before{content:'';position:absolute;inset:0;background:radial-gradient(900px 700px at 100% 0,rgba(255,90,45,.28),transparent 70%),radial-gradient(700px 500px at 0 100%,rgba(255,90,45,.10),transparent 70%)}
.light:before{content:'';position:absolute;inset:0;background:radial-gradient(900px 700px at 100% 0,rgba(255,90,45,.16),transparent 70%)}
.hd{position:absolute;left:72px;right:72px;top:96px;display:flex;justify-content:space-between;align-items:center;z-index:3}
.logo{font-weight:700;font-size:50px;letter-spacing:-.04em}.logo b{color:#FF5A2D}
.tag{font-size:25px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);border:2px solid var(--line);padding:10px 22px;border-radius:99px}
.tx{position:absolute;left:72px;right:72px;top:236px;z-index:3}
.kick{display:flex;align-items:center;gap:18px;font-size:27px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#FF5A2D}.kick:before{content:'';width:54px;height:4px;background:#FF5A2D;border-radius:2px}
h1{font-weight:700;font-size:88px;line-height:1.05;letter-spacing:-.035em;margin-top:26px}h1 em{font-style:normal;color:#FF5A2D}
.bd{font-size:36px;line-height:1.42;color:var(--mut);margin-top:24px;max-width:900px}
.ft{position:absolute;left:72px;right:72px;bottom:84px;display:flex;justify-content:space-between;align-items:center;z-index:3;font-size:27px;font-weight:600;color:var(--mut)}
.pg{display:flex;gap:10px}.pg i{width:46px;height:6px;border-radius:3px;background:var(--line)}.pg i.on{background:#FF5A2D}
.win{position:absolute;border-radius:22px;overflow:hidden;background:#1e1e1e;box-shadow:0 44px 100px rgba(0,0,0,.55),0 0 0 2px #4a4440;z-index:2}
.tb{height:56px;background:#2b2b2b;display:flex;align-items:center;justify-content:space-between;padding-left:24px;font-size:24px;color:#d8d8d8;font-weight:500}
.tb .c{display:flex;height:100%}.tb .c i{width:76px;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:24px;color:#e8e8e8}.tb .c i:last-child{background:#c42b1c}
.win .v{position:relative;overflow:hidden}.win img{display:block;width:100%}
.hl{position:absolute;border:5px solid #FF5A2D;border-radius:14px;box-shadow:0 0 0 9999px rgba(0,0,0,.38);z-index:2}
.det{position:absolute;z-index:4;border-radius:26px;overflow:hidden;border:5px solid #FF5A2D;background:#222;box-shadow:0 40px 90px rgba(0,0,0,.55)}
.det img{display:block;max-width:none}
.det .lb{position:absolute;left:0;top:0;background:#FF5A2D;color:#fff;font-size:24px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;padding:8px 22px;border-bottom-right-radius:18px;z-index:2}
.phone{position:absolute;z-index:2;border-radius:84px;background:#0d0c0b;padding:16px;box-shadow:0 50px 110px rgba(23,20,18,.38),0 0 0 3px #3a3430,inset 0 0 0 3px #1c1a18}
.phone .v{position:relative;border-radius:68px;overflow:hidden;background:#fff}.phone img{display:block;width:100%}
.ok{display:flex;flex-direction:column;gap:20px;margin-top:40px}
.ok div{display:flex;gap:22px;align-items:center;font-size:40px;font-weight:600;letter-spacing:-.02em;background:rgba(255,255,255,.07);border:2px solid var(--line);border-radius:26px;padding:26px 34px}.ok div:before{content:'✓';color:#FF5A2D;font-size:50px;font-weight:700}
.cta{background:#FF5A2D;color:#fff}.cta .logo b{color:#171412}.cta .tag{color:#fff;border-color:rgba(255,255,255,.5)}
'''
def page(name,i,body,cls): 
    f=f'{TMP}/{name}_{i}.html'; open(f,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{body}'); return f
def frame(cls,n,i,tag,kick,h1,bd,inner,foot,ph=False):
    pg=''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n))
    return (f'<div class="s {cls}"><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=tag>{tag}</div></div>'
            f'<div class=tx>'+(f'<div class=kick>{kick}</div>' if kick else '')+f'<h1>{h1}</h1>'+(f'<div class=bd>{bd}</div>' if bd else '')+f'</div>{inner}'
            f'<div class=ft><span>{foot}</span><div class=pg>{pg}</div></div></div>')
def winhtml(img,x,y,W,hl=None,t="ada'kolay Restoran"):
    p=f'{H}/ekran/{img}'; iw,ih=Image.open(p).size; k=W/iw; h=int(ih*k)
    hh=''
    if hl: hx,hy,hw,hh_=hl; hh=f'<div class=hl style="left:{int(hx*k)-6}px;top:{int(hy*k)-6}px;width:{int(hw*k)+12}px;height:{int(hh_*k)+12}px"></div>'
    return f'<div class=win style="left:{x}px;top:{y}px;width:{W}px"><div class=tb><span>{t}</span><div class=c><i>&#8211;</i><i>&#9633;</i><i>&#10005;</i></div></div><div class=v style="height:{h}px"><img src="{b64(p)}">{hh}</div></div>', 56+h
def det(path,crop,x,y,W,label='Ayrıntı'):
    cx,cy,cw,ch=crop; k=W/cw; iw=Image.open(path).size[0]
    return f'<div class=det style="left:{x}px;top:{y}px;width:{W+10}px"><div class=lb>{label}</div><div style="width:{W}px;height:{int(ch*k)}px;overflow:hidden"><img src="{b64(path)}" style="width:{int(iw*k)}px;margin-left:-{int(cx*k)}px;margin-top:-{int(cy*k)}px"></div></div>'
def posscene(n,i,tag,kick,h1,bd,img,hl,dcrop,dW,dlabel,dx=72,foot='pos.adakolay.com'):
    w,hgt=winhtml(img,72,650,936,hl)
    p=f'{H}/ekran/{img}'
    d=det(p,dcrop,dx,650+hgt-56,dW,dlabel)
    return frame('dark',n,i,tag,kick,h1,bd,w+d,foot)
def build_pos():
    n=7; T='Restoran · Kafe · Market'; S=[]
    E=lambda f:f'{H}/ekran/{f}'
    # 0 hook
    w,h=winhtml('kasa.png',72,700,936)
    S.append((frame('dark',n,0,T,'Gerçek ekranlardan tur','Kasanız<br><em>böyle görünür.</em>','Masa, kasa ve rapor tek yazılımda. Aşağıdakiler ada\'kolay POS\'un gerçek ekranlarıdır.',w,'pos.adakolay.com'),3.6))
    S.append((posscene(n,1,T,'Güvenli giriş','PIN ile<br><em>giriş.</em>','Her çalışan kendi PIN kodunu girer.','pin.png',(760,200,380,670),(700,190,500,500),480,'PIN ekranı',dx=300),3.8))
    S.append((posscene(n,2,T,'Tükendi / Satış durumu','Biten ürünü <em>tek<br>dokunuşla</em> kapatın.','Garson telefonunda, QR Menü\'de ve online siparişte de tükendi görünür.','tukendi.png',(262,200,1000,330),(262,200,1000,330),936,'Tükendi yap',dx=72),4.6))
    S.append((posscene(n,3,T,'Ürünler','Menünüz<br><em>tek listede.</em>','Kategori ağacı ve ürün tablosu aynı ekranda.','urun.png',(262,130,1000,420),(262,130,1000,420),936,'Ürün listesi',dx=72),4.4))
    S.append((posscene(n,4,T,'Geçmiş satışlar','Her fiş<br><em>kayıt altında.</em>','Fiş no, masa veya kasiyer ara; nakit ve kart filtrele. Fişi yazdır.','gecmis.png',(1385,70,500,420),(1385,70,500,420),520,'Fiş ayrıntısı',dx=488),4.4))
    S.append((posscene(n,5,T,'Kasa','Kasadaki nakit<br><em>her an belli.</em>','Nakit akışı ve ödeme yöntemleri tek ekranda.','kasa.png',(270,60,840,610),(270,60,840,420),936,'Kasa özeti',dx=72),4.4))
    cta=(f'<div class=s cta><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=tag>{T}</div></div><div class=tx style="top:300px"><div class=kick style="color:#fff"><span style="display:none"></span>Önce deneyin</div><h1>Ücretsiz deneyin,<br><span style="color:#171412">kart yok.</span></h1><div class=ok style="margin-top:50px"><div style="background:rgba(23,20,18,.18);border-color:rgba(255,255,255,.35)">Ücretsiz deneme</div><div style="background:rgba(23,20,18,.18);border-color:rgba(255,255,255,.35)">Kart bilgisi istenmez</div><div style="background:rgba(23,20,18,.18);border-color:rgba(255,255,255,.35)">Mevcut cihazlar bağlanır</div></div></div>'
         '<div style="position:absolute;left:0;right:0;bottom:0;height:300px;background:#171412;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;z-index:3"><div style="font-weight:700;font-size:56px">DM veya yorum yapın</div><div style="font-size:42px;font-weight:600;color:#FF5A2D">pos.adakolay.com</div></div></div>')
    cta=cta.replace('class=s cta','class="s cta"').replace('<div class=kick style="color:#fff"><span style="display:none"></span>','<div class=kick style="color:#fff">')
    S.append((cta,4.2))
    return 'reel_pos_gercek_ekran',S
def phone(img,x,y,W,hl=None,crop=None):
    p=f'{R}/tasarim/ekran/app/{img}'; iw,ih=Image.open(p).size
    if crop: cx,cy,cw,ch=crop
    else: cx,cy,cw,ch=0,0,iw,ih
    k=(W-32)/cw; h=int(ch*k); hh=''
    if hl: hx,hy,hw,hh_=hl; hh=f'<div class=hl style="left:{int((hx-cx)*k)-6}px;top:{int((hy-cy)*k)-6}px;width:{int(hw*k)+12}px;height:{int(hh_*k)+12}px;box-shadow:0 0 0 9999px rgba(23,20,18,.28)"></div>'
    return f'<div class=phone style="left:{x}px;top:{y}px;width:{W}px"><div class=v style="height:{h}px"><img src="{b64(p)}" style="width:{int(iw*k)}px;margin-left:-{int(cx*k)}px;margin-top:-{int(cy*k)}px;max-width:none">{hh}</div></div>',h+32
def appdet(img,crop,x,y,W,label):
    return det(f'{R}/tasarim/ekran/app/{img}',crop,x,y,W,label)
def build_app():
    n=5; T='Adalar uygulaması'; S=[]; F='Google Play · App Store'
    ph,h=phone('f_feed.jpg',240,720,600,crop=(0,0,1170,1900))
    S.append((frame('dark',n,0,T,'Topluluk','Komşuna sormak<br><em>bir dokunuş.</em>','Adanın sesi tek akışta. Soru sor, fotoğraf ve video paylaş.',ph,F),3.6))
    ph,h=phone('f_feed.jpg',240,720,600,hl=(30,440,1110,255),crop=(0,0,1170,1500))
    d=appdet('f_feed.jpg',(0,430,1170,290),72,1400,936,'Paylaşım kutusu')
    S.append((frame('light',n,1,T,'Paylaş','Soru sor,<br><em>fotoğraf ve video</em> paylaş.','Topluluk akışının en üstünde, tek dokunuşla.',ph+d,F),4.4))
    ph,h=phone('f_feed.jpg',240,720,600,hl=(30,705,1110,285),crop=(0,0,1170,1500))
    d=appdet('f_feed.jpg',(0,690,1170,310),72,1400,936,'Akış sekmeleri')
    S.append((frame('light',n,2,T,'Akış','En yeni ya da<br><em>öne çıkan.</em>','Genel, Duyuru ve diğer konulara göre süz.',ph+d,F),4.4))
    ph,h=phone('f_feed.jpg',240,720,600,hl=(30,1000,1110,880),crop=(0,0,1170,1900))
    S.append((frame('light',n,3,T,'Komşular','Adalının paylaşımları<br><em>bir arada.</em>','Gönderilere göz at, yorum yap, kaydet.',ph,F),4.0))
    gp=b64(R+'/tasarim/rozetler/google-play.png'); ap=b64(R+'/tasarim/rozetler/app-store.svg')
    cta=(f'<div class="s cta"><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=tag>{T}</div></div><div class=tx style="top:420px"><div class=kick style="color:#fff">Şimdi indirin</div><h1 style="font-size:104px">Linke tıkla,<br><span style="color:#171412">indir.</span></h1><div class=bd style="color:#fff">Google Play ve App Store\'da "adakolay"</div>'
         f'<div style="display:flex;gap:24px;margin-top:70px"><img src="{gp}" style="height:112px"><img src="{ap}" style="height:112px"></div></div></div>')
    S.append((cta,4.0))
    return 'reel_app_topluluk',S
async def main(kind):
    name,S=build_pos() if kind=='pos' else build_app(); fr=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for i,(h,d) in enumerate(S):
            f=page(name,i,h,''); await pg.goto('file://'+f); await pg.wait_for_timeout(600); png=f'{TMP}/{name}_{i}.png'; await pg.screenshot(path=png); fr.append((png,d))
        await b.close()
    T=.6; args=[]; fc=[]
    for png,d in fr: args+=['-loop','1','-framerate','30','-t',str(d+T),'-i',png]
    cur='[0:v]'; off=0
    for i in range(1,len(fr)):
        off+=fr[i-1][1]; fc.append(f'{cur}[{i}:v]xfade=transition=fade:duration={T}:offset={off}[v{i}]'); cur=f'[v{i}]'
    total=sum(d for _,d in fr)+T; os.makedirs(OUT,exist_ok=True)
    subprocess.run(['ffmpeg','-y','-v','error']+args+['-i',MUSIC,'-filter_complex',';'.join(fc),'-map',cur,'-map',f'{len(fr)}:a','-af',f'afade=t=out:st={total-1.5}:d=1.5','-c:a','aac','-b:a','128k','-t',str(total),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',f'{OUT}/{name}.mp4'],check=True)
    Image.open(fr[0][0]).convert('RGB').save(f'{OUT}/{name}_cover.jpg',quality=94)
    ims=[Image.open(f).convert('RGB').resize((360,640)) for f,_ in fr]; c=Image.new('RGB',(360*len(ims),640))
    for i,im in enumerate(ims): c.paste(im,(360*i,0))
    c.save(f'{TMP}/{name}_sheet.jpg',quality=88); print(name,total)
asyncio.run(main(sys.argv[1]))
