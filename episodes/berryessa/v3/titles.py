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
 return .165 if (t<2.83 or 6.57<=t<10 or 17.36<=t<23.95 or 31.24<=t<39.2 or t>=41.36) else (.5 if 39.2<=t<41.36 else .774)
marks=[(0,2.78,'TIME-LAPSE'),(2.84,4.76,'MAYA   /   ENGINEER'),(5.12,6.45,'PIP'),(6.6,7.95,'LAKE BERRYESSA   /   CA'),(8.01,9.94,'72 FT   /   22 M'),(11.94,13.88,'CUTAWAY'),(15.5,17.34,'~200 FT DROP'),(17.88,19.03,'90° TURN'),(19.15,21.1,'PUTAH CREEK'),(24.47,26.5,'RIM HEIGHT'),(26.69,28.21,'WILL PIP SINK?'),(29.97,31.2,'BELOW THE RIM'),(33.94,35.33,'PLUGGED'),(37.25,39.1,'OVERFLOW'),(41.42,42.86,'STILL FLOATING')]
if __name__=='__main__':
 with open('words.csv','w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow('start end word caption index'.split());w.writerows(words)
 with open('assets/Giant-Drain-V3.srt','w',encoding='utf-8',newline='\n') as f:
  for i,(a,b,l) in enumerate(lines):
   if i:print(file=f)
   print(i+1,timecode(a)+' --> '+timecode(b),l,sep='\n',file=f)
 print(len(words),'spoken caption units,',len(lines),'chunks')
