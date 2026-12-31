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
    10: "Dead Smirk",
    11: "Clean Surprise",
    12: "Clean Joy",
    13: "Oops Yell",
    14: "Smirk Grin",
    15: "Clean Surprise",
    16: "SideClear Surprise",
    17: "Oops Dead",
    18: "Yell Accuse",
    19: "Oops Oh",
    20: "Accuse Yell",
    21: "Dead Smirk",
    23: "Smirk Oh",
    25: "Side Yell",
    26: "Oops Yell",
    27: "Side Accuse",
    28: "Surprise SideClear",
    29: "SideClear Surprise",
    30: "Accuse Dead",
    33: "Yell Accuse",
    39: "Oh Oops",
    40: "Smirk Grin",
    42: "Grin Cheer",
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
        override={1:.44,2:2.76,4:5.89,5:7.37,8:11.44,13:17.74,15:20.66,16:21.62,17:24.41,18:25.46,23:30.72,25:32.29,26:35.44,27:37,29:39.97,34:45.56,39:53.84,42:59.24,46:65.64,47:66.81,48:67.77,50:71.33}
        change=override.get(i,change)
        cues.append(f'{{{a},{b},"{who}","{first}",{change},"{last}",{i}}}')
        manifest.append(f"{i},{a},{b},{who},{first},{change},{last}")
    (root / "acting.csv").write_text("\n".join(manifest) + "\n")
    y, r = sf.read(root / "assets/dialogue.wav")
    assert r == 48000 and len(y) == r * 75
    raw = np.sqrt(np.mean(y.reshape(2250, 1600, 2) ** 2, axis=(1, 2)))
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
        (root / "expressions.luau").read_text(encoding="utf8") + "\n" + (root / "faces.luau").read_text(encoding="utf8") + "\n local guilt=look",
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
    patch("local v=glide(t,15.43,15.98)", "local v=glide(t,15.43,15.88)")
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
    return s
