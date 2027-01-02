"""Live Garage take plus animated guides and word-synced speech only."""
from titles import timeline,words,FPS
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
import cv2, numpy as np, math, os, sys, subprocess as sp
from math import sin,cos,pi
cv2.setNumThreads(3)
W,H=1080,1920
src=np.loadtxt('framing.csv',delimiter=',')
assert len(src)==2700 and np.all(src[:,0]==np.arange(2700))
fontpath=os.getenv('LAKE_FONT','C:/Windows/Fonts/ariblk.ttf')
ink='#061432';gold='#FFDC28';white='#FFFFFF';accent='#FF4937'
@lru_cache(None)
def font(size):return ImageFont.truetype(fontpath,size)
def sat(x):return max(0,min(x,1))
def ease(x):
 x=sat(x);return x*x*(3-2*x)
@lru_cache(None)
def layout(phrase):
 size=min(94,math.floor(100*897/font(100).getlength(phrase)))
 f=font(size)
 a=[f.getlength(w) for w in phrase.split()]
 gap=f.getlength(' ')
 x=int((W-sum(a)-gap*(len(a)-1))/2)-12
 positions=[]
 for w in a:
  positions.append((round(x),round(w)+25))
  x+=w+gap
 return size,positions
@lru_cache(None)
def layer(w,size,active):
 f=font(size)
 canvas=Image.new('RGBA',(int(f.getlength(w))+32,163))
 d=ImageDraw.Draw(canvas)
 for y,c,s in [(82,ink,13),(74,gold if active else white,10)]:
  d.text((13,y),w,font=f,anchor='lm',fill=c,stroke_width=s,stroke_fill=ink)
 return canvas
def caption(im,i):
 r=timeline[i]
 if r is None:return
 size,positions=layout(r['phrase'])
 y=round(r['lane']*H)
 for j,w in enumerate(r['phrase'].split()):
  on=j==r['index']
  rise=round(11*sin(pi*sat((i-r['start_frame'])/7))) if on else 0
  q=layer(w,size,on)
  im.paste(q,(positions[j][0],y-74-rise),q)
def arrow(d,target,offset,t,a,b):
 if not a<=t<b:return
 phase=ease((t-a)/.088)*ease((b-t)/.094)
 if phase<.05:return
 length=math.hypot(*offset)
 dx,dy=[q/length for q in offset]
 shift=9+8*cos((t-a)*13)+34*(1-phase)
 x=target[0]+shift*dx;y=target[1]+shift*dy
 # Tail curves away from the object, leaving the tip just shy of the point.
 def pt(l,w):return (round(x+phase*(dx*l-dy*w)),round(y+phase*(dy*l+dx*w)))
 points=[pt(0,0),pt(88,-62),pt(73,-23),pt(length*.74,-18),pt(length,8),pt(length+9,40),pt(length*.70,22),pt(73,24),pt(88,62)]
 d.polygon(points,fill=accent)
 d.line(points+points[:1],fill=ink,width=max(2,round(19*phase)),joint='curve')
 d.line(points+points[:1],fill=white,width=max(1,round(9*phase)),joint='curve')
def rays(d,x,y,r,t,start,end):
 if not start<=t<end:return
 f=sat((t-start)/(end-start))
 for j in range(8):
  a=j*pi/4+.28
  a1=r*(.74+.78*f)
  a2=a1+43*sin(pi*f)
  pt=[(x+cos(a)*b,y+sin(a)*b) for b in [a1,a2]]
  d.line(pt,ink,width=round(19*sin(pi*f))+1)
  d.line(pt,gold,width=round(10*sin(pi*f))+1)
def draw(i):
 _,dx,dy,mx,my,turns,py,px,sy,pieces,height=src[i]
 t=i/FPS
 a=cv2.imread(f'work/frames/{i:04}.png')
 assert a.shape[:2]==(812,456)
 a=cv2.addWeighted(a,1.30,cv2.GaussianBlur(a,(3,3),.73),-.30,0)
 im=Image.fromarray(cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2RGB),(W,H),interpolation=cv2.INTER_CUBIC))
 d=ImageDraw.Draw(im)

 # Use the actual Studio projection. Accents stay off the red marker.
 if 11.18<=t<12.46:
  arrow(d,(dx*W,dy*H),(242,129),t,11.18,12.46)
 if 12.65<=t<13.16:
  rays(d,mx*W,sy*H-127,183,t,12.65,13.16)
 if 14.22<=t<15.32:
  arrow(d,(px*W+70,sy*H),(178,-91),t,14.22,15.32)
 if 15.4<=t<16.33:
  arrow(d,(dx*W,dy*H),(133,159),t,15.4,16.33)
 if 16.66<=t<=19.95 or 27.79<=t<=33.6:
  # A short dotted tail makes the direction legible at phone size.
  start=16.66 if t<20 else 27.79
  for k in range(8,0,-1):
   j=i-k*2
   if j/60<start:continue
   x,y=src[j,1]*W,src[j,2]*H
   r=10-k*.91
   d.ellipse((x-r,y-r,x+r,y+r),fill='#FFE76C',outline=ink,width=2)
 for tick in [19.95,33.60]:
  if tick<=t<tick+.425:rays(d,dx*W,dy*H,75,t,tick,tick+.425)
 if 26.37<t<27.64:arrow(d,(dx*W,dy*H),(174,117),t,26.37,27.64)
 if 29.02<t<30.63:arrow(d,(px*W-123,sy*H-267),(-81,-143),t,29.02,30.63)
 if 31.51<t<32.80:arrow(d,(px*W+40,sy*H),(127,145),t,31.51,32.8)
 if 41.35<=t<41.95:rays(d,535,972,416,t,41.35,41.95)
 caption(im,i)
 return im
def sheet(times,n,w,name):
 h=round(w*H/W)
 im=Image.new('RGB',(w*n,(h+23)*math.ceil(len(times)/n)),ink)
 for j,t in enumerate(times):
  x=j%n*w;y=j//n*(h+23)
  im.paste(draw(round(t*FPS)).resize((w,h),Image.Resampling.LANCZOS),(x,y))
  ImageDraw.Draw(im).text((x+6,y+h+1),f'{t:.2f} s',font=font(13),fill=white)
 im.save(name,quality=94)
if __name__=='__main__':
 if 'test' in sys.argv:
  sheet([0,1.75,2.88,4.46,6.91,8.92,10.78,11.97,12.7,14.56,15.97,17.9,19.98,21.59,24.36,26.91,28.82,30.71,32.03,33.69,35.15,37.8,39.52,40.62,41.57,41.99,42.68,43.61,44.18,44.94],6,189,'assets/board.jpg')
  sheet([12.73,14.86,17.49,19.95,27.84,30.3,31.69,33.6],4,238,'assets/cycle.jpg')
  sheet([i/4 for i in range(12)],6,168,'assets/opening.jpg')
 else:
  out=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-i','assets/mix.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','8','-preset','fast','-crf','17','-c:a','aac','-b:a','256k','-movflags','+faststart','assets/One-Second-of-Pizza.mp4'],stdin=sp.PIPE)
  for i in range(2700):
   out.stdin.write(draw(i).tobytes())
   if i%300==0:print(i,flush=True)
  out.stdin.close()
  assert out.wait()==0
