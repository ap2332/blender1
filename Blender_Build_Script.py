# Tropical Luxury Villa 1.0.0 | Blender 5.3 | Run in a fresh background session
# SPDX-License-Identifier: MIT-0 OR 0BSD OR CC0-1.0
# See LICENSE-mit-0.md, LICENSE-0bsd.md, or LICENSE-cc0.md.
import bpy as b, bmesh, random,sys
from math import *
from mathutils import Vector as V
from pathlib import Path
out=Path(__file__).resolve().parent
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
assert b.app.background, "Use blender -b --factory-startup -P Blender_Build_Script.py"
b.ops.wm.read_factory_settings(use_empty=True)
D=b.data
s=b.context.scene
R=random.uniform
random.seed(81)
def group(n):
 global g
 g=D.collections.new(n);s.collection.children.link(g)
def obj(n,d,p):
 o=D.objects.new(n,d);g.objects.link(o);o.location=p;return o
def mesh(n,v,f,m,p=(0,0,0),smooth=False):
 d=D.meshes.new(n);d.from_pydata(v,[],f);d.materials.append(m)
 if smooth:d.polygons.foreach_set('use_smooth',[True]*len(f))
 return obj(n,d,p)
def bevel(o,r):
 if r:
  a=o.modifiers.new('Soft edges','BEVEL');a.width=r;a.segments=4 if r>.025 else 2;a.harden_normals=True
 return o
def B(n,x,y,z,w,d,h,m,r=.006,a=0):
 o=mesh(n,[(i*w/2,j*d/2,k*h/2) for k in (-1,1) for j in (-1,1) for i in (-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)],m,(x,y,z))
 o.rotation_euler.z=a;return bevel(o,r)
def lat(n,x,y,z,profile,m,N=40):
 v=[(r*cos(i*tau/N),r*sin(i*tau/N),h) for r,h in profile for i in range(N)]
 f=[(j+i,j+(i+1)%N,j+(i+1)%N+N,j+i+N) for j in range(0,len(v)-N,N) for i in range(N)]
 o=mesh(n,v,f+[tuple(reversed(range(N))),tuple(range(len(v)-N,len(v)))],m,(x,y,z),True)
 for i in [-1,-2]:o.data.polygons[i].use_smooth=False
 return o
def C(n,x,y,z,r,h,m,t=None):
 return lat(n,x,y,z,[(r,-h/2),(t if t!=None else r,h/2)],m,24 if r<.08 else 56)
def rod(n,p,q,r,m):
 u=V(q)-V(p);o=C(n,*((V(p)+V(q))/2),r,u.length,m);o.rotation_euler=u.to_track_quat('Z','Y').to_euler();return o
def ball(n,x,y,z,w,d,h,m):
 o=lat(n,x,y,z,[(w*cos(i*pi/20),h*sin(i*pi/20)) for i in range(-9,10)],m,28);o.scale.y=d/w;return o
def line(n,pts,r,m):
 d=D.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=2;d.materials.append(m)
 l=d.splines.new('POLY');l.points.add(len(pts)-1)
 for a,p in zip(l.points,pts):a.co=(*p,1)
 return obj(n,d,(0,0,0))
