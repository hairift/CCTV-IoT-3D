import bpy as b,json,math,sys
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001;s.unit_settings.length_unit='MILLIMETERS'
s.render.engine='CYCLES';s.cycles.samples=4;s.cycles.use_denoising=True;s.cycles.max_bounces=4
s.render.resolution_x=1080;s.render.resolution_y=1080;s.render.resolution_percentage=50 if 'test' in sys.argv else 100
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.48,.56,.7,1)
def col(n):
 c=b.data.collections.new(n);s.collection.children.link(c);return c
studio=col('Studio');printable=col('STL | millimeters');mock=col('Hardware | reference only')
mats={}
for n,h in dict(violet='9352EF',pink='F54287',yellow='FFCD20',cyan='00B9FF',amber='FF7315',lime='85E431',snow='E9EDEB',slate='344353',ink='151C25',ir='452632',glass='164774',milk='FEFDF5',metal='A4ACB3',nickel='677782',red='FF240C',pcb='126052',cell='BF5837',gold='DB792B',pv='12325B',bg='A8B7C5').items():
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


for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.clip_end=5000;a.spaces.active.region_3d.view_distance=520;a.spaces.active.region_3d.view_rotation=cam.rotation_euler.to_quaternion();a.spaces.active.region_3d.view_perspective='ORTHO';a.spaces.active.shading.color_type='MATERIAL';a.spaces.active.overlay.show_overlays=False
floor.hide_set(True)
b.context.preferences.filepaths.save_version=0
def render(n):
 s.render.filepath=str(p/(n+'.png'));b.ops.render.render(write_still=True)
# Editable Bezier bundles. Each hook attaches a section to its mechanical group.
b.context.view_layer.update()
wirecols={k:col(k) for k in ('K1 | PAN - biru','K2 | TILT - jingga','K3 | PV - hijau','K4 | MIC - merah muda','K5 | AMP - ungu','K6 | SPK - kuning')}
wires={}
tails={}
for n,(c,r,h,length) in json.loads((p/'routes.json').read_text()).items():
 key=n.split()[0]
 collection=next(v for k,v in wirecols.items() if key in k)
 curve=b.data.curves.new(n,'CURVE')
 curve.dimensions='3D';curve.resolution_u=16;curve.bevel_depth=r;curve.bevel_resolution=4;curve.use_fill_caps=True
 spline=curve.splines.new('BEZIER');spline.bezier_points.add(len(h)-1)
 for pt,(left,center,right) in zip(spline.bezier_points,h):
  pt.handle_left_type='FREE';pt.handle_right_type='FREE'
  pt.co=center;pt.handle_left=left;pt.handle_right=right
 o=b.data.objects.new(n,curve);collection.objects.link(o);wires[n]=o
 curve.materials.append(mats[c]);o.color=mats[c].diffuse_color
 o['Panjang netral mm']=length
 def hook(target,start,end):
  a=axes[target]
  mod=o.modifiers.new('Ikut '+target,'HOOK');mod.object=a
  mod.matrix_inverse=a.matrix_world.inverted() @ o.matrix_world
  mod.vertex_indices_set(list(range(start*3,end*3)))
 if 'loom' in n or 'input' in n:hook('Head',0,len(h))
 else:
  if key=='PV':hook('Solar',0,2)
  if key=='TILT':hook('Fork',0,9)
  hook('Head',{'TILT':9,'PV':14,'PAN':12}[key],len(h))
 if n.endswith(('motor','panel')):
  stub=b.data.curves.new('Potongan '+key,'CURVE')
  stub.dimensions='3D';stub.bevel_depth=r;stub.bevel_resolution=4;stub.use_fill_caps=True
  line=stub.splines.new('POLY');line.points.add(1)
  z=h[-1][1][2]
  line.points[0].co=(-27,62,z,1);line.points[1].co=(-27,87,z,1)
  obj=b.data.objects.new(stub.name,stub);collection.objects.link(obj)
  stub.materials.append(mats[c]);tails[obj.name]=obj
# Staged views. The hardware and printable meshes remain independent.
s.frame_start=1;s.frame_end=150
poses={1:'RAKITAN',20:'S3 + LENSA',30:'AUDIO',40:'BUKA ATAP',70:'JALUR KABEL',90:'PORT BELAKANG',110:'BONGKAR',150:'UTUH'}
for fr,title in poses.items():s.timeline_markers.new(title,frame=fr)
inside={n for n,o in obs.items() if o.parent==axes['Head'] and n!='02_Visor' and not n.startswith('Roof bolt')}
camera_parts=('S3 ','CAM ','15_','16_','Barrel 0','Glass 0','Trim 0','Pupil 0')
audio_parts=('17_','MIC ','AMP ','SPK ')
def explode(n):
 if n.startswith(('18_','SPK 70','SPK rim','SPK cone','SPK cap','SPK Terminal')):return (0,0,136)
 if n.startswith(('AMP ','SPK Plug')):return (0,0,77)
 if n.startswith(('17_','MIC ','15_')):return (0,-36,0)
 if n.startswith(('CAM ','S3 ','16_')):return (0,0,53)
 if n=='02_Visor' or n.startswith('Roof bolt'):return (0,0,136)
 if n in ['04_PowerDeck','DFR0559','USB']:return (0,0,77)
 if n.startswith('Cell'):return (0,0,42)
 if n.startswith(('11_','12_','13_','14_')):return (0,42,(int(n[:2])-11)*15)
 if n.startswith(('Sleeve','J ')):return (0,19,0)
 if n=='Fan 3010' or n=='Switch':return (0,44,0)
 if n=='03_Fascia':return (0,-52,0)
 if n.startswith(('Barrel','Pupil','Glass','IR PCB','Trim','Status')):return (0,-61,0)
 return (0,0,0)
