# Yeni reel kompozisyonları (statik kareler; yalnızca sahneler arası geçiş). Metin odaklı, telefon çerçevesi yok.
import os, base64
import film
from film import TH, frame, cta, GRAIN
O='<span style="color:#FF5A2D">'; Z='</span>'; OT='<span style="color:#0E6F7C">'
# ek ikonlar (80x80, beyaz; kendi çizimimiz, marka/logo değil)
PAW='<g fill="#fff"><ellipse cx="40" cy="52" rx="16" ry="13"/><ellipse cx="17" cy="38" rx="7" ry="9"/><ellipse cx="30" cy="22" rx="7" ry="10"/><ellipse cx="50" cy="22" rx="7" ry="10"/><ellipse cx="63" cy="38" rx="7" ry="9"/></g>'
SCIS='<g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M22 14L58 62M58 14L22 62"/></g><g fill="#fff"><circle cx="20" cy="66" r="9"/><circle cx="60" cy="66" r="9"/></g><g fill="#FF5A2D"><circle cx="20" cy="66" r="3.5"/><circle cx="60" cy="66" r="3.5"/></g>'
WRENCH='<path d="M58 8a18 18 0 0 0-17 24L12 61a8 8 0 0 0 11 11l29-29A18 18 0 0 0 72 26l-11 11-10-3-3-10 11-11z" fill="#fff"/>'
CLOCK='<circle cx="40" cy="40" r="30" fill="#fff"/><path d="M40 22v20l14 8" stroke="#FF5A2D" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
EX={'paw':PAW,'scis':SCIS,'wrench':WRENCH,'clock':CLOCK}
def sv(IC,k,s): return f'<svg width="{s}" height="{s}" viewBox="0 0 80 80">{EX.get(k) or IC[k]}</svg>'

