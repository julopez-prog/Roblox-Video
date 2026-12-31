"""Small changes to the shared actor and scene builders for the approved 75s cut."""


def adapt(s):
    return (
        s.replace("F13A3D", "FF711B")
        .replace("'1C3153','192340'", "'703AB6','282044'")
        .replace(
            "local reflected=point",
            "babies[0]=newcast(2,'08b Pipkin','FFCB74','B08DF7','9677F7','654027')\n"
            + """
do
 local a=babies[0]
 clean(a.head,{'Fringe','Hair','Band','Cup','Headband','Ear defender','Sideburn'})
 clean(a.torso,{'Vest','Patch','Zip'})
 box(a.head,'Beanie',0,.662,-.04,1.66,.55,1.5,'996BFF')
 box(a.head,'Rib',0,.526,-.04,1.76,.19,1.56,cream)
 ball(a.head,'Pom',at(0,1.04,-.04),.55,white)
 a.head:ScaleTo(.848);a.headSize=1.2
 for _,q in {a.torso,a.ra,a.la,a.rl,a.ll} do q:ScaleTo(.5) end
end
film.dean=dean;film.score=score;film.babies=babies
local reflected=point""",
        )
        .replace("bx+s*1.56,j+.06,1+s*.29", "bx+s*2.41,j+.06,.14+s*.21")
        .replace(
            "function film.office(t)",
            "film.prez=prez;film.button=button;film.pen=pen;function film.office(t)",
        )
        .replace(
            "local function large(t,", "film.spider=spider;local function large(t,"
        )
        .replace(
            "function film.people(t)",
            "film.neighbors=neighbors;function film.people(t)",
        )
        .replace("if win>.03 then", "if false then")
        .replace(
            "mark(x,wide and 96 or 118,145,31,ink,s*(guilt and 23 or -12))",
            "if id~=1 or s<0 then mark(x,wide and 96 or 118,145,31,ink,s*(guilt and 23 or -12)) end",
        )
        .replace(
            "local guilt=look",
            """if id==1 or id==0 then
  for _,s in {-1,1} do
   local x=300+118*s
   for j=0,17 do
    local a=pi*j/9
    mark(x+103*cos(a),206+103*sin(a)+(s==1 and 11 or 0),42,12,'172542',j*20+90)
   end
  end
  mark(300,207,39,13,'182440',7)
  if id==1 then
   mark(481,241,49,9,'E8EDF9',-55);mark(468,270,34,10,'EFF8FF',24)
   mark(471,280,49,8,'FFF4E8',73)
  end
 end
 local guilt=look""",
        )
        .replace(
            "local e=(if a.show==show then t-a.time else -100)",
            """local e=(if a.show==show then t-a.time else -100)
  if (e < -a.delay or e>1.39) and a.parked then continue end
  a.parked=(e < -a.delay or e>1.39)""",
        )
        .replace(
            "m:PivotTo(at(0,-80,0))",
            "if m:GetPivot().Y>O.Y-75 then m:PivotTo(at(0,-80,0)) end",
        )
    )
