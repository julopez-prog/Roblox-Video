# Clock tower entrance

[Server](Server.luau) · [Client](Client.luau) · [Motion](Motion.luau) · [Reusable effect pool](Pool.luau) · [Studio checks](Checks.luau)

The film director evaluates a procedural spider against edit time. This separate game adapter supports an Animator rig and a real RemoteEvent. In the exported model all five ModuleScripts stay dormant under ClockImpact.BossEntrance. No character control or camera ownership changes during the entrance.

## Connect to a playable experience

1. Put Motion, Pool and Client in a Folder named BossEntrance in ReplicatedStorage. Put Server under ServerScriptService. Keep the server's actual boss, navigation, health and damage logic authoritative. Reserve the name TownEntrance for this RemoteEvent.
2. Supply a locally visible, jointed BossVisual model in ReplicatedStorage with a pivot at its feet and PrimaryPart at its root. Use an AnimationController with an Animator and two child Animation objects directly under the model called Slam and Idle. Give them authorized IDs for that game. Key the Slam contact at 0.250, use a crouch through at least 0.85 and hold the last pose through the fade. Keep the vertical descent out of the clip because the adapter drives the root. Use a separate invisible server collider to avoid rendering two bosses.
3. Add two dedicated AudioFaders under SoundService called MusicBed and AmbienceBed. Wire each existing bed through its fader. Wire three one-shot AudioPlayers named Sub, Stone and Horn to a local AudioDeviceOutput outside these beds. Use the project's [sub transient](../assets/sub-impact.wav), [debris source](../assets/tremor.wav) and the owned/cleared horn for the experience. Local WAVs and MP3s do not automatically have Roblox asset IDs. No animation or audio was published to Roblox.
4. Tag one anchored tile TownBossPad and set its boolean Armed attribute to true at the start of an eligible encounter. Require the module once from the server and call enter only from the server's encounter logic.

```luau
local entry = require(game.ServerScriptService.Server)
entry.init()

-- In your server encounter handler, after the objective has been met
local function onObjectiveComplete(player, pad)
    if entry.enter(pad, player) then
        -- Start authoritative encounter logic here. Clients handle presentation.
    end
end
```

5. Start the presentation from StarterPlayerScripts after the audio graph is connected.

```luau
local rs = game:GetService("ReplicatedStorage")
local sound = game:GetService("SoundService")
local client = require(rs:WaitForChild("BossEntrance"):WaitForChild("Client"))
local stop = client.start(
    rs:WaitForChild("BossVisual"),
    {sound:WaitForChild("MusicBed"), sound:WaitForChild("AmbienceBed")},
    {sound:WaitForChild("Sub"), sound:WaitForChild("Stone"), sound:WaitForChild("Horn")}
)
script.Destroying:Connect(stop)
```

A client can signal readiness only. Server checks include a live nearby witness, anchored tagged workspace pad, armed state and cooldown. A sequence number prevents replay of stale notifications. The sequence starts on receipt. Network latency may shift different players by a few frames. Only ready players see the one-shot presentation. Use the server state to populate the normal idle for late joiners.

## Timing and verification

| Elapsed | Implementation |
|---|---|
| 0–80 ms | Faders drop to 0.251189 of their saved gains. Quad Out builds the ring. |
| 80–250 ms | Cubic In moves the pivot through 22 studs. Recover bed gain by contact. |
| 250–295 ms | Lock the pose at 250 ms. Keep camera input and world simulation running. Fire the isolated impact stack. |
| 250–850 ms | Sample 30 Hz Perlin offsets, peak scale 1.4 studs, roll bounded to two degrees. Fade toward identity. Anchor seven radial dust emitters, 14 chips and 28 arcs at the pad. |
| 850–1200 ms | Crossfade from Action4 to looping Idle over 150 ms. Restore saved faders, clear particles and unbind both camera callbacks by 1.2 s. |

The Studio [test result](test-result.txt) covers code loading, interpolation, gain, pose hold, offset bounds in time, reduced motion and two cleanup cycles. Set the local player's ReducedMotion attribute or enable the platform preference to skip shake and flash. Each activation reuses the effect instances. The game adapter still needs a rig and audio IDs in a playable test place. Measure frame time on a target phone and test two clients, bad requests, a late join and interrupted cleanup before release. The 16.67 ms mobile frame budget is a target. The exported film uses fixed frame sampling and offers no mobile performance guarantee.
