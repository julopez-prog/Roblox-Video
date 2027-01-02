# Studio production notes

**Read the [project instructions](AGENTS.md) and the [current episode](episodes/midnight/README.md) first.** Check the live Studio place and edit mode. This opening was approved in Untitled Experience. The capture client matches its place ID, never the first window. Other projects are independent. Use the live window and keep the viewport visible. No cloud save or publish step is needed.

## One Second of Pizza

Use [the new engine episode](episodes/pizza/) and [capture notes](episodes/pizza/RECIPES.md). The script selects OneSecondOfPizza.rbxlx in Edit. Check the projected crank marker, return chimes, two green payout lights and 60 pieces. The local preview plays the mix on the host computer.

## Our Pool Set Sail

See the [pool episode](episodes/pool/) and [rebuild notes](episodes/pool/RECIPES.md) for the Windows Studio monitor, voice alignment, indexed capture and release audit. Use only the separate local OurPoolSetSail.rbxlx in Edit mode. The preview driver plays the local mix. The finished vertical master includes the graphics.

## Giant Drain V6

Use the [V6 rebuild instructions](episodes/berryessa/v6/RECIPES.md) and a separate GiantDrainV6.rbxlx in Edit. The rig samples a 60 Hz amplitude envelope for Maya. It uses the reviewed V5 word clock for captions. Keep those systems separate. A new take can change the spoken syllable rhythm even when the words are identical.

Use the original V5 non-workshop picture if available. Capture only the three workshop ranges and run assemble.py to check their boundaries. Before saving the place, check for a clean viewport without the preview subtitle part or capture strip. The V6 release opens on the dance at 43.26 seconds. Check arm and leg clearance against the tank, count the five notes, and verify that Pip is visible below them in portrait framing.

## Giant Drain V5

Start with the [V5 production guide](episodes/berryessa/v5/RECIPES.md). For playback use a working copy named GiantDrainV5.rbxlx under the episode work directory and exactly one matching Studio Edit window. The live monitor plays a local mix and renders temporary captions. The delivery has 2,700 frames at 60 fps and adds graphic cues in post.

For a timing edit, listen to the isolated dialogue. Check the alignment suggestions against spectrograms and the full mix. Update onsets.txt, then run titles.py, finish.py test, finish.py and audit.py from V5 with the captured frames available. Rerun review/compare.py to refresh the before-and-after samples. The [cue check](episodes/berryessa/v5/caption-check.csv) records first and last yellow frames. Keep the plain SRT separate from the burned highlights.

## Giant Drain V4

Use [the V4 production guide](episodes/berryessa/v4/RECIPES.md) for the previous engineering film. Confirm one GiantDrainV4.rbxlx in Studio Edit and its matching Workspace.GiantDrainV4.Film before capture. Use a working copy. Run preview.py for the 45-second live view with temporary captions and the Windows soundtrack. Use the MP4 for the final projected graphics and three-way comparison.

For a new take, check the viewport dimensions and capture center. Match the retake pose log to the original range. Run titles.py, mix.py, finish.py test, finish.py, proof.py and audit.py in that order. The proof board comes from the encoded master. Update the manifest after any new asset. When extracting a range with FFmpeg trim, reset PTS before counting frames. Derive frame windows from sample times. Do not round the start down and include a pre-event frame.

## Giant Drain V3

The previous engineering short is [Maya’s experiment](episodes/berryessa/v3/). Use the [V3 guide](episodes/berryessa/v3/RECIPES.md) for replay and capture. Match the local file GiantDrainV3.rbxlx in Edit, then verify Workspace.GiantDrainV3.Film. Keep recovered instances and earlier films separate. The live preview uses a Windows sound player. The standalone MP4 includes the stereo mix and comparative split screen. For a lighting jump, retake the affected time range with a settled viewport, verify its pose rows against the full log and rebuild both plates.

## Giant Drain V2

Open a local working copy of [GiantDrainV2.rbxlx](episodes/berryessa/v2/assets/GiantDrainV2.rbxlx). The [capture and replay guide](episodes/berryessa/v2/RECIPES.md) describes how the local Windows mix, Edit viewport, captions and frame index work together. The controller lives at Workspace.GiantDrainV2.Film. Keep the original LakeBerryessa place separate.

