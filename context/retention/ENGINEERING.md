# Engineering mysteries · The proof has to move

Use this page for systems a viewer can understand by watching a change. [Giant Drain V6](../../episodes/berryessa/v6/) is the current worked example. The [V4 review](../../episodes/berryessa/v5/review/) explains the revisions. The [research snapshot](../../analysis/engineering-mysteries/) records the comparison set.

## V6 · Let the experiment change the character

[Expression and pose sheet](../../episodes/berryessa/v6/assets/acting.jpg) · [Soundcheck](../../episodes/berryessa/v6/soundcheck.csv) · [Rebuild](../../episodes/berryessa/v6/RECIPES.md)

A viewer on mute should be able to tell who thought they had won and when that changed. For Maya the sequence is a grin, a concentrated look at the duck, a worried glance, shock, a wink and finally laughter. Use distinct brows, gaze targets, eyelid curves and mouth shapes. Keep the speaking motion tied to the actor's track. A music beat or an effect under the actor must never open their mouth.

Inspect the first appearance of the prop and the payout side by side. Count five notes at each point. Put the bottom edge of the notes above the duck's eye line. Check the entire move into position as well as the settled fan. The paper sound should enter as the notes move. The end of the movement can take a single register bell.

Start the celebration when the duck lands. Turn the camera up to follow the jump, then pull back for the payoff. Check the arms at opposite extremes, hands at each clap and the tips of the boots behind the tank. A silhouette can be clean at the start and end while intersecting the set in between. Put confetti behind the actor and preserve the audience's view of the result.

For the V6 sound pass the same dry speech was used in both versions. Across the full 45 seconds the effect track rose 3.93 dB RMS and the music bed fell 1 dB. At the latch the effect difference was 5.52 dB. At the last drip it was 7.23 dB. These values measure this edit. Compare the new mix on a phone before reusing these gains.

## V5 · One bet and two trials

[Watch and rebuild](../../episodes/berryessa/v5/) · [Comparison with four earlier versions and engineering references](../../episodes/berryessa/v5/review/) · [Read the final caption timing](../../episodes/berryessa/v5/caption-check.csv)

### Decide what deserves the viewer's attention

Use one moving feature, a stationary mark and a finish condition. In V5 these are Pip, the yellow rim and a checkered flag. The first camera change brings Maya in at 1.57 s. The first five coins set a price. Restore those coins only after the second outcome. A second trial earns its time when the viewer can identify the one change that lets the first prediction fail.

Let the narrator name the object and place in the shot where they are relevant. Keep short emphasis marks away from faces. Put the arrowhead beside the gate as it moves, follow the same water marker through adjacent cuts and remove the pointer once the audience has found the target. Use a span line for width. Test at 360 × 640 with the phone muted. Ask a viewer to point at the part that controls the level. If the moving part and a caption compete, move the entire phrase once.

### Make the highlight follow the recording

1. Freeze the final dialogue edit. Keep narrator and guest takes isolated from the score and impacts. Record the speaker and a time window for each line. Listen for any edit that clipped the start of a syllable.
2. Use the known transcript to estimate word onsets on a mono copy, then inspect the isolated waveform and spectrogram. A recognizer can favor the middle of a vowel. Place the cue at the first audible sound, including a soft consonant when present. For a joined word choose the perceived boundary and mark uncertainty when reviewing.
3. Keep a single list of reviewed seconds and a separate frame table. Round once with floor(seconds × fps + 0.5). End the previous token at the next start, exclusive. Release the last word at line end. A pause can be caption-free while ambient motion and sound continue. Never allocate time evenly by word count.
4. Make the active word yellow on its first frame. Animate a small rise independently of the color change. Keep surrounding words white and the line anchored. Recheck short words, the first word after every speaker change, names, numbers and words under splashes or squeaks.
5. Decode the finished film. Compare active and inactive word interiors to the timing sheet on every captioned frame. Correlate decoded audio to the mix in separate one-second blocks to catch both delay and drift. Check that all preview and final time bases start at the same origin. Listen again at normal speed. Store the measured display error separately from any human judgement about speech boundaries.

### Spend motion and sound where causality is clear

Use the Watch the Clock rhythm of an early visual surprise, a reaction, a planted prop, an escalation and a callback. Let a camera travel instead of cutting away from a physical change. A recoil at a splash or a landing is brief. Preserve the horizon and the marked level while the tank drains. Compare the final quarter of water displacement against the thickness of the reference line at phone size. Check that the last moving frame is still legible.

Keep a continuous low bed. Use actual contact frames to time the accent, trimming leading silence by ear. Compare the full mix and the effects alone across symmetric windows. Limit both windows to the shorter available side at a file boundary. At the first tank stop V5 measured −7.42 dB in the effects and only −1.51 dB in the mix. The narrator's next line covered the difference. For a future test leave one more breath before the boast and keep the same picture.

Use these measurements as checks for this production. Compare audience retention and sharing only with real post data at matched ages. Neither a caption audit nor a higher cut rate predicts distribution.

## V4 · Show the experiment from start to finish

