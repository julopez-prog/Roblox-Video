"""Recover the same seven proportional whole-second samples as the TikTok strips."""
import subprocess as sp
from PIL import Image, ImageDraw
import numpy as np
from pathlib import Path
src="assets/Watch-the-Clock-Impact-Phone.mp4"
seconds=[int(f*74) for f in [.10,.25,.40,.55,.70,.85,.95]]
panel=Image.new("RGB",(7*208,412),"#111327")
draw=ImageDraw.Draw(panel)
for j,t in enumerate(seconds):
    buf=sp.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",src,"-frames:v","1","-vf","scale=208:370","-pix_fmt","rgb24","-f","rawvideo","-"])
    im=Image.frombytes("RGB",(208,370),buf)
    panel.paste(im,(208*j,0))
    draw.text((208*j+9,380),f"{t} s",fill="white",font_size=16)
panel.save("assets/reference-checkpoints.jpg",quality=95)
