# Rebuild Giant Drain V2

## Replay in the live editor

1. In a working copy of this directory, create a folder named **work**. Copy [GiantDrainV2.rbxlx](assets/GiantDrainV2.rbxlx) there and open that local copy in Roblox Studio. Only one matching place should be open in Edit mode. The [RBXM](assets/GiantDrainV2.rbxm) is also available for importing into Workspace in a blank project. It contains the same film controller and an editable snapshot.
2. Calling Film regenerates its own baked Reservoir, including local mesh content. Save a separate copy of manual edits. The module takes over the camera and daylight. To inspect a pose, run the following in Studio's command bar.

```lua
require(workspace.GiantDrainV2.Film).frame(2.24)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
```

3. For timed playback, use Windows with Studio's built-in MCP connected, Python 3.12, FFmpeg and ffprobe. With the local place open, run the following here. DRAIN_TITLE overrides the window title. STUDIO_MCP overrides the executable location. The preview shows captions and labels on temporary surfaces. The Windows player starts the local mix from the same scheduled start as the viewport. Playback can drop updates under load. The MP4 contains the frame-indexed capture, measured graphics, finished captions and stereo audio. The place alone has no hosted audio IDs.

```powershell
$env:PYTHONUTF8 = "1"
python -m pip install -r requirements.txt
python preview.py
```

## From lake level to picture

The controller joins [geometry](scene.luau), [cast](cast.luau), [surface](surface.luau), [section](section.luau), [flow](flow.luau), [bath](world.luau) and [camera](camera.luau). All poses sample the picture clock. The three miniature sets sit apart so that the camera can change scale without changing the frame rate.

- The opening mesh has 120 angular samples around 59 radial rings. Alternate between a pale concrete bell with dark seams and a saturated, logarithmic waterfall surface. Delay the inner wetness by up to 0.44 seconds so the sheet retreats inward after the rim emerges. The outer lake stays visible. The final rise replays the demonstration for the loop.
- One stud represents a foot at the inlet and in the vertical section. For the replay set the fixed lip at zero. With smoothstep S on the indicated interval, signed head h = −6 + 12 S(10.10,14.05) − 12 S(28.28,33.10). Use q = clamp(h / 6, 0, 1)^1.5 as a relative free-overflow cue. After the crest crossing, keep sampling earlier q at each downstream packet's age. This lets the last sheet clear. The height curve is authored. The pulse of rain stands in for changing reservoir inflow.
- On the descent, depth in scene feet is 12a + 16.11a² for packet age a in seconds. The vertical velocity increases from 12 to about 112 ft/s. The strip width falls approximately with 1 / sqrt(1 + 1.28a), scaled by sqrt(q), phase noise and bend pooling. Width communicates changing speed. It does not enforce mass conservation. Thin broken edges, foam and air beads keep the direction readable.
- The drop samples the same outer sheet as the surface strips. Its clock starts at 15.67. At age 3.10 it reaches the elbow. For the next 2.11 screen seconds the clock runs at 0.22 speed to show a quarter turn around the 24-foot centerline radius. The outside path uses a 34.4-foot radius. After that, the clock runs at 0.74 speed through the condensed horizontal run. These are animation choices. No fluid solver or measured transit time is implied.
- Maya looks down, shrugs with the answer and waves after the proof. Pip bobs with the water. In the explanatory views the duck is enlarged for visibility. Its beak leads the eye toward the high opening. The tub has a low red stopper, a high yellow port and a separately controlled faucet. Keep all three visible when the level falls.

## Recreate the picture

The capture tool targets exactly one local **GiantDrainV2.rbxlx**. Reloading replaces only the matching named production folder. Keep the live window visible with a Studio viewport of 838 × 812. The central crop is 456 × 812. DRAIN_CENTER defaults to 422,602 in window pixels. The timing strip stays in overscan. The recorder retries missing indices and exports one pose row per frame. The serializer checks model source and descendant count on import.

```powershell
python record.py load 0 1.7 2.24 7.6 12.1 19.9 30.7 32.4 41.9
python live.py 0 1350 4
Copy-Item work/layout-0000.csv framing.csv
python export.py
ffmpeg -y -framerate 30 -i work/frames/%04d.png -an -c:v libx264 -threads 8 -preset fast -pix_fmt yuv420p -crf 11 -movflags +faststart assets/V2-Clean.mp4
```

For a mix or title revision without Studio, keep framing.csv and decode the clean plate. This introduces a compression generation compared with the original frame cache.

```powershell
New-Item -ItemType Directory -Force work/frames
ffmpeg -y -i assets/V2-Clean.mp4 -start_number 0 work/frames/%04d.png
```

Each row of framing.csv gives frame index, time, camera mode, marker x/y, two reference x/y pairs, signed reservoir head and normalized inflow. Coordinates use fractions of the portrait frame. Only the active measurement points are meaningful in each mode. Modes 1 and 3 show the lake, 2 shows the dock, 4 through 8 cover the section and 9 shows the tub.

## Sound, captions and delivery

The original Sound takes are vo.wav, hydro.wav, duck.wav and score.wav. The voice is high-passed at 78 Hz, leveled and softly limited. The score ducks with dialogue. The effects combine water takes, duck squeaks, filtered noise, a descending pitch during the drop and short reflections. At 30.71 the effects gain falls to 0.57 under the crossing and eases back. The stems are dialogue.wav, bed.wav and effects.wav. Mix loudness is normalized separately to a target of −15 LUFS with a −1.8 dBTP ceiling before encoding.

Each script row lists word onsets, chunk end and text. The player and master share these cues. Spoken numbers count as one display token. LAKE_FONT can select an installed bold typeface. The master enlarges the live crop to 1080 × 1920 before adding the text and diagrams.

```powershell
python titles.py
python mix.py
python finish.py test
python finish.py
python audit.py
```

The release inventory covers reusable takes, stems, exports, subtitles, images, the Studio model and place. Local capture frames, backups, tool session data and intermediate auditions stay outside Git. The clean picture and framing table allow finishing on a new machine.
