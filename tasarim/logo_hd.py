# adada bir gün logosunu düşük çözünürlüklü kaynaktan temiz/keskin HD'ye çevirir:
# şekil = yumuşatılıp eşiklenen "mürekkep" maskesi, renk = a/b kromasına göre en yakın düz renk.
import cv2, numpy as np, sys
src=sys.argv[1]; out=sys.argv[2]; S=8
im=cv2.imread(src)[455:730,420:745]; h,w=im.shape[:2]
big=cv2.resize(im,(w*S,h*S),interpolation=cv2.INTER_CUBIC).astype(np.float32)
ink=255-big.min(2)                                  # beyazdan uzaklık
ink=cv2.GaussianBlur(ink,(0,0),S*0.33)
alpha=np.clip((ink-55)/34,0,1)                      # keskin ama kenar yumuşak
lab=cv2.cvtColor(cv2.GaussianBlur(big,(0,0),S*0.5).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
ab=lab[...,1:3].reshape(-1,2); core=(ink>135).reshape(-1)
K=3
crit=(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,60,0.1)
sub=ab[core]; sub=sub[np.random.RandomState(1).choice(len(sub),min(150000,len(sub)),replace=False)]
_,_,c=cv2.kmeans(sub,K,None,crit,5,cv2.KMEANS_PP_CENTERS)
lbl=((ab[:,None,:]-c[None])**2).sum(2).argmin(1).reshape(big.shape[:2]).astype(np.int32)
# her küme için çekirdek piksellerin gerçek ortalama rengi
cols=[]
for k in range(K):
    m=(lbl==k)&(ink>135); cols.append(big[m].mean(0) if m.any() else np.array([128,128,128],np.float32))
print([tuple(int(x) for x in cc[::-1]) for cc in cols])
# etiketi pürüzsüzleştir (kenar renk sıçramasını önler)
oh=np.stack([cv2.GaussianBlur((lbl==k).astype(np.float32),(0,0),S*1.0) for k in range(K)],-1)
col=np.zeros(big.shape,np.float32)
for k in range(K):
    pass
idx=oh.argmax(-1)
for k in range(K): col[idx==k]=cols[k]
res=255*(1-alpha[...,None])+col*alpha[...,None]
res=cv2.resize(res,(w*S//2,h*S//2),interpolation=cv2.INTER_AREA)
cv2.imwrite(out,np.clip(res,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97])
