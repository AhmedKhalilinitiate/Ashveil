import assert from 'node:assert/strict'
import {facePanels,chestPanels,shoulderPanels,mantleShape} from './hero-form.mjs'
let previous;
for(let mage of [false,true]){
 const sets=[facePanels(mage),chestPanels(mage),shoulderPanels(mage,-1),shoulderPanels(mage,1)]
 for(let a of sets){assert(a.length>2&&a.length<30);for(let {tone,v} of a){assert(['gold','gem','dark','iron','steel','silk','porcelain','iceShadow','brightSteel'].includes(tone));assert(v.length>=3&&v.every(p=>p.length===3&&p.every(Number.isFinite)))}}
 if(previous)assert.notDeepEqual(sets,previous);previous=sets
 for(let u of [-1,-.5,0,.5,1])for(let t of [0,.5,1]){let a=mantleShape(mage,u,t);assert(a.width>0&&Number.isFinite(a.hem)&&typeof a.stripe==='boolean')}
 assert(mantleShape(mage,0,1).hem>mantleShape(mage,.8,1).hem)
}
console.log('Distinct class panels, finite geometry, coherent split mantles')
