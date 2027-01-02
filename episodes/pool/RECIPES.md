# Rebuilding Our Pool Set Sail

## Play it locally

The [master](assets/Our-Pool-Set-Sail.mp4) includes the music, performances, foley, synchronized words and animated arrows. The SRT is for phrase subtitles. The scene and motion controller live in the Studio place. The editor preview uses a local soundtrack and temporary rich-text geometry. The release composite adds arrows and typesets the words at 1080 × 1920.

Use Windows with Python, the packages in requirements.txt, FFmpeg and FFprobe. In the episode folder, run these commands on a fresh checkout.

```powershell
python -m pip install -r requirements.txt
New-Item -ItemType Directory -Path work -Force
if (-not (Test-Path -LiteralPath work/OurPoolSetSail.rbxlx)) {
    Copy-Item -LiteralPath assets/OurPoolSetSail.rbxlx -Destination work/OurPoolSetSail.rbxlx
}
```

Open the work copy of OurPoolSetSail.rbxlx in Edit mode with Studio MCP enabled. Run `python preview.py`. The driver expects exactly one Edit instance with that name. Set STUDIO_MCP to the executable path if discovery fails. It plays the mix through the computer's normal output, removes the preview caption panel at the end and returns to 39.84 s. The live pass drew 2,646 poses in 45 seconds. The master uses a separate 2,700-frame indexed capture to handle variable editor refresh.

OurPoolSetSail.rbxm is a portable copy of the Workspace folder. Keep the folder directly in Workspace. The Film module contains the generator, rig, state curves and direction. Try `require(workspace.OurPoolSetSail.Film).frame(40.53333333)` in the Studio command bar to inspect contact. The first call rebuilds the saved Harbor model. Preserve hand edits separately. This scene sets the camera and lighting. No cloud experience or Roblox audio IDs are required.

## Shot design

1. Cheddar strains at a useless wheel. Pull back to show water between the tank floor and the rising shell. The boat is dry.
2. Show five bills, a fixed bell and a hook before the agreement. Rae narrates. Nico gets the rematch. The captain pays off “Fifty-fifty?” with a skimmer.
3. Dig out the soil, drop in gravel, lower the shell and then the ship. Only move under the shell after the audience sees the gap.
4. Follow Nico's hand removing the red plug. Hold the projected bell and valve stationary from 30 seconds through the strike. Animate the siblings, water, mouse and flags within that frame.
5. Give the bell room to ring. Pull left to catch the theft, then follow the skimmer toward Nico. The mast and bell are taller than in the [blocking notes](../../analysis/engineering-mysteries/next-ten/SCRIPT.md) for readability. The two fills run at different speeds and the captain keeps his hat on.

## Water and contact

hydro.py advances at 240 Hz. Both trials end at 2.5 studs of outside water. The sealed test ramps faster to establish the miss. The second gives the viewer time to see the water enter. “Same flood” means the same final outside level. The reservoir supplies additional water in trial two.

Let H be outside water height, y the shell lift, h the inside depth and z the boat lift relative to the floor. Use a normalized area and allow flow only in the second trial.

```text
depth rate = k * sqrt(max(H - y - h - 0.032, 0))
shell acceleration = 84 * (H - y - h - 1) - 10.5 * shell velocity
boat acceleration  = 126 * (h - z - 0.25) - 13 * boat velocity
```

Update velocity before position. Stop downward travel at the floor. Solve k by bisection for a timed bell strike, giving about 0.88073. The sealed shell settles 1.5 studs above its seat. The second shell stays seated. The 2.85-stud mast reaches the striker at 5.03 studs when the hull rises 2.18 studs, at frame 2432. Dampen the rocking before contact. Give the bell one decaying swing.

Store every fourth sample in hydro.csv and pack it into states.luau at 0.0001 stud precision. Layer the visible water volumes, moving ripples, bubbles and surface highlights in tank.luau. The calculation represents vertical forces, a controlled reservoir, a simplified opening and damping. It omits soil resistance, full fluid turbulence, lateral motion, pipe networks and material deformation.

