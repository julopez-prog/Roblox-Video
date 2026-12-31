"""Continuity, framing and stream checks for the 69 second release."""
import csv,json,subprocess as sp
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
A=Path('assets');W=Path('work')
dst=A/'Watch-the-Clock.mp4'
def layout():
 rows={}
 for i,r in enumerate(np.loadtxt('../layout.csv',skiprows=1,delimiter=',')):
  poses=r[3:].reshape(-1,3);h=poses[:,2]
  mask=(poses[:,0]>h*8/9)&(poses[:,0]<1-h*8/9)&(poses[:,1]>0)&(poses[:,1]<1)
  rows[i]=[r[0],r[1],r[2],mask.sum(),max(h[mask])]
 for path in sorted(W.glob('layout-*.csv')):
  for r in np.loadtxt(path,delimiter=',',ndmin=2):
   rows[int(r[0])]=list(r[1:])
 assert sorted(rows)==list(range(2070))
 arr=np.array([rows[i] for i in range(2070)])
 np.savetxt('framing.csv',arr,fmt='%.6f',delimiter=',',header='seconds,vertical_fov,stage_y,projected_heads,max_head_height',comments='')
 print('multiple',sum(arr[:,3]>=2),'close',sum(arr[:,4]>=.3),'maximum head',max(arr[:,4]))
 print('min FOV',min(arr[:,1]),'max FOV',max(arr[:,1]))
def decode():
 print(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,channels,width,height,duration,nb_frames,r_frame_rate','-of','compact',str(dst)]).decode())
 p=sp.Popen(['ffmpeg','-loglevel','error','-xerror','-i',str(dst),'-vf','scale=162:288','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 seq=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,288,162,3)
 assert p.wait()==0 and len(seq)==2070
 changes=np.array([np.abs(b.astype(float)-a).mean() for a,b in zip(seq,seq[1:])])
 print('largest transitions',[(int(i)+1,round(float(changes[i]),2)) for i in np.argsort(-changes)[:24]])
 print('similar frames',np.where(changes<.21)[0][:50])
 print('mean extrema',seq.mean(axis=(1,2,3)).min(),seq.mean(axis=(1,2,3)).max())
 def sheet(times,n,file):
  grid=Image.new('RGB',(n*162,310*((len(times)+n-1)//n)),'#151928')
  for i,t in enumerate(times):
   j=min(round(t*30),2069);x=(i%n)*162;y=i//n*310
   grid.paste(Image.fromarray(seq[j]),(x,y))
   ImageDraw.Draw(grid).text((x+7,y+291),f'{t:.2f} s',fill='white')
  grid.save(file,quality=96)
 sheet([0,.27,1.78,5.1,7.56,9.47,11.22,13.3,16.14,18.99,20.84,23.81,26.5,29.77,32.7,35.33,37.74,39.6,41.9,43.83,45.61,47.86,49.88,51.3,53.75,56.49,58.25,60.91,62.16,64.33,65.53,66.38,67.01,67.85,68.86],7,A/'storyboard.jpg')
 sheet([k/4 for k in range(12)],6,A/'first-three-seconds.jpg')
 for j in range(3):sheet([j*23+k*.5 for k in range(46)],8,W/('check%d.jpg'%j))
if __name__=='__main__':layout();decode()
