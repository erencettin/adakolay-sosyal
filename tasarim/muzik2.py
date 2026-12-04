# Telifsiz, kodla üretilen daha sıcak arka plan müziği (stereo, yankılı).
# Stiller: 'sicak' (yumuşak piyano + pad, sakin, kurumsal), 'hafif' (hafif tempolu, pırıltılı pluck + yumuşak ritim)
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
    env=np.minimum(1,t/.03)*np.exp(-t*.9)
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
def make(style,dur):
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
def music(dur_s,bpm,seed,out,style='sicak'):
    write(out,make(style,dur_s))
if __name__=='__main__':
    write(sys.argv[3],make(sys.argv[1],float(sys.argv[2])))
