from manifold3d import Manifold as M, CrossSection as CS
import numpy as np,trimesh as tm,json, itertools, math
from pathlib import Path
root=Path(__file__).resolve().parent
out=root/'STL';out.mkdir(exist_ok=True)
data=[];parts={}; comp={}
def B(x,y,z,w,d,h):return M.cube((w,d,h),True).translate((x,y,z))
def C(x,y,z,r,h,a='z',n=64):return M.cylinder(h,r,quality=n,center=True).rotate(dict(x=(0,90,0),y=(90,0,0),z=(0,0,0))[a]).translate((x,y,z))
def poly(points,length,y=0):return CS(points and [points]).extrude(length).rotate((90,0,0)).translate((0,y+length/2,0))
def hull(*p):return M.batch_hull(p)
def U(*p):return M.batch_boolean(p,__import__('manifold3d').OpType.Add)
def R(x,y,z,w,d,h,r):
 return hull(*[C(x+i*(w/2-r),y+j*(d/2-r),z,r,h,n=32) for i,j in signs])
signs=list(itertools.product([-1,1],repeat=2))
def put(name,m,col='snow',group='Head',rot=(0,0,0),ref=False):
 m=m.simplify(0.0001)
 a=m.to_mesh(); t=tm.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
 data.append([name,col,group,ref,t.vertices.tolist(),t.faces.tolist()])
 if ref:comp[name]=m;return
 parts[name]=m
 t.apply_transform(tm.transformations.euler_matrix(*np.radians(rot)))
 t.apply_translation(-t.bounds[0]);f=out/(name+'.stl');t.export(f)
 q=tm.load_mesh(f)
 print(name,q.extents.round(2),q.is_volume,q.body_count,round(q.volume/1000,2),flush=True)
 assert q.is_volume and q.body_count==1 and q.area_faces.min()>0 and np.allclose(q.extents,t.extents,atol=.001)
def viz(n,m,c='ink',g='Head'):put(n,m,c,g,ref=True)
IR=20.8; LENS=13; PIR=13; SWITCH=12.5
def profile(x,b,t,k):return [(-x+k,b),(x-k,b),(x,b+k),(x,t),(-x,t),(-x,b+k)]
case=poly(profile(47,-32,28,12),160)-poly(profile(44,-29,31,10),154)
roof=poly([(-50,28),(50,28),(50,30),(44,34),(-44,34),(-50,30)],177,-6.5)
for i,j in signs:
 x,y=i*40.5,j*67
 case+=B(i*41,y,2,7,9,52)+C(x,y,2,4.5,52)
 case-=C(x,y,21,1.32,18)
 roof-=C(x,y,32,1.8,12)+C(x,y,34,3.2,5)
 viz('Roof bolt '+str((i,j)),C(x,y,32.5,2.85,2)-C(x,y,33.7,1.32,2,n=6),'metal')
# optics
mask=hull(C(-27,-81,8,14,2,'y'),C(27,-81,8,14,2,'y'))
for x in [-27,0,27]:
 r=(IR if x else LENS)/2
 hole=C(x,-80,8,r,14,'y')
 case-=hole;mask-=hole
 viz('Barrel '+str(x),C(x,-80,8,r-.45,7 if x else 6,'y'))
 viz('Trim '+str(x),C(x,-83.6,8,r-1,1,'y'),'nickel')
 viz('Glass '+str(x),C(x,-84,8,r-2,1,'y')+M.sphere(r-2,48).scale((1,.29,1)).translate((x,-84,8)),'ir' if x else 'glass')
 viz('Pupil '+str(x),C(x,-84.6,8,r*.58,1.2,'y')+M.sphere(r*.58,48).scale((1,.31,1)).translate((x,-85.1,8)),'glass' if x else 'ink')
 if x:viz('IR PCB '+str(x),B(x,-74,8,21,2,24),'pcb')
