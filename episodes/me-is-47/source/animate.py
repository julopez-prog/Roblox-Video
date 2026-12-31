import bpy as b, math, random, os, sys, bmesh
from mathutils import Vector, Euler
from math import radians as R, pi, sin,cos
rnd=random.Random(47)
D=os.path.abspath('outputs'); W=os.path.abspath('work')
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=8
s.cycles.use_denoising=True
s.cycles.max_bounces=5
s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=2
try:
 pr=b.context.preferences.addons['cycles'].preferences
 pr.compute_device_type='OPTIX';pr.refresh_devices()
 if any(d.type=='OPTIX' for d in pr.devices):
  for d in pr.devices:d.use=d.type=='OPTIX'
  s.cycles.device='GPU'
except Exception as ex:print(ex)
s.render.resolution_percentage=100
s.view_settings.view_transform='Standard'
s.view_settings.look='None'
s.view_settings.exposure=0
s.world=b.data.worlds.new('Sky fill')
s.world.use_nodes=True
bg=next(n for n in s.world.node_tree.nodes if n.type=='BACKGROUND')
bg.inputs[0].default_value=(.76,.85,1,1);bg.inputs[1].default_value= .77
def coll(name):
 global C
 C=b.data.collections.new(name);s.collection.children.link(C)
coll('01  |  Picture day')
def lin(c):return tuple(((int(c[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1,)
def mat(name,c,rough=.4,metal=0,glow=0):
 m=b.data.materials.new(name);m.use_nodes=True;m.diffuse_color=lin(c)
 nd=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
 for k,v in [('Base Color',lin(c)),('Roughness',rough),('Metallic',metal),('Emission Color',lin(c)),('Emission Strength',glow)]:nd.inputs[k].default_value=v
 return m
black=mat('Licorice','191321',.31); ink=mat('Espresso','28182a',.49);coal=mat('Carbon','242539');navy=mat('Indigo','142955')
hair=mat('Midnight hair','241d2b',.32);hair2=mat('Bangs','37293a');brown=mat('Chestnut','6b301f');brown2=mat('Cinnamon','8d4024')
white=mat('Porcelain','fff9ef');cream=mat('Cream','ffedc4');gold=mat('Marigold','ffb509');yl=mat('Butter','ffda33');skin=mat('Honey','ffbd62');kit=mat('Mango','ffba26')
orange=mat('Tangerine','fc5827');peach=mat('Blush','ff8156');pink=mat('Tongue','fd6275');mouth=mat('Mouth','441429')
blue=mat('Royal','1561ee');azure=mat('Azure','2894ff');indigo=mat('Cobalt','123baf');jean=mat('Graphite','34354b');mint=mat('Mint','3bdfca')
gr=[mat('Lime '+str(i),c,.245) for i,c in enumerate(['8ed911','aee925','8bd014','a5e525','9dd918'])]
leaf=mat('Leaf','318d36');stem=mat('Stem','347224');silver=mat('Aluminium','bcd6e4',.28,.62);rubber=mat('Rubber','181d2c',.52);lens=mat('Sapphire glass','204798',.13,.66)
meshcache={}
def obj(n,data,loc,parent=None,rot=(0,0,0)):
 o=b.data.objects.new(n,data);C.objects.link(o);o.parent=parent;o.location=loc;o.rotation_euler=tuple(map(R,rot));return o
def group(n,p=(0,0,0),par=None,rot=(0,0,0)):
 o=obj(n,None,p,par,rot);o.empty_display_size=.14;return o
def make(n,key,loc,dims,m,par,rot=(0,0,0),r=0):
 typ=key[0]; ident=(key,m.name,tuple(dims) if typ=='b' else 0,r)
 if ident not in meshcache:
  bm=bmesh.new()
  if typ=='b':
   bmesh.ops.create_cube(bm,size=1)
   for v in bm.verts:v.co=Vector([v.co[i]*dims[i] for i in range(3)])
   if r:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(r,min(dims)*.495),segments=5 if r>.07 else 3,profile=.5,affect='EDGES')
  if typ=='s':bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=20,radius=1)
  if typ=='c':bmesh.ops.create_cone(bm,cap_ends=True,cap_tris=False,segments=32,radius1=1,radius2=1,depth=2)
  for f in bm.faces:f.smooth=typ=='s' or (typ=='c' and len(f.verts)==4) or (typ=='b' and r>0)
  me=b.data.meshes.new(n);bm.to_mesh(me);bm.free();me.materials.append(m);meshcache[ident]=me
 o=obj(n,meshcache[ident],loc,par,rot)
 if typ!='b':o.scale=dims
 if r and typ=='b':o.modifiers.new('Soft edges','WEIGHTED_NORMAL').keep_sharp=True
 return o
def box(n,p,dim,m,r=.035,par=None,rot=(0,0,0)):return make(n,'b',p,dim,m,par,rot,r)
def ball(n,p,d,m,par=None,rot=(0,0,0)):return make(n,'s',p,d,m,par,rot)
def cyl(n,p,rad,dep,m,par=None,rot=(0,0,0)):return make(n,'c',p,(rad,rad,dep/2),m,par,rot)
def rod(n,a,z,rad,m,par=None):
 a,z=Vector(a),Vector(z);o=cyl(n,(a+z)/2,rad,(z-a).length,m,par);o.rotation_euler=(z-a).to_track_quat('Z','Y').to_euler();return o
def line(n,pts,r,m,par=None):
 cu=b.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;cu.use_fill_caps=True
 sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
 for a,p in zip(sp.bezier_points,pts):a.co=p;a.handle_left_type='AUTO';a.handle_right_type='AUTO'
 cu.materials.append(m);return obj(n,cu,(0,0,0),par)
font=b.data.fonts.load('C:/Windows/Fonts/ariblk.ttf')
def txt(t,p,h,m,par=None,rot=(90,0,0)):
 cu=b.data.curves.new(t,'FONT');cu.body=t;cu.font=font;cu.align_x='CENTER';cu.align_y='CENTER';cu.size=h;cu.extrude=.005;cu.bevel_depth=.002;cu.materials.append(m)
 return obj(t,cu,p,par,rot)
def eye(x,y,z,w,h,par,shine=True):
 ball('Eye',(x,y,z),(w,.04,h),black,par)
 if shine:ball('Catchlight',(x-w*.24,y-.039,z+h*.42),(w*.25,.012,w*.25),white,par)

def studboard(n,p,cols,rows,d,unit,m,par=None):
 o=box(n,p,(unit*cols,unit*rows,d),m,.012,par)
 for ax,count in [(0,cols),(1,rows)]:pass
 for i in range(rows):
  for j in range(cols):
   o=cyl('Stud',(p[0]+unit*(j+.5-cols*.5),p[1]+unit*(i+.5-rows*.5),p[2]+d/2+.039),.28*unit,.078,m,par)
 return o
def sticker(n,colour):
 m=b.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear()
 e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=lin(colour)
 nt.links.new(e.outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]);m.diffuse_color=lin(colour)
 return m
yellow=mat('Classic yellow','ffdd0a',.56); blu=mat('Bright blue','0656cf',.51); lime=mat('Bright green','91c524',.5)
red=mat('Bright orange','f35710',.61);leg=mat('Dark stone blue','283857',.54);faceink=sticker('Decals','12111a')
def grape(n,p,scale=1,ang=0,star=False,mini=False,variant=0,par=None):
 a=group('Grape %02d'%n,p,par,(0,0,ang));a.scale=(scale,)*3
 ball('Grape skin',(0,0,0),(.808,.755,.838),gr[n%5],a)
 if mini:return a
 side=(-1)**n
 rod('Stem',(0,0,.78),(.07*side,.04,1.06),.052,stem,a)
 box('Leaf',(.197*side,.015,1.005),(.46,.239,.118),leaf,.021,a,(25,-side*26,0))
 for j in [-1,1]:
  eye(j*.216,-.717,.092,.055,.123,a,False)
  box('Leg',(j*.199,0,-.848),(.345,.412,.51),navy if star else stem,.012,a)
  wave=star and j==1 or (variant==1 and j==-1)
  box('Arm',(j*.813,0,-.174 if not wave else .19),(.311,.373,.75),yellow if star else leaf,.016,a,(0,j*(36 if wave else -16),0))
 line('Smile',[(-.294,-.69,-.09),(-.16,-.708,-.22),(0,-.717,-.257),(.16,-.708,-.22),(.294,-.69,-.09)],.03,faceink,a)
 if star:
  cyl('Visor band',(0,0,.554),.716,.266,gold,a)
  bill=cyl('Visor bill',(0,-.515,.449),.756,.085,yl,a);bill.scale.y=.54
  box('Patch',(0,-.719,.663),(.45,.064,.294),navy,.014,a)
  txt('47',(0,-.758,.666),.277,white,a)
 return a
coll('02  |  No. 47 and the camera')
star=grape(47,(3.875,-1.73,1.194),1.012,-5,True)
camrig=group('Tripod rig',(2.52,-2.02,.073),None,(0,0,7))
for i in range(3):
 a=2*pi*i/3-.45
 rod('Tripod leg',(.085*cos(a),.085*sin(a),1.23),(.525*cos(a),.525*sin(a),.048),.045,rubber,camrig)
 rod('Silver sleeve',(.085*cos(a),.085*sin(a),1.23),(.3*cos(a),.3*sin(a),.65),.063,silver,camrig)
 ball('Foot',(.525*cos(a),.525*sin(a),.067),(.085,)*3,rubber,camrig)
cyl('Mount',(0,0,1.265),.132,.25,coal,camrig)
box('Instant camera',(0,0,1.66),(1.06,.422,.612),navy,.085,camrig)
box('Top plate',(0,0,1.902),(1.04,.438,.15),silver,.041,camrig)
box('Grip',(-.39,-.216,1.61),(.236,.146,.47),rubber,.047,camrig)
box('Viewfinder',(.038,0,2.014),(.366,.36,.179),coal,.05,camrig)
for y,r,m in [(-.24,.282,silver),(-.296,.248,black),(-.37,.222,rubber),(-.43,.188,lens),(-.449,.137,navy)]:
 cyl('Lens',(.05,y,1.643),r,.068,m,camrig,(90,0,0))
ball('Glass highlight',(.11,-.488,1.707),(.04,.009,.024),white,camrig)
cyl('Shutter',(-.34,0,2),.076,.085,orange,camrig)
def headmesh(root,r,h):
 o=cyl('Head',(0,0,0),r,h,yellow,root)
 o.data=o.data.copy();b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.transform_apply(location=False,rotation=False,scale=True);o.select_set(False)
 be=o.modifiers.new('Classic bevel','BEVEL');be.width=h*.148;be.segments=3
 o.modifiers.new('Normals','WEIGHTED_NORMAL')
def avatar(name,p,turn,kit=False):
 root=group(name,p,None,(0,0,turn))
 for j in [-1,1]:
  box('Block leg',(j*.501,0,1),(.992,1.0,2),leg if kit else lime,.02,root)
  if not kit and j==1:
   box('Phone arm',(1.502,-.979,3.603),(.982,2.012,.998),yellow,.02,root,(-9,0,0))
   ph=group('Phone',(1.496,-2.038,4.378),root,(-9,0,-18))
   box('Phone case',(0,0,0),(.795,.138,1.34),rubber,.052,ph)
   box('Phone glass',(0,.075,0),(.70,.014,1.146),azure,.005,ph)
   cyl('Phone lens',(-.239,-.085,.497),.075,.036,silver,ph,(90,0,0))
   cyl('Phone lens',(-.239,-.11,.497),.049,.022,ink,ph,(90,0,0))
   box('Square sticker',(0,-.078,.047),(.31,.019,.31),mint,.002,ph,(0,13,0))
  else:
   box('Block arm',(j*1.503,0,3),(.994,1,2),yellow,.019,root)
   cyl('Stud',(j*1.503,0,4.044),.263,.089,yellow,root)
 box('Torso',(0,0,3),(2,1,2),red if kit else blu,.018,root)
 if kit:txt('47',(0,-.506,2.93),1.398,white,root)
 head=group('Head turn',(0,0,5.255 if kit else 4.66),root,(0,0,7 if kit else 17))
 h,r=(2.54,1.584) if kit else (1.34,.816)
 headmesh(head,r,h)
 for j in [-1,1]:
  a=j*(.441 if kit else .228)
  y=-math.sqrt(r*r-a*a)
  eye(a,y-.002,.432 if kit else .112,.094 if kit else .059,.221 if kit else .135,head,False)
 if not kit:
  line('Classic smile',[(x,-math.sqrt(r*r-x*x)-.009,-.299+.227*(x/.374)**2) for x in [-.374,-.286,-.17,0,.17,.286,.374]],.037,faceink,head)
 else:
  ball('Smile decal',(0,-1.473,-.43),(1.039,.201,.593),faceink,head)
  for i,(x,z) in enumerate([(-.586,-.264),(0,-.224),(.586,-.264),(-.304,-.724),(.304,-.724)]):
   grape(i+1,(x,-1.694+x*x*.263,z),.369,0,False,True,0,head)
 return root
coll('03  |  Kit and the proof')
kitroot=avatar('Kit • Bighead',(-.3,.64,.076),-2,True)
coll('04  |  Ari and the phone')
ari=avatar('Ari • Classic',(-4.686,-.42,.076),21)
coll('05  |  Class photo')
for row in range(6):
 y=2.25+row*1.055;z=.464+.648*row
 box('Bleacher',(1.846,y,z*.5),(8.52,1.052,z),navy,.009)
 studboard('Bench',(1.846,y,z),8,1,.15,1.065,blue if row%2==0 else azure)
 box('Edge',(1.846,y-.52,z-.065),(8.514,.069,.111),white,.008)
 for col in range(7):
  x=(col-3)*1.174+1.846
  if row==5 and col==6:
   box('Empty mark',(x,y,z+.173),(.93,.792,.049),gold,.004);txt('47',(x,y,z+.202),.55,navy,None,(0,0,0));continue
  grape(6+row*7+col,(x,y,z+.761),.55,rnd.uniform(-15,18),variant=rnd.choice([0,0,0,1,2]))
coll('06  |  Studded basketball court')
sand=mat('Court','e3b67c',.65)
grass=mat('Baseplate','50af36');pine=mat('Tree','298b32');sky=sticker('Sky','73c8ff');cloud=sticker('Clouds','ebf8ff')
studboard('Court',(0,.0,-.18),30,24,.36,.795,sand)
for x in [-8.17,8.17]:box('Court line',(x,0,.011),(.144,19,.012),white,.002)
box('End line',(0,-4.74,.011),(24,.159,.018),white,.001)
line('Court ring',[(4.16*cos(i*pi/32),-.58+4.16*sin(i*pi/32),.022) for i in range(65)],.066,white)
box('Ground',(0,2,-.449),(104,90,.64),grass,0)
box('Sky',(0,35,12),(150,.235,54),sky,0)
for i in range(11):
 x=-47+i*8.65;z=rnd.uniform(7.6,12)
 for j in [-1,0,1]:
  box('Cloud',(x+1.64*j,31,z-.51*abs(j)),(2.614,1.1,1.46 if j!=0 else 2.4),cloud,.02)
for j in (-1,1):
 box('Gym side',(j*11.41,0,1.32),(.605,19.1,2.7),blue,.009)
 box('Gym trim',(j*11.41,0,2.726),(.661,19.172,.22),white,.008)
box('Gym wall',(0,9.22,1.435),(23,.656,2.87),white,.003)
studboard('Stripe',(0,9.22,2.927),30,1,.32,.771,blue)
for i in range(21):
 x=-28+i*2.548;y=13+rnd.uniform(.15,8.2);z=rnd.uniform(3.6,7.2)
 box('Trunk',(x,y,z*.32),(.928,.881,z*.67),brown,.017)
 for j in range(2):
  box('Canopy',(x,y,z*.623+1.63*j),(3.41-j*.93,3.14-j*.76,2.2),pine if i%2==0 else grass,.018)
for x in [-13.188,7.663]:
 box('Hoop pole',(x,8,2.921),(.354,.333,5.84),coal,.007)
 box('Backboard',(x,7.826,5.744),(3.53,.215,2.16),white,.015)
 for j in [-1,1]:
  box('Backboard line',(x+j*.68,7.702,5.585),(.081,.046,.917),red,.003)
  box('Backboard line',(x,7.702,5.585+j*.425),(1.422,.042,.077),red,.003)
 line('Rim',[(x+.551*cos(i*pi/12),7.123+.55*sin(i*pi/12),5.116) for i in range(25)],.063,red)
 for i in range(10):
  a=pi*i/5
  for j in [-1,1]:rod('Net',(x+.53*cos(a),7.123+.53*sin(a),5.116),(x+.342*cos(a+j*.65),7.123+.342*sin(a+j*.65),4.359),.014,white)
coll('07  |  Daylight')
sun=b.data.lights.new('Sun','SUN');sun.energy=2.14;sun.angle=.095;obj('Sun',sun,(0,0,10),None,(32,-27,-12))
l=b.data.lights.new('Ambient','AREA');l.energy=410;l.size=8;ob=obj('Ambient',l,(4,-8,10));ob.rotation_euler=(Vector((0,0,3))-ob.location).to_track_quat('-Z','Y').to_euler()
def camera(n,p,t,lens,focus,fstop):
 ca=b.data.cameras.new(n);o=obj(n,ca,p);o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 ca.lens=lens;ca.dof.use_dof=False;ca.dof.focus_distance=(Vector(p)-Vector(focus)).length;ca.dof.aperture_fstop=fstop
 return o

hero=camera('Classic • Court',(3.75,-16.65,6.025),(-.36,.14,3.25),35.8,(0,0,0),2)
s.camera=hero
s.render.resolution_x=1920;s.render.resolution_y=1080
b.context.view_layer.update()
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_perspective='CAMERA'
   area.spaces.active.overlay.show_overlays=False
   area.spaces.active.shading.color_type='MATERIAL'

from pathlib import Path
import numpy as np
s.frame_start=1;s.frame_end=2250;s.render.fps=30;s.render.resolution_percentage=100
s.render.filepath='//Me-Is-47-Frames/'; s.render.image_settings.file_format='PNG';s.cycles.samples=12
def kids(o,prefix):return sorted([a for a in o.children if a.name.startswith(prefix)],key=lambda a:a.location.x)
def kid(o,prefix):return kids(o,prefix)[0]
def pivot(n,par,p,ls):
 a=group(n,p,par)
 for ch in ls:ch.parent=a;ch.location-=Vector(p)
 return a
coll('08  |  Performance controls')
ah=kid(ari,'Head');kh=kid(kitroot,'Head')
pa=pivot('Phone shoulder',ari,(1.50,0,3.53),[kid(ari,'Phone arm'),kid(ari,'Phone.') if kids(ari,'Phone.') else b.data.objects['Phone']])
la=pivot('Ari • gesture',ari,(-1.5,0,3.58),[kid(ari,'Block arm'),kid(ari,'Stud')])
ka=[pivot('Kit shoulder',kitroot,(j*1.5,0,3.5),[u for u in kitroot.children if (u.name.startswith('Block arm') or u.name.startswith('Stud')) and j*u.location.x>0]) for j in [-1,1]]
grapes=[b.data.objects['Grape %02d'%i] for i in range(1,48)]
# separate prop follows an independent trajectory when it comes loose
cap=group('Visor • flight')
for o in list(star.children):
 if o.name.startswith(('Visor','Patch','47')):o.parent=cap
# tiny eyes on the grape that gives the game away
for j in [-1,1]:eye(j*.204,-.724,.059,.062,.133,grapes[4],False)
def put(o,path,value,fr):
 setattr(o,path,value);o.keyframe_insert(data_path=path,frame=fr,group='Acting')
def rkey(o,deg,fr):put(o,'rotation_euler',tuple(map(R,deg)),fr)
def smooth(x):
 x=min(max(x,0.),1.);return x*x*(3-2*x)
def curve(t,keys):
 if t<=keys[0][0]:return keys[0][1]
 for (a,x),(z,y) in zip(keys,keys[1:]):
  if t<z:return x+(y-x)*smooth((t-a)/(z-a))
 return keys[-1][1]
def ramp(t,a,z):return smooth((t-a)/(z-a))
def gate(t,a,z,l=.24):return ramp(t,a,a+l)*(1-ramp(t,z-l,z))
def bump(t,c,w):return max(0,1-abs(t-c)/w)**2
def hop(t,a,z):return 4*max(0,(t-a)/(z-a))*max(0,(z-t)/(z-a))
def track(t,pts):
 return Vector([curve(t,[(p[0],p[i]) for p in pts]) for i in [1,2,3]])
def blink(o,times):
 for u in kids(o,'Eye'):
  sc=u.scale.copy()
  for t,dur in times:
   for a,f in [(-.073,1),(0,.102),(dur,.102),(dur+.086,1)]:
    put(u,'scale',(sc.x,sc.y,sc.z*f),round((t+a)*30)+1)
blink(ah,[(1.8,.09),(8.44,.13),(9.38,.05),(14.2,.07),(33.2,.1),(40.5,.06),(60,.22),(64.41,.07),(69.4,.11),(73.05,.39)])
blink(kh,[(1.12,.08),(3.64,.09),(6.14,.11),(17.22,.15),(58.34,.12),(63.42,.12)])
blink(grapes[4],[(7.27,.14),(14.44,.24),(61.23,.14)])
blink(star,[(36.84,.22),(38.25,.09),(41.05,.12),(46.91,.13),(54.9,1.95),(64.86,2.86),(71.01,.18),(72.04,.085)])
for i,g in enumerate(grapes[5:46]):
 blink(g,[(19.8+rnd.random()*6,.10),(28+rnd.random()*5,.12),(49+rnd.random()*4,.14)])
for i,g in enumerate(grapes[:5]):
 orig=g.location.copy();at=[10.48,11.15,11.88,12.57,13.29][i]
 for t in [0,at-.14,at,at+.14,at+.38,13.9+i*.16,14.64,15.12,16,58,61,62,63,65,69,75]:
  v=bump(t,at,.159)+(.86*bump(t,14.64,.3) if i==4 else 0)
  put(g,'location',orig+Vector((0,-.147*v,.122*v)),round(t*30)+1)
  put(g,'scale',(.369*(1+.1*v),)*3,round(t*30)+1)
for f in range(1,2252,3):
 t=(f-1)/30
 spawn=1-ramp(t,0,.52)
 put(ari,'location',(-4.686,-.42,.076+2.15*spawn**2+.16*hop(t,.5,.84)+.11*hop(t,9.05,9.5)),f)
 phone=curve(t,[(0,66),(.7,68),(1.28,0),(2.3,-7),(3.8,9),(4.37,0),(8,3),(8.45,16),(8.96,72),(9.22,72),(9.67,-11),(10.2,0),(15,-3),(16,6),(28,27),(31,21),(32.9,73),(34.6,56),(38,51),(40,21),(41,32),(55,18),(58,0),(60.1,8),(60.6,-9),(63,4),(64.2,45),(68,50),(70,8),(72,1),(73.45,8),(74.15,-13),(74.5,3),(75,66)])
 rkey(pa,(phone+2*sin(t*4),0,-5*sin(2.2*t)),f)
 rkey(la,(-15-46*gate(t,31.8,34.9)-56*gate(t,39.48,41.15)-46*gate(t,68,70),18*gate(t,8,9.5)+35*gate(t,32,35)+28*gate(t,68,70),-6),f)
 turn=curve(t,[(0,8),(1.21,28),(4.8,18),(8,17),(8.83,-13),(9.11,-12),(9.48,34),(12,29),(31,22),(32.8,54),(34,41),(41,27),(58,17),(61,-5),(64,19),(68.2,44),(69.6,40),(72,14),(74,18),(75,8)])
 rkey(ah,(6+6*sin(t*6)*gate(t,57.3,58.66)+9*gate(t,73,74)+3*sin(9*t)*gate(t,8,9),3*sin(t*3)+16*gate(t,8,9)-13*gate(t,32.3,34.5)+14*gate(t,59,61),turn),f)
 rkey(kh,(4*sin(t*9)*gate(t,0,5)+5*gate(t,2.57,3.56),-6*gate(t,2.5,4)+6*gate(t,61.4,63),7-24*gate(t,0,2.34)+8*gate(t,4,5.22)+110*gate(t,68,70.6)),f)
 for i,o in enumerate(ka):
  up=gate(t,2.42,4.69) if i else gate(t,.45,2.1)
  rkey(o,(-48*up,(1-i*2)*(58*up+13*gate(t,58,61.3)),0),f)
for idx,g in enumerate(grapes[5:46]):
 row=idx//7;col=idx%7;phase=rnd.random()*6.28;P=g.location.copy();base=rnd.uniform(-10,12)
 arms=kids(g,'Arm');legs=kids(g,'Leg')
 for f in list(range(1,2251,5))+[2250]:
  t=(f-1)/30;u=t-row*.044-col*.023
  chin=gate(u,20.79,23.61,.38)
  roll=hop(t,25.19+row*.55,25.64+row*.55)
  reach=gate(t,48.45+row*.52,49.59+row*.52,.29) if col>=4 else 0
  side=gate(t,29.41,31.48,.47) if idx==40 else 0
  nudge=gate(t,52.35,53.39,.39) if idx==40 else 0
  surprise=hop(u,67.98,68.73)
  tpose=t if t<54.97 or t>=67.88 else 55
  offset=.024*(1+sin(phase+3.8*tpose))+.22*roll+.12*reach+.206*surprise
  put(g,'location',P+Vector((.538*side+.27*nudge,0,offset)),f)
  rkey(g,(-27*chin+41*gate(t,22.64,24.6) * (idx==10), 4*sin(phase+2.76*tpose)+12*side+21*nudge,base+gate(u,33,36)*(-17+col*1.2)+(123 if row<5 else 76)*gate(u,68,74.49,.37)),f)
  for j,a in enumerate(arms):
   d=2*j-1
   if col>=4 or idx==10 or idx%6==0:
    h=max(reach,nudge*j,gate(u,33.12,35.1)*j,gate(t,22.87,24.6)*(idx==10))
    put(a,'location',(d*(.813-.14*h),-.033-.24*h,-.174+.79*h),f)
    rkey(a,(-55*h,d*(-16+56*h),0),f)
   if idx==40:
    put(legs[j],'location',(d*(.199+.347*side),0,-.848),f)
    rkey(legs[j],(0,-d*side*53,0),f);put(legs[j],'scale',(1,1,1+.65*side),f)
print('Crowd animated',flush=True)
sa=kids(star,'Arm');sl=kids(star,'Leg')
# run, trip, tumble, relay and catch
start=(3.875,-1.73,1.194)
dest=(5.368,7.525,4.485)
for f in range(1,2252,2):
 t=(f-1)/30;run=gate(t,45.24,47.66,.27);step=sin((t-45.25)*16.1)
 look=gate(t,37.4,39.26,.58)+gate(t,41.01,42.55,.49)
 talk=sum(gate(t,a,z,.11) for a,z in [(20.34,21.82),(35.57,36.34),(38.3,38.98),(42.13,44.79),(61.98,63.5),(65.38,66.4),(70,71.68),(72,72.91)])
 p=track(t,[(0,*start),(41.8,*start),(42.7,3.44,-1.83,1.19),(44.87,3.44,-1.83,1.19),(45.56,4.11,-1.836,1.19),(47.5,5.42,.69,.949),(48.03,5.39,1.22,.63),(48.56,5.263,1.766,.672),(49.04,5.22,2.257,2.15),(51.94,5.368,7.525,5.362),(52.28,*dest),(75,*dest)])
 p.z+=.146*abs(step)*run+.043*talk*(1+sin(17*t))+.25*hop(t,35.5,36.01)+.158*hop(t,38.11,38.62)+.342*hop(t,45.16,45.66)+.119*hop(t,48.02,48.46)+.123*hop(t,52.29,52.62)
 if 49.04<t<51.94:
  u=(t-49.04)/2.9;p.y=2.257+u*5.268;p.z=2.15+u*3.212+.338*abs(sin(5*pi*u))
 sc=curve(t,[(0,1.012),(45.1,1.012),(47.51,.61),(48.54,.55)])
 squash=.133*bump(t,48.03,.12)+.115*bump(t,52.28,.18)
 rot=(curve(t,[(0,0),(45.2,0),(45.57,12),(47.52,12),(48.05,99),(48.5,76),(49.4,9),(50.85,-17),(51.77,4),(52.28,0)])-19*look+talk*5*sin(13*t)+13*gate(t,65.15,67.04),
 curve(t,[(0,0),(36,0),(36.6,13),(38,-7),(40.8,0),(48,0),(49,22),(50.1,-25),(51.5,13),(52.3,-6),(53.5,0),(61,0),(63,9),(65,0),(70,-9),(72,12),(73.47,6)])+run*9*step,
 curve(t,[(0,-5),(37,0),(37.75,104),(38.66,-39),(39.8,-7),(40.6,3),(41.53,111),(42.28,-21),(43.7,-6),(45.07,-30),(45.56,110),(47.63,172),(48.7,160),(49.7,54),(51.3,-26),(52.53,2),(68,0),(69.5,-17),(71,0)]))
 put(star,'location',p,f);rkey(star,rot,f);put(star,'scale',(sc*(1+squash),sc,sc*(1-squash)),f)
 lift=gate(t,35.17,37.94,.25)+gate(t,42.16,44.4)+gate(t,61.92,64)+gate(t,71.7,73.51)
 for j in [0,1]:
  d=j*2-1;up=lift*j+gate(t,44.47,45.24)*(1-j)+gate(t,47.43,52.36)
  put(sa[j],'location',(d*(.81-.099*up),-.092+run*step*d*.28,-.165+.64*up),f)
  rkey(sa[j],(-up*25+run*step*d*63,d*(-17+up*(49+17*sin(t*12))),0),f)
  rkey(sl[j],(-run*step*d*56,d*(-6-22*gate(t,47.5,51.99)),0),f)
  put(sl[j],'location',(d*.199,-run*step*d*.15,-.86+.144*run*abs(step)),f)
 cpos=p.copy();cr=rot
 if 47.7<t<53.4:
  cpos=track(t,[(47.7,5.415,.8,.795),(48.29,5.11,2.67,1.597),(49.91,5.36,7.48,3.471),(52.33,5.36,7.48,3.471),(52.94,5.132,7.5,5.054),(53.4,*dest)])
  cpos.z+=.74*hop(t,47.7,48.29)+1.17*hop(t,48.29,49.91)
  cr=(curve(t,[(47.7,32),(48.29,6),(49.91,0),(52.46,0),(52.95,-20),(53.4,0)]),0,curve(t,[(47.7,174),(49.91,461),(52.41,461),(53.4,540)]))
 elif t>=53.4:cr=(rot[0],rot[1],rot[2]+540)
 put(cap,'location',cpos,f);rkey(cap,cr,f);put(cap,'scale',(sc,)*3,f)
# camera blocking
shots=[
(0,'Spawn',(3.75,-16.65,6.025),(-.36,.14,3.25),(2.2,-13.2,5.2),(-1.52,.34,3.95)),
(2.55,'The answer',(.45,-9.52,5.94),(-.33,.28,4.69),(.15,-8.46,5.43),(-.3,.28,4.69)),
(4.12,'New attachment',(-.17,-4.7,5.44),(-3.96,-.84,4.25),(-.66,-4.2,5.1),(-3.69,-.998,4.19)),
(5.5,'Selfie',(.235,-6.27,5.36),(-.3,.62,5.32),(.19,-5.45,5.36),(-.3,.62,5.27)),
(8,'Good bro',(-1.22,-4.64,4.99),(-4.22,-.72,4.36),(-1.02,-5.79,5.26),(-4.1,-.78,4.06)),
(10,'Five taps',(.092,-4.04,4.95),(-.28,-.38,4.913),(.07,-3.86,4.938),(-.28,-.38,4.913)),
(15.56,'Inspect',(.07,-3.86,4.938),(-.28,-.38,4.913),(10.47,-3.5,7.72),(.99,2.73,3.4)),
(20.29,'Chins up',(6.64,-2.65,4.94),(3.79,3.87,2.642),(4.17,-1.83,3.1),(3.45,3.86,2.44)),
(22.65,'Which chin',(2.43,.681,2.51),(1.846,3.305,1.888),(1.995,1.168,2.18),(1.846,3.305,1.912)),
(25,'Scan',(1.846,-6.48,12.85),(1.846,4.61,2.82),(2.48,-6.06,12.49),(1.846,4.75,2.98)),
(28.65,'The gap',(6.59,3.174,6.53),(4.88,7.52,4.371),(5.86,4.22,5.65),(4.774,7.52,4.44)),
(31.96,'Whose camera',(-1.22,-5.96,4.81),(-4.38,-.34,4.322),(-1.81,-4.21,4.574),(-4.47,-.31,4.551)),
(34.03,'Look',(5.8,-4.54,5.5),(3.625,3.29,2.39),(4.27,-2.74,4.04),(3.427,3.6,2.309)),
(35.13,'Me',(4.05,-7.52,2.414),(3.261,-1.76,1.26),(4.23,-6.043,1.696),(3.573,-1.762,1.33)),
(37.46,'Oops',(5.2,-5.124,2.164),(3.85,-1.726,1.46),(4.55,-4.853,1.915),(3.875,-1.731,1.283)),
(39.55,'Timer',(-.8,-6.25,5.93),(-4.36,-.68,4.246),(-1.096,-5.65,5.688),(-4.412,-.597,4.251)),
(41.48,'Settings',(3.427,-5.686,2.93),(2.94,-1.786,1.49),(3.469,-6.802,2.455),(3.25,-1.793,1.321)),
(45,'Sprint',(5.52,-6.893,2.71),(3.526,-1.718,1.296),(8.62,-2.592,1.777),(5.49,.793,1.176)),
(47.43,'Trip',(8.662,-1.26,1.58),(5.412,.9,.949),(8.933,.462,2.25),(5.22,1.967,1.39)),
(48.79,'Relay',(10.05,-.651,4.06),(5.31,2.75,2.03),(9.18,3.967,6.53),(5.306,6.92,5.02)),
(52.18,'Visor',(6.724,2.986,5.76),(4.931,7.523,4.594),(5.6,4.3,5.162),(5.126,7.525,4.485)),
(55,'Class photo',(.75,-12.85,5.9),(.58,3.52,3.48),(.75,-11.92,6.26),(.58,3.52,3.52)),
(57.36,'Accepted',(-.27,-5.53,5.544),(-4.1,-.57,4.31),(-1.14,-4.618,5.03),(-4.13,-.79,4.199)),
(58.65,'Same picture',(.235,-5.63,5.36),(-.3,.62,5.32),(.155,-4.67,5.358),(-.3,.62,5.215)),
(61.65,'Tiny voice',(.18,-4.865,5.29),(-.28,.13,5.186),(.06,-4.102,5.26),(-.28,.13,5.068)),
(63.8,'Why',(-1.39,-3.6,4.953),(-4.686,-.42,4.69),(-1.926,-3,4.894),(-4.686,-.42,4.69)),
(65,'Zoom',(5.71,3.954,5.414),(5.368,7.525,4.485),(5.396,5.82,4.79),(5.368,7.525,4.53)),
(68,'The turn',(8.343,-2.587,7.235),(2.34,5.712,3.34),(6.776,-1,6.87),(2.993,5.976,3.613)),
(69.89,'Mom',(5.25,4.38,4.965),(5.368,7.525,4.49),(5.44,5.17,5.04),(5.368,7.525,4.475)),
(71.63,'Decision',(-1.243,-4.743,5.32),(-4.114,-.761,4.119),(-1.2,-5.165,5.275),(-4.271,-.76,4.135)),
(74.37,'Again',(2.39,-13,5.49),(-.943,.34,3.43),(3.75,-16.65,6.025),(-.36,.14,3.25))]
for ix,(a,name,p,q,z,y) in enumerate(shots):
 f0=round(a*30)+1;f1=round(shots[ix+1][0]*30) if ix+1<len(shots) else 2250
 s.timeline_markers.new(name,frame=f0)
 for fr in list(range(f0,f1,3))+[f1]:
  u=(fr-f0)/(f1-f0);u=smooth(u) if ix not in [17,18,19] else u
  if name=='Zoom':u=.91*smooth(u*6)+.09*u
  pos=Vector(p).lerp(Vector(z),u);foc=Vector(q).lerp(Vector(y),u)
  if name=='Inspect':
   angle=u*1.24;radius=3.85+7.94*smooth(min(1,u*1.6));pos=Vector((-.28+radius*sin(angle+.09),.02-radius*cos(angle),4.94+2.78*u))
  if name=='Class photo':pos.z+=.15
  if name=='Trip':pos.z+=.19*sin(fr*1.3)*bump(fr/30,48.08,.4)
  if name=='Sprint':pos.z+=.062*sin(fr*.82)
  put(hero,'location',pos,fr);put(hero,'rotation_euler',(foc-pos).to_track_quat('-Z','Y').to_euler(),fr)
print('Camera ready',flush=True)

def relocate(n,objs,frames):
 a=group(n)
 for o in objs:o.parent=a
 for f,x,y,z in frames:put(a,'location',(x,y,z),f)
def shift(n,ls,spans):
 keys=[] if spans[0][0]<.1 else [(1,0,0,0)]
 for a,z,x,y in spans:keys.extend([(round(a*30),0,0,0),(round(a*30)+1,x,y,0),(round(z*30),x,y,0),(round(z*30)+1,0,0,0)])
 if spans[0][0]<.1:keys[:4]=[(1,0,0,-12),(481,0,0,-12),(521,0,0,0)]
 relocate(n,ls,keys)
crowd=[o for c in b.data.collections if c.name.startswith('05') for o in c.objects if not o.parent]
shift('Photo mode',[*crowd,star,camrig,cap],[(.033,17.04,0,90),(58.65,65,0,90),(74.37,75,0,90)])
# class picture compositions
shift('Kit • marks',[kitroot],[(25,31.96,-18,0),(55,57.36,-3.43,1.35)])
shift('Ari • marks',[ari],[(55,57.36,-8,0)])
# put another hint of green above the visor on reverse shots
for i in range(18):
 x=-50.4+i*3.06
 box('Distant trees',(x,24.21,2.258),(3.094,3,rnd.uniform(6,10)),pine if i%2==0 else grass,.03)

# The proof appears only with the shutter. Return to a clean smile on retake.
khsmile=line('Before the photo',[(x,-math.sqrt(1.584**2-x*x)-.016,-.59+.433*(x/.736)**2) for x in [-.736,-.52,-.26,0,.26,.52,.736]],.066,faceink,kh)
for o in [kid(kh,'Smile decal')]+grapes[:5]+[khsmile]:
 sc=o.scale.copy()
 for f,val in [(1,False),(165,False),(166,True),(2231,True),(2232,False),(2251,False)]:
  put(o,'scale',sc*(1 if val!=(o==khsmile) else .00001),f)
# match the spawn end of the loop
for f in range(2232,2251):
 t=(f-2232)/18;put(ari,'location',(-4.686,-.42,.076+2.15*smooth(t)),f)
s.frame_set(1);b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.data.texts.new('Storyline').write(Path(W,'Classic-Grapes-Storyline.md').read_text(encoding='utf-8-sig'))
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=os.path.join(W,'animation.blend'))
if 'bake' in sys.argv:
 dg=b.context.evaluated_depsgraph_get()
 geo=[];mats=[];moving=[];indices={}
 def dynamic(o):
  while o:
   if o.animation_data:return True
   o=o.parent
  return False
 for o in list(s.objects):
  if o.type not in ['CURVE','FONT','MESH']:continue
  ob=o.evaluated_get(dg);me=ob.to_mesh();m=me.materials[0];me.calc_loop_triangles()
  def read(arr,attr,n,dtype=np.float32):
   a=np.empty(len(arr)*n,dtype=dtype);arr.foreach_get(attr,a);return a.reshape(-1,n)
  tris=read(me.loop_triangles,'vertices',3,np.int32).ravel()
  verts=read(me.vertices,'co',3)[tris];nm=read(me.vertices,'normal',3)[tris]
  if o.name.startswith(('Stud','Head','Block','Arm','Leg','Torso','Court','Bench','Bleacher','Edge','Phone','Visor band','Visor bill')):nm=read(me.corner_normals,'vector',3)[read(me.loop_triangles,'loops',3,np.int32).ravel()]
  a=np.empty((len(verts),11),'f');a[:,:3]=verts;a[:,3:6]=nm;a[:,6:9]=np.array(m.diffuse_color[:3])**(1/2.2)
  a[:,9]=1 if m.name in ['Sky','Clouds','Decals'] else (2 if o.name.startswith('Grape skin') else 0)
  a[:,10]=len(mats);geo.append(a);indices[o.name]=len(mats)
  if dynamic(o):moving.append((len(mats),o))
  mats.append(np.array(o.matrix_world));ob.to_mesh_clear()
 for o in grapes+[ah,kh,pa,star,cap]:
  if o.name not in indices:indices[o.name]=len(mats);moving.append((len(mats),o));mats.append(np.array(o.matrix_world))
 import json
 json.dump(indices,open(W+'/ids.json','w'))
 np.save(W+'/geo.npy',np.concatenate(geo));print('Geometry',sum(map(len,geo)),len(moving),flush=True)
 frames=np.lib.format.open_memmap(W+'/frames.npy',mode='w+',dtype='f',shape=(2250,len(mats),4,4))
 M=np.array(mats,dtype='f');vps=[]
 proj=hero.calc_matrix_camera(dg,x=1920,y=1080)
 for i in range(2250):
  s.frame_set(i+1)
  for j,o in moving:M[j]=o.matrix_world
  frames[i]=M
  vps.append(np.array(proj@hero.matrix_world.inverted()))
  if i%300==0:print('Frame',i,flush=True)
 np.save(W+'/vp.npy',vps)
 frames.flush()

