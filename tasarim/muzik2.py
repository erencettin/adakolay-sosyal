# Telifsiz, kodla üretilen daha sıcak arka plan müziği (stereo, yankılı).
# Stiller: 'flut' (flüt benzeri melodi + hareketli ritim, reels için önerilen), 'sicak' (yumuşak piyano + pad, sakin, kurumsal), 'hafif' (hafif tempolu, pırıltılı pluck + yumuşak ritim)
# Kullanım: python3 muzik2.py stil sure_sn cikti.wav
import sys, wave, numpy as np
from scipy.signal import butter, lfilter, fftconvolve
SR=44100
F=lambda m:440*2**((m-69)/12)
def lp(x,fc,o=2): b,a=butter(o,fc/(SR/2),'low'); return lfilter(b,a,x)
def hp(x,fc,o=2): b,a=butter(o,fc/(SR/2),'high'); return lfilter(b,a,x)
def ep(f,l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR
    env=np.exp(-t*3.2)*np.minimum(1,t/.006)
    w=np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.18*np.sin(6*np.pi*f*t)*np.exp(-t*8)+.08*np.sin(2*np.pi*f*t*2.005)*np.exp(-t*6)
    return vel*env*w
def pad(f,l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR
    env=np.minimum(1,t/.9)*np.minimum(1,np.maximum(0,(l-t))/1.2)
    w=sum(np.sin(2*np.pi*f*d*t+p) for d,p in ((1,0),(1.004,1.3),(.996,2.1)))+.4*np.sin(4*np.pi*f*t)
    return vel*env*lp(w,1400)/3
def bass(f,l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR
    env=np.minimum(1,t/.03)*np.exp(-t*.9)*np.minimum(1,(n-np.arange(n))/(.015*SR))
    return vel*env*(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))
def put(buf,x,start,pan=0.0):
    i=int(start*SR)
    if i>=buf.shape[1]: return
    n=min(len(x),buf.shape[1]-i)
    buf[0,i:i+n]+=x[:n]*(1-pan)/2*1.4; buf[1,i:i+n]+=x[:n]*(1+pan)/2*1.4
def kick(vel=1.0):
    t=np.arange(int(.22*SR))/SR; return vel*np.sin(2*np.pi*(55+90*np.exp(-t*28))*t)*np.exp(-t*14)
def hat(vel=1.0):
    r=np.random.RandomState(3); t=np.arange(int(.05*SR))/SR; return vel*hp(r.randn(len(t)),7000)*np.exp(-t*90)
def reverb(buf,sec=2.2,mix=.30):
    r=np.random.RandomState(7); n=int(sec*SR); t=np.arange(n)/SR
    out=np.zeros_like(buf)
    for c in (0,1):
        ir=r.randn(n)*np.exp(-t*2.6); ir=lp(ir,4500); ir/=np.sqrt((ir**2).sum())
        out[c]=fftconvolve(buf[c],ir)[:buf.shape[1]]
    return buf*(1-mix)+out*mix*1.6
def flute(f,l,vel=1.0,seed=0):
    n=int(l*SR); t=np.arange(n)/SR
    vib=np.minimum(1,np.maximum(0,t-.18)/.35)*.0055*np.sin(2*np.pi*5.3*t)
    ph=2*np.pi*np.cumsum(f*(1+vib))/SR
    w=np.sin(ph)+.22*np.sin(2*ph)+.07*np.sin(3*ph)
    env=np.minimum(1,t/.045)*np.minimum(1,np.maximum(0,(l-t))/.09)*(0.85+.15*np.minimum(1,t/.3))
    r=np.random.RandomState(seed); br=r.randn(n)
    b,a=butter(2,[max(200,f*1.5)/(SR/2),min(9000,f*4)/(SR/2)],'band'); br=lfilter(b,a,br)
    return vel*env*(w+.06*br*np.minimum(1,t/.02)*np.exp(-t*3))
def shaker(vel=1.0):
    r=np.random.RandomState(5); t=np.arange(int(.07*SR))/SR; return vel*hp(r.randn(len(t)),5500)*np.exp(-t*60)
MEL_A=[[(76,1),(79,.5),(81,.5),(79,1),(76,1)],[(74,1),(79,1),(83,1),(79,1)],[(76,.5),(79,.5),(81,1),(84,1),(81,1)],[(77,1),(81,.5),(84,.5),(81,1),(77,1)]]
MEL_B=[[(79,.5),(81,.5),(84,1),(83,.5),(81,.5),(79,1)],[(79,1),(83,.5),(86,.5),(83,1),(79,1)],[(81,1),(84,1),(81,1),(76,1)],[(77,.5),(81,.5),(84,1),(81,1),(77,1)]]
def make_flut(dur):
    buf=np.zeros((2,int(SR*dur))); bpm=112; beat=60/bpm; bar=beat*4
    prog=[[48,55,60,64,67],[43,50,55,59,62],[45,52,57,60,64],[41,48,53,57,60]]
    rs=np.random.RandomState(2)
    for b in range(int(dur/bar)+1):
        ch=prog[b%4]; t0=b*bar; root=ch[0]
        put(buf,bass(F(root),beat*1.4,.6),t0); put(buf,bass(F(root),beat*1.2,.5),t0+beat*2.5); put(buf,bass(F(root+(7 if b%2 else 0)),beat*1.0,.4),t0+beat*3.25)
        for m in ch[1:4]: put(buf,pad(F(m+12),bar+.6,.13),t0,pan=rs.uniform(-.4,.4))
        for k in range(8):
            m=ch[1:][[0,2,1,3,2,1,3,2][k]%4]+12
            put(buf,ep(F(m),beat*.8,.16*(1 if k%2==0 else .7)),t0+k*beat/2,pan=-.35+.7*(k%2))
        for k in range(2): put(buf,kick(.5),t0+k*2*beat)
        for k in range(16): put(buf,shaker(.035 if k%4 else .05),t0+k*beat/4,pan=.2)
        for k in range(8): put(buf,hat(.04 if k%2 else .022),t0+k*beat/2)
        mel=(MEL_A if (b//4)%2==0 else MEL_B)[b%4]; pos=0
        for m,d in mel:
            put(buf,flute(F(m),d*beat*.97,.42,seed=b*7+int(pos*4)),t0+pos*beat,pan=.08); pos+=d
    buf=reverb(buf,1.9,.26)
    t=np.arange(buf.shape[1])/SR
    buf*=np.minimum(1,t/.6)*np.minimum(1,np.maximum(0,dur-t)/1.6)
    return buf/np.max(np.abs(buf))*.72

def saw(f,n,k=7):
    t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,k+1))
def stab(f,l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR
    return vel*lp(saw(f,n),3800)*np.exp(-t*14)*np.minimum(1,t/.003)
def lead(f,l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR
    return vel*lp(saw(f,n,9)+.5*saw(f*1.006,n,5),5200)*(np.exp(-t*9)*.8+.2*np.exp(-t*2))*np.minimum(1,t/.003)
def kick2(vel=1.0):
    t=np.arange(int(.28*SR))/SR
    return vel*(np.sin(2*np.pi*(48+130*np.exp(-t*38))*t)*np.exp(-t*11)+.25*hp(np.random.RandomState(1).randn(len(t)),2500)*np.exp(-t*160))
def clap(vel=1.0):
    r=np.random.RandomState(9); n=int(.22*SR); t=np.arange(n)/SR; x=r.randn(n)
    b,a=butter(2,[1200/(SR/2),5500/(SR/2)],'band'); x=lfilter(b,a,x)
    env=np.exp(-t*22)+.7*np.exp(-np.maximum(0,t-.012)*30)*(t>.012)+.5*np.exp(-np.maximum(0,t-.024)*30)*(t>.024)
    return vel*x*env
def ohat(vel=1.0):
    r=np.random.RandomState(4); t=np.arange(int(.12*SR))/SR; return vel*hp(r.randn(len(t)),6500)*np.exp(-t*28)
def make_enerjik(dur):
    bpm=122; beat=60/bpm; bar=beat*4
    drums=np.zeros((2,int(SR*dur))); mus=np.zeros_like(drums)
    prog=[[48,55,60,64,67],[43,50,55,59,62],[45,52,57,60,64],[41,48,53,57,60]]
    rs=np.random.RandomState(6)
    lp_pat=[0,None,2,None,3,2,None,0, 1,None,3,None,4,3,None,2]
    lp_pat2=[4,3,None,2,3,None,4,None, 2,None,3,4,None,3,2,None]
    for b in range(int(dur/bar)+1):
        ch=prog[b%4]; t0=b*bar; root=ch[0]
        for k in range(4): put(drums,kick2(.95),t0+k*beat)
        for k in (1,3): put(drums,clap(.5),t0+k*beat,pan=.05)
        for k in range(4): put(drums,ohat(.16),t0+k*beat+beat/2,pan=.25)
        for k in range(16): put(drums,hat(.05 if k%2 else .03),t0+k*beat/4,pan=-.2)
        for k in range(8):
            put(mus,bass(F(root-12+(12 if k%4==3 else 0)) if False else F(root),beat*.45,.8),t0+k*beat/2+beat/2*0 if k%2 else t0+k*beat/2+beat/2*0)
        for k in range(4):
            for m in ch[1:4]: put(mus,stab(F(m+12),beat*.35,.17),t0+k*beat+beat/2,pan=rs.uniform(-.3,.3))
        for m in ch[1:4]: put(mus,pad(F(m+12),bar+.4,.12),t0)
        pat=lp_pat if (b//2)%2==0 else lp_pat2
        ct=[ch[1]+12,ch[2]+12,ch[3]+12,ch[4]+12,ch[1]+24]
        for k,idx in enumerate(pat):
            if idx is None: continue
            put(mus,lead(F(ct[idx]+ (12 if b%8>=4 else 0)),beat*.3,.2),t0+k*beat/4,pan=.12*((-1)**k))
    t=np.arange(mus.shape[1])/SR
    ph=(t%beat)/beat; duck=1-.62*np.exp(-ph*6)
    mus*=duck
    mus=reverb(mus,1.3,.2)
    buf=mus+drums
    buf*=np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,dur-t)/1.5)
    buf=np.tanh(buf*1.6)
    return buf/np.max(np.abs(buf))*.75

def make(style,dur):
    if style=='enerjik': return make_enerjik(dur)
    if style=='flut': return make_flut(dur)
    buf=np.zeros((2,int(SR*dur)))
    if style=='sicak':
        bpm=76; prog=[[48,55,59,64,67],[45,52,57,60,64],[41,48,52,57,60],[43,50,55,59,62]]  # Cmaj7, Am7, Fmaj7, G6
    else:
        bpm=108; prog=[[48,55,60,64,67],[43,50,55,59,62],[45,52,57,60,64],[41,48,53,57,60]]  # C, G, Am, F
    beat=60/bpm; bar=beat*4; rs=np.random.RandomState(11)
    for b in range(int(dur/bar)+1):
        ch=prog[b%4]; t0=b*bar; root,fifth=ch[0],ch[1]
        put(buf,bass(F(root),bar,.55),t0)
        for m in ch[1:4]: put(buf,pad(F(m+12),bar+.8,.17),t0,pan=rs.uniform(-.4,.4))
        if style=='sicak':
            pat=[0,2,3,4,3,2,1,2]
            for k,idx in enumerate(pat):
                m=ch[1:][idx%4]+12+(12 if idx==4 else 0)
                put(buf,ep(F(m),beat*1.6,.34*(1 if k%2==0 else .75)),t0+k*beat/2,pan=-.25+.5*(k%2))
            put(buf,ep(F(ch[3]+24),bar*.9,.18),t0+beat*2,pan=.3)
        else:
            pat=[0,3,2,4,3,2,0,2,3,4,2,3,0,4,3,2]
            for k,idx in enumerate(pat):
                if k%4==1 and b%2==0: continue
                m=ch[1:][idx%4]+12
                put(buf,ep(F(m),beat*.9,.30*(1 if k%4==0 else .7)),t0+k*beat/4,pan=-.3+.6*((k//2)%2))
            for k in range(2): put(buf,kick(.55),t0+k*2*beat)
            for k in range(8): put(buf,hat(.05 if k%2 else .03),t0+k*beat/2)
    buf=reverb(buf,2.4 if style=='sicak' else 1.6,.32 if style=='sicak' else .22)
    t=np.arange(buf.shape[1])/SR
    buf*=np.minimum(1,t/1.0)*np.minimum(1,np.maximum(0,dur-t)/1.8)
    buf=buf/np.max(np.abs(buf))*.7
    return buf
def write(path,buf):
    with wave.open(path,'w') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
        w.writeframes((buf.T*32767).astype(np.int16).tobytes())
def music(dur_s,bpm,seed,out,style='enerjik'):
    write(out,make(style,dur_s))
if __name__=='__main__':
    write(sys.argv[3],make(sys.argv[1],float(sys.argv[2])))