[Story and master](../../episodes/berryessa/v4/) · [Experiment frames](../../episodes/berryessa/v4/assets/experiment.jpg) · [Adjacent frames at two cuts](../../episodes/berryessa/v4/assets/handoffs.jpg) · [Audit](../../episodes/berryessa/v4/audit.json) · [Formulas](../../episodes/berryessa/v4/RECIPES.md)

### Before the take

Write the proposed observation in one line. V4 asks whether the water can carry Pip to a flag on the bottom. The yellow mark is the fixed reference, Pip shows the moving surface, the high pipe limits the fall and the gate starts the experiment. The glass wall lets the viewer see all four. A checkered flag works at thumbnail size without a reading pause. Draw the mark and name the rim in the first lab scene. The viewer should be able to make a prediction before the gate moves.

### During the take

- Reserve one continuous shot from the final prediction through the reaction. A push toward the flag can establish the target. Finish that move before the operator starts the test. A level comparison needs a stable visual reference. Use pose changes, flowing water and a gate sound only when the picture motivates them.
- Give the eye a continuous path across sets. Measure displacement as the square root of (360 × change in normalized x)² + (640 × change in normalized y)². Inspect the center and silhouette immediately on both sides of each cut. Aim for less than 10 pixels when following the same small dot in this format. This is a production tolerance for a particular crop. V4 measured 0.24 and about 7.4 pixels. V3 measured 139 and 286. A marker can still disappear against foam, so check contrast in the rendered image.
- Keep the main water state, the remaining stream and the spray on related clocks. Surface flow slows as the head drops. A last parcel can still travel after the inlet closes. Use a separate seam on each side of a rock, push water up at the upstream face and let the two streams leave a darker wake. Moving the tracer must never switch on the splash.
- Keep the voice out of the last drip. In V4 the surface first passes below the lip at 27.90 s. The drip is at 28.15 and the reaction word starts around 28.38. Compare one second before and after the crossing. The effects fall 8.60 dB and the encoded stereo mix falls 4.34 dB. A loud narrator can conceal a convincing effect.

### Before accepting the export

| Gate | Evidence in this cut |
|---|---|
| The test stays visible | V3 missed all 74 falling samples. V4 shows all 120. The lab shot lasts 13 seconds from frame 633 through 1022. The projection stays locked through the check and raised arms. |
| Measurable change | The reference moves 0 projected pixels on a 640-pixel-high screen while the water moves 63.48 pixels. Both the yellow guide and checker patches survive the encoded picture test for frames 723–842 inclusive. |
| Captions and graphics | The 41 phrases have no within-phrase lane switches. The height ruler clears before the bend. The lake, tank and bath share 57 frames. Check the last frame of every insert for a flash of the underlying shot. |
| Continuous sound | Compare the encoded track on small speakers as well as headphones. Check peak, integrated loudness and the quietest 100 ms. Keep a readable drop in level without muting the background. |
| Finished delivery | Decode both streams, check 1,350 pictures, planned cuts, black frames and duplicates. Compare the saved Film source to the files that drove capture. Keep clean footage, original audio, stems, timing, stills and rebuild scripts alongside the master. |

The falling interval is half open. At 30 fps include frame i when 24.07 ≤ i/30 < 28.09. Frame 722 is the preceding full level. Frame 843 is settled. Evaluate the actual frame samples and keep both surrounding frames in the visual review. An image patch test only confirms that a pattern is present. It cannot establish comprehension. Ask new viewers where the water entered, why Pip missed the flag and what would restart the spill. Keep fresh audience results separate from the public reference sample.

## V3 release decisions

[Watch the result](../../episodes/berryessa/v3/) · [See production formulas](../../episodes/berryessa/v3/RECIPES.md) · [Check measurements](../../episodes/berryessa/v3/audit.json)

| Problem in the previous cut | Editorial decision | Check in the master |
|---|---|---|
| The noun arrived late, and the eye had little time to identify the stopped inlet. | Ask why the drain stopped while the image is changing. Preserve the same viewpoint and lake level witness. | At 1.10 s the level first falls below the lip. The shot lasts through 2.83 s. The 1.73 s interval includes the last water clearing. |
| A long cross-section made the route feel stationary. | Start wide enough to orient the viewer, change scale with the water and finish at an obstacle. | Show the submerged pier, cutaway, surface, shaft, bend and creek. The journey from the spoken “One drop” cue to the return wide is 6.40 s. V2 used 10.11 s. |
| Width competed with the spoken height. | Give width a horizontal span at the top. Give the drop a separate vertical scale. | Scrub through the dive with sound off. Only the height belongs there. |
| The host had no stake in the result. | Let the host be wrong. Make the experiment and the prediction understandable to a viewer who misses the voice. | Maya appears in 9.8 seconds of workshop views, twice V2’s closer dock time. The mark, moving water and final reaction are separate beats. |
| A repeated squeak overshadowed the water. | Use the squeak twice. Contrast the intake roar, confined shaft, impact and last isolated drip. | At the narrated proof the effects fall 7.95 dB across adjacent one-second windows. The encoded stereo mix falls 1.51 dB because speech and music continue. |
| A reset could be mistaken for part of the explanation. | End the demonstration with a simultaneous view of both stopped overflows. Return to the character before the loop. | The split lasts 65 frames. The closing pickup is 11 frames. |

