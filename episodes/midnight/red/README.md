# Watch the Clock · Red Mask

[Watch the 27-second cut](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/red/assets/Watch-the-Clock-Red.mp4) · [Phone copy](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/red/assets/Watch-the-Clock-Red-Phone.mp4) · [Caption file](assets/Watch-the-Clock-Red.srt) · [Edit model](assets/ClockRed.rbxm) · [Script](script.txt)

The fireworks ban is back. The clock gives Eric two chances to say the same thing. The first time his friend takes the hit. The second time Big Ben does.

![Thirty-five checkpoints from the finished portrait export](assets/storyboard.jpg)

## Revision notes

The director asked for a 2.5–5× pace increase, crowds in the square and classroom, the mask in the supplied still, a musical entrance, 44% group framing and 13% close-ups. The original [69-second film](../film/) remains available.

I checked the title, 64-second runtime and one-second visual previews of [GoLuB’s reference](https://www.youtube.com/watch?v=3PsGhEHfYdk). The first seconds switch between the staring face, a distorted silhouette and a wider mouth. The sequence around 0:32–0:44 alternates dark red faces, repetition and a much brighter open mouth. These observations are from the preview strip. No source audio or frames were imported. The director's supplied mask still guided the geometry. Raised seams cross a deep red shell. Dark concentric sockets frame tiny pupils, with two trails under the eyes. The wide mouth opens just after the moon slips away. The camera pushes into the stare again before the whisper.

[Ten neighbors](crowd.luau) appear in the square. Six fill the desks alongside the two leads, teacher and principal. Their hands go up on the burst. The shop has a clear approach for the camera. [The edit](director.luau) keeps the original warning and its callback, shortens the narration and uses a clock match to mark the next year.

| Time | Action |
|---|---|
| 0–2.20 | The witness opens his eyes, the camera pulls back and the ban fills the square. |
| 2.20–4.27 | A classroom rocket gets a ten. The babies count down. |
| 4.27–8.73 | Eric's warning, impact, signature and red button. |
| 8.73–12.94 | The legs close on the moon. The witness asks for the missing defense. |
| 12.94–17.73 | The shop catches fire. The garage opens. The barrage enrages the mask and Earth disappears. |
| 17.73–22.96 | The score falls away for the whisper. The president fires his rockets and Earth returns. |
| 22.96–27 | The clock changes. Eric repeats himself. Big Ben takes the hit. |

## Sound

The score is an original [Sound instrumental](assets/redminute.wav). A clock pulse, plucked strings, bass and organ lead into a hushed punchline. The [music stem](assets/score.wav) includes a lower take made from that recording. No YouTube theme is present. [Dialogue](assets/dialogue.wav) uses phrase edits from the [original performance](../film/assets/dialogue.wav). [Effects](assets/effects.wav) were cued from the [original film](../film/assets/) and [opening](../assets/). [Mix](assets/mix.wav) is 48 kHz stereo. [Mix source](mix.py) keeps the score independent so a supplied replacement can be conformed later.

## Replay

Use **Untitled Experience → Workspace → ClockRed → Film**. The local original and opening have separate folders. On a fresh copy import [ClockRed.rbxm](assets/ClockRed.rbxm) into Workspace, check the selected edit place and follow the [Windows tool notes](../../../TOOLS.md). In this directory, run `python preview.py` for a single live editor replay with local audio and temporary captions. The exported model by itself is silent. The MP4 includes final grading, phrase typography, Eric's name, time labels and countdown. The Studio camera ends on the mask.

To inspect a single pose from the Studio edit command bar, use seconds from the new timeline.

```lua
require(workspace.ClockRed.Film).frame(16.2)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
```

## Rebuild

The [capture driver](record.py) loads the shared [opening](../Opening.luau), stage, school, office and tower from the [full film](../film/) alongside this cut's [space set](cosmos.luau), [crowd](crowd.luau) and [director](director.luau). It only replaces a ClockRed folder marked ClockRed_v1. Back up any manual edits before regeneration. The street origin is (1600, 130, −300). Capture uses a centered 456 × 812 crop in the live Studio viewport. The finishing pass sharpens and scales the image to 1080 × 1920, then draws the captions. Render range ends are exclusive. Run from this directory with the correct place visible.

```powershell
python record.py check 0 1.2 3.2 4.4 6.71 10.34 13.2 16.3 18.7 25.6
python record.py render 0 810
python export.py
python mix.py
python finish.py
python qa.py
ffmpeg -i assets/Watch-the-Clock-Red.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset fast -crf 20 -c:a copy -movflags +faststart assets/Watch-the-Clock-Red-Phone.mp4
```

## Verification

- Both video exports passed a full decode. The master contains 810 Studio captures at 30 fps and 37 caption cues matched to the script. The original and new runtimes measure 69 and 27 seconds, a 2.56× change. Median detected shot length fell from 4.33 to 1.67 seconds. Median global motion rose from .048 to .133 picture widths per second. [Render measurements](../../../analysis/renders.csv) and [motion samples](../../../analysis/Watch-the-Clock-Red-motion.csv) include audio levels and timing.
- [Framing measurements](framing.csv) found at least two avatars in 357 frames (44.07%). Counts require a head center inside the portrait frame with a horizontal margin, a minimum height of 1.8% and a center ray free of other cast members. Scenery and partial occlusions can affect this estimate.
- A close-up means a projected head height of at least 30% of picture height. 51 avatar frames and 54 mask frames qualify, giving 105 total (12.96%). The mask is a separate subject for close-ups. Group counts use people only.
- The [first three seconds](assets/first-three-seconds.jpg), scene changes, exported audio and live Studio captions were reviewed. The model passed a Studio serialization round trip. Neither the place nor the assets were published to Roblox.
