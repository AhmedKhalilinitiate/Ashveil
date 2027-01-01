
"""Apply prototype only in disposable CI working tree, not production files."""
from pathlib import Path
p=Path("champion.js");s=p.read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub("function pose(){","function pose(ground){")
sub("len=h-4.8-14*lift-7*tuck,bend=", """// Per-foot slope offset in rendering-space only. Never alter simulation position.
    localX=s*5.4+across*travel,localZ=z+shift+4,
    rise=ground&&dash<=0?(ground(p.x+1.19*(localX*sin(heading)+localZ*cos(heading)),p.y+1.19*(-localX*cos(heading)+localZ*sin(heading)))-ground(p.x,p.y))/1.39:0,
    slope=max(-5,min(10,rise)),
    len=h-4.8-14*lift-7*tuck-slope,bend=""")
p.write_text(s)
p=Path("realm.js");s=p.read_text();assert s.count("model.pose()")==1
p.write_text(s.replace("model.pose()","model.pose(elevation)"))
