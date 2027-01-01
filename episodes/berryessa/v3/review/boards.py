"""Render video contact sheets from the three project masters with FFmpeg."""
import os, subprocess
from pathlib import Path
D = Path(__file__).resolve().parent
V1 = D.parents[1]
sources = [V1/'assets/Giant-Drain.mp4', V1/'v2/assets/Giant-Drain-V2.mp4', V1/'v3/assets/Giant-Drain-V3.mp4']
# Font paths are resolved at run time. FFmpeg needs the system font in a local file.
font=Path(os.environ.get('REVIEW_FONT','C:/Windows/Fonts/arialbd.ttf')).as_posix().replace(':',r'\:')
def words(s,x,y,size,color='white'):
    return f"drawtext=fontfile='{font}':text='{s}':x={x}:y={y}:fontsize={size}:fontcolor={color}"
def board(name, items, title, labels):
    args=['ffmpeg','-v','error','-y']
    width,height,gap=216,384,14
    pad,top,base=40,128,64
    n=len(labels)
    w=2*pad+n*(width+gap)-gap
    h=top+(height+base)*len(items)
    stack=[]
    for i,(version,frames) in enumerate(items):
        args+=['-threads','3','-i',str(sources[version-1])]
        sel='+'.join('eq(n\\,'+str(k)+')' for k in frames)
        stack.append(f'[{i}:v]select={sel},scale={width}:{height}:flags=lanczos,setsar=1,tile={n}x1:padding={gap}:color=0x0C1829,pad=iw:ih+{base}:0:0:color=0x0C1829[r{i}]')
    if len(items)==1:
        stack.append('[r0]null[p]')
    else:
        stack.append(''.join(f'[r{i}]' for i in range(len(items)))+f'vstack=inputs={len(items)}[p]')
    layer=[f'[p]pad={w}:{h}:{pad}:{top}:color=0x0C1829',words(title,pad,22,34)]
    for j,lab in enumerate(labels):
        x=pad+j*(width+gap)
        layer.append(words(lab,x,87,20,'0x83DDE1'))
        for i,(v,frames) in enumerate(items):
            y=top+height+12+i*(height+base)
            layer.append(words('V'+str(v),x,y,19,'0xFFD153'))
            layer.append(words(f'{frames[j]/30:.2f} s',x+43,y,19,'0xECF3FA'))
    stack.append(','.join(layer)+'[out]')
    subprocess.run(args+['-filter_complex',';'.join(stack),'-map','[out]','-frames:v','1','-q:v','2',str(D/name)],check=True)
board('comparison.jpg',[(1,[15,51,1045,1105,1273]),(2,[15,51,891,951,1264]),(3,[15,51,860,920,1207])],
      'Giant Drain   /   Three versions of the same question',
      ['Opening','Early result','1 s before stop','1 s after stop','Bathtub'])
board('experiment.jpg',[(3,[786,846,890,931,946])],
      'Maya sets the mark. Where did the tank go?',
      ['Tank marked','Falling level','Crossing the rim','Water left','Back to Maya'])
board('handoffs.jpg',[(3,[520,521,571,572])],
      'Following the drop   /   Two hard cuts',
      ['Inside the shaft','At the bend','Leaving the bend','At the outlet'])
