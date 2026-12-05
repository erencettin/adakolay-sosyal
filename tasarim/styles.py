# Reels için ayrı görsel stiller. Her reel kendi stilini kullanır; böylece hepsi aynı şablondan çıkmaz.
# scene(th,i,n,kick,title,body,icon,items) imzası reels.py ile aynıdır; th (tema) burada yok sayılır.
import re
IC={}  # reels.py doldurur

BASE='''*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden}
.s{position:relative;width:1080px;height:1920px;padding:170px 80px 330px;display:flex;flex-direction:column;overflow:hidden}
'''

# ---------- STIL 1: POSTER (Anton, her sahne ayrı renk, döndürülmüş çıkartmalar) ----------
PAL=[('#171412','#fff','#FF5A2D'),('#FF5A2D','#171412','#fff'),('#F8F5F2','#171412','#FF5A2D'),
     ('#171412','#fff','#FF5A2D'),('#FBD5C5','#171412','#FF5A2D'),('#F8F5F2','#171412','#FF5A2D'),('#FF5A2D','#171412','#fff')]
def poster(th,i,n,kick,title,body,icon,items=None):
    if i==0 and 'Kınalıada' in title:
        rows=''.join(f'<div class="isl{" big" if nm=="Büyükada" else ""}"><span>{nm}</span><b>{"→" if nm=="Büyükada" else ""}</b></div>' for nm in ['Kınalıada','Burgazada','Heybeliada','Büyükada'])
        css0=BASE+"""
.s{background:#171412;color:#fff;font-family:'DM Sans',sans-serif}
.logo{font-family:'Poppins';font-weight:700;font-size:48px;letter-spacing:-.04em}.logo b{color:#FF5A2D}
.top{display:flex;justify-content:space-between;align-items:center}.cnt{font-family:'Anton';font-size:44px;letter-spacing:.06em}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center}
.q{font-family:'Anton';text-transform:uppercase;font-size:150px;line-height:1.08;margin-bottom:56px}
.isl{display:flex;justify-content:space-between;align-items:center;font-family:'Anton';text-transform:uppercase;font-size:104px;line-height:1;padding:26px 4px;border-top:2px solid rgba(255,255,255,.28);color:#fff}
.isl b{font-family:'Anton';font-weight:400;font-size:84px}
.isl.big{background:#FF5A2D;color:#171412;border-top:none;border-radius:26px;padding:30px 40px;margin-top:14px}
p{font-size:44px;line-height:1.35;margin-top:48px;font-weight:500;opacity:.85}
"""
        return f'''<html lang="tr"><head><style>{css0}</style></head><body><div class=s>
<div class=top><div class=logo>ada<b>'kolay</b></div><div class=cnt>{i+1:02d} / {n:02d}</div></div>
<div class=mid><div class=q>{kick}</div>{rows}<p>{body}</p></div></div></body></html>'''
    bg,fg,ac=PAL[i%len(PAL)]
    if i==n-1: bg,fg,ac=('#FF5A2D','#171412','#fff')
    t=re.sub(r'<span style="color:#[0-9A-Fa-f]{6}">',f'<span style="color:{ac}">',title)
    card_bg='#fff' if fg=='#fff' else '#171412'
    card_fg='#171412' if fg=='#fff' else '#fff'
    num_c='#FF5A2D'
    css=BASE+f'''.s{{background:{bg};color:{fg};font-family:'DM Sans',sans-serif}}
.logo{{font-family:'Poppins';font-weight:700;font-size:48px;letter-spacing:-.04em}}.logo b{{color:{ac}}}
.top{{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:3}}
.cnt{{font-family:'Anton';font-size:44px;letter-spacing:.06em}}
.ghost{{position:absolute;right:-30px;top:60px;font-family:'Anton';font-size:900px;line-height:1;color:transparent;-webkit-text-stroke:5px {fg};opacity:.16;z-index:0}}
.mid{{flex:1;display:flex;flex-direction:column;justify-content:center;position:relative;z-index:2}}
.stk{{align-self:flex-start;background:{ac};color:{bg};font-family:'Archivo Black';font-size:34px;padding:14px 30px;border-radius:12px;margin-bottom:40px;}}
h1{{font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:160px;line-height:1.1;letter-spacing:.005em}}
.sm h1{{font-size:128px;line-height:1.1}}
p{{font-size:46px;line-height:1.35;margin-top:36px;font-weight:500;max-width:880px}}
.card{{display:flex;gap:30px;align-items:center;border-top:3px solid {fg};padding:26px 0;font-family:'DM Sans';font-weight:700;font-size:50px;letter-spacing:-.01em}}
.card:last-of-type{{border-bottom:3px solid {fg}}}
.card i{{font-style:normal;font-family:'Anton';font-weight:400;color:{ac};font-size:64px;min-width:56px;line-height:1}}
.lst{{margin-top:48px}}
.badge{{width:230px;height:230px;border-radius:50%;background:{ac};display:flex;align-items:center;justify-content:center;margin-bottom:46px;box-shadow:12px 12px 0 {fg}}}
'''
    inv='brightness(0)'
    ic=''  # ikon karosu kullanılmıyor
    _unused=f'<div class=badge><svg width="130" height="130" viewBox="0 0 80 80" style="filter:{inv}">{IC[icon]}</svg></div>' if icon and not items else ''
    its='<div class=lst>'+''.join(f'<div class=card><i>{j+1}</i><span>{x}</span></div>' for j,x in enumerate(items))+'</div>' if items else ''
    k=f'<div class=stk>{kick}</div>' if kick else ''
    return f'''<html lang="tr"><head><style>{css}</style></head><body><div class=s>
<div class=ghost>{i+1}</div>
<div class=top><div class=logo>ada<b>'kolay</b></div><div class=cnt>{i+1:02d} / {n:02d}</div></div>
<div class="mid{' sm' if items else ''}">{ic}{k}<h1>{t}</h1><p>{body}</p>{its}</div></div></body></html>'''

