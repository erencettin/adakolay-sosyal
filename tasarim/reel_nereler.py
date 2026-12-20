# adakolayapp reels: "Nereleri gezmeliyim?" (kullanıcının gönderdiği uygulama ekranlarından, telefon çerçevesiz).
# Kullanım: OUT=/abs/klasor python3 reel_nereler.py
# Kurallar: statik kareler, yalnızca fade geçişi (zoom/titreme yok), seslendirme yok, müzik = muzik_parca/spring_in_my_step_silent_partner.mp3 (0:00).
import os, base64, subprocess, asyncio, shutil
from playwright.async_api import async_playwright
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ['OUT']; os.makedirs(OUT, exist_ok=True)
W = '/tmp/nereler_work'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
IMG = H + '/ekran/app/nereler/'; MUSIC = H + '/muzik_parca/spring_in_my_step_silent_partner.mp3'
def uri(p):
    ext = p.rsplit('.', 1)[1]; mt = 'image/svg+xml' if ext == 'svg' else 'image/png'
    return f'data:{mt};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def im(name, h, fade=False):  # ekran görüntüsü kartı: yükseklik h'ye göre ölçeklenir
    w, hh = Image.open(IMG + name + '.png').size
    return f'<img class=shot src="{uri(IMG+name+".png")}" style="height:{h}px;width:{round(w*h/hh)}px'+(';-webkit-mask-image:linear-gradient(#000 82%,transparent 100%);mask-image:linear-gradient(#000 82%,transparent 100%)' if fade else '')+'">'
CSS = '''*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1920px;font-family:'Poppins',sans-serif;overflow:hidden;position:relative}
.blob{position:absolute;border-radius:50%}.hd{position:absolute;left:60px;right:60px;top:190px;display:flex;justify-content:space-between;align-items:center}
.logo{font-weight:700;font-size:52px;letter-spacing:-.04em}.logo b{color:#FF5A2D}.pill{font-weight:600;font-size:26px;padding:14px 30px;border-radius:99px;letter-spacing:.05em;color:#fff;background:#FF5A2D}
h1{position:absolute;left:60px;right:60px;top:300px;font-weight:700;font-size:86px;line-height:1.05;letter-spacing:-.035em}
.sub{position:absolute;left:60px;right:60px;top:500px;font-size:38px;line-height:1.3;font-weight:500}
.stage{position:absolute;left:0;right:0;top:620px;display:flex;justify-content:center}
.shot{display:block;border-radius:40px;box-shadow:0 26px 60px rgba(0,0,0,.28),0 0 0 2px rgba(0,0,0,.08)}
.bdg{display:flex;gap:22px;align-items:center}.bdg img{height:120px}'''
def scene(bg, fg, acc, pill, h1, sub, shot, shape='plain'):
    return (f'<style>{CSS}</style><body style="background:{bg};color:{fg}"><div class=blob style="width:900px;height:900px;right:-420px;top:-440px;background:{acc[0]}"></div>'
            f'<div class=hd><div class=logo style="color:{fg}">ada<b>\'kolay</b></div><div class=pill style="background:{acc[1]}">{pill}</div></div>'
            f'<h1>{h1}</h1><div class=sub style="color:{acc[2]}">{sub}</div><div class=stage>{shot}</div></body>')
def cta():
    g, a = uri(H + '/rozetler/google-play.png'), uri(H + '/rozetler/app-store.svg')
    return (f'<style>{CSS}</style><body style="background:#171412;color:#fff"><div class=blob style="width:1000px;height:1000px;right:-460px;top:-460px;background:#6B2D1B"></div>'
            '<div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>ADALAR UYGULAMASI</div></div>'
            '<div style="position:absolute;left:60px;right:60px;top:560px"><div style="font-weight:700;font-size:150px;line-height:1;letter-spacing:-.045em">Linke tıkla,<br><span style="color:#FF5A2D">indir.</span></div>'
            f'<div class=bdg style="margin-top:70px"><img src="{g}"><img src="{a}"></div>'
            '<div style="margin-top:56px;font-size:40px;font-weight:500;line-height:1.35;color:#d8d0c9">Google Play ve App Store\'da<br>"adakolay".</div>'
            '<div style="margin-top:56px;display:flex;flex-wrap:wrap;gap:14px">'
            + ''.join(f'<span style="background:#262220;border:1.5px solid #3a3430;border-radius:99px;padding:14px 28px;font-weight:600;font-size:30px">{x}</span>' for x in ['Kınalıada', 'Burgazada', 'Heybeliada', 'Büyükada']) + '</div></div></body>')
