import {readFileSync, writeFileSync} from 'node:fs'
import {build} from 'esbuild'
const read = path => readFileSync(path,'utf8')
const assets = JSON.parse(read('artwork.json'))
const result = await build({entryPoints:['realm.js'],bundle:true,minify:true,format:'iife',globalName:'Realm',write:false})
const engine = '/*'+read('node_modules/three/LICENSE')+'*/\n'+result.outputFiles[0].text
const source = read('game')
const archive = "const ArchiveRules=(()=>{\n"+read('drowned_archive.mjs').replace(/export /g,'')+"\nreturn {ARCHIVE,freshArchive,readArchive,advanceArchive,serpentRipples,keeperCast,dangerAt,nearestShelf,resolveArchiveCast}\n})();"
const html = source.replace(/\b(ART|SMITHART|SPRITES|GROUND|VALETEX|MASTERART|MOSSTEX|BEASTART)\b/g, key => {
 if(!assets[key]?.startsWith('data:image/webp;base64,')) throw Error('Missing '+key)
 return assets[key]
}).replace('ENGINEJS',()=>engine).replace('ARCHIVERULES',()=>archive)
writeFileSync('index.html',html)