# ---------- STIL 2: EDITORYAL (Lora serif, kağıt zemin, çift çizgili künye) ----------
def editorial(th,i,n,kick,title,body,icon,items=None):
    outro=(i==n-1); intro=(i==0)
    paper,ink=('#1B1713','#F8F5F2') if outro else ('#F8F5F2','#1B1713')
    t=re.sub(r'<span style="color:#[0-9A-Fa-f]{6}">','<em style="color:#FF5A2D;font-style:italic">',title).replace('</span>','</em>')
    css=BASE+f'''.s{{background:{paper};color:{ink};font-family:'DM Sans',sans-serif}}
.mast{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px double {ink};padding-bottom:18px;position:relative;z-index:3}}
.logo{{font-family:'Lora';font-weight:700;font-size:50px;letter-spacing:-.02em}}.logo b{{color:#FF5A2D}}
.no{{font-family:'Lora';font-style:italic;font-size:34px}}
.mid{{flex:1;display:flex;flex-direction:column;justify-content:center;position:relative;z-index:2}}
.lab{{font-weight:700;font-size:30px;letter-spacing:.28em;text-transform:uppercase;margin-bottom:34px;display:flex;align-items:center;gap:22px}}
.lab:after{{content:'';flex:1;height:2px;background:{ink};opacity:.35}}
.stamp{{display:inline-block;border:5px solid #FF5A2D;color:#FF5A2D;font-weight:700;letter-spacing:.2em;font-size:34px;padding:8px 22px;margin-bottom:38px;align-self:flex-start;text-transform:uppercase}}
h1{{font-family:'Lora';font-weight:700;font-size:118px;line-height:1.05;letter-spacing:-.025em}}
p{{font-size:44px;line-height:1.4;margin-top:36px;opacity:.78;max-width:900px}}
.li{{display:flex;gap:28px;align-items:baseline;border-top:2px solid {ink};padding:26px 0;font-size:48px;font-weight:600}}
.li:last-child{{border-bottom:2px solid {ink}}}
.li b{{font-family:'Lora';color:#FF5A2D;font-size:56px;font-weight:700;min-width:60px}}
.q{{position:absolute;right:-40px;top:300px;font-family:'Lora';font-weight:700;font-size:1100px;line-height:1;color:#FF5A2D;opacity:.14;z-index:0}}
'''
    its=''.join(f'<div class=li><b>✓</b><span>{x}</span></div>' for x in (items or []))
    if items: its=f'<div style="margin-top:46px">{its}</div>'
    mark='<div class=q>?</div>' if intro else ''
    lab=f'<div class=lab>{kick}</div>' if kick and not intro else ''
    st=f'<div class=stamp>{kick}</div>' if intro and kick else ''
    return f'''<html lang="tr"><head><style>{css}</style></head><body><div class=s>{mark}
<div class=mast><div class=logo>ada<b>'kolay</b></div><div class=no>Sayfa {i+1} / {n}</div></div>
<div class=mid>{st}{lab}<h1>{t}</h1><p>{body}</p>{its}</div></div></body></html>'''

STYLE={'reel_app_hangi_ada':poster,'reel_pos_sorun_cozum':editorial}


# ---------- STIL 3: MOCKUP (gerçek uygulama ekran görüntüleri + yeniden çizilmiş kilit ekranı) ----------
import base64, os
_D=os.path.dirname(os.path.abspath(__file__))
def _b64(n):
    return 'data:image/png;base64,'+base64.b64encode(open(os.path.join(_D,'ekran',n),'rb').read()).decode()
