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
.q{font-family:'Anton';text-transform:uppercase;font-size:150px;line-height:.98;margin-bottom:56px}
.isl{display:flex;justify-content:space-between;align-items:center;font-family:'Anton';text-transform:uppercase;font-size:104px;line-height:1;padding:26px 4px;border-top:2px solid rgba(255,255,255,.28);color:#fff}
.isl b{font-family:'Anton';font-weight:400;font-size:84px}
.isl.big{background:#FF5A2D;color:#171412;border-top:none;border-radius:26px;padding:30px 40px;margin-top:14px}
p{font-size:44px;line-height:1.35;margin-top:48px;font-weight:500;opacity:.85}
"""
        return f'''<html><head><style>{css0}</style></head><body><div class=s>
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
h1{{font-family:'Anton';font-weight:400;text-transform:uppercase;font-size:160px;line-height:.98;letter-spacing:.005em}}
.sm h1{{font-size:128px}}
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
    return f'''<html><head><style>{css}</style></head><body><div class=s>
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
    return f'''<html><head><style>{css}</style></head><body><div class=s>{mark}
<div class=mast><div class=logo>ada<b>'kolay</b></div><div class=no>Sayfa {i+1} / {n}</div></div>
<div class=mid>{st}{lab}<h1>{t}</h1><p>{body}</p>{its}</div></div></body></html>'''

STYLE={'reel_app_hangi_ada':poster,'reel_pos_sorun_cozum':editorial}