def color(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def M(n,c,rough=.5,alt=None,scale=(1,1,1),metal=0,glow=0):
 m=D.materials.new(n);m.use_nodes=True;m.diffuse_color=color(c)
 nd=m.node_tree.nodes;L=m.node_tree.links.new
 p=next(i for i in nd if i.type=='BSDF_PRINCIPLED').inputs
 p['Base Color'].default_value=color(c);p['Roughness'].default_value=rough;p['Metallic'].default_value=metal
 if glow:p['Emission Color'].default_value=color(c);p['Emission Strength'].default_value=glow
 if alt:
  def node(t,x,y=0):
   a=nd.new('ShaderNode'+t);a.location=(x,y);return a
  u=node('TexCoord',-1270);v=node('VectorMath',-1040);v.operation='MULTIPLY';v.inputs[1].default_value=scale;L(u.outputs['Object'],v.inputs[0])
  a=node('TexNoise',-810);a.inputs['Scale'].default_value=1;a.inputs['Detail'].default_value=5;a.inputs['Distortion'].default_value=.32;L(v.outputs[0],a.inputs[0])
  cr=node('ValToRGB',-535);e=cr.color_ramp.elements;e[0].position=.28;e[0].color=color(c);e[1].position=.72;e[1].color=color(alt)
  if 'Marble' in n:e.new(.472).color=color('ded6c8');e.new(.478).color=color('b8ae9e');e.new(.485).color=color('e2ddcf')
  L(a.outputs[0],cr.inputs[0]);L(cr.outputs[0],p['Base Color'])
  bump=node('Bump',-300,-320);bump.inputs['Strength'].default_value=.24;bump.inputs['Distance'].default_value=.001 if max(scale)>30 else .018
  L(a.outputs[0],bump.inputs['Height']);L(bump.outputs[0],p['Normal'])
 return m
iv=M('Limewash','efe8da',.76)
con=M('Board concrete','a69f93',.62,'f4eee2',(3,3,4))
stone=M('Travertine','85735d',.55,'e8dabe',(1,1,14))
mar=M('Marble | crema','cfc6b7',.24,'f7f1e7',(.64,1.43,1.1))
teak=M('Teak','61301a',.38,'cc8c50',(1,24,18))
oak=M('Oak smoked','381e14',.42,'a16a3d',(20,18,.9))
black=M('Bronze black','252324',.3,metal=.55)
gold=M('Champagne','cd9654',.29,metal=.82)
tv=M('OLED','101015',.13,metal=.3)
cloth=M('Boucle','cbbba5',.89,'fff8ed',(180,180,180))
rust=M('Saddle leather','a34f2b',.41,'ce8050',(85,85,85))
blue=M('Eucalyptus linen','254543',.8,'60857c',(130,130,130))
rug=M('Sisal','907d66',.95,'d6c4a8',(95,9,35))
lamp=M('Opal light','ffce91',glow=5)
led=M('Cove','ffb869',glow=9)
glass=M('Low iron','b4d3da',.065,metal=.72)
nt=glass.node_tree;mix=nt.nodes.new('ShaderNodeMixShader');mix.location=(320,0);mix.inputs[0].default_value=.09
nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mix.inputs[1]);nt.links.new(next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED').outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL').inputs[0])
water=M('Lagoon | ripples','065462',.105,'209ba2',(2.3,6,2),.32)
for n in water.node_tree.nodes:
 if n.type=='BUMP':n.inputs['Distance'].default_value=.083;n.inputs['Strength'].default_value=.52
 if n.type=='BSDF_PRINCIPLED':n.inputs['Coat Weight'].default_value=.72;n.inputs['Coat Roughness'].default_value=.05
grass=M('Turf','254426',.88,'819247',(4,4,4))
leaves=[M('Botanical '+str(i),c,.48) for i,c in enumerate(['193e21','356425','688634','2c572c','809344','153b2b'])]
group('01 | Concrete and cantilevers')
B('Foundation',0,9,-.32,24,18,.56,con)
for i in range(20):
 for j in range(15):B('Crema slab',-11.4+i*1.2,.6+j*1.2,-.02,1.198,1.198,.04,mar,.001)
for x,y,w,d in [(0,2.5,26,10),(-7,12.75,12,10.5),(7,12.75,12,10.5),(0,16.5,2,3)]:
 B('Gallery slab',x,y,3.81,w,d,.38,con,.02);B('Soffit',x,y,3.59,w,d,.06,teak)
B('Floating roof',0,8.35,7.78,26.6,20.5,.44,con,.025)
B('Canopy lining',0,8.35,7.53,26.3,20.2,.06,teak)
for z,y,w in [(3.61,-2.37,25.6),(7.55,-1.74,26)]:
 B('Shadow reveal',0,y,z-.05,w,.15,.12,black)
 B('Amber slot',0,y-.08,z-.064,w-.1,.015,.022,led)
for z in (0,4):
 for x in (-11.87,11.87):
  B('Side wall',x,12+1,z+1.75,.26,10,3.5,iv)
  for j in range(5):
   B('Side glazing',x,.8+1.6*j,z+1.75,.014,1.6,3.5,glass,0)
   B('Steel jamb',x,j*1.6,z+1.75,.15,.06,3.5,black)
 for x in [-11.82,-3,3,11.82]:
  B('Stone pier',x,0,z+1.78,.36,.62,3.56 if not z else 3.5,stone)
 for i in range(16):
  x=-12+i*1.5
  for y in (0,17.86):
   if not (y==0 and i in [3,4,10,11] and not z):B('Slider',x+.75,y,z+1.73,1.49,.012,3.46,glass,0)
   B('Mullion',x,y,z+1.75,.054,.12,3.5,black)
 for y in (0,17.86):
  B('Lintel',0,y,z+3.47,24,.18,.1,black)
  B('Track',0,y,z+.018,24,.12,.036,black)
for x in [-10.8,2.1,10.8]:
 for i in range(13):B('Solar fin',x+(i-6)*.176,-.47,5.75,.079,.36,3.5,oak,.008,.34)
for x in [-9,0,9]:
 B('Terrace guard',x,-2.33,4.55,8 if x else 10,.025,1.1,glass)
 B('Handrail',x,-2.33,5.1,8 if x else 10,.04,.038,black)
