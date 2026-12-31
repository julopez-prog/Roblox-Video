# How to rebuild Watch the Clock

Use the whole checkout. The paths below are relative to this folder. Keep the earlier films in place because the new director reuses their models, rigs and recordings. No voice account or secret key is needed for a rebuild.

## 1 · Set up the shot

1. Use Windows with Studio, its local StudioMCP client, Python with Pillow, NumPy, soundfile, SciPy and OpenCV, plus FFmpeg and ffprobe on PATH. Use a full checkout with the WAV files. Typography uses Arial Black with Arial Bold as fallback. Set CLOCK_FONT to a local heavy sans-serif if needed.
2. Open the intended edit place. The client requires a single match for CLOCK_PLACE, defaulting to the approved place ID. To work elsewhere set that variable to the local place ID. Keep other scenes separate. STUDIO_MCP can override the path to the executable. Use a viewport at least as wide as 9:16, with the same vertical field of view and a visible, unobstructed camera.
3. Check Workspace for user edits. Loading replaces only a previous Clock75 folder tagged Clock75_v1. Save any manual work on that version before rebuilding. A different folder at that name stops the loader. Leave the approved older cuts intact.
4. Run the following from this directory. Skip the load if playing an imported copy. Capture and replay must use the camera at different times.

```powershell
python captions.py
python mix.py
python record.py load
python record.py stills 0 3.4 7.42 12.45 15.52 24.7 32.96 33 33.97 47.5 51.86 57.5 74.45
python export.py
python preview.py
python record.py render 0 2250
python finish.py
python release.py
```

The stills appear in work/check.jpg. Inspect at phone size. Capture uses edit quality 21, waits for the first pose to settle, and restores the earlier quality. An interrupted segment can resume at the first absent frame, e.g. `python record.py render 842 2250`. The stop number is exclusive. Archive stale layout logs before starting a different version. Keep work/ local. The release includes the resulting MP4s, scene, editable material and measurements. Raw temporary frame caches and Studio logs are disposable. Renderer, viewport size and fonts can affect a new run.

The original live session was captured in stages as the sets were completed. For partial builds, set CLOCK_PHASE before loading or building. Use opening for frames 0–301, school for 302–841 and complete for 842–2249. The school pass resumed at 429 for the star transition. Use complete for the model and all replays. The finished director includes the whole timeline. Minor differences in renderer state or earlier work-in-progress geometry are possible on a fresh capture.

## 2 · Build the set

[record.py](record.py) assembles the opening primitives, stage helper, school, palace, Red Mask cosmos, finale, Red Mask crowd and [director](director.luau) in that order. [adapt.py](adapt.py) adds the third baby, adjusts the palette and exposes the props the director animates. It patches the text in memory. The old files stay the same. The RBXM contains a single assembled Film module plus a posed snapshot. [export.py](export.py) serializes a clone, deserializes it and compares the source and descendant count before saving.

- Start at O = (3200, 130, −300) in studs. Work in coordinates relative to O. Keep the street at x = 0 and the tower dial near (1.74, 24, −50). The classroom, bathroom, office and garage live around x = 142, 213, 302 and 393. Keep the giant mouth on its own stage at x = 515. Space is high enough above the town to hide ground-level scenery.
- Keep ten recognizable neighbors. Reuse the first six as pupils. Rotate hair, headbands and shirt trim to differentiate silhouettes. Keep world lighting consistent within the location. A warm fill under the clock and a red side light allow the mask to eclipse the sky.
- The soot face gets one eyebrow. Each lens uses 18 edge marks. Three pale fracture marks distinguish the damaged lens. Switch from Oops to Yell at 0.18 s. Between 0.78 and 2.53 pull away, then lower the aim between 2.18 and 3.42. A red sneaker with four laces lands at 3.19. At 51.45, sample that same sequence again in compressed time.
- Block the slap before animating the reaction. Extend the viewer's hand from 7.03 to 7.42, hold for two hundredths and retract through 7.84. Begin Eric's recoil at 7.38. Lift his whole body 0.42 studs on the recovery. The sound lands at 7.40.
- Keep the rocket 1.78 times its normal size beside Eric. Put the two small eye discs on the moving rocket for the line about it watching the kid. Rotate the narrator's head up to 104 degrees and redirect the camera to the clock before following the rocket.

## 3 · Action, impact and timing formulas

Use seconds throughout. For frame i, t = i / 30. The last displayed sample is 2249 / 30. The next boundary is exactly 75.0. The requested 1.5× is an action direction inside that runtime. A uniform speed change would shorten the approved conversation.