## Watch the Clock · Impact

Keep the full checkout. Use the [replay and capture guide](episodes/midnight/impact/RECIPES.md) and [game adapter notes](episodes/midnight/impact/boss/). In Untitled Experience, use Workspace.ClockImpact.Film for the 60 fps edit. The local player drives the Studio camera and PC audio from the same start. The editable file contains dormant boss modules. The film's procedural rig does not need hosted animation IDs.

Use the 13-bit pose index with a separate validity signal. Verify a complete 0–4499 set before encoding. Run check.py and relight.py. A missing-frame retry that jumps between distant stages can inherit stale lighting even when its ID is correct. Warm the destination in separate Studio calls, recapture the flagged poses and inspect the frames on both sides of every dip. Keep the contact with the lens. Check the encoded files with release.py, audit.py and compare.py before uploading.

## Earlier capture · Happy New Year 2027

The earlier module is Workspace.Clock2027.Film. The [replay and build instructions](episodes/midnight/2027/RECIPES.md) include the animated facial cards, original crowd gestures, local sound playback and word overlays. Keep all shared episode folders intact. For the 75-second live run use python preview.py from episodes/midnight/2027. For the final mix and color use either MP4. The [asset manifest](episodes/midnight/2027/manifest.csv) ties the new files and the reused inputs to checksums.

Confirm the selected place and keep one camera driver active. Scrub with require(workspace.Clock2027.Film).frame(74.93) in Edit mode after playback. The partial capture ranges are half-open. Check for stale layout overrides on a new capture. Use audit.py after release.py to check the encoded audio, voice margins and color windows.

## Previous build · Bite

Use [the new director](episodes/midnight/bite/) and Workspace.ClockBite.Film. Start [preview.py](episodes/midnight/bite/preview.py) from the bite directory for the live Windows performance with captions and local audio. The [portable model](episodes/midnight/bite/assets/ClockBite.rbxm) has geometry and animation. See [the recipe](episodes/midnight/bite/RECIPES.md) for installing the pinned Python packages, retiming the ending, recording specific spans, restoring the edit camera and exporting. Never run two drivers on the same camera simultaneously. Preserve any changes in a generated set before replacing it.

The [cue library](episodes/midnight/bite/library.csv) uses the supplied playlist numbers, content hashes and video IDs. Load the conformed audio from the checkout. The full effects file already includes the separate accents. [The analysis folder](analysis/clock-cues/) contains the comparison and two reproducibility scripts.

## Earlier Watch the Clock · ARG SPIDERMAN

This pass uses Workspace.ClockARG.Film. [Run the new player](episodes/midnight/arg/preview.py) from the [ARG folder](episodes/midnight/arg/) using Python with the matching edit place visible. Its exported scene contains the animation code. The WAV and captions run through the local player. See [recording instructions](episodes/midnight/arg/RECIPES.md) for the frame-indexed Windows capture and StudioMCP fallback. Keep the prior Clock75 version separate.

## Earlier Watch the Clock · 75 seconds

Start in [full75](episodes/midnight/full75/). That edit folder is Workspace.Clock75 and the animation module is Film. Match the edit place and confirm that no other process is moving the camera. Use `python preview.py` for the local performance with the WAV and temporary titles. Use [the complete build recipe](episodes/midnight/full75/RECIPES.md) for loading, resuming a frame capture, exporting the studio model and measuring both finished files. Preserve the archived versions and any manual edits. The [live model](episodes/midnight/full75/assets/Clock75.rbxm) contains the geometry and animation source. The [master](episodes/midnight/full75/assets/Watch-the-Clock-75.mp4) adds audio and type.

## Watch the Clock • Red Mask

