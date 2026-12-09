# Reklam filmi sahneleri (statik kareler; yalnızca sahneler arası geçiş). Gerçek uygulama ekranları ekran/app/ içinde.
import os, io, base64
from PIL import Image
_D=os.path.dirname(os.path.abspath(__file__)); _EK=os.path.join(_D,'ekran','app'); _C={}
def img(n):
    if n not in _C:
        im=Image.open(f'{_EK}/{n}.jpg'); b=io.BytesIO(); im.save(b,'JPEG',quality=90)
        _C[n]=(im.width,im.height,'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
    return _C[n]
GRAIN="data:image/svg+xml;utf8,"+"%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.55'/%3E%3C/svg%3E"
TH={ # bg, fg, soft, accent, glow
 'ink':('radial-gradient(900px 700px at 85% 8%,#3b1d12 0%,transparent 60%),radial-gradient(800px 800px at 0% 100%,#2a1d17 0%,transparent 65%),#171412','#fff','#cfc7c0','#FF5A2D','#FF5A2D'),
 'cream':('radial-gradient(900px 700px at 100% 0%,#FFD9C8 0%,transparent 60%),radial-gradient(800px 700px at 0% 100%,#FFE9DD 0%,transparent 60%),#F8F5F2','#171412','#5a504a','#FF5A2D','#FF8A63'),
 'sea':('radial-gradient(900px 800px at 100% 0%,#14808E 0%,transparent 60%),radial-gradient(800px 700px at 0% 100%,#0B2F39 0%,transparent 70%),#0E3B47','#fff','#CFE3E6','#FF8A63','#5CC4D4'),
 'sand':('radial-gradient(900px 700px at 100% 0%,#FFC796 0%,transparent 60%),radial-gradient(800px 700px at 0% 100%,#F8D9BF 0%,transparent 65%),#F3E5D8','#171412','#5a504a','#FF5A2D','#FF8A63'),
 'teal':('radial-gradient(900px 700px at 100% 0%,#9FD7DC 0%,transparent 60%),radial-gradient(800px 700px at 0% 100%,#CDEBEE 0%,transparent 65%),#E3F3F4','#0E3B47','#41666d','#0E6F7C','#0E6F7C'),
 'fire':('radial-gradient(1000px 900px at 80% 0%,#FF7A45 0%,transparent 60%),radial-gradient(900px 800px at 0% 100%,#C93A12 0%,transparent 65%),#FF5A2D','#fff','#FFE3DA','#171412','#FFB08F')}
CSS='''*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;font-family:'Poppins',sans-serif}
.s{position:relative;width:1080px;height:1920px;overflow:hidden}
.gr{position:absolute;inset:0;background-image:url("%s");mix-blend-mode:overlay;opacity:.5;z-index:20;pointer-events:none}
.logo{font-weight:700;font-size:52px;letter-spacing:-.04em}.logo b{color:#FF5A2D}
.top{position:absolute;left:80px;right:80px;top:150px;display:flex;justify-content:space-between;align-items:center;z-index:9}
.prog{display:flex;gap:8px}.prog i{width:26px;height:6px;border-radius:4px;background:currentColor;opacity:.22}.prog i.on{background:#FF5A2D;opacity:1;width:56px}
.ghost{position:absolute;right:20px;top:200px;font-weight:800;font-size:560px;line-height:1;letter-spacing:-.06em;z-index:1;color:transparent}
.tt{position:absolute;left:80px;top:270px;width:920px;z-index:8}
.eb{display:flex;align-items:center;gap:18px;font-weight:700;font-size:30px;letter-spacing:.2em;margin-bottom:26px}.eb:before{content:"";width:64px;height:6px;border-radius:4px;background:#FF5A2D}
h1{font-weight:700;font-size:104px;line-height:1.02;letter-spacing:-.04em}
.glow{position:absolute;border-radius:50%%;filter:blur(90px);opacity:.55;z-index:2}
.card{position:absolute;border-radius:58px;z-index:5;box-shadow:0 44px 80px rgba(0,0,0,.34),0 0 0 7px rgba(255,255,255,.95),0 0 0 9px rgba(23,20,18,.06)}
.call{position:absolute;border-radius:40px;z-index:7;box-shadow:0 30px 60px rgba(0,0,0,.34),0 0 0 6px #fff}
.ring{position:absolute;width:1120px;height:1120px;border-radius:50%%;border:3px solid rgba(255,255,255,.18);z-index:2}.back{position:absolute;border-radius:62px;z-index:4}
.pill{position:absolute;z-index:9;font-weight:700;white-space:nowrap;border-radius:99px;box-shadow:0 10px 0 rgba(23,20,18,.18)}
'''%GRAIN
def prog(i,n): return '<div class=prog>'+''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n))+'</div>'
def card(n,w,x,y,rot=0,back=None):
    cw,ch,u=img(n); h=int(w*ch/cw); o=''
    if back: o+=f'<div class=back style="left:{x+back[0]}px;top:{y+back[1]}px;width:{w}px;height:{h}px;transform:rotate({rot+back[2]}deg);background:{back[3]}"></div>'
    return o+f'<img class=card src="{u}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
