# Watch the Clock · Happy New Year 2027

**[Watch the 75-second master](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/2027/assets/Watch-the-Clock-2027.mp4)** · [Phone version](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/2027/assets/Watch-the-Clock-2027-Phone.mp4) · [Editable Studio model](assets/Clock2027.rbxm) · [English SRT](assets/Watch-the-Clock-2027.srt)

The narrator convinces the President to ban fireworks. A year later the town needs them to keep ARG SPIDERMAN from eating Earth. Eric has one more reason to tell you to watch the clock.

[Timed script](lines.txt) · [Clean dialogue](script.txt) · [Word timing](words.csv) · [Shot and acting notes](MOTION.md) · [Cue sheet](sound-cues.csv) · [Build instructions and formulas](RECIPES.md) · [Rulebook](../../../context/RULEBOOK.md)

## Where to look

| Time | What changes |
|---|---|
| 0–4 | A cracked lens, the confession and a sneaker laced to the viewer's trouser leg. The word “banned” lands by itself. |
| 4–14.36 | The tower rewinds under a night sky. Ten neighbors dance. Eric gets the viewer's wave. The class shouts “BOOM!” A web curls up, the ceiling flies off and the principal gives ten. |
| 14.36–22.94 | Three babies cheer before the twelve launchers fire. Meet James, the janitor. Eric's rocket turns toward the narrator as both boys stay on screen. The Wasted hit drains the color. |
| 22.94–33 | The narrator storms into the office, still charred and smoking. The President agrees to the ban. Timekeeper Aria counts eight extra hands. |
| 33–47.90 | The red mask takes the tower on the supplied music cue. “Everybody grabbed somebody to hug and cry to!” You grab a mop. The same web curls off the shop. A single spark makes the creature flinch. The narrator tears up the ban. |
| 47.90–52.94 | The stockpile reaches space. The second volley makes the spider angry. Earth goes in. The sneaker comes back into view. |
| 52.94–63.80 | The President hits the button. The alarm sounds. Three missiles strike the roof of the mouth. The spider asks why it is spicy, swells up and spits Earth out. James draws the line at mopping space. |
| 63.80–75 | The narrator ducks, Big Ben takes the hit and James catches the dial. HAPPY NEW YEAR 2027 fills the sky. Aria turns a purple rocket into the crowd. Two buildings buckle around glowing rooms as the last rocket hits the lens. |

## Production files

- **Live scene** — Workspace.Clock2027.Film in the approved edit place. Use [preview.py](preview.py) for local sound and live captions. Studio can display the model alone. Both MP4s have the synchronized sound and final typography built in.
- **Picture** — [Opening frames](assets/first-three-seconds.jpg), [storyboard](assets/storyboard.jpg), [ending at 30 fps](assets/final-second.jpg) and [supplied visual notes](assets/brief/). The 1080 × 1920 master uses the 456 × 812 center of the live Studio viewport with text rendered at delivery size. The phone version is 720 × 1280.
- **Audio** — [Mix](assets/mix.wav), [dialogue](assets/dialogue.wav), [music](assets/music.wav), [effects](assets/effects.wav), [isolated meme accents](assets/meme-cues.wav), [new recordings](assets/pickups.wav), [recording directions](pickups.json), [five supplied MP3s](assets/inputs/) and the [established numbered library](../bite/library.csv). The effects stem already includes the accents.
- **Reproducibility** — [Asset checksums](manifest.csv), [stream data](delivery.json), [raw continuity](continuity.json), [decoded motion](motion-check.json), [framing](framing.csv), [audio stems](sound-check.json) and [final audit](audit.json). The same repository holds all shared files. Keep the parent directories when rebuilding.

## What changed against the last review

The [previous review](../../../analysis/bite-review/) used the [same 35 higher-like references](../../../analysis/town70/). The new phone file went through the [same visual measurement](measurement.json). Ranks and likes cannot establish a retention guarantee.

| Measurement | Bite | 2027 | Higher-like median |
|---|---:|---:|---:|
| Detected changes per minute | 35.2 | 36.8 | 34.7 |
| Median time between detected changes | 1.33 s | 1.00 s | 1.58 s |
| Motion above threshold | 75.2% | 79.0% | 74.6% |
| Median motion in frame widths per second | 8.67% | 9.17% | 5.26% |
| 90th percentile motion | 92.09% | 69.39% | 22.05% |
| Median saturation | 51.8% | 58.9% | 45.6% |

The fastest motion fell about 25% at the 90th percentile. It remains high relative to the sampled clips. Movement includes fireworks, changing captions and foreground action. The night lighting adds stronger color contrast. Review the crowded ending on a phone before making any further speed changes.

Of 2,250 rendered frames, 980 have at least two projected heads and 297 qualify as close, including the creature. These estimates can count a face partially behind scenery. In the last five seconds the ratio of speech power to effects during active dialogue improved from **3.82 to 7.73 dB**. Effects exceeded dialogue in 3 of 26 active bins, previously 9. Both MP4s have zero silent 20 ms windows, measure −14.18 LUFS integrated and peak at −1.70 dBTP.

![Scenes across the full release](assets/storyboard.jpg)
