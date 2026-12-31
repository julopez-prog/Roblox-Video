-- Require once from a server Script. No client-supplied target, damage or animation IDs.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Tags = game:GetService("CollectionService")
local Server = {}
local nextAllowed = 0
local serial = 0
local ready = {}
local remote

function Server.init()
 assert(RunService:IsServer(), "Start on the server")
 if remote then return remote end
 assert(not ReplicatedStorage:FindFirstChild("TownEntrance"), "Reserved name in use")
 remote = Instance.new("RemoteEvent")
 remote.Name = "TownEntrance"
 remote.OnServerEvent:Connect(function(player, message)
  -- Ready is the entire client protocol. It never authorizes a spawn.
  if message == "ready" and player.Parent == Players then ready[player] = true end
 end)
 Players.PlayerRemoving:Connect(function(player) ready[player] = nil end)
 remote.Parent = ReplicatedStorage
 return remote
end

function Server.enter(tile, witness)
 assert(remote, "Call init first")
 if typeof(tile) ~= "Instance" or not tile:IsA("BasePart") or not tile.Anchored
  or not tile:IsDescendantOf(workspace) or not Tags:HasTag(tile,"TownBossPad")
  or tile:GetAttribute("Armed") ~= true or os.clock() < nextAllowed then return false end
 if not ready[witness] or witness.Parent ~= Players then return false end
 local character = witness.Character
 local root = character and character:FindFirstChild("HumanoidRootPart")
 local humanoid = character and character:FindFirstChildOfClass("Humanoid")
 if not root or not humanoid or humanoid.Health <= 0 or (root.Position - tile.Position).Magnitude > 80 then return false end
 tile:SetAttribute("Armed",false)
 nextAllowed = os.clock() + 2
 serial += 1
 local surface = tile.CFrame * CFrame.new(0, tile.Size.Y * .5, 0)
 for player in ready do
  if player.Parent == Players then remote:FireClient(player,serial,surface) end
 end
 return true
end
return Server
