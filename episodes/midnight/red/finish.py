"""Assemble the portrait viewport sequence with timed phrase captions."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import csv,os,subprocess as sp,json,sys
A=Path('assets');W=Path('work')
from captions import cues as words
import re, time
norm=lambda s:re.sub('[^a-z]','',s.lower())
assert norm(' '.join(w[2] for w in words))==norm(Path('script.txt').read_text(encoding='utf8'))
assert all(a[1]<=b[0] for a,b in zip(words,words[1:]))
def timestamp(s):
 ms=round(s*1000);return f'00:{ms//60000:02d}:{ms//1000%60:02d},{ms%1000:03d}'
(A/'Watch-the-Clock-Red.srt').write_text(''.join(f'{i+1}\n{timestamp(t)} --> {timestamp(e)}\n{line}\n\n' for i,(t,e,line,_) in enumerate(words)).rstrip()+'\n',encoding='utf8')
fontpath=os.environ.get('CLOCK_FONT','C:/Windows/Fonts/ariblk.ttf')
if not Path(fontpath).exists():fontpath='C:/Windows/Fonts/arialbd.ttf'
gold='#ffda45';ink='#101123'
def title(d,y,line,key,t):
 size=94
 while True:
  font=ImageFont.truetype(fontpath,size)
  w=font.getlength(line)
  if w<879:break
  size-=2
 x=540-w*.5
 for offx,offy,col,sw in [(1,9,ink,11),(0,0,'white',9)]:
  d.text((x+offx,y+offy),line,font=font,anchor='lm',fill=col,stroke_width=sw,stroke_fill=ink)
 pre=line[:line.index(key)]
 d.text((x+font.getlength(pre),y),key,font=font,anchor='lm',fill=gold)
def caption(i):
 path=W/'frames'/f'{i:04d}.png'
 for attempt in range(260):
  try:
   im=Image.open(path).convert('RGB')
   break
  except (OSError,ValueError):
   if attempt==259:raise
   time.sleep(.25)
 assert im.size==(456,812),(im.size,i)
 # Restrict subtle analog texture and the darker reds to the creature.
 if 262<=i<354 or 461<=i<583 or 632<=i<689:
  rgb=np.asarray(im,dtype=np.float32)
  r,g,b=rgb.transpose(2,0,1)
  weight=np.clip((r-np.maximum(b,g)-30)/130,0,1)
  r*=1-.18*weight
  b+=3.1*weight
  if 475<=i<=498 or 548<=i<=582:
   yy,xx=np.ogrid[-1:1:812j,-1:1:456j]
   rgb*=np.clip(1.02-.14*xx**2-.19*yy**2,0,1)[:,:,None]
   rgb+=np.random.default_rng(149+i).normal(0,3.1,(812,456,1))
   rgb[::3]*=.946
  im=Image.fromarray(np.clip(rgb,0,255).astype('uint8'))
 im=im.filter(ImageFilter.UnsharpMask(radius=1.03,percent=58,threshold=4)).resize((1080,1920),Image.Resampling.LANCZOS)
 t=i/30;d=ImageDraw.Draw(im)
 for start,end,line,key in words:
  if start<=t<end:title(d,1510-8*max(0,1-(t-start)*13),line,key,t)
 if 2.2<=t<3.5:
  x=58;y=181
  d.rounded_rectangle((x,y,x+362,y+82),radius=18,fill=ink,outline='#fff1ce',width=4)
  for k in (0,1):
   a=x+20+k*29
   d.polygon([(a,y+40),(a+27,y+21),(a+27,y+59)],fill=gold)
  d.text((x+94,y+40),'LAST YEAR',font=ImageFont.truetype(fontpath,41),anchor='lm',fill='#fffffa')
 if 3.5<=t<4.25:
  digit=str(max(1,3-int((t-3.5)/.244)))
  y=663-19*np.sin(((t-3.5)%.244)*12.87)
  d.text((540,y+7),digit,font=ImageFont.truetype(fontpath,165),anchor='mm',fill=ink,stroke_fill=ink,stroke_width=11)
  d.text((540,y),digit,font=ImageFont.truetype(fontpath,165),anchor='mm',fill=gold,stroke_fill=ink,stroke_width=9)
 if 4.27<=t<4.88:
  # A single in-world name cue identifies the subject of the final sign.
  d.rounded_rectangle((394,240,686,337),radius=22,fill='#B31B26',outline='#fff1ce',width=5)
  d.polygon([(507,335),(540,368),(573,335)],fill='#fff1ce')
  d.text((540,284),'ERIC',font=ImageFont.truetype(fontpath,62),anchor='mm',fill='#fffdf7')
 if 8.73<=t<9.70 or 22.96<=t<23.62:
  lab='11:59 PM' if t<23.48 else '12:00 AM'
  d.rounded_rectangle((310,181,770,295),radius=28,fill=ink,outline='#fff1ce',width=4)
  d.text((540,235),lab,font=ImageFont.truetype(fontpath,72),anchor='mm',fill=gold)
 return im

import numpy as np
from concurrent.futures import ThreadPoolExecutor
def frame_bytes(i):
 im=caption(i)
 if i in [11,72,95,194,303,487,560,762,795]:im.save(A/('still-%04d.jpg'%i),quality=95)
 return im.tobytes()
def render():
 dst=A/'Watch-the-Clock-Red.mp4'
 cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','30','-i','-','-i',str(A/'mix.wav'),'-c:v','libx264','-threads','7','-preset','fast','-crf','18','-maxrate','9900k','-bufsize','16M','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dst)]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 t0=time.monotonic()
 with ThreadPoolExecutor(4) as pool:
  for j in range(0,810,15):
   for buf in pool.map(frame_bytes,range(j,j+15)):p.stdin.write(buf)
   if not j%90:print(j,round(time.monotonic()-t0,2),flush=True)
 p.stdin.close()
 assert p.wait()==0
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(dst),'-f','null','-'],check=True)
 print('Checked',dst.stat().st_size,flush=True)
if __name__=='__main__':
 if 'sample' in sys.argv:
  grid=Image.new('RGB',(1120,3*398))
  for k,i in enumerate([0,10,35,75,98,113,134,151,199,249,274,311,340,390,415]):
   grid.paste(caption(i).resize((224,398),Image.Resampling.LANCZOS),(k%5*224,k//5*398))
  grid.save(W/'text.jpg',quality=95)
 else:render()
