"""Compile the approved lines, acting choices and measured voice energy into the film."""

from pathlib import Path
import math
import numpy as np
import soundfile as sf

root = Path(__file__).resolve().parent
# The first pose is the intention, the second the landing of the line.
direction = {
    1: "Guilty Gulp",
    2: "Side Yell",
    4: "Clean Joy",
    5: "Joy Clean",
    6: "Joy Clean",
    7: "Clean Joy",
    8: "Oh Grin",
    9: "Oh Cheer",
    10: "Doubt Delight",
    11: "Clean Surprise",
    12: "Clean Joy",
    13: "Oops Yell",
    14: "Smirk Grin",
    15: "Clean Surprise",
    16: "SideClear Surprise",
    17: "Ash Dazed",
    18: "Crispy Fuming",
    19: "Oops Oh",
    20: "Accuse Yell",
    21: "Dead Smirk",
    23: "Smirk Oh",
    25: "Side Yell",
    26: "Oops Yell",
    27: "Side Accuse",
    28: "Rattle Bawl",
    29: "SideClear Surprise",
    30: "Accuse Dead",
    33: "Yell Accuse",
    42: "Rattle Pucker",
    39: "Smirk Grin",
    41: "Grin Cheer",
    44: "Side Dead",
    46: "Smirk Cheer",
    47: "Smirk Grin",
    48: "Focus Wink",
    34: "Rage Proud",
    50: "Wink Grin",
}


def performance():
    lines = (root / "lines.txt").read_text(encoding="utf8").splitlines()
    cues = []
    manifest = ["line,start,end,speaker,first,change,landing"]
    for i, row in enumerate(lines, 1):
        a, b, who, text = row.split("|")
        a = float(a)
        b = float(b)
        first, last = direction.get(i, "Base Base").split()
        change = round(
            a
            + (b - a)
            * (0.52 if text.endswith("!") else 0.63 if text.endswith("?") else 0.58),
            3,
        )
        if who=="pause": continue
        override={1:.44,2:2.76,4:5.89,5:7.37,8:11.44,13:17.74,15:20.66,16:21.62,17:24.41,18:25.46,23:30.72,25:32.29,26:35.44,27:37,29:40.15,34:45.56,42:59.82,41:56.88,46:65.64,47:66.81,48:67.77,50:71.33}
        change=override.get(i,change)
        cues.append(f'{{{a},{b},"{who}","{first}",{change},"{last}",{i}}}')
        manifest.append(f"{i},{a},{b},{who},{first},{change},{last}")
    (root / "acting.csv").write_text("\n".join(manifest) + "\n")
    y, r = sf.read(root / "assets/dialogue.wav")
    assert r == 48000 and len(y) == r * 75
    raw = np.sqrt(np.mean(y.reshape(4500, 800, 2) ** 2, axis=(1, 2)))
    e = np.clip(np.convolve(raw, [0.15, 0.55, 0.30], mode="same") / 0.093, 0, 1)
    return (
        "{" + ",".join(cues) + "}",
        "{" + ",".join(str(round(float(x), 2)) for x in e) + "}",
    )