for i in range(17):B('Baluster',-12.8+1.6*i,-2.33,4.55,.028,.04,1.1,black)
for x in [-12.93,12.93]:
 B('Side guard',x,7.8,4.55,.02,20.25,1.1,glass);B('Side cap',x,7.8,5.1,.04,20.25,.04,black)
for i in range(23):
 z=(i+1)*4/23;y=7.65+i*.32
 B('Open stair',0,y,z-.066,1.96,.32,.132,teak)
 for x in [-.94,.94]:C('Stair spindle',x,y,z+.46,.017,.92,black)
for x in [-.94,.94]:
 rod('Stair grip',(x,7.65,1.094),(x,14.69,4.92),.032,oak)
 rod('Stringer',(x*.68,7.65,0),(x*.68,14.69,3.83),.09,black)
 B('Void glass',x*1.1,11.25,4.55,.02,7.5,1.1,glass)
B('Void return',0,7.52,4.55,2,.02,1.1,glass)
for x in [-6.9,6.9]:B('Service spine',x,8.3,1.78,9.7,.3,3.56,iv)
for x in [-3,3.6]:B('Suite division',x,8.8,5.75,.2,17.6,3.5,iv)
for x,w in [(-8.3,7),(-.5,4.8),(7,6.6)]:B('Suite wall',x,7,5.75,w,.22,3.5,iv)
for x in [-3,3.6]:
 # leave an opening to rear landing
 o=min((o for o in g.objects if o.name.startswith('Suite division')),key=lambda o:abs(o.location.x-x));o.dimensions.y=14;o.location.y=7

