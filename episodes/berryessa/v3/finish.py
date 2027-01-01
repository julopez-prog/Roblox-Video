"""Portrait finishing. Render new titles at 1080p on the central 456x812 capture."""
from titles import words,marks,level
from PIL import Image, ImageDraw,ImageFont
import numpy as np,cv2,sys,subprocess,os,math
from functools import lru_cache
from pathlib import Path
W,H=1080,1920
src=np.loadtxt('framing.csv',delimiter=',')
assert len(src)==1350 and all(int(row[0])==i for i,row in enumerate(src))
fontpath=os.getenv('LAKE_FONT','C:/Windows/Fonts/ariblk.ttf')
@lru_cache(None)
def font(size):return ImageFont.truetype(fontpath,size)
ink='#061732';gold='#FFDF35';white='#FFFFFF';blue='#78F5FF'
def scale(x):return min(1,max(0,x))
def ease(x):
 x=scale(x)
 return x*x*(3-2*x)
def badge(d,x,y,s,size=53,color=gold):
 f=font(size);w=f.getlength(s)*.5+31;h=size*.5+20
 x=np.clip(x,w+39,W-39-w)
 d.rounded_rectangle((x-w,y-h+8,x+w,y+h+8),radius=24,fill=ink)
 d.rounded_rectangle((x-w,y-h,x+w,y+h),radius=24,fill=ink,outline=color,width=4)
 d.text((x,y-4),s,font=f,fill=color,anchor='mm')
def line(d,pts,color=gold,k=9):
 d.line(pts,fill=ink,width=k+9,joint='curve');d.line(pts,fill=color,width=k,joint='curve')
def measure(d,p,q,t,s,above,sz=56):
 x,y=p;u,v=q
 u=x+(u-x)*t;v=y+(v-y)*t
 line(d,[(x,y),(u,v)],gold,11)
 for xx,yy in [(x,y),(u,v)]:
  line(d,[(xx,yy-36),(xx,yy+36)],gold,12)
 if t>.53:badge(d,(x+u)/2,(y+v)/2-above,s,sz)
def pin(d,x,y,title,delta=0):
 xx=x+delta;yy=y-204
 line(d,[(xx,yy+32),(xx,y-90),(x,y-23)],gold,8)
 d.ellipse((x-16,y-16,x+16,y+16),fill=gold,outline=ink,width=5)
 badge(d,xx,yy,title,47)
def caption(d,t):
 for start,end,word,label,index in words:
  if start<=t<end:
   y=H*level(t)
   s=min(91,round(100*930/font(100).getlength(label)))
   f=font(s);x=(W-f.getlength(label))/2
   pop=math.sin(math.pi*min(1,(t-start)/.145))
   for j,w in enumerate(label.split()):
    focus=j==index
    rise=round(10*pop) if focus else 0
    for dy,col,st in [(10,ink,13),(0,gold if focus else white,10)]:
     d.text((x,y-rise+dy),w,font=f,anchor='lm',fill=col,stroke_width=st,stroke_fill=ink)
    x+=f.getlength(w+' ')
   break
