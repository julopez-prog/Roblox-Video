-- Pure normalized timing. The film uses absolute edit time, gameplay uses time since delivery.
local Tween = game:GetService("TweenService")
local Motion = {}
local function curve(t,a,b,style,dir)
 return Tween:GetValue(math.clamp((t-a)/(b-a),0,1),style,dir)
end
function Motion.pose(t)
 local cue=curve(t,0,.08,Enum.EasingStyle.Quad,Enum.EasingDirection.Out)
 local fall=curve(t,.08,.25,Enum.EasingStyle.Cubic,Enum.EasingDirection.In)
 local wave=curve(t,.25,.85,Enum.EasingStyle.Quad,Enum.EasingDirection.Out)
 local recover=curve(t,.08,.25,Enum.EasingStyle.Sine,Enum.EasingDirection.InOut)
 local lift=math.clamp((t-.295)/.30,0,1)
 local y=22*(1-fall)+.45*4*lift*(1-lift)
 return y,cue,wave,10^(-12*(1-recover)/20)
end
function Motion.offset(t,reduce)
 local e=t-.25
 if reduce or e<0 or e>=.6 then return CFrame.identity end
 local damp=math.exp(-6.7*e)*(1-(e/.6)^4)
 local function n(seed) return math.clamp(math.noise(30*e,seed,.38)*2,-1,1)*damp end
 return CFrame.new(n(1.1)*1.4,n(3.6)*1.4,0)*CFrame.Angles(0,0,math.rad(2*n(8.3)))
end
return Motion
