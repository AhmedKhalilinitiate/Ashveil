# Ashveil · The Hollow Sun

[Play Ashveil](https://ahmedkhalilinitiate.github.io/Ashveil/)

A single-player 2D action RPG. Choose the Cinder Knight for sweeping fire attacks or the Frostweaver for chilling projectiles. Defeat eight fallen to summon the Crownless. Dodge red warnings and earn gear, talent points and gold.

| Action | Desktop | Touch |
| --- | --- | --- |
| Move | WASD or click | Left stick or tap |
| Attack | Hold J or click a foe | Hold attack or tap a foe |
| Special | K | Inferno or Nova |
| Evade | Space | Roll or Blink |
| Heal | Q | Flask |
| Pause and manage hero | I or Esc | Hero |

Each class has a local autosave. Use Hero → Export save to back up the active hero before clearing browser data or changing devices. Import the JSON file on the destination. Confirming replacement overwrites that class. No account or cloud sync. Enemy health and active attacks reset on reload. The last 300 wilderness kills persist by spawn location.

## The Shattered Marches

The connected outdoor map opens in Sunfall Vale. Travel across hills to reach four outer regions. The separate procedural wilderness uses the classic renderer. Trials use the 3D arena when WebGL 2 is available.

| Direction | Region | Threat and response |
| --- | --- | --- |
| West | Witchwood | Mire Witches leave poison for four seconds. Move out of the pool. |
| East | Cinder Ridge | Slag Tusks charge down a marked lane. Sidestep or evade. |
| North | Frost Abbey | Rimewings strike three frost zones and chill on hit. Move across the line. |
| South | The Barrows | Mixed packs combine all three threats. |

The Hero menu offers graphics options. Balanced mode reduces the internal render resolution and shadow cost. Classic view is available for slower devices. The browser runs the game locally. Three.js and its MIT notice are bundled in index.html. Creatures combine articulated meshes with illustrated sprites. Elevation affects rendering and click targeting. Scenery is decorative.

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