def call(n,w,x,y,rot=0):
    cw,ch,u=img(n); h=int(w*ch/cw)
    return f'<img class=call src="{u}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'

def phone(n,w,x,y,z=5,fade=False):
    cw,ch,u=img(n); sc=(w-24)/cw; h=int(ch*sc)+24
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{int(w*.115)}px;background:#0c0c0e;padding:12px;z-index:{z};'
            f'box-shadow:0 50px 90px rgba(0,0,0,.38),0 0 0 3px rgba(255,255,255,.22) inset,0 0 0 2px rgba(0,0,0,.5);'+('-webkit-mask-image:linear-gradient(#000 80%,transparent 100%)' if fade else '')+'">'
            f'<img src="{u}" style="width:100%;height:100%;display:block;border-radius:{int(w*.115)-12}px">'
            '</div>')
def chiprow(th,items):
    bg,fg,soft,ac,gl=TH[th]; dark=th in('ink','sea')
    st='background:rgba(255,255,255,.14);border:3px solid rgba(255,255,255,.4);color:#fff' if dark else 'background:rgba(23,20,18,.06);border:3px solid rgba(23,20,18,.22);color:'+fg
    return '<div style="position:absolute;left:80px;top:590px;z-index:8;display:flex;gap:14px;flex-wrap:nowrap">'+''.join(f'<div style="{st};font-weight:600;font-size:32px;padding:14px 28px;border-radius:99px;white-space:nowrap"><span style="display:inline-block;width:14px;height:14px;border-radius:50%;background:#FF5A2D;margin-right:12px"></span>{t}</div>' for t in items)+'</div>'
def pill(t,x,y,rot,bg,fg,fs=38): return f'<div class=pill style="left:{x}px;top:{y}px;transform:rotate({rot}deg);background:{bg};color:{fg};font-size:{fs}px;padding:20px 40px">{t}</div>'
def frame(th,i,n,body,ghost=None,logo=True):
    bg,fg,soft,ac,gl=TH[th]
    g=f'<div class=ghost style="-webkit-text-stroke:3px {ac};opacity:.16">{ghost}</div>' if ghost else ''
    lg=f'<div class=logo style="color:{fg}">ada<b{" style=color:#171412" if th=="fire" else ""}>\'kolay</b></div>'
    return f'<html><head><style>{CSS}</style></head><body><div class=s style="background:{bg};color:{fg}">{g}<div class=top>{lg}<div class=prog style="color:{fg}">{prog(i,n)[18:-6] if False else ""}{"".join(f"<i class=%s></i>"%("on" if k==i else "x") for k in range(n))}</div></div>{body}<div class=gr></div></div></body></html>'.replace('class=x','')
def title(th,eb,t):
    bg,fg,soft,ac,gl=TH[th]
    return f'<div class=tt><div class=eb style="color:{ac if th not in("fire",) else "#171412"}">{eb}</div><h1>{t}</h1></div>'
