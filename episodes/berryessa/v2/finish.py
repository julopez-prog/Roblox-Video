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
 if 3.38<=t<5.39:
  measure(d,(x,y),(u,v),ease((t-3.38)/.37),'72 FT  /  22 M',145,57)
 elif 5.52<=t<7.11:badge(d,540,1538,'LAKE BERRYESSA  /  CA',47,blue)
 elif 8.72<=t<10.16:pin(d,x,y,'RIM',196)
 elif 12.29<=t<14.48:badge(d,540,317,'ABOVE THE RIM',49,blue)
 elif 16.92<=t<18.31:measure(d,(x,y),(u,v),ease((t-16.92)/.29),'28 FT',-99,44)
 elif 19.39<=t<21.34:
  badge(d,540,1432,'90'+chr(176)+' TURN',52,blue)
 elif 22.9<=t<24.6:badge(d,540,1494,'PUTAH CREEK',51,blue)
 elif 30.72<=t<33.11:badge(d,540,317,'BELOW THE RIM',49,gold)
 elif 37.74<=t<39.29:
  pin(d,px,py,'PLUGGED',-72)
 elif 39.77<=t<42.58:
  # Point only at the high port, leaving the float free.
  yy=y-220
  line(d,[(x+38,yy),(x+38,y-52)],gold,10)
  line(d,[(x+12,y-91),(x+38,y-52),(x+67,y-91)],gold,10)
  if t>=41.42:badge(d,x,yy-55,'OVERFLOW',45)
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
  sheet([int(30*t) for t in [0.34,1.75,2.24,4.43,5.89,7.55,9.53,12.68,14.99,16.08,17.61,19.82,21.48,23.74,24.97,28.55,30.7,32.37,34.22,35.98,37.91,40.17,41.93,44.35]],6,200,'assets/board.jpg')
  sheet([round(x*7.5) for x in range(12)],6,195,'assets/first-three.jpg')
 else:
  p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-r','30','-s','1080x1920','-i','-','-i','assets/mix.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','8','-preset','fast','-crf','16','-c:a','aac','-b:a','256k','-movflags','+faststart','assets/Giant-Drain-V2.mp4'],stdin=subprocess.PIPE)
  for i in range(1350):
   p.stdin.write(draw(i).tobytes())
   if i%150==0:print(i,flush=True)
  p.stdin.close()
  assert p.wait()==0
