import sys,os,json,time,math,subprocess
from pathlib import Path
sys.path.insert(0,str(Path('work/gpu').resolve()))
import moderngl as gl, numpy as np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
W=Path('work')
ctx=gl.create_standalone_context(require=330)
frames=np.load(W/'frames.npy',mmap_mode='r');vps=np.load(W/'vp.npy');geo=np.load(W/'geo.npy');ids=json.load(open(W/'ids.json'))
prv='test' in sys.argv; hdt='testhud' in sys.argv
w,h=(640,360) if prv else (1920,1080)
print(ctx.info['GL_RENDERER'],flush=True)
batch=ctx.buffer(geo.tobytes());tex=ctx.texture((4,frames.shape[1]),4,dtype='f4')
def unit(x):return x/np.linalg.norm(x)
L=unit(np.array((-.62,-.8,1.47)));X=unit(np.cross([0,0,1],L));Y=np.cross(L,X)
lv=np.eye(4);lv[:3,:3]=np.array([X,Y,-L])/np.array([[12],[12],[30]]);lv[:3,3]=-lv[:3,:3]@np.array([0,1,2])
vs="""#version 330
uniform sampler2D poses;
in vec3 pos;
in vec3 norm;
in vec3 tint;
in float mode;
in float idx;
uniform mat4 VP;
uniform mat4 lightMat;
out vec4 col;
out vec3 normal;
out vec3 wp;
out vec3 shadow;
void main(){
 int i=int(idx);
 mat4 M=transpose(mat4(texelFetch(poses,ivec2(0,i),0),texelFetch(poses,ivec2(1,i),0),texelFetch(poses,ivec2(2,i),0),texelFetch(poses,ivec2(3,i),0)));
 vec4 v=M*vec4(pos,1.);
 wp=v.xyz;
 shadow=(lightMat*v).xyz*.5+.5;
 gl_Position=VP*v;
 normal=transpose(inverse(mat3(M)))*norm;
 col=vec4(tint,mode);
}"""
fs="""#version 330
in vec4 col;
in vec3 normal;
in vec3 shadow;
in vec3 wp;
uniform vec3 eye;
uniform sampler2DShadow depth;
out vec4 res;
void main(){
 vec3 n=normalize(normal);
 vec3 l=normalize(vec3(-.62,-.8,1.47));
 vec3 v=normalize(eye-wp);
 float ndl=max(dot(n,l),0.);
 vec3 c=col.rgb;
 float lit=1.;
 if (max(abs(shadow.x-.5),abs(shadow.y-.5))<.498){
  lit=0.;
  float off=.00034+(.00061*(1.-ndl));
  for (int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)lit+=texture(depth,shadow+vec3(float(i)*.00047,float(j)*.00047,-off))/9.;
 }
 vec3 ambient=vec3(.678,.706,.778)+.099*n.z+.086*max(dot(n,normalize(vec3(.65,-.6,.45))),0.);
 vec3 lc=ambient + vec3(.485,.453,.375)*ndl*(.13+.87*lit);
 float spec=pow(max(dot(n,normalize(l+v)),0.),(col.w>1.5?68.:46.))*lit;
 vec3 rgb=c*lc+(col.w>1.5?.45:.122)*spec;
 rgb+=max(0.,dot(n,normalize(vec3(.43,.7,.55))))*pow(1.-max(dot(n,v),0.),3.)*vec3(.09,.11,.14);
 if (col.w>.9 && col.w<1.1) rgb=c;
 res=vec4(rgb,1.);
}"""
p=ctx.program(vertex_shader=vs,fragment_shader=fs);dp=ctx.program(vertex_shader=vs,fragment_shader='#version 330\nvoid main(){}')
vao=ctx.vertex_array(p,[(batch,'3f 3f 3f f f','pos','norm','tint','mode','idx')])
dvao=ctx.vertex_array(dp,[(batch,'3f 28x f','pos','idx')])
p['depth']=1
for prog in [p,dp]:prog['poses']=0
dp['VP'].write(lv.T.astype('f').tobytes());p['lightMat'].write(lv.T.astype('f').tobytes())
shadow=ctx.depth_texture((2048,2048));shadow.repeat_x=shadow.repeat_y=False;shadow.compare_func='<='
depthfb=ctx.framebuffer(depth_attachment=shadow)
fb=ctx.simple_framebuffer((w,h),components=4,samples=0 if prv else 2)
dst=ctx.simple_framebuffer((w,h),components=4)
ctx.enable(gl.DEPTH_TEST)
def render(i):
 vp=vps[i];p['VP'].write(vp.T.astype('f').tobytes());p['eye'].value=tuple(np.linalg.inv(vp)[:3,2]/np.linalg.inv(vp)[3,2])
 tex.write(frames[i].tobytes());tex.use(0)
 depthfb.use();depthfb.clear(depth=1);dvao.render()
 fb.use();fb.clear(.451,.784,1.,1,depth=1);shadow.use(1);vao.render()
 ctx.copy_framebuffer(dst,fb)
 return Image.frombytes('RGB',(w,h),dst.read(components=3,alignment=1),'raw','RGB',0,-1)