INK = ('#6B2D1B', '#FF5A2D', '#d8d0c9'); CREAM = ('#FBD5C5', '#171412', '#5a504a'); SEA = ('#0F6B78', '#FF5A2D', '#CFE3E6'); SAND = ('#E9CDB5', '#171412', '#5a504a')
# (süre, html)
S = [
 (3.2, scene('#171412', '#fff', INK, 'GEZİ REHBERİ', 'Adada nereyi<br><span style="color:#FF5A2D">gezmeli?</span>', 'Uygulamada yeni: Nereleri gezmeliyim?', '<div style="display:flex;flex-direction:column;gap:34px;align-items:center">' + im('home', 225) + ''.join(f'<div style="width:960px;background:#262220;border:1.5px solid #3a3430;border-radius:36px;padding:62px 52px;font-weight:700;font-size:66px;letter-spacing:-.03em"><span style="color:#FF5A2D">{n}</span> &nbsp;{t}</div>' for n, t in [('1', 'Tarihi yerler'), ('2', 'Manzaralar'), ('3', 'Rotalar')]) + '</div>')),
 (4.0, scene('#F8F5F2', '#171412', CREAM, 'ADANI SEÇ', 'Önce adanı<br><span style="color:#FF5A2D">seç.</span>', 'Gezilecek yerleri ve rotaları gösterelim.', im('ada', 1000))),
 (3.8, scene('#0E3B47', '#fff', SEA, 'ADA SAYFASI', 'Her ada için<br><span style="color:#FF5A2D">yerler ve rotalar.</span>', 'Büyükada: 17 yer, 3 rota.', im('detay', 1000, True))),
 (3.6, scene('#F8F5F2', '#171412', CREAM, 'ADAYI TANI', 'Adayı tanı:<br><span style="color:#FF5A2D">27 sayfa.</span>', 'Tarihçe ve tarihi yapılar.', im('tur', 1000, True))),
 (4.0, scene('#F3E5D8', '#171412', SAND, 'TARİHİ YAPILAR', 'Tarihi yapılar,<br><span style="color:#FF5A2D">fotoğrafla.</span>', 'Büyükada İskelesi: haritada göster.', im('iskele', 1000, True))),
 (3.8, scene('#171412', '#fff', INK, 'HİKÂYELİ YERLER', 'Taş Mektep gibi<br><span style="color:#FF5A2D">hikâyeli yerler.</span>', 'Her yerin kısa tarihi, görseliyle.', im('tas', 1000, True))),
 (3.4, cta()),
]
def run(c): subprocess.run(c, check=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for i, (d, h) in enumerate(S):
            await pg.set_content(f'<html>{h}</html>'); await pg.wait_for_timeout(500); await pg.screenshot(path=f'{W}/s{i}.png')
        await b.close()
asyncio.run(main())
fd = 0.3; ins = []; fc = ''; cur = '[0:v]'; off = 0
for i, (d, _) in enumerate(S):
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', f'{W}/s{i}.png', '-t', f'{d:.2f}', '-r', '30', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', f'{W}/s{i}.mp4'])
    ins += ['-i', f'{W}/s{i}.mp4']
for i in range(1, len(S)):
    off += S[i-1][0] - fd; fc += f'{cur}[{i}:v]xfade=transition=fade:duration={fd}:offset={off:.2f}[x{i}];'; cur = f'[x{i}]'
total = sum(d for d, _ in S) - fd * (len(S) - 1)
mp4 = f'{OUT}/reel_app_nereler_muzikli.mp4'
run(['ffmpeg', '-y', '-v', 'error', *ins, '-i', MUSIC, '-filter_complex', fc.rstrip(';') + f';[{len(S)}:a]atrim=0:{total:.2f},afade=t=out:st={total-1.2:.2f}:d=1.2,asetpts=PTS-STARTPTS[a]',
     '-map', cur, '-map', '[a]', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', mp4])
run(['ffmpeg', '-y', '-v', 'error', '-ss', '5.4', '-i', mp4, '-frames:v', '1', '-q:v', '2', f'{OUT}/reel_app_nereler_cover.jpg'])
print(round(total, 1), 's')
