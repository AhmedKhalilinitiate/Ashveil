# Ashveil · The Shifting Wilds

[Play Ashveil](https://ahmedkhalilinitiate.github.io/Ashveil/)

A single-player browser action RPG. Choose the Cinder Knight for sweeping fire attacks or the Frostweaver for chilling projectiles. Defeat eight fallen to summon the Crownless. Dodge red warnings and earn gear, talent points and gold.

## Phase 6 · The Shifting Wilds

After defeating Vael, return to Sunfall sanctuary, open **Hero → Shifting Wilds → Begin expedition**. Set Hunt or Nightfall at the sanctuary before departing. Each expedition connects two outdoor camps drawn from Thornwood, Cinder Pass and Glacier Run. The route advances on completion. Your hero's seed and completed trails determine the enemy groups. Retreating and re-entering gives the same route.

Clear the first group and walk through the northern ring or press **Cross ridge**. Watch the amber countdown. Leave the circle for falling cinders, move vertically out of frost and diagonally out of the briar cross. The final enemy in a camp keeps one life until the first hazard strikes. Avoid every hazard or time a perfect evade for a bonus. Defeated enemies stay down through retries and reloads. Living enemies restart at full strength.

Finishing the second camp secures the trail rewards immediately. Press **Rematch** for one optional fight with Oruun, Neris or Vael, or return home. An echo has its own rewards and leaves your story, oath and previous victories unchanged. The trail rank rises every two clears up to rank 8. Hero saves remain version 2. Before returning to a previous client, export your hero because older versions cannot load the new expedition room.

| Reward | Gold | XP | Ground gear |
| --- | --- | --- | --- |
| Trail | 78 + 4 per rank | 175 + 6 per rank | Rare or better |
| Hazard bonus | +25 | +45 | Legendary or better |
| Optional echo | 55 + 4 per rank | 105 + 6 per rank | Rare or better |
| Nightfall, applied to each completion | +32 | +60 | Legendary or better |

Every drop above has a 12% Unique chance, subject to Lost loot capacity. Collect gear on the ground or later through Lost loot. The hazard bonus applies to the two camps only.

## Chapter III · Age of the Lost Gods

After the Drowned Keeper, return to Sunfall sanctuary. Open **Hero → Observatory of Ash → Ascend to the Observatory**. Visit both tablets, west and east. Use Listen beside each one, then stand at the central lens and select Take oath. The order of witnesses is up to you.

**The oath is permanent for that hero.** Export your save before choosing if you want a branch point. Rekindling the sun grants 5% maximum life on a perfect evade after victory. Releasing the river grants 12 extra mana instead. Both classes can take either oath. Each ending has a different sky, consequence for the valley and final refuge location.

Vael seals part of his life until each warning resolves. Enter the turquoise ring, move vertically away from the three stars, reach a glowing outer bank for the tide and find the final shelter. You can also time an evade. Victory awards one Unique ground drop, 185 gold, 225 XP and six mastery marks. Standard Lost loot capacity rules apply. Revisit the Observatory to read your ending. The finale awards its prize once per hero.

Both testimonies, the oath and victory are checkpoints. Defeat, retreat or reloading during a fight resets Vael to full life. Existing saves without Chapter III work unchanged. Export before rolling back to older versions, which cannot preserve new fields or load room 7.

## Phase 4 · The Seal Forge

After defeating the Drowned Keeper, return to the Sunfall sanctuary and open **Hero → Seal Forge · Spellcraft**. Select one of six advanced branches or retain an unchanged base spell. Salvage spare Tempered, Rare or Legendary items for shards; craft one of seven style relics with six shards and 100 gold. Unique and equipped items are protected. A relic affects its matching equipped style only. Armor rarity now changes geometry as well as tint. [Spellcraft reference, save guidance and test scope](docs/phase4-seal-forge.md).

## Chapter II · The Drowned Archive (playable development slice)

Defeat Oruun in First Light, walk to the Court's north gate, open **Archive gate → Enter the Drowned Archive**, then approach the amber sluice and open it. Defeat the bronze serpent by avoiding predictive ripples, go to the northern gate and enter the keeper's chamber. During a rising tide, leave the center for either marked shelf or time an evade. Currents and ripples have separate warnings. Keeper victory unlocks the sanctuary shortcut and preserves uncollected loot. See [Chapter II test evidence and limitations](docs/phase3-archive.md).

Existing saves import without new progress fields. New Archive saves include an optional checkpoint and loot zones that old builds cannot safely interpret. Export both heroes before any rollback; use a separate browser profile or origin to test older builds, not another URL query string on the same origin.

## Reading attacks

Leave the marked ground before the bright rim closes. Turn sound on for stereo cues, or use the shapes alone. A perfect evade in the final 210 milliseconds readies a counter.

| Enemy | Watch for | Counter |
| --- | --- | --- |
| Briar Wolf | The shoulders drop. Orange arrows point to the leap. | Step sideways after it commits. Strike while it lands. |
| Iron Guard | A blue shield rises. Gold arrows have crossbars. | Leave the circle or time a roll. A counter or third sword-and-shield strike breaks the guard. |
| Hexcaller | Two lights rise over its hands. Diamonds surround two violet marks. | Change direction and move clear of both marks. |

Find wolves west of the sanctuary, guards east and Hexcallers to the north. **Hero → Effects → Reduced** removes weather particles, impact pauses, red hit flashes and weapon trails while keeping attack indicators. The preference stays on this device. Save files remain version 2.

## Build and test

Use Node.js 22 and run the following from the repository root. The deployed HTML works without a build step for players.

```sh
npm install --no-save --package-lock=false esbuild@0.28.2 three@0.178.0
node build.mjs
python -m pip install playwright
python -m playwright install chromium
python phase2_test.py
python phase5_test.py
python phase5_sim.py
python phase6_test.py
python phase6_sim.py
python combat_profile.py
```

Expedition rules and UI live in `frontier.js`. Chapter III rules and UI live in `observatory.js`. Edit `game` for simulation, shared enemy poses, Classic graphics and UI. The WebGL renderer and player skeleton live in `realm.js` and `champion.js`. The build embeds the eight images from `artwork.json`, the engine and the Three.js license into `index.html`. Commit the generated page with the source. Set CHROME_PATH to use an existing Chromium. The tests use synthetic exports in `first-light-2026-12-30.json`. The profile accepts an optional path to another release.

## First Age · Chapter I

[Development phases, design sources and test criteria](ROADMAP.md)

At level five, try **Hero → Court of First Light** outside the crypt and trials. Defeat two Watchers, then face Oruun. Leave the red marks. During the eclipse, enter the turquoise circle or time an evade. Defeated Watchers remain down after a death or reload. Leaving before victory resets the encounter.

After victory, use **Choose spell** to adjust Inferno or Nova. Still Water restores 12% of maximum life on a successful cast. Searing Light increases special damage by 30%. Equinox heals 6% and adds 15% damage. Swap freely in the Court menu. Returning restores your previous location. Missed gear remains available in Lost loot.

Run `python dawn_test.py` for the encounter and save checks or `python dawn_sim.py` for five seeded runs per style with a level-five hero on Hunt.

| Action | Desktop | Touch |
| --- | --- | --- |
| Camera | Mouse wheel or Z | Hero → Camera |
| Armory | B | Hero → Armory |
| Move | WASD, arrows, click or hold right mouse | Left stick or tap |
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

## Weapon styles

Open the Armory outside a trial. Weapon styles are free and use the weapon slot's existing rarity, stats and forge rank. Changing styles ends the current combo and clears flying shots. Each hero remembers the chosen style. Old saves default to Longsword and Frost staff.

| Style | How to use it |
| --- | --- |
| Longsword | Land a stronger third strike. |
| Twin sabers | Close the distance and spin every third hit. |
| Sword and shield | Face incoming strikes to block 35% of damage. The third strike interrupts regular foes and breaks Iron Guard shields. |
| Ember pistol | Line up enemies. The third round pierces a second foe, followed by a reload. Emberwake adds a fire ring. |
| Frost staff | Chill enemies from range. Mastery rank one adds a three-way volley on the third shot. |
| Twin wands | Stay close for fast casts. Land the main bolt of the third cast for eight mana. |
| Glacial lance | Align up to three targets for one piercing attack. |

Run `python armory_test.py` with Playwright Chromium for controls, persistence and combat checks. Run `python arsenal_sim.py` for five seeded runs per style and difficulty using level-six characters with automatic targeting, flasks and timed evasion.

## Hunt and Nightfall

At the central healing mosaic, open Hero → Difficulty to enable Nightfall for your current hero. Older saves default to Hunt. Both modes feature wolves that leap toward moving targets, guards who brace and bash, twin Hexcaller strikes, and ranged Ashfall from the Crownless. Gold crowns mark Stormbound elites. Leave their lightning circles or defeat them before impact. They grant double gold, 50% more kill XP and at least Rare equipment.

Nightfall adds 45% monster health and 30% damage, faster attack recovery, and extra elite spawns. Each hit adds 25% incoming damage up to +100%. Avoid damage for five seconds or time a perfect evade to clear wounds. Flask cooldown increases to six seconds. Nightfall grants 40% more kill XP and gold. The separate trials are unchanged.

Run `python nightfall_test.py` for save and combat checks. Run `python balance.py` for first-room wins, mean time in seconds, HP lost across simulation steps and casts started. Run `python fullsim.py` for eight seeded three-room runs per class, difficulty and dodge strategy. Both simulations use level-six heroes with forge ranks 3/2/1, automatic targeting and area attacks. The full run also uses flasks. These scripts measure simulated combat, not human win rates.

## Counterstrike

Hold attack while stationary to pursue a nearby visible enemy. Release to stop assisted pursuit. Tapping an enemy locks pursuit until you move, evade or defeat it.

The Crownless rotates between a crushing blow, a hollow ring with a safe center and a line of fire. Dodge from a marked impact zone within the final 210 ms of a strike to gain 15 mana and charge a double-damage basic attack for 2.5 seconds. The attack button glows green when charged. Pool damage and charging animals do not trigger counters.

WebGL heroes use 18 bones each. Classic mode keeps the earlier renderer. Change view distance independently of character saves. Run `python counter_test.py` with Playwright and Chromium to test both rigs, timing, hazard geometry, touch controls and all three zoom settings.
