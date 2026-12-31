# How to replay and rebuild Watch the Clock

[Finished episode](README.md) · [Source scene](assets/ClockBite.rbxm) · [Full directing rules](../../../context/RULEBOOK.md) · [Sound and camera evidence](../../../analysis/clock-cues/)

## Replay an existing build

Keep the repository together. The live scene is `Workspace.ClockBite.Film`, a ModuleScript in the approved edit place. The archive opens as a model in Studio. If loading it into a fresh place, insert the model once, keep its ClockBite name, confirm Edit mode and set CLOCK_PLACE to the intended place ID. Keep only that intended edit place with that ID open. The launcher will stop on an ambiguous match. Importing an extra copy into the existing live set will give two identically named folders.

From the folder containing this file, run `python preview.py` for the complete performance. The player drives the visible Studio camera, draws temporary captions and role badges and plays a PCM copy of the stereo master locally. A future viewer of just the model gets the set and animation code. The MP4 is the portable synchronized version. The player waits on an absolute clock and can skip samples when Studio is busy. In this session it made 3,144 pose calls with the first red limb at 33.011 s. The rendered video uses exactly 2,250 indexed poses. The replay stops at 33.96 s for inspection.

For a single pose in the Studio command bar use `require(workspace.ClockBite.Film).frame(70.18)`. Replace 70.18 with 0.25 for guilt, 1.35 for the tooth, 6.75 for Eric, 22.65 for the KO, 33.96 for the mask, 45.58 for the torn notice, 59.37 for launch, 72.72 for Aria or 74.90 for the airborne view. The exported model initially shows a baked street. The first explicit module run exchanges its marked snapshot for the driven set. The camera and lighting follow the selected shot.

## A rebuild from source

Use Windows, Studio with StudioMCP, FFmpeg and ffprobe on PATH, Python 3.12 and the [recorded Python dependencies](requirements.txt). The build used FFmpeg 8.1.2. Text uses the local Arial Black or Arial Bold font, configurable through CLOCK_FONT. Run commands in this folder. Check the edit place first. Work from a copy if the current generated folder contains any manual changes. The loader only replaces the matching generated folder tagged ClockBite_v1. The older ClockARG and Clock75 scenes are independent.

```powershell
python -m pip install -r requirements.txt
python captions.py
python voice.py
python mix.py
python record.py check 0.2 1.3 6.76 11.48 16.8 22.63 33.96 45.68 52.3 59.46 69.41 70.18 72.64 73.72 74.6 74.93
python export.py
python preview.py
```

1. **Dialogue and text.** [lines.txt](lines.txt) has 53 rows. Row 19 reserves the stunned look. The 52 spoken rows produce 205 whitespace-delimited words. [captions.py](captions.py) splits them into 70 phrases. The spoken script in [script.txt](script.txt) and subtitle words must agree after normalizing punctuation. The finishing pass checks non-overlap and builds the SRT.
2. **Performances.** [narration.json](narration.json) and [ending.json](ending.json) retain the prompts for each line and the recording times. The MC performances were made with Sound, with the ending a continuation of the same voice. Preserve the recorded WAVs to reproduce the performance. [voice.py](voice.py) uses the new take for rows 45 and 50–53, retains the original dodge and tower reads for 48–49 and trims the three counts separately. Other voices come from [the supporting cast](../full75/assets/dialogue.wav). Replace the class onset with the isolated class take. For MC, pitch factor is 2 raised to (1.26 / 12). Tempo is max(0.89, input frames / target frames / pitch factor). Trim leading room, keep consonants and apply short fades. Line-specific RMS, soft limiting and performance directions make the confession, indignation, whisper and warning sound different.
3. **Stage.** [record.py](record.py) takes the character and town builders from [Opening](../Opening.luau) at a new origin of (6500, 130, −300). It looks for scene chapters locally, then under [red](../red/) and [film](../film/). [adapt.py](adapt.py) supplies the stock crowd, third baby, costume colors and reporter references. [perform.py](perform.py) injects [stage dressing](stagecraft.luau), [new expressions](expressions.luau), [actor motion](actions.luau) and [the finish](encore.luau) into [the director](director.luau). Rebuilding this folder does not require rewriting earlier films.
4. **Expressions.** Start with the first mood in [acting.csv](acting.csv). Land at 52% of an exclamation, 63% of a question or 58% of a statement unless there is a specific performance override. A listener's authored reaction can override the speaker cue. Base delegates acting to the shot. These are directed expressions. The audio envelope adds motion without guessing sentiment. Split stereo dialogue into 1,600 samples per channel per frame. Take RMS, convolve with (0.15, 0.55, 0.30), divide by 0.093 and clamp to [0,1]. Apply that value to nods, arm lifts and the jaw. Keep the prop hand fixed when the grip matters. The face card sits 0.699 studs from its head pivot. Attach it before changing visibility.
5. **Local speed.** In each selected action interval of length D, let u = (t − start) / D. The action clock reads t − 0.82 D sin(2πu) / (2π). Its derivative peaks at 1.82 midway through the action. Both endpoints and the midpoint align with the old action. The late countdown also has a separate piecewise remap in [encore.luau](encore.luau). Thus the 1.82 multiplier describes the local accent. It is not a uniform change to the MP4 speed. Dialogue and the lens strike stay on the actual 75-second clock.
6. **Lighting and camera.** Pull back far enough to reveal upper incisors, lower teeth, droplets, the wedged tower and the shoe. Let a pointing hand or head lead the camera. Reserve the hardest turn for the collision. To check each frame, project actor heads into the central portrait crop, reject projections smaller than 1.8% of height or clipped by its sides and ray-check against cast geometry. Count at least two eligible heads as a group. The close proxy accepts a head or visible creature mask at least 30% of frame height. Geometry can overcount a head hidden behind a non-character prop. Screen percentages are diagnostics.

