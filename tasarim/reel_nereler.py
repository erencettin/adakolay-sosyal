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
.logo{font-weight:700;font-size:52px;letter-spacing:-.04em;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.45)}.logo b{color:#FF5A2D}
.hd{position:absolute;left:60px;right:60px;top:170px;display:flex;justify-content:space-between;align-items:center;z-index:3}
.pill{font-weight:600;font-size:26px;padding:14px 30px;border-radius:99px;letter-spacing:.05em;color:#fff;background:#FF5A2D}
.ph{position:absolute;left:0;top:0;width:1080px;height:900px;overflow:hidden;border-radius:0 0 64px 64px}.ph img{width:1080px;height:900px;object-fit:cover;display:block}
.ph:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 38%,rgba(0,0,0,0) 70%,rgba(0,0,0,.35) 100%)}
.cr{position:absolute;right:34px;top:852px;z-index:3;font-size:19px;color:rgba(255,255,255,.85);font-weight:500;text-shadow:0 1px 6px rgba(0,0,0,.6)}
.kick{position:absolute;left:60px;top:970px;font-weight:600;font-size:26px;letter-spacing:.14em;color:#FF5A2D}
h1{position:absolute;left:60px;right:60px;top:1040px;font-weight:700;font-size:96px;line-height:1.04;letter-spacing:-.04em}
.sub{position:absolute;left:60px;right:60px;top:1270px;font-size:40px;line-height:1.35;font-weight:500}
.ex{position:absolute;left:60px;right:60px;top:1510px;display:flex;flex-wrap:wrap;gap:18px}
.chip{font-weight:600;font-size:34px;padding:20px 38px;border-radius:99px}
.bdg{display:flex;gap:22px;align-items:center}.bdg img{height:120px}
.tile{border-radius:34px;overflow:hidden;box-shadow:0 18px 40px rgba(23,20,18,.22);width:490px;height:400px}.tile img{width:100%;height:100%;object-fit:cover;display:block}'''
def photo_scene(photo, credit, bg, fg, sub_c, kick, h1, sub, extra=''):
    return (f'<style>{CSS}</style><body style="background:{bg};color:{fg}"><div class=ph><img src="{uri(IMG+photo+".png")}"></div>'
            f'<div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>{kick[1]}</div></div><div class=cr>{credit}</div>'
            f'<div class=kick>{kick[0]}</div><h1>{h1}</h1><div class=sub style="color:{sub_c}">{sub}</div><div class=ex>{extra}</div></body>')
def banner_extra():
    w, h = Image.open(IMG + 'home.png').size
    return f'<img src="{uri(IMG+"home.png")}" style="width:960px;border-radius:36px;box-shadow:0 22px 50px rgba(0,0,0,.4);display:block">'
def tiles():
    t = ''.join(f'<div class=tile><img src="{uri(IMG+f"kart{i}.png")}"></div>' for i in range(1, 5))
    return (f'<style>{CSS}</style><body style="background:#F8F5F2;color:#171412"><div style="position:absolute;width:900px;height:900px;border-radius:50%;right:-420px;top:-440px;background:#FBD5C5"></div>'
            '<div class=hd style="top:190px"><div class=logo style="text-shadow:none;color:#171412">ada<b>\'kolay</b></div><div class=pill style="background:#171412">ADANI SEÇ</div></div>'
            '<div style="position:absolute;left:60px;right:60px;top:330px"><div style="font-weight:700;font-size:100px;line-height:1.04;letter-spacing:-.04em">Hangi<br>adadasın?</div>'
            '<div style="font-size:40px;line-height:1.35;font-weight:500;color:#5a504a;margin-top:26px">Adayı seç, gezilecek yerleri ve rotaları gösterelim.</div></div>'
            f'<div style="position:absolute;left:50px;top:800px;display:grid;grid-template-columns:490px 490px;gap:30px 30px">{t}</div></body>')
def panel():
    return (f'<style>{CSS}</style><body style="background:#0E3B47;color:#fff"><div style="position:absolute;width:900px;height:900px;border-radius:50%;left:-460px;top:-420px;background:#0F6B78"></div>'
            '<div class=hd style="top:190px"><div class=logo>ada<b>\'kolay</b></div><div class=pill>ADA SAYFASI</div></div>'
            '<div style="position:absolute;left:60px;right:60px;top:330px"><div style="font-weight:700;font-size:96px;line-height:1.04;letter-spacing:-.04em">Öne çıkanlar,<br><span style="color:#FF5A2D">mutlaka görülmeli.</span></div>'
            '<div style="font-size:40px;line-height:1.35;font-weight:500;color:#CFE3E6;margin-top:26px">Büyükada: 21 yer, 3 rota. Adayı tanı: 27 sayfa.</div></div>'
            f'<div style="position:absolute;left:0;right:0;top:740px;display:flex;justify-content:center"><img src="{uri(IMG+"detay_panel.png")}" style="width:960px;border-radius:44px;box-shadow:0 30px 70px rgba(0,0,0,.45);display:block"></div></body>')
def cta():
    g, a = uri(H + '/rozetler/google-play.png'), uri(H + '/rozetler/app-store.svg')
    return (f'<style>{CSS}</style><body style="background:#171412;color:#fff"><div class=ph><img src="{uri(IMG+"foto_buyukada.png")}"></div>'
            '<div class=hd><div class=logo>ada<b>\'kolay</b></div><div class=pill>ADALAR UYGULAMASI</div></div>'
            '<div style="position:absolute;left:60px;right:60px;top:980px"><div style="font-weight:700;font-size:140px;line-height:1;letter-spacing:-.045em">Linke tıkla,<br><span style="color:#FF5A2D">indir.</span></div>'
            f'<div class=bdg style="margin-top:60px"><img src="{g}"><img src="{a}"></div>'
            '<div style="margin-top:44px;font-size:38px;font-weight:500;line-height:1.35;color:#d8d0c9">Google Play ve App Store\'da "adakolay".</div>'
            '<div style="margin-top:40px;display:flex;flex-wrap:wrap;gap:14px">'
            + ''.join(f'<span style="background:#262220;border:1.5px solid #3a3430;border-radius:99px;padding:14px 28px;font-weight:600;font-size:30px">{x}</span>' for x in ['Kınalıada', 'Burgazada', 'Heybeliada', 'Büyükada']) + '</div></div></body>')
ORG = '<span style="color:#FF5A2D">%s</span>'
def islands():
    u = ''
    for h, t in [('hey', 'Adayı tanı · 12 sayfa'), ('bur', 'Adayı tanı · 11 sayfa'), ('kin', 'Adayı tanı · 11 sayfa')]:
        u += (f'<div style="position:relative;width:960px"><img src="{uri(IMG+"hero_"+h+".png")}" style="width:960px;border-radius:36px;display:block;box-shadow:0 18px 40px rgba(23,20,18,.22)">'
              f'<span style="position:absolute;right:22px;bottom:20px;background:#fff;color:#171412;font-weight:600;font-size:28px;padding:12px 26px;border-radius:99px">{t}</span></div>')
    return (f'<style>{CSS}</style><body style="background:#F8F5F2;color:#171412"><div style="position:absolute;width:900px;height:900px;border-radius:50%;right:-420px;top:-440px;background:#FBD5C5"></div>'
            '<div class=hd style="top:190px"><div class=logo style="text-shadow:none;color:#171412">ada<b>\'kolay</b></div><div class=pill style="background:#171412">HER ADANIN REHBERİ</div></div>'
            '<div style="position:absolute;left:60px;right:60px;top:330px"><div style="font-weight:700;font-size:96px;line-height:1.04;letter-spacing:-.04em">Dört ada,<br><span style="color:#FF5A2D">dört rehber.</span></div></div>'
            f'<div style="position:absolute;left:60px;top:700px;display:flex;flex-direction:column;gap:34px">{u}</div></body>')
S = [
 (3.4, photo_scene('foto_buyukada', '', '#171412', '#fff', '#d8d0c9', ('GEZİ REHBERİ', 'YENİ'), 'Adada nereyi<br>' + ORG % 'gezmeli?', 'Uygulamada artık bir gezi rehberi var.', banner_extra())),
 (4.0, tiles()),
 (3.8, panel()),
 (4.0, photo_scene('foto_iskele', 'Görsel: Wikimedia Commons, CC BY-SA 3.0, Darwinek', '#F3E5D8', '#171412', '#5a504a', ('TARİHİ YAPI', 'TARİHİ YERLER'), 'Büyükada<br>' + ORG % 'İskelesi.', 'Adaya vapurla gelenler önce burada karşılanır.',
        '<span class=chip style="background:#171412;color:#fff">Tarihi yapı</span><span class=chip style="background:#fff;color:#171412;box-shadow:0 8px 0 rgba(23,20,18,.08)">Haritada göster</span>')),
 (3.8, photo_scene('foto_saray', 'Görsel: Wikimedia Commons, CC BY-SA 4.0, Metuboy', '#171412', '#fff', '#d8d0c9', ('TARİHİ YAPI', 'TARİHİ YERLER'), 'Splendid<br>' + ORG % 'Palace Oteli.', 'Adanın görkemli yazlık otel dönemini temsil eder.',
        '<span class=chip style="background:#FF5A2D;color:#fff">Tarihi yapı</span><span class=chip style="background:#262220;border:1.5px solid #3a3430">Haritada göster</span>')),
 (4.0, islands()),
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