def enhance(s):
    def patch(a, b):
        nonlocal s
        assert a in s, a
        s = s.replace(a, b, 1)

    patch("local function pose(a,", "local acting={time=0}\nlocal function pose(a,")
    patch(
        " local base=pos*rot(0,yaw,0);",
        """ if acting.apply then
  pos,yaw,tilt,headYaw,nod,rx,rz,lx,lz,face,step=acting.apply(a,pos,yaw,tilt,headYaw,nod,rx,rz,lx,lz,face,step)
 end
 local base=pos*rot(0,yaw,0);""",
    )
    patch(
        "local a={id=id,cards={}}",
        "local a={id=id,cards={},phase=(string.byte(name,2) or 72)*.79+#name*.17}",
    )
    patch(
        "evening.Brightness=0;skyLamp.Brightness=0;fireLight.Brightness=0",
        "if acting.time<63.8 and not (acting.time>=41.47 and acting.time<43.25) then evening.Brightness=0;skyLamp.Brightness=0 end;fireLight.Brightness=0",
    )
    patch(
        "normalDay();resetCast();film.mask=nil",
        "if v<63.8 then normalDay() end;resetCast();film.mask=nil;film.score:PivotTo(at(0,-95,0))",
    )
    patch("function film.school(t)", "film.teacher=prof\nfunction film.school(t)")
    patch(
        "local sp=model('Midnight • the red mask')", "local sp=model('ARG SPIDERMAN')"
    )
    patch(
        "local twitch=hop(t,29.68",
        """local beat=acting.time
 local speak=beat>=52.94 and beat<54.78
 if speak then
  open=.1+.38*acting.volume+.16*sin(beat*7)^2
  spicy=.55+.45*sin(beat*8)
  reach+=.15*sin(beat*7.4)
 end
 local twitch=hop(t,29.68""",
    )
    patch(
        "shell:PivotTo(cf)",
        """cf*=rot(1.1*sin(beat*4.8),2.4*sin(beat*3.1),1.3*cos(beat*3.8))
 shell:PivotTo(cf)""",
    )
    patch(
        "e.Size=V(1.39",
        """local blink=1-.75*(hop(beat,34.24,34.42,1)+hop(beat,49.44,49.62,1)+hop(beat,53.9,54.08,1))
   p.CFrame=cf*O:ToObjectSpace(b)*C(-s*.047+.16*sin(beat*5.1),.055+.081*cos(beat*4.2),.939)
   e.Size=V(1.39""",
    )
    patch("1.03+.32*angry+.19*spicy", "(1.03+.32*angry+.19*spicy)*blink")
    patch(".55-.21*angry,.165", "(.55-.21*angry)*blink,.165")
    patch(
        "local guilt=look",
        (root / "emotions.luau").read_text(encoding="utf8")+"\n"+(root / "expressions.luau").read_text(encoding="utf8") + "\n" + (root / "faces.luau").read_text(encoding="utf8") + "\n local guilt=look",
    )
    cues, energy = performance()
    actions = (
        (root / "actions.luau")
        .read_text(encoding="utf8")
        .replace("CUE_TABLE", cues)
        .replace("ENERGY_TABLE", energy)
    )
    patch("local function frame(v)", actions + "\n" + (root/"encore.luau").read_text(encoding="utf8") + "\nlocal function frame(v)")
    patch(
        "v=math.clamp(v,0,74.999)",
        "v=math.clamp(v,0,74.999)\n local now=v\n v=acting.map(now)\n acting.update(v,now)\n v=acting.retime(v)",
    )
    patch("return stats(v)", "acting.camera(v)\n acting.encore(now)\n return stats(now)")
    patch("elseif t<34.2 then menace(t)", "elseif t<34.89 then menace(t)")
    s = s.replace("v<34.2", "v<34.89").replace("v>=34.2", "v>=34.89")
    patch("33.02+3.57*glide(t,34.18,37.88)", "33.14+3.53*glide(t,34.89,37.77)")
    patch("local high=glide(t,33.01,34.19)", "local high=glide(t,33.01,34.89)")
    patch(
        "local center=at(1.88+.41*sin(t*6),42.17-9.65*a,-47.8+5.78*a)",
        """local lunge=hop(t,33.94,34.87,1)
 local center=at(1.88+.5*sin(t*6),42.17-9.65*a-.75*lunge,-47.8+5.78*a+3.29*lunge)""",
    )
    patch(
        "film.spider(center*rot(11,0,-5),0,1,.02,0,t)",
        "film.spider(center*rot(11-9*lunge,0,-5+9*lunge),0,1,.02+.46*lunge,0,t)",
    )
    patch(
        "effects(t,12);film.people(37.62)",
        "effects(t,12);film.people(36.66+glide(t,37.77,41.47)*3.04)",
    )
    patch(
        "local hit=hop(t,38.03,38.57,1)",
        "local hit=hop(t,38.03,38.57,1)+hop(t,38.62,39.04,.72)",
    )
    patch(
        "local edge=at(.59,4.33+1.48*raise+.38*hit,-4.6)*rot(0,0,-20+21*check)",
        "local edge=at(.59,4.33+1.48*raise+.86*hit-.56*hug,-4.6)*rot(0,0,-20+21*check+11*hit-12*hug)",
    )
    patch("local happy=s(9.37,9.58)", "local happy=s(9.56,9.81)")
    # The physical prop already travels into the face. Keep the auxiliary burst shell offstage.
    patch("showBurst(3,18.86,-1.93,4.69,1.1,2.25,'FF9316',22,.02,V(-1.93,4.69,1.1))","showBurst(3,18.86,-1.93,4.69,1.1,2.25,'FF9316',22,.001,V(-1.93,4.69,1.1))")
    patch("if e>=-a.delay and e<0 then", "if e>=-a.delay and e<0 and a.delay>.003 then")
    patch("effects(t,1)","-- room contact uses absolute time")
    patch("effects(t,2)","-- room contact uses absolute time")
    patch("local flinch=hop(t,41.9,42.59,1)", "local flinch=smooth(acting.now,43.49,43.62)-.18*smooth(acting.now,43.84,44.15)")
    patch("650)", "810)")
    patch(
        "local reach=smooth(t,7.03,7.42)-smooth(t,7.44,7.84)",
        "local reach=smooth(t,7.14,7.42)-smooth(t,7.44,7.73)",
    )
    patch("local drop=smooth(t,70.08,70.35)", "local drop=smooth(t,70.12,70.34)")
    patch("local function tongue(t)",(root/"stagecraft.luau").read_text(encoding="utf8")+"\nlocal function tongue(t)")
    patch("effects(t,12)\nend\nclean(eric", "effects(t,12)\n acting.bite(t)\nend\nclean(eric")
    patch("acting.camera(v)", "acting.tear(acting.time)\n acting.camera(v)")
    patch("'CAFE'", "'SHAWARMA'")
    patch("function film.space(t)","film.rockets=rockets\nfunction film.space(t)")
    patch("local function frame(v)", (root/"festival.luau").read_text(encoding="utf8")+"\nlocal function frame(v)")
    patch("acting.encore(now)", "acting.encore(now)\n acting.festival(now)")
    patch("local function spider(cf,", """local cheeks={}
 for _,s in {-1,1} do cheeks[s]=orb(sp,'Pressure',O,.1,.1,.1,'BB1721') end
 local function spider(cf,""")
    patch("local twitch=hop(t,29.68","""local pressure=smooth(beat,53.93,54.61)
 if not speak then pressure=0 end
 open*=1-.98*pressure
 local twitch=hop(t,29.68""")
    patch("local blink=1-.75","""local wink=(s==-1 and hop(beat,43.1,43.91,.88) or 0)
   local glare=smooth(beat,49.01,49.39)-smooth(beat,49.92,50.32)
   local c=cheeks[s]
   c.CFrame=cf*C(s*(3.17+.57*pressure),-1.58,2.89)
   c.Size=V(2.78,2.29,2.19)*(.01+pressure)
   c.Transparency=pressure>.15 and 0 or 1
   local blink=1-.75""")
    patch("p.CFrame=cf*O:ToObjectSpace(b)*C(-s*.047+.16*sin(beat*5.1),.055+.081*cos(beat*4.2),.939)", """blink*=math.max(.09,1-wink-.60*glare-.38*pressure)
   p.CFrame=cf*O:ToObjectSpace(b)*C(-s*.047+.16*sin(beat*5.1)*(1-glare)-.17*wink,.055+.081*cos(beat*4.2)*(1-glare)-.09*glare,.939)""")
    patch("local eat=s(49.93,51.06)","local eat=s(49.74,50.83)")
    patch("local gulp=s(50.75,51.17)","local gulp=.35*s(50.26,50.93)+.65*s(50.93,51.34)")
    patch("if t>=51.18 then gy=-47 end","if t>=51.35 then gy=-47 end")
    patch("gz=7.1+2.2*eat","gz=7.1+1.7*eat-4.1*gulp")
    patch("local close=s(51.06,51.31)","local close=s(51.08,51.44)")
    patch("local function frame(v)", (root/"impact.luau").read_text(encoding="utf8")+"\nlocal function frame(v)")
    patch("acting.festival(now)", "acting.festival(now)\n acting.impact(now)")
    patch("local beat=acting.time", """local beat=acting.time
 if beat>=33.25 and beat<33.295 then beat=33.25 end
 if beat>=43.49 and beat<44.16 then
  local stun=smooth(beat,43.49,43.62)
  open=.68-.49*stun
  if beat>43.63 then t=42.19+.024*sin(beat*31) end
 end""")
    patch("local wink=(s==-1 and hop(beat,43.1,43.91,.88) or 0)", "local wink=(s==-1 and hop(beat,43.45,43.64,.88) or 0)")
    patch("e.Size=V(1.39", """local stunned=smooth(beat,43.51,43.63)-smooth(beat,44.13,44.16)
   blink*=1+.61*stunned
   e.Size=V(1.39+.53*stunned""")
    patch("p.Size=V(.62-.26*angry,(.55-.21*angry)*blink", "p.Size=V((.62-.26*angry)*(1-.61*stunned),(.55-.21*angry)*blink*(1-.78*stunned)")
    return s
