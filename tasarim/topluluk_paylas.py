# Topluluk modülü: "nasıl paylaşırsın" 5 slaytlık carousel (1080x1350) + story (1080x1920).
# Ekranlar uygulamadaki Topluluk akışı ve "Gönderi oluştur" ekranından esinlenerek yeniden çizildi; gönderiler ÖRNEKTİR (gerçek kullanıcı içeriği kullanılmaz).
import asyncio, os, base64
from playwright.async_api import async_playwright
OUT=os.environ.get('OUT','../2026-12-11'); os.makedirs(OUT,exist_ok=True)
D=os.path.dirname(os.path.abspath(__file__))
def uri(p,mt): return f'data:{mt};base64,'+base64.b64encode(open(os.path.join(D,'rozetler',p),'rb').read()).decode()
GP=uri('google-play.png','image/png'); AP=uri('app-store.svg','image/svg+xml')
CSS='''*{box-sizing:border-box;margin:0;padding:0}:root{--o:#FF5A2D;--d:#171412;--c:#F8F5F2}
body{width:1080px;font-family:'Poppins',sans-serif;overflow:hidden}
.c{position:relative;width:1080px;overflow:hidden}.post .c{height:1350px;padding:76px 72px}.story .c{height:1920px;padding:170px 80px}
.logo{font-weight:700;font-size:48px;letter-spacing:-.04em}.logo b{color:var(--o)}
.hd{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:3}
.pill{background:var(--o);color:#fff;font-weight:600;font-size:27px;padding:13px 28px;border-radius:99px}
.cnt{font-weight:600;font-size:28px;opacity:.6}
.blob{position:absolute;border-radius:50%}
h1{font-weight:700;letter-spacing:-.035em;line-height:1.05;position:relative;z-index:3}
.eb{display:flex;align-items:center;gap:16px;font-weight:700;font-size:27px;letter-spacing:.18em;color:var(--o);position:relative;z-index:3}.eb:before{content:"";width:56px;height:6px;border-radius:4px;background:var(--o)}
.fc{background:#fff;border-radius:44px;border:2px solid rgba(23,20,18,.08);box-shadow:0 26px 60px rgba(23,20,18,.14);position:relative;z-index:3;overflow:hidden;color:var(--d)}
.fh{display:flex;align-items:center;gap:22px;padding:30px 34px 6px}
.av{width:84px;height:84px;border-radius:50%;background:#FDE6DD;color:var(--o);font-weight:700;font-size:40px;display:flex;align-items:center;justify-content:center}
.nm{font-weight:700;font-size:35px;line-height:1.15}.tm{font-size:26px;color:#8a7f78}
.ex{margin-left:auto;font-weight:700;font-size:22px;letter-spacing:.12em;color:#8a7f78;border:2px solid rgba(23,20,18,.18);border-radius:99px;padding:8px 18px}
.tx{padding:20px 34px 26px;font-size:36px;line-height:1.38}
.med{position:relative;width:100%}.med svg{display:block;width:100%}
.lk{display:flex;align-items:center;gap:14px;padding:20px 34px;font-size:27px;color:#6b615b;font-weight:500}
.ac{display:flex;justify-content:space-between;border-top:2px solid rgba(23,20,18,.08);padding:18px 24px 22px;font-weight:600;font-size:25px;color:#4a413b}
.ac span{display:flex;align-items:center;gap:10px}.ac .on{color:var(--o)}
.btn{display:flex;align-items:center;justify-content:center;gap:16px;border-radius:44px;font-weight:700;font-size:36px;padding:34px 20px;flex:1}
.bdg{display:flex;gap:22px;align-items:center}.bdg img{height:112px}
'''
def sea(kind):
    if kind=='photo':
        return '''<svg viewBox="0 0 960 600"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB38A"/><stop offset=".55" stop-color="#FF7A45"/><stop offset="1" stop-color="#C9442A"/></linearGradient><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d6f84"/><stop offset="1" stop-color="#0E3B47"/></linearGradient></defs>
<rect width="960" height="600" fill="url(#s)"/><circle cx="640" cy="300" r="92" fill="#FFE3B8"/><circle cx="640" cy="300" r="150" fill="#FFE3B8" opacity=".25"/>
<path d="M0 330 Q120 250 250 300 T470 290 Q560 270 600 330 L600 380 L0 380Z" fill="#7a2f33"/><path d="M520 345 Q700 285 960 330 L960 380 L520 380Z" fill="#8c3a36"/>
<rect y="370" width="960" height="230" fill="url(#w)"/><g stroke="#FFD2A8" stroke-width="5" stroke-linecap="round" opacity=".8"><path d="M520 400h240M560 430h160M590 460h100M620 495h40"/></g>
<g fill="#171412"><rect x="150" y="360" width="150" height="26" rx="8"/><rect x="190" y="334" width="70" height="30" rx="6"/></g></svg>'''
    return '''<svg viewBox="0 0 960 600"><defs><linearGradient id="s2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD7DC"/><stop offset="1" stop-color="#E3F3F4"/></linearGradient><linearGradient id="w2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14808E"/><stop offset="1" stop-color="#0E3B47"/></linearGradient></defs>
<rect width="960" height="600" fill="url(#s2)"/><circle cx="800" cy="130" r="58" fill="#FFF3D6"/>
<path d="M0 350 Q150 270 300 330 T560 320 L560 380 L0 380Z" fill="#3f7d6e"/><rect y="370" width="960" height="230" fill="url(#w2)"/>
<g stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"><path d="M60 430h200M120 470h260M600 510h220M500 450h120"/></g>
<g><path d="M330 420h360l-40 70H370z" fill="#fff"/><rect x="390" y="350" width="240" height="74" rx="14" fill="#fff"/><rect x="430" y="300" width="150" height="56" rx="12" fill="#fff"/><g fill="#0E6F7C"><rect x="415" y="372" width="50" height="34" rx="6"/><rect x="480" y="372" width="50" height="34" rx="6"/><rect x="545" y="372" width="50" height="34" rx="6"/></g><rect x="360" y="430" width="320" height="12" fill="#FF5A2D"/></g></svg>'''
ICO={'like':'<svg width="34" height="34" viewBox="0 0 24 24" fill="currentColor"><path d="M2 10h4v11H2zM8 10l4-8a2 2 0 0 1 2 2v4h6a2 2 0 0 1 2 2l-2 9a2 2 0 0 1-2 1.6H8z"/></svg>',
 'cm':'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H10l-5 4v-4H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/></svg>',
 'rp':'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M17 2l4 4-4 4M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 0 1-3 3H3"/></svg>',
 'sh':'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M10 7V3L3 11l7 8v-4c6 0 9 2 11 6 0-7-4-12-11-14z"/></svg>'}