The [27-second cut](episodes/midnight/red/) uses Workspace → ClockRed → Film. Leave the original WatchTheClock and WatchTheClockFilm folders in place. Run `python preview.py` from `episodes/midnight/red` for the live Windows replay with voices, music, effects and captions. The director maps new times to the source actions. Use `python record.py scan` to check the 810 camera poses. See the [rebuild instructions](episodes/midnight/red/#rebuild) for final capture and sound.

## Watch the Clock • full film

The completed [69-second production](episodes/midnight/film/) uses Workspace → WatchTheClockFilm → Film in the same Studio edit place. The original opening remains under WatchTheClock. Use the Windows dependencies below and run these commands from the repository root with Studio visible. For a new local copy, import the [full model](episodes/midnight/film/assets/WatchTheClockFilm.rbxm) into Workspace before replay. Match CLOCK_PLACE to the open edit place.

```powershell
Set-Location episodes/midnight/film
python preview.py
```

The local player synchronizes the stereo WAV with the camera, actors and temporary caption layer in Studio. The model alone is silent. The [full rebuild instructions](episodes/midnight/film/README.md#rebuild) cover capture, sound, finishing and quality checks. The full-film capture uses an exclusive end frame. Use `python record.py load` only to regenerate the marked film folder from the source. Back up manual changes first.

## Approved 8.5-second opening

The [model](episodes/midnight/assets/WatchTheClock.rbxm) is a Studio-serialized snapshot of the original folder, with its complete controller. Studio also has the same scene in Workspace under WatchTheClock. The preview is framed for a central portrait crop. No uploaded image IDs, avatar joint changes, external packages or live game scripts are required. The rig parts are anchored and moved around authored pivots. The controller changes time of day, ambient colors and the editor camera to stage the shot. Use a separate edit place for experimentation.

In Edit mode with the folder in Workspace, use the command bar to inspect the pose at a time in seconds. This rebuilds the baked preview on first use of an imported copy. Leave the named folder at its authored coordinates.

```lua
local shot = require(workspace.WatchTheClock.Opening)
shot.frame(2.56)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
```

The controller is silent. Use the MP4 for the finished mix and captions. The normal live player is the edit-time renderer, not Roblox game Play mode.

### Rebuilding the preview

On the Studio machine install Python 3.12, Pillow, NumPy, soundfile, SciPy, OpenCV Python, FFmpeg and ffprobe. StudioMCP is selected from the current Roblox Studio installation. Set STUDIO_MCP to its executable if Studio versions differ. Set CLOCK_PLACE only after confirming the correct edit place. Arial Black comes from Windows. CLOCK_FONT may select another installed bold typeface. The project does not redistribute system fonts.

Work inside `episodes/midnight`. Preserve the last approved preview before replacing it. The load and stills commands regenerate only the marked project folder from source. Preserve any manual changes first. A clean work/frames directory gives a fresh render.

```powershell
python studio.py stills
python studio.py render 0 254
python export_model.py
python mix.py
python finish.py
python audit.py
```

- Use `python studio.py play` for one live silent preview in the Edit viewport. `python studio.py load` installs the build without rendering. The renderer can resume missing frames or recapture an inclusive range. It restores the original editor quality level and leaves the camera Fixed.
- Level 21 capture took about 0.60 s per frame in the opening test. Capture was 838 × 812. The central crop was 456 × 812. The final video is upscaled. Text is drawn directly at delivery resolution. The strip is for acting and caption checks. The layout CSV stores seconds, vertical field of view, eye height and projected head x, y and height in fractions of the portrait view.
- The scene origin is (0, 130, −300). The camera looks toward negative Z. The 15-stud road has 7.5-stud sidewalks. The three roles are the narrator at street center, Eric on screen right and the seller on screen left. The tower stands roughly 54 studs down the road. The shop, clock and characters are named models.
- From the repository root, `python tools/measure.py` builds the reference tables and strips. `python tools/measure.py episodes/midnight/assets/Watch-the-Clock-Opening.mp4` measures the encoded preview.
- Store source, the Studio model, original audio, final previews, approval decisions and reference analyses here. Keep transient viewport frames, signed service state, credentials and unrelated place data local.

## Archive

Me Is 47 used Blender, a custom GPU render and FFmpeg. Its approved look uses classic yellow heads, rigid block limbs, a studded world, gameplay chat, a hotbar and a readable timer. Keep that project separate and only edit it in its visible Blender session.