# Separate optical seat, FPC and removable S3 carrier. Nominal board only.
BOARD_W,BOARD_H=27,40
sensor= B(0,-74.7,8,14,1.6,14)
viz('CAM sensor',sensor,'pcb')
viz('CAM base',B(0,-76.25,8,11,1.5,11),'ink')
# Open bottom for flex tail, 14.6 mm pocket around sensor
seat=B(0,-74.4,9,20,5.2,18)-B(0,-74,8,14.6,9,14.6)-B(0,-74,0,14.6,9,6)
put('15_LensSeat',seat,'slate',rot=(90,0,0))
# S-shaped flex reference with two rounded transitions
tape=[(-74.6,1)]
for a in np.linspace(math.pi,1.5*math.pi,16):tape.append((-72.1+2.5*math.cos(a),-2.8+2.5*math.sin(a)))
for a in np.linspace(math.pi/2,0,16):tape.append((-65.9+2.5*math.cos(a),-7.8+2.5*math.sin(a)))
tape.append((-63.4,-8.5))
strips=[C(0,y,z,.12,10,'x',12) for y,z in tape]
viz('CAM flex',U(*[hull(a,b) for a,b in zip(strips,strips[1:])]),'gold')
viz('CAM FPC',B(0,-62,-10,15,3,3),'milk')
viz('S3 CAM PCB',B(0,-59.7,1,BOARD_W,1.6,BOARD_H),'pcb')
viz('S3 Shield',B(0,-61.6,10,17,2.2,14),'metal')
viz('S3 USB',B(0,-62,-17,9,3,6),'nickel')
for i in (-1,1):
 viz('S3 headers '+str(i),U(*[C(11.4*i,-60.6,-15+2.54*j,.76,.2,'y',18) for j in range(14)]),'gold')
 case+=B(i*41.2,-49,-9,6,19,16)-C(i*41,-49,-9,7,10,'x')
# Side tongue guides hold sled 16 below the roof. Slide in from above.
tray=B(0,-55,1,64,3,46)
for z in (-15,1,17):
 tray-=B(0,-55,z,54,7,10)
for i in (-1,1):
 for x in (15.9,23):
  for z in (-7,9):tray-=B(i*x,-55,z,2.6,7,3.6)
 case+=B(i*29.5,-55,-18,8,9,24)-B(i*29.5,-55,-11,12,3.7,22)
 viz('S3 Pad '+str(i),B(0,-57.7,1+i*8,21,2.4,5),'ink')
put('16_S3Tray',tray,'slate',rot=(90,0,0))
# Microphone cartridge behind front acoustic port, below left IR.
mx,mz=-23,-17
case-=C(mx,-79,mz,2.15,12,'y')
mic=C(mx,-74,mz,9.6,6,'y')-C(mx,-73,mz,7.6,6.4,'y')-C(mx,-77,mz,2.15,7,'y')
mic-=B(mx+9,-72,mz,8,5.8,6)
put('17_INMP441',mic,'slate',rot=(90,0,0))
viz('MIC INMP441',C(mx,-74.7,mz,7,2.2,'y')-C(mx,-74.7,mz,.8,4,'y'),'pcb')
viz('MIC MEMS',B(mx,-72.95,mz,4.7,1.3,3.7),'metal')
for i in (-1,1):
 case-=C(46*i,-49,-9,PIR/2,10,'x')
 viz('PIR dome '+str(i),M.sphere(6,48).translate((46*i,-49,-9)),'milk')
 viz('PIR board '+str(i),B(i*37,-49,-9,2,23,18),'pcb')
 if i<0:continue
 for k in range(4):
  x=i*(12+k*5)
  case-=hull(C(x,-79,-22,1.25,10,'y'),C(x+4*i,-79,-15,1.25,10,'y'))
case-=C(0,-79,-18,2.65,12,'y')
viz('Status',M.sphere(2.5,32).translate((0,-80,-18)),'red')
# rear
for i,j in signs:case-=C(i*12,79,j*12,1.7,10,'y')
for z in range(-10,11,5):
 dx=math.sqrt(144-z*z)
 case-=hull(C(-dx,79,z,1.6,10,'y'),C(dx,79,z,1.6,10,'y'))
case-=C(27,79,1,SWITCH/2,12,'y')+B(-27,79,8,16,12,48)
# Removable split feedthrough, held by the roof. Insert bottom to top.
def port(z0,z1):
 z=(z0+z1)/2
 m=B(-27,78.5,z,15.4,7.6,z1-z0)
 for y in (75.7,81.3):
  m+=B(-27,y,z,20,2,z1-z0)
 for h in (-8,4,16):m-=C(-27,78.5,h,3.2,12,'y')
 return m