### Checks for the next experiment

- Use a fixed reference with a recognizable shape at miniature size. Watch the sequence in portrait at 360 × 640. In V3 the simulated water travels 86.34 pixels while the projected reference remains fixed. Choose the distance by checking whether the crossing is easy to see.
- Inspect each transition in motion and in single frames. In V3 one reset made the section dry after water returned in the previous shot. A shared height curve fixed it. A separate illumination jump at frame 331 disappeared when the underwater shot was recorded after the light grid settled. Retake the affected sequence and compare its poses to the original timeline.
- Make the marker visible without covering the action. The point can be occluded by a rock when it reaches the splash. An in-bounds projection cannot prove an unobstructed view.
- On future uploads, ask new viewers what changed, what Maya predicted, why Pip stayed afloat and where the remaining lake water could still leave. Compare missed answers, early retention, completion, saves and shares at matching ages. Several variables changed together. These production checks cannot predict audience results.

## Start with a test the audience can see

1. Write the opening as two observations a viewer could make with the sound off. In this episode the waterfall vanishes and the lake stays full. Only then add the question about who turned it off.
2. Show both states in the same frame of reference by two seconds. Save locations, measurements and job titles for the next clear beat. Make the first narrated verb coincide with the visible event. Check the state at 0, 0.5, 1, 1.5 and 2 seconds.
3. Give one character a useful reaction. A small figure can establish the real scale of a structure in a wide shot. Cut in once to read a reaction or a prediction. Maya predicts the duck will disappear, marks the high opening and concedes when Pip keeps floating. No additional character has to explain the same fact.
4. Pick one object the viewer can follow across scales. Pip is a water-level witness in the reservoir and tub. Use a distinct marker for the water that actually enters the spillway. Avoid implying that a mascot or person is pulled through a dangerous real structure.

## Prove the mechanism

- Draw the fixed reference and the moving quantity separately. Reserve a contrasting hue for the reference. Lock framing, tilt and field of view through the crossing. Compare projected positions on a 360 × 640 canvas. The reference should stay within one pixel during the proof shot. Choose a crop that makes the moving quantity visibly cross it.
- Check causality in both directions. Rain and rising water precede overflow. When inflow stops, the last sheet inside the system still has a travel time. Keep the reservoir visible. Do the analogous check on the everyday demonstration. Plug in, tap running, high port spilling, tap off, high port dry, water left behind.
- Give a tracer one route and one clock. Introduce it just before the action. Check at entry, midpoint, turn and exit. Render the tracer on the same sampled path as a visible portion of the flow. A slowing free fall, a dot in a dry gap or spray before arrival breaks the explanation.
- Label what is measured. Show the dimension across the exact span in the picture. Draw the line between projected world points so camera motion cannot detach it. Keep environmental geography, time compression and enlarged props distinct from survey dimensions. Link the primary engineering source.
- Vary shot length with the question. A held before-and-after can explain more than several angles. Move with the drop to show distance. Widen before the outlet to give the viewer a destination. After a high-speed tracking shot, return to the established landmark.

## Let the sound prove it too

1. Put a marker on the first frame below the threshold. Compare that time with the voice and the subtitle. A one-frame tolerance works for the authored subtitle. Listen for the real syllable as well.
2. Measure RMS of the rendered effects stem across one second on either side. For the spillway, start with a 6–9 dB reduction. Listen on a small speaker. The change should be intelligible over the narration. Keep the score alive and leave space for a short residual drip.
3. Tie small noises to actions. A squeak should make the viewer look at the duck. An echo belongs inside the shaft. The stopper needs a contact sound. Remove accents that compete with the reveal.
4. Audit the compressed master in addition to the mix. Check frame count, adjacent changes, black frames, title collisions, low-level intervals, integrated loudness and true peak. Recheck a short interval before and after every high-speed transition.

## How to judge the experiment

Four selected successful examples showed an interaction or system change by about two seconds and a person in the opening sample. The lower-view control also showed motion. These five examples can suggest a test. They cannot isolate a cause. The 20 higher-view screened TikToks had a median 2.76 shares per thousand views against 1.06 in the other 51. Duration, creator and post age differ. Only five screened TikToks were within ten seconds of this runtime.

Review the opening muted with fresh viewers. Ask what stopped, what stayed and what would happen if the water rose again. Record incorrect answers as well as correct ones. If people say the entire reservoir drains, revise the proof. If people remember only the duck, shift its reaction until after the change.

Record the 10-, 24- and 72-hour checkpoints. Track two- and ten-second retention, average watch seconds divided by 45, completion, shares and saves per thousand views. Keep unknown values blank. V2 changes the opening, cast, mechanism, camera, narration, score and final demonstration together. Any difference in audience response belongs to the whole package. To isolate one element next time, hold the remaining edit and release setup constant.
