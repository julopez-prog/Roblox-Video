# ARG SPIDERMAN · production recipe

This revision shares the earlier [75-second director](../full75/director.luau), [character builders](../Opening.luau), [interiors](../film/), [crowd and space set](../red/) and [the original voice edit](../full75/mix.py). See the [first build notes](../full75/RECIPES.md) for the underlying rigs, effects, dialogue assembly and set geometry. Keep these files together in the same checkout. The new set starts at (4600, 130, −300) studs. It never replaces Clock75.

## Timing and acting

1. Read the 49 rows in [lines.txt](lines.txt) and the corresponding [48 kHz dialogue](../full75/assets/dialogue.wav). Divide the stereo signal into 2,250 windows of 1,600 samples per channel. Compute RMS in each, smooth with the three weights 0.15, 0.55, 0.30 and clamp the result divided by 0.093 into the interval 0 to 1. This gives a continuous record of spoken emphasis.
2. [perform.py](perform.py) maps each speaking beat to a chosen intention. For an exclamation, land the second expression at 52% of the spoken interval. Use 63% for a question and 58% for a statement. [acting.csv](acting.csv) records the resulting choices. Base means that the authored action controls the face, for example when the narrator is explaining a cutaway. This is a timing rule with directed moods. It does not guess emotion from the recording.
3. [actions.luau](actions.luau) applies reactions after speaker cues. Eric should recoil when the viewer slaps his hand even though the MC owns the line. James goes from panic to a deadpan look after the catch. The clock conversation shows the two speakers together before the camera turns to the dial. The [new cards](faces.luau) include a sideways glance, a flat stare and a square-toothed grin. When adding a card after staging, copy the current head pivot before offsetting it 0.699 studs. A card left at the construction origin will look like a blank face.
4. Use the spoken energy for small nods, shoulder lifts and gestures. Use a deterministic, different phase for each witness. Maintain readable poses between reactions. The creature tracks the viewer with independent pupils. Its jaw during the spicy line follows 0.10 + 0.38 × speech energy + 0.16 × sin²(7t).
5. The performance clock is 1.82 × t. For the 26 selected action intervals use u = (t − start) / duration. The local source time is t − 0.82 × duration × sin(2πu) / (2π). The speed peaks at 1.82× at midpoint. Both boundaries and the midpoint stay in sync with the sound. Vary the anticipation and follow-through while keeping the contact frame. The film and voices still take 75 seconds.

## Camera decisions

Preserve the unbroken pullback to the sneaker. Mix long tracks with short angles according to what the viewer needs to see. The following are editorial ranges in seconds. The first available 30 fps frame at or after a boundary starts the shot. The camera keeps moving within the angles.

| Interval | Reason for the change |
| --- | --- |
| 0–4 | Show a single physical journey from the cracked glasses to the viewer's foot. |
| 4–8.66 | Travel from the dial to Eric's wave. Change height and direction at the slap. |
| 10.98–11.94 | Get the teacher, principal, problem on the board and rocket in the same frame. |
| 12.83–13.79 | See who grades the explosion. Give the score time to register before the stars cross the lens. |
| 15.76–16.53 | Drop down to the cheering babies. Wait until James is visible to give him a name tag. |
| 21.35–22.08 | Track the rocket around its own pivot. Move the caption to the upper third so it clears both pairs of eyes. |
| 26.96–27.51 | Cut to the kid for “Forever!” and return to the desk for the decision. |
| 30.75–32.09 | Arc past Aria and the MC as he answers. Give the dial the next shot. |
| 33–34.89 | Red limb, name, stare, second lunge. The original entrance lasted 1.20 seconds. Continue into the office question before cutting away. |
| 36.31–37.77 | Move to the other side of the desk so the President's accusation and the MC's reaction share the shot. |
| 38.73–39.51 | Briefly isolate the two friends grabbing each other before the viewer grabs the mop. |
| 49.29–49.97 | Orbit the angry head as the fireworks hit. |
| 56.80–57.70 | Look down on the red button, then return to the President's delight. |
| 66.94–67.86 | Change height midway through the countdown and hold the crowd around Aria. |
| 70.16–75 | Follow the duck, projectile, ten, falling clock and catch. Finish on the group. |

