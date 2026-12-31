# Acting reference for New Year 2027

[Return to the episode](README.md) · [Face drawings](emotions.luau) · [Performance choices](actions.luau) · [Ember, dance, grip and building motion](festival.luau)

## What we used from the research

Roblox lists named dances, waving, cheering and other emotes. Those social gestures make sense in the square. The two routines in this film have their own poses, timing and weights. Both render on the existing block rigs, without a chat command or a downloaded animation. [Roblox Support on emotes](https://en.help.roblox.com/hc/en-us/articles/203314300-Animation-System-Emotes)

The Roblox facial pose guide isolates movements of the eyebrows, lids, cheeks and lips. The engine's action units separate left and right movements. We used those distinctions to design silhouettes that read at phone size. The film uses flat drawn face cards on solid heads. The creature has separate 3D eye, cheek and jaw geometry. [Roblox facial pose reference](https://create.roblox.com/docs/avatar/dynamic-heads/facs-poses-reference) · [Facial action units](https://create.roblox.com/docs/reference/engine/enums/FacsActionUnit)

Roblox's pose and easing references describe how rigs can move between poses. These performances evaluate the desired pose directly as a function of film time, so the same code can play a continuous shot or jump to the instant a hand lands. [Pose](https://create.roblox.com/docs/reference/engine/classes/Pose) · [Pose easing](https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle)

## How to read the drawings

The new sheet includes twelve designs. Five can be used across the main cast. Seven belong to the narrator's accident. [Original expression set](expressions.luau) · [Additional cards](faces.luau)

| Card | Read at a glance | When to use it |
|---|---|---|
| Rattle | Pin pupils and a jagged mouth | Eric realizes he has aimed at his friend. Aria understands the extra hands. |
| Delight | Shut smiling eyes and open smile | The President has finally decided what to press. |
| Bawl | Squeezed eyes, two broad tear streams | Two friends hug as the town panics. James has just lost a clean ceiling. |
| Doubt | Different lid heights and a tilted lip | The President silently questions the ban. |
| Pucker | Drawn-in lips and flushed cheeks | Spare card for a blink of anticipation. The mask uses its own inflated mesh. |
| AshKO | White crosses on charcoal | The first hit lands. Keep the glasses visible. |
| Ash | Round eyes and tiny pupils | The narrator is still processing the accident. |
| Blink | White slits inside the frames | Two brief closures interrupt his stunned look. |
| Sputter | Pinched round lips | A small exhale under the smoke. |
| Dazed | A sideways smile and narrow eyes | Brief false recovery before demanding a ban. |
| Crispy | Different lid heights and clenched teeth | The smile vanishes. |
| Fuming | Big mouth, narrowed eyes, no eyebrows | The demand and its louder repetition. |

Draw at 600 × 480. Put both eyes inside the existing glasses and keep the crack on the same lens. Move the entire head to aim a look. Only one card is visible at once. A card in the library or a mood in the cue sheet does not prove a viewer saw it. Camera direction, a listener override and prop occlusion determine what reaches the frame.

The damaged skin, new upright tufts, orange cinders and six curling smoke puffs follow the same head transform from 22.38 until 28.05 seconds. Seeking outside that range restores the original skin. Frame the X eyes between bursts and hold the injury through the office shot.

## Two moves for ten neighbors

For dancer number i, use a phase of π × (2.08t + 0.035 × (i mod 3)). Let f be its sine and g its cosine. Slide sideways by 0.41f studs. Raise the body by 0.18|g| plus a short 0.28-stud hop at the change of foot. Roll the torso against the feet and keep the base yaw toward the street. The foot swing alternates by 38g degrees.

1. **Side reach.** On dancers with i mod 4 equal to zero or one, sweep the arms together by 68f around a spread of ±63 degrees. Let the head look against the weight shift. This silhouette stays wide.
2. **Alternating pump.** On the other dancers, lift opposite shoulders with 1 + g and 1 − g. Give the elbows room by opening the sideways angle on the beat. This movement stays taller and narrower.

Use the routines on the street, during the countdown and after the catch. Keep the students at their desks. At 72.25 the neighbors start looking inward. Their smiles break as Aria tips the purple rocket. At 73.10 the running animation takes over and the stagger between rows is only a few frames.

## Creature and physical contacts

- The shop and school share an eight-spoke web. The spark turns the spokes orange, then curls the silk apart. The next shot squeezes only the eye nearest the first strike.
- During the return volley, narrow both irises and quiet the pupils. Move the globe against the teeth before shrinking it. The shoe and clock inside the mouth are the same geometry as in the opening.
- Close the mouth and grow the cheek volumes near the end of the spicy question. The first blast happened inside the mouth. Earth comes back out only after the held pressure.
- Avoid swapping a prop between actors on a cut. Eric's rocket begins at his hand, the viewer's sleeve runs to the actual mop grip, and the clock attaches at the mop tip. Show the cause before the reaction.
- Delay the final greeting until James has caught the dial. Let the viewer see Aria's error without letters in front of it. Restore the greeting during the collapse and keep it inside the portrait crop after the camera is hit.