def draw(i):
 _,t,m,px,py,x,y,u,v,head,q=src[i]
 im=cv2.imread(f'work/frames/{i:04d}.png')
 assert im.shape[:2]==(812,456)
 im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
 im=cv2.addWeighted(im,1.36,cv2.GaussianBlur(im,(7,7),1.33),-.36,0)
 im=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
 d=ImageDraw.Draw(im)
 x*=W;u*=W;y*=H;v*=H;px*=W;py*=H
 # Each annotation has its own clear lane. Keep the level witness and the voice apart.
 if t<2.79:badge(d,774,1494,'TIME-LAPSE',38,blue)
 elif 2.84<=t<4.89:badge(d,540,206,'MAYA   /   ENGINEER',48,blue)
 elif 5.12<=t<6.46:
  # Pip's name follows the toy, avoiding the wave and Maya's eyes.
  badge(d,px+214,py+109,'PIP',42)
 elif 6.58<=t<7.96:badge(d,540,1572,'LAKE BERRYESSA  /  CA',47,blue)
 elif 7.99<=t<9.95:measure(d,(x,y),(u,v),ease((t-7.99)/.36),'72 FT  /  22 M',139,56)
 elif 11.95<=t<13.89:badge(d,540,233,'CUTAWAY',44,blue)
 elif 15.16<=t<17.36:
  # This is a fixed dimension, not a depth counter.
  a=475;b=1260;xx=884
  frac=ease((t-15.16)/.62)
  line(d,[(xx,a),(xx,a+(b-a)*frac)],gold,9)
  for j in range(11):
   if frac>=j/10:
    y0=a+(b-a)*j/10
    line(d,[(xx-(49 if j%5==0 else 23),y0),(xx+10,y0)],gold,7)
  if frac>.63:badge(d,766,397,'~200 FT',49)
 elif 17.82<=t<19.01:badge(d,708,838,'90'+chr(176)+' TURN',51,blue)
 elif 19.1<=t<21.12:badge(d,540,1528,'PUTAH CREEK',48,blue)
 elif 21.22<=t<23.91:
  badge(d,x+89,y-137,'LAKE',42,blue)
  badge(d,u-129,v-168,'CREEK',41,blue)
 elif 24.53<=t<26.6:
  badge(d,540,237,'RIM HEIGHT',47,gold)
 elif 26.69<=t<28.19:badge(d,540,263,'WILL PIP SINK?',49)
 elif 28.25<=t<29.78:
  pin(d,x,y,'RIM',163)
 elif 29.98<=t<31.21:badge(d,540,275,'BELOW THE RIM',50,gold)
 elif 34.49<=t<35.39:pin(d,px,py,'PLUGGED',-105)
 elif 35.7<=t<39.19:
  yy=y-220
  line(d,[(x+38,yy),(x+38,y-52)],gold,10)
  line(d,[(x+12,y-91),(x+38,y-52),(x+67,y-91)],gold,10)
  if t>=37.49:badge(d,x,yy-55,'OVERFLOW',45)
 elif 39.2<=t<41.36:
  # Two moving crops of original Studio footage. Align the high ports vertically.
  top=round(30.42*30+(t-39.2)*10.9)
  surf=cv2.imread(f'work/frames/{top:04d}.png')
  surf=cv2.resize(surf,(1080,1920),interpolation=cv2.INTER_CUBIC)
  surf=Image.fromarray(cv2.cvtColor(surf,cv2.COLOR_BGR2RGB))
  bottom=im.crop((0,450,1080,1410))
  im.paste(surf.crop((0,391,1080,1351)),(0,0))
  im.paste(bottom,(0,960))
  d=ImageDraw.Draw(im)
  d.rectangle((0,890,W,1030),fill=ink)
  badge(d,217,189,'LAKE',47,blue)
  badge(d,224,1154,'BATH',47,blue)
 elif 41.4<=t<42.91:badge(d,540,1598,'STILL FLOATING',46,blue)
 elif t>=44.63:badge(d,774,1494,'TIME-LAPSE',38,blue)
 caption(d,t)
 return im
def sheet(ids,n,w,file):
 h=round(w*16/9)
 im=Image.new('RGB',(w*n,(h+24)*math.ceil(len(ids)/n)),ink)
 d=ImageDraw.Draw(im)
 for j,i in enumerate(ids):
  x=j%n*w;y=j//n*(h+24)
  im.paste(draw(i).resize((w,h),Image.Resampling.LANCZOS),(x,y))
  d.text((x+9,y+h+3),'%.2f s'%(i/30),font=font(13),fill=white)
 im.save(file,quality=95)
if __name__=='__main__':
 if 'test' in sys.argv:
  sheet([int(30*t) for t in [0.34,1.75,3.42,5.89,8.68,10.49,12.13,13.58,14.58,16.12,18.26,20.22,22.67,25.73,27.18,28.93,30.7,31.81,34.22,36.3,37.91,40.17,41.93,44.35]],6,200,'assets/board.jpg')
  sheet([round(x*7.5) for x in range(12)],6,195,'assets/first-three.jpg')
 else:
  p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-r','30','-s','1080x1920','-i','-','-i','assets/mix.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','8','-preset','fast','-crf','16','-c:a','aac','-b:a','256k','-movflags','+faststart','assets/Giant-Drain-V3.mp4'],stdin=subprocess.PIPE)
  for i in range(1350):
   p.stdin.write(draw(i).tobytes())
   if i%150==0:print(i,flush=True)
  p.stdin.close()
  assert p.wait()==0
