"""Recalculate the pilot review against frozen public counts. No remote media needed."""
import csv, json, math, os, subprocess, sys
from pathlib import Path
from statistics import median
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont
D=Path(__file__).resolve().parent
E=D.parent
sys.path.insert(0,str(E.parents[1]/'analysis'/'engineering-mysteries'))
import analyze as a
yt=a.prepare('youtube.csv')
tk=a.prepare('tiktok.csv')
tt=[p for p in tk if p['sample']=='profile']
shorts=[p for p in yt if p['weekly_rank']]
modern=[p for p in yt if p['sample']=='specialist' and p['posted_utc']>='2025-03-31']
def out(name,rows):
 with (D/name).open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
select=[
 ('TikTok','profile screen',tt), ('TikTok','1M+ views',[p for p in tt if p['views']>=10**6]),
 ('TikTok','under 1M',[p for p in tt if p['views']<10**6]),
 ('TikTok','1M+ younger than 7 days',[p for p in tt if p['views']>=10**6 and p['age_h']<168]),
 ('TikTok','under 1M younger than 7 days',[p for p in tt if p['views']<10**6 and p['age_h']<168]),
 ('TikTok','infrastructure',[p for p in tt if p['category']=='infrastructure']),
 ('TikTok','35 to 55 s',[p for p in tt if 35<=p['duration_s']<=55]),
 ('TikTok','separate drainage example',[p for p in tk if p['sample']=='reference']),
 ('YouTube','eight chart picks',shorts),('YouTube','specialist since 2025-03-31',modern),
 ('YouTube','specialist 35 to 55 s',[p for p in modern if 35<=p['duration_s']<=55]),
 ('YouTube','weekly dam pair',[p for p in shorts if p['weekly_rank'] in ('1','10')])]
out('cohorts.csv',[a.summary(plat,name,g)|{'at_or_below_45s':sum(p['duration_s']<=45 for p in g)} for plat,name,g in select])
f=np.loadtxt(E/'framing.csv',delimiter=',')
cuts=json.loads((E/'audit.json').read_text())['large_picture_changes_at_frames']
windows=np.diff([0]+cuts+[len(f)])/30
words=list(csv.DictReader((E/'words.csv').open(encoding='utf8')))
def start(w):return next(float(r['start']) for r in words if r['word']==w)
tracer=f[(f[:,1]>10.67)&(f[:,1]<32.85)]
dry=f[(f[:,1]>=33)&(f[:,9]<0)][0,0]/30
rising=f[(f[:,1]>19)&(f[:,9]>0)][0,0]/30
rec={'camera_runs_s':windows.round(3).tolist(),'median_camera_run_s':median(windows),
 'side_view_pct':round(100*np.mean(f[:,2]==2),2),'tub_view_s':round(sum(f[:,2]==3)/30,3),
 'caption_units':len(words),'caption_units_per_min':len(words)*60/45,
 'caption_coverage_pct':round(100*sum(float(r['end'])-float(r['start']) for r in words)/45,2),
 'dry_s':round(dry,3),'rising_s':round(rising,3),'below_word_s':start('below'),
 'delay_to_below_s':round(start('below')-dry,3),'overflow_word_s':start('overflow.'),
 'dot_visible_s':round(len(tracer)/30,3),'dot_crossing_left_lip_s':round(22+2.6*8/35,2),
 'dot_wait_before_crossing_s':round(22+2.6*8/35-10.67,2),

 # camera.luau, 24.60–27.65 s. Tracer follows 164 ft of smoothstep over 3.05 s.
 'tracer_vertical_speed_equal_time_thirds_ft_s':[round(164*(u*u*(3-2*u)-v*v*(3-2*v))/(3.05/3),1) for u,v in [(1/3,0),(2/3,1/3),(1,2/3)]]}
out('camera.csv',[{'seconds':r[1],'lip_y_at_640px':round(640*r[6],1),'head_ft':r[9],
 'projected_head_at_360px_width':round(360*(r[7]-r[5])*r[9]/72,2)} for r in f[990:1204]])
r1,r2=f[34*30],f[37*30]
rec['rim_camera_shift_px_640']=round((r2[6]-r1[6])*640,1)
rec['head_change_est_px_640']=round(sum(k*(r[7]-r[5])*r[9]*360/72 for r,k in [(r1,1),(r2,-1)]),1)
sfx=[]
for start_t,end_t in [(0,2),(2,5),(9,10),(19,21),(25,27.5),(31.5,33),(dry-1,dry),(dry,dry+1),(dry+1,dry+2),(38,39.5),(41,43),(43.5,45)]:
 row={'start':round(start_t,3),'end':round(end_t,3)}
 for name in ('dialogue','score','effects','mix'):
  with sf.SoundFile(str(E/'assets'/(name+'.wav'))) as wav:
   s=round(start_t*wav.samplerate);wav.seek(s)
   x=wav.read(round(end_t*wav.samplerate)-s)
  row[name+'_rms_dbfs']=round(float(10*np.log10(np.mean(x**2))),2)
 sfx.append(row)
out('sound.csv',sfx)
rec['word_below_after_crossing_ms']=round((start('below')-dry)*1000)
rec['sfx_change_at_stop_db']=round(sfx[7]['effects_rms_dbfs']-sfx[6]['effects_rms_dbfs'],2)
(D/'timing.json').write_text(json.dumps(rec,indent=2)+'\n')
# Sample decoded frames of the final film at matching x/y scale to show the camera drift.
frames=[1020,1075,1110]
buf=subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(E/'assets/Giant-Drain.mp4'),'-vf','select='+'+'.join('eq(n\\,%d)'%i for i in frames)+',scale=360:640:flags=lanczos','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'])
assert len(buf)==3*640*360*3
canvas=Image.new('RGB',(1112,747),'#0c1930')
d=ImageDraw.Draw(canvas)
reg=os.environ.get('LAKE_FONT','C:/Windows/Fonts/ariblk.ttf')
font=ImageFont.truetype(reg,19)
for j,(i,lbl) in enumerate(zip(frames,['Above the rim','First frame below','Flow clearing'])):
 x=8+368*j;size=360*640*3
 im=Image.frombytes('RGB',(360,640),buf[j*size:(j+1)*size])
 canvas.paste(im,(x,51))
 d.text((x+10,11),f'{i/30:.2f}s   {lbl}',fill='white',font=font)
 y=51+round(f[i,6]*640)
 d.line((x,y,x+21,y),fill='#ffe358',width=4)
 d.text((x+10,701),f'Rim at {y-51} px from top',fill='#ffe358',font=font)
canvas.save(D/'rim.jpg',quality=94)
