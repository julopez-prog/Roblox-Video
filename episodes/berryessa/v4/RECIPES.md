# Giant Drain V4 production guide

## Play the local film

Open a working copy of [GiantDrainV4.rbxlx](assets/GiantDrainV4.rbxlx) in Roblox Studio. Keep its filename and have only one V4 window in Edit. For the capture commands below, place that copy in a new subdirectory named **work**. The alternative [model](assets/GiantDrainV4.rbxm) contains the authored folder for a blank Workspace. Save manual geometry changes elsewhere before rebuilding. On first require the module replaces its own baked Reservoir and regenerates the live meshes from source. It sets the camera and scene lighting. No Roblox upload is needed.

Scrub to the middle of Maya's demonstration from the Studio command bar.

~~~lua
local film = require(workspace.GiantDrainV4.Film)
film.frame(25.16)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
~~~

For real-time preview, use Windows, Python 3.12, the Studio MCP server and FFmpeg on PATH. Run the following from this episode directory.

~~~powershell
$env:PYTHONUTF8 = "1"
python -m pip install -r requirements.txt
python preview.py
~~~

[preview.py](preview.py) plays the stereo soundtrack locally and advances Studio against the same start time. Word captions and short role labels are temporary. The release monitor completed 2,421 updates over 45 seconds. That count depends on the hardware. The [master](assets/Giant-Drain-V4.mp4) adds the projected rulers, callouts and three-way comparison at a fixed 30 fps. Studio by itself opens on the model. Use the preview script for the synced sound. Set STUDIO_MCP to override the server executable and DRAIN_TITLE if the window title differs.

## Build the experiment

1. [scene.luau](scene.luau) creates the reservoir, banks and spillway. [cast.luau](cast.luau) builds Maya, the toy and wakes. Pose the hard hat, eyes, pupils, eyebrows and arms separately. The first wave finishes before Pip drops. The duck is a floating witness. Only the blue marker travels through the pipe.
2. [bench.luau](bench.luau) puts a black and white finish flag on the floor at 1.35 scene units. Use a closed high pipe with its lip at 2.98, an initial level of 4.33 and a yellow mark drawn at 5.54–6.81 s. The release follows a quadratic fall at 7.48–8.24 with an exponentially damped rebound. The plug slides 1.32 units from 23.75 to 24.24. The red latch changes color as it opens.
3. With u = clamp((t − 24.07) / 4.02, 0, 1), define F = (1 − (1 + 0.94u)⁻²) / (1 − 1.94⁻²). Level = 4.33 − 1.375F. This gives a fast initial drop that eases to 2.955. Relative spill = opening × clamp((level − lip) / 1.35, 0, 1)^1.5. Pip's motion along the tank includes 0.83F plus a small oscillation. The terminal offset of 0.025 below the mark separates the stopped states in this illustration. There is no suction through the tank floor.
4. Falling sheet segments and air bubbles replay earlier motion up to 0.405 seconds downstream. They taper after the surface settles. At 28.01 Maya starts leaning in. Her pupils drop, her mouth opens and her arms rise from 29.26 to 29.83. She questions the result at 32.77. [world.luau](world.luau) uses a second clock offset of 2.28 s for the bath. The low plug is seated by 35.29, before the faucet starts at 35.34. Show the upper overflow and then the three stopped levels together.
5. [surface.luau](surface.luau) uses a separate reservoir clock. With S(a,b) denoting smoothstep between times a and b, opening height = 3 − 6.5 S(0.72,1.52) + 6.5 S(8.77,9.91). The center sequence uses 3 + 3 S(10,11.93) − 12 S(27.6,31.7). The final lake shot has a dry crest. The repeat pickup starts at 44.70. Normalized lake input = clamp(height / 6, 0, 1)^1.5. The wet surface samples up to 0.44 seconds of earlier input. Pip's inward drift eases as the intake loses flow.
6. [section.luau](section.luau) and [flow.luau](flow.luau) follow water parcels with departure times. The fall uses one scene unit per foot, age a = t − 14.94, depth = 12a + 16.11a². The elbow begins at a = 3.10. The scene compresses the horizontal tunnel. [journey.luau](journey.luau) uses 76 sectors in the deforming shaft. The creek has separate left and right mesh strips. Displace each bank by up to 7.4 units times exp(−((z − 35) / 8)²), fading toward the outside. Raise the approach at z = 29 and dim the exposed water behind the rock. Advect foam on both halves and launch spray from the upstream face on parabolic arcs. The marker follows the left edge of the split. It has no influence on the discharge.
7. [camera.luau](camera.luau) pans through the elbow, frames the first creek sample near the center and rises over the rock. Marker scale accounts for distance and field of view. For the proof, leave the bench camera at (0, 4.75, 15.6) aiming at (0, 4.46, 0) in local coordinates from 22.94 to 31.56. The pose log columns are frame, time, shot mode, subject x/y, first and second reference x/y, signed height and relative spill. Mode 2 reports the tank, with Pip, mark and water as the three points. Other modes use the reservoir clock for the last two columns. Both the bath and lake are separate examples.

