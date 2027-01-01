import {readFileSync, writeFileSync} from 'node:fs'
import {build} from 'esbuild'
const read = path => readFileSync(path,'utf8')
const assets = JSON.parse(read('artwork.json'))
const result = await build({entryPoints:['realm.js'],bundle:true,minify:true,format:'iife',globalName:'Realm',write:false})
const engine = '/*'+read('node_modules/three/LICENSE')+'*/\n'+result.outputFiles[0].text
const source = read('game')
const crafting = "const CraftRules=(()=>{\n"+read('spellcraft.mjs').replace(/export /g,'')+"\nreturn {SPELLCRAFT,RELICS,SHARD_CAP,RELIC_SHARDS,RELIC_GOLD,freshCraft,readCraft,selectBranch,spellStats,salvageYield,salvageSpare,hasRelic,carveRelic}\n})();"
const archive = "const ArchiveRules=(()=>{\n"+read('drowned_archive.mjs').replace(/export /g,'')+"\nreturn {ARCHIVE,freshArchive,readArchive,advanceArchive,serpentRipples,keeperCast,dangerAt,nearestShelf,resolveArchiveCast}\n})();"
const briar = "const BriarArt=(()=>{\n"+read('briar-wolf.mjs').replace(/export /g,'')+"\nreturn {drawBriarWolf}\n})();"
const combat = "const CombatArt=(()=>{\n"+read('combat-presentation.mjs').replace(/export /g,'')+"\nreturn {profileKey,profile,motion}\n})();"
const heroForm = "const HeroForm=(()=>{\n"+read('hero-form.mjs').replace(/export /g,'')+"\nreturn {facePanels,chestPanels,shoulderPanels,mantleShape}\n})();"
const quest = "const QuestRules=(()=>{\n"+read('quest-rules.js')+"\nreturn {MOONWELL,freshOrderedQuest,readOrderedQuest,advanceOrderedQuest,claimOrderedQuest}\n})();"
const abyss = "const AbyssRules=(()=>{\n"+read('godfall-rules.js')+"\nreturn {ENTRY,BOSSES,freshAbyss,godItem,isGod,readAbyss,attack}\n})();"
const economy = "const EconomyRules=(()=>{\n"+read('economy-rules.js')+"\nreturn {surfaceRewardPace,applyRewardPace}\n})();"
const html = source.replace(/\b(ART|SMITHART|SPRITES|GROUND|VALETEX|MASTERART|MOSSTEX|BEASTART)\b/g, key => {
 if(!assets[key]?.startsWith('data:image/webp;base64,')) throw Error('Missing '+key)
 return assets[key]
}).replace('ENGINEJS',()=>engine).replace('TRAILRULES',()=>read('frontier.js')).replace('STARRULES',()=>read('observatory.js')).replace('ARCHIVERULES',()=>archive).replace('CRAFTINGRULES',()=>crafting).replace('BRIARART',()=>briar).replace('RESONANCECODE',()=>read('resonance.js')).replace('BELL_RULES',()=>read('p1-journey/bell.js')).replace('BELL_JOURNAL',()=>read('p1-journey/journal.js')).replace('COMBATART',()=>combat).replace('HEROFORM',()=>heroForm).replace('ABYSSRULES',()=>abyss).replace('ABYSSRUNTIME',()=>read('godfall.js')).replace('QUEST_RULES',()=>quest).replace('MOONWELL_RUNTIME',()=>read('moonwell.js')).replace('PLAYTEST_RULES',()=>read('playtest-capture.js')).replace('PLAYTEST_RUNTIME',()=>read('playtest-diagnostics.js')).replace('ECONOMY_RULES',()=>economy).replace('INVENTORY_VIEW',()=>read('inventory-view.js')).replace('INVENTORY_CSS',()=>read('inventory-style.css'))
writeFileSync('index.html',html)
