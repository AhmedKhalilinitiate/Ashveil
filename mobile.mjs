// Run after build.mjs with ImageMagick available. The generated page has no network dependencies.
import {readFileSync,writeFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {transform} from 'esbuild'
const src=readFileSync('index.html','utf8')
const art=JSON.parse(readFileSync('artwork.json','utf8'))
let page=src.slice(0,src.indexOf('<script>'))
let js=src.slice(src.indexOf('</script><script>')+17,src.lastIndexOf('</script>'))
const small={ART:580,SMITHART:300,SPRITES:460,GROUND:320,VALETEX:832,MASTERART:510,BEASTART:540}
for(const [key,uri] of Object.entries(art)){
 const data=small[key]?execFileSync('convert',['webp:-','-resize',small[key]+'x','-quality','64','webp:-'],{input:Buffer.from(uri.split(',')[1],'base64')}):null
 const resized=data?'data:image/webp;base64,'+data.toString('base64'):''
 page=page.replace(uri,resized);js=js.replace(uri,resized)
}
const replace=(a,b)=>{
 if(!js.includes(a))throw Error('Missing mobile substitution '+a)
 js=js.replace(a,()=>b)
}
replace('let engine,attempted=false,meshFace=null,low=false','let engine,attempted=true,meshFace=null,low=true')
replace('let d=min(devicePixelRatio,1.6)','let d=1')
replace("const directClass=['knight','frostweaver'].indexOf(launchParams.get('hero'))","const directClass=0")
replace("if(directClass>=0&&!storageDenied[directClass])openHero(directClass)","if(!storageDenied[0])openHero(0)")
replace('try{audio??=new AudioContext();audio.resume()}catch{}','')
replace("onblur=()=>{if(live)menu()}","onblur=()=>{if(live)reset()}")
replace('let reduced=false','let reduced=true')
replace("try{reduced=localStorage.getItem('ashReduced')==='1'}","try{reduced=localStorage.getItem('ashReduced')!=='0'}")
replace(`<button onclick="switchGraphics()">'+(low?'Enable 3D':engine?'3D · '+engine.quality():'Classic view')+'</button>`,'')
replace('loadSlots();heroSelect()',`document.addEventListener('pointerdown',()=>{
 if(!audio)try{audio=new AudioContext();audio.resume()}catch{}
},{once:true})
loadSlots();heroSelect()`)
js=js.replaceAll('mobs.at(-1)','mobs[mobs.length-1]').replaceAll('fx.at(-1)','fx[fx.length-1]')
replace('requestAnimationFrame(frame)\n}', 'requestAnimationFrame(frame)\n}')
replace('function frame(t){',`function frame(t){
 if(document.hidden){last=null;requestAnimationFrame(frame);return}`)
replace('  draw()\n }\n requestAnimationFrame(frame)',`  draw()
  document.getElementById('starting').hidden=true
 }
 requestAnimationFrame(frame)`)
js+=`
if(!live)document.getElementById('starting').hidden=true
`
const boot=`<div id="starting" role="status" style="position:fixed;inset:0;background:#10151f;color:#ffdda3;z-index:1000;display:grid;place-content:center;padding:24px">
<h2>Cinder Knight</h2><span id="stage">Opening Sunfall…</span><noscript>JavaScript is disabled. Enable it to play.</noscript></div>
<script>
(function(){
 var box=document.getElementById('starting'),label=document.getElementById('stage');
 function problem(msg){
  box.hidden=false;label.textContent=msg+' · Keep your save data.';
  if(!box.querySelector('button')){
   var btn=document.createElement('button');btn.textContent='Retry';btn.onclick=function(){location.reload()};box.appendChild(btn);
   var link=document.createElement('a');link.textContent='Open character selection';link.href='./';link.style.cssText='color:#fff;padding:18px';box.appendChild(link)
  }
 }
 window.addEventListener('error',function(e){if(e.filename&&e.filename===location.href)problem('Launch error '+e.lineno+' · '+e.message.slice(0,96))})
 setTimeout(function(){if(!box.hidden&&!box.querySelector('button'))problem('Still waiting for the first frame')},12000)
})()
</script>`
page=page.replace('Ashveil • First Light','Ashveil • Cinder Knight Mobile').replace('<canvas id=depth>',boot+'<canvas id=depth>')
const mobile=await transform(js,{target:'chrome80',minifyWhitespace:false,legalComments:'none'})
writeFileSync('knight.html',page+'<script>'+mobile.code+'</script></html>')
