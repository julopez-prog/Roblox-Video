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
def timestamp(s):
 ms=round(s*1000);return f'00:00:{ms//1000:02d},{ms%1000:03d}'
(A/'opening.srt').write_text(''.join(f'{i+1}\n{timestamp(t)} --> {timestamp(e)}\n{line}\n\n' for i,(t,e,line,_) in enumerate(words)),encoding='utf8')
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
 im=Image.open(W/'frames'/f'{i:04d}.png').convert('RGB')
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
 return im
if __name__=='__main__':
 if 'sample' in sys.argv:
  for i in (1,44,77,148,174,222):
   if (W/'frames'/f'{i:04d}.png').exists():caption(i).resize((360,640),Image.Resampling.LANCZOS).save(W/f'test{i}.png')
  exit()
 dst=A/'Watch-the-Clock-Opening.mp4'
 p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','30','-i','-','-i',str(A/'mix.wav'),'-c:v','libx264','-threads','6','-preset','fast','-crf','16','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dst)],stdin=sp.PIPE)
 for i in range(255):
  im=caption(i)
  if i==8:im.save(A/'opening.png')
  if i==221:im.save(A/'celebration.png')
  p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(dst),'-f','null','-'],check=True)
