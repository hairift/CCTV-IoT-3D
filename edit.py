"""Run with Blender in background on CCTV.blend to make a free editing copy."""
import bpy as b
from pathlib import Path
from mathutils import Vector,Matrix
p=Path(b.data.filepath).parent
s=b.context.scene
# Check the saved file, including visibility when navigating backwards.
for frame,required,excluded in [
 (1,'PAN / motor','Potongan PAN'),(40,'Potongan PAN','02_Visor'),
 (20,'CAM flex','01_Housing'),(30,'AMP MAX98357','18_SpeakerPod'),
 (70,'PV / panel','01_Housing'),(90,'14_Cap','01_Housing'),
 (110,'02_Visor','PV / panel'),(150,'PV / panel','Potongan PAN'),
 (90,'J PV','01_Housing'),(1,'01_Housing','Potongan TILT')]:
 s.frame_set(frame)
 assert b.data.objects[required].visible_get(),(frame,required)
 assert not b.data.objects[excluded].visible_get(),(frame,excluded)
 print(frame,'visible',sum(o.visible_get() for o in s.objects))
 if frame==110:assert b.data.objects['02_Visor'].location.z>130
assert len([o for o in s.objects if o.type=='CURVE' and o.visible_get()])==10
for o in list(s.objects):
 o.animation_data_clear()
 if o.name.startswith('Potongan '):
  b.data.objects.remove(o,do_unlink=True)
 elif o.type=='MESH' and o.visible_get():
  ctr=sum((Vector(v) for v in o.bound_box),Vector())/8
  o.data.transform(Matrix.Translation(-ctr));o.location+=ctr
for a in list(b.data.actions):
 if a.users==0:b.data.actions.remove(a)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  ov=area.spaces.active.overlay
  ov.show_overlays=True;ov.show_floor=False;ov.show_axis_x=False;ov.show_axis_y=False
  ov.show_extras=False;ov.show_relationship_lines=False
s.timeline_markers.clear()
note=b.data.texts['MULAI DI SINI']
note.clear()
note.write("""Versi edit bebas, tanpa keyframe. Pilih komponen lalu tekan G untuk memindahkan, R untuk memutar, H untuk menyembunyikan, Alt H untuk mengembalikan visibilitas. Gunakan CCTV.blend untuk posisi awal dan tampilan bertahap. Ujung kurva ikut kontrol grup, bukan perubahan posisi komponen satu per satu.""")
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(p/'CCTV-Edit.blend'))
