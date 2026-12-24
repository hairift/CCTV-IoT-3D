import bpy as b,json,math,sys
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001;s.unit_settings.length_unit='MILLIMETERS'
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=True;s.cycles.max_bounces=4
s.render.resolution_x=1400;s.render.resolution_y=1400;s.render.resolution_percentage=50 if 'test' in sys.argv else 100
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.48,.56,.7,1)
def col(n):
 c=b.data.collections.new(n);s.collection.children.link(c);return c
studio=col('Studio');printable=col('STL | millimeters');mock=col('Hardware | reference only')
mats={}
for n,h in dict(snow='E9EDEB',slate='344353',ink='151C25',ir='452632',glass='164774',milk='FEFDF5',metal='A4ACB3',nickel='677782',red='FF240C',pcb='126052',cell='BF5837',gold='DB792B',pv='12325B',bg='A8B7C5').items():
 m=b.data.materials.new(n);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 m.diffuse_color=bs.inputs['Base Color'].default_value=tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 bs.inputs['Roughness'].default_value=.13 if n in ['glass','ir','pv'] else .34
 bs.inputs['Metallic'].default_value=.82 if n in ['metal','nickel','gold'] else .32 if n in ['glass','ir','pv'] else 0
 if n=='red':bs.inputs['Emission Color'].default_value=(1,.008,.002,1);bs.inputs['Emission Strength'].default_value=3
 mats[n]=m
axes={}
for n,pt,parent in [('Fork',(0,0,-67),None),('Head',(0,0,0),'Fork'),('Solar',(0,42,96),None)]:
 o=b.data.objects.new(n,None);studio.objects.link(o);o.location=pt;axes[n]=o
 if parent:o.parent=axes[parent];o.location-=axes[parent].location
 o.empty_display_size=5
obs={}
for n,c,g,ref,v,f in json.loads((p/'scene.json').read_text()):
 mesh=b.data.meshes.new(n);mesh.from_pydata(v,[],f);mesh.update()
 o=b.data.objects.new(n,mesh);(mock if ref else printable).objects.link(o);obs[n]=o
 mesh.materials.append(mats[c]);o.color=mats[c].diffuse_color
 if g in ['Fork','Head','Solar'] and n!='09_SolarArm':
  o.parent=axes[g];o.location= (0,0,67) if g=='Fork' else (0,0,0) if g=='Head' else (0,-42,-96)
 if c in ['glass','milk','ir']:
  for face in mesh.polygons:face.use_smooth=True
def aim(o,pt):o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
def light(pt,power,size):
 d=b.data.lights.new('Softbox','AREA');d.energy=power;d.shape='DISK';d.size=size
 o=b.data.objects.new('Softbox',d);studio.objects.link(o);o.location=pt;aim(o,(0,0,0))
light((200,-300,410),3400000,320);light((-270,-160,150),1700000,230);light((90,300,260),2900000,200)
d=b.data.cameras.new('Product');cam=b.data.objects.new('Product',d);studio.objects.link(cam);s.camera=cam
d.type='ORTHO';d.clip_end=5000
def view(pos,target,width):
 cam.location=pos;aim(cam,target);d.ortho_scale=width
view((430,-550,206),(0,31,0),390)
b.ops.mesh.primitive_plane_add(size=5000,location=(0,0,-147))
floor=b.context.object;floor.data.materials.append(mats['bg']);studio.objects.link(floor);s.collection.objects.unlink(floor)
axes['Head'].rotation_euler.x=math.radians(8)
axes['Fork'].rotation_euler.z=math.radians(10)
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.clip_end=5000;a.spaces.active.region_3d.view_distance=520;a.spaces.active.region_3d.view_rotation=cam.rotation_euler.to_quaternion();a.spaces.active.region_3d.view_perspective='ORTHO';a.spaces.active.shading.color_type='MATERIAL';a.spaces.active.overlay.show_overlays=False
floor.hide_set(True)
b.context.preferences.filepaths.save_version=0
def render(n):
 s.render.filepath=str(p/(n+'.png'));b.ops.render.render(write_still=True)
s.render.filepath='//Rakitan.png'
b.ops.wm.save_as_mainfile(filepath=str(p/'CCTV.blend'))
render('Rakitan')
if 'test' not in sys.argv:
 for o in axes.values():o.rotation_euler=(0,0,0)
 for n,o in obs.items():
  if o.parent!=axes['Head'] or n=='02_Visor' or n.startswith('Roof bolt'):o.hide_render=True
 view((245,-400,380),(0,-5,-3),232)
 render('Interior')