## Sound and captions

Sound generated the original instrumental, water source, three voices and two pickups. The input recordings are in assets. voices.py selects the takes and writes the edited dialogue plus three timed actor tracks. Each rig samples its own smoothed 800-sample RMS blocks at 48 kHz for mouth opening. Eye direction, blinks and brow shapes are animated independently.

mix.py uses the recorded water and original score alongside generated foley. effects.csv counts individual elements such as gravel and wheel rattles. A 30% music reduction follows speech peaks. Pull down the music before the bell, ring it at sample 1,945,600 and restore the music through the payout. The master measured −14.9 LUFS with a −1.7 dBTP peak.

align.py uses a pinned local [wav2vec2 model](https://huggingface.co/Xenova/wav2vec2-base-960h) and four time offsets. It downloads the model and vocabulary on first use. timing.py uses 5 ms energy intervals to refine the CTC estimates. Keep onsets.txt as the edit decision list. titles.py maps each selected onset to the nearest 60 Hz frame. The maximum rounding error from those decisions is 8.34 ms or less. Syllable identification has its own uncertainty.

```powershell
python hydro.py
python voices.py
python mix.py
python align.py
python timing.py
python titles.py
```

Skip alignment and timing if retaining the committed onsets. Adjust the voice windows in cues.csv. Inspect alignment.csv, timing.csv, words.csv and listen before rendering new takes.

## Recapture

record.py combines scene, states, envelopes, siblings, ship, tank, hands and direct in that order into Film. The load step replaces only the episode folder with its expected production attribute. Use a working copy and a 1798 × 812 viewport. The original window used a viewport center at 901,602 in window coordinates. Set DRAIN_CENTER to the measured x,y if needed and DRAIN_TITLE to the exact Studio title. The position check uses a temporary frame counter in the margin outside the portrait crop.

```powershell
python record.py load 0 8.4 17 28 33 40.533 42.6
python live.py 0 2700 4
Copy-Item -LiteralPath work/layout-0000.csv -Destination framing.csv
python preview.py
python export.py
```

The initial shoot used retakes over half-open frame ranges [135,336), [450,812) and [2450,2700). The current code includes those changes. A fresh complete take needs no patching. For new partial takes replace framing.csv rows by the frame index in the corresponding layout file. Columns are frame, bell x/y, valve x/y, total hull lift, outside height, inside depth, shell lift, inflow rate and visible vertical span. The projected coordinates are fractions of the portrait frame.

After preview set `workspace.OurPoolSetSail.Harbor:SetAttribute("Baked", true)` on the working model before saving locally. This lets the module rebuild on reopen. export.py sets the same attribute on a private clone and checks the serialized model by deserializing it again.

## Encode and verify

Use the captured PNGs for a fresh render. For a quick re-edit on a clean checkout, decode the clean plate into an empty work/frames folder using `ffmpeg -i assets/Pool-Clean.mp4 -start_number 0 work/frames/%04d.png`. A further encode from this compressed plate can change individual pixels. The work folder holds temporary frame caches, counters and model downloads. The release includes the scene, production assets, recorded plate, exports and checks.

```powershell
python finish.py test
python finish.py
ffmpeg -y -framerate 60 -i work/frames/%04d.png -an -c:v libx264 -threads 4 -pix_fmt yuv420p -preset fast -crf 11 -movflags +faststart assets/Pool-Clean.mp4
ffmpeg -y -ss 40 -i assets/Our-Pool-Set-Sail.mp4 -t 5 -vf scale=720:1280 -c:v libx264 -threads 4 -preset fast -crf 16 -c:a aac -b:a 224k -movflags +faststart assets/The-Split.mp4
python audit.py
```

finish.py reads Arial Black from the system. Set LAKE_FONT for another installed font. The audit decodes all frames, samples active and inactive letter interiors, checks duration, compares one-second audio windows with the mix, compares the full Studio trace with hydro.csv, checks the saved controller and hashes the delivered assets. The caption test checks that the rendered pixels follow the selected timing.
