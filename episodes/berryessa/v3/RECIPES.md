# Rebuild Giant Drain V3

## Play the editor sequence

Use a local working copy. Make **work** under this folder, copy [GiantDrainV3.rbxlx](assets/GiantDrainV3.rbxlx) into it, then open that file in Roblox Studio. Keep one editor with that exact filename. The [model](assets/GiantDrainV3.rbxm) is an alternative for a blank local Workspace. The place includes the camera, lighting, 3D sets and a Film module. It opens on Maya and Pip. Calling the module rebuilds its own baked Reservoir, including dynamic meshes. Save any manual set edits separately first.

Inspect any time in the Studio command bar.

~~~lua
local film = require(workspace.GiantDrainV3.Film)
film.frame(29.666667)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
~~~

The timeline is authored for Edit mode. The local player schedules Studio and a Windows audio player against the same start. No uploaded Roblox audio IDs are required. The live view uses temporary word captions and simplified labels. The MP4 additionally has projected dimension graphics, the comparison composite, and audio muxed to the frame clock. For playback with Studio MCP enabled, Python 3.12 and FFmpeg on PATH, run from this directory.

~~~powershell
$env:PYTHONUTF8 = "1"
python -m pip install -r requirements.txt
python preview.py
~~~

If the editor title differs, set DRAIN_TITLE to the exact window title including the Roblox Studio suffix. STUDIO_MCP overrides the default executable. The live test completed 1,954 timeline updates in 45 seconds. That count varies with hardware and editor workload. Capture uses fixed sample times.

## How to rebuild the water and the bet

- [scene.luau](scene.luau) builds the lake, road, detailed crest mesh and mountains. [cast.luau](cast.luau) animates Maya’s eyes, brows, head tilt, mouth, arms and Pip's bobbing circular wake. [bench.luau](bench.luau) controls the clear tabletop model. At 3.53–4.28 s Maya releases the duck. At 24.40–26.12 s a sliding marker lays down the yellow reference. The tabletop surface moves from 4.04 to 3.217, just below its fixed 3.23 mark. [world.luau](world.luau) builds the bath and outlet. Its model clock runs 3.2 seconds ahead of the original V2 cues to fit the shorter route.
- [surface.luau](surface.luau) defines signed height h above the crest. S(a,b) means smoothstep over seconds a to b. In the hook h = 3 − 6.5 S(0.72,1.52) + 6.5 S(8.77,9.91). During the main explanation h = 3 + 3 S(10,11.93) − 12 S(27.60,31.70). Cut back to the stopped time-lapse at 41.36 and return to the wet opening at 44.63. Separate shots compress time. The repeated full lake is a loop pickup.
- The relative spill cue is q = clamp(h / 6, 0, 1)^1.5. No new input below zero. The delayed profile samples up to 0.44 seconds of previous input inside the lip. [section.luau](section.luau) and [flow.luau](flow.luau) give each downstream parcel the value of q at departure. Flow thickness tapers approximately with sqrt(q) / sqrt(1 + 1.28a) plus variations for broken sheets, foam and pooling. This does not solve mass balance.
- In [journey.luau](journey.luau), a submerged bell and school of fish establish scale. The falling wall is a 76-sector editable cylinder. Its vertices move radially with time and depth. The marker and air streaks accelerate. Age a = t − 14.94, depth = 12a + 16.11a² scene feet. The turn begins at age 3.10 or 18.04 s. The model uses a 24-foot centerline arc and a condensed straight run. A second mesh at the creek samples delayed flow, with height falling approximately as 10.74 − 0.0104z². Airborne spray around the rock uses 4u(1−u) arcs scaled by arriving flow. The jet is illustrative. It does not compute collisions or a real transit time.
- [camera.luau](camera.luau) changes between physical sets. Use fixed views to compare levels, a rising exterior view to explain the tower, a descending camera to feel the fall, a stationary elbow to show travel, then a lateral outlet shot. The projected frame row is frame, seconds, shot mode, subject x/y, reference A x/y, reference B x/y, head and normalized spill. Coordinates use the portrait crop. Columns A and B change meaning by shot. In mode 8 they are rim and water.

