import bpy as b,os
from pathlib import Path
d=b.data;s=b.context.scene
b.context.preferences.filepaths.save_version=0
s.frame_set(31)
ed=s.sequence_editor_create()
clip=ed.strips.new_sound('Me Is 47 • voices and foley',str(Path('work/Court.wav').resolve()),1,1)
print('sound',clip.frame_duration,clip.sound.name)
s.render.use_sequencer=False
s.sync_mode='AUDIO_SYNC'
s.render.fps=30
s.render.image_settings.file_format='PNG'
s.render.filepath='//Movie-Frames/'
d.texts.new('Read me • Me Is 47').write("""ME IS 47    /    CLASSIC COURT
Duration  75 seconds at 30 fps, frames 1 to 2250.

Press Space in the camera viewport to preview the animated scene with sound.
Use timeline markers to jump between shots. The audio is packed in the Video Sequencer.
The Storyline text contains the script. Final English captions are in the Captions text.

The MP4 uses the animated Blender models and camera, an external GPU render, and a separate gameplay interface and captions pass. This file contains the 3D animation and mixed audio. Blender renders the scene with Cycles and without the final interface.
""")
d.texts.new('Captions').write(Path('work/cut.srt').read_text(encoding='utf-8'))
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active
  space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.color_type='MATERIAL'
b.ops.file.pack_all()
print('Packed bytes',clip.sound.packed_file.size if clip.sound.packed_file else 0)
if not clip.sound.packed_file:clip.sound.pack()
b.ops.wm.save_as_mainfile(filepath=str(Path('outputs/Me-Is-47-Animated.blend').resolve()))