for i,(a,b) in enumerate([(-16,-8),(-8,4),(4,16),(16,27.6)]):
 put(['11_Base','12_Pan','13_Tilt','14_Cap'][i],port(a,b),'slate' if i%2==0 else 'ink',rot=(90,0,0))
for label,h,color in [('PAN',-8,'cyan'),('TILT',4,'amber'),('PV',16,'lime')]:
 viz('J '+label,B(-27,56,h,9,12,6),color)
 viz('Sleeve '+label,C(-27,78.5,h,3,10,'y')-C(-27,78.5,h,2.25,12,'y'),'ink')
# Open saddle. Thread a removable tie vertically behind the cable.
def saddle(x,y,z):
 return B(x-3,y,z,7,10,12)-B(x-3,y,z,2.2,5,16)

viz('Fan 3010',B(0,72,0,30,10,30),'ink')
viz('Switch',C(27,79,1,6,10,'y'),'metal')
# Tie slots on the inner wall behind each connector.
for z in (-8,4,16):
 case+=B(-33.8,67,z,7.4,9,10)-B(-33.4,67,z,2.2,5,14)
# Removable 3.5 mm ties, for visual assembly only.
def tie(name,x,y,z,cx,group,height=6):
 if name.startswith('inner'):
  strap=B(-29.05,y,z,9.5,3.5,11.8)-B(-29.05,y,z,7.9,6,10.2)
  viz('Tie '+name,strap,'ink',group)
  return
 def rounded(extra):
  return hull(*[C(xx,y,z+sg*height,1.2+extra,3.5 if extra else 6,'y',24)
                for xx in ((x+1.6,cx+.75) if cx>x else (x-1.6,cx+1.25)) for sg in (-1,1)])
 viz('Tie '+name,rounded(.8)-rounded(0),'ink',group)
for z in (-8,4,16):tie('inner '+str(z),-33.4,67,z,-27,'Head',5)
for y in (6,33):tie('tilt '+str(y),-68,y,-28,-78,'Fork')
tie('pan',-22,68,-90,-32,'Wall')
for y in (92,125):tie('PV '+str(y),-16,y,96,-26,'Wall')
# pivot
def horn(a,p):
 return U(C(*p,4.6,22,a),*[C(*np.add(p,(i*10,j*10,0) if a=='z' else (0,i*10,j*10)),1.7,22,a) for i,j in [(0,1),(0,-1),(1,0),(-1,0)]])
case-=horn('x',(-47,0,0))
case-=C(47,0,0,2.2,12,'x')
# service vents
for i in range(5):
 y=34+5*i
 case-=hull(C(0,y,-10,1.25,108,'x'),C(0,y+6,9,1.25,108,'x'))
# battery tie bridge channels raised above solid floor, platform for power
for y in [-17,28]:
 case+=B(0,y,-26,50,13,7)-B(0,y,-26,54,5,2.6)
for i,j in signs:
 x,y=i*28,j*30+5
 case+=C(x,y,-13,4.5,32)
 case-=C(x,y,0,1.32,19)
deck=R(0,5,4.5,65,79,3,6)
for i,j in signs:
 deck-=C(i*28,j*30+5,5,1.75,10)
 deck-=B(i*19,j*18+5,5,3,6,8)
for i in (-1,1):
 viz('Cell '+str(i),C(i*10,5,-12.5,9.3,66,'y'),'cell')
viz('DFR0559',B(0,5,8,33,63,2),'pcb')
viz('USB',B(0,29,15,14,16,12),'metal')
viz('Latch',B(0,-50,-26,38,16,2),'pcb')
# Audio pod opens downward. Roof closes the pocket.
pod=R(0,0,51.2,86,30,34.4,5)-R(0,0,48,71,22,34,1)
for i,j in signs:
 roof-=C(i*39,j*7,31,1.75,10)
 pod-=C(i*39,j*7,40,1.32,16)
for k in range(-7,8):
 h=6+4*math.cos(k*.55)**2
 pod-=hull(C(k*4.3,-13,50-h,1.18,9,'y'),C(k*4.3,-13,50+h,1.18,9,'y'))
# Terminal bay and removable roof lead.
pod-=B(24,10,42,15,6,20)
roof-=R(24,10,31,12,6,10,2)
put('18_SpeakerPod',pod,'snow',rot=(180,0,0))
viz('SPK 70x30x20',B(0,0,49.5,70,20,30),'ink')
# Indicative acoustic face inside the nominal box.
def oval(r,y,d):
 return hull(*[C(x,y,49.5,r,d,'y') for x in (-16,16)])
