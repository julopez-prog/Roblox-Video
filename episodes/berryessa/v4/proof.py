"""Build the continuity contact sheet from the released MP4, excluding work files."""
from pathlib import Path
from PIL import Image, ImageDraw
import cv2, numpy as np
from finish import font, ink, blue, gold, white
f=np.loadtxt("framing.csv",delimiter=",")
out=Image.new('RGB',(1140,1180),ink)
d=ImageDraw.Draw(out)
d.text((44,22),"FOLLOW THE BLUE DROP",font=font(45),fill=white)
d.text((45,88),"Adjacent frames in the 45-second master",font=font(24),fill=blue)
vc=cv2.VideoCapture("assets/Giant-Drain-V4.mp4")
for n,(k,title) in enumerate([(525,'SHAFT TO BEND'),(567,'BEND TO CREEK')]):
 x=44+544*n
 d.text((x,171),title,font=font(27),fill=gold)
 vc.set(cv2.CAP_PROP_POS_FRAMES,k-1)
 for i in range(2):
  ok,im=vc.read()
  assert ok
  im=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
  px,py=f[k-1+i,3:5]
  xx=x+i*258
  out.paste(im.resize((251,446),Image.Resampling.LANCZOS),(xx,229))
  d.text((xx,691),f"Frame {k-1+i}",font=font(21),fill=white)
  crop=im.crop((round(px*1080)-208,round(py*1920)-208,round(px*1080)+208,round(py*1920)+208))
  out.paste(crop.resize((251,251),Image.Resampling.LANCZOS),(xx,745))
 dist=np.linalg.norm((f[k,3:5]-f[k-1,3:5])*[360,640])
 d.text((x,1024),f"{dist:.2f} px",font=font(39),fill=gold)
 d.text((x,1092),"Projected shift at 360 × 640",font=font(23),fill=white)
vc.release()
out.save(Path("assets/handoffs.jpg"),quality=95)
