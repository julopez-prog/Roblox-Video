# Building and replaying the spillway

## Play in Roblox Studio

1. Open a working copy of [LakeBerryessa.rbxlx](assets/LakeBerryessa.rbxlx) as a local place. For the same window selection as the recorder, put it under `work/LakeBerryessa.rbxlx` inside this episode. Keep just one Edit window with this file name. Alternatively import [LakeBerryessa.rbxm](assets/LakeBerryessa.rbxm) into Workspace in a fresh place. The preview assumes the file name above.
2. The saved cutaway is a preview. The first explicit call to Film regenerates the named baked model, including its local editable meshes. Work on a copy if modifying individual parts. The module also positions the camera and sets daylight for the film.
3. To inspect a moment in Edit mode use the command bar. Try 1.7, 14.7, 21.5, 27.7, 32.3, 37.6 or 41.6 seconds.

```lua
require(workspace.LakeBerryessa.Film).frame(1.7)
workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed
```

For live sound and subtitles, use Windows, Python 3.12, Roblox Studio with the built-in MCP server connected, FFmpeg and ffprobe on PATH. Run the following from this directory. Use STUDIO_MCP if the latest installed StudioMCP.exe belongs to a different install. LAKE_TITLE can override the expected window title. The audio plays locally. Opening the place on its own does not play audio and no Roblox uploads or publishing are required.

```powershell
python -m pip install -r requirements.txt
python preview.py
```

The preview sends a scheduled start time to the viewport, estimates half the transport time and schedules mix.wav on the same PC. It samples the camera and parts by elapsed time. Its temporary captions and labels use SurfaceGui. Measurement lines and typographic polish are added in the MP4.

## Motion and water

- One stud represents a foot at the inlet. The high view uses a 144-sector editable bellmouth mesh. Radii step more finely near the lip and throat. The elevation goes from the upstream surface to a logarithmic fall around a 14-foot throat radius. Shade and longitudinal noise vary by radius and angle. The geometry represents a steady sheet. Animated streaks and highlights show advection.
- The approach uses a radius proportional to the square root of remaining swept area, so a streamline speeds up toward the crest. After crossing it the streamline converges on the shaft. The safety floats bob at different phases.
- The section redraws these dimensions on another stage. It compresses the horizontal tunnel, geography, bed, dam profile and water-level time scale. It is an explanatory section rather than a survey. The lake rise and fall are prescribed. The illustrative discharge fraction is `(max(0, h) / 5)^1.5` where h is surface height above the fixed lip in scene feet. This is a simplified free-overflow relationship, with no calibrated capacity, pressure model or numerical fluid solver. Rain illustrates rising inflow over an accelerated interval.
- The shaft uses an initial speed of 12 feet per second and gravitational acceleration of 32.2 feet per second squared. Travel time over distance d is `(sqrt(144 + 64.4*d) - 12)/32.2`. Sample the earlier head using this delay for each downstream band. Below the lip new flow stops while existing bands keep travelling. The elbow is a quarter circle with a 24-foot centerline radius. The 81 feet per second downstream speed, foam and local outlet spray are visual approximations.
- The blue marker is a graphic with eased screen timing. It stays near the surface for orientation, runs down one side of the shaft, follows the bend and emerges in the creek. The bath is a separate staging area. Match the dark centers at the last cut. The loop returns to the high-water example.

## Rebuild and verify

The project includes the source takes and the master. Re-run the following only on a working copy. The optional live capture requires the original 838 × 812 Studio viewport and centered 456 × 812 crop. The camera frame number is encoded by a temporary strip in the left overscan. LAKE_CENTER defaults to 422,602 in window pixels. Do not resize or cover the viewport while recording. If the full capture is missing indices, live.py requests those frames again before writing the pose table. Each image is sampled at i/30 seconds. Export serializes only the film folder and checks its source and descendant count on readback.

```powershell
python record.py load 0 1.5 9.5 14.7 23.5 27.8 32.2 37.6 42
python live.py 0 1350 4
Copy-Item work/layout-0000.csv framing.csv
python export.py
ffmpeg -y -framerate 30 -i work/frames/%04d.png -an -c:v libx264 -threads 8 -preset fast -pix_fmt yuv420p -crf 11 -movflags +faststart assets/Lake-Clean.mp4
```

For a subtitle or mix revision with the published picture, keep framing.csv and decode the clean plate instead of recording again. Decoding this compressed plate can introduce small picture differences.

```powershell
New-Item -ItemType Directory -Force work/frames
ffmpeg -y -i assets/Lake-Clean.mp4 -start_number 0 work/frames/%04d.png
```

Each script row contains space-separated word start times, the chunk end and the displayed text, separated by vertical bars. Times were aligned by listening to the recorded read and inspecting its envelope. Numbers use one caption unit. Font defaults to Arial Black from Windows. LAKE_FONT may point to a comparable installed typeface.

```powershell
python titles.py
python mix.py
python finish.py test
python finish.py
python audit.py
```

The mix removes low rumble from the dry voice, evens out phrase levels and ducks the score and environmental bed under speech. The 45-second instrumental has a plucked pulse and low percussion. The water recording supplies the high spray and creek sounds. Filtered noise adds low flow energy and short synthesized droplet transients call attention to changes of scale and direction. The mix uses 48 kHz stereo. The final meter checks the encoded AAC stream.

Only release files enter the asset inventory. Frame caches, service continuation files, private identifiers, temporary XML backups and intermediate listening copies stay local.
