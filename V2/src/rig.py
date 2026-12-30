import bpy as b
from mathutils import Vector

def skeleton(root,parts):
 data=b.data.armatures.new(root.name)
 rig=b.data.objects.new(root.name+' • Rig',data)
 b.context.scene.collection.objects.link(rig)
 rig.parent=root
 b.context.view_layer.objects.active=rig
 rig.select_set(True)
 b.ops.object.mode_set(mode='EDIT')
 base=data.edit_bones.new('Spine')
 base.head=(0,0,.79);base.tail=(0,0,1.55)
 # Local Y tracks the bone. Keep the pose axes aligned to the toy axes.
 for name,node,parent in parts:
  bone=data.edit_bones.new(name)
  pos=node.location.copy()
  if parent!='Spine':pos+=data.edit_bones[parent].head
  bone.head=pos
  bone.tail=pos+Vector((0,.18,0))
  bone.parent=data.edit_bones[parent]
 b.ops.object.mode_set(mode='OBJECT')
 controls={}
 for name,node,parent in parts:
  node.parent=rig;node.parent_type='BONE';node.parent_bone=name
  node.location=(0,-.18,0)
  bone=rig.pose.bones[name];bone.rotation_mode='XYZ'
  controls[name]=bone
 rig.data.display_type='STICK'
 rig.select_set(False)
 return controls
