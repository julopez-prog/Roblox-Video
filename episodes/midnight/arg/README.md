# Watch the Clock · ARG SPIDERMAN

[Watch the vertical film](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/arg/assets/Watch-the-Clock-ARG.mp4) · [Phone copy](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/arg/assets/Watch-the-Clock-ARG-Phone.mp4) · [Studio model](assets/ClockARG.rbxm) · [Captions](assets/Watch-the-Clock-ARG.srt) · [Script](lines.txt) · [Recipe](RECIPES.md)

Eric warns you twice. Pay attention to the rocket's eyes the first time and the narrator's knees the second time.

![Selected frames from the movie](assets/storyboard.jpg)

## Changes from the first 75-second version

The director asked for a faster performance and varied cutting while preserving the story. This revision keeps [the approved spoken lines](../full75/lines.txt) and 75-second runtime. The new scene is **Workspace → ClockARG → Film** in Untitled Experience. The earlier **Clock75** scene is separate.

- The camera travels through the opening face and shoe reveal. It then switches between street-level views, a classroom two-shot, the principal's reaction, cheering babies, the tracking rocket, a two-shot on the clock gallery and the overhead button.
- New side-eye, deadpan and toothy expressions join the earlier cards. Dialogue timing controls the change from the opening expression to the end of each line. Speaker emphasis follows the recorded voice. Other characters use separate reaction timings.
- The creature's name is **ARG SPIDERMAN**. At 33.000 the first red limb and the supplied song arrive together. The camera stays through a second lunge. Moving pupils, a blink and a voice-driven mouth follow the joke into orbit.
- Music and ambience continue through the swallow. Ducking makes room for the narration and the creature. The firework effects, swishes, crowd and comic hits are layered over a continuous location bed. [Music](assets/music.wav) · [Effects](assets/effects.wav) · [Dialogue](../full75/assets/dialogue.wav) · [Final mix](assets/mix.wav)
- The music edit uses the project's [Red Minute](../red/assets/redminute.wav) and the supplied MP3. The edit uses the first 42 seconds of that upload. The raw download and unrelated material from the linked playlist are outside the release.

## Replay

Keep Untitled Experience visible in edit mode. Use `python preview.py` here to play the authored scene, local WAV and temporary captions together. The Studio model contains the geometry, performance data and animation code. For a fresh copy import it into Workspace and target that place. To inspect the lunge without audio in the command bar, run the following.

```lua
require(workspace.ClockARG.Film).frame(34.26)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
```

The rendered MP4s include the final color, typography and stereo sound. The portrait image is upscaled from a central 456 × 812 Studio viewport crop. Captions are drawn at 1080 × 1920. No Roblox audio upload or cloud publication is required.

## Release measurements

| Check | Original 75-second edit | ARG SPIDERMAN |
| --- | ---: | ---: |
| Detected shot changes | 25 | 41 |
| Median detected hold | 2.75 s | 1.125 s |
| Median apparent motion in frame widths per second | 0.06689 | 0.16892 |
| Samples above the study's motion threshold | 65.79% | 94.06% |
| Two or more projected avatar heads | 44.00% | 45.20% |
| Avatar or mask close-up | 13.24% | 13.64% |
| First entrance of the creature | 1.20 s | 1.89 s |
| Encoded integrated loudness | −15.11 LUFS | −14.17 LUFS |

Both videos were measured with the [same detector](../../../analysis/town70/visual.py). At 12 samples per second a large camera move can register as a transition, and a matched cut can go uncounted. [Earlier measurements](../full75/measurement.json) · [Revised measurements](measurement.json) · [Head projection log](framing.csv).

Both new encodes decoded successfully with 2,250 frames at 30 fps and 75.000 seconds of stereo sound. The final mix measured −1.68 dBTP. All 2,249 adjacent image pairs showed a difference in both the [viewport review](continuity.json) and [encoded master check](motion-check.json). A frame difference measures image change, not every individual limb. Each music and effects window had signal above −75 dBFS. [Stem levels](sound-check.json) · [File hashes and stream details](delivery.json).

The local Studio playback completed 3,375 camera updates. The first visible red limb appeared at 33.013 seconds in that live run. The exported reveal is frame 990 at 33.000. The clip ends with the scorecard and James holding the dial. The temporary HUD and recording strip were removed after playback.
