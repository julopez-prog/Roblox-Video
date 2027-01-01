# The waterfall is easy to see. The shutoff is hard to see.

[Watch the reviewed cut](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/43c07c08190e552caeffea2350c7c74ffd6bf1a9/episodes/berryessa/assets/Giant-Drain.mp4) · [Opening sheet](../assets/first-three.jpg) · [Timing](timing.json) · [Audio windows](sound.csv) · [Cohorts](cohorts.csv) · [Reproduce](compare.py)

**Editorial verdict — 6/10.** The first frame sells a huge hole. The film spends the next several seconds explaining its size when the surprising behavior is that the waterfall shuts off by itself. The most useful change would let viewers witness that before asking them to follow the water underground. This is a review of the existing master. No edit has been applied.

## The comparison I could actually make

The [January 1, 2027 research snapshot](../../../analysis/engineering-mysteries/) contains 234 distinct YouTube records and 72 TikTok records. The weekly eight are a selected subset of YouTube. The 71 screened TikToks exclude the separately selected dam example. The larger tables measure public counters, titles, durations and post ages. There are no audience retention curves, no public engagement results for this pilot, and no measured competitor sound levels or exact cut counts.

I sampled the central picture at the opening and approximately 2, 5–6 and 9 seconds in each of five public players. Slider precision and streaming can shift these observations. The descriptions below are qualitative. They record visible changes, not individual cuts. Numbers are the original snapshot and will drift on the live pages.

