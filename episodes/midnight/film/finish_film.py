"""Assemble the portrait viewport sequence with timed phrase captions."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import csv,os,subprocess as sp,json,sys
A=Path('assets');W=Path('work')
words=[
 (0,.90,'In this town','town'),(.94,2.05,"on New Year’s Eve","Eve"),
 (2.09,2.84,"it’s illegal","illegal"),(2.84,3.31,"to set off","off"),(3.31,4.11,"fireworks.","fireworks."),
 (4.47,5.36,"That’s my fault.","fault."),(5.82,6.46,"They used to be","used"),(6.46,7.24,'everywhere.','everywhere.'),
 (7.34,8.37,"In the street.","street.")]
from captions import cues
import re, time, shutil
words+=cues
norm=lambda s:re.sub('[^a-z]','',s.lower())
assert norm(' '.join(w[2] for w in words))==norm(Path('../script.txt').read_text(encoding='utf8'))
assert all(a[1]<=b[0] for a,b in zip(words,words[1:]))
def timestamp(s):
 ms=round(s*1000);return f'00:{ms//60000:02d}:{ms//1000%60:02d},{ms%1000:03d}'
(A/'Watch-the-Clock.srt').write_text(''.join(f'{i+1}\n{timestamp(t)} --> {timestamp(e)}\n{line}\n\n' for i,(t,e,line,_) in enumerate(words)),encoding='utf8')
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
 if i<255 and not path.exists():path=Path('../work/frames')/f'{i:04d}.png'
 for attempt in range(2400):
  try:
   im=Image.open(path).convert('RGB')
   break
  except (OSError,ValueError):
   if attempt==2399:raise
   time.sleep(.25)
 assert im.size==(456,812),(im.size,i)
 im=im.filter(ImageFilter.UnsharpMask(radius=1.03,percent=58,threshold=4)).resize((1080,1920),Image.Resampling.LANCZOS)
 t=i/30;d=ImageDraw.Draw(im)
 for start,end,line,key in words:
  if start<=t<end:title(d,1540-8*max(0,1-(t-start)*13),line,key,t)
 if 5.47<=t<6.9:
  x=58;y=181
  d.rounded_rectangle((x,y,x+362,y+82),radius=18,fill=ink,outline='#fff1ce',width=4)
  for k in (0,1):
   a=x+20+k*29
   d.polygon([(a,y+40),(a+27,y+21),(a+27,y+59)],fill=gold)
  d.text((x+94,y+40),'LAST YEAR',font=ImageFont.truetype(fontpath,41),anchor='lm',fill='#fffffa')
 if 12.11<=t<14.41:
  digit=str(max(1,3-int((t-12.11)/.732)))
  y=663-19*np.sin(((t-12.11)%.732)*4.29)
  d.text((540,y+7),digit,font=ImageFont.truetype(fontpath,165),anchor='mm',fill=ink,stroke_fill=ink,stroke_width=11)
  d.text((540,y),digit,font=ImageFont.truetype(fontpath,165),anchor='mm',fill=gold,stroke_fill=ink,stroke_width=9)
 if 25.6<=t<27.8 or 61.8<=t<63.51:
  lab='11:59 PM' if t<63.03 else '12:00 AM'
  d.rounded_rectangle((310,181,770,295),radius=28,fill=ink,outline='#fff1ce',width=4)
  d.text((540,235),lab,font=ImageFont.truetype(fontpath,72),anchor='mm',fill=gold)
 return im

import numpy as np
from concurrent.futures import ThreadPoolExecutor
def frame_bytes(i):
 im=caption(i)
 if i in [335,875,1431,1904,1988,2051]:im.save(A/('still-%04d.jpg'%i),quality=95)
 return im.tobytes()
def render():
 dst=A/'Watch-the-Clock.mp4'
 cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','30','-i','-','-i',str(A/'mix.wav'),'-c:v','libx264','-threads','7','-preset','fast','-crf','18','-maxrate','9900k','-bufsize','16M','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dst)]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 t0=time.monotonic()
 with ThreadPoolExecutor(4) as pool:
  for j in range(0,2070,15):
   for buf in pool.map(frame_bytes,range(j,j+15)):p.stdin.write(buf)
   if not j%90:print(j,round(time.monotonic()-t0,2),flush=True)
 p.stdin.close()
 assert p.wait()==0
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(dst),'-f','null','-'],check=True)
 print('Checked',dst.stat().st_size,flush=True)
if __name__=='__main__':
 if 'sample' in sys.argv:
  grid=Image.new('RGB',(1120,3*398))
  for k,i in enumerate([7,320,382,547,699,809,883,945,1088,1171,1360,1893,1978,1991,2051]):
   grid.paste(caption(i).resize((224,398),Image.Resampling.LANCZOS),(k%5*224,k//5*398))
  grid.save(W/'text.jpg',quality=95)
 else:render()
