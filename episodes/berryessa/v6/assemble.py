"""Conform the new workshop takes to the V5 non-workshop picture."""
from pathlib import Path
import shutil, csv
base=Path('../v5')
work=Path('work')
frames=work/'frames'
frames.mkdir(exist_ok=True,parents=True)
def rows(file):
 return file.read_text(encoding='utf-8-sig').splitlines()
def check(x,i):
 fields=x.split(',')
 assert int(fields[0])==i and abs(float(fields[1])-i/60)<.00001
 return int(fields[2])==2
prev=rows(base/'framing.csv')
seq=prev[:]
updates=set()
for start,stop in [(94,468),(1106,1868),(2049,2683)]:
 take=rows(work/f'layout-{start:04d}.csv')
 assert len(take)==stop-start
 for i,line in enumerate(take,start):
  assert check(line,i)
  seq[i]=line
  updates.add(i)
assert updates=={i for i,line in enumerate(prev) if check(line,i)}
for i in range(2700):
 p=frames/f'{i:04d}.png'
 if i not in updates and not p.exists():
  shutil.copyfile(base/p,p)
 assert p.stat().st_size>16000,p
Path('framing.csv').write_text('\n'.join(seq)+'\n',encoding='utf8',newline='\n')
print('New Studio poses',len(updates),'preserved full-resolution source frames',2700-len(updates))