SH={'e1':dict(f='e1.png',y0=0,y1=1400,ring=[(50,440,1070,525)]),
    'e2':dict(f='e2.png',y0=430,y1=2110,ring=[(60,1900,420,190)]),
    'e3':dict(f='e3.png',y0=1020,y1=2400,ring=[(470,1478,215,115),(50,2205,1070,175)])}
MP=[('#171412','#fff'),('#F8F5F2','#171412'),('#FF5A2D','#171412'),('#171412','#fff'),('#171412','#fff'),('#FBD5C5','#171412'),('#FF5A2D','#171412')]
def mock(th,i,n,kick,title,body,icon,items=None):
    bg,fg=MP[i%len(MP)]
    ac='#fff' if bg=='#FF5A2D' else '#FF5A2D'
    t=re.sub(r'<span style="color:#[0-9A-Fa-f]{6}">',f'<span style="color:{ac}">',title)
    bars=''.join(f'<i style="background:{ac if k==i else fg};opacity:{1 if k==i else .22};width:{54 if k==i else 26}px"></i>' for k in range(n))
    top=f'''<div class=top><div class=logo>ada<b>'kolay</b></div><div class=bars>{bars}</div></div>'''
    css=BASE+f'''.s{{background:{bg};color:{fg};font-family:'DM Sans',sans-serif}}
.logo{{font-family:'Poppins';font-weight:700;font-size:48px;letter-spacing:-.04em}}.logo b{{color:{ac}}}
.top{{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:3}}
.bars{{display:flex;gap:10px;align-items:center}}.bars i{{height:10px;border-radius:6px;display:block}}
.glow{{position:absolute;left:50%;top:1150px;width:1300px;height:1300px;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,{ac} 0%,transparent 62%);opacity:{.16 if bg!='#FF5A2D' else .0};z-index:0}}
.hd{{position:absolute;left:80px;right:80px;top:290px;z-index:3}}
.stk{{display:inline-block;background:{ac};color:{bg};font-family:'Archivo Black';font-size:32px;padding:12px 26px;border-radius:12px;margin-bottom:28px}}
h1{{font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:108px;line-height:1.12;letter-spacing:.01em}}
p{{font-size:40px;line-height:1.35;margin-top:22px;font-weight:500;opacity:.82}}
.ph{{position:absolute;left:50%;top:730px;transform:translateX(-50%);height:870px;border-radius:52px;overflow:hidden;border:2px solid rgba(23,20,18,.18);box-shadow:0 0 0 12px rgba(23,20,18,.92),0 40px 80px rgba(0,0,0,.38);background:#fff;z-index:2}}
.ph img{{position:absolute;left:0;display:block}}
.ring{{position:absolute;border:6px solid #FF5A2D;border-radius:28px;box-shadow:0 0 0 8px rgba(255,90,45,.22)}}
'''
    if icon=='lock':
        css+=''' .lk{position:absolute;inset:0;background:radial-gradient(120% 60% at 50% 105%,rgba(255,90,45,.55),rgba(255,90,45,0) 60%),linear-gradient(180deg,#171412,#241a15)}
.date{position:absolute;top:760px;left:0;right:0;text-align:center;font-size:48px;font-weight:600;color:rgba(255,255,255,.85)}
.clk{position:absolute;top:800px;left:0;right:0;text-align:center;font-family:'Inter';font-weight:200;font-size:330px;line-height:1.1;color:rgba(255,255,255,.92);letter-spacing:-.02em}
.nt{position:absolute;left:70px;right:70px;top:1235px;background:rgba(70,60,55,.78);border:1px solid rgba(255,255,255,.16);border-radius:58px;padding:36px 40px;display:flex;gap:34px;color:#fff;box-shadow:0 24px 50px rgba(0,0,0,.35)}
.ai{width:148px;height:148px;flex:none;border-radius:36px;background:#fff;display:flex;align-items:center;justify-content:center;font-family:'Poppins';font-weight:700;font-size:25px;letter-spacing:-.04em;color:#171412}
.ai b{color:#FF5A2D}
.nb{flex:1}.nh{display:flex;justify-content:space-between;gap:20px;font-weight:700;font-size:42px;line-height:1.2}.nh span{font-weight:500;font-size:34px;color:rgba(255,255,255,.6);white-space:nowrap}
.nx{font-size:40px;line-height:1.3;margin-top:8px;color:rgba(255,255,255,.88)}
.bt{position:absolute;top:1560px;width:132px;height:132px;border-radius:50%;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center}
.lkic{position:absolute;top:690px;left:50%;transform:translateX(-50%)}
.hi{position:absolute;left:50%;top:1860px;transform:translateX(-50%);width:300px;height:10px;border-radius:6px;background:rgba(255,255,255,.7)}
.st2{position:absolute;left:100px;right:100px;top:1215px;height:60px;border-radius:50px;background:rgba(70,60,55,.45)}
'''
        body_html=f'''<div class=lk></div><svg class=lkic width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="rgba(255,255,255,.85)" stroke-width="2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg><div class=date>5 Ara Cmt</div><div class=clk>22:45</div>
<div class=st2></div><div class=nt><div class=ai>ada<b>'kolay</b></div><div class=nb><div class=nh><div>Seferiniz 15 dk sonra kalkıyor</div><span>şimdi</span></div><div class=nx>Mavi Marmara · Bostancı → Kınalıada · 23:00 kalkış. İyi yolculuklar!</div></div></div>
<div class=bt style="left:90px"><svg width="56" height="56" viewBox="0 0 24 24" fill="#fff"><path d="M8 2h8l-1.5 6h-5zM9.5 9h5v3a1 1 0 0 1-1 1h-3a1 1 0 0 1-1-1zM10.5 13h3v8h-3z"/></svg></div><div class=bt style="right:90px"><svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"><path d="M4 8h3l1.5-2h7L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.6"/></svg></div><div class=hi></div>'''
        return f'''<html lang="tr"><head><style>{css}</style></head><body><div class=s>{body_html}{top}<div class=hd><div class=stk>{kick}</div><h1>{t}</h1></div></div></body></html>'''
    ph=''
    if icon in SH:
        c=SH[icon]; H=850; W=1170*H/(c['y1']-c['y0']); sc=W/1170
        rings=''.join(f'<div class=ring style="left:{x*sc-6:.0f}px;top:{(y-c["y0"])*sc-6:.0f}px;width:{w*sc+12:.0f}px;height:{h*sc+12:.0f}px"></div>' for x,y,w,h in c['ring'])
        ph=f'<div class=ph style="width:{W:.0f}px"><img src="{_b64(c["f"])}" style="width:{W:.0f}px;top:{-c["y0"]*sc:.0f}px">{rings}</div>'
    k=f'<div class=stk>{kick}</div>' if kick else ''
    vis=''
    if icon=='cover':
        vis='''<div style="position:absolute;left:100px;right:100px;top:850px;background:#fff;color:#171412;border-radius:56px;padding:56px 60px;box-shadow:0 34px 70px rgba(0,0,0,.4)">
<div style="font-size:44px;color:#6b625b;font-weight:500">Sıradaki vapur</div>
<div style="display:flex;align-items:center;gap:30px;margin-top:6px"><div style="font-family:'Poppins';font-weight:700;font-size:176px;letter-spacing:-.04em;line-height:1.1">23:00</div><div style="background:#FBD5C5;color:#FF5A2D;font-weight:700;font-size:60px;padding:14px 36px;border-radius:99px;white-space:nowrap">20 dk</div></div>
<div style="font-weight:700;font-size:62px;margin-top:10px">Mavi Marmara</div>
<div style="font-size:46px;color:#6b625b;margin-top:16px">Bostancı → Kınalıada · ~23:25</div>
<div style="margin-top:44px;display:inline-flex;align-items:center;gap:20px;border:4px solid #171412;border-radius:99px;padding:22px 48px;font-weight:700;font-size:54px"><svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#171412" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/></svg>Hatırlat</div></div>'''
    if icon=='bell':
        vis='''<div style="position:absolute;left:50%;top:880px;transform:translateX(-50%);width:420px;height:420px;border-radius:50%;background:#FF5A2D;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 36px rgba(255,90,45,.22),0 0 0 84px rgba(255,90,45,.12)"><svg width="220" height="220" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/></svg></div>
<div style="position:absolute;left:50%;top:1430px;transform:translateX(-50%);background:#171412;color:#fff;font-weight:700;font-size:54px;padding:22px 54px;border-radius:99px;white-space:nowrap">Hatırlatıcılarım</div>'''
    if icon=='check':
        gp='data:image/png;base64,'+base64.b64encode(open(os.path.join(_D,'rozetler','google-play.png'),'rb').read()).decode()
        ap='data:image/svg+xml;base64,'+base64.b64encode(open(os.path.join(_D,'rozetler','app-store.svg'),'rb').read()).decode()
        vis=f'''<div style="position:absolute;left:80px;right:80px;top:880px;background:#171412;border-radius:44px;padding:44px 40px;display:flex;flex-direction:column;align-items:center;gap:34px;box-shadow:0 26px 60px rgba(0,0,0,.3)"><div style="color:#fff;font-weight:700;font-size:54px">Linke tıkla, indir.</div><div style="display:flex;gap:30px;align-items:center"><img src="{gp}" style="height:128px"><img src="{ap}" style="height:120px"></div></div>'''
    return f'''<html lang="tr"><head><style>{css}</style></head><body><div class=s><div class=glow></div>{top}<div class=hd>{k}<h1>{t}</h1><p>{body}</p></div>{ph}{vis}</div></body></html>'''

STYLE['reel_app_seferler_hatirlatici']=mock