def html(i,n,IC):
    O='<span style="color:#FF5A2D">'; Z='</span>'; T='<span style="color:#0E6F7C">'; S=lambda c:f'<span style="color:{c}">'
    if i==0:
        bg,fg,soft,ac,gl=TH['ink']
        b=f'<div class=glow style="width:700px;height:700px;right:-250px;top:300px;background:#FF5A2D"></div><div style="position:absolute;left:80px;top:650px;z-index:8;font-weight:800;font-size:186px;line-height:1;letter-spacing:-.055em">Ada hayatı<br>{O}cebinde.{Z}</div><div style="position:absolute;left:80px;top:1140px;z-index:8;font-size:42px;font-weight:500;color:#cfc7c0">Adalar uygulaması</div>'
        b+=''.join(pill(t,80+(k%2)*0,1240+k*112,0,'rgba(255,255,255,.10)','#fff',40).replace('box-shadow:0 10px 0 rgba(23,20,18,.18)','border:3px solid rgba(255,255,255,.35)') for k,t in enumerate(['Bülten · Topluluk','Tarifeler · İlanlar','Yerel hizmetler']))
        return frame('ink',i,n,b)
    if i==1:
        b='<div class=glow style="width:800px;height:800px;left:140px;top:900px;background:#FF8A63"></div>'
        b+='<div style="position:absolute;left:0;right:0;top:270px;text-align:center;z-index:8"><div style="font-weight:700;font-size:30px;letter-spacing:.2em;color:#FF5A2D">ADALAR UYGULAMASI</div><div style="font-weight:700;font-size:170px;letter-spacing:-.05em;line-height:1.05;margin-top:12px">ada<span style="color:#FF5A2D">\'kolay</span></div><div style="font-size:42px;font-weight:600;margin-top:8px;color:#5a504a">Adada her şey tek uygulamada.</div></div>'
        b+=phone('f_t_sonuc',440,40,880,2)+phone('f_yerel',440,600,880,2)+phone('f_bulten',540,270,760,5)
        return frame('cream',i,n,b)
    def scn(th,eb,t,chips,name,gh,w=600,top=730):
        bb=title(th,eb,t)+f'<div class=ring style="left:{540-560}px;top:{top-120}px"></div>'+chiprow(th,chips)+phone(name,w,(1080-w)//2,top,5)
        return frame(th,i,n,bb,gh)
    if i==2: return scn('ink','1 · BÜLTEN',f'Adanda olanı<br>{O}ilk sen{Z} öğren.',['Duyuru','Haber','Anket'],'f_bulten','01')
    if i==3: return scn('cream','2 · TOPLULUK',f'Adanın sesi,<br>{O}bir akışta.{Z}',['Soru sor','Fotoğraf','Video'],'f_feed','02')
    if i==4: return scn('sea','3 · TARİFELER',f'İskeleni seç,<br>{S("#FF8A63")}seferleri gör.{Z}',['Şehir Hatları','Mavi Marmara'],'f_t_sonuc','03')
    if i==5: return scn('sea','3 · TARİFELER',f'Vapuru<br>{S("#FF8A63")}kaçırma.{Z}',['5 dk','10 dk','15 dk','30 dk','60 dk'],'f_t_hat','03')
    if i==6: return scn('sand','4 · İLANLAR',f'Adada al,<br>{O}adada sat.{Z}',['İlanını ver','Telefonla ulaş'],'f_ilan','04')
    if i==7: return scn('teal','5 · YEREL HİZMETLER',f'<span style="font-size:90px">Eczaneden ustaya,<br>{T}ada bir arada.{Z}</span>',['Nöbetçi eczane','Berber','Usta'],'f_yerel','05')
    if i==8: return scn('cream','6 · MARTI · DİJİTAL ASİSTAN',f'Sor,<br>{O}Martı{Z} bulsun.',['Vapur saati','Açık işletme','Nöbetçi eczane'],'f_marti','06')
    if i==9:
        bg,fg,soft,ac,gl=TH['ink']
        b='<div class=glow style="width:800px;height:800px;left:140px;top:500px;background:#FF5A2D"></div>'
        b+='<div style="position:absolute;left:30px;top:440px;z-index:3;font-weight:800;font-size:236px;letter-spacing:-.05em;line-height:1;color:transparent;-webkit-text-stroke:4px #FF5A2D;transform:rotate(-7deg);white-space:nowrap;opacity:.8">YAKINDA</div>'
        b+=f'<div style="position:absolute;left:80px;top:760px;z-index:8"><div style="width:260px;height:260px;border-radius:74px;background:#FF5A2D;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 0 rgba(0,0,0,.35)"><svg width="150" height="150" viewBox="0 0 80 80">{IC["cart"]}</svg></div><div style="font-weight:800;font-size:116px;line-height:1.03;letter-spacing:-.045em;margin-top:56px">Online yemek<br>ve market<br>{O}geliyor.{Z}</div><div style="font-size:42px;margin-top:34px;color:#cfc7c0;max-width:860px">Adanın yemek ve market siparişi de bu uygulamada olacak.</div></div>'
        return frame('ink',i,n,b)
    return cta(i,n)
def cta(i,n):
    d=os.path.join(_D,'rozetler')
    gp='data:image/png;base64,'+base64.b64encode(open(f'{d}/google-play.png','rb').read()).decode()
    ap='data:image/svg+xml;base64,'+base64.b64encode(open(f'{d}/app-store.svg','rb').read()).decode()
    b='<div style="position:absolute;left:80px;right:80px;top:330px;z-index:8"><div style="font-weight:700;font-size:30px;letter-spacing:.2em">ŞİMDİ İNDİR</div><div style="font-weight:800;font-size:168px;letter-spacing:-.055em;line-height:1;margin-top:18px">ada<span style="color:#171412">\'kolay</span></div><h1 style="font-size:96px;margin-top:40px">Linke tıkla,<br>indir.</h1>'
    b+=f'<div style="display:flex;gap:24px;margin-top:64px"><img src="{gp}" style="height:128px"><img src="{ap}" style="height:128px"></div><div style="font-size:38px;font-weight:600;margin-top:34px">Google Play ve App Store\'da "adakolay"</div>'
    b+='<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:56px">'+''.join(f'<span style="background:#171412;color:#fff;font-weight:700;font-size:32px;padding:16px 32px;border-radius:99px">{a}</span>' for a in ['Kınalıada','Burgazada','Heybeliada','Büyükada'])+'</div></div>'
    return frame('fire',i,n,b)

CATS=['İkinci el eşya','Bisiklet &amp; elektrikli araç','Tekne &amp; deniz','Ücretsiz veriyorum','İş ilanları','Özel ders','Bakıcı &amp; ev işleri']
def phone_c(n,w,x,y,h,fade=True):
    cw,ch,u=img(n); r=int(w*.115)
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;background:#0c0c0e;padding:12px;z-index:5;overflow:hidden;'
            f'box-shadow:0 50px 90px rgba(0,0,0,.38),0 0 0 3px rgba(255,255,255,.22) inset,0 0 0 2px rgba(0,0,0,.5);'+('-webkit-mask-image:linear-gradient(#000 86%,transparent 100%)' if fade else '')+'">'
            f'<img src="{u}" style="width:100%;display:block;border-radius:{r-12}px {r-12}px 0 0"></div>')