for n,o in {**obs,**wires,**tails}.items():
 start=o.location.copy()
 for fr in poses:
  shown=n not in tails
  if fr==20:shown=n.startswith(camera_parts+('IR PCB','Barrel','Pupil','Trim','Glass','MIC ','17_'))
  if fr==30:shown=n.startswith(audio_parts+('S3 ','CAM ','04_','DFR0559','USB'))
  if fr==40:shown=(n in tails or n in inside or ('loom' in n or 'input' in n)) and not n.startswith(('18_','SPK 70','SPK rim','SPK cone','SPK cap','SPK Terminal','SPK / input'))
  if fr==70:shown=n in wires or n.startswith(('J ','Sleeve','Pan servo','Tilt servo','Panel','S3 ','CAM ','AMP ','MIC ','SPK ','DFR0559','10_','11_','12_','13_','14_'))
  if fr==90:shown=n in tails or n.startswith(('J ','Sleeve','11_','12_','13_','14_','Tie inner'))
  if fr==110:shown=o.parent==axes['Head']
  o.hide_viewport=o.hide_render=not shown
  for prop in ('hide_viewport','hide_render'):o.keyframe_insert(data_path=prop,frame=fr)
 if n in obs and any(explode(n)):
  for fr in (1,70,90,110,150):
   o.location=start+(Vector(explode(n)) if fr==110 else Vector((0,0,0)))
   o.keyframe_insert(data_path='location',frame=fr)
  o.location=start
# All staged views are discrete inspection presets, not physical motion.
for action in b.data.actions:
 for layer in action.layers:
  for strip in layer.strips:
   for bag in strip.channelbags:
    for fc in bag.fcurves:
     for k in fc.keyframe_points:k.interpolation='CONSTANT'
s.frame_set(1)
readme=b.data.texts.new('MULAI DI SINI')
readme.write("""1 = rakitan | 20 = kamera S3 | 30 = audio | 40 = isi casing | 70 = kabel | 90 = port | 110 = bongkar | 150 = utuh.
Ganti nomor frame di Timeline. Home di viewport untuk membingkai objek.
K4 mic, K5 amplifier, K6 speaker. K1 biru pan, K2 jingga tilt, K3 hijau panel. Matikan ikon mata koleksi untuk memisahkan jalur.
Klik objek lalu H untuk menyembunyikan, Alt H untuk kembali. Tab pada kabel untuk menyunting kurva.
Kontrol Fork Z, Head X, Solar X menggerakkan ujung kabel. Bentuk lentur hanya ilustrasi.
Untuk menyunting posisi komponen secara bebas gunakan Object > Animation > Clear Animation Data pada salinan.
""")
view((-350,575,190),(-5,38,0),392)
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
  sp.region_3d.view_location=Vector((-5,38,0));sp.region_3d.view_distance=480
  sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.curvature_ridge_factor=1
s.render.filepath='//Kabel.png'
b.ops.wm.save_as_mainfile(filepath=str(p/'CCTV.blend'))
if 'saveonly' in sys.argv:sys.exit(0)
for name,fr,pos,ctr,width in [
 ('Kamera',20,(140,-310,77),(0,-64,0),94),
 ('Audio',30,(200,-300,206),(0,-21,16),154),
 ('Kabel',1,(-350,575,190),(-5,38,0),392),
 ('Interior',40,(142,-196,525),(0,0,0),218),
 ('Bongkar',110,(-435,335,230),(0,-7,70),380),
 ('Rakitan',1,(430,-550,206),(0,31,0),390),
 ('Jalur',70,(-350,575,190),(-5,38,0),392),
 ('Port',90,(-120,135,55),(-27,68,4),72)]:
 if name=='Port' and 'refresh' in sys.argv:continue
 if 'quick' in sys.argv and name not in ['Kamera','Audio','Rakitan','Interior']:continue
 if 'portonly' in sys.argv and name!='Port':continue
 if 'test' in sys.argv and name not in ['Kamera','Audio','Rakitan','Interior']:continue
 s.frame_set(fr);view(pos,ctr,width);render(name)
