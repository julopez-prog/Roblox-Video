# Watch the Clock · 75 seconds

[Play the film](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/full75/assets/Watch-the-Clock-75.mp4) · [Phone version](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/full75/assets/Watch-the-Clock-75-Phone.mp4) · [Studio model](assets/Clock75.rbxm) · [Subtitles](assets/Watch-the-Clock-75.srt) · [Mix](assets/mix.wav)

In this town, the kid who banned fireworks has to explain why your sneaker is on a tongue. Eric gives you exactly the same warning twice. Watch who ducks the second time.

[Spoken script](script.txt) · [Timed dialogue by speaker](lines.txt) · [Shot and sound recipes](RECIPES.md) · [Series rulebook](../../../context/RULEBOOK.md) · [Reference measurements](../../../analysis/town70/) · [First three seconds](assets/first-three-seconds.jpg)

![Frames from the delivered film](assets/storyboard.jpg)

## The approved edit

The director revised the [review draft](../75s/) before production. Keep the new hand slap, ten-star classroom transition, James and the falling ceiling tile, the interrupted President, Aria's count and the returning mop. End on the catch. The earlier audience vote has been retired. The unnamed narrator speaks directly to the person wearing the red sneaker.

| Film time | What the audience sees and hears |
| --- | --- |
| 0–4 | Soot, one missing eyebrow and one cracked lens. His eyes widen. The view opens to your shoe. |
| 4–10.07 | The tower rewinds. Eric waves. Your hand gets a little too close. Thirteen firework bursts chase the lens up the street. |
| 10.07–14.36 | Five plus five? A chorus answers with an explosion. Ceiling panels scatter. The principal grades it and the stars carry us out. |
| 14.36–18.90 | Two racks of six, three cheering babies and two mirror panels. James takes a ceiling tile on his mop. |
| 18.90–22.94 | Eric warns you. The narrator looks up. The little eyes on Eric's rocket look the other way. |
| 22.94–28.05 | The President nearly hits the red button. The narrator barges in and demands a permanent ban. A coffee mug covers the evidence. |
| 28.05–33 | Next December. Clock pins, brass bell and a question from Aria. Count the hands. |
| 33–37.77 | First red limb, eight hands, the mask and the low score. The President reminds us who banned the defense system. |
| 37.77–43.25 | The neighbors pair off. James pokes the leg. You grab his mop. The shuttered fireworks shop catches fire. |
| 43.25–48.13 | The flinch gives Aria an idea. Watch the door under the words NOTHING HERE. Forty thousand is the population in the joke. We stage a representative street. |
| 48.13–54.78 | A volley reaches orbit. Earth goes in. The shoe comes back. A very small voice asks why it tastes spicy. |
| 54.78–63.80 | The mug moves. The President reveals his missiles, the bouquet opens and Earth comes back out. James draws the line at mopping space. |
| 63.80–70.16 | The same tower, another New Year's Eve. Aria leads the crowd. Midnight. The same warning from Eric. |
| 70.16–75 | This time the kid ducks. The tower becomes a ten. The principal scores it and James catches the dial. Let the last gag play without another line. |

## Replay in Studio

The scene lives in **Workspace → Clock75 → Film** in the edit window. The portable RBXM includes the staged geometry and the animation module. Import it into Workspace in a separate local place if needed. The first explicit call to the module replaces only its own serialized preview geometry with the animated set. Use the command bar to inspect a particular shot.

```lua
require(workspace.Clock75.Film).frame(33.96)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
```

For the **live performance with sound and captions**, keep the edit viewport visible, check the place ID and run `python preview.py` from this folder in Windows. This plays the local WAV, positions temporary caption and role cards, and returns to the spider after 75 seconds. Editing frame rate varies with the computer. The model alone does not auto-play, upload audio or start a Roblox server. The two MP4s include the stereo soundtrack, typography, grading and impact accents. The 1080 × 1920 master is a finished upscale of the 456 × 812 Studio crop. Type is drawn at delivery size.

## Source and handoff

- The [director](director.luau) builds on the approved [opening](../Opening.luau), [school, office and tower](../film/), and [mask and crowds](../red/). [Adaptations](adapt.py) apply to this version alone. The creature follows the supplied red-mask still and existing project model.
- The instrumental is the project's original [Red Minute](../red/assets/redminute.wav). Its darker arrangement starts with the reveal. The requested YouTube theme was unavailable as supplied audio and is absent from this cut.
- [Dialogue](assets/dialogue.wav), [effects](assets/effects.wav) and [score](assets/score.wav) are full-length stems before master gain and peak limiting. [Take selections](takes.json), [sound edit](mix.py) and [caption timing](captions.py) rebuild the performance without a speech service.
- [Frame log](framing.csv), [release measurements](delivery.json) and [visual comparison](measurement.json) describe this cut. The [production notes](RECIPES.md) explain the measurements and limitations.

## Release checks

Both MP4s decoded to 2,250 frames at 30 fps. Both stereo tracks measured 75.000 seconds, −15.11 LUFS integrated and −1.74 dBTP. The 49 dialogue turns contain 208 words, equivalent to 166.4 words per minute across the whole film. The captions use 70 non-overlapping cues.

| Framing estimate | Frames | Seconds | Share |
| --- | ---: | ---: | ---: |
| Two or more residents | 990 | 33.00 | 44.00% |
| Avatar close-up | 193 | 6.43 | 8.58% |
| Mask close-up | 105 | 3.50 | 4.67% |
| Either close-up | 298 | 9.93 | 13.24% |

The estimates use projected heads and a cast occlusion test. See the [rulebook](../../../context/RULEBOOK.md) for limits. The 12 fps visual detector found no transition in the first three seconds, 25 across the film and a 2.75-second median hold. It can count fast moves and flashes as cuts. Median apparent motion was 0.06689 frame widths per second, about 1.40× the [69-second version](../../../analysis/town70/prior-cuts.csv). This image measurement is distinct from the 1.5× action direction. The reveal hits frame 990 at 33.000 in the export. The live replay completed 3,020 viewport updates and first displayed the red limb at 33.010. Both temporary overlay objects were removed after playback.