def html_yerel(i,n,IC):
    # kompozisyon: büyük daire rozet + altında "bilet" paneli; hook ve kapanışta chip sütunu
    def circ(k,x,y,d,col='#0E6F7C'):
        return (f'<div style="position:absolute;left:{x-60}px;top:{y-60}px;width:{d+120}px;height:{d+120}px;border-radius:50%;border:3px solid rgba(14,111,124,.22);z-index:3"></div>'
                f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{col};display:flex;align-items:center;justify-content:center;box-shadow:0 20px 0 rgba(14,59,71,.18);z-index:6">{sv(IC,k,int(d*.58))}</div>')
    def ticket(rows,y):
        o=f'<div style="position:absolute;left:80px;right:80px;top:{y}px;z-index:8;background:#fff;border-radius:48px;padding:12px 0;box-shadow:0 18px 0 rgba(14,59,71,.12)">'
        for k,r in enumerate(rows):
            o+=f'<div style="display:flex;align-items:center;gap:28px;padding:34px 48px;{"border-top:3px dashed rgba(14,111,124,.25)" if k else ""}"><div style="min-width:60px;height:60px;border-radius:50%;background:#0E6F7C;display:flex;align-items:center;justify-content:center"><svg width="34" height="34" viewBox="0 0 80 80"><path d="M16 42l16 16 32-36" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div style="font-weight:600;font-size:46px;letter-spacing:-.025em;color:#0E3B47">{r}</div></div>'
        return o+'</div>'
    def tt(eb,t,y=300,fs=104):
        return f'<div style="position:absolute;left:80px;right:80px;top:{y}px;z-index:8"><div class=eb style="color:#0E6F7C">{eb}</div><h1 style="font-size:{fs}px">{t}</h1></div>'
    W=(('cross','Nöbetçi eczane'),('paw','Veteriner'),('scis','Berber'),('wrench','Usta'))
    if i==0:
        b=tt('ADALAR UYGULAMASI · YEREL HİZMETLER',f'Adada ihtiyacın olan {OT}kim?{Z}',300,118)
        b+='<div style="position:absolute;left:80px;right:80px;top:880px;z-index:8;display:flex;flex-direction:column;gap:22px">'
        for k,(ic,t) in enumerate(W):
            b+=f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:99px;padding:18px 48px 18px 18px;box-shadow:0 12px 0 rgba(14,59,71,.12);margin-left:{k%2*70}px"><div style="width:110px;height:110px;border-radius:50%;background:#0E6F7C;display:flex;align-items:center;justify-content:center">{sv(IC,ic,66)}</div><div style="font-weight:700;font-size:58px;letter-spacing:-.03em;color:#0E3B47">{t}</div></div>'
        b+='</div>'
        return frame('teal',i,n,b,'?')
    if 1<=i<=4:
        ic,t=W[i-1]
        sub={1:'Nöbetçi eczaneye hızlıca ulaş.',2:'Dostun için veterineri bul.',3:'Berberi listeden seç.',4:'Ustayı aramaya son.'}[i]
        x=(150 if i%2 else 400)
        b=tt(f'{i} · {t.upper()}',f'{t}{" " if False else ""}<br>{OT}tek listede.{Z}',280,112)
        b+=circ(ic,x,800,500)
        b+=ticket([sub],1440)
        return frame('teal',i,n,b,f'0{i}')
    if i==5:
        b=tt('ÇALIŞMA SAATLERİ',f'Çalışma saatleriyle {OT}aynı yerde.{Z}',300,108)
        b+=circ('clock',290,820,500)
        b+=ticket(['Yerel Hizmetler','Bülten, Topluluk, Tarifeler, İlanlar da yanında'],1380)
        return frame('teal',i,n,b)
    return cta(i,n)

def html_net(i,n,IC):
    # kompozisyon: dev tipografi + durum çubuğu; koyu/krem dönüşümlü
    def bar(ok,t,y,light=False):
        c='#2BB673' if ok else '#E8431A'
        bgc='background:rgba(23,20,18,.07);border:3px solid rgba(23,20,18,.22)' if light else 'background:rgba(255,255,255,.12);border:3px solid rgba(255,255,255,.3)'
        return f'<div style="position:absolute;left:80px;top:{y}px;z-index:9;display:inline-flex;align-items:center;gap:22px;{bgc};border-radius:99px;padding:22px 46px;font-weight:700;font-size:44px"><span style="width:26px;height:26px;border-radius:50%;background:{c};box-shadow:0 0 0 10px {c}33"></span>{t}</div>'
    def big(num,eb,t,sub,th,ic,chip=''):
        bg,fg,soft,ac,gl=TH[th]
        tile=f'<div style="position:absolute;right:80px;top:300px;width:260px;height:260px;border-radius:72px;background:#FF5A2D;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 0 rgba(0,0,0,.2);z-index:8">{sv(IC,ic,150)}</div>'
        b=tile+f'<div style="position:absolute;left:70px;top:520px;z-index:2;font-weight:800;font-size:900px;line-height:1;letter-spacing:-.08em;color:transparent;-webkit-text-stroke:4px {ac};opacity:.18">{num}</div>'
        b+=f'<div style="position:absolute;left:80px;right:80px;top:780px;z-index:8"><div class=eb style="color:{ac}">{eb}</div><h1 style="font-size:132px;line-height:1.02">{t}</h1><div style="font-size:54px;line-height:1.35;margin-top:48px;color:{soft};font-weight:500;max-width:860px">{sub}</div></div>'
        return b+(bar(True,chip,1500,th!='ink') if chip else '')
    if i==0:
        b='<div style="position:absolute;left:80px;top:300px;z-index:8;font-weight:700;font-size:34px;letter-spacing:.2em;color:#FF5A2D">İŞLETME SAHİPLERİ İÇİN</div>'
        b+='<div style="position:absolute;left:80px;top:400px;z-index:8;font-weight:800;font-size:190px;line-height:1;letter-spacing:-.06em;text-decoration:line-through;text-decoration-color:#FF5A2D;text-decoration-thickness:14px">İnternet<br>gitti.</div>'
        b+=f'<div style="position:absolute;left:80px;top:1000px;z-index:8;font-weight:800;font-size:260px;line-height:1;letter-spacing:-.07em;color:#FF5A2D">Satış?</div>'
        b+=bar(False,'Bağlantı yok',1380)
        return frame('ink',i,n,b)
    if i==1: return frame('cream',i,n,big('01','VERİTABANI','Kasa bilgisayarında<br>durur.','Bağlantı kesilse de satışa devam edersin.','cream','desk','Veritabanı kasa bilgisayarında'))
    if i==2:
        b=big('02','KESİNTİSİZ',f'Satış {O}devam{Z}<br>eder.','İnternet gitse de kasa çalışır.','ink','wifi','Satış devam ediyor')
        return frame('ink',i,n,b)
    if i==3: return frame('cream',i,n,big('03','YEDEK',f'Günlük {O}otomatik{Z}<br>yedek.','Yedeği sen değil, sistem alır.','cream','disk','Günlük otomatik yedek'))
    if i==4: return frame('ink',i,n,big('04','UYUM',f'Windows<br>{O}10 ve 11.{Z}','Restoran, kafe ve market için ada\'kolay POS.','ink','desk','Windows 10 · Windows 11'))
    b='<div style="position:absolute;left:80px;right:80px;top:330px;z-index:8"><div style="font-weight:700;font-size:30px;letter-spacing:.2em">ÜCRETSİZ DENE</div><div style="font-weight:800;font-size:168px;letter-spacing:-.055em;line-height:1;margin-top:18px">ada<span style="color:#171412">\'kolay</span></div><div style="font-weight:700;font-size:70px;letter-spacing:-.04em;margin-top:24px">POS</div><h1 style="font-size:100px;margin-top:40px">Kart bilgisi<br>istenmez.</h1><div style="font-size:48px;font-weight:600;margin-top:60px">Ücretsiz demo için DM</div><div style="display:inline-block;background:#171412;color:#fff;font-weight:700;font-size:52px;padding:26px 52px;border-radius:99px;margin-top:40px">adakolay.com</div></div>'
    return frame('fire',i,n,b)
