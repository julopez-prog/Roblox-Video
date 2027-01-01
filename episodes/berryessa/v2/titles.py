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
 return .177 if t<1.93 or 3.36<=t<7.15 or 19.45<=t<24.61 or 37.06<=t<39.47 or t>=42.63 else .777
marks=[(3.36,5.44,'72 FT   /   22 M'),(5.55,7.11,'LAKE BERRYESSA  /  CA'),(8.38,10.1,'SPILLWAY RIM'),(12.4,14.4,'ABOVE THE RIM'),(16.88,18.28,'28 FT WIDE'),(19.29,21.24,'90°'),(22.93,24.5,'PUTAH CREEK'),(30.73,33.1,'BELOW THE RIM'),(37.65,39.33,'PLUGGED'),(41.4,42.59,'OVERFLOW')]
if __name__=='__main__':
 with open('words.csv','w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow('start end word caption index'.split());w.writerows(words)
 with open('assets/Giant-Drain-V2.srt','w',encoding='utf-8',newline='\n') as f:
  for i,(a,b,l) in enumerate(lines):
   if i:print(file=f)
   print(i+1,timecode(a)+' --> '+timecode(b),l,sep='\n',file=f)
 print(len(words),'spoken caption units,',len(lines),'chunks')