## Record the edit viewport

The live capture used an 838 × 812 viewport and a 456 × 812 center crop. DRAIN_CENTER defaults to 422,602 window pixels. Confirm that placement before capture. The frame counter lives in the side margin. The second pass waits for underwater lighting to settle and replaces only frames 266–319. Its pose log matched the full take.

~~~powershell
python record.py load 0 3.4 6 8.33 11.76 17.46667 17.50 18.866667 18.90 20.55 23.72 24.27 25.5 27.5 28.7
python live.py 0 1350 4
Copy-Item work/layout-0000.csv framing.csv
python live.py 266 320 4
python export.py
ffmpeg -y -framerate 30 -i work/frames/%04d.png -an -c:v libx264 -threads 5 -preset fast -pix_fmt yuv420p -crf 11 -movflags +faststart assets/V4-Clean.mp4
~~~

The model export checks descendant count and Film source after deserialization. For the place, pose at 25.16, set the boolean Baked attribute on workspace.GiantDrainV4.Reservoir to true and save the local working file. Copy the saved file into assets. Keep private service metadata and temporary monitor parts outside the delivery.

## Edit the sound and graphics

The two new Sound performances are [narrator](assets/narrator.wav) and [Maya](assets/maya.wav). The four Maya regions begin on the timeline at 2.68, 22.96, 32.55 and 42.83 seconds, including their lead-ins. [Maya's edited stem](assets/maya-edits.wav) contains all four. The [score](assets/score.wav), [water](assets/hydro.wav), [creek](assets/creek.wav) and [duck](assets/duck.wav) are original recordings from earlier cuts, included here. [mix.py](mix.py) combines these with synthesized effects, envelope-controlled music ducking and a short echo at the elbow. Keep the trickle through the last part of the fall, bring down the bed and play a drip at 28.15. The stems precede master normalization. The final WAV is stereo at 48 kHz.

Use the original PNG take when available. For post-production from GitHub alone, recover working frames with the next two commands in a fresh checkout. This introduces one compression generation.

~~~powershell
New-Item -ItemType Directory -Force work/frames
ffmpeg -i assets/V4-Clean.mp4 -start_number 0 work/frames/%04d.png
~~~

[script.txt](script.txt) records word onsets, phrase end and text in three pipe-separated fields. [titles.py](titles.py) writes the SRT and word table. [finish.py](finish.py) resizes the footage before drawing at 1080 × 1920. The comparison from frame 1173 to 1229 uses moving lake, tank and bath crops. The top lane holds its last source frame for one extra frame. The next shot starts at 1230. Set LAKE_FONT if Arial Black is unavailable.

~~~powershell
python titles.py
python mix.py
python finish.py test
python finish.py
python proof.py
python audit.py
~~~

[Audit](audit.py) decodes the master, checks the reference and flag patches, compares word lanes, checks stereo and effects windows, verifies the local place source, and hashes the assets. The pixel patches depend on this crop. Check the new areas manually if the framing changes. Replay and inspect the finished MP4 before shipping.
