# Rebuilding the Impact cut

[Film and source](README.md) · [Game entrance adapter](boss/) · [Cut review](REVIEW.md) · [Live rules](../../../context/RULEBOOK.md) · [Earlier mix and shot construction](../2027/RECIPES.md)

## Replay in the visible Studio window

The approved edit place is Untitled Experience. Keep the other open experiences independent. The exported [ClockImpact.rbxm](assets/ClockImpact.rbxm) includes the staged scene, procedural Film module and dormant BossEntrance package. Insert the model under Workspace only if the named folder is missing. For a silent pose use `require(workspace.ClockImpact.Film).frame(33.39)` from the Studio command bar in Edit mode. For the entire review run `python preview.py` here. The script sends pose time to the selected window and plays stereo PCM on the editing computer. It also attaches temporary word highlights and role cards. It cleans them up and returns to the encounter. The mastered MP4 contains the final grading, overlay accents and AAC audio.

The preview follows elapsed time. The reviewed live pass drew 2,506 updates over 75 seconds, about 33.4 per second, with the entrance sampled at 33.003. The movie uses 4,500 separately requested source poses. Edit-mode speed, encoded frame rate and phone gameplay performance measure different things.

## Build sequence

Keep the full repository. Earlier folders supply the streets, actor construction, recordings, foley, music edit and MP3 inputs. Work on Windows with StudioMCP and FFmpeg including ffprobe on PATH. Use Python with [requirements.txt](requirements.txt). Start with an empty local work directory for a new capture. The live loader replaces only a previously generated ClockImpact folder with the production tag. Save any manual changes to that generated folder first. Use one camera driver at a time.

```powershell
python -m pip install -r requirements.txt
python voice.py
python captions.py
python mix.py
python record.py check 0.1 11.56 12.08 12.13 12.88 15.77 15.86 16.67 20.4 22.25 33.2 33.32 43.7 55.4 58.45 71.32 72.85 74.96
python live.py 0 4500 3
python check.py
python relight.py
```

Inspect flagged poses before accepting. To retry selected frames put their integer indices in a space-separated file. Use the following in a fresh PowerShell process with the same Python environment. Retain mixed-shot boundaries and intentional hits.

```powershell
$env:CLOCK_PICKS="work/picks.txt"
python live.py 0 4500 14
Remove-Item Env:CLOCK_PICKS
python check.py
python package_boss.py
python export.py
python preview.py
python finish.py
python release.py
python audit.py
python compare.py
```

For this session the complete pass recovered 193 missed indices, then three remaining indices and ended with zero missing frames. The revised range captures were [724,1135), [1320,1351) and [4229,4500). Their layout rows override the original rows for just those intervals. The first lighting pass flagged 58 candidates after excluding the lens impact. The resampling procedure evolved to perform multiple warm-up calls when jumping between sets. Re-run the checks after each retry. The final single-frame brightness test flags only frame 4477, the deliberate red camera hit at 74.617 seconds.

## Shot construction

- [record.py](record.py) assembles the base stage from Opening and preceding chapters. [perform.py](perform.py) applies the acting cues, facial cards and replacements. [director.luau](director.luau) controls the shot map. [impact.luau](impact.luau) runs after the earlier camera passes so the same clock drives the last camera offset and scene state. [encore.luau](encore.luau) maps office and mouth events. [festival.luau](festival.luau) handles the damaged face, dances, web, collapse and lighting.
- Use seconds from the edit for dialogue, damage, captions and transients. Character-specific animation may run on a different clock. For a clamped phase u, smoothstep is u²(3−2u). The accelerated restroom rise uses 0.30u + 0.70u². Stop the physical prop at the panel and start a burst with its own launch shell disabled. A compositor should never need to hide a second rocket.
- Both rooms have nine by nine ceiling cells. Leave a perimeter, delay release by distance, lift and rotate the fragments, then settle them at floor height. For fragment phase u, vertical offset in studs is −13.39u² + 7u(1−u). Shrink the scattered pieces to a readable fraction of a panel. Hanging lights swing by up to 39° times sin(19t) times exp(−1.8t). Swing the attached sign and emit grit, dust, chips and heat. Only the restroom receives water rings. The exterior trees respond to the final street hits. The palate has debris and pressure without outdoor props.
- Contact frames 726, 948 and 3503 use a downward impulse of 0.79 studs and 2.7° over the first two frames. Apply rebound and 30 Hz noise with exp(−3.8t) decay, recomputing from the authored camera every sample. Stop after 1.2 seconds. Use the ReducedMotion attribute on ClockImpact for the procedural shake opt-out. The delivered MP4 contains the full treatment.
- At 33.00 the warning expands on Big Ben's dial. Drop the mask to the dial in 170 ms beginning at 33.08. At 33.25 hold the rig's contact pose for 45 ms, three sampled instants at 60 Hz. The camera can still shake. Use the [game package](boss/README.md) for ground tiles, server validation, preloading, an Action4 clip and an actual Idle crossfade. The film builds the mask and limbs from parts and poses them directly.
- On “Watch the clock” the first push opens at 19.79, reaches 14.2° vertical field of view at 20.38 and widens from 20.76. Follow the rocket, then frame the MC. On “It flinched” use the impact-side blink followed by tiny pupils, a slack mouth and held recoil. The attack gets a closer moving camera, red active-word accents and restrained edge darkening. Keep the desk alert dark until the actual press at 55.27.
- The new greeting uses bit masks for five by seven letter shapes. Each spark has its own colored core and dark rim. At camera distance d the visible height is 2d × tan(vertical FOV / 2). Multiply the glyph coordinates by that height, decrease d and increase scale to bring the greeting forward. Let it travel overhead from 71.67 through 71.98, keeping Aria's turn clear. Bring it back between 73.58 and 73.99. Emit red HAPPY, blue NEW, purple YEAR and yellow 2027. Start the two facing shop fires at 71.02 and 71.26, stagger collapse from 72.85, lift the lens from 73.65 and land the final projectile at 74.617.

