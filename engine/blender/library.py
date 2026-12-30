"""Append self-contained characters and stages; never reuse a previous shot's rig."""
import bpy
from pathlib import Path
from math import sin,pi
import json

ASSETS=Path(__file__).resolve().parents[2]/'assets'
INDEX=json.loads((ASSETS/'library.json').read_text())
POSES=json.loads((ASSETS/'animations/poses.json').read_text())

def append(key):
    record=INDEX[key]
    with bpy.data.libraries.load(str(ASSETS/record['path']),link=False) as (src,dst):
        dst.collections=[record['collection']]
    group=dst.collections[0]
    assert group and len(group.objects)==record['objects'],key
    bpy.context.scene.collection.children.link(group)
    top,=[o for o in group.objects if o.get('studio_id')==key]
    return top

def animate(top,mode,frame,seconds,position,yaw,phase=0,mood=0):
    p=POSES[mode]
    rig,=[o for o in top.children if o.type=='ARMATURE']
    stride=sin(4*pi*seconds+phase)
    x,y,z=position
    top.location=(x,y,z+.01+(.045*stride**2 if 'stride' in p else 0))
    top.rotation_euler.z=yaw
    for attr in ['location','rotation_euler']:top.keyframe_insert(data_path=attr,frame=frame)
    bones=rig.pose.bones
    head=bones['Head']
    head.rotation_euler=(.044*sin(3.1*seconds+phase),.067*sin(2.2*seconds+phase),.048*sin(2*seconds))
    head.keyframe_insert(data_path='rotation_euler',frame=frame)
    for side,suffix in [(-1,'.R'),(1,'.L')]:
        swing=p['swing']+.045*sin(3*seconds)+side*p.get('stride',0)*stride
        spread=p['spread'];curl=p['curl'];wrap=p.get('wrap',0)
        if p.get('wave') and side>0:
            swing=-2.56;spread=-.46+.24*sin(9*seconds)
        if p.get('wipe') and side>0:
            swing=-1.82;curl=-1.08;wrap=.83
        angles={'Arm':(swing,-side*spread,side*p.get('twist',0)),
                'Elbow':(curl,side*wrap,0),
                'Leg':(p.get('hip',0)-side*p.get('stride',0)*stride,0,0)}
        for name,rot in angles.items():
            bone=bones[name+suffix]
            bone.rotation_euler=rot
            bone.keyframe_insert(data_path='rotation_euler',frame=frame)
    for obj in top.children_recursive:
        if obj.get('face_part')=='mouth':
            obj.location.z=-.249+.047*mood*(obj.location.x/.104)**2
        if obj.get('face_part')=='brow':
            obj.rotation_euler.y=(1 if obj.location.x>0 else -1)*(.15-.14*mood)
        if obj.name.startswith('Blink'):
            obj.scale.z=1-.93*max(0,1-abs((seconds+phase)%3.15-1.64)*9)
            obj.keyframe_insert(data_path='scale',frame=frame)
