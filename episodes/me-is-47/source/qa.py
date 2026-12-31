import numpy as np,subprocess,json
from PIL import Image
p='outputs/Me-Is-47.mp4'
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,codec_type,width,height,r_frame_rate,duration,nb_frames,channels,sample_rate','-of','json',p]))
print(meta)
v,a=meta['streams']
assert v['nb_frames']=='2250' and v['width']==1920 and float(v['duration'])==75 and abs(float(a['duration'])-75)<.025
raw=subprocess.check_output(['ffmpeg','-loglevel','error','-xerror','-i',p,'-vf','scale=160:90','-pix_fmt','rgb24','-f','rawvideo','-'])
data=np.frombuffer(raw,np.uint8).reshape(-1,90,160,3)
print('frames:',data.shape,'darkest mean',np.mean(data,axis=(1,2,3)).min())
diff=np.abs(np.diff(data.astype(np.int16),axis=0)).mean(axis=(1,2,3))
print('cut frames:',(np.where(diff>42)[0]+2).tolist()[:80])
print('seconds with motion',sum(any(diff[i:i+29]>.24) for i in range(0,len(diff),30)))
subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-vf','fps=1/5:start_time=0,scale=416:234,tile=3x5','-frames:v','1','-q:v','2','work/reel.jpg'],check=True)