| Use | Formula or setting |
| --- | --- |
| Linear progress | u = clamp((t − a) / (b − a), 0, 1) |
| Eased reach, turn or travel | s = u²(3 − 2u). Its speed peaks at 1.5 times the average speed halfway through the move. |
| Jump or kick | 4hu(1 − u) returns to the starting height at b. Use h = 0.75 for the class camera kick and 1 for the President's jump. |
| Reused action | source = sourceStart + sourceDuration × u. A 1.5× starting point means allocating two thirds of the source duration. Match impacts to speech, then adjust the ends. The shop uses 2.78 / 1.78 ≈ 1.56×. The flinch uses 1.30 / 0.91 ≈ 1.43×. Hold the countdown in real time. |
| Camera | Look from the camera position at the current action, then apply local roll. Interpolate the whole CFrame into close emphasis and return to the moving base camera. |
| Clock | Apply angle θ to the minute hand and θ / 12 to the hour hand. Rewind 650 degrees over 1.32 seconds. Take the last six degrees off the dial from 66 to 68.45. |
| Ceiling | 9 × 5 tiles. For time d = max(0, t − 12.01 − 0.012 × abs(vx)), add (vx d, max(−12.73, vy d − 15.9d²), vz d). Start each tile with a different spin. Fade debris between d = 0.37 and 1.18. |
| Ten stars | Rotate five neon points in 72° increments around each gold disk. Spread centers by 1.19 studs, arch them with a cosine, then bring them toward the lens from 13.90 to 14.36. |
| Bathroom | Two sides × six tubes. Number the racks. Launch all on u = (t − 15.43) / 0.55 clamped to [0,1]. Rise 16u². Offset a second copy behind each rack to suggest a mirror. Stagger the aerial bursts by 0.06 s across each side. |
| Mask | At frame 990, animate eight separate three-segment chains. Stagger their grip by 0.048 s. Complete the approach over 0.88 s. Keep both eye centers legible after grading. |
| Catch | Hide the old dial at 72.18. Let v progress linearly to 73.67. Interpolate toward the mop tip and add height 14v(1 − v). That gives a 3.5-stud rise above the straight path at midpoint. Rotate one revolution and settle the camera with the falling dial. |

## 4 · Voice, music and effects

[Timestamps](lines.txt) contain start, exclusive end, speaker and text separated by vertical bars. [Take intervals](takes.json) point to the selected dry recordings. Sound supplied new performances for MC, Aria, James, President, teacher, principal and class. The narrator continues the established voice. Eric and the spider use the earlier [performance library](../film/assets/). The second takes for President, principal and class are the selects.

1. Work at 48,000 samples per second in stereo. Trim near each measured take. Detect the active region above 0.0045, keep 1,350 leading and 2,430 trailing samples where available. Put each line at round(48,000 × start).
2. Raise MC by one semitone. The rate multiplier is 2^(semitones/12), about 1.05946. Eric uses +0.55 and Aria +0.42. Tempo compensation = trimmed seconds / target seconds / multiplier. Pitch and timing are separate controls.
3. High-pass at 82 Hz, scale by 10^(−21.3/20) divided by RMS, soften peaks with 0.6 tanh(x/0.6), and taper edges over 8 ms. Give the spider three short echoes at 85 ms intervals with gains 0.32^j. Stack five shifted copies behind the class at 18 ms offsets.
4. Build effects from [street and opening foley](../assets/), [story foley and cosmos](../film/assets/) and the new class cheer. Stagger six cheers by 24 ms, alternate stereo sides, and vary the playback rates. [mix.py](mix.py) contains every edit point, pan, rate, reverse flag and level. Keep the effect busiest between lines.
5. The opening starts dry. Use the project's instrumental on the rewind. Start the darker score at sample 1,584,000. Gate the effects and score from 51.41 to 51.89, with the first voice returning at 51.81. Let the countdown, tower crash and catch have distinct attacks.
6. Sum stems in floating point. Measure integrated loudness, apply gain in dB equal to −15 minus the measurement, oversample to 192 kHz, limit at 0.804 with 4 ms attack and 67 ms release, and return to 48 kHz, 24-bit PCM. Measure the encoded track separately.

## 5 · Finish and verification

The 9:16 crop is centered using round((width − height × 9/16) / 2) on each side. During creature sequences, isolate dominant red with weight clamp((R − max(G,B) − 30) / 130, 0, 1). Reduce red by up to 18%. Restrict the vignette, grain and every-third-row texture to featured mask shots. Apply unsharp masking at radius 1.03, amount 58%, threshold 4 before Lanczos scaling. Draw the type afterward. [overlays.py](overlays.py) contains the role colors, hit accents and type fitting. The SRT carries spoken words only.

[finish.py](finish.py) checks script coverage and cue overlap, then writes H.264, BT.709, 4:2:0 at CRF 18 with a 9.2 Mbps ceiling and AAC at 256 kbps. [release.py](release.py) runs [qa.py](qa.py), makes the 720 × 1280 phone version, checks both decodes and runs the [same visual detector](../../../analysis/town70/visual.py) as the reference study. [preview.py](preview.py) uses a monotonic clock and a scheduled lead-in for the local WAV. The live captions are temporary Studio surfaces. The final caption renderer is in the MP4 pipeline.
