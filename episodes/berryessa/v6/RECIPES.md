# Maya's performance and the five-dollar payout

## Inspect the local animation

Use Windows, Python 3.12, Roblox Studio with its local MCP integration, and FFmpeg plus FFprobe on PATH. Run commands from the V6 folder. The [V5 production guide](../v5/RECIPES.md) describes the water system, posture log, material passes, underlying voice edit and word timing. Keep a working copy of the place under work with the exact name GiantDrainV6.rbxlx. The scripts select a single matching Studio Edit window. DRAIN_TITLE overrides its title when the local path differs.

~~~powershell
python -m pip install -r requirements.txt
New-Item -ItemType Directory -Force work
Copy-Item -LiteralPath assets/GiantDrainV6.rbxlx -Destination work/GiantDrainV6.rbxlx
~~~

Open that copy. On a fresh checkout the copy command is only needed once. Run **python preview.py** for a timed live pass with Windows playback, or **python record.py 3.35 26.55 34.90 41.51 43.26** to inspect five key poses. For one pose, in the Studio command bar run the following.

~~~lua
require(workspace.GiantDrainV6.Film).frame(43.26)
~~~

## Character

[cast.luau](cast.luau) is a pose function for a custom anchored character. It uses a rounded face built from three core blocks, paired cylindrical edges and round corners. The brow follows a curved stroke. The eye uses separate liner, whites, iris, pupil and catchlights. Close the eye onto an arc for a wink or laugh. The mouth has 24 vertical sections with independent boundaries for the lip, teeth and tongue. Smile curvature, mouth opening and width respond separately to the expression and speech envelope.

Measure the RMS of Maya's isolated edited take in 800-sample stereo blocks at 48 kHz. Subtract 0.003, divide by 0.132 and clamp between zero and one. Raise to the power 0.65 and smooth with weights 0.08, 0.19, 0.46, 0.19, 0.08. Round to ten levels. [envelope.py](envelope.py) writes the four active ranges into the cast file. This approximates syllable emphasis. It cannot infer the shape of individual consonants. The [word captions](words.csv) have their own reviewed phonetic onsets.

Dance phase = (seconds − 41.145) × π / 0.407. Hip weight shifts by up to 0.547 studs. The shoulders counter-rotate, the elbows bend and the braids swing a fraction of a beat later. The hands meet at roughly 42.38 and 44.01 s. The kicks travel away from the back of the tank. [camera.luau](camera.luau) holds Pip and Maya together at impact, moves up to her laughing face, then widens to keep the five bills over the duck. The two confetti bursts occupy a plane behind her.

## Props and sound

[bench.luau](bench.luau) places five illustrated, double-sided $1 bills in a fan. At 2.29 s and 42.02 s they enter 135 ms apart and each rotates into place over 360 ms. The arc keeps the duck's eyes visible. All five bills remain in place during the last spoken price. The last 17 frames return to the lake for the loop.

[mix.py](mix.py) reuses the original dry recordings, [Maya's edited stem](assets/maya-edits.wav), water, duck, creek and original score. The four Watch the Clock source accents are already tracked as [boom](../../midnight/2027/assets/inputs/boom.mp3), [cheer](../../midnight/2027/assets/inputs/yay.mp3), [reaction](../../midnight/bite/assets/library/0060.mp3) and [impact](../../midnight/bite/assets/library/0061.mp3). The paper sounds, drawer catch, bell, latch, confetti and hand impacts are generated in the mix script. Their noise generator uses a fixed seed.

The effects bus gets extra presence at 670–4,480 Hz with a gentle limiter and local reductions while the narrator names the creek. Remove the old payment chimes before adding paper. Play the clap on the contact frame. Use **python soundcheck.py** to compare the solo [effects](assets/effects.wav), [bed](assets/bed.wav) and [dialogue](assets/dialogue.wav) against V5. For each before-and-after window measure 10 log10 of mean squared normalized stereo samples. The delta describes the whole effects track in that window. Multiple sounds can overlap there. Listen to the [mix](assets/mix.wav) to judge speech.

## Capture

Use a working copy. The load argument replaces only the generated V6 folder and rebuilds from source. Save hand edits first. The production capture used an 838 × 812 viewport with a 456 × 812 crop centered at 422,602 in window coordinates. Check DRAIN_CENTER, the overscan frame index and the matching filename before recording. To rebuild the workshop from edited source, run the following.

~~~powershell
python mix.py
python envelope.py
python record.py load 3.35 26.55 34.9 43.26
python live.py 94 468 3
python live.py 1106 1868 3
python live.py 2049 2683 4
python assemble.py
python export.py
ffmpeg -framerate 60 -i work/frames/%04d.png -an -c:v libx264 -threads 4 -pix_fmt yuv420p -preset fast -crf 11 -movflags +faststart assets/V6-Clean.mp4
~~~

[assemble.py](assemble.py) checks every replacement against mode 2 of the old pose log. It expects the V5 source frames in ../v5/work/frames for the remaining ranges unless they are already present. To recover the old source frames from a fresh checkout, extract ../v5/assets/V5-Clean.mp4 to ../v5/work/frames with frame numbering starting at zero. This adds a compression generation. The actual take used the original PNGs.

The exported model is verified by reloading a serialized clone. For the local place, pose at 43.26, set the Baked attribute on Workspace.GiantDrainV6.Reservoir to true, save locally and copy the saved working file back into assets. Exclude temporary caption surfaces and the timecode strip.

## Post and checks

For a **post-only rebuild** from a fresh checkout, recover PNGs from the included clean film. Skip this extraction when the original takes are already in work/frames.

~~~powershell
New-Item -ItemType Directory -Force work/frames
ffmpeg -i assets/V6-Clean.mp4 -start_number 0 work/frames/%04d.png
~~~

Keep Arial Black available or set LAKE_FONT. [lines.txt](lines.txt) and [onsets.txt](onsets.txt) are the approved V5 delivery cues. Keep the SRT separate when uploading the version with burned captions. For changed voices, realign the spoken words and change the V5 equality test in a new cut.

~~~powershell
python titles.py
python mix.py
python soundcheck.py
python finish.py test
python finish.py
ffmpeg -ss 39.25 -i assets/Giant-Drain-V6.mp4 -t 5.75 -vf scale=720:1280 -c:v libx264 -threads 4 -preset fast -crf 16 -c:a aac -b:a 224k -movflags +faststart assets/Maya-Finale.mp4
python audit.py
~~~

The audit checks the saved source, count of bills and confetti, original dialogue bytes, all word boundaries, the active and inactive letters in the encoded picture, run time, stereo alignment, water threshold, tank visibility, frame differences and asset hashes. Compare the result against [the acting sheet](assets/acting.jpg) and inspect the finished movie at normal speed.
