"""Run from repository root. Requires ffmpeg, ffprobe, numpy, opencv-python. Optional argument is a path to an original render."""
import subprocess as sp, numpy as np, cv2, hashlib, csv, json, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
A=Path('analysis'); A.mkdir(exist_ok=True); (A/'strips').mkdir(exist_ok=True)
Q=lambda n:round(float(n),3)
def measure(f):
 name=f.stem
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))
 v=next(x for x in meta['streams'] if x['codec_type']=='video')
 fps=round(float(v['nb_frames'])/float(v['duration']));dur=float(v['duration'])
 p=sp.Popen(['ffmpeg','-loglevel','error','-threads','2','-i',str(f),'-vf','fps=12,scale=108:192:flags=area','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
 data=[];prev=None;imgs=[];opening=[];j=0
 while True:
  raw=p.stdout.read(108*192*3)
  if len(raw)!=108*192*3:break
  c=np.frombuffer(raw,np.uint8).reshape(192,108,3);t=j/12
  if j<36 and j%3==0:opening.append(c)
  if j%12==0:imgs.append(c)
  gray=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV)
  hist=cv2.calcHist([c],[0,1,2],None,[8]*3,[0,256]*3);cv2.normalize(hist,hist,1,0,cv2.NORM_L1)
  m=gray[8:134,5:-5]
  diff=hd=speed=resid=bad=0
  if prev is not None:
   diff=cv2.absdiff(c,pc).mean()/255
   hd=cv2.compareHist(hist,ph,cv2.HISTCMP_BHATTACHARYYA)
   pts=cv2.goodFeaturesToTrack(prev,75,.012,6)
   if pts is not None and len(pts)>=6:
    nxt,ok,err=cv2.calcOpticalFlowPyrLK(prev,m,pts,None,winSize=(13,13),maxLevel=2)
    good=(ok[:,0]>0)&(err[:,0]<24)
    x=pts[good,0];y=nxt[good,0];bad=1-good.mean()
    if len(x)>=5:
     B,inl=cv2.estimateAffinePartial2D(x,y,ransacReprojThreshold=2.5)
     if B is not None and inl.mean()>=.4:
      a=np.float32([[24,31],[73,31],[24,94],[73,94],[49,63]])
      motion=lambda u:cv2.transform(u[None],B)[0]
      speed=np.median(np.linalg.norm(motion(a)-a,axis=1))*12/108
      resid=np.median(np.linalg.norm(motion(x)-y,axis=1))*12/108
  data.append([t,diff,hd,bad,speed,resid,hsv[:,:,1].mean()/255,gray.mean()/255]);prev=m;pc=c;ph=hist;j+=1
 assert p.wait()==0
 if sys.argv[1:]==[]:
  cv2.imwrite('analysis/strips/'+name+'-hook.jpg',np.hstack(opening))
  cv2.imwrite('analysis/strips/'+name+'-sample.jpg',np.hstack([imgs[k] for k in np.linspace(0,len(imgs)-1,12,dtype=int)]))
 a=np.array(data);t,d,h,b,m,r,s,l=a.T
 candidates=(d>.113)&((h>.48)|((b>.75)&(h>.28)))&(d>np.maximum(.11,np.median(np.lib.stride_tricks.sliding_window_view(np.pad(d,4,mode='edge'),9),axis=1)*1.6))
 cuts=[]
 for i in np.flatnonzero(candidates):
  if not cuts or i-cuts[-1]>4:cuts.append(i)
  elif d[i]>d[cuts[-1]]:cuts[-1]=i
 mask=np.ones(len(a),bool);mask[cuts]=False;mask[0]=False
 lengths=np.diff([0,*t[cuts],dur])
 with open(A/(name+'-motion.csv'),'w',newline='') as file:
  w=csv.writer(file);w.writerow(['sec','pixel_delta','hist_distance','lost_fraction','global_widths_s','residual_widths_s','sat','luma','candidate_cut'])
  for k,vals in enumerate(a):w.writerow([*map(Q,vals),int(k in cuts)])
 audio=sp.run(['ffmpeg','-nostats','-i',str(f),'-vn','-af','loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json','-f','null','-'],stderr=sp.PIPE).stderr.decode(errors='ignore')
 au=json.loads(audio[audio.rfind('{'):audio.rfind('}')+1])
 sig=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(f),'-vn','-ar','16000','-ac','1','-f','f32le','-']),np.float32)
 bins=sig[:len(sig)//320*320].reshape(-1,320);db=10*np.log10(1e-10+(bins**2).mean(axis=1))
 quiet=np.diff(np.flatnonzero(np.r_[True,db>-40,True]))-1
 return dict(id=name,seconds=Q(dur),width=v['width'],height=v['height'],fps=fps,cuts=len(cuts),median_shot_s=Q(np.median(lengths)),share_ge3_pct=Q(100*lengths[lengths>=3].sum()/dur),move_pct=Q((m[mask]>.025).mean()*100),median_widths_s=Q(np.median(m[mask])),p90_widths_s=Q(np.percentile(m[mask],90)),sat=Q(np.median(s)),luma=Q(np.median(l)),lufs=au['input_i'],true_peak=au['input_tp'],lra=au['input_lra'],longest_quiet_s=Q(quiet.max()*.02),sha256=hashlib.sha256(f.read_bytes()).hexdigest())
if __name__=='__main__':
 files=[Path(x) for x in sys.argv[1:]] or sorted(Path('references/tiktok').glob('*.mp4'))
 with ThreadPoolExecutor(3) as ex,open(A/('renders.csv' if sys.argv[1:] else 'references.csv'),'w',newline='') as out:
  for i,row in enumerate(ex.map(measure,files)):
   if i==0:w=csv.DictWriter(out,fieldnames=row.keys());w.writeheader()
   w.writerow(row);out.flush();print(row['id'],flush=True)
