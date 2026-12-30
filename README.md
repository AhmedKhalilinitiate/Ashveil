# Ashveil · Nightfall

[Play Ashveil](https://ahmedkhalilinitiate.github.io/Ashveil/)

A single-player browser action RPG. Choose the Cinder Knight for sweeping fire attacks or the Frostweaver for chilling projectiles. Defeat eight fallen to summon the Crownless. Dodge red warnings and earn gear, talent points and gold.

| Action | Desktop | Touch |
| --- | --- | --- |
| Camera | Mouse wheel or Z | Hero → Camera |
| Move | WASD, click ground or hold and steer | Left stick or tap |
| Attack | Hold J or click a foe | Hold attack or tap a foe |
| Special | K | Inferno or Nova |
| Evade | Space | Roll or Blink |
| Heal | Q | Flask |
| Pause and manage hero | I or Esc | Hero |

Each class has a local autosave. Use Hero → Export save to back up the active hero before clearing browser data or changing devices. Import the JSON file on the destination. Confirming replacement overwrites that class. No account or cloud sync. Enemy health and active attacks reset on reload. The last 300 wilderness kills persist by spawn location.

## The Hollow Crypt

Enter from Frost Abbey or select Hero → Hollow Crypt. Level 4 is recommended for Hunt and level 7 for Nightfall. Clear the Ossuary, Lantern Vault and Choir of Ash. Walk to the north seal or use Claim cache to continue. The last chamber guarantees a legendary item. A full pack holds the cache until you make room. Returning restores your entry position. Each victory strengthens the next run.

Kills persist inside each chamber. Reloading restores surviving enemies at full health. If defeated, retry the current chamber. Abandoning a run resets its rooms and retains earned items. Trials and wilderness travel are available outside the crypt.

### Equipment and skills

Hero → Pack holds 24 items plus three equipped pieces. Compare and equip a weapon, plate and focus. Sell spare items or pay gold to temper equipped gear up to legendary rarity. Tap a loot label or press E near a drop. Hero → Pack → Lost loot collects items left in any region, even after a reload. The 150-drop reserve converts the oldest non-Unique to gold at capacity. If all 150 are Unique, new drops convert to gold.

Normal gear drops have a 1% Unique chance. Boss and trial victories have a 12% chance. Emberwake grants circular cleaves, Winterglass splits every shard, Gravekeeper’s Mail heals on kills and Hourglass of Ash halves evade cooldown. Chamber caches remain separate. Run `python floor_test.py` with Playwright Chromium to verify pickup and persistence. Forge upgrades remain tied to the slot when swapping equipment.

Hero → Skills grants one point every two levels through level 12. Each class has three two-step paths. Unlock the first node to reach the second, and reset for free. The existing talents use separate points.

Run `python crypt_test.py` with Playwright Chromium for the dungeon regression tests.

## The Shattered Marches

The connected outdoor map opens in Sunfall Vale. Travel across hills to reach four outer regions. The separate procedural wilderness uses the classic renderer. Trials use the 3D arena when WebGL 2 is available.

| Direction | Region | Threat and response |
| --- | --- | --- |
| West | Witchwood | Mire Witches leave poison for four seconds. Move out of the pool. |
| East | Cinder Ridge | Slag Tusks charge down a marked lane. Sidestep or evade. |
| North | Frost Abbey | Rimewings strike three frost zones and chill on hit. Move across the line. |
| South | The Barrows | Mixed packs combine all three threats. |

The Hero menu offers graphics options. Balanced mode reduces the internal render resolution and shadow cost. Classic view is available for slower devices. The browser runs the game locally. Three.js and its MIT notice are bundled in index.html. WebGL combat uses articulated meshes. Classic mode retains illustrated sprites. Crypt walls, columns, and selected outdoor pillars and ruins limit movement. Small props, foliage and some outdoor structures remain decorative.

## Sunfall Vale

The gold strip tracks level XP and weapon mastery. Hunt Briar Wolves to the west, Iron Guards to the east and Hexcallers in the north. Kill again within seven seconds to build up to a 40% XP bonus. Ordinary Vale enemies return after 14 seconds if you have moved at least 117 world units away from their spawn.

Every 12 mastery marks add 3 attack power. At rank 1 every third basic attack becomes a circular cleave or a fan of shards. Rank 3 expands the special attack. Bosses grant four marks. Stand on the central sun to recover life and flasks. Leaving your hero there when you log out earns up to six rested kills, each worth 50% extra base XP.

Choose **Hero → Travel to wilderness** to visit the original procedural map. Travel resets the current position and active enemies. Pre-Vale characters keep their original wilderness position. Recent ordinary kill locations are tracked only in the wilderness.

## Veyra and the four relics

Select Veyra during play. Each contract counts kills automatically. Forge a completed relic to earn 40 gold and equip it. Only one relic is active at a time. Wolfstep improves movement and evasion, Ironheart reduces incoming damage, Starwell restores mana on kills and Hollow Sun increases damage. The Crownless becomes enraged below half health. Watch for the wider red warning circle.

## Guardian trials

At level 5, select Trial or open Hero. Beat the Rimewarden, Veil Mother and Sun Tyrant at levels 5, 10 and 15. They rotate every five levels after that. Clear earlier encounters first. Each win gives gold, XP and a permanent +2 damage.

The guardian samples recent velocity, attack frequency, distance and roll direction. It can lead your path, guard, punish a repeated roll, close a gap or besiege a stationary hero. A per-fight score tracks whether each tactic lands. Repeated misses encourage a feint or a forked strike. The marked region locks when the wind-up begins. Stay out of red, use the center of a ring, and wait for blue guards to expire.

Retreat through Hero. Reloading ends the trial and clears tactical memory. Character saves preserve cleared trials, the ordinary hunt and the pre-trial location. You keep your loot on defeat.

## Save compatibility

The Save vault appears on the title screen and under Hero. It offers downloads and restores for past imports, the last autosave, legacy slots and snapshots taken before switching saves. Each import is stored before activation. Existing v1 slots remain untouched. Unsupported or invalid data cannot silently become a new character. If storage is unavailable, export your current hero immediately. Avoid playing the same character in multiple tabs.

Saves are local to the browser profile and site. Keep downloaded JSON copies outside the browser. Clearing site data, private browsing and device loss can remove the vault. Older game builds cannot read v2 exports.

For future releases, keep existing storage keys and old decoders readable, archive originals before changes and test with earlier saves. Run `python save_test.py` from the repository root with Playwright and Chromium installed. The suite uses an isolated local browser profile and synthetic saves.

## Development

Open index.html directly or serve it with a static HTTP server. No external assets, dependencies or build step. GitHub Pages serves the repository root. Run `python terrain_test.py` with Playwright Chromium to check WebGL terrain, enemy mechanics and a save outside the original map.

## Hunt and Nightfall

At the central healing mosaic, open Hero → Difficulty to enable Nightfall for your current hero. Older saves default to Hunt. Both modes feature wolves that leap toward moving targets, guards who brace and bash, twin Hexcaller strikes, and ranged Ashfall from the Crownless. Gold crowns mark Stormbound elites. Leave their lightning circles or defeat them before impact. They grant double gold, 50% more kill XP and at least Rare equipment.

Nightfall adds 45% monster health and 30% damage, faster attack recovery, and extra elite spawns. Each hit adds 25% incoming damage up to +100%. Avoid damage for five seconds or time a perfect evade to clear wounds. Flask cooldown increases to six seconds. Nightfall grants 40% more kill XP and gold. The separate trials are unchanged.

Run `python nightfall_test.py` for save and combat checks. Run `python balance.py` for first-room wins, mean time in seconds, HP lost across simulation steps and casts started. Run `python fullsim.py` for eight seeded three-room runs per class, difficulty and dodge strategy. Both simulations use level-six heroes with forge ranks 3/2/1, automatic targeting and area attacks. The full run also uses flasks. These scripts measure simulated combat, not human win rates.

## Counterstrike

Hold attack while stationary to pursue a nearby visible enemy. Release to stop assisted pursuit. Tapping an enemy locks pursuit until you move, evade or defeat it.

The Crownless rotates between a crushing blow, a hollow ring with a safe center and a line of fire. Dodge from a marked impact zone within the final 210 ms of a strike to gain 15 mana and charge a double-damage basic attack for 2.5 seconds. The attack button glows green when charged. Pool damage and charging animals do not trigger counters.

WebGL heroes use 18 bones, with a nineteenth grip bone for paired weapons. Classic mode keeps the earlier renderer. Change view distance independently of character saves. Run `python counter_test.py` with Playwright and Chromium to test both rigs, timing, hazard geometry, touch controls and all three zoom settings.

## Footwork and weapon styles

Click open ground to travel. Hold the primary mouse button on open ground to steer as the camera follows. Release to finish at the last destination. WASD and evade cancel steering. Clicking enemies or loot keeps the existing targeting and pickup behavior. Touch movement still uses the stick or tap.

At the central Sunfall healing mosaic, open Hero → Weapon. Each hero remembers a style independently. The Knight starts with a single sword and the Frostweaver keeps the frost staff. Older saves use those defaults. The equipped weapon remains a source of stats and Unique effects. Switching styles changes the basic attack and its model while preserving forge upgrades, class spells, talents and inventory.

| Style | Pursuit reach | Base cooldown | Base hit | Tradeoff |
| --- | ---: | ---: | ---: | --- |
| Single sword | 101 | 0.56 s | 100% | Broad melee sweep |
| Dual swords | 78 | 0.34 s | 65% | Alternating close-range cuts |
| Sword and shield | 92 | 0.64 s | 90% | 25% reduction to incoming injury damage |
| Twin guns | 380 | 0.42 s | 68% | Alternating single-target shots with recoil, stopped by obstacles |
| Frost staff | 330 | 0.52 s | 100% | Frostweaver only, split shards at mastery rank 1 |

Melee retains the third-hit bonus and unlocks a circular third attack at mastery rank 1. Guns gain 35% damage on the third shot at that rank. Haste reduces cooldowns to a minimum of 0.29 seconds. Split and cleave effects apply to compatible attacks.

Run `python footwork_test.py` with Playwright Chromium. It compares synthetic 30, 60, 90, 120 and 144 Hz timestamps in an isolated movement sequence, checks real browser input events and tests weapon switching, migration, damage and both renderers. The timing checks exclude drawing and enemy spawning. They measure simulation consistency, not GPU throughput.
