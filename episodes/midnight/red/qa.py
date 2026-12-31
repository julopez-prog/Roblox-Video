"""Continuity, framing and stream checks for the 27 second release."""
import csv,json,subprocess as sp
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
A=Path('assets');W=Path('work')
dst=A/'Watch-the-Clock-Red.mp4'
def layout():
 rows={}
 for path in sorted(W.glob('layout-*.csv')):
  for r in np.loadtxt(path,delimiter=',',ndmin=2):
   rows[int(r[0])]=list(r[1:])
 assert sorted(rows)==list(range(810))
 a=np.array([rows[i] for i in range(810)])
 np.savetxt('framing.csv',a,fmt='%.7f',delimiter=',',header='seconds,vertical_fov,stage_y,visible_avatar_heads,max_avatar_head_height,mask_height',comments='')
 for n,cond in [('group',a[:,3]>=2),('portrait',a[:,4]>=.3),('mask',a[:,5]>=.3),('close',np.max(a[:,4:],axis=1)>=.3)]:
  print(n,sum(cond),round(cond.mean()*100,3),np.where(np.diff(np.r_[False,cond,False]))[0])
def decode():
 print(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,channels,width,height,duration,nb_frames,r_frame_rate','-of','compact',str(dst)]).decode())
 p=sp.Popen(['ffmpeg','-loglevel','error','-xerror','-i',str(dst),'-vf','scale=162:288','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 seq=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,288,162,3)
 assert p.wait()==0 and len(seq)==810
 changes=np.array([np.abs(b.astype(float)-a).mean() for a,b in zip(seq,seq[1:])])
 print('largest transitions',[(int(i)+1,round(float(changes[i]),2)) for i in np.argsort(-changes)[:24]])
 print('similar frames',np.where(changes<.21)[0][:50])
 print('mean extrema',seq.mean(axis=(1,2,3)).min(),seq.mean(axis=(1,2,3)).max())
 def sheet(times,n,file):
  grid=Image.new('RGB',(n*162,310*((len(times)+n-1)//n)),'#151928')
  for i,t in enumerate(times):
   j=min(round(t*30),809);x=(i%n)*162;y=i//n*310
   grid.paste(Image.fromarray(seq[j]),(x,y))
   ImageDraw.Draw(grid).text((x+7,y+291),f'{t:.2f} s',fill='white')
  grid.save(file,quality=96)
 sheet([0,.33,1.22,2.36,3.17,3.8,4.62,5.46,6.44,6.71,7.59,8.36,9.12,10.39,11.35,12.09,13.45,14.2,15.18,15.65,16.29,16.89,17.39,17.82,18.76,19.89,20.83,21.78,22.22,23.07,24.05,24.97,25.49,26.12,26.88],7,A/'storyboard.jpg')
 sheet([k/4 for k in range(12)],6,A/'first-three-seconds.jpg')
 for j in range(2):sheet([j*13.5+k*.3 for k in range(45)],9,W/('check%d.jpg'%j))
if __name__=='__main__':layout();decode()
