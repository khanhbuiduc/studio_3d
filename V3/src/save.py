s.frame_set(s.frame_start)
b.context.preferences.filepaths.save_version=0
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
  area.spaces.active.overlay.show_overlays=False
  area.spaces.active.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=str(root/('scene/Clean.blend' if clean else f'scene/Part-{N:02d}.blend')))
import os
sys.stdout.flush()
os._exit(0)