def actions(on=''):
    return f'<div class=ac><span class="{"on" if on else ""}">{ICO["like"]}Beğen</span><span>{ICO["cm"]}Yorum yap</span><span>{ICO["rp"]}Yeniden paylaş</span><span>{ICO["sh"]}Paylaş</span></div>'
def feed(av,name,text='',media='',w=None,likes='',on='',tag=True,acts=True):
    wv=f'width:{w}px;' if w else ''
    return f'<div class=fc style="{wv}"><div class=fh><div class=av>{av}</div><div><div class=nm>{name}</div><div class=tm>Bugün</div></div>{"<div class=ex>ÖRNEK</div>" if tag else ""}</div>'+(f'<div class=tx>{text}</div>' if text else '')+(f'<div class=med>{media}</div>' if media else '')+(f'<div class=lk>👍 {likes}</div>' if likes else '')+(actions(on) if acts else '')+'</div>'
def play(dur='0:24'):
    return f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><div style="width:170px;height:170px;border-radius:50%;background:rgba(23,20,18,.55);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 10px rgba(255,255,255,.35)"><svg width="80" height="80" viewBox="0 0 24 24"><path d="M7 4l14 8-14 8z" fill="#fff"/></svg></div></div><div style="position:absolute;right:26px;bottom:24px;background:rgba(23,20,18,.7);color:#fff;font-weight:600;font-size:28px;padding:8px 20px;border-radius:99px">{dur}</div>'
