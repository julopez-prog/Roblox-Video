"""Hand spotted word boundaries on the 48 kHz dialogue. Offsets in centiseconds."""
from pathlib import Path
import csv
root=Path(__file__).parent
# Start of words 2..N relative to the line boundary. End is exclusive.
offsets={
 1:[12,34,86,99,116,159], 2:[26,83,100,131,144,154],3:[14,48],4:[25,90,104,130],5:[25],
 6:[27,41,85,96,121,140,159],7:[36,52],8:[34,53],10:[47,76,108,117,126],11:[31,58,69,84],
 12:[20,57,73],13:[17,47,73,93],14:[40,52],15:[17,43,59],16:[19,53,87],
 17:[19,39,55,78,137,149,161],18:[20,60],22:[18,57,72,112,145],
 23:[14,39,68,79,91,119],25:[61,84,94,104,131],26:[38,99,119,130,161],
 27:[14,39,67,94],28:[48,71,111,124,143,158,187],29:[15,38],30:[26,41],31:[22,37,76,98,124],
 32:[14],33:[20,35],34:[17,37,51,63,118,149,185,211],35:[46,63],36:[16,36,49],
 37:[13,57],38:[17,39,51],39:[28,55],40:[19,82,117],41:[20,82],42:[40,54,66],
 43:[15,48,58,74,91],44:[14,33,73],45:[24,38],46:[46,91],47:[38,51],48:[16,38,58],
 49:[19,48],50:[24,43,52,68]
}
# Breaks are word indices. A single yellow word leads the reveal.
splits={1:[3,4,5,6],2:[3,6],4:[2],6:[3,6],10:[1,3],11:[2],12:[2],13:[3],17:[5],
 22:[2,4],23:[3],25:[2,4],26:[2,4],28:[3,6],31:[3],34:[5,7],43:[3],46:[1,2]}
cues=[]
active=[]
script=[]
rows=[]
for i,row in enumerate((root/'lines.txt').read_text(encoding='utf8').splitlines(),1):
    a,b,who,line=row.split('|')
    if not line:continue
    a,b=float(a),float(b)
    script.append(line)
    w=line.split()
    starts=[a]+[round(a+k/100,2) for k in offsets.get(i,[])]+[b]
    assert len(starts)==len(w)+1,(i,w,starts)
    assert all(y-x>.06 for x,y in zip(starts,starts[1:])),(i,w,starts)
    breaks=[0]+splits.get(i,[])+[len(w)]
    for lo,hi in zip(breaks,breaks[1:]):
        phrase=' '.join(w[lo:hi])
        cues.append((starts[lo],starts[hi],phrase,None))
        for j in range(lo,hi):
            t,end=starts[j:j+2]
            rows.append([i,who,t,end,w[j],phrase,j-lo])
            # Only the clock lunge and the actual eating attack get red type.
            points=[t]+[k for k in [33,34.89,47.90,51.45] if t<k<end]+[end]
            for x,y in zip(points,points[1:]):
                color='#ff343b' if 33<=x<34.89 or 47.90<=x<51.45 else '#ffda45'
                active.append((x,y,phrase,(j-lo,color)))
def rich(line,key):
    n,color=key
    w=line.split()
    w[n]=f'<font color="{color}">{w[n]}</font>'
    return ' '.join(w)
assert all(x[1]<=y[0] for x,y in zip(active,active[1:]))
assert all('<font' in rich(s,k) for a,b,s,k in active)
if __name__=='__main__':
    (root/'script.txt').write_text('\n'.join(script)+'\n',encoding='utf8')
    with (root/'words.csv').open('w',encoding='utf8',newline='') as fp:
        writer=csv.writer(fp,lineterminator='\n')
        writer.writerow(['line','speaker','start','end','word','context','highlight_index'])
        writer.writerows(rows)
    print(len(cues),'phrases',len(rows),'words',len(active),'highlight intervals')
