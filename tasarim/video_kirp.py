# Kullanıcının yüklediği 16:9 POS tanıtım videosundan 9:16 reels + post üretir (adakolaypos).
# Kullanım: SRC=video.mp4 OUT=/abs/klasor python3 video_kirp.py [reel1 reel2 reel3 post]
# Kurallar: sabit kırpım (zoom/titreme yok), yalnızca fade geçişi, müzik = videonun kendi sesi (kullanıcı isteği).
import os, sys, subprocess, asyncio, shutil
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ['SRC']; OUT = os.environ['OUT']; os.makedirs(OUT, exist_ok=True)
W = '/tmp/vk_work'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
MUSIC = SRC
CSS = '''*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1920px;background:#171412;font-family:'Poppins',sans-serif;color:#fff;overflow:hidden;position:relative}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;right:-420px;top:-380px;background:radial-gradient(circle,rgba(255,90,45,.30),rgba(255,90,45,0) 70%)}
.hd{position:absolute;left:40px;right:40px;top:200px;display:flex;justify-content:space-between;align-items:center}
.logo{font-weight:700;font-size:52px;letter-spacing:-.04em}.logo b{color:#FF5A2D}
.pill{background:#FF5A2D;font-weight:600;font-size:26px;padding:14px 30px;border-radius:99px;letter-spacing:.05em}
h1{position:absolute;left:40px;right:40px;top:330px;font-weight:700;font-size:84px;line-height:1.06;letter-spacing:-.03em}h1 em{font-style:normal;color:#FF5A2D}
.card{position:absolute;left:36px;border:4px solid #3a3430;border-radius:6px}
.bl{position:absolute;left:40px;right:40px;display:flex;flex-direction:column;gap:18px}
.li{display:flex;gap:22px;align-items:center;font-weight:600;font-size:44px;line-height:1.15}.li:before{content:'✓';color:#FF5A2D;font-weight:700;font-size:52px}
.cta{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 60px;gap:34px}
.cta .big{font-weight:700;font-size:150px;line-height:1;letter-spacing:-.045em}.cta .big em{font-style:normal;color:#FF5A2D}
.cta .t{font-weight:600;font-size:52px;line-height:1.2}.bar{position:absolute;left:0;right:0;top:1500px;height:130px;background:#FF5A2D;display:flex;align-items:center;justify-content:space-between;padding:0 60px;font-weight:700;font-size:42px}
'''
VY = 690; VW = 1000  # video bloğu: x=40, y=VY, genişlik 1000
def bg_html(pill, h1, bullets, vh, vw=VW):
    li = ''.join(f'<div class=li><div>{b}</div></div>' for b in bullets)
    by = VY + vh + 60
    return (f'<style>{CSS}</style><div class=glow></div><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>{pill}</div></div>'
            f'<h1>{h1}</h1><div class=card style="top:{VY-4}px;width:{vw+8}px;height:{vh+8}px;left:{(1080-vw)//2-4}px"></div><div class=bl style="top:{by}px">{li}</div>')
def cta_html():
    return (f'<style>{CSS}</style><div class=glow></div><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>ÜCRETSİZ DENEME</div></div>'
            '<div class=cta><div class=big>14 gün<br><em>ücretsiz</em><br>deneyin.</div><div class=t>Kart bilgisi istemiyoruz.<br>pos.adakolay.com adresine girin<br>ya da bizi arayın.</div></div>'
            '<div class=bar><span>pos.adakolay.com</span><span>DM veya arayın</span></div>')

# SES = videonun kendi anlatımı + müziği. Her sahnenin sesi VE görüntüsü kaynakta AYNI zaman aralığından alınır (ağız-ekran uyumu),
# ekrandaki yazılar anlatımdaki cümlelerle aynıdır (tasarim/video_sozler.json: faster-whisper kelime zamanları ile çıkarıldı).
# sahne: (kısa ad, pill, başlık, [maddeler], t0, t1, cx, cw)   | ('cta0',) anlatımlı kapanış (136.45-140.0) | ('cta',) müziğin doğal finali (144.93-149.3)
REELS = {
 'reklam': [  # EN İYİ: kasa programı + sipariş + patron cebinizde; anlatımlı + müzikli finalle biter
  ('a1','KASA PROGRAMI','Restoran, kafe<br>ve büfe için<br><em>kasa programı.</em>',['Kasa bilgisayarında çalışır'],0.0,5.95,0,1280),
  ('a2','SİPARİŞ','Sipariş kasadan<br><em>böyle girilir.</em>',['Solda masanın adisyonu','Ortada menü grupları, sağda ürünler'],12.8,20.2,0,960),
  ('a5','PATRON','Günün cirosu ve<br><em>açık adisyonlar.</em>',['Hepsi cebinizde','İptal ve ikramda bildirim gelir'],118.4,123.45,40,720),
  ('cta',)],
 'cep': [
  ('c1','GARSON','Garson uygulaması<br><em>telefonda, tablette.</em>',['Kendi şifresiyle girer, siparişi masada yazar','Kasaya gidip gelmez'],96.4,105.9,460,820),
  ('c2','GARSON','Yemek çıkınca<br><em>telefon titrer.</em>',['Mutfak yemeği çıkarınca telefon titrer','İnternet kesilse bile sipariş almaya devam eder'],106.0,111.3,460,820),
  ('c4','PATRON','Birden fazla şube,<br><em>yan yana.</em>',['Günün cirosu, açık adisyonlar cebinizde','İptal ve ikramda bildirim gelir'],118.4,128.5,40,720),
  ('cta',)],
 'hesap': [
  ('h1','ÖDEME','Hesap almak<br><em>da kolay.</em>',['Tutarı yazıp ödeme türüne basarsınız','Hesabı kişi sayısına ya da ürüne göre bölersiniz'],66.0,75.9,0,1240),
  ('h2','GÜN SONU','Akşam kasayı sayıp<br><em>gün sonuna alın.</em>',['Eksik ya da fazla varsa program yazar'],81.0,86.6,20,1240),
  ('h3','RAPORLAR','Saatlik satış,<br><em>ürün satışı.</em>',['Garson satışı, iptaller ve ikramlar raporlarda'],87.0,92.6,20,1240),
  ('cta',)],
}
def run(c): subprocess.run(c, check=True)
async def shots(pg, name, html):
    await pg.set_content(f'<html><body>{html}</body></html>'); await pg.wait_for_timeout(400)
    await pg.screenshot(path=f'{W}/{name}.png')
