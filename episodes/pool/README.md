# Our Pool Set Sail

[Watch the 45-second film](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/pool/assets/Our-Pool-Set-Sail.mp4) · [Roblox Studio place](assets/OurPoolSetSail.rbxlx) · [Scene model](assets/OurPoolSetSail.rbxm) · [Last five seconds](assets/The-Split.mp4) · [Rebuild notes](RECIPES.md)

Rae bets her brother Nico five bucks that Captain Cheddar can't ring the bell. When groundwater lifts the whole pool, the little captain spins his wheel on a dry floor. Nico has one more try. Cheddar has a very particular definition of fifty-fifty.

![Two tests of Nico's model, with the yellow marks fixed on the outer tank](assets/proof.jpg)

## Watch the stripe

The shot at the start previews the first failure. Follow the white rim against the yellow marks at either end. The sealed shell lifts and the boat rides on the floor. Nico replaces the red plug with a one-way valve. The next flood admits water, the rim stays in place and the little ship floats up to the striker. The second test runs continuously from 30 seconds through contact at 40.533 seconds.

The [script and engineering references](../../analysis/engineering-mysteries/next-ten/SCRIPT.md) informed the tabletop demonstration. The sequence uses a simplified buoyancy and valve-flow calculation. The surface waves, bubbles and splashes are animated. The geometry and timing are for storytelling. This is an illustration of pressure relief in a model.

## Production files

- [All 30 review frames](assets/board.jpg) · [First three seconds](assets/opening.jpg) · [Clean take](assets/Pool-Clean.mp4)
- [Recording script](recording.txt) · [Shot and voice cues](cues.csv) · [Phrase subtitles](assets/Our-Pool-Set-Sail.srt) · [Active word timing](words.csv)
- [Stereo mix](assets/mix.wav) · [Dialogue](assets/dialogue.wav) · [Music bed](assets/bed.wav) · [Effects](assets/effects.wav) · [Individual cues](effects.csv)
- [Studio source](scene.luau) · [Camera](direct.luau) · [Water calculation](hydro.py) · [Per-frame observations](framing.csv) · [All assets and original takes](assets/)
- [Decoded video checks](audit.json) · [Word checks](caption-check.csv) · [Asset checksums](manifest.csv)

The master is a 1080 × 1920, 60 fps vertical video. The live capture is a 456 × 812 crop of the Studio viewport. The edit scales that picture and adds arrows and caption graphics at the output resolution. For the finished mix and captions use the MP4, or run [the local Studio preview](preview.py) with the project open in Edit mode. The place and model contain the scene and motion controller. Audio plays locally through the companion script. No audio was uploaded to Roblox.