## Capture and rebuild the master

The reference viewport was 838 × 812 with a central 456 × 812 portrait crop. The output is resampled to 1080 × 1920 before drawing text. DRAIN_CENTER defaults to 422,602 in window pixels. Match that layout for the visible desktop recorder. The counter stays outside the crop. Studio returns a pose log for each frame. The second pass below holds the underwater shot for 4.3 seconds before sampling, which let its lighting settle. It overwrites only frames 300–357. Confirm those pose rows still match the corresponding full run when retaking a shot.

~~~powershell
python record.py load 0 2.1 4.92 10.45 13.72 16.21 18.1 20.16 25.4 29.67 31.7 37 42
python live.py 0 1350 4
Copy-Item work/layout-0000.csv framing.csv
python live.py 300 358 4
python export.py
ffmpeg -y -framerate 30 -i work/frames/%04d.png -an -c:v libx264 -threads 5 -preset fast -pix_fmt yuv420p -crf 11 -movflags +faststart assets/V3-Clean.mp4
~~~

The export checks the deserialized model's descendant count and module source. To save the working place, pose it at 4.92, tag Workspace.GiantDrainV3.Reservoir with boolean attribute Baked set to true and save locally. The released place’s Film source was compared with the nine concatenated Luau files. The capture strip and temporary captions are excluded.

For a post-production revision without Studio, use this separate step to recover the frames from the clean plate into a fresh working folder. This adds one compression generation relative to the captured PNGs.

~~~powershell
New-Item -ItemType Directory -Force work/frames
ffmpeg -i assets/V3-Clean.mp4 -start_number 0 work/frames/%04d.png
~~~

## Dialogue, music, effects and finishing

The Sound recordings are included. [vo.wav](assets/vo.wav) is the narrator. [maya.wav](assets/maya.wav) provides two reactions. [pickup.wav](assets/pickup.wav) is the original closing take with unused material after the selected phrase. The edit uses 0.06–2.07 seconds only. [maya-edits.wav](assets/maya-edits.wav) contains the three selected regions with their timeline offsets. Reuse the V2 [score](assets/score.wav), [water](assets/hydro.wav) and [toy](assets/duck.wav) with the new [shaft and jet](assets/creek.wav) layer. All release stems are local. No account state or service metadata is needed.

1. [mix.py](mix.py) moves the narrator’s threshold phrase 215 ms later to meet the proof, joins the voices, ducks the score under the dialogue and carries the opening bed under the tail. Squeaks at 1.59 and 44.55 frame the bet. At 14.02 the shaft recording enters. The turn lands near 18.04, splash near 20 and isolated drip at 31.035. The mix exports dialogue, bed and effects stems separately, then masters their sum to stereo.
2. [script.txt](script.txt) contains word onsets, end of phrase and text separated by pipes. [titles.py](titles.py) validates the word count and writes the SRT and cue table. The SRT has phrase timing. The video highlights each active word.
3. [finish.py](finish.py) uses the frame log for projected callouts. At 39.20–41.36 it stacks a slower replay of the stopped lake over the running bath shot and captions the divider. This is an editorial comparison of two times. The final portrait uses Arial Black from the installed Windows fonts. LAKE_FONT overrides the typeface.
4. [audit.py](audit.py) fully decodes the release, checks picture changes, crest movement, caption onset, sound windows and output properties, then hashes every file in assets. Re-run after any export.

~~~powershell
python titles.py
python mix.py
python finish.py test
python finish.py
python audit.py
~~~

The report separates the effects-only change from the sound the audience hears. Continuous music and speech usually make the overall drop smaller. Editorial success still needs viewer tests.