def html_ilan(i,n,IC,story=False):
    O='<span style="color:#FF5A2D">'; Z='</span>'
    def scn(th,eb,t,chips,name,gh,fade=False):
        bb=title(th,eb,t)+'<div class=ring style="left:-20px;top:610px"></div>'+chiprow(th,chips)+(phone_c(name,680,200,700,940) if story else phone(name,600,240,730,5,fade))
        return frame(th,i,n,bb,gh)
    if i==0:
        b='<div class=glow style="width:700px;height:700px;right:-250px;top:300px;background:#FF5A2D"></div>'
        b+=f'<div style="position:absolute;left:80px;top:600px;z-index:8;font-weight:800;font-size:146px;line-height:1.02;letter-spacing:-.055em">İlanını ver,<br>{O}adalıya<br>ulaş.{Z}</div><div style="position:absolute;left:80px;top:1130px;z-index:8;font-size:42px;font-weight:500;color:#cfc7c0">Adalar uygulaması · İlanlar</div>'
        b+=''.join(pill(t,80,1230+k*112,0,'rgba(255,255,255,.10)','#fff',40) for k,t in enumerate(['Adada al, adada sat','5 adımda ilan ver']))
        return frame('ink',i,n,b)
    if i==1:
        cols=[('#171412','#fff'),('#FF5A2D','#fff'),('#fff','#171412')]
        b=title('sand','İLANLAR · KATEGORİLER',f'Ne ilan<br>{O}verebilirsin?{Z}')
        fs,pd,gp=(48,'28px 48px',22) if story else (56,'38px 60px',30)
        b+=f'<div style="position:absolute;left:80px;top:640px;width:920px;z-index:8;display:flex;flex-wrap:wrap;gap:{gp}px">'+''.join(f'<div style="background:{cols[k%3][0]};color:{cols[k%3][1]};font-weight:700;font-size:{fs}px;padding:{pd};border-radius:99px;box-shadow:0 10px 0 rgba(23,20,18,.16)">{c}</div>' for k,c in enumerate(CATS))+'</div>'
        return frame('sand',i,n,b,'İlan')
    if i==2: return scn('sand','1 · KATEGORİ VE FOTOĞRAF',f'Kategoriyi seç,<br>{O}fotoğraf ekle.{Z}',['Kategori','10 fotoğraf','İlki kapak'],'f_ilan','01')
    if i==3: return scn('sand','2 · BİLGİLER',f'Başlık, fiyat,<br>{O}ada / mahalle.{Z}',['Başlık','Açıklama','Fiyat','Ada'],'f_ilan2','02')
    if i==4:
        b=title('ink','3 · ONAY',f'Onaya gönder,<br>{O}yayına girsin.{Z}')+'<div class=glow style="width:700px;height:700px;right:-250px;top:700px;background:#FF5A2D"></div>'
        st=[('Formu doldur','Kategori, fotoğraf, bilgiler'),('Onaya gönder','Tek dokunuş'),('İlan yayında','Ada ada görünür')]
        b+='<div style="position:absolute;left:80px;top:610px;width:920px;z-index:8;display:flex;flex-direction:column;gap:22px">'+''.join(f'<div style="display:flex;align-items:center;gap:30px;background:rgba(255,255,255,.10);border:3px solid rgba(255,255,255,.22);border-radius:40px;padding:30px 40px"><div style="min-width:88px;height:88px;border-radius:50%;background:#FF5A2D;font-weight:800;font-size:50px;display:flex;align-items:center;justify-content:center">{k+1}</div><div><div style="font-weight:700;font-size:56px;letter-spacing:-.03em">{a}</div><div style="font-size:32px;color:#cfc7c0;margin-top:4px">{c}</div></div></div>' for k,(a,c) in enumerate(st))+'</div>'
        b+=call('c_onay',920,80,1280,0)
        return frame('ink',i,n,b,'03')
    if i==5:
        bb=title('sand','4 · YAYINDA',f'İlanın yayında,<br>{O}adalı görsün.{Z}')+'<div class=ring style="left:-20px;top:610px"></div>'+chiprow('sand',['Yayında','Fotoğraf','Ada seçimi'])+(phone_c('f_ilan_det',760,160,700,935,False) if story else phone('f_ilan_det',840,120,700,5,False))
        return frame('sand',i,n,bb,'04')
    return cta(i,n)

