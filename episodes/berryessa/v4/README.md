# Why Can’t This Giant Drain Empty the Lake? · V4

**[Watch the full 45 seconds](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/berryessa/v4/assets/Giant-Drain-V4.mp4)** · [Roblox Studio place](assets/GiantDrainV4.rbxlx) · [Editable model](assets/GiantDrainV4.rbxm) · [Clean picture](assets/V4-Clean.mp4) · [Stereo mix](assets/mix.wav) · [Subtitles](assets/Giant-Drain-V4.srt)

Maya bets she can get Pip to the bottom. She marks the lip of a high drain, drops in her rubber duck and opens the gate. The camera stays with both of them as the water slows. Pip stops above the checkered flag. Maya leans over to check, then throws her hands up. Water below the entrance can no longer spill into that pipe.

![Maya marks the lip and drops in Pip. The model drains, Pip stops short of the flag, and Maya reacts.](assets/experiment.jpg)

[Full board](assets/board.jpg) · [Opening](assets/first-three.jpg) · [Camera cuts](assets/handoffs.jpg) · [Timed script](script.txt) · [Word cues](words.csv) · [Rebuild guide](RECIPES.md) · [Asset hashes](manifest.csv) · [Audit](audit.json) · [Rulebook](../../../context/retention/ENGINEERING.md)

## The cut

| Time in seconds | What to watch |
|---|---|
| 0–2.80 | The waterfall stops. The same camera still shows a full lake and a floating toy. |
| 2.80–8.86 | Maya predicts the result. A yellow line traces the pipe height before she releases Pip. |
| 8.86–14.79 | Underwater view, a 72-foot mouth and a cutaway establish how high the inlet sits. |
| 14.79–21.10 | Follow the blue marker over the rim, down the shaft, around the bend and into the split stream. |
| 21.10–34.07 | The flag fills the frame. Pull back, open the gate, follow the level and watch Maya check her prediction. The narrator explains why the level stops while the pipe is still visible. |
| 34.07–41 | A plugged bathtub fills. Its upper overflow carries the excess. The lake, model and tub share the screen. |
| 41–45 | The duck still floats in the lake. Maya concedes. The opening camera returns for the loop. |

## What changed after the [V3 review](../v3/review/)

| Check | V3 | V4 |
|---|---:|---:|
| Falling tank frames with the experiment on screen | 0 of 74 | 120 of 120 |
| First word cue for “rim” | 25.07 s | 6.45 s |
| Workshop view time | 9.8 s | 20.9 s |
| Blue marker shift at the shaft cut, 360 × 640 | 139 px | 0.24 px |
| Blue marker shift at the creek cut, 360 × 640 | 286 px | 7.4 px |
| Hard picture changes | 17 | 14 |
| Stereo level change across main crossing | −1.51 dB | −4.34 dB |
| Delay from crossing to drip | 1.37 s | 0.25 s |

V4 holds the lab from frame 633 through 1022. The camera is fixed from 22.94 to 31.56 seconds. The model surface travels 63.48 projected pixels at a 640-pixel screen height while the mark stays fixed. The level crosses at 27.90, a final drip sounds at 28.15, then the narrator says “Stopped!” The film uses 41 caption phrases and 110 individually timed words. The shot and phrase boundaries are independent.

[audit.py](audit.py) decoded 1,350 frames. The result was 45.00 seconds at 30 fps with a stereo 48 kHz track, −15.3 LUFS integrated and −1.6 dBTP. The 14 detected picture changes agree with the cut list. No black frames or adjacent duplicates were detected at 54 × 96. The yellow mark and check pattern passed the image check in all 120 samples within the falling interval. The matching [pose log](framing.csv) records the camera, Pip and two height references. The changes in sound compare stereo RMS in adjacent one-second windows. None of these measurements predicts viewer retention.

## Scope of the illustration

The [Bureau of Reclamation’s project description](https://www.usbr.gov/projects/index.php?id=186) is the basis for the entrance diameter, approximate drop and turn toward Putah Creek. This is an explanation of one high spillway. Other outlets and processes can lower a reservoir. The model's gate starts the bench test. The reservoir animation compresses time, omits most of the tunnel and magnifies Pip. Water uses deforming meshes, prescribed flow curves, time-delayed sheets, foam and spray. The rocks and paths are illustrative. The animation cannot calculate real discharge or a safe path near a spillway.

The live Studio capture is a 456 × 812 portrait crop, upscaled before adding 1080 × 1920 graphics. Studio playback uses a local audio companion. The standalone MP4 includes the graphics and soundtrack. No public Roblox or social-media release was made.
