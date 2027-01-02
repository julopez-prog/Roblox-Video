# One Second of Pizza production notes

[Full script and engineering references](SCRIPT.md) · [Original engine ranking](../../analysis/engineering-mysteries/next-ten/ranking.csv) · [Production rules](../../context/RULEBOOK.md) · [Verification](audit.json)

## Replay the live editor version

The finished video is [One-Second-of-Pizza.mp4](assets/One-Second-of-Pizza.mp4). It includes graphics and sound. The Studio place stores the 3D set, characters, animation and camera in Workspace.OneSecondOfPizza. The .rbxm contains the scene folder for reuse in a separate place. Neither depends on a Roblox cloud audio upload.

The editor monitor uses Windows, Studio MCP, Python and local playback. From this episode folder in a fresh checkout, use:

```powershell
python -m pip install -r requirements.txt
New-Item -ItemType Directory -Force -Path work
if (-not (Test-Path -LiteralPath work/OneSecondOfPizza.rbxlx)) {
    Copy-Item -LiteralPath assets/OneSecondOfPizza.rbxlx -Destination work/OneSecondOfPizza.rbxlx
}
```

Open the working copy in Edit mode. Run `python preview.py` with exactly one instance named OneSecondOfPizza.rbxlx. The monitor presents temporary word highlights and plays assets/mix.wav on the same machine, using the computer's wall clock. It removes the preview panel and returns to 35.15 seconds. The exported video adds typeset captions, tracking arrows and a short marker trail. For just a pose, run `require(workspace.OneSecondOfPizza.Film).frame(33.60)` from Studio's command bar. The first call rebuilds the saved Garage from source. Make a copy before changing it by hand.

The live monitor drew 1,954 poses in 45 seconds during this production run. The indexed take recovered frames 130 and 1944 on a second pass. The delivery uses all 2,700 poses. For frame-by-frame review use the MP4.

## Mechanical staging

Revisit the siblings from [Our Pool Set Sail](../pool/) in a different setting. Replace the lifeguard uniform with a striped apron, give Cheddar a counter and a pair of indicator lights, and put a checkerboard beneath the garage window. The first payment is a sample slice at face height. Keep it clear of Cheddar’s eyes. The crust crosses back toward Rae's apron in the final shot.

The [engine controller](engine.luau) drives the crank, wrist pin, valve lift, flywheel mark and visible gas charge from one phase. One angle is measured clockwise from top dead center. The following dimensions are in studs.

```text
angle = 2π × turns
pinX = 0.776 × sin(angle)
pinY = 1.43 + 0.776 × cos(angle)
wristY = pinY + sqrt(2.19² − pinX²)
```

During the slow demonstration, expand the power stroke from 12.65 to 17.47 s, then expel exhaust to 19.95. Stretch intake across the explanation until 31.19, then compress to 33.60. Hold at the second crossing. This is time-scaled kinematics. It does not solve combustion, friction or stored energy quantitatively. In the real mechanism, the rotating assembly carries energy between power strokes.

| Event | Seconds | Frame at 60 fps, zero based |
|---|---:|---:|
| Spark | 12.65 | 759 |
| First red-dot return, light and chime | 19.95 | 1197 |
| Second return, light and chime | 33.60 | 2016 |
| First full-speed delivery | 41.35 | 2481 |
| Slice 60 released | 42.3333 | 2540 |
| Timer stops | 42.35 | 2541 |

For the one-second burst the model advances by exactly one revolution per frame at 60 fps. A swept red ring indicates rotation because the sampled dot returns to the same position. The payout is one new slice each frame. Each slice takes about 0.36 s to land, so the final stack finishes settling after the timer stops. Its landing sound begins at 0.337 s of flight. The sample slice and slow demonstration do not count toward the 60. The last gag is a separate crust.

## Voices, music and yellow captions

The three actors continue the established Rae, Nico and Cheddar performances through Sound. The source WAVs contain the new readings only. The independent instrumental is a playful 120 BPM brief for pizzicato strings, marimba, brushed drums, muted brass and bass. Original recordings, timed dialogue, underscoring, the foley stem and stereo mix are in [assets](assets/). The raw Sound continuation files remain private.

Read cues.csv in time order. voices.py places the separate dialogue lines in their allotted windows. Each face samples just its own 48 kHz recording, with 800 samples per frame. The mouth follows that track. Eye direction, smiles, blinks and gestures are posed separately. mix.py adds mechanical ticks, ignition, four stroke textures, two chimes, 30 power pulses in the fast second, 60 individual tray hits and the crust catch. Reduce the hisses enough to hear the consonants in “exhaust” and “fuel.”

align.py uses a pinned [wav2vec2 model](https://huggingface.co/Xenova/wav2vec2-base-960h) locally, with four alignment offsets. timing.py refines the emissions against the voice energy in 5 ms windows. Edit onsets.txt before titles.py when necessary. Each new highlight starts on the nearest 60 Hz frame to its selected onset. The arrow and yellow highlight use different layers. The SRT carries the 55 phrases. It does not reproduce the per-word color.

## Rebuild

Install FFmpeg and FFprobe and make them available on PATH. Keep the original recordings. Run these commands in the episode folder. Skip align.py and timing.py to retain the checked-in timing choices. The optional aligner fetches its pinned model on first use.

```powershell
python voices.py
python align.py
python timing.py
python titles.py
python mix.py
python record.py load 0 2.85 7.1 12.75 19.95 33.6 42.68 44.93
python live.py 0 2700 4
Copy-Item -LiteralPath work/layout-0000.csv -Destination framing.csv
python preview.py
python export.py
```

The load command replaces only the production-marked episode folder in the working place. The camera and lighting are part of the scene. Use a 1798 × 812 viewport. The original window center for the crop was 901,602 in window coordinates. DRAIN_CENTER and DRAIN_TITLE override those inherited capture settings. STUDIO_MCP overrides executable discovery. A small timecode panel in the side margin is excluded from the 456 × 812 crop. Missed frames are requested again. The final frame sequence is indexed independently of real-time editor refresh.

The layout file stores frame number, red dot x/y, pointer x/y, turns, wrist height, wrist x/y on screen, amount dispensed and vertical span. Screen coordinates are normalized to the portrait crop. export.py serializes and checks a clone. For a fresh place release set `workspace.OneSecondOfPizza.Garage:SetAttribute("Baked", true)` before saving the working place locally and copying it to the assets folder.

```powershell
python finish.py test
python finish.py
ffmpeg -y -framerate 60 -i work/frames/%04d.png -an -c:v libx264 -threads 4 -pix_fmt yuv420p -preset fast -crf 13 -movflags +faststart assets/Pizza-Clean.mp4
python audit.py
```

Use the original indexed PNGs for a fresh encode. To edit from the saved compressed picture, decode with `ffmpeg -i assets/Pizza-Clean.mp4 -start_number 0 work/frames/%04d.png` into an empty folder. A second compression pass can alter individual pixels. The delivery scales the pictures to 1080 × 1920 before adding graphics. Arial Black comes from the host system. LAKE_FONT can point to another installed font.

The audit checks stream durations, frame count, active and inactive glyph colors, audio lag against the mix, the controller trace, both pointer crossings, slice count and source in the saved XML. It looks for red pixels at projected marker positions in two windows totaling 547 frames and checks both lamp colors before and at each crossing. Word rounding measures the difference between the selected onset and the encoded frame. It cannot establish the exact acoustic boundary of a joined syllable. manifest.csv records SHA-256 for all release assets.