## Directing the last 17 seconds

| Real time | Pose or sound to match | Construction |
|---|---|---|
| 58.48–60.24 | The shoe and trapped clock reappear. Three missiles burst into the palate. | Reuse the tongue pose and shoe at 1.45. Clone the three marked cartoon missiles at 31% scale. Move each by 0.34d + 0.66d² along its local trajectory. Strike at 59.770, 59.837 and 59.917 s. Tilt up from below the tips. Keep the brightest portion of the whistle clear of the word “missiles.” |
| 60.24–63.80 | The sneeze leaves Earth in orbit. James refuses the cleanup. | Match the last indoor burst to the exterior recoil. Keep James and his mop moving as one unit. |
| 63.80–69.05 | Next New Year's, three counts, Eric, duck, strike. | Map the original count at 66–68.48 onto 64.82–66.12. The old strike at 72.18 now lands at 69.05. Frame the top of the tower before it loses the dial. |
| 69.05–70.52 | Ten appears. The principal scores. James catches. | Interpolate the dial toward the mop tip, add 14v(1−v) studs of lift and rotate one revolution. Attach to the mop at an offset of 6.87 studs. Compress the handle on contact at 70.18. Bring up the cheer at 70.32. |
| 70.52–72.74 | The camera follows rockets up and back to the shops. | Schedule 23 high bursts and 15 lower bursts across the frontages. Alternate sides and phase actors individually. Cap the extra foreground light so the clock stays readable. |
| 72.16–74.61 | Aria steps into the shot. The fuse dips. The crowd splits and the rocket returns. | Tilt the purple rocket toward the back row. Delay each runner according to their row. Send 16 bursts out across the pavement. On the return path use 0.24u + 0.76u³ so it grows fastest near the lens. The tick at 74.57 and KO answer the two earlier impacts. |
| 74.61–75.00 | Camera knocked up into the sky. | Climb 12.3 studs while pitching up and banking toward 66 degrees. End amid 18 high bursts. The 72 scheduled finale bursts overlap and several are only partially visible. The last frame is at 74.9667. |

## Sound recipe

The [original music edit](../arg/assets/music.wav) includes the provided theme starting at 33 s. [mix.py](mix.py) uses the music file directly and automates gain around dialogue. Its effects start from [the earlier effects](../full75/assets/effects.wav) with location ambience, extra launches, foley and a retimed closing section. The recent [placements](sound-cues.csv) are in seconds, source in inclusive and out exclusive. Adjust pan from −1 left to +1 right. RMS gain multiplies the selected stereo signal by 10 raised to (target dB / 20) divided by its RMS. Use a 5 ms entrance and 45 ms tail for the meme clips.

Each 10 ms speech-energy sample feeds an eleven-window maximum, gaussian smoothing and interpolation to sample rate. The effect gain follows −1.4 times the resulting envelope in dB. The music has its own timed gain points. [meme-cues.wav](assets/meme-cues.wav) is a solo check. It is already in [effects.wav](assets/effects.wav). Sum only dialogue, effects and music. Meter before applying the gain to target −14 LUFS. Limit at 192 kHz with 4 ms attack and 67 ms release, then return to 48 kHz. Check both raw stems and the actual AAC. [Audit and formulas](../../../analysis/clock-cues/)

The numbered MP3s preserve the supplied audio streams with cover art and metadata removed. To recreate the folder from the authorized source export, use `python library.py "path-to-MP3-directory"`. This is optional. Compare library hashes before using a newly numbered playlist. Keep the index with the files. The 70 web examples have their own [catalog notes](../../../analysis/clock-cues/clips.csv).

## Capturing and verifying the release

Run only one camera driver at a time. The indexed Windows pass expects the visible 838 × 812 viewport. Set CLOCK_TITLE for the exact edit window and CLOCK_CENTER for the viewport center inside it. The tested layout used 422,602. The encoder takes the central 456 × 812 crop. A temporary 12-bit index strip sits outside the crop. [live.py](live.py) checks the two guards and colors, writes only the requested indexes and retries misses. The slower StudioMCP path is `python record.py render 0 2250`.

```powershell
python live.py 0 2250 4
python check.py
python finish.py
python release.py
python ../../../analysis/clock-cues/measure.py
python ../../../analysis/clock-cues/mixcheck.py
```

This release reused the first pass through frame 1751 and re-recorded 1752–2249 live after changing the rescue and finale. The command for this partial pass is `python live.py 1752 2250 4`. Capture logs are read by starting index, later starts replacing earlier rows. Start a fresh work folder for a completely new film. Keep raw captures and private service state local. If one lighting sample is suspect, inspect both neighbors in the contact sheet. In this release frame 2238 is the striped rocket covering the lens. Replacing it would remove the impact.

[finish.py](finish.py) reduces opening chroma, lifts the shadows, grades reds on the creature, sharpens and enlarges the viewport and then draws names, highlights and caption outlines. The desktop master uses H.264 CRF 18, 4:2:0, BT.709 and 256 kbps AAC stereo. [release.py](release.py) decodes the file, builds the phone copy, checks stream lengths, generates review boards and applies the same visual detector as the 70-post study. [export.py](export.py) serializes only a clone of the marked production and verifies the module source and descendant count after deserialization. Hashes can change across Studio lighting versions and encoding builds. Judge fresh captures by pose, continuity, audio and stream checks.
