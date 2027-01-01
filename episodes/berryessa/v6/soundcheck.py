"""Stereo RMS comparison of pre-master layers. Keeps effects separate from changes in dialogue gain."""
from pathlib import Path
import csv
import numpy as np
import soundfile as sf
def layers(folder):
 out=[]
 for name in ['dialogue','effects','bed']:
  x,r=sf.read(folder/'assets'/(name+'.wav'))
  assert x.shape==(2160000,2) and r==48000
  out.append(x)
 return out
old=layers(Path('../v5'))
new=layers(Path('.'))
assert np.array_equal(old[0],new[0])
def levels(src,lo,hi):
 return [10*np.log10(np.mean(x[round(48000*lo):round(48000*hi)]**2)) for x in src]
with open('soundcheck.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['cue','start_s','end_s','dry_voice_dbfs','v5_fx_dbfs','v6_fx_dbfs','fx_change_db','bed_change_db'])
 for name,lo,hi in [('full',0,45),('paper deal',2.39,3.69),('splash',6.54,7.12),('creek',16.52,18.35),
  ('latch',21.63,22.2),('last drip',25.92,26.19),('second trial',36.42,37.55),('touchdown',40.5,41.15),
  ('cheer',41.35,41.88),('clap 1',42.37,42.47),('payout',42.16,43.53),('clap 2',44.01,44.125)]:
  a,b=levels(old,lo,hi),levels(new,lo,hi)
  w.writerow([name,lo,hi,*[round(v,2) for v in (a[0],a[1],b[1],b[1]-a[1],b[2]-a[2])]])
print(Path('soundcheck.csv').read_text())
