# Kullanıcının yüklediği 16:9 POS tanıtım videosundan 9:16 reels + post üretir (adakolaypos).
# Kullanım: SRC=video.mp4 OUT=/abs/klasor python3 video_kirp.py [reel1 reel2 reel3 post]
# Kurallar: sabit kırpım (zoom/titreme yok), yalnızca fade geçişi, müzik = videonun kendi sesi (kullanıcı isteği).
import os, sys, subprocess, asyncio, shutil
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ['SRC']; OUT = os.environ['OUT']; os.makedirs(OUT, exist_ok=True)
W = '/tmp/vk_work'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
MUSIC = SRC  # kullanıcı isteği: müzik = videonun kendi sesi (0:00'dan)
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
def bg_html(pill, h1, bullets, vh):
    li = ''.join(f'<div class=li><div>{b}</div></div>' for b in bullets)
    by = VY + vh + 60
    return (f'<style>{CSS}</style><div class=glow></div><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>{pill}</div></div>'
            f'<h1>{h1}</h1><div class=card style="top:{VY-4}px;width:{VW+8}px;height:{vh+8}px;left:36px"></div><div class=bl style="top:{by}px">{li}</div>')
def cta_html():
    return (f'<style>{CSS}</style><div class=glow></div><div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>RESTORAN · KAFE · MARKET</div></div>'
            '<div class=cta><div class=big>Önce<br><em>dene.</em></div><div class=t>Ücretsiz deneme.<br>Kart bilgisi istenmez.<br>Windows 10 ve 11\'de çalışır.</div></div>'
            '<div class=bar><span>Ücretsiz demo için DM</span><span>pos.adakolay.com</span></div>')

# beat: (kısa ad, pill, başlık, [maddeler], kaynak_t, cx, cw, BAR sayısı)  | CTA: ('cta',) = müziğin doğal bitişi (son 2 bar)
REELS = {
 'reklam': [  # EN İYİ: tüm akışı 24 sn'de gösterir, kancayla açar, CTA ile kapanır
  ('b1','KASA PROGRAMI','Kasa programınız<br><em>bunları yapıyor mu?</em>',['Restoran, kafe ve büfe için','Kasa bilgisayarında çalışır'],5.5,0,1280,2),
  ('b2','SİPARİŞ','Sipariş kasadan<br><em>böyle girilir.</em>',['Porsiyon ve seçenek seç','Yarım, bir, bir buçuk; acılı, acısız'],16,0,960,2),
  ('b3','MASALAR','Masalar:<br><em>liste ya da kroki.</em>',['Boş, dolu, hesap yazıldı','Uzun süredir açık masa ayrı renkte'],39,40,1200,2),
  ('b4','MUTFAK','Mutfak ve<br><em>paket servis.</em>',['Sıcaklar mutfağa, içecekler bara','Mutfak ekranı tarayıcıda açılır'],53,60,1200,2),
  ('b5','GARSON','Garson uygulaması<br><em>cebinde.</em>',['Kendi PIN koduyla girer','Siparişi masada yazar'],99,460,820,2),
  ('cta',)],
 'cep': [
  ('c1','GARSON','Sipariş masada<br><em>telefondan girilir.</em>',['Kendi PIN koduyla girer','Siparişi masada yazar'],98,460,820,2),
  ('c2','GARSON','Yemek hazır,<br><em>telefon titrer.</em>',['Yemek hazır olunca telefon titrer','İnternet kesilse de sipariş alır'],108,460,820,2),
  ('c3','PATRON','Dükkânda değilsin?<br><em>Kasayı yine gör.</em>',['Günün cirosu, açık adisyonlar','İptal ve ikramda bildirim'],118,480,800,2),
  ('c4','PATRON','Birden fazla şube,<br><em>tek telefonda.</em>',['Fiyatı uzaktan değiştirin','Birden fazla şubeyi görün'],125,480,800,2),
  ('cta',)],
 'hesap': [
  ('h1','ÖDEME','Hesabı bölmek<br><em>kasada sorun olmasın.</em>',['Kişi başı bölme','Nakit, kredi kartı, yemek kartı'],68,0,1240,2),
  ('h2','ÖDEME','Ürün seçerek<br><em>kendi fişi.</em>',['Ürün seçerek kendi fişi','Dolar, euro, sterlin ile ödeme'],74,0,1240,2),
  ('h3','GÜN SONU','Gün sonu ve<br><em>raporlar.</em>',['Saatlik satış, ürün satışı','Garson satışı, iptal · ikram · indirim'],86,20,1240,3),
  ('cta',)],
}
def run(c): subprocess.run(c, check=True)
async def shots(pg, name, html):
    await pg.set_content(f'<html><body>{html}</body></html>'); await pg.wait_for_timeout(400)
    await pg.screenshot(path=f'{W}/{name}.png')