| Reference | Duration and views | What changes on screen | Borrowable technique |
|---|---:|---|---|
| [DSquare Lab, dam leak](https://www.youtube.com/shorts/bo3bWuxLC2U) | 42 s · 18.56M | A person on a dam wall, then a hand and a jet, a wide shot of spray and an attempted patch. | Let the viewer predict if an intervention will work. The jet reacting to the hand sells pressure and scale. |
| [Nosy Human, hydropower](https://www.youtube.com/shorts/In7LkxVWeYQ) | 95 s · 36.30M | A person stands beside a river. A barrier appears, a pool forms and the ground downstream is exposed. | Keep the river recognizable across the change. Show what is lost on one side and gained on the other. |
| [theworlddcd, foundation drainage](https://www.tiktok.com/@theworlddcd/video/7718030889405484302) | 177 s · 1.50M | A worker throws a rock, rocks form a barrier and water pours through gaps. | Build a problem one visible step at a time. The drawing is simple, but the water reacts to each step. This is a different dam system. |
| [howmachineswork3d, water heater](https://www.tiktok.com/@howmachineswork3d/video/7724714836646530343) | 83 s · 1.10M | A surprised bather is next to a tank. Around two seconds the tank is already open and the buildup is visible. | Pair a familiar consequence with a hidden cause early. |
| [Lower-view check, airport waterfall caption](https://www.tiktok.com/@jwymbvvdga/video/7724688213947780383) | 90 s · 16,400 | The opening shows a pool between towers, movement and a detail of the support. The caption describes an airport waterfall. | This example has physical change too. A moving opening alone does not explain high views. The caption mismatch is a warning about relying on topic labels. |
| [Giant Drain](../assets/board.jpg) | 45 s · unreleased in the supplied data | The same waterfall is flowing in all four samples. The camera, ring, measurement and truck move. The cross section arrives at 9.60 s. | Preserve the beautiful first image. Let the flow itself change early. |

In the four handpicked hits, **4/4** have a person in the opening sample and **4/4** show an interaction or change to the system by roughly two seconds. The pilot does neither on that time scale. This small, deliberately selected set cannot establish that a person or a particular cut rate causes reach. A floating duck or a fixed level mark could provide scale without adding a host.

## Where the film loses clarity

![The same fixed rim moves down the screen as the level falls](rim.jpg)

**Camera.** The four cut boundaries are at 9.60, 32.97, 40.13 and 43.50 s. The median uninterrupted run is 7.17 s. The longest runs 23.37 s, including several changes of framing. From 9.60 to 40.13 s the section occupies 67.85% of the film. At the key demonstration, the left lip drops from y=193 to y=330 on a 640-pixel-tall screen in three seconds. It physically stays still. The change in water height relative to that lip is only about 33 pixels using the local scale at each endpoint. Keep the horizon, lip and scale mark fixed from 34 through 37 s. Let one thin stream break into droplets while the rest of the lake stays visible.

**Water.** The high view has a good dark center, rim and recognizable converging surface. The [mesh](../scene.luau) has a steady profile. Its moving streaks carry most of the motion. In section, the two streams remain nearly identical thickness and spacing on the major descent. At roughly 28 s the marker passes through the dark gap between them. The [marker path](../camera.luau) travels 164 vertical scene feet from 24.60 to 27.65 s. Its average vertical speeds in equal time thirds are 41.8, 77.7 and 41.8 ft/s. That easing makes the marker brake before the bend. These are animation coordinates, not measured speeds at the dam. Use the [existing packet travel clock](../section.luau) for the marker too. Give the accelerating water an uneven narrowing edge, let foam break away, and follow the outside of the elbow through a concentrated burst of spray.

**Pacing.** The marker enters at about 10.67 s, reaches the left lip at about 22.59 s and disappears around 32.85 s. For about 11.9 seconds, over half its visible duration, it has yet to cross. The shot asks viewers to track the marker, then makes them wait through the elevation, location and reset. Introduce it when the water is about to rise. Let “Lake Berryessa, California” live on screen. The film has 98 caption units in 39 chunks and about 92.8% subtitle coverage. More words are unlikely to solve the wait.

**Sound.** The integrated master is −14.9 LUFS with a −1.6 dBTP true peak. The [original check](../audit.json) found no silent 100 ms interval. At the first frame below the lip, 35.83 s, the effects stem changes from −28.76 to −27.93 dBFS RMS across adjacent one-second windows. It gets 0.83 dB louder, then falls to −33.06 in the following second. This measures the combined effects before mastering. The caption cue for “below” is at 36.80 s, nearly a second after the crossing. Align the word to the change, pull the broad waterfall noise down 6–9 dB as a starting mix test and let the tunnel tail drain away under the music. Retain the small tick, then a last drip. Avoid adding another layer of noise.

**Story.** The film spends several seconds asking viewers to follow a blue dot before establishing why its route matters. “Before the rain” arrives while the voice is still naming the lake. The bathtub occupies 3.37 seconds, the word “overflow” starts at 43.48 and the edit cuts away from the bath at 43.50. The bath never demonstrates the water stopping. Show the bottom plug closed, the high opening spilling, then the duck floating in a still-full bath after spilling stops. Match the high hole back to the spillway. The correct claim is that water below the lip cannot enter through this spillway. Other releases can still lower the reservoir. [Bureau of Reclamation](https://www.usbr.gov/projects/index.php?id=186)

## Benchmark and decision

| Snapshot group | n | Median run | Median views | Median likes/views | Shares per 1K | Saves per 1K |
|---|---:|---:|---:|---:|---:|---:|
| TikTok at 1M+ | 20 | 67.5 s | 2.85M | 5.76% | 2.76 | 5.58 |
| TikTok below 1M | 51 | 80 s | 33,100 | 3.44% | 1.06 | 3.29 |
| YouTube weekly picks | 8 | 94 s | 21.48M | 1.10% | — | — |
| YouTube specialist posts since March 31, 2025 | 105 | 68 s | 199,882 | 3.06% | — | — |

The 20 TikToks at 1M+ had roughly 2.60 times the median sharing rate of the other 51. Restricting to posts under seven days old gives 2.69 versus 1.00 shares per 1,000 views, with 12 and 46 posts respectively. The older and higher-view accounts still differ. The difference supports tracking shares as a separate outcome. It cannot identify which production decision created them. The handpicked drainage example had 3.09 shares and 7.49 saves per 1,000. Only five screened TikToks were within ten seconds of this film's duration and those came from two creators. The 42-second dam Short is sufficient reason to keep a 45-second test in play. Duration is not a diagnosed defect.

## First experiment

Keep the master as A. Change only the first 5.07 s for B. Keep the caption, cover and everything from “You’d think…” onward constant.

- **0–0.7 s** — Open on the same waterfall. “Watch this.”
- **0.7–2.3 s** — Cut to the same rim as the last sheet breaks. Lock the camera and show the blue lake remaining. “The waterfall stopped.”
- **2.3–3.2 s** — Hold the unexpected result. “The lake’s still here.”
- **3.2–5.07 s** — Return to the measured overhead opening. “That hole’s 72 feet wide.”

Time the new read before rendering. Check muted comprehension first. Ask fresh viewers what stopped and what stayed full. If they can say it, test ten-second retention with matched release checkpoints. The [internal 45% ten-second target](../../../context/retention/targets.csv) is a hypothesis from a different series. It is not a measured reference-video average. Save the later camera, water, sound and bathtub revisions for the next test.

## Methods

Run `python review/compare.py` from the episode folder with the episode dependencies and FFmpeg. The script reads the frozen data, word cues, projection table, audio stems and final MP4. The camera coordinates use a 360 × 640 phone canvas. Local height is approximated by multiplying signed scene head by the projected distance across the 72-foot mouth divided by 72. Perspective, line thickness and depth make this an estimate. The rim position is directly projected. Speed thirds use the authored smoothstep in the pilot. [Per-frame values](camera.csv) · [Cohorts](cohorts.csv) · [Counter definitions](../../../analysis/engineering-mysteries/METHODS.md) · [Audio](sound.csv) · [Timings](timing.json)

The sampled public video frames were inspected in the players. They are not redistributed here. Only the pilot has a full frame index, sound stems and an exact timeline. No TikTok or Shorts performance has been assigned to the pilot.
