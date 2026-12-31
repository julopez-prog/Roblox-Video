-- Initialize parked props at their own sets, including when a saved copy is imported.
film.space(29.4)
normalDay()
film.school(10.2)
film.office(20.1)
film.street(43.5)
film.rewindTown(0)
normalDay()
resetCast()
local function frame(t)
 film.rewindTown(t)
 if t<8.5 then normalDay();resetCast();opening(t);return report(t) end
 normalDay();resetCast();if t<65.92 then clock(t) end
 if t<19.5 then film.school(t)
 elseif t<25.6 or (t>=33 and t<36.6) or (t>=54.6 and t<57.1) then film.office(t)
 elseif t>=61.8 then film.finale(t)
 elseif (t>=36.6 and t<41.3) or (t>=42.83 and t<47.2) then film.street(t)
 else film.space(t) end
 return report(t)
end
return {frame=frame}