CHART='<g fill="#fff"><rect x="12" y="44" width="14" height="24" rx="3"/><rect x="33" y="28" width="14" height="40" rx="3"/><rect x="54" y="12" width="14" height="56" rx="3"/></g>'
def html_pos(i,n,IC):
    O='<span style="color:#FF5A2D">'; Z='</span>'
    def tile(ic,x,y):
        sv=CHART if ic=='chart' else IC[ic]
        return f'<div class=glow style="width:520px;height:520px;left:{x-110}px;top:{y-110}px;background:#FF5A2D;opacity:.35"></div><div style="position:absolute;left:{x}px;top:{y}px;width:300px;height:300px;border-radius:84px;background:#FF5A2D;display:flex;align-items:center;justify-content:center;box-shadow:0 16px 0 rgba(0,0,0,.25);z-index:8"><svg width="180" height="180" viewBox="0 0 80 80">{sv}</svg></div>'
    def rows(th,items,y):
        dark=th=='ink'; bg='rgba(255,255,255,.10)' if dark else '#fff'; bd='border:3px solid rgba(255,255,255,.22)' if dark else 'box-shadow:0 12px 0 rgba(23,20,18,.08)'
        sub='#cfc7c0' if dark else '#5a504a'
        o=f'<div style="position:absolute;left:80px;top:{y}px;width:920px;z-index:8;display:flex;flex-direction:column;gap:26px">'
        for k,it in enumerate(items):
            a,c=(it if isinstance(it,tuple) else (it,''))
            o+=f'<div style="display:flex;align-items:center;gap:30px;background:{bg};{bd};border-radius:44px;padding:40px 46px"><div style="min-width:84px;height:84px;border-radius:50%;background:#FF5A2D;color:#fff;font-weight:800;font-size:48px;display:flex;align-items:center;justify-content:center">{k+1}</div><div><div style="font-weight:700;font-size:56px;letter-spacing:-.03em;line-height:1.1">{a}</div>'+(f'<div style="font-size:32px;color:{sub};margin-top:6px">{c}</div>' if c else '')+'</div></div>'
        return o+'</div>'
    def sc(th,eb,t,ic,items,gh):
        b=title(th,eb,t)+tile(ic,80,640)+rows(th,items,1030)
        return frame(th,i,n,b,gh)
    if i==0:
        b='<div class=glow style="width:700px;height:700px;right:-250px;top:300px;background:#FF5A2D"></div>'
        b+=f'<div style="position:absolute;left:80px;top:600px;z-index:8;font-weight:800;font-size:190px;line-height:1.0;letter-spacing:-.055em">İşletmen<br>{O}cebinde.{Z}</div><div style="position:absolute;left:80px;top:1060px;z-index:8;font-size:42px;font-weight:500;color:#cfc7c0">ada\'kolay POS · Restoran, kafe, market</div>'
        b+=''.join(pill(t,80,1170+k*112,0,'rgba(255,255,255,.10)','#fff',40) for k,t in enumerate(['Ciro ve açık masalar','19 hazır rapor','İnternet kesilse de satış sürer']))
        return frame('ink',i,n,b)
    if i==1: return sc('cream','1 · PATRON',f'Ciro ve açık<br>masalar {O}cebinde.{Z}','phone',['Ciro','Açık masalar','Telefonundan takip'],'01')
    if i==2:
        b=title('ink','2 · RAPORLAR',f'Hazır raporlarla<br>{O}işletmeni oku.{Z}')
        b+=f'<div class=glow style="width:800px;height:800px;left:100px;top:700px;background:#FF5A2D;opacity:.4"></div><div style="position:absolute;left:0;right:0;top:640px;text-align:center;z-index:8;font-weight:800;font-size:560px;line-height:1;letter-spacing:-.07em;color:#FF5A2D">19</div><div style="position:absolute;left:0;right:0;top:1230px;text-align:center;z-index:8;font-weight:700;font-size:96px;letter-spacing:-.04em">hazır rapor</div>'
        return frame('ink',i,n,b,'02')
    if i==3: return sc('cream','3 · UYUM',f'Mevcut cihazlarla<br>{O}çalışır.{Z}','desk',['Windows 10 ve 11',('ÖKC / TSM bağlantısı','Cihaz desteği marka ve modele göre değişir')],'03')
    if i==4: return sc('ink','4 · KESİNTİSİZ',f'İnternet kesilse de<br>{O}satış sürer.{Z}','wifi',['Satış devam eder','Günlük otomatik yedek'],'04')
    if i==5: return sc('cream','5 · DESTEK',f'Türkçe destek<br>{O}yanında.{Z}','chat',['Türkçe destek',"Türkiye'de geliştirildi"],'05')
    b='<div style="position:absolute;left:80px;right:80px;top:330px;z-index:8"><div style="font-weight:700;font-size:30px;letter-spacing:.2em">ÜCRETSİZ DENE</div><div style="font-weight:800;font-size:168px;letter-spacing:-.055em;line-height:1;margin-top:18px">ada<span style="color:#171412">\'kolay</span></div><div style="font-weight:700;font-size:70px;letter-spacing:-.04em;margin-top:24px">POS</div><h1 style="font-size:100px;margin-top:40px">Kart bilgisi<br>istenmez.</h1><div style="font-size:48px;font-weight:600;margin-top:60px">Ücretsiz demo için DM</div><div style="display:inline-block;background:#171412;color:#fff;font-weight:700;font-size:52px;padding:26px 52px;border-radius:99px;margin-top:30px">adakolay.com</div></div>'
    return frame('fire',i,n,b)

