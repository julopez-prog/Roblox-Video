"""Index the supplied MP3s and preserve the audio without embedded thumbnails or private tags."""
from pathlib import Path
import csv,re,sys,subprocess as sp,hashlib
import numpy as np
import soundfile as sf

base=Path('assets/library')
base.mkdir(exist_ok=True)
def measure(file):
    x,r=sf.read(file,always_2d=True,dtype='float32')
    step=int(.01*r)
    energy=np.mean(x[:len(x)//step*step].reshape(-1,step,x.shape[1])**2,axis=(1,2))
    active=np.flatnonzero(energy>energy.max()*10**(-25/10))
    return [round(len(x)/r,4), round(active[0]*.01,3), round((active[-1]+1)*.01,3), round(energy.argmax()*.01,3)]
def export(src):
    files=sorted(src.glob("*.mp3"))
    with open('library.csv','w',encoding='utf8',newline='') as fp:
        writer=csv.writer(fp,lineterminator='\n')
        writer.writerow(['number','source','duration_s','first_active_s','last_active_s','loudest_s','audio_sha256'])
        for f in files:
            match=re.match(r'^(\d+) - .+?\[([a-zA-Z0-9_-]{11})\]\.mp3$',f.name)
            assert match,f.name
            n,v=match.groups()
            target=base/(n+'.mp3')
            sp.run(['ffmpeg','-v','error','-y','-i',str(f),'-map','0:a:0','-map_metadata','-1','-vn','-c:a','copy','-id3v2_version','0',str(target)],check=True)
            writer.writerow([n,'https://www.youtube.com/watch?v='+v,*measure(target),hashlib.sha256(target.read_bytes()).hexdigest()])
        print(len(files),'audio items')
if __name__=='__main__':export(Path(sys.argv[1]))
