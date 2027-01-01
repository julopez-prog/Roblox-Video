"""Clean V6 cut plus animated guides and word-synced speech only."""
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
 _,_,m,px,py,x,y,u,v,h,q=src[i]
 t=i/FPS
 a=cv2.imread(f'work/frames/{i:04}.png')
 assert a.shape[:2]==(812,456)
 a=cv2.addWeighted(a,1.30,cv2.GaussianBlur(a,(3,3),.73),-.30,0)
 im=Image.fromarray(cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2RGB),(W,H),interpolation=cv2.INTER_CUBIC))
 d=ImageDraw.Draw(im)
 if .78<=t<1.55:arrow(d,(755,563),(116,-201),t,.78,1.55)
 elif 3.81<=t<4.75:arrow(d,(222,1290),(118,-179),t,3.81,4.75)
 elif 6.6<=t<7.06:rays(d,px*W,py*H-35,159,t,6.6,7.06)
 elif 9.43<=t<10.54:
  # A gold tracing over the flooded lip mirrors the yellow mark in the model.
  pts=[]
  for j in range(64):
   theta=2*pi*j/63
   xx=(x+u)*.5+(u-x)*.5*cos(theta)
   yy=(y+v)*.5+(v-y)*.5*cos(theta)
   pts.append((xx*W+(y-v)*H*.442*sin(theta),yy*H+(u-x)*W*.444*sin(theta)))
  span=round(31*ease((t-9.43)/.28)*ease((10.54-t)/.12))
  if span>1:
   d.line(pts[31-span:33+span],ink,width=17,joint="curve")
   d.line(pts[31-span:33+span],gold,width=10,joint="curve")
  arrow(d,(x*W+9,y*H-9),(144,-221),t,9.43,10.54)
 elif 10.63<=t<11.54:
  # Double-ended pointer spans the projected mouth for the spoken dimension.
  p=ease((t-10.63)/.31)*ease((11.54-t)/.12)
  ax,ay,bx,by=x*W,y*H,u*W,v*H
  cx,cy=(ax+bx)*.5,(ay+by)*.5
  for k in [-1,1]:
   rx,ry=(bx-cx)*k,(by-cy)*k
   a=math.atan2(ry,rx)
   a1=(cx+p*rx,cy+p*ry)
   segs=[[(cx,cy),a1]]+[[a1,(a1[0]-p*52*cos(a+b),a1[1]-p*52*sin(a+b))] for b in (-.63,.63)]
   for w,col in [(24,ink),(12,white)]:
    for pts in segs:d.line(pts,col,width=w)
 elif 13.25<=t<13.95:rays(d,px*W,py*H,88,t,13.25,13.95)
 elif 19.64<=t<20.88:
  # Scale offset follows the camera pulling back from the checkered patch.
  depth=13.92-6.43*(1-ease((t-19.15)/1.64))
  arrow(d,((x-2.87/(.561*depth))*W,(y+.82/depth)*H),(141,-165),t,19.64,20.88)
 elif 21.47<=t<22.19:arrow(d,(754+180*ease((t-21.65)/.42),858),(-88,-174),t,21.47,22.19)
 elif 27.47<=t<28.56:arrow(d,(x*W+45,y*H-4),(136,-179),t,27.47,28.56)
 elif 32.11<=t<33.64:arrow(d,(x*W+15,y*H-15),(-61,-172),t,32.11,33.64)
 elif 36.48<=t<37.85:arrow(d,(x*W+71,y*H-25),(83,-231),t,36.48,37.85)
 elif 40.52<=t<41.18:rays(d,px*W,py*H-20,207,t,40.52,41.18)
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
  sheet([.25,1.19,1.91,3.25,4.19,5.71,6.81,8.37,9.85,11.14,12.84,13.62,15.72,17.49,18.84,19.93,20.65,21.84,23.52,25.23,26.70,27.95,29.92,32.43,34.81,37.12,38.52,40.68,42.86,44.36],6,193,'assets/board.jpg')
  sheet([1.96,3.39,5.57,21.14,24.76,26.52,34.92,40.76,41.54,42.4,43.26,44.58],4,264,'assets/acting.jpg')
  sheet([22,22.65,23.5,24.26,25.76,26.58,36.41,36.91,37.42,38.29,39.95,40.61],6,190,'assets/experiment.jpg')
 else:
  out=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-i','assets/mix.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','8','-preset','fast','-crf','16','-c:a','aac','-b:a','256k','-movflags','+faststart','assets/Giant-Drain-V6.mp4'],stdin=sp.PIPE)
  for i in range(2700):
   out.stdin.write(draw(i).tobytes())
   if i%300==0:print(i,flush=True)
  out.stdin.close()
  assert out.wait()==0
