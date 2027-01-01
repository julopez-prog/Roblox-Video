from pathlib import Path
import csv,cv2
import numpy as np, soundfile as sf
from scipy.signal import stft
Path('work').mkdir(exist_ok=True)
x,s=sf.read('assets/dialogue.wav')
f,t,z=stft(x.mean(1),s,nperseg=1200,noverlap=960)
spec=20*np.log10(np.abs(z[:192])+1e-10)
spec=cv2.applyColorMap(np.clip((spec[::-1]+82)*4.2,0,255).astype('uint8'),cv2.COLORMAP_INFERNO)
labels=list(csv.DictReader(open('alignment.csv')))
for j in range(3):
 out=np.zeros((6*148,1250,3),np.uint8)
 for n in range(6):
  a=j*15+2.5*n
  sl=spec[:,int(200*a):int(200*a)+500]
  b=148*n
  out[b+22:b+126]=cv2.resize(sl,(1250,104))
  for i in range(25):
   u=50*i
   cv2.line(out,(u,b+120),(u,b+130),(122,120,157),1)
   cv2.putText(out,str(round(a+i*.1,1)),(u,b+142),0,.36,(201,201,201))
  for q in labels:
   u=round((float(q['first_emission_s'])-a)*500)
   if 0<=u<1250:
    cv2.line(out,(u,b+18),(u,b+125),(38,246,190),1)
    cv2.putText(out,q['word'],(min(u,1202),b+15),0,.45,(232,244,246))
 cv2.imwrite('work/align%d.jpg'%j,out)