CTA0=(136.45,140.0); CTAF=(140.9,149.30)   # anlatımın kapanışı: '14 gün ücretsiz deneyin. Kart bilgisi istemiyoruz. pos.adakolay.com adresine girin ya da bizi arayın.'
def cta0_html():
    return (f'<style>{CSS}</style><div class=glow></div><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>BAŞLAMAK KOLAY</div></div>'
            '<div class=cta><div class=big style="font-size:104px">Başlamak için<br><em>Windows<br>bilgisayar</em><br>ve fiş yazıcısı<br>yeter.</div></div>'
            '<div class=bar><span>Ücretsiz demo için DM</span><span>pos.adakolay.com</span></div>')
def make(name, beats):
    fd = 0.25; vids = []; auds = []; durs = []
    for i, b in enumerate(beats):
        out = f'{W}/{name}_{i}.mp4'
        if b[0] in ('cta0', 'cta'):
            t0, t1 = CTA0 if b[0] == 'cta0' else CTAF; d = t1 - t0
            run(['ffmpeg','-y','-v','error','-loop','1','-i',f'{W}/{name}_{i}.png','-t',f'{d:.3f}','-r','30','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',out])
        else:
            _, pill, h1, bl, t0, t1, cx, cw = b; d = t1 - t0
            vw = 760 if cw <= 720 else VW; vh = round(vw * 720 / cw / 2) * 2
            fc = f'[1:v]crop={cw}:720:{cx}:0,scale={vw}:{vh}:flags=lanczos[v];[0:v][v]overlay={(1080-vw)//2}:{VY}'
            run(['ffmpeg','-y','-v','error','-loop','1','-i',f'{W}/{name}_{i}.png','-ss',f'{t0}','-t',f'{d:.3f}','-i',SRC,'-filter_complex',fc,'-an','-r','30','-t',f'{d:.3f}','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',out])
        aud = f'{W}/{name}_{i}.wav'
        fade = f',afade=t=in:d=0.04' + (f',afade=t=out:st={d-0.35:.3f}:d=0.35' if i == len(beats)-1 else '')
        run(['ffmpeg','-y','-v','error','-ss',f'{t0}','-t',f'{d:.3f}','-i',SRC,'-vn','-af','aresample=44100,aformat=channel_layouts=stereo'+fade,aud])
        vids.append(out); auds.append(aud); durs.append(d)
    ins = []
    for v in vids: ins += ['-i', v]
    for a_ in auds: ins += ['-i', a_]
    n = len(vids); fc = ''; cur = '[0:v]'; off = 0
    for i in range(1, n):
        off += durs[i-1] - fd; nxt = f'[x{i}]'
        fc += f'{cur}[{i}:v]xfade=transition=fade:duration={fd}:offset={off:.3f}{nxt};'; cur = nxt
    ac = f'[{n}:a]'
    for i in range(1, n):
        fc += f'{ac}[{n+i}:a]acrossfade=d={fd}:c1=tri:c2=tri[ax{i}];'; ac = f'[ax{i}]'
    total = sum(durs) - fd * (n-1)
    mp4 = f'{OUT}/reel_pos_{name}_muzikli.mp4'
    run(['ffmpeg','-y','-v','error',*ins,'-filter_complex',fc.rstrip(';'),'-map',cur,'-map',ac,'-t',f'{total:.3f}','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',mp4])
    run(['ffmpeg','-y','-v','error','-ss','2.0','-i',mp4,'-frames:v','1','-q:v','2',f'{OUT}/reel_pos_{name}_cover.jpg'])
    print(name, round(total,1), 's')
async def main(which):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
        for name, beats in REELS.items():
            if which and name not in which: continue
            for i, bt in enumerate(beats):
                if bt[0] == 'cta': await shots(pg, f'{name}_{i}', cta_html())
                elif bt[0] == 'cta0': await shots(pg, f'{name}_{i}', cta0_html())
                else:
                    cw = bt[7]; vw = 760 if cw <= 720 else VW; vh = round(vw*720/cw/2)*2
                    await shots(pg, f'{name}_{i}', bg_html(bt[1], bt[2], bt[3], vh, vw))
        await b.close()
    for name, beats in REELS.items():
        if which and name not in which: continue
        make(name, beats)
which = [a for a in sys.argv[1:]]
asyncio.run(main(which))
