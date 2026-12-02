# Telifsiz, kodla üretilen arka plan müziği; reels MP4'üne ses ekler.
# Kullanım: python3 muzik.py video.mp4 cikti.mp4 [bpm] [seed]
import sys, subprocess, wave, numpy as np
vid,outp=sys.argv[1],sys.argv[2]; bpm=int(sys.argv[3]) if len(sys.argv)>3 else 104; seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',vid]))
sr=44100; beat=60/bpm; t=np.arange(int(sr*dur))/sr; out=np.zeros_like(t)
def note(f,s,l,a,k='pl'):
    i=int(s*sr); n=min(int(l*sr),len(out)-i)
    if n<=0: return
    tt=np.arange(n)/sr
    if k=='pl': e=np.exp(-tt*5)*(1-np.exp(-tt*200)); w=np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt)
    else: e=np.minimum(tt/.15,1)*np.exp(-tt*1.2); w=np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*1.003*tt)
    out[i:i+n]+=a*e*w
F=lambda m:440*2**((m-69)/12)
progs=[[[60,64,67],[57,60,64],[53,57,60],[55,59,62]],[[62,65,69],[58,62,65],[55,58,62],[57,61,64]],[[55,59,62],[52,55,59],[60,64,67],[62,66,69]]]
prog=progs[seed%3]
for b in range(int(dur/(beat*4))+1):
    ch=prog[b%4]; t0=b*beat*4
    for m in ch: note(F(m-12),t0,beat*4,.05,'pad')
    note(F(ch[0]-24),t0,beat*2,.16); note(F(ch[0]-24),t0+beat*2,beat*2,.12)
    for k in range(8): note(F(ch[k%3]+12+(12 if k%4==3 else 0)),t0+k*beat/2,beat,.09)
    for k in range(4):
        i=int((t0+k*beat)*sr); tt=np.arange(int(.15*sr))/sr
        if i+len(tt)<len(out): out[i:i+len(tt)]+=.22*np.sin(2*np.pi*(120*np.exp(-tt*30)+40)*tt)*np.exp(-tt*18)
out=out/np.max(np.abs(out))*.55*np.minimum(1,t/.5)*np.minimum(1,(dur-t)/1.5)
with wave.open('/tmp/_m.wav','w') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-y','-v','error','-i',vid,'-i','/tmp/_m.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',outp],check=True)
