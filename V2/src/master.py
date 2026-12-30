"""Prepare the editable master from the animation scene, without rebaking poses."""
import bpy as b
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=b.context.scene
s.render.use_sequencer=False
editor=s.sequence_editor_create()
strip=editor.strips.new_sound('Về kịp đón Tết • 48 kHz',str(root/'audio/mix.wav'),1,1)
strip.sound.filepath='//../audio/mix.wav'
s.sync_mode='AUDIO_SYNC'
s.world=b.data.worlds.new('Blue evening')
s.world.color=(.15,.19,.34)
s.cycles.samples=32
s.cycles.use_denoising=True
lights=b.data.collections.new('Cycles • window and practical lights')
s.collection.children.link(lights)
def area(name,xyz,target,power,size,rgb):
 d=b.data.lights.new(name,'AREA');d.energy=power;d.size=size;d.color=rgb
 o=b.data.objects.new(name,d);lights.objects.link(o)
 o.location=xyz;o.rotation_euler=(Vector(target)-Vector(xyz)).to_track_quat('-Z','Y').to_euler()
area('Softbox',(2.85,-2.33,4.7),(0,0,1.65),370,4,(1,.76,.55))
area('Moonlight',(-3.37,.16,3.63),(0,0,1.61),240,3,(.48,.7,1))
area('Entrance',(1.32,4.8,5.4),(0,4,1.44),410,3,(1,.79,.56))
area('Bounce',(-1.4,2.22,3.38),(0,-1,2),120,2,(1,.61,.44))
s.frame_set(1)
assert len([o for o in s.objects if o.type=='ARMATURE'])==2
assert all(len(o.pose.bones)==8 for o in s.objects if o.type=='ARMATURE')
assert s.render.resolution_x==1080 and s.render.resolution_y==1920
assert len(s.timeline_markers)==5
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'scene/Studio-V2.blend'))
