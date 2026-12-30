import bpy as b,csv,os,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.name='Đơn hàng trễ mười năm • Đọc thử'
s.render.fps=30;s.frame_start=1;s.frame_end=2820
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100
s.sync_mode='AUDIO_SYNC'
s.render.filepath='//render/V4-preview-'
editor=s.sequence_editor_create()
for channel,name in enumerate(['Nhac','Hieu-ung','Thoai'],1):
 strip=editor.strips.new_sound(name,str(root/f'render/{name}.wav'),channel,1)
 strip.sound.filepath=f'//render/{name}.wav'
 assert strip.frame_duration==2820
fonts=[b.data.fonts.load(str(Path(__file__).resolve().parents[2]/'assets/fonts'/f'Lato-{n}.ttf')) for n in ['Regular','Heavy']]
for font in fonts:font.pack()
def label(text,start,end,channel,sz,x,y,col,wrap):
 strip=editor.strips.new_effect(name=text[:42],type='TEXT',channel=channel,frame_start=start,length=end-start)
 strip.font=fonts[int(channel in (5,7,8))]
 strip.text=text;strip.font_size=sz;strip.location=(x,y);strip.color=(*col,1)
 strip.wrap_width=wrap
 return strip
rows=list(csv.reader(open(root/'render/Canh-quay.csv',encoding='utf-8-sig')))[1:]
for row in rows:
 part,n,start,end,a,z,role,words,duration,margin,act,sound=row
 start=int(start);end=int(end)+1
 s.timeline_markers.new(f'{int(n):02d} • {role} • {act[:38]}',frame=start)
 bg=editor.strips.new_effect(name='Phần '+part,type='COLOR',channel=4,frame_start=start,length=end-start)
 bg.color=(.091,.19,.20) if int(part) not in [3,4] else (.29,.147,.085)
 label(f'V4     /     PHẦN {part}     /     CẢNH {n}',start,end,5,43,.5,.865,(1,.59,.25),.86)
 label(act,start,end,6,54,.5,.67,(.92,.9,.78),.83)
 label(role.upper() if words else 'KHÔNG LỜI',start,end,7,47,.5,.51,(.4,.85,.69),.85)
 label(words or '…',start,end,8,66,.5,.39,(1,.99,.95),.85)
 label(sound,start,end,9,41,.5,.17,(1,.68,.33),.8)
s.frame_set(1)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.type='SEQUENCE_EDITOR'
  area.spaces.active.view_type='SEQUENCER_PREVIEW'
assert len(s.timeline_markers)==27
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Doc-thu-V4.blend'))
s.render.resolution_percentage=100
for row in rows:
 s.frame_set(int(row[2]))
 s.render.filepath=str(root/f'boards/{int(row[1]):02d}.png')
 b.ops.render.render(write_still=True)
sys.stdout.flush();os._exit(0)
