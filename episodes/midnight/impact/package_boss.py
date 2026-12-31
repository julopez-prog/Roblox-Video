"""Install the self-contained game adapter as dormant modules beside the edit-time director."""
from record import luau,p,ROOT
src="""
local cut=workspace:FindFirstChild('ClockImpact')
assert(cut and cut:GetAttribute('Production')=='ClockImpact_v1')
local prev=cut:FindFirstChild("BossEntrance")
assert(not prev or prev:GetAttribute("Owner")=="Impact")
local pkg=Instance.new("Folder")
pkg.Name="BossEntrance"
pkg:SetAttribute("Owner","Impact")
local function insert(name,source)
 local m=Instance.new("ModuleScript")
 m.Name=name
 m.Source=source
 m.Parent=pkg
end
"""
for f in sorted((ROOT/'boss').glob('*.luau')):
    src+=f'\ninsert("{f.stem}",[==[{f.read_text(encoding="utf8")}]==])\n'
src+="""
pkg.Parent=cut
local ok,result=pcall(function() return require(pkg.Checks)() end)
if not ok then pkg:Destroy();error(result) end
if prev then prev:Destroy() end
return result"""
try:
    result=luau(src)
    print(result)
    assert result.startswith("Passed")
    (ROOT/'boss'/'test-result.txt').write_text(result+'\n',encoding='utf8')
finally:
    p.stdin.close()
