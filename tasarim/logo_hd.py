# adada bir gün logosu HD: OpenCV dnn_superres EDSR x4 (model: github Saafke/EDSR_Tensorflow EDSR_x4.pb) + 2x bikübik,
# seviye/keskinlik düzeltmesi, 1300x1100'e indirme, arka plan lekelerini beyaza çekme.
# Kullanım: python3 logo_hd.py kaynak.jpg EDSR_x4.pb  (çıktı: ../2026-12-14/adadabirgun_logo.jpg)
import cv2, numpy as np, sys
im=cv2.imread(sys.argv[1])[455:730,420:745]
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(sys.argv[2]); sr.setModel('edsr',4)
a=sr.upsample(im); a=cv2.resize(a,(a.shape[1]*2,a.shape[0]*2),interpolation=cv2.INTER_CUBIC)
f=np.clip((a.astype(np.float32)-14)*(255/241),0,255); f=np.clip(f+0.8*(f-cv2.GaussianBlur(f,(0,0),2.0)),0,255)
f=cv2.resize(f,(1300,1100),interpolation=cv2.INTER_AREA)
k=np.clip((f.min(2)-226)/22,0,1)[...,None]; f=f*(1-k)+255*k
cv2.imwrite('../2026-12-14/adadabirgun_logo.jpg',f.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97])