O='<span style="color:#FF5A2D">'; Z='</span>'
def logo(c,b='#FF5A2D'): return f'<div class=logo style="color:{c}">ada<b style="color:{b}">\'kolay</b></div>'
def head(i,n,c,b='#FF5A2D'): return f'<div class=hd>{logo(c,b)}<div class=cnt style="color:{c}">{i} / {n}</div></div>'
def blobs(c1,c2): return f'<div class=blob style="width:900px;height:900px;right:-380px;top:-300px;background:{c1}"></div><div class=blob style="width:700px;height:700px;left:-320px;bottom:-260px;background:{c2}"></div>'
N=5
def p1():
    return f'''<div class=c style="background:#171412;color:#fff">{blobs('#2a2420','#3b1d12')}
{head(1,N,'#fff')}
<div class=pill style="position:absolute;right:72px;top:150px;z-index:3">Topluluk</div>
<div class=eb style="margin-top:96px">ADALAR UYGULAMASI</div>
<h1 style="font-size:116px;margin-top:26px">Adanın sesi,<br>{O}bir akışta.{Z}</h1>
<div class=fc style="position:absolute;left:72px;right:72px;top:700px;padding:34px 34px 38px;background:#F8F5F2">
<div style="display:flex;align-items:center;gap:20px"><div class=av style="width:70px;height:70px;font-size:34px">A</div><div style="font-size:40px;color:#8a7f78;font-weight:500">Ne düşünüyorsun?</div></div>
<div style="display:flex;gap:22px;margin-top:34px"><div class=btn style="background:#E7EFEA;color:#1d4d35">🖼️ Fotoğraf</div><div class=btn style="background:#F6E4E1;color:#9b2a1f">🎥 Video</div></div></div>
<div style="position:absolute;left:72px;bottom:70px;font-weight:600;font-size:34px;color:#cfc7c0;z-index:3">Yaz, fotoğraf ve video paylaş. Kaydır →</div></div>'''
def p2():
    t='Bu sabah iskelede kahvemi içerken martıların da erken uyandığını fark ettim. ☕ Günaydın komşular!'
    return f'''<div class=c style="background:#F8F5F2;color:#171412">{blobs('#FBD5C5','#FFE9DD')}
{head(2,N,'#171412')}<div class=eb style="margin-top:70px">1 · YAZI PAYLAŞ</div>
<h1 style="font-size:98px;margin-top:24px">Aklındakini<br>{O}yaz.{Z}</h1>
<div style="position:absolute;left:72px;right:72px;top:600px">{feed('A','Adalı Komşu',f'<div style="font-size:44px;line-height:1.38">{t}</div>',likes='Sen ve 4 kişi',on=1)}</div>
<div style="position:absolute;left:72px;bottom:70px;font-weight:500;font-size:34px;color:#5a504a;z-index:3">Bir hikâye anlat, komşuların yorum yapsın.</div></div>'''
def p3():
    return f'''<div class=c style="background:#FBD5C5;color:#171412">{blobs('#FFC2A6','#FFE3D4')}
{head(3,N,'#171412')}<div class=eb style="margin-top:70px">2 · FOTOĞRAF PAYLAŞ</div>
<h1 style="font-size:98px;margin-top:24px">Adanı {O}göster.{Z}</h1>
<div style="position:absolute;left:72px;right:72px;top:470px">{feed('A','Adalı Komşu','Akşam ışığı bir başka. 🌅',sea('photo').replace('viewBox="0 0 960 600"','viewBox="0 90 960 430"'),likes='12 kişi')}</div></div>'''
def p4():
    return f'''<div class=c style="background:#0E3B47;color:#fff">{blobs('#0F6B78','#0B2F39')}
{head(4,N,'#fff')}<div class=eb style="margin-top:70px">3 · VİDEO PAYLAŞ</div>
<h1 style="font-size:98px;margin-top:24px">Anı {O}hareketli{Z}<br>paylaş.</h1>
<div style="position:absolute;left:72px;right:72px;top:540px">{feed('A','Adalı Komşu','Vapur iskeleye yanaşırken. 🎥','<div style="position:relative">'+sea('video').replace('viewBox="0 0 960 600"','viewBox="0 150 960 400"')+play()+'</div>',likes='8 kişi')}</div></div>'''
def p5():
    return f'''<div class=c style="background:#FF5A2D;color:#fff">{blobs('#E84A1F','#FF7A45')}
{head(5,N,'#fff','#171412')}
<div style="position:absolute;left:72px;right:72px;top:290px;z-index:3"><div style="font-weight:700;font-size:28px;letter-spacing:.18em">ŞİMDİ İNDİR</div>
<div style="font-weight:800;font-size:150px;letter-spacing:-.055em;line-height:1;margin-top:20px">ada<span style="color:#171412">'kolay</span></div>
<h1 style="font-size:100px;margin-top:40px">Linke tıkla,<br>indir.</h1>
<div class=bdg style="margin-top:60px"><img src="{GP}"><img src="{AP}"></div>
<div style="font-size:34px;font-weight:600;margin-top:30px">Google Play ve App Store'da "adakolay"</div>
<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:44px">{''.join(f'<span style="background:#171412;color:#fff;font-weight:700;font-size:28px;padding:14px 28px;border-radius:99px">{a}</span>' for a in ['Kınalıada','Burgazada','Heybeliada','Büyükada'])}</div></div></div>'''
def story():
    def tilt(h,r,x,y,w): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:3">{h}</div>'
    return f'''<div class=c style="background:#F8F5F2;color:#171412">{blobs('#FBD5C5','#FFE3D4')}
<div class=hd>{logo('#171412')}<div class=pill>Topluluk</div></div>
<h1 style="font-size:122px;margin-top:70px">Yaz,<br>{O}çek,{Z}<br>paylaş.</h1>
{tilt(feed('A','Adalı Komşu','Günaydın komşular! ☕',acts=False),-3,80,700,780)}
{tilt(feed('A','Adalı Komşu','',sea('photo').replace('viewBox="0 0 960 600"','viewBox="0 190 960 300"'),acts=False),2.5,170,950,780)}
{tilt(feed('A','Adalı Komşu','','<div style="position:relative">'+sea('video').replace('viewBox="0 0 960 600"','viewBox="0 200 960 300"')+play()+'</div>',acts=False),-2,70,1250,780)}
</div>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for k,f in enumerate([p1,p2,p3,p4,p5],1):
            await pg.set_viewport_size({'width':1080,'height':1350})
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body class=post>{f()}</body></html>'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/topluluk_paylas_{k}.jpg',type='jpeg',quality=93)
        await pg.set_viewport_size({'width':1080,'height':1920})
        await pg.set_content(f'<html><head><style>{CSS}</style></head><body class=story>{story()}</body></html>'); await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/topluluk_paylas_story.jpg',type='jpeg',quality=93)
        await b.close()
asyncio.run(main())
