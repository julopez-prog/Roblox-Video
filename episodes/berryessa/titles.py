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
 return .207 if 23.43<=t<29.65 or 40<=t<43.48 else .747
marks=[(3.06,5.22,'72 FT   /   22 M'),(9.62,11.05,'SIDE VIEW'),(13.11,15.43,'RIM'),(15.55,17.68,'LAKE BERRYESSA   /   CA'),(17.78,19.15,'BEFORE THE RAIN'),(21.85,24.58,'ABOVE THE RIM'),(27.04,28.41,'28 FT WIDE'),(28.45,29.8,'90°'),(31.52,32.94,'PUTAH CREEK'),(35.94,39.89,'BELOW THE RIM'),(40.84,43.46,'OVERFLOW')]
if __name__=='__main__':
 with open('words.csv','w',newline='',encoding='utf8') as f:
  w=csv.writer(f);w.writerow('start end word caption index'.split());w.writerows(words)
 with open('assets/Lake-Berryessa.srt','w',encoding='utf-8',newline='\n') as f:
  for i,(a,b,l) in enumerate(lines):
   if i:print(file=f)
   print(i+1,timecode(a)+' --> '+timecode(b),l,sep='\n',file=f)
 print(len(words),'spoken caption units,',len(lines),'chunks')