The primary camera is a 3D look-at move. A secondary orbit translates along the sight line to a depth d, rotates there and travels back d plus the push. Reconstruct a level look vector at the end to keep the editor horizon steady. Reactions and handoffs determine the varied lengths. Replaying the scene produces the same edit.

## Continuous sound

- Use the [new mixing script](mix.py) and the [original effects edit](../full75/assets/effects.wav). Stagger five-second town ambience segments with a 350 ms overlap. Filter the distant bed above 900 Hz during space scenes. A low ambience remains at the swallow. Pan the supporting sounds and time individual impacts separately from the background.
- Start [Red Minute](../red/assets/redminute.wav) on frame zero. Crossfade passages at 7.94, 16.19 and 24.50. The user-supplied song enters at sample 1,584,000, corresponding to frame 990. Play its opening 42 seconds at original speed to the last frame. Use a 42 Hz high-pass and a 3.7 dB reduction centered at 2,350 Hz for speech space. There is no audio from a remote player.
- Measure the dialogue envelope in 10 ms windows. Smooth an eleven-window maximum, then use up to 3.6 dB of music ducking and 1.7 dB on the effects. Lower the music briefly at the swallow. Lift it at the reveal and after the last line. Apply a 192 kHz oversampled limiter and deliver 48 kHz stereo. [Sound check](sound-check.json) measures the individual stems over every video interval.
- The [music stem](assets/music.wav) preserves the exact edit for replay. Running `python mix.py` rebuilds the effects and mix from the conformed music. To re-cut an authorized local copy of the uploaded song, pass its path as the first argument. The original MP3 is not needed for the normal build.

## Rebuild and inspect

Use Windows, the matching visible Roblox Studio edit place, its StudioMCP client, FFmpeg, ffprobe and Python with Pillow, NumPy, soundfile, SciPy and OpenCV. Run these commands in this folder. Save any manual changes before loading. The loader replaces only a previous ClockARG folder tagged ClockARG_v1. The old production and other places are separate.

```powershell
python captions.py
python mix.py
python record.py load
python record.py stills 0 3.3 11.41 13.31 16.14 21.8 31.72 33 34.26 39.1 57.4 74.5
python export.py
python preview.py
```

For the sequential StudioMCP capture use `python record.py render 0 2250`. The live recording here used `python live.py 0 2250 3` with windows-capture 2.0.1. This method uses the specific Studio window and an 838 × 812 viewport. Set CLOCK_CENTER to the viewport center in window pixels if needed. The recorded window used 422,602. A narrow temporary timecode strip sits outside the delivered crop. Read the 12 index bits, validate the colors and guard bits, and store only the portrait region. Repeat missed indices and let the lights settle after jumps. The temporary strip is removed in the cleanup step. The portable Studio export has no recording strip.

Run `python check.py` to inspect adjacent-frame differences, unexpected one-frame light changes and sample sheets. For isolated lighting repairs, put the zero-based frame indices in a space-separated file, set CLOCK_PICKS to its path, run `python live.py 0 2250 16` and unset the variable afterward. The extra pre-roll allows lights to settle before the visible frame is sampled. Recheck before finishing. [Framing](framing.csv) records the release poses in time order.

Run `python finish.py` for masking, color and text. Daylight receives a small saturation lift. The night street gets a shadow lift. The monster shots carry a red-selective grade, slight edge darkening and texture. Reduce saturation briefly on the returning shoe. Draw the 70 phrases after sharpening and scaling to the master resolution. Run `python release.py` to decode, test for identical adjacent frames, build the contact sheets and phone copy, meter both files and repeat the project visual detector. Keep personal paths, raw window captures, intermediate frames and service files out of Git.
