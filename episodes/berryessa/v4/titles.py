"""One timing source drives the live monitor, burned captions, SRT and text export."""
from pathlib import Path
import csv
lines=[];words=[]
def timecode(t):
 n=round(t*1000)
 return '00:00:%02d,%03d'%(n//1000,n%1000)
for row in Path('script.txt').read_text(encoding='utf-8-sig').splitlines():
 ticks,end,label=map(str.strip,row.split('|'))
 ticks=list(map(float,ticks.split()))
 end=float(end)
 chunk=label.split()
 assert len(ticks)==len(chunk) and ticks==sorted(ticks) and ticks[-1]<end
 assert not lines or ticks[0]>=lines[-1][1]
 lines.append((ticks[0],end,label))
 for i,(a,b) in enumerate(zip(ticks,ticks[1:]+[end])):
  words.append((a,b,chunk[i],label,i))
def rich(label,i):
 return ' '.join('<font color="#FFDD34">'+v+'</font>' if j==i else v for j,v in enumerate(label.split()))
def level(t):
 # Decide the caption lane at the onset of a phrase. Never change lanes mid-line.
 return .147 if (t<5.55 or 8.86<=t<13.04 or 17.8<=t<21.22 or 32.77<=t<39.08 or 40.92<=t) else (.914 if 39.08<=t<40.92 else .815)
marks=[(0,2.78,'TIME-LAPSE'),(2.84,4.76,'MAYA   /   ENGINEER'),(6.13,6.95,'RIM HEIGHT'),(7.12,8.69,'PIP'),(9,11.46,'LAKE BERRYESSA   /   CA'),(11.56,12.98,'72 FT   /   22 M'),(13.04,14.78,'CUTAWAY'),(15.5,17.49,'~200 FT DROP'),(17.88,18.88,'90° TURN'),(19.15,21.09,'PUTAH CREEK'),(24.47,26.5,'GATE OPEN'),(28.44,31.51,'BELOW THE RIM'),(35.14,35.69,'PLUGGED'),(37.66,39.07,'OVERFLOW'),(41.14,42.83,'STILL FLOATING')]
if __name__=='__main__':
 with open('words.csv','w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow('start end word caption index'.split());w.writerows(words)
 with open('assets/Giant-Drain-V4.srt','w',encoding='utf-8',newline='\n') as f:
  for i,(a,b,l) in enumerate(lines):
   if i:print(file=f)
   print(i+1,timecode(a)+' --> '+timecode(b),l,sep='\n',file=f)
 print(len(words),'spoken caption units,',len(lines),'chunks')
