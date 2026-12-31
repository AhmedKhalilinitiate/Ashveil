"""Derive an isolated level-five field trial from a normal build without modifying either release page."""
from pathlib import Path
import sys
s=Path('index.html').read_text()
for key in ['ashveil.1.','ashveil.2.','ashveil.archive.','ashRest','ashAudio','ashReduced','ashveil.camera']:
 s=s.replace("'"+key+"'", "'salt.trial."+key+"'")
def change(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
change('First Light &nbsp; ◆ ━━','Salt Meridian &nbsp; ◆ ━━')
change('Begin journey','Trial · Lv 5')
change(' try{start(k)}',""" if(!slots[k]){
  slots[k]={...fresh(k),x:-315,y:1147,l:5,hp:k?160:210,skill:12,gear:[2,2,1],vale:true,style:k?2:0}
 }
 try{start(k);if(p&&p.y===1147)say('Vesper · Follow the coast southeast')}""")
out=Path(sys.argv[1] if len(sys.argv)>1 else 'Ashveil-Salt-Meridian.html')
assert out.resolve() not in [Path(name).resolve() for name in ['index.html','knight.html']]
out.write_text(s)
