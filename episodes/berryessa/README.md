# Why Can't This Giant Drain Empty the Lake?

**[V2 with Maya and Pip](v2/)** includes the visible shutoff, accelerating tracer, plugged bathtub and revised sound mix. This page preserves the first cut and its measurements.

[Watch the 45-second film](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/berryessa/assets/Giant-Drain.mp4) · [Roblox Studio place](assets/LakeBerryessa.rbxlx) · [Importable model](assets/LakeBerryessa.rbxm) · [Clean video](assets/Lake-Clean.mp4) · [Stereo mix](assets/mix.wav) · [Subtitles](assets/Lake-Berryessa.srt)

![From the overhead spillway, through the cutaway and back via the bathtub](assets/board.jpg)

[Editorial review against five openings](review/) · [View and engagement comparisons](review/cohorts.csv) · [Phone-size waterline check](review/rim.jpg)

## How the film answers the question

The inlet of the morning glory spillway sits high in Lake Berryessa. As long as the reservoir surface is higher than the rim, the surplus can spill through. Below it, gravity can carry away the water already inside the pipe, but the lake cannot feed this opening. Other outlets and withdrawals can still lower the lake. The final bathtub shot makes that distinction visible. A bathtub can drain through its bottom plug even after the high overflow has stopped.

The Bureau of Reclamation gives the surface diameter as 72 feet, the vertical drop as about 200 feet, the narrow diameter as 28 feet and the change of direction as 90 degrees. The discharge goes to Putah Creek. The 440-foot figure in the project documentation describes the elevation of the lip, not the depth of the lake. [Solano Project](https://www.usbr.gov/projects/index.php?id=186) · [Lake Berryessa facts](https://www.usbr.gov/mp/ccao/berryessa/vsp/facts.html)

## The first ten seconds

[Original pilot](../../analysis/engineering-mysteries/IDEAS.md) · [Retention rulebook](../../context/retention/) · [Opening at quarter-second intervals](assets/first-three.jpg) · [Cover frame](assets/cover.jpg)

The cover and the opening both ask why a lake can keep its water with a giant hole in it. The waterfall starts in motion. The gold ring closes as the voice says “drain.” By four seconds the 72-foot measurement and the truck on the road establish scale. The camera dives and cuts through the lip at 9.60 seconds to reveal where the water enters. The question and its visible evidence take the place of a character introduction for this engineering episode.

The extra question “See that blue dot?” connects the change of viewpoint to the tracer. Keep it visible during the descent by moving the subtitles up. “Before the rain” marks the reset. The duck and the round overflow then lead back into the opening.

The [release tracker](../../context/retention/checkpoints.csv) is for real platform data. Check retention at two and ten seconds after 10, 24 and 72 hours. This edit has no published retention result. Do not treat the earlier Roblox story's audience as an engineering control group.

## Files and review

| Asset | Purpose |
|---|---|
| [Live Studio monitor](assets/monitor.jpg) and [place](assets/LakeBerryessa.rbxlx) | The monitor uses temporary labels, captions and the local WAV. The place opens in Edit mode. |
| [Camera](camera.luau), [lake](scene.luau), [cutaway](section.luau) | Original procedural geometry, motion, lights and camera. The Film ModuleScript embeds all three. |
| [Script](script.txt), [word cues](words.csv), [projection data](framing.csv) | Narration chunks, highlighted words and screen-space coordinates for the measurement lines. |
| [Narration](assets/narrator.wav), [music](assets/music.wav), [water](assets/water.wav) | Original Sound takes. The waterfall and creek sounds are generated sound design. |
| [Voice](assets/dialogue.wav), [music bed](assets/score.wav), [effects](assets/effects.wav) | Processed stereo stems before master normalization. |
| [Rebuild notes](RECIPES.md), [checks](audit.json), [asset inventory](manifest.csv) | How to replay the camera, rebuild the picture, reproduce the mix and verify every asset. |

The master contains 1,350 frames of 1080 × 1920 H.264 at 30 fps. Studio supplied a 456 × 812 central crop. The final pass enlarged it and drew fresh titles at delivery resolution. The clean plate preserves the source dimensions without sound or titles. The live replay completed 2,579 viewport updates in 45 seconds on the production machine. The exported film runs at a fixed rate independent of the replay speed.

The visual review caught floating trees, hot highlights, an obstructed opening and a caption conflict on the plunge. The final pass corrected those and followed the trace through the elbow. Four large picture changes align with the intended cuts. The mix measured −14.9 LUFS integrated and −1.6 dBTP. No adjacent duplicate frames at the test resolution, black frames or silent 100 ms windows were detected. The episode is a stylized explanatory model. Its water behavior and scenic details are described in the rebuild notes.