@lru_cache(None)
def font(sz,face='arialbd'):return ImageFont.truetype('C:/Windows/Fonts/'+face+'.ttf',int(sz))
ink='#131921';white='#ffffff';health='#46e444';slate='#394655';ice='#32bafc';gold='#ffdb38'
lines=[(.04,2.55,'Kit','how many grapes can you fit in your mouth?'),(2.55,4.12,'Kit','me is 47'),(4.12,5.49,'Kit','here is proof'),(8,9.62,'Ari',"i’m good bro"),(10.39,13.69,'Ari','One, two, three, four, five.'),(14,15.34,'Ari',"That’s five."),(20.29,22.25,'47','Chins up, please!'),(23.42,24.74,'Row 2','Where?'),(26.94,28.72,'Ari','Forty… forty-six?'),(30.32,31.64,'Ari','Nice try.'),(32.18,34.94,'Ari','Wait. Who’s taking the picture?'),(35.57,37.17,'47','Me.'),(38.3,39.29,'47','Oh.'),(39.74,41.29,'Ari','You got a timer?'),(42.02,44.9,'47','Everybody stay exactly where you are!'),(59.21,61.24,'Ari','It’s the same picture.'),(61.85,63.74,'47','Can we do one more?'),(63.91,64.95,'Ari','Why?'),(65.64,66.93,'47','I blinked.'),(68,69.85,'Ari','Nobody can even see you.'),(70,71.59,'47','My mom zooms in.'),(71.89,72.97,'47','Please?'),(73.18,74.34,'Ari','Fine.')]
def stamp(t):
 ms=round(t*1000);return '00:%02i:%02i,%03i'%(ms//60000,ms//1000%60,ms%1000)
(W/'cut.srt').write_text('\n\n'.join(str(k+1)+'\n'+stamp(a)+' --> '+stamp(z)+'\n'+l for k,(a,z,name,l) in enumerate(lines))+'\n',encoding='utf-8')
def ui(im,i):
 t=i/30; vp=vps[i];M=frames[i]
 d=ImageDraw.Draw(im,'RGBA')
 def clamp(v):return max(0,min(1,v))
 def smooth(v):v=clamp(v);return v*v*(3-2*v)
 def at(n,offset=(0,0,0)):
  nm=('Grape %02d'%n if type(n)==int else n)
  v=vp@M[ids[nm]]@np.array([*offset,1])
  return (round((1+v[0]/v[3])*960),round((1-v[1]/v[3])*540))
 def rect(x,y,w,h,c,r=8,bd=None,bw=2):d.rounded_rectangle((int(x),int(y),int(x+w),int(y+h)),int(r),fill=c,outline=bd,width=bw)
 def word(x,y,txt,size=36,c=white,stroke=0,face='arialbd',align='mm'):
  d.text((round(x),round(y)),txt,font=font(size,face),fill=c,anchor=align,stroke_width=stroke,stroke_fill=ink)
 def line(q,c=white,w=5):d.line(q,c,width=w,joint='curve')
 def circle(x,y,r,c,bd=None,bw=3):d.ellipse((x-r,y-r,x+r,y+r),c,bd,width=bw)
 def bar(x,y,name):
  if 80<x<1840 and 58<y<965:
   word(x,y-27,name,34,white,3);rect(x-65,y,130,11,health,1,ink,2)
 def cap(x,y,txt,color=ink,fill=white,sz=43,tail=0):
  wide=font(sz).getlength(txt)+56;hh=sz+29
  x=min(1878-wide/2,max(42+wide/2,x))
  rect(x-wide/2,y-hh/2+6,wide,hh,(0,0,0,85),17)
  rect(x-wide/2,y-hh/2,wide,hh,fill,17,ink,3)
  if tail:
   sx=max(x-wide/2+30,min(x+wide/2-30,tail));sy=y+hh/2-4
   d.polygon([(sx-18,sy),(sx+18,sy),(sx,sy+22)],ink)
   d.polygon([(sx-15,sy-2),(sx+15,sy-2),(sx,sy+17)],fill)
  word(x,y-2,txt,sz,color)
 def mouse(x,y,down=False):
  pts=[(x+dx*(.77 if down else 1),y+dy*(.77 if down else 1)) for dx,dy in [(0,0),(0,54),(13,41),(24,63),(35,57),(23,36),(42,34)]]
  d.polygon(pts,white,ink,width=3)
 def badge(x,y,txt,clr=white,width=245):
  rect(x,y,width,72,(17,26,38,233),12,(238,246,255,225),3)
  word(x+width/2,y+35,txt,40,clr,0,'tahomabd')
 def focus():
  for x in [1,-1]:
   for y in [1,-1]:
    a=960+846*x;b=540+401*y
    line([(a-x*59,b),(a,b),(a,b-y*59)],white,7)
 def hud():
  rect(20,20,128,54,slate,8);word(84,46,'Menu',28,white,0,'tahomabd')
  rect(159,20,66,54,slate,8);rect(172,32,39,25,white,4)
  d.polygon([(178,55),(190,55),(178,65)],white)
  for y in [39,47]:line([(178,y),(204,y)],slate,3)
  rect(1614,1022,280,27,health,3,ink,4);word(1754,996,'Health',31,white,3)
 def bag():
  for j,txt in enumerate(['Phone','Camera','Grapes']):
   x=796+112*j
   rect(x,957,104,105,(45,54,68,237),8,ice if j==0 else ink,6 if j==0 else 3)
   word(x+16,977,str(j+1),20);word(x+52,1042,txt,21)
  rect(834,973,29,51,ink,4);rect(838,979,21,36,ice,2)
  rect(934,985,54,35,'#bfc6d0',6);rect(948,979,22,10,'#bfc6d0',3)
  circle(961,1003,12,ice,ink,4)
  for xx,yy in [(1055,993),(1073,993),(1091,993),(1064,1009),(1082,1009),(1073,1022)]:circle(xx,yy,8,'#99df1f')
  line([(1073,989),(1086,976)],health,7)
 for a in [5.5,55,58.65,74.36]:
  if 0<=t-a<.18:d.rectangle((0,0,w,h),(255,255,255,round(245*(1-(t-a)/.18)**2)))
 if t<5.49 or 8<=t<10 or 17.6<=t<25 or 31.96<=t<41.48 or 45<=t<54.95 or 57.36<=t<58.65 or t>=68:
  hud()
 if t<2.55 or 18.4<=t<20.28 or t>=74.37:bag()
 if t<2.55 or t>=74.37:
  ax,ay=at('Head turn.001',(0,0,1.01));bar(ax,ay,'Ari')
  if 1.74<t<2.55:cap(ax+56,max(163,ay-102),'?',sz=43,tail=ax)
 if 5.5<=t<8 or 10<=t<18.4 or 55<=t<57.36 or 58.65<=t<63.8 or 65<=t<68:
  focus()
  if t<8 or 58.65<=t<63.8:
   badge(125,163,'Kit   /   photo',white,299)
 if 10<=t<15.56:
  tm=[10.43,11.11,11.81,12.53,13.24]
  pts=[at(k,(0,-.775,.08)) for k in range(1,6)]
  for j,(x,y) in enumerate(pts):
   if t>=tm[j]:
    rr=46+14*(1-smooth((t-tm[j])/.19))
    if j==4:y-=83
    circle(x,y,rr,(23,32,43,204),white,4);word(x,y-2,str(j+1),55,white,1,'tahomabd')
  badge(1391,168,'View in 3D',ice,268)
  u,v=(390,805);down=False
  for j,beat in enumerate(tm+[13.82,14.57,15.42]):
   x,y=pts[min(j,4)] if j<7 else (1490,207)
   f=smooth((t-beat+.36)/.31);u=u+(x+30-u)*f;v=v+(y+22-v)*f
   if 0<=t-beat<.16:down=True
  mouse(u,v,down)
 if 15.56<=t<18.42:
  badge(1421,163,'3D VIEW',ice,234)
  x=1530-1140*smooth((t-15.56)/2.38);mouse(x,676,True)
 if 25<=t<31.96:
  c=sum(t>=25.19+j*.55 for j in range(6))
  badge(60,52,('%d / 47'%[5,12,19,26,33,40,46][c]),gold if c==6 else white,227)
  if t<28.65:
   for row in range(c):
    k=6+7*row
    for col in range(7 if row<5 else 6):
     x,y=at(k+col,(0,-.77,.26));circle(x,y,20,(16,30,47,229),health,3);word(x,y,str(k+col),23)
  if 28.65<=t<31.96:
   x,y=at(46);u=x+round(268+44*math.sin(t*6));v=y-74
   if t<29.47:word(u,v,'?',97,gold,6,'ariblk')
   if 29.88<t<31.48:word(172,179,'still 46',34,white,3)
 if 41.48<=t<45:
  rect(138,140,413,211,(25,34,47,235),16,white,3)
  word(345,186,'Self timer',43)
  for j,label in enumerate(['2s','10s']):
   x=163+190*j;rect(x,237,168,87,health if j and t>=44.72 else slate,9,white,2)
   word(x+84,279,label,44,ink if j and t>=44.72 else white)
  mouse(237+210*smooth((t-42.95)/1.32),281,t>=44.72)
 if 45<=t<55:
  num=55-int(t);q=1-smooth((t-int(t))/.26)
  circle(128,183,59+12*q,(19,24,34,232),health if num==1 else gold,6);word(128,180,str(num),int(69+9*q),white,0,'ariblk')
  if t>=54.13:badge(1555,60,'47 / 47',health,244)
 if 55.12<=t<57.36:badge(66,839,'47 / 47',health,330)
 if 57.36<=t<58.65:
  badge(1370,744,'Back to chat',ice,324);mouse(1364+185*smooth((t-57.4)/.89),882-105*smooth((t-57.42)/.85),t>58.31)
 if 65<=t<68:badge(145,162,'No. 47',gold,213)
 if t>=71.63 and t<74.37:
  for j,txt in enumerate(['Delete','Retake']):
   x=668+305*j;rect(x,755,276,91,(27,37,50,237) if j==0 else '#2078be',10,white,4)
   word(x+138,799,txt,43)
  mouse(806+302*smooth((t-73.4)/.69),823+5*math.sin(6*t),t>74.19)
 for a,z,name,txt in lines:
  if a<=t<z:
   if t<2.55:cap(1068,78,txt,sz=41,tail=958)
   elif t<4.12:cap(1484,240,txt,sz=54,tail=1390)
   elif t<5.5:cap(1336,776,txt,sz=49,tail=1276)
   elif t<10:cap(590,735,txt,sz=48,tail=720)
   elif t<14:pass
   elif 61.85<=t<63.74:cap(943,349,txt,sz=48,tail=976)
   elif 71.89<=t<74.37:cap(1346 if t<73 else 672,580,txt,sz=49,tail=1372 if t<73 else 775)
   else:
    fnt='ariblk';sz=56 if len(txt)<29 else 51
    word(960,942 if not 26.94<=t<28.72 else 187,txt,sz,white,6,fnt)
 if t>=74.94:cap(1068,78,lines[0][3],sz=41,tail=958)
ts=[.5,2.3,3,4.6,6,8.7,10.9,14.6,16.8,18.6,20.1,21.6,23.5,25.8,28,30.4,33,34.7,35.9,38,40,43.5,45.5,46.7,47.9,48.7,49.8,51.1,52.5,53.8,54.94,55.7,57.8,59,62.5,64.3,66,68.8,70.6,72.5,74.9]
if prv or hdt:
 board=Image.new('RGB',(4*352,200*math.ceil(len(ts)/4)))
 for k,t in enumerate(ts):
  i=round(t*30);a=render(i)
  if hdt:ui(a,i)
  a=a.resize((352,198));ImageDraw.Draw(a).text((4,178),str(t),fill='white',stroke_width=2,stroke_fill='black');board.paste(a,(k%4*352,k//4*200))
 board.save(W/('hud.jpg' if hdt else 'board.jpg'),quality=94)
if not (prv or hdt):
 start=time.time()
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-i','work/Court.wav','-map','0:v','-map','1:a','-c:v','libx264','-threads','6','-pix_fmt','yuv420p','-preset','veryfast','-crf','16','-c:a','aac','-b:a','224k','-movflags','+faststart','outputs/Me-Is-47.mp4']
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(2250):
  im=render(i);ui(im,i)
  proc.stdin.write(im.tobytes())
  if i%150==0:print(i,round(time.time()-start,1),flush=True)
 proc.stdin.close(); assert proc.wait()==0

