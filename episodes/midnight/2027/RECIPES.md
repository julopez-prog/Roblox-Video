# Studio replay and rebuild

[Film and download links](README.md) · [Research and drawings](MOTION.md) · [Current rules](../../../context/RULEBOOK.md)

## Replay

The current edit place already has Workspace.Clock2027.Film. Leave the older sets alone. If opening the [portable model](assets/Clock2027.rbxm) elsewhere, insert it once, keep its name, use Edit mode, and set CLOCK_PLACE to the intended place ID. The client checks for exactly one matching Studio session. Preserve any manually edited versions before loading fresh code into the same generated folder.

Use Windows, Studio with StudioMCP, FFmpeg and ffprobe on PATH and Python with [these dependencies](requirements.txt). Run the following from this directory. Keep the checkout together. The parent directories contain shared scene and sound files.

```powershell
python -m pip install -r requirements.txt
python preview.py
```

The live viewer drives pose time from the Studio clock, puts temporary rich-text surfaces on the camera, and schedules stereo PCM on the local machine. No Roblox audio uploads are required. The PC and Studio clocks can drift slightly and a busy viewport may skip samples. The indexed export keeps all 2,250 poses. Pressing Play in an empty game with the model alone does not start this local soundtrack. Preview exits on the mask shot and removes its temporary titles. Reserve final color, impact ticks and the gray Wasted treatment for the MP4.

To inspect a pose, use the Studio command bar after the preview has stopped.

```lua
require(workspace.Clock2027.Film).frame(74.93)
```

Other useful times are 0.3 for the guilt, 3.4 for the sneaker, 11.85 for the curling web, 15.43 for the babies, 21.8 for the rocket, 25.47 for the soot, 33.96 for the mask, 40.91 for the grip, 47.63 for the outgoing volley, 55.30 for the button, 58.45 for the palate, 60.42 for the cheeks, 70.26 for the catch and 71.25 for the greeting.

## Rebuild sequence

```powershell
python voice.py
python captions.py
python mix.py
python record.py check 0.3 3.4 5.9 11.85 15.47 21.78 25.47 33.96 40.91 42.66 47.63 50.9 55.30 58.45 60.42 70.26 71.25 72.94 74.54 74.93
python live.py 0 2250 4
python check.py
python export.py
python finish.py
python release.py
python audit.py
```

Use one camera driver at a time. The first check deploys the set to the matching visible edit place. Only a matching generated folder tagged Clock2027_v1 can be replaced. For a new build use a fresh work directory. Dispose of old captures only after backing up anything needed. The portable model is serialized from a clone, reloaded in memory and checked for identical module source and descendant count. The snapshot gives a street preview until the first explicit frame call.

## Voice and word timing

1. [voice.py](voice.py) starts with the [approved dialogue](../bite/assets/dialogue.wav) and its [old time map](../bite/lines.txt). For the new clause and the stressed classroom answer use [the two new voice takes](assets/pickups.wav) with [their performance notes](pickups.json). These WAVs retain the performances without requiring another synthesis session. Re-running voice.py regenerates lines.txt, so edit its change table first when retiming.
2. Crop the pickups at the first and last samples above 0.006 amplitude with a short margin. If the source has S samples, the target has N and the pitch multiplier is P, resample with the input rate multiplied by P, then use an audio tempo factor of S / (N × P). The added MC clause uses P = 1.208. The BOOM lead uses P = 1.12 over 18% of the previous class layer. Normalize each edited line to its intended RMS and limit the new take's peak to 0.83 before blending. Fade the first 120 and last 390 samples. Other lines retain their existing delivery.
3. The new line reads “Everybody grabbed somebody to hug and cry to!” from 37.73 to 39.76. Row 19 remains a performed reaction. The office, declaration, launch, question and ejection use the new order. [encore.luau](encore.luau) maps those beats back to the original rigs with linear interpolation. Character motion uses mapped time. Word timing and voice energy use actual seconds.
4. [captions.py](captions.py) records manually spotted centisecond offsets for 210 words. Add offset / 100 to the line start. Each word ends at the next onset or the end of the line. The phrase is stable while the active index changes. Break intervals at the red boundaries even inside a word. Use #ff343b during [33.00, 34.89) and [47.90, 51.45), otherwise #ffda45. A color boundary can create two intervals for one token. The red mask's name uses its own static nameplate.
5. The [word table](words.csv) is the editable timing reference. [overlays.py](overlays.py) reuses the measured prefix width for the active word. [preview.py](preview.py) uses the same index in rich text. The MP4 carries the colored version. The [SRT](assets/Watch-the-Clock-2027.srt) has 82 readable plain-text phrases. Do not turn on another subtitle track over the burned-in copy.

## Sound recipe

The music starts with the established [project edit](../arg/assets/music.wav) and retains the supplied theme from 33.000. Effects start from the [prior physical track](../full75/assets/effects.wav). [mix.py](mix.py) adds staggered overlapping room tone, timing corrections and local foley, replaces the old control-room events, and rebuilds the final street. Keep the dialogue, music and effects at 48 kHz stereo. The separate meme stem is a solo listening aid. Adding it again would double the accents.

The five MP3s in [inputs](assets/inputs/) preserve the supplied audio streams with tags and artwork removed. Numerical IDs in [sound-cues.csv](sound-cues.csv) refer to the [same user-supplied MP3 collection](../bite/assets/library/) and its [index](../bite/library.csv). The three [visual notes](assets/brief/) document the two daylight fixes and the impact treatment. Check [manifest.csv](manifest.csv) before substituting a source.

