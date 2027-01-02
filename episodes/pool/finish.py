"""Live Harbor take plus animated guides and word-synced speech only."""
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
 _,bx,by,vx,vy,lift,water,inside,shell,flux,height=src[i]
 t=i/FPS
 a=cv2.imread(f'work/frames/{i:04}.png')
 assert a.shape[:2]==(812,456)
 a=cv2.addWeighted(a,1.30,cv2.GaussianBlur(a,(3,3),.73),-.30,0)
 im=Image.fromarray(cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2RGB),(W,H),interpolation=cv2.INTER_CUBIC))
 d=ImageDraw.Draw(im)

 if .74<=t<1.82:
  rays(d,516,1061,308,t,.74,1.82)
 elif 5.38<=t<6.31:arrow(d,(bx*W,by*H),(-181,-151),t,5.38,6.31)
 elif 13.1<=t<14.06:arrow(d,(926,982),(-102,-189),t,13.1,14.06)
 elif 19.7<=t<21.21:
  for k in (-1,1):
   arrow(d,(W*.5+k*311,(.5+(.29)/height)*H),(0,181),t,19.7,21.21)
 elif 27.84<=t<28.35:arrow(d,(vx*W,vy*H),(-130,-191),t,27.84,28.35)
 elif 31.07<=t<32.68:arrow(d,(vx*W,vy*H),(162,153),t,31.07,32.68)
 elif 33.65<=t<34.96:arrow(d,(vx*W,vy*H-inside*H/height),(0,213),t,33.65,34.96)
 elif 40.533<=t<41.06:rays(d,bx*W,by*H,134,t,40.533,41.06)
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
  sheet([0,.49,1.46,2.58,3.9,5.96,6.72,7.37,8.4,9.92,11.65,13.6,15.59,17.06,18.96,20.23,22.7,25.3,27.18,28.16,29.2,31.8,33.9,36.34,39.6,40.53,41.17,41.87,42.93,44.39],6,196,'assets/board.jpg')
  sheet([14.36,16.86,18.23,21.87,30.51,33.36,37.77,40.55],4,251,'assets/proof.jpg')
  sheet([i/4 for i in range(12)],6,168,'assets/opening.jpg')
 else:
  out=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-i','assets/mix.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','8','-preset','fast','-crf','16','-c:a','aac','-b:a','256k','-movflags','+faststart','assets/Our-Pool-Set-Sail.mp4'],stdin=sp.PIPE)
  for i in range(2700):
   out.stdin.write(draw(i).tobytes())
   if i%300==0:print(i,flush=True)
  out.stdin.close()
  assert out.wait()==0
