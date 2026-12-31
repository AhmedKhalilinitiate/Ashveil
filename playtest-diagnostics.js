const Diagnostics=createPlaytestCapture()
let diagMetaAt=0
function diagnosticsMenu(){
 const r=Diagnostics.report(),body=r?'<p>Status: '+r.status+' · '+r.activeSeconds+' active seconds · '+r.frameCount+' frames. Frame p95: '+(r.frameMs.p95??'—')+' ms.</p>':'<p>No capture recorded.</p>';
 show('<small>Optional local playtest</small><h2>Device diagnostics</h2><p>Capture about 60 seconds of active gameplay. Measures frame timing, simulation recovery and game-handler-to-action acceptance/strike release (not hardware-to-screen latency). No raw keys, audio, video, location or character data. Nothing is transmitted or stored in your save. Pause menus stop the gameplay clock; reload clears the capture.</p>'+body+'<button onclick="diagnosticsStart()">Start new capture</button>'+(Diagnostics.active()?'<button onclick="diagnosticsStop()">Stop capture</button>':'')+(r?'<button onclick="diagnosticsDownload()">Download JSON</button><button onclick="diagnosticsDiscard()">Discard capture</button>':'')+'<button onclick="displayMenu()">Back</button><button onclick="resume()">Resume</button>')
}
function diagnosticsStart(){Diagnostics.start();diagMetaAt=0;resume();say('Device capture started ◆ Up to 60 active seconds')}
function diagnosticsStop(){Diagnostics.stop();diagnosticsMenu()}
function diagnosticsDiscard(){Diagnostics.discard();diagnosticsMenu()}
function diagnosticsDownload(){
 const r=Diagnostics.report();if(!r)return;
 const url=URL.createObjectURL(new Blob([JSON.stringify(r,null,2)],{type:'application/json'})),a=document.createElement('a');
 a.href=url;a.download='Ashveil-Playtest-Diagnostics.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)
}
