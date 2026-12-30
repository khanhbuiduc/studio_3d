"""Build a Blender scene with independent sets and actors for every camera cut."""
from pathlib import Path
import bpy as b,sys,json,os,math
from mathutils import Vector
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'engine/blender'))
from library import append,animate
story,out=sys.argv[sys.argv.index('--')+1:]
plan=json.loads(Path(story).read_text())
dest=Path(out)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
r=s.render
r.engine='BLENDER_WORKBENCH'
r.resolution_x=plan['width']
r.resolution_y=plan['width']*16//9
r.resolution_percentage=100
r.fps=plan['fps']
r.image_settings.file_format='JPEG'
r.image_settings.quality=98
r.filepath='//frames/'
s.display.render_aa='FXAA'
h=s.display.shading
h.light='STUDIO';h.studio_light='paint.sl';h.studiolight_rotate_z=.36
h.color_type='OBJECT';h.show_cavity=True;h.cavity_type='WORLD'
s.display.matcap_ssao_distance=.28
s.view_settings.view_transform='Standard'
cam=b.data.objects.new('Camera',b.data.cameras.new('Portrait'))
s.collection.objects.link(cam);s.camera=cam;cam.data.lens=36
cursor=1
for index,shot in enumerate(plan['shots']):
    # One spatial island per cut keeps sets independent, even when repeated.
    origin=Vector((index*50,0,0))
    stage=append(shot['set'])
    stage.location=origin
    actors=[(append(a['id']),a) for a in shot['actors']]
    s.timeline_markers.new(f"{index+1} • {shot['set']}",frame=cursor)
    for j in range(shot['frames']):
        frame=cursor+j
        u=j/max(1,shot['frames']-1)
        cam.location=origin+Vector(shot['camera']).lerp(Vector(shot.get('to',shot['camera'])),u*u*(3-2*u))
        cam.rotation_euler=(origin+Vector(shot['target'])-cam.location).to_track_quat('-Z','Y').to_euler()
        for field in ['location','rotation_euler']:cam.keyframe_insert(data_path=field,frame=frame)
        for k,(actor,a) in enumerate(actors):
            pos=origin+Vector(a['at']).lerp(Vector(a.get('to',a['at'])),u)
            animate(actor,a['motion'],frame,j/r.fps,pos,math.radians(a.get('yaw',0)),.6*k,a.get('mood',0))
    cursor+=shot['frames']
s.frame_end=cursor-1;s.frame_set(1)
for area in b.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.region_3d.view_perspective='CAMERA'
        area.spaces.active.overlay.show_overlays=False
        area.spaces.active.shading.color_type='MATERIAL'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(dest/'scene.blend'))
print('Frames:',s.frame_end,flush=True)
os._exit(0)