def plant(x,y,z,h,pot=True):
 if pot:
  lat('Stoneware',x,y,z,[(h*r,h*t) for r,t in [(.1,0),(.15,.23),(.14,.26),(.126,.26),(.12,.21)]],stone)
  z+=h*.22;h*=.78
 v=[];f=[]
 for j in range(32):
  a=j*2.4;u=V((cos(a),sin(a),0));w=V((-sin(a),cos(a),0));l=R(.65,1.1);k=j/32
  for i in range(9):
   t=i/8;p=u*h*t*(.14+.56*k)+V((0,0,h*l*(t-.81*k*t*t)))
   r=h*.082*sin(pi*t)**.75;idx=len(v);v.extend([p-w*r,p+V((0,0,-r*.32)),p+w*r])
   if i:
    for b0 in [idx,idx+1]:f.append((b0-3,b0-2,b0+1,b0))
 o=mesh('Bird of paradise',v,f,random.choice(leaves), (x,y,z),True)
 for m in leaves:o.data.materials.append(m)
 for i,p in enumerate(o.data.polygons):p.material_index=(i//16)%6
def books(x,y,z):
 for i,m in enumerate([iv,black,stone]):B('Monograph',x,y,z+.022+i*.044,.32,.24,.044,m,.003,i*.09)
def vase(x,y,z,h,m):
 lat('Thrown ceramic',x,y,z,[(h*r,h*t) for r,t in [(.19,0),(.28,.06),(.34,.48),(.31,.68),(.14,.87),(.13,1),(.1,1),(.09,.9)]],m)
def art(x,y,z,w,h):
 B('Gallery frame',x,y,z,w,.07,h,oak);B('Gesso',x,y-.04,z,w-.06,.02,h-.06,iv)
 for i,(dx,dz,r,m) in enumerate([(-.12,.16,.25,rust),(.09,-.13,.28,blue),(-.16,-.21,.14,stone)]):
  C('Abstract print',x+w*dx,y-.052-i*.004,z+h*dz,w*r,.003,m).rotation_euler.x=pi/2
def silk(x,z):
 v=[];f=[]
 for j in range(9):
  for i in range(101):
   v.append(((i/100-.5)*(1.23-.23*j/8),.082*sin(i*.68+.45*sin(j*.6+i*.07)),j*.434))
   a=len(v)-1
   if i*j:f.append((a-102,a-101,a,a-1))
 mesh('Pleated linen',v,f,cloth,(x,.29,z+.015),True)
for x in [-11,-3.6,3.6,11]:
 for z in [0,4]:silk(x,z)
group('02 | Salon')
def sofa(x,y,z,N,m):
 B('Walnut plinth',x,y,z+.103,N*1.02,.95,.206,oak,.05)
 for i in range(N):
  X=x+(i-(N-1)/2)*1.02
  B('Deep seat',X,y,z+.324,1.016,1.07,.278,m,.11)
  B('Backrest',X,y-.43,z+.565,1.018,.3,.72,m,.14).rotation_euler.x=.14
  if i%2==0:B('Throw pillow',X+.13,y-.16,z+.676,.55,.25,.5,blue if i else rust,.123,.19).rotation_euler.x=.24
 for k in [-1,1]:B('Bolster',x+k*(N*.51+.122),y,z+.43,.246,1.05,.54,m,.105)
def table(x,y,z,r):
 C('Drum',x,y,z+.158,r*.68,.316,oak)
 bevel(C('Marble top',x,y,z+.352,r,.072,mar),.017);books(x,y,z+.388)
def chair(x,y,z,a,m=rust,h=.46):
 for i in [-1,1]:
  for j in [-1,1]:
   u=i*.19*cos(a)-j*.18*sin(a);v=i*.19*sin(a)+j*.18*cos(a)
   rod('Splayed leg',(x+u*1.16,y+v*1.16,z),(x+u,y+v,z+h-.05),.024,oak)
 B('Seat',x,y,z+h-.052,.54,.53,.104,m,.05,a)
 pts=[(x+.29*cos(t+a),y+.29*sin(t+a),z+h+.28) for t in [pi+i*pi/22 for i in range(23)]]
 line('Bentwood rail',pts,.041,oak)
 for p in pts[::2]:rod('Spindle',p,(x+(p[0]-x)*.83,y+(p[1]-y)*.83,z+h-.04),.014,oak)
B('Woven carpet',-7,4.59,.014,6.8,4.68,.028,rug,.012)
sofa(-7,3,.028,4,cloth);table(-7.32,4.92,.028,.88);table(-5.95,4.51,.028,.49)
for y in [4.8,5.8]:chair(-9.7,y,.028,-1.24)
for i in range(76):B('Walnut flute',-11.65+i*.122,8.09,1.78,.094,.12,3.56,oak)
for i in range(4):B('Feature panel',-9.35+i*1.57,7.97,1.78,1.565,.14,3.56,stone)
B('Cinema',-7,7.84,1.66,3.14,.12,1.79,black,.04);B('Display',-7,7.77,1.66,3.09,.023,1.74,tv)
B('Floating console',-7,7.64,.4,7.56,.58,.34,teak,.02)
B('Underlight',-7,7.61,.219,7.3,.02,.025,led)
for x in [-9.6,-4.6]:vase(x,7.57,.57,.46,black);books(x+.47,7.55,.57)
plant(-10.95,6.86,0,2.44);plant(-3.13,6.77,0,1.58)
for i in range(3):
 x=-7+i*.65-.65;z=2.55+.21*i
 line('Halo',[(x+.72*cos(t*.06283),4.66+.72*sin(t*.06283),z+.13*cos(t*.06283+i)) for t in range(101)],.025,lamp)
 for j in range(3):
  a=j*tau/3;rod('Suspension',(x+.72*cos(a),4.66+.72*sin(a),z+.13*cos(a+i)),(x,4.66,3.56),.005,black)
group('03 | Kitchen and dining')
B('Bookmatched backsplash',7,8.1,1.7,9.3,.08,3.4,mar)
for i in range(12):
 x=2.66+i*.78
 if i in [0,1,10,11]:
  B('Pantry',x,7.76,1.75,.773,.72,3.5,oak)
  B('Pull',x+.27,7.38,1.4,.024,.04,.78,gold)
  if i==1:
   for z in [1,1.66]:B('Oven',x,7.37,z,.71,.068,.61,tv);B('Oven handle',x,7.31,z+.18,.58,.05,.034,gold)
 else:
  B('Drawers',x,7.76,.45,.775,.7,.9,oak);B('Upper doors',x,7.86,2.66,.774,.44,1.68,teak)
  for z in [.35,.68]:B('Reveal',x,7.4,z,.76,.018,.022,black)
B('Worktop',6.95,7.72,.935,6.24,.78,.07,mar)
B('Task strip',6.95,7.7,1.81,6.19,.04,.022,led)
B('Induction',7,7.67,.98,1.08,.54,.019,tv)
for i in range(3):vase(4.45+i*.35,7.66,.97,.33+i*.09,[black,stone,iv][i])
B('Island',7,5.64,.46,4.46,1.01,.92,oak)
B('Waterfall counter',7,5.48,.96,4.8,1.4,.08,mar,.014)
for x in [4.66,9.34]:B('End slab',x,5.48,.46,.12,1.4,.92,mar)
B('Inset sink',7.8,5.6,1.003,.74,.43,.009,black)
line('Mixer',[(7.8,5.9,1),(7.8,5.9,1.42),(7.8,5.6,1.42),(7.8,5.6,1.31)],.023,gold)
plant(5.35,5.55,1,.57)
for x in [5.6,7,8.4]:
 chair(x,4.51,0,0,blue,.69)
 C('Pendant stem',x,5.42,2.91,.014,1.29,gold);ball('Pearl',x,5.42,2.18,.17,.17,.17,lamp)
B('Dining oak',7,2.38,.76,3.46,1.22,.09,teak,.044)
for x in [5.92,8.08]:C('Pedestal',x,2.38,.3575,.265,.715,oak,.21)
for k in [-1,1]:
 chair(7+k*2.01,2.38,0,k*pi/2)
 for x in [5.88,7,8.12]:
  chair(x,2.38+k*.87,0,pi if k==1 else 0)
  C('Porcelain',x,2.38+k*.39,.818,.115,.026,iv,.158)
  C('Tumbler',x+.25,2.38+k*.27,.88,.042,.15,glass)
vase(7,2.38,.805,.35,blue);plant(11,5.3,0,2)
group('04 | Suites')
for x in [-7.5,0,7]:
 B('Wool carpet',x,4.22,4.014,4.55,4,.028,rug)
 B('Platform',x,4.95,4.19,2.42,2.46,.33,oak,.075)
 B('Mattress',x,4.95,4.47,2.26,2.35,.31,cloth,.145)
 B('Duvet',x,4.69,4.65,2.37,1.96,.27,iv,.134)
 vv=[];ff=[]
 for i in range(101):
  u=(i-50)/50
  for j in range(25):
   t=j/24;w=abs(u);fold=.019*sin(t*19+u*4)+.009*sin(t*39+u*7)
   vv.append((max(-1.21,min(1.21,u*1.65))+fold*u,4.24+t*.76-.38+.031*sin(7*u+t),4.827+fold-.46*max(0,(w-.66)/.34)**1.5))
   a=len(vv)-1
   if i*j:ff.append((a-26,a-1,a,a-25))
 blanket=mesh('Cashmere runner',vv,ff,blue,(x,0,0),True)
 blanket.modifiers.new('Hem','SOLIDIFY').thickness=.018
 B('Headboard',x,6.25,4.82,4.55,.19,1.64,oak,.046)
 B('Backlight',x,6.35,5.62,4.37,.05,.04,led)
 art(x,6.83,6.48,1.78,1.42)
 for k in [-1,1]:
  for j in [0,1]:B('Pillow',x+k*.53,5.87-j*.284,4.89-j*.022,1.01,.34,.6,cloth if not j else stone,.164,.06*k).rotation_euler.x=-.34
  X=x+1.7*k
  B('Nightstand',X,5.83,4.3,.73,.64,.59,teak,.035);books(X,5.83,4.595)
  C('Drop',X,5.83,6.51,.013,1.98,gold);ball('Bedside globe',X,5.83,5.46,.16,.16,.16,lamp)
  for j in range(10):B('Wall rib',x+k*(1.46+.103*j),6.815,5.75,.073,.11,3.5,oak)
 plant(x-2.55,5.35,4,1.75)
 B('Bench',x,3.12,4.33,1.91,.55,.23,rust,.106)
 for X in [x-.74,x+.74]:B('Bench foot',X,3.12,4.11,.09,.41,.22,oak)
B('Bath partition',-7.6,10.1,5.75,.16,6,3.5,stone)
B('Bath door',-9.68,13,5.75,4.05,.1,3.5,oak)
B('Shower glass',-9.86,8.87,5.22,2.1,.02,2.44,glass)
C('Rain shower',-9.21,7.98,6.37,.26,.043,black)
rod('Shower stem',(-9.21,7.12,6.41),(-9.21,7.98,6.41),.022,black)
line('Tub spout',[(-8.6,10,4),(-8.6,10,4.92),(-8.94,10,4.92)],.034,gold)
ball('WC',-8.4,12.38,4.27,.25,.37,.24,iv)
B('Cistern',-8.4,12.78,4.42,.5,.25,.84,iv,.07)
for x in [-9,-5.5,0,7]:
 B('Landing bench',x,16.63,4.28,2.61,.64,.56,teak,.066)
 B('Seat pad',x,16.63,4.62,2.6,.63,.13,cloth,.06)
for x in [-10,-4,4,10]:
 plant(x,15.3,4,1.94)
 plant(x,15.3,0,1.94)
lat('Soaking bath',-9.7,10,4,[(.66,0),(.94,.54),(.93,.6),(.85,.6),(.63,.13)],iv).scale.y=.54
B('Vanity',-11.3,10,4.53,.85,3,.64,teak)
for y in [9.3,10.7]:C('Basin',-11.3,y,4.94,.24,.18,iv,.32);C('Tap',-11.61,y,5,.018,.3,gold)
B('Mirror',-11.7,10,5.99,.05,3,1.6,M('Silver','e0e2df',.05,metal=1))
for i in range(7):
 B('Wardrobe',-7.14,7.57+i*.84,5.6,.74,.83,3.2,oak);B('Brass grip',-6.74,7.57+i*.84,5.45,.04,.024,.75,gold)
sofa(7,10,4,3,blue);table(7,12,4,.72)
for i in range(7):
 B('Library shelf',7,14,4.14+i*.46,5,.43,.06,oak)
 for j in range(26):B('Volume',4.69+j*.177,14,4.17+i*.46+.15,.13,.27,.3,random.choice([cloth,blue,rust,black,stone]))
group('05 | Arrival')
for x in [-7,7]:
 art(x,8.51,1.84,2.6,2.06);plant(x+2,9.4,0,2)
 B('Hall console',x,9,.86,3,.6,.09,teak)
 for X in [x-1,x+1]:C('Foot',X,9,.41,.14,.82,stone)
 vase(x,9,.905,.61,blue)
B('Pivot entry',0,17.73,1.74,3,.13,3.48,teak);C('Entry pull',.13,17.6,1.46,.027,1.58,gold)

group('06 | Infinity terrace')
B('Lawn',0,0,-.86,300,300,.52,grass)
for x,y,w,d in [(0,-2,27,4),(-10.75,-8,5.5,8),(10.75,-8,5.5,8)]:
 B('Deck structure',x,y,-.34,w,d,.52,black)
 for i in range(int(d*6)):B('Deck board',x,y-d/2+(i+.5)/6,-.045,w,.161,.07,teak,.004)
B('Basin',0,-8,-.38,16,8,.57,blue)
B('Water',0,-8,-.079,16,8,.046,water,.009)
B('Spillway',0,-12,-.343,16,.045,.57,water)
for x in [-8.13,8.13]:
 B('Coping',x,-8,-.006,.26,8,.036,stone)
for x in [-11.8,-10,-8.9,9.2,11]:
 B('Chaise',x,-7,.21,.92,2.1,.16,teak,.046)
 B('Pad',x,-7.34,.34,.88,1.42,.13,cloth,.054)
 B('Tilt cushion',x,-6.31,.54,.88,.8,.14,cloth,.06).rotation_euler.x=.54
 for j in [-1,1]:B('Chaise foot',x,-7+j*.83,.06,.79,.11,.14,black)
start=len(g.objects)
sofa(8,-1.35,-.01,3,cloth)
for ob in list(g.objects)[start:]:
 ob.location.x=16-ob.location.x;ob.location.y=-2.7-ob.location.y;ob.rotation_euler.z+=pi
table(8,-2.64,-.01,.51)
for i in range(9):B('Garden step',0,18.55+i*1.23,-.34,3,1.14,.52,stone)
group('07 | Coastal garden')
def palm(x,y,h):
 u=R(-1,1);v=R(-1,1)
 profile=[]
 for i in range(int(h*6)):
  t=i/(h*6);r=.15+.16*exp(-t*12)+.045*t
  profile.extend([(r,i/6),(r+.027,i/6+.14)])
 o=lat('Cocos trunk',x,y,-.6,profile,oak,16)
 for p in o.data.vertices:p.co+=V((u,v,0))*(p.co.z/h)**2
 verts=[];faces=[]
 for i in range(23):
  a=i*2.4;d=V((cos(a),sin(a),0));w=V((-d.y,d.x,0));z=V((0,0,1));k=i/23;l=R(2.75,4.25)*min(1,h/7)
  def spine(t):return d*l*t*(1-.63*k**4)+z*l*((.36+1.12*k)*t-(.94-.28*k)*t*t)
  line('Rachis',[(V((x+u,y+v,h-.78))+spine(j/12)) for j in range(13)],.021,leaves[2])
  for j in range(37):
   for sign in [-1,1]:
    t=.09+j*.024;P=spine(t);L=l*(.04+.135*sin(pi*t))*R(.78,1.16);a0=len(verts)
    for f in [0,.43,1]:
     p=P+L*(w*sign*f+d*f*(.34+t*.48)-z*(f*f*.72-.14*f))
     verts.extend([p,p+d*(.009 if f==1 else .087)])
    faces.extend([(a0+j0,a0+j0+1,a0+j0+3,a0+j0+2) for j0 in [0,2]])
 o=mesh('Coconut crown',verts,faces,leaves[0],(x+u,y+v,h-.78))
 for m in leaves:o.data.materials.append(m)
 for i,p in enumerate(o.data.polygons):p.material_index=(i//148)%6
for k in [-1,1]:
 for y,h in [(-13,8),(-7,11),(-2,8),(5,12),(13,9),(19,11)]:
  palm(k*R(14.3,16.8),y,h)
 for j in range(100):plant(k*R(13.8,18.5),R(-16,21),-.6,R(.8,2.7),False)
 for j in range(9):palm(k*R(3,24),R(21,31),R(8,16))
 for j in range(47):plant(k*R(2,22),R(19,26),-.6,R(1.5,4.5),False)
 for j in range(16):plant(k*R(8.7,14),R(-14,-12.6),-.6,R(.7,1.4),False)
 for j in range(6):B('Path stone',k*14,-11+j*1.76,-.55,.9,1.48,.11,stone)

# Roof drainage recess and coping
group('07b | Parapet and screens')
for y in [-1.78,18.48]:B('Parapet',0,y,8.115,26.6,.24,.23,con)
for x in [-13.18,13.18]:B('Parapet return',x,8.35,8.115,.24,20.02,.23,con)
B('Roof membrane',0,8.35,8.014,26.1,20,.028,M('Roof gravel','77746d',.93,'aba698',(32,32,32)))
for x in [-7,7]:
 for i in range(5):
  for j in range(3):
   B('Solar collector',x+(i-2)*1.12,12+2*j,8.14,1.08,1.94,.12,black,.015)
   for k in range(6):B('PV cell',x+(i-2)*1.12,11.21+2*j+k*.316,8.207,1.04,.304,.015,tv,.001)
for x in [-12.64,12.64]:
 for y in [7.9,17.41]:B('Structural pier',x,y,1.78,.62,.71,3.56,stone)
for x in [-11.2,11.2]:
 for i in range(5):B('Stone reveal',x,-.335,.356+i*.712,1.24,.33,.708,stone)
for i in range(18):
 for x in [-4,4]:B('Privacy louver',x+i*.069,13.86,5.75,.042,.19,3.5,teak)
# Landscape depth
group('07c | Forest')
for k in [-1,1]:
 for j in range(12):
  palm(k*R(20,31),R(-14,25),R(7,15))
 for j in range(38):plant(k*R(18,24),R(-17,24),-.6,R(3,6),False)
 for j in range(32):plant(k*R(2,11),R(-21,-17),-.6,R(.52,.98),False)
for j in range(3):
 m=M('Misty ridge', ['284532','475e53','687875'][j],.94)
 v=[];f=[]
 for i in range(601):
  a=tau*i/600;r=62+28*j
  h=5+4*j+2*sin(a*9+j)+1.1*sin(a*23)+R(-.48,.48)
  for rad,z in [(r-14,-1),(r,h),(r+10,-1)]:v.append((rad*cos(a),rad*sin(a),z))
  if i:
   for k in [0,1]:
    t=3*i+k;f.append((t-3,t-2,t+1,t))
 mesh('Rainforest ridge',v,f,m, smooth=True)
for i in range(100):
 a=R(0,tau);r=R(48,57);plant(cos(a)*r,sin(a)*r,-.6,R(3,8),False)
group('08 | Daylight and lanterns')
def light(n,p,E,size=2,kind='AREA',col=(1,.71,.46)):
 d=D.lights.new(n,kind);d.energy=E;d.color=col
 if kind=='AREA':d.size=size;d.specular_factor=0 if n in ['Veranda','Ceiling wash'] else 1
 return obj(n,d,p)
sun=light('Sun',(0,0,20),6,kind='SUN',col=(1,.715,.44));sun.rotation_euler=V((.82,1,-.46)).to_track_quat('-Z','Y').to_euler();sun.data.angle=.055
s.world=D.worlds.new('Marine sky');s.world.use_nodes=True
nt=s.world.node_tree;bg=next(n for n in nt.nodes if n.type=='BACKGROUND')
tex=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');ramp=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tex.outputs['Normal'],sep.inputs[0]);inv=nt.nodes.new('ShaderNodeMath');inv.operation='MULTIPLY';inv.inputs[1].default_value=-1;nt.links.new(sep.outputs[2],inv.inputs[0]);nt.links.new(inv.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],bg.inputs[0])
e=ramp.color_ramp.elements;e[0].color=(1.5,1.03,.69,1);e[1].position=.34;e[1].color=(.11,.39,.8,1);bg.inputs[1].default_value=.88
for z in [3.46,7.41]:
 for x in [-9,-5,0,5,9]:
  for y in [2.6,6.4,12,16]:
   if x==0 and y==12:continue
   light('Ceiling wash',(x,y,z),142,2.6).visible_glossy=False
   C('Recess',x,y,z+.085,.104,.026,black);C('Lens',x,y,z+.068,.075,.014,lamp)
 for x in [-10,-6,-2,2,6,10]:
  light('Veranda',(x,-1,z),85,1.45).visible_glossy=False
  C('Porch spot',x,-1,z+.06,.08,.02,lamp)
for x in [-12.96,12.96]:
 for y in [-11,-7,-3]:
  C('Bollard',x,y,.31,.09,.64,black);C('Lantern',x,y,.59,.093,.13,lamp);light('Garden',(x,y,.75),28,.44)
group('09 | Photography')
cams=[]
def cam(n,p,t,l):
 d=D.cameras.new(n);d.lens=l;o=obj(n,d,p);o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();cams.append(o)
cam('Exterior_Front',(1,-33,4.25),(0,0,3.48),33)
cam('Exterior_Aerial',(24,-36,27),(0,1,2),34)
cam('Swimming_Pool',(-7.6,-11.81,1.16),(1,-1,2.65),19)
cam('Living_Room',(-2.08,1.58,1.54),(-7.33,5.35,1.28),23)
cam('Kitchen_Dining',(1.56,.58,1.57),(7,4.47,1.31),22)
cam('Master_Bedroom',(-4.37,.75,5.52),(-7.63,4.8,5.27),24)
cam('Exterior_Oblique',(-24,-28,6),(0,2,3),32)
cam('Golden Hour | Dolly',(0,-34,4),(0,1,3),34)
dolly=cams[-1]
s.frame_start=1;s.frame_end=360;s.render.fps=24
for i in range(360):
 t=i/359;u=t*t*(3-2*t);a=-.68+1.36*u
 p=V((36*sin(a),1-36*cos(a),7.7-5.25*sin(pi*u)+1.1*u))
 dolly.location=p;dolly.rotation_euler=(V((0,1,3.24))-p).to_track_quat('-Z','Y').to_euler()
 dolly.data.lens=32+4*sin(pi*u)
 for prop in ['location','rotation_euler']:dolly.keyframe_insert(data_path=prop,frame=i+1)
 dolly.data.keyframe_insert(data_path='lens',frame=i+1)
for frame,value,power in [(1,.88,6),(360,.88,6),(400,.036,0)]:
 sun.data.energy=power;sun.data.keyframe_insert(data_path='energy',frame=frame)
 bg.inputs[1].default_value=value;bg.inputs[1].keyframe_insert(data_path='default_value',frame=frame)
for frame,n in [(1,'Golden hour'),(180,'Pool axis'),(360,'End of dolly'),(400,'Night study')]:s.timeline_markers.new(n,frame=frame)
s.frame_set(180)
s.camera=dolly
s['Guide']='1-360 | Golden Hour dolly, 24 fps. Frame 400 | Night. Still cameras in 09.';s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.use_denoising=True;s.cycles.max_bounces=7;s.cycles.transparent_max_bounces=12
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.render.filepath='//Dolly/'
b.context.preferences.filepaths.save_version=0
txt=D.texts.new('Blender_Build_Script.py');txt.write(Path(__file__).read_text(encoding='utf-8-sig'))
for screen in D.screens:
 for a in screen.areas:
  if a.type=='TEXT_EDITOR':a.spaces.active.text=txt

for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  v=a.spaces.active;v.overlay.show_overlays=False;v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.region_3d.view_location=(0,2,3);v.region_3d.view_distance=37;v.region_3d.view_perspective="CAMERA";v.region_3d.view_camera_zoom=10;v.region_3d.view_rotation=V((-9,32,-8)).to_track_quat('-Z','Y')

b.context.view_layer.update()
print('Villa',len(s.objects),len(D.materials),len(cams))
b.ops.wm.save_as_mainfile(filepath=str(out/'Tropical_Luxury_Villa.blend'))

def shoot(args,out):
 s=b.context.scene
 pref=b.context.preferences.addons['cycles'].preferences
 try:
  pref.compute_device_type='OPTIX';pref.refresh_devices()
  for d in pref.devices:d.use=d.type=='OPTIX'
  if any(d.use for d in pref.devices):s.cycles.device='GPU'
 except TypeError:pass
 small='proof' in args
 s.render.resolution_percentage=25 if small else 100
 s.cycles.samples=4 if small else 36
 s.cycles.adaptive_threshold=.035
 s.render.use_persistent_data=True
 for i,n in enumerate('Exterior_Front Exterior_Aerial Swimming_Pool Living_Room Kitchen_Dining Master_Bedroom'.split()):
  if any(a.isdigit() for a in args) and str(i) not in args:continue
  s.camera=D.objects[n];s.render.filepath=str(out/(n+'.png'))
  b.ops.render.render(write_still=True)
if 'build' not in args:shoot(args,out.parent/'work' if 'proof' in args else out)