| Audible target | Cue | Choice |
|---|---|---|
| 12.07 s | Vine boom | Protect the B of BOOM before the transient. |
| 14.17 s | Children cheering | Wait for the principal's final syllable. |
| 14.83 s | Same cheer at 130% speed and pitch | Shorter and higher to distinguish the babies before ignition. |
| 15.46 s | Vine boom | Twelve tubes launch together. |
| 22.36 and about 22.88 s | 0056, Wasted | Cut the initial impact and trailing metal from the same clip. Compress the pause to land inside the desaturated shot. |
| 47.23 s | 0015, anime wow | Let the rocket tips clear the garage. |
| 55.27 s | Alarm | Trim the leading 0.47 s of the file. Duck under “pressed it.” |
| 58.38 s | Slightly bass-boosted Vine boom | Reserve it for the first roof contact. |
| 60.95 s | Fahh | Begin on Earth leaving the mouth. Give the narrator the foreground again by 61.22. |

Cue table times are edit starts. Source in and out are in seconds. The slight difference from audible targets comes from the remaining attack lead. Convert each boundary to the nearest 48,000 × seconds / playback rate. Multiply by 10^(target dB / 20) divided by clip RMS. Fade in over 5 ms and out over 45 ms. For a signed pan p, use left gain min(1, 1 − p) and right gain min(1, 1 + p).

Calculate the dialogue envelope in 10 ms windows, clamp RMS / 0.058, take an eleven-window moving maximum and smooth with a Gaussian of width three windows. Interpolate to sample rate. Use 1.4 dB attenuation at full speech on the physical effects, plus up to 4 dB on the whole effects bus under the final question. Recover before the camera hit. The music follows a separate continuous gain curve. Measure the sum and apply the difference to −14 LUFS. Limit at 192 kHz with a 4 ms attack and 67 ms release, then return to 48 kHz. The [meter](sound-check.json) and [AAC check](audit.json) cover different stages.

## Scene, acting and camera

[record.py](record.py) assembles [Opening](../Opening.luau) at (8500, 130, −300) and looks for chapters here, under [red](../red/) and under [film](../film/). [adapt.py](adapt.py) retains identities, colors, third baby and crowd. [perform.py](perform.py) adds [cards](emotions.luau), [acting](actions.luau), [set dressing](stagecraft.luau), [rescue and countdown](encore.luau) and [night, dance and collapse](festival.luau) to the [director](director.luau).

- For a line of length D, land a second mood at 0.52D for an exclamation, 0.63D for a question and 0.58D otherwise. The override table can choose the actual word. [acting.csv](acting.csv) records the first choice. Shot-specific reactions take precedence. Smooth the RMS of each 1,600-sample stereo frame with weights 0.15, 0.55, 0.30, divide by 0.093 and clamp to one. Use it for nods, arms and jaw motion.
- For each accent of duration D and normalized time u use t − 0.82D sin(2πu) / (2π). The local derivative reaches 1.82 at the middle and returns the pose to its original endpoint. The separate piecewise rescue and countdown clocks can also change the local speed. The full movie stays at 30 fps.
- Set ClockTime to 0.09 after the base chapter updates. The exterior stays at night across the rewind. Give the street a warm key, blue fill and practical lamps. Light the character against the dark sky. Preserve bright interior tiles and chalkboard contrast.
- Keep both boys in the portrait frame during the rocket swing. For the mop, interpolate the viewer's hand from camera space to the handle, align the sleeve between those points and pull on the word “my.” The [pose notes](MOTION.md) include both original dances and face shapes.
- The closing sky text appears at 70.75–72.06 and again from 74.08. At camera distance d use visible height H = 2d tan(vertical FOV / 2). Set the first line width to 0.507H and the year to 0.36H. Leave the center for the dial and keep the jolt inside the phone crop.
- Start the two impacts at 74.015 and 74.122. Swap each building's intact facade for a lower floor and four independent upper strips. Give each cornice, window and strip a phase delay. Use a squared progress term for drop, drift and rotation, with a small sine lift at release. Fire cores, outer flames and smoke stay in the exposed rooms while debris falls. The shot is keyframed and repeatable on seek. No irreversible physics simulation is required.

## Capture and verification

The indexed driver expects an 838 × 812 live viewport. CLOCK_TITLE selects the approved edit window. CLOCK_CENTER is the viewport center within it, here 422,602. Each request uses a 12-bit frame ID and two guard signals in the left margin, outside the 456 × 812 portrait crop. Missing samples are requested again. The original pass recovered all 46 missed frames. The web inserts were re-recorded using `python live.py 302 377 5` and `python live.py 1244 1290 5`. Later layout segments override matching timestamps. The slower alternate capture is `python record.py render 0 2250`.

[check.py](check.py) flags suspect lighting flips and identical neighbors. [finish.py](finish.py) adds color, the gray Wasted bar, edge accents, sharpening, enlargement, labels and moving captions. Use H.264, CRF 18, BT.709, 4:2:0 and 256 kbps stereo AAC. [release.py](release.py) calls [qa.py](qa.py), makes the phone copy, decodes both streams, calculates checksums and measures the phone file at 12 Hz. The final sound trim was muxed without a second video encode. A full rebuild uses the final mix directly.

[audit.py](audit.py) verifies delivery hashes, source IDs, every word and the active color intervals. Check stem energy once per frame and the delivery in 3,750 windows of 20 ms. The silence threshold is −75 dBFS. For speech-to-effects comparisons, take the ratio of mean powers over 100 ms windows with speech above −35 dBFS and multiply its base-10 logarithm by ten. Projected heads only count above 1.8% height, within the crop and visible to the cast ray test. The close proxy is 30% or more of image height including the mask. These are production diagnostics. They do not measure audience attention.