def html_hava(i,n,IC):
    O='<span style="color:#FF5A2D">'; Z='</span>'; S=lambda c:f'<span style="color:{c}">'
    def scn(th,eb,t,chips,name,gh,w=600,top=730):
        bb=title(th,eb,t)+f'<div class=ring style="left:-20px;top:{top-120}px"></div>'+chiprow(th,chips)+phone(name,w,(1080-w)//2,top,5)
        return frame(th,i,n,bb,gh)
    if i==0:
        b='<div class=glow style="width:700px;height:700px;right:-250px;top:300px;background:#5CC4D4"></div><div class=glow style="width:600px;height:600px;left:-250px;top:1200px;background:#FF5A2D;opacity:.4"></div>'
        b+=f'<div style="position:absolute;left:80px;top:600px;z-index:8;font-weight:800;font-size:148px;line-height:1.04;letter-spacing:-.055em">Adada hava<br>nasıl?<br>{S("#5CC4D4")}Cebinde.{Z}</div><div style="position:absolute;left:80px;top:1200px;z-index:8;font-size:42px;font-weight:500;color:#cfc7c0">Adalar uygulaması · Yeni</div>'
        b+=''.join(pill(t,80,1290+k*112,0,'rgba(255,255,255,.10)','#fff',40).replace('box-shadow:0 10px 0 rgba(23,20,18,.18)','border:3px solid rgba(255,255,255,.35)') for k,t in enumerate(['Hava durumu','Acil numaralar']))
        return frame('ink',i,n,b)
    if i==1:
        b=title('sea','1 · HAVA DURUMU',f'Seni hava<br>{S("#FF8A63")}karşılasın.{Z}')+'<div class=ring style="left:-20px;top:760px"></div>'
        b+=chiprow('sea',['İsminin altında','Her açılışta'])
        b+=phone('h_kesfet',600,240,880,5,True)+call('h_chip',840,120,700,-2)
        return frame('sea',i,n,b,'01')
    if i==2: return scn('sea','2 · LİSTE',f'Dokun, tüm<br>{S("#FF8A63")}adaları gör.{Z}',['11 yer','Dört ada','Sıcaklık'],'h_liste','02')
    if i==3: return scn('teal','3 · YEREL HİZMETLER',f'<span style="font-size:92px">Yerel hizmetlerde<br>{S("#0E6F7C")}de yanında.{Z}</span>',['Hava durumu','Nöbetçi eczane'],'h_yerel','03')
    if i==4:
        b='<div class=glow style="width:800px;height:800px;left:140px;top:560px;background:#FF5A2D;opacity:.6"></div>'
        b+=f'<div style="position:absolute;left:0;right:0;top:300px;text-align:center;z-index:8;font-weight:700;font-size:30px;letter-spacing:.2em;color:#FF5A2D">ACİL NUMARALAR</div>'
        b+=f'<div style="position:absolute;left:0;right:0;top:420px;text-align:center;z-index:8;font-weight:800;font-size:520px;line-height:1;letter-spacing:-.07em;color:#fff">112</div>'
        b+=f'<div style="position:absolute;left:0;right:0;top:1000px;text-align:center;z-index:8;font-weight:800;font-size:112px;line-height:1.05;letter-spacing:-.045em">Acil durumda<br>{O}tek dokunuş.{Z}</div><div style="position:absolute;left:0;right:0;top:1400px;text-align:center;z-index:8;font-size:40px;font-weight:500;color:#cfc7c0">Yalnızca gerçek acil durumlarda arayın.</div>'
        return frame('ink',i,n,b)
    if i==5: return scn('cream','4 · ACİL NUMARALAR',f'Önce 112,<br>{O}sonra tüm liste.{Z}',['112 Ara','22 kurum'],'h_acil','04')
    if i==6: return scn('sand','5 · ADANA GÖRE',f'Adanı seç,<br>{O}numaralar hazır.{Z}',['Sağlık','İtfaiye','Polis'],'h_acil2','05')
    return cta(i,n)

# ---- Hava + Acil: sade / editoryal stil (v2) ----
def html_hava2(i,n,IC):
    NAVY='#0B2F39'; PAPER='#F5F1EB'; OR='#FF5A2D'
    css='''*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;font-family:'Poppins',sans-serif}
.s{position:relative;width:1080px;height:1920px;overflow:hidden}
.hd{position:absolute;left:88px;right:88px;top:120px;display:flex;justify-content:space-between;align-items:center;z-index:10}
.lg{font-weight:700;font-size:44px;letter-spacing:-.04em}.lg b{color:#FF5A2D}
.pr{display:flex;gap:8px;width:300px}.pr i{flex:1;height:4px;border-radius:2px;background:currentColor;opacity:.18}.pr i.on{opacity:1;background:#FF5A2D}
.lb{position:absolute;left:88px;top:260px;font-weight:600;font-size:28px;letter-spacing:.22em;color:#FF5A2D;z-index:9}
.h{position:absolute;left:88px;right:88px;top:318px;font-weight:600;font-size:96px;line-height:1.06;letter-spacing:-.035em;z-index:9}
.h em{font-style:normal;color:#FF5A2D}
.sb{position:absolute;left:88px;right:120px;top:560px;font-weight:400;font-size:38px;line-height:1.4;z-index:9;opacity:.72}
.dev{position:absolute;background:#0c0c0e;z-index:5;box-shadow:0 60px 120px rgba(11,47,57,.30),0 0 0 2px rgba(255,255,255,.14) inset}
.dev img{display:block;width:100%}
.fc{position:absolute;z-index:8;border-radius:36px;box-shadow:0 36px 70px rgba(11,47,57,.28),0 0 0 2px rgba(11,47,57,.06)}
.gr{position:absolute;inset:0;background-image:url("__G__");mix-blend-mode:overlay;opacity:.35;z-index:30;pointer-events:none}
'''.replace('__G__',GRAIN)
    def dev(name,w,x,y,rot=0,z=5):
        cw,ch,u=img(name); b=12; r=int(w*.12); h=int((w-2*b)*ch/cw)+2*b
        return f'<div class=dev style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;padding:{b}px;transform:rotate({rot}deg);z-index:{z}"><img src="{u}" style="border-radius:{r-b}px"></div>'
    def fc(name,w,x,y,rot=0):
        cw,ch,u=img(name); h=int(w*ch/cw)
        return f'<img class=fc src="{u}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
    def fr(bg,fg,body):
        bars=''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n))
        return f'<html><head><style>{css}</style></head><body><div class=s style="background:{bg};color:{fg}"><div class=hd><div class=lg>ada<b>\'kolay</b></div><div class=pr>{bars}</div></div>{body}<div class=gr></div></div></body></html>'
    def tx(lb,h,sb=''):
        return f'<div class=lb>{lb}</div><div class=h>{h}</div>'+(f'<div class=sb>{sb}</div>' if sb else '')
    E='<em>'; Z='</em>'
    light=f'radial-gradient(900px 600px at 100% 0%,#FFE3D4 0%,transparent 60%),{PAPER}'
    dark=f'radial-gradient(1000px 700px at 100% 100%,#14606E 0%,transparent 60%),{NAVY}'
    if i==0:
        b=f'<div class=lb style="top:300px">YENİ · ADALAR UYGULAMASI</div><div class=h style="top:360px;font-size:118px;line-height:1.04">Hava durumu<br>ve {E}acil<br>numaralar.{Z}</div>'
        b+=dev('h_kesfet',560,60,1010,-5,4)+dev('h_acil',560,470,1130,4,5)
        return fr(dark,'#fff',b)
    if i==1:
        b=tx('HAVA DURUMU',f'Seni hava<br>{E}karşılasın.{Z}','Uygulamayı açtığında, isminin altında.')
        sc=(760-24)/1170; cx=160+12+50*sc; cy=700+12+165*sc
        b+=dev('h_kesfet',760,160,700,0,4)
        b+=f'<div style="position:absolute;left:{cx-10:.0f}px;top:{cy-10:.0f}px;width:{565*sc+20:.0f}px;height:{83*sc+20:.0f}px;border-radius:99px;border:5px solid #FF5A2D;box-shadow:0 0 0 8px rgba(255,90,45,.18),0 0 40px rgba(255,90,45,.45);z-index:9"></div>'
        return fr(light,NAVY,b)
    if i==2:
        b=tx('LİSTE',f'Dokun,<br>{E}tüm adalar.{Z}','Adalar ve diğer yerler, tek listede.')
        b+=dev('h_liste',760,160,700,0,4)
        return fr(dark,'#fff',b)
    if i==3:
        b=f'<div class=lb style="color:#fff">ACİL NUMARALAR</div><div style="position:absolute;left:0;right:0;top:560px;text-align:center;font-weight:700;font-size:600px;line-height:1;letter-spacing:-.08em;color:#fff;z-index:9">112</div>'
        b+=f'<div class=h style="top:1230px;color:#fff;font-size:104px">Acil durumda<br>tek dokunuş.</div><div class=sb style="top:1540px;color:#fff;opacity:.85">Yalnızca gerçek acil durumlarda arayın.</div>'
        return fr('radial-gradient(1000px 800px at 80% 0%,#E8431A 0%,transparent 60%),#B3261E','#fff',b).replace('color:#FF5A2D','color:#fff').replace('background:#FF5A2D','background:#fff')
    if i==4:
        b=tx('ACİL NUMARALAR',f'Önce 112,<br>{E}sonra tüm liste.{Z}','22 kurum, tek ekranda.')
        b+=dev('h_acil',760,160,700,0,4)
        return fr(light,NAVY,b)
    if i==5:
        b=tx('ADANA GÖRE',f'Adanı seç,<br>{E}numaralar hazır.{Z}','Sağlık, itfaiye, polis ve daha fazlası.')
        b+=dev('h_acil2',760,160,700,0,4)
        return fr(dark,'#fff',b)
    d=os.path.join(_D,'rozetler')
    gp='data:image/png;base64,'+base64.b64encode(open(f'{d}/google-play.png','rb').read()).decode()
    ap='data:image/svg+xml;base64,'+base64.b64encode(open(f'{d}/app-store.svg','rb').read()).decode()
    b=f'<div class=lb style="top:380px">ŞİMDİ İNDİR</div><div class=h style="font-size:150px;top:430px;letter-spacing:-.05em">ada<span style="color:{OR}">\'kolay</span></div><div class=h style="top:740px;font-size:84px">Linke tıkla,<br>indir.</div>'
    b+=f'<div style="position:absolute;left:88px;top:1100px;display:flex;gap:24px;z-index:9"><img src="{gp}" style="height:124px"><img src="{ap}" style="height:124px"></div><div class=sb style="top:1270px;opacity:.8">Google Play ve App Store\'da "adakolay"</div>'
    return fr(dark,'#fff',b)
