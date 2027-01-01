"""Measure the guest's recorded amplitude envelope at a 60 Hz pose rate."""
import numpy as np, soundfile as sf
from pathlib import Path
a,r=sf.read('assets/maya-edits.wav')
assert r==48000
energy=np.sqrt(np.mean(a.reshape(2700,800,2)**2,axis=(1,2)))
energy=np.convolve(np.clip((energy-.003)/.132,0,1)**.65,[.08,.19,.46,.19,.08],mode='same')
text='-- Maya audio envelope from envelope.py. Gaps are silent.\nlocal peaks={\n'
for start,end in [(289,407),(1240,1300),(2027,2186),(2414,2526)]:
 text+=f' [{start}]="'+''.join(str(round(v*9)) for v in energy[start:end])+'",\n'
text+='''}
local function syllable(t)
 local i=math.floor(t*60+.5)
 for a,values in peaks do
  local p=i-a+1
  if p>=1 and p<=#values then return (string.byte(values,p)-48)/9 end
 end
 return 0
end
'''
out=Path('cast.luau')
old=out.read_text(encoding='utf-8-sig')
out.write_text(old[:old.index('-- Maya audio envelope')]+text+old[old.index(' -- Blend acting poses'):],encoding='utf-8',newline='\n')
