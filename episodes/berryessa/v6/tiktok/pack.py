"""Build a second post file for frame-only cover pickers without re-encoding the 2,700 story pictures."""
from pathlib import Path
import subprocess as sp
import tempfile, json
here=Path(__file__).resolve().parent
assets=here.parent/'assets'
cover=here/'Duck-vs-Drain-3x4.png'
(here.parent/'work').mkdir(exist_ok=True)
master=assets/'Giant-Drain-V6.mp4'
output=here/'Duck-vs-Drain-Frame-Picker.mp4'
def ff(*args):
 sp.run(['ffmpeg','-loglevel','error','-y',*map(str,args)],check=True)
def inspect(file):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(file)]))['streams']
im=inspect(cover)[0]
assert im['width']*4==im['height']*3
ff('-i',cover,'-vf','scale=1080:1440:flags=lanczos','-pix_fmt','yuvj444p','-q:v','1','-frames:v','1',here/'Duck-vs-Drain-1080x1440.jpg')
with tempfile.TemporaryDirectory(dir=here.parent/'work') as temp:
 t=Path(temp)
 ff('-i',master,'-an','-c:v','copy',t/'film.mp4')
 # The entire poster occupies exactly the central 1440 lines of the extended frame.
 graph='[0:v]split=2[main][bg];[bg]scale=1440:1920,crop=1080:1920,gblur=sigma=65,eq=brightness=-0.14[bed];[main]scale=1080:1440:flags=lanczos[poster];[bed][poster]overlay=0:240,setsar=1,format=yuv420p[v]'
 ff('-loop','1','-framerate','60','-i',cover,'-filter_complex',graph,'-map','[v]','-an','-frames:v','36','-c:v','libx264','-crf','15','-preset','fast','-threads','4','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','15360',t/'still.mp4')
 (t/'cuts.txt').write_text("file 'film.mp4'\nfile 'still.mp4'\n")
 # Original WAV for the story. A small surf and score tail, no dialogue or new title over the hook.
 bus='[2:a]atrim=start=8.15:duration=0.6,asetpts=PTS-STARTPTS[m];[3:a]atrim=start=8.15:duration=0.6,asetpts=PTS-STARTPTS[w];[m][w]amix=inputs=2:normalize=0,afade=t=in:d=0.02,afade=t=out:st=0.40:d=0.2[tail];[1:a][tail]concat=n=2:v=0:a=1[a]'
 ff('-f','concat','-safe','0','-i',t/'cuts.txt','-i',assets/'mix.wav','-i',assets/'bed.wav','-i',assets/'effects.wav','-filter_complex',bus,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',output)
v,a=inspect(output)
assert int(v['nb_frames'])==2736 and v['avg_frame_rate']=='60/1'
assert all(abs(float(x['duration'])-45.6)<.001 and float(x['start_time'])==0 for x in (v,a))
print('Frame picker',v['nb_frames'],v['duration'],a['duration'])
def hashes(p):
 data=sp.check_output(['ffmpeg','-v','error','-xerror','-threads','4','-i',str(p),'-an','-vf','scale=108:192','-f','framemd5','-'],text=True)
 return [row.split(',')[-1].strip() for row in data.splitlines() if not row.startswith('#')]
first,extended=hashes(master),hashes(output)
assert len(first)==2700 and len(extended)==2736 and first==extended[:2700]
print('All 2700 story thumbnails match the approved V6 file.')