## Sound and timing

The [dialogue](assets/dialogue.wav) uses the previously approved recordings. A fresh pickup could not be generated. The first three words of line 28 come from the earlier [MC track](../bite/assets/dialogue.wav) at 38.09–39.43. Use the prior [2027 recording](../2027/assets/dialogue.wav) at 38.85–39.76 only for the added clause. Preserve the original pitch on the restored MC, pitch the old extension by 0.921 with duration compensation, match it to 96% of the preceding RMS and join over 12 ms using cosine and sine weights. This preserves the wording. A different take remains audible on the extension. Source timing and word boundaries live in [voice.py](voice.py), [captions.py](captions.py), [lines.txt](lines.txt) and [words.csv](words.csv).

Use [sound-cues.csv](sound-cues.csv) with [the supplied five effects](../2027/assets/inputs/) and [the numbered library](../bite/library.csv). Convert source trim points to the output timebase using round(seconds × 48000 / playback rate). Audible onset equals cue start plus (first meaningful source sample time − trim start) / playback rate. Anchor to the transient. Keep the gain ramp in the silent handle of a boom where possible.

| Target seconds | Cue |
|---|---|
| 12.100 and 15.800 | Vine boom. Start playback at 12.076 and 15.776 with 24 ms of handle. |
| 13.07–14.45 | Children cheer from the principal's “Extra” to “Twelve.” |
| 14.45–17.33 | Immediately replace with the same cheer at 1.30 speed. End before James. |
| 22.34 | Wasted layer over the face hit. |
| 33.00–33.08 | Apply a −12 dB multiplier to both beds and the accent bus. Return to unity at contact. |
| 33.25 | Thump, [stone crack](assets/tremor.wav) and short library horn. |
| 43.49 | Reserve library 0039 for the shocked spider. Lower it to leave room for “flinched.” |
| 55.27 | Desk press, alarm onset and red lamps. |
| 58.383 | Bass-enhanced boom at the mouth roof. Preserve the later ejection shout. |

The [sub](assets/sub-impact.wav) uses cycles 55t + 16(1−exp(−7t))/7 and a quiet 57 Hz tail. Mix the independent [effects](assets/effects.wav), [music](assets/music.wav) and dialogue exactly once. Effects already include [meme cues](assets/meme-cues.wav). The project theme stays at 33.00. See [mix.py](mix.py) for overlap, speech attenuation, 192 kHz limiting, 48 kHz output and full level curves.

## Image and audio checks

The portrait capture extracts 456 × 812 from the 838 × 812 Studio viewport. The 1080 × 1920 master is upscaled with sharpened edges and full-resolution captions. The margin holds 12 low index bits, a validity signal and one high bit. Index i corresponds to i/60 seconds and 800 stereo samples per channel. Ignore already captured indices and reject blank frames. Re-request missed poses. On a large jump warm the new view before admitting camera output.

Measure differences on 114 × 203 source frames and on a separate 162 × 288 decode. Check both neighbors of a large jump. The second pass flags luma below the 13-frame median by more than min(9, 2 + 0.105 × luma). Inspect the result in context. A bright impact, camera blocking by a prop or a change of scene may be intentional. Deliver 60 fps H.264 with 48 kHz AAC. Check the [source frames](continuity.json), [decoded motion](motion-check.json), [audio meters](sound-check.json), [delivery probes](delivery.json), [caption and stem checks](audit.json) and [asset hashes](manifest.csv). The [comparison script](compare.py) reads the two detector reports and all 70 reference rows.
