"""Mechanical route envelopes in millimetres, neutral pose only."""
import itertools,json
import numpy as np
import trimesh as tm

# One curve per bundle, not individual conductor colours or pin assignments.
routes = {
 'PAN / motor': (1.7,[(0,-10.35,-104),(0,-20,-104),(-12,-25,-104),(-25,-15,-98),(-28,10,-90),(-28,50,-90),(-28,68,-90),(-28,79,-90),(-47,102,-96),(-68,115,-79),(-68,118,-53),(-47,116,-31),(-28,107,-15),(-27,96,-8),(-27,82,-8),(-27,70,-8),(-27,62,-8)]),
 'TILT / motor': (1.7,[(-84,-10.35,0),(-84,-21,0),(-82,-29,-10),(-76,-24,-24),(-74,-10,-28),(-74,6,-28),(-74,33,-28),(-74,52,-28),(-71,78,-19),(-60,97,0),(-45,106,6),(-32,102,5),(-27,93,4),(-27,82,4),(-27,70,4),(-27,62,4)]),
 'PV / panel': (1.9,[(-29,76,125.7),(-29,76,115),(-31,65,106),(-32,61,91),(-26,70,86),(-22,83,96),(-22,92,96),(-22,125,96),(-22,139,92),(-37,144,80),(-65,141,67),(-85,131,48),(-81,117,26),(-60,113,16),(-39,111,16),(-28,101,16),(-27,90,16),(-27,78,16),(-27,62,16)]),
 'PAN / loom': (1.35,[(-27,50,-8),(-35,44,-8),(-38,30,-7),(-38,9,2),(-38,-17,8),(-36,-34,9),(-25,-42,10),(-9,-49,3),(-8,-55,1),(-8,-58.9,1)]),
 'TILT / loom': (1.35,[(-27,50,4),(-33,45,8),(-35,34,13),(-35,8,14),(-35,-17,15),(-31,-32,16),(-17,-40,16),(5,-49,15),(7,-55,16),(7,-58.9,16)]),
 'PV / input': (1.55,[(-27,50,16),(-26,40,16),(-23,25,16),(-18,16,15),(-12,13,12),(-12,13,9)]),
 'MIC / loom':(1.05,[(-18,-73.6,-17),(-16,-69,-17),(-14,-66,-14),(-9.5,-64,-8),(-8,-60.5,-5)]),
 'AMP / loom':(1.2,[(30,-4,9.8),(30,-10,14),(28,-22,14),(25,-37,11),(14,-46,4),(8,-53,1),(8,-58.9,1)]),
 'SPK / input':(1.1,[(24,11.5,39),(24,11.5,31),(24,11,25),(26,6,22),(33,0,22),(38,-9,23),(38,-20,23),(34,-27,22),(29,-26,20),(29,-20,20)]),
 'SPK / loom':(1.1,[(33,-14,20),(33,-6,18),(33,3,17),(30,7,17),(28,10,15.8)]),
}
colors={'PAN':'cyan','TILT':'amber','PV':'lime','MIC':'pink','AMP':'violet','SPK':'yellow'}

def handles(points):
 p=np.array(points,float)
 v=np.zeros_like(p)
 v[1:-1]=p[2:]-p[:-2]
 v[0]=p[1]-p[0]
 v[-1]=p[-1]-p[-2]
 v/=np.linalg.norm(v,axis=1)[:,None]
 d=np.linalg.norm(np.diff(p,axis=0),axis=1)
 t=v*np.minimum(np.r_[d[0],d],np.r_[d,d[-1]])[:,None]/3
 return np.stack((p-t,p,p+t),axis=1)

def sample(h):
 def segment(a,b):
  u=np.linspace(0,1,max(8,int(np.linalg.norm(a[1]-b[1])*3)),endpoint=False)[:,None]
  return (1-u)**3*a[1]+3*u*(1-u)**2*a[2]+3*u*u*(1-u)*b[0]+u**3*b[1]
 return np.vstack([segment(a,b) for a,b in zip(h,h[1:])]+[h[-1,1]])

def build(root,parts,comp):
 curves={}
 clouds={}
 meshes={}
 for n,m in {**parts,**comp}.items():
  a=m.to_mesh()
  meshes[n]=tm.Trimesh(a.vert_properties[:,:3],a.tri_verts,process=False)
 for name,(r,points) in routes.items():
  h=handles(points)
  pts=sample(h)
  clouds[name]=pts
  length=np.linalg.norm(np.diff(pts,axis=0),axis=1).sum()
  curves[name]=[colors[name.split()[0]],r,h.tolist(),round(length,1)]
  print('Route',name,round(length,1),'mm')
  for n,mesh in meshes.items():
   low,high=mesh.bounds
   near=pts[((pts>=low-r)&(pts<=high+r)).all(axis=1)]
   if not len(near):continue
   distances=mesh.nearest.on_surface(near)[1]
   if min(distances)<r-.01:
    print('CONTACT',n,round(min(distances),2),near[distances.argmin()].round(1))
 for n,k in itertools.combinations(clouds,2):
  from scipy.spatial import cKDTree
  dist,idx=cKDTree(clouds[n]).query(clouds[k])
  if dist.min()<routes[n][0]+routes[k][0]:
   print('CROSS',n,k,dist.min(),clouds[k][dist.argmin()])
 (root/'routes.json').write_text(json.dumps(curves))
