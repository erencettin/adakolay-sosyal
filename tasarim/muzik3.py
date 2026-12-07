# Telifsiz, kodla üretilen modern pop/dance reels müziği (flüt yok): 4/4 kick, kıvrak bas, ofbeat akor vuruşları,
# çan/pluck arpej + yankılı melodi, ritmik hi-hat, davul geçişi ve sidechain nefesi. Am-F-C-G progresyonu, 120 bpm.
# Kullanım: python3 muzik3.py sure_sn cikti.wav  (reels.py music() bunu varsayılan kullanır)
import sys, wave, numpy as np
from scipy.signal import butter, lfilter
import muzik2 as M
SR=M.SR; F=M.F; lp=M.lp; hp=M.hp; put=M.put
def pluck(f,l,vel=1.0,idx=3.0):
    n=int(l*SR); t=np.arange(n)/SR
    mod=idx*np.exp(-t*7)
    w=np.sin(2*np.pi*f*t+mod*np.sin(2*np.pi*f*2*t))+.25*np.sin(2*np.pi*f*4*t)*np.exp(-t*12)
    return vel*w*np.exp(-t*5.5)*np.minimum(1,t/.003)
def chord(f,l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR
    w=M.saw(f,n,8)+M.saw(f*1.007,n,6)+M.saw(f*.993,n,6)
    return vel*lp(w,3200)*np.exp(-t*10)*np.minimum(1,t/.004)/3
def sub(f,l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR
    w=np.sin(2*np.pi*f*t)+.35*lp(M.saw(f,n,6),600)
    return vel*w*np.minimum(1,t/.005)*np.exp(-t*3.2)*np.minimum(1,(n-np.arange(n))/(.01*SR))
def snare_roll(vel):
    return M.clap(vel)
def riser(l,vel=1.0):
    n=int(l*SR); t=np.arange(n)/SR; r=np.random.RandomState(12).randn(n)
    return vel*hp(r,2500)*(t/l)**2.2*.5
def make(dur):
    bpm=120; beat=60/bpm; bar=beat*4; s16=beat/4
    drums=np.zeros((2,int(SR*dur))); mus=np.zeros_like(drums); fx=np.zeros_like(drums)
    CH=[[57,60,64],[57,60,65],[55,60,64],[55,59,62]]; ROOT=[45,41,48,43]
    HOOK=[[72,76,79,76],[77,81,79,77],[79,76,72,76],[74,79,83,79]]
    ARP=[0,None,2,None,1,None,3,2,None,1,None,2,3,None,2,1]
    rs=np.random.RandomState(8); nb=int(dur/bar)+1
    for b in range(nb):
        t0=b*bar; c=CH[b%4]; r=ROOT[b%4]; intro=b<1; fill=(b%8==7); hookbar=(b//4)%2==1 or b>=4
        for m in c: put(mus,M.pad(F(m+12),bar+.5,.09),t0,pan=rs.uniform(-.4,.4))
        arp=[c[0]+12,c[1]+12,c[2]+12,c[0]+24]
        for k,ix in enumerate(ARP):
            if ix is None: continue
            tt=t0+k*s16; pn=.35*(-1)**k
            put(mus,pluck(F(arp[ix]),beat*1.2,.15),tt,pan=pn)
            put(mus,pluck(F(arp[ix]),beat*1.0,.05),tt+beat*.75,pan=-pn)   # yankı
        if not intro:
            for k in (0,3,8,11,14): put(mus,sub(F(r+(12 if k==14 else 0)),beat*.5,.62),t0+k*s16)
            for k in (2,6,10,14):
                for m in c: put(mus,chord(F(m+12),beat*.4,.15),t0+k*s16,pan=rs.uniform(-.25,.25))
        if hookbar and not intro:
            h=HOOK[b%4]
            for k,m in enumerate(h): put(mus,pluck(F(m),beat*1.6,.2,idx=2.2),t0+k*beat+(beat*.5 if False else 0),pan=.15)
        for k in range(16): put(drums,M.hat(.03 if k%4 else .05),t0+k*s16,pan=-.2)
        for k in range(4): put(drums,M.ohat(.09),t0+k*beat+beat/2,pan=.25)
        if not intro:
            for k in range(4):
                if fill and k==3: continue
                put(drums,M.kick2(.95),t0+k*beat)
            for k in (1,3): put(drums,M.clap(.55),t0+k*beat,pan=.05)
            for k in range(8): put(drums,M.shaker(.03),t0+k*beat/2+s16,pan=.3)
        if fill:
            for k in range(8): put(drums,M.clap(.25+.07*k),t0+2*beat+k*beat/4)
            put(fx,riser(2*beat,.5),t0+2*beat)
    t=np.arange(mus.shape[1])/SR
    ph=(t%beat)/beat; mus*=1-.68*np.exp(-ph*6.5)
    mus=M.reverb(mus,1.5,.22)
    buf=mus+drums+fx
    buf*=np.minimum(1,t/.4)*np.minimum(1,np.maximum(0,dur-t)/1.6)
    buf=lp(buf,11000,2)
    buf=np.tanh(buf*1.5)
    return buf/np.max(np.abs(buf))*.8
def music(dur_s,bpm,seed,out,style=None): M.write(out,make(dur_s))
if __name__=='__main__': M.write(sys.argv[2],make(float(sys.argv[1])))
