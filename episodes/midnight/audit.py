"""Read every rendered Studio frame and decoded frame. Compare temporal changes."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,subprocess as sp,csv,shutil
A=Path('assets')
D=Path('work')
shutil.copyfile(D/'layout.csv','layout.csv')
a=np.loadtxt('layout.csv',skiprows=1,delimiter=',')
m=a[:,3:].reshape(-1,3,3)
margin=m[:,:,2]*.5*16/9
inside=(m[:,:,0]>margin)&(m[:,:,0]<1-margin)&(m[:,:,1]>0)&(m[:,:,1]<1)
print('2+ with half head margin each edge',np.mean(inside.sum(1)>=2),'all',np.mean(inside.sum(1)>=3))
print('2+ centers',np.mean(((m[:,:,0]>=0)&(m[:,:,0]<=1)).sum(1)>=2))
print('max height',np.max(m[:,:,2]),'FOV',a[:,1].min(),a[:,1].max())
p=sp.Popen(['ffmpeg','-v','error','-i',str(A/'Watch-the-Clock-Opening.mp4'),'-vf','scale=180:320','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
frames=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,320,180,3);assert p.wait()==0 and len(frames)==255
grid=Image.new('RGB',(6*180,6*340),'#141824')
for i in range(36):
 k=min(254,round(30*i/4)) if i<35 else 254
 x=(i%6)*180;y=i//6*340
 grid.paste(Image.fromarray(frames[k]),(x,y))
 ImageDraw.Draw(grid).text((x+6,y+322),f'{k/30:.2f} s',fill='white')
grid.save(A/'continuity.jpg',quality=96)
for seq in (frames,np.array([np.array(Image.open(f).resize((180,320))) for f in sorted((D/'frames').glob('*.png'))])):
 changes=np.abs(np.diff(seq.astype(np.int16),axis=0)).mean(axis=(1,2,3))
 print('largest',[(int(i)+1,round(float(changes[i]),1)) for i in np.argsort(-changes)[:10]])
 print('low variance',np.where(changes<.9)[0])
 print('pixel mean range',seq.mean(axis=(1,2,3)).min(),seq.mean(axis=(1,2,3)).max())
