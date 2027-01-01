# Rebuilding the duck experiment

## Choose the work you need

The [master](assets/Giant-Drain-V5.mp4) is the viewing copy. Use the clean picture to change captions, use the separate stems for mixing, and open the place to change the experiment. A fresh checkout should contain [all of these assets](manifest.csv). Work from this folder with Python 3.12, FFmpeg and FFprobe on PATH. The monitor and recording scripts use Windows and Roblox Studio. Install the dependencies into a project environment.

~~~powershell
python -m pip install -r requirements.txt
New-Item -ItemType Directory -Force work
~~~

## Inspect the shot live

Copy the [place](assets/GiantDrainV5.rbxlx) into the working **work** directory, keeping the filename GiantDrainV5.rbxlx. Open only one window with that filename in Studio Edit. Use the local Studio MCP integration. The launcher checks the exact place name and mode. DRAIN_TITLE can specify the working window title. STUDIO_MCP can specify the installed Studio MCP executable.

~~~powershell
python preview.py
~~~

The monitor advances by time and plays the mix on Windows. It uses a temporary camera-facing text surface. Live playback produced 2,318 viewport updates over 45 s on the production run. The final export samples every frame separately. The preview is a local edit tool. It does not upload audio or publish a game. For a single pose, the Studio command bar can run the following in the working place.

~~~lua
local film = require(workspace.GiantDrainV5.Film)
film.frame(25.72)
~~~

## Rebuild the soundtrack and captions

1. The original Sound sessions are [narrator](assets/narrator.wav), [Maya](assets/maya.wav) and [detective score](assets/score.wav). The music uses a playful plucked pulse under the mystery. [Water](assets/hydro.wav), [creek](assets/creek.wav) and [duck](assets/duck.wav) return from the series. [mix.py](mix.py) assembles Maya's four inserts at 4.96, 20.81, 33.98 and 40.35 s, including lead-ins. It writes [Maya's edited take](assets/maya-edits.wav), [dialogue](assets/dialogue.wav), [music bed](assets/bed.wav), [effects](assets/effects.wav) and [mix](assets/mix.wav).
2. The [Watch the Clock](../../midnight/impact/RECIPES.md) callback uses the already tracked [boom](../../midnight/2027/assets/inputs/boom.mp3), [cheer](../../midnight/2027/assets/inputs/yay.mp3), [reaction](../../midnight/bite/assets/library/0060.mp3) and [impact](../../midnight/bite/assets/library/0061.mp3). The two five-coin sequences have the same spacing, 115 ms. The elbow gets short filtered echoes. There is a drip at 26.02 and a duck squeak just after “bottom.” Monitor the compressed stereo result as well as the solo effects. The master measures −15.1 LUFS and −1.7 dBTP.
3. Use [lines.txt](lines.txt) for each speaker, search interval and spoken text. Slashes split phrases. [align.py](align.py) optionally downloads a pinned [speech model and vocabulary](https://huggingface.co/Xenova/wav2vec2-base-960h/tree/a19f851b3d42865797e410752b4c570c871e4825) into work and processes dialogue locally. It resamples to mono 16 kHz, aligns the known transcript using CTC, and combines four offset passes. [alignment.csv](alignment.csv) is a starting estimate. Run **python inspect_sync.py** for the three spectrogram sheets. Listen to the isolated track and then the mix. Place the onset on the first heard consonant or vowel. Check the quiet consonants before loud vowels.
4. Put reviewed onset seconds and the end of each line in [onsets.txt](onsets.txt). Run [titles.py](titles.py) to convert seconds to the nearest frame using floor(60t + 0.5). A word owns its start frame through the frame before its end. Only that word rises up to 11 output pixels and turns #FFDC28. Move a complete line to protect the action. The clock stays fixed when a camera cuts.
5. The existing reviewed onsets work with the included tracks. Only redo the speech pass for changed dialogue. Keep the default Arial Black font or set LAKE_FONT to a matching local font. Caption verification uses the same font and layout as the export.

~~~powershell
python mix.py
python titles.py
New-Item -ItemType Directory -Force work/frames
ffmpeg -i assets/V5-Clean.mp4 -start_number 0 work/frames/%04d.png
python finish.py test
python finish.py
python audit.py
python review/compare.py
python review/benchmark.py
~~~

Use the FFmpeg extraction only in a fresh empty work/frames folder. It adds one compression generation. For the production render, [finish.py](finish.py) used the original captured frames. It draws directional marks over the enlarged picture and encodes the complete captioned film. The check decodes a 360 × 640 copy and tests interior pixels of every active and inactive word on each phrase frame. The [audit](audit.py) also checks the flag and rim in every moving frame, looks for duplicated thumbnails, measures audio offset per second and reads the actual script back from the saved place. Rerun the audit after replacing assets.

## Change the rig

[record.py](record.py) joins scene, cast, surface, section, flow, world, bench, journey and camera in that order. The existing scene lives under Workspace.GiantDrainV5. The load option rebuilds that generated folder. Save hand changes separately before using it. [bench.luau](bench.luau) contains the two trials. Clamp each normalized time to 0–1.

- First trial uses u = clamp((t − 22) / 3.89). The normalized drop is F = (1 − (1 + 0.83u)⁻²) / (1 − 1.83⁻²). This eases the surface as the water approaches the inlet.
- The teaching pipe descends 1.59 studs between 36.48 and 37.39. The second drop uses G = clamp((t − 36.61) / 3.97)^1.25. The water height is 4.33 − 1.375F − 1.59G. The second motion accelerates for comic timing. These are artistic curves.
- The gate, fresh overflow, residual water and duck use separate times. Fresh overflow stops when the signed head is negative. Existing droplets can finish falling. The two below-rim transitions are frames 1543 and 2432. The opening lake example crosses at frame 51.
- [camera.luau](camera.luau) uses motivated pushes toward the flag, inspection, low inlet and final landing. Time-based recoil decays back to the authored pose. Keep the first drop free of shake. The [log](framing.csv) contains frame, seconds, mode, three screen-coordinate pairs, signed head and flow. In the lab the points are Pip, the inlet and the surface. Each x/y pair is normalized to the portrait crop.

## Capture a new live take

Use the production viewport dimensions 838 × 812 and a centered picture 456 × 812. Check DRAIN_CENTER in [live.py](live.py) against the window. The capture index belongs in the margin. Keep the window visible. Run **python record.py load 0.25 23.16 40.6** only to rebuild from edited source in a working copy. Verify the contact sheet before capture.

~~~powershell
python live.py 0 2700 4
Copy-Item work/layout-0000.csv framing.csv
python live.py 468 564 4
python export.py
ffmpeg -framerate 60 -i work/frames/%04d.png -an -c:v libx264 -pix_fmt yuv420p -preset fast -crf 11 -movflags +faststart assets/V5-Clean.mp4
~~~

The underwater pass allows the Studio lighting grid to settle. Compare layout-0468.csv with rows 468 through 563 in framing.csv before accepting a retake. Verify the pose at 23.16, set the Reservoir Baked attribute true, save the local place, then copy it into assets. [export.py](export.py) checks the model round trip. Use the original PNG sequence in the post-production steps above and skip extraction. Keep temporary captures, alignment model weights, machine logs and private service data out of the release.