viz('SPK rim',oval(11.5,-10.25,.5)-oval(9.5,-10.25,1),'nickel')
viz('SPK cone',oval(9.5,-10.14,.28),'slate')
viz('SPK cap',oval(5,-10.4,.24),'ink')
viz('SPK Terminal',B(24,11.2,41,8,2.4,4),'metal')
# MAX98357A on right extension. Cable and tie keep clear of battery bosses.
deck+=R(29,4,4.5,24,29,3,3)
for yy in (-7,15):deck-=B(30,yy,4.5,5,2.4,8)
viz('AMP MAX98357',B(30,4,9,18,19,1.6),'violet')
viz('AMP isolator',B(30,4,7.1,15,16,2.2),'ink')
viz('AMP IC',B(29,2,10.5,5,5,1.4),'ink')
viz('AMP Out',B(28,10,12.8,9,6,6),'pcb')
viz('SPK Plug',B(31,-17,20,8,6,5),'milk')
put('01_Housing',case)
put('02_Visor',roof)
put('03_Fascia',mask,'ink',rot=(90,0,0))
put('04_PowerDeck',deck)

# servo plate, local flange plane z=0, shaft projects +Z
def servo_cut():
 return U(B(0,10,0,21.6,42,22),*[C(i*5,10+j*24.75,2,2,22) for i,j in signs])
def servo():
 return U(B(0,10,-13,20.3,40.7,34),B(0,10,1.2,20.3,55,2.4),C(0,0,5,6,5),C(0,0,9.5,3,5))
def disc():return C(0,0,10.5,12.5,3)-horn('z',(0,0,11))
def tilt(m):return m.rotate((0,90,0)).translate((-59,0,0))
def pan(m):return m.translate((0,0,-79))
viz('Tilt servo',tilt(servo()),'ink','Fork')
viz('Tilt horn',tilt(disc()),'nickel')
viz('Pan servo',pan(servo()),'ink','Wall')
viz('Pan horn',pan(disc()),'nickel','Fork')
# detachable left post seats on foot
post=B(-62,10,-21,6,65,80)+B(-69,10,-57,20,65,8)
post-=tilt(servo_cut())
fork=R(-10,10,-64,138,65,6,6)-horn('z',(0,0,-64))
for y in [-13,10,33]:
 h=C(-72,y,-60,2.2,24)
 post-=h;fork-=h
# right upright with sloped silhouette
def side(points,x,w):return poly(points,w).rotate((0,0,90)).translate((x,0,0))
fork+=side([(-22,-63),(41,-63),(14,4),(-14,4)],55,6)+C(55,0,0,14.56,6,'x')
fork-=C(55,0,0,2.25,14,'x')
fork-=side([(-14,-54),(28,-54),(9,-17),(-11,-17)],55,12)
put('05_Yoke',fork,'slate','Fork')
for y in (6,33):post+=saddle(-65,y,-28)
put('06_Tilt',post,'slate','Fork',(0,90,0))
put('07_Bushing',C(49.5,0,0,7,4.6,'x')-C(49.5,0,0,2.35,8,'x'),'gold','Fork',(0,90,0))
viz('Pivot',C(59.7,0,0,4,3.4,'x')-C(61,0,0,1.8,2,'x',6),'metal','Fork')
# wall arm
arm=R(0,10,-83,44,66,8,6)-pan(servo_cut())
arm+=B(0,96,-83,38,112,8)+B(0,96,-112,38,112,6)
for i in (-1,1):
 web=B(i*16,96,-97,6,112,32)
 for j in range(4):
  u=45+26*j
  web-=side([(u,-109),(u+20,-109),(u+10,-88)] if j%2==0 else [(u+10,-109),(u+20,-88),(u,-88)],16*i,10)
 arm+=web
wall=R(0,-98,0,82,86,8,9).rotate((90,0,0)).translate((0,155,0))
for i,j in signs:wall-=C(i*31,155,-98+j*32,2.8,14,'y')
arm+=saddle(-19,68,-90)
put('08_WallArm',arm+wall,'slate','Wall',(-90,0,0))
# independent solar bracket. hinge along X
br=R(0,95,0,72,68,7,8).rotate((90,0,0)).translate((0,155.5,0))
for i,j in signs:br-=C(i*26,155,95+j*24,2.8,14,'y')
br+=B(0,105,96,26,96,12)+side([(60,93),(153,65),(153,94)],0,8)
for i in [-1,1]:
 br+=B(i*10,52,96,6,20,12)+C(i*10,42,96,10,6,'x')