GR = lambda n: 0.09 + 0.51 * n          # müzik ritim ızgarası (beat n); 4 beat = 1 bar
END_S, END_E = GR(284), 149.30           # müziğin doğal finali: beat 284'ten dosya sonuna (2 bar + sönüm)
def make(name, beats):
    fd = 0.3; segs = []; durs = []; cum = 0; E = END_E - END_S
    for i, b in enumerate(beats):
        out = f'{W}/{name}_{i}.mp4'
        if b[0] == 'cta':
            d = E
            run(['ffmpeg','-y','-v','error','-loop','1','-i',f'{W}/{name}_{i}.png','-t',f'{d:.3f}','-r','30','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',out])
        else:
            _, pill, h1, bl, t0, cx, cw, bars = b
            L = GR(4*(cum+bars)) - (GR(4*cum) if cum else 0); cum += bars; d = L + fd   # kesimler bar sınırında
            vh = round(VW * 720 / cw / 2) * 2
            fc = f'[1:v]crop={cw}:720:{cx}:0,scale={VW}:{vh}:flags=lanczos[v];[0:v][v]overlay=40:{VY}'
            run(['ffmpeg','-y','-v','error','-loop','1','-i',f'{W}/{name}_{i}.png','-ss',str(t0),'-t',f'{d:.3f}','-i',SRC,'-filter_complex',fc,'-an','-r','30','-t',f'{d:.3f}','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',out])
        segs.append(out); durs.append(d)
    ins = []
    for s_ in segs: ins += ['-i', s_]
    fc = ''; cur = '[0:v]'; off = 0
    for i in range(1, len(segs)):
        off += durs[i-1] - fd
        nxt = f'[x{i}]'
        fc += f'{cur}[{i}:v]xfade=transition=fade:duration={fd}:offset={off:.3f}{nxt};'; cur = nxt
    T = GR(4*cum); total = T + E
    n = len(segs)
    af = (f'[{n}:a]atrim=0:{T:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={T-0.05:.3f}:d=0.05[m];'
          f'[{n}:a]atrim={END_S:.3f}:{END_E:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={E-0.3:.3f}:d=0.3[e];[m][e]concat=n=2:v=0:a=1[a]')
    mp4 = f'{OUT}/reel_pos_{name}_muzikli.mp4'
    run(['ffmpeg','-y','-v','error',*ins,'-i',MUSIC,'-filter_complex',fc.rstrip(';')+';'+af,'-map',cur,'-map','[a]','-t',f'{total:.3f}','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',mp4])
    run(['ffmpeg','-y','-v','error','-ss','2.2','-i',mp4,'-frames:v','1','-q:v','2',f'{OUT}/reel_pos_{name}_cover.jpg'])
    print(name, round(total,1), 's')
async def main(which):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1920})
        for name, beats in REELS.items():
            if which and name not in which: continue
            for i, bt in enumerate(beats):
                if bt[0] == 'cta': await shots(pg, f'{name}_{i}', cta_html())
                else:
                    cw = bt[6]; vh = round(VW*720/cw/2)*2
                    await shots(pg, f'{name}_{i}', bg_html(bt[1], bt[2], bt[3], vh))
        await b.close()
    for name, beats in REELS.items():
        if which and name not in which: continue
        make(name, beats)
which = [a for a in sys.argv[1:]]
asyncio.run(main(which))
