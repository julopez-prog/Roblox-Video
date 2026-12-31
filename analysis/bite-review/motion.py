"""Locate the fastest parts of Bite on the same measurement grid as town70."""
import csv, json, subprocess
from pathlib import Path
import cv2
import numpy as np

here = Path(__file__).resolve().parent
film = here.parents[1]/'episodes/midnight/bite'
target = json.loads((film/'measurement.json').read_text())
cuts = set(round(float(t)*12) for t in target['cut_times'].split())
video = film/'assets/Watch-the-Clock-Bite-Phone.mp4'
frames = np.frombuffer(subprocess.check_output([
    'ffmpeg','-v','error','-threads','2','-i',str(video),'-an','-sn','-dn',
    '-vf','fps=12,scale=108:192:flags=area','-pix_fmt','bgr24','-f','rawvideo','-'
]),np.uint8).reshape(900,192,108,3)
cv2.setNumThreads(1)
points = np.float32([[24,31],[73,31],[24,94],[73,94],[49,63]])


def estimate(prev, curr):
    corners=cv2.goodFeaturesToTrack(prev,75,.012,6)
    if corners is None or len(corners)<6:
        return 0
    nex,ok,err=cv2.calcOpticalFlowPyrLK(prev,curr,corners,None,winSize=(13,13),maxLevel=2)
    keep=(ok[:,0]>0)&(err[:,0]<24)
    if keep.sum()<5:
        return 0
    mat,inliers=cv2.estimateAffinePartial2D(corners[keep,0],nex[keep,0],ransacReprojThreshold=2.5)
    if mat is None or inliers.mean()<.4:
        return 0
    delta=cv2.transform(points[None],mat)[0]-points
    return np.median(np.linalg.norm(delta,axis=1))*12/108


speed=np.zeros(900)
for i,img in enumerate(frames):
    curr=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)[8:134,5:-5]
    if i:
        speed[i]=estimate(prev,curr)
    prev=curr
speed[[0,*cuts]]=np.nan
for k in [50,90]:
    assert abs(np.nanpercentile(speed,k)-target['motion'+str(k)])<.00001
# Exclude an extra twelfth of a second either side of every candidate as a sensitivity check.
guard=speed.copy()
guard[[j for i in cuts for j in [i-1,i+1] if 0<=j<900]]=np.nan
print('Guarded p50/p90 for Bite only',np.nanpercentile(guard,[50,90]))
p90=np.nanpercentile(speed,90)
with (here/'motion.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['from_s','to_s','samples','p50','p90','samples_in_top_decile','cuts'])
    for j in range(0,900,12):
        seq=speed[j:j+12]
        w.writerow([j//12,j//12+1,int(np.isfinite(seq).sum()),*np.round(np.nanpercentile(seq,[50,90]),5),
                    int((seq>=p90).sum()),sum(j<=i<j+12 for i in cuts)])