br-=B(0,45,96,14,31,26)+C(0,42,96,2.8,40,'x')
for y in (92,125):br+=saddle(-13,y,96)
put('09_SolarArm',br,'slate','Solar',(-90,0,0))
def hinge(m):return m.rotate((12,0,0)).translate((0,42,96))
plate=R(0,0,20,106,166,4,6)+B(0,0,10,13,16,20)+C(0,0,0,10,13,'x')
plate-=C(0,0,0,2.8,20,'x')
for i,j in signs:
 plate-=hull(C(i*42,j*70,20,2,12),C(i*46,j*74,20,2,12))
 plate-=R(i*29,j*39,20,30,48,10,7)
put('10_SolarTray',hinge(plate),'slate','Solar',(168,0,0))
viz('Panel',hinge(R(0,0,23.5,100,160,3,4)),'ink','Solar')
for i in range(5):
 for j in range(8):
  viz('PV %d.%d'%(i,j),hinge(R((i-2)*18.7,(j-3.5)*19,25.15,18,18.3,.3,1.2)),'pv','Solar')
for i in range(-2,3):
 viz('Bus '+str(i),hinge(B(i*18.7,0,25.34,.38,151,.08)),'nickel','Solar')
for i,j in signs:viz('Panel screw '+str((i,j)),hinge(C(i*44,j*72,26,3,2)),'metal','Solar')
(root/'scene.json').write_text(json.dumps(data))
def overlap(a,b):
 v=(a^b).volume()
 return v>.001
for (n,m),(k,p) in itertools.combinations({**parts,**comp}.items(),2):
 if (n in parts or k in parts) and overlap(m,p):print('CHECK',n,k,(m^p).volume())

test=root/'Uji';test.mkdir(exist_ok=True)
def coupon(n,m):
 a=m.to_mesh();t=tm.Trimesh(a.vert_properties[:,:3],a.tri_verts);t.apply_translation(-t.bounds[0]);f=test/(n+'.stl');t.export(f)
 q=tm.load_mesh(f);assert q.is_volume and q.body_count==1
coupon('A_Front',(case^B(0,-73,1,88,14,49)).rotate((-90,0,0)))
coupon('B_Servo',B(0,10,0,32,62,3)-servo_cut())
coupon('C_Side',B(0,0,0,40,24,3)-C(-10,0,0,PIR/2,6)-C(10,0,0,SWITCH/2,6))
coupon('D_Port',(B(-27,78.5,4,31,3,48)-B(-27,79,8,16,12,48)).rotate((90,0,0)))
coupon('E_S3Rails',(case^B(0,-55,-16,68,11,32)).rotate((0,0,0)))
coupon('F_Speaker', (pod^B(0,0,38,90,35,8)))
from harness import build
build(root,parts,comp)

# motion sampling in assembly frame
groups={n:g for n,c,g,*_ in data}
allm={**parts,**comp}
def group(g):return M.compose([m for n,m in allm.items() if groups[n]==g])
# use pairwise bounding boxes before mesh intersection
def collide(a,b):
 A=a.bounding_box();B=b.bounding_box()
 return all(A[i]<B[i+3]-.0001 and B[i]<A[i+3]-.0001 for i in range(3)) and overlap(a,b)
head={n:m for n,m in allm.items() if groups[n]=='Head'}
base={n:m for n,m in allm.items() if groups[n]=='Fork'}
fixed={n:m for n,m in allm.items() if groups[n] in ['Wall','Solar']}
for angle in [-15,0,8,15,20]:
 moving={n:m.rotate((angle,0,0)) for n,m in head.items()}
 for n,m in moving.items():
  for k,d in base.items():
   if collide(m,d):print('TILT',angle,n,k)
 for az in [-60,-30,0,10,30,60]:
  for n,m in {**moving,**base}.items():
   r=m.rotate((0,0,az))
   for k,d in fixed.items():
    if collide(r,d):print('MOTION',angle,az,n,k)
print('Motion sampling finished')
