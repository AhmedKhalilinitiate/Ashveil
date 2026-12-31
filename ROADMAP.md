# Ashveil development plan

**Direction** — An original dark fantasy action RPG in which each ancient site teaches a combat skill, reveals a piece of the world's history and changes how an existing hero can fight. A player should be able to finish a short hunt on a phone, export the hero and carry on at a desktop.

## Current milestone · Phase 7 · Reliability and polish (playable, acceptance open)

The playable foundation includes two classes, seven fighting styles, farming, ground loot, a three-room crypt, adaptive trials, Hunt and Nightfall. Chapter I adds the Court of First Light. The court is a short, repeatable encounter. It does not establish the scale or quality of a finished campaign.

The two Watchers introduce moving away from a mark. Oruun reverses the rule. The player must move into a turquoise sanctuary or time an evade. Victory unlocks a choice of three effects on Inferno or Nova. The next step is to check whether new players understand that reversal without help.

## Development sequence

Each row is a playable milestone. The order is a proposal. Preserve earlier characters and keep a working release available throughout.

| Phase | Build | Evidence required to advance |
| --- | --- | --- |
| 1 · First Light | Two Watchers, Oruun, eclipse shelter, spell choice, checkpoint and return | Complete on both classes, test each weapon, verify both sides of the shelter boundary, reload after one Watcher and after victory. Automated checks are in place. Human playtesting remains open. |
| 2 · Combat readability | Replace the most common enemy models first. Give the wolf, guard and caster distinct anticipation, recovery, hit and death poses. Keep the hero visible in crowds. Add directional sound and a reduced-effects option. | In a pilot of five new players, four should recognize each attack cue and explain a counter after two encounters. Check portrait, landscape, keyboard and mouse. |
| 3 · The Drowned Archive | Connect the court to a second ruin through a playable route. Introduce a bronze river serpent that hunts by ripples and a fictional keeper who changes the water level. Add a shortcut back to the sanctuary. | Players can discover the route, unlock the shortcut and return after reload. Verify encounters cannot trap melee heroes or allow ranged heroes to attack from outside the arena. |
| 4 · Spellcraft and equipment | Give the three First Light choices distinct follow-up branches. Add visible armor changes, weapon-specific relics and a way to salvage duplicates. | Compare healing, damage, time to kill and deaths with fixed gear. Test at least two viable builds per class. Verify no infinite resource loop and preserve old item values. |
| 5 · Age of the lost gods | Build a third site, the Observatory of Ash. Link the three fictional gods through quests, conflicting accounts and a finale that revisits the earlier mechanics. | A new hero can complete the story, recover after defeat and see the consequences of a choice. Reload every quest boundary. Keep the story rewards accessible to both classes. |
| 6 · Repeatable world | Extend the wilderness with reusable encounter groups, optional boss rematches and rotating hazards. Add difficulty-specific rewards after checking the economy. | Compare progression over twenty seeded runs per build and review real play sessions. Revisit any strategy that earns the best rewards while ignoring the encounter mechanics. |
| 7 · Release candidate | Finish accessibility, onboarding, audio mixing, settings, device tuning and recovery documentation. | Meet the device and save criteria below. Resolve all reproducible progression blockers and save-loss defects. Run an external playtest before calling the release ready. |

## Phase 2 release record · 30 December 2026

[Playable build](https://github.com/AhmedKhalilinitiate/Ashveil/commit/2a4a58eea0175ce85018bebb414048834d5abd25) · [Previous First Light build](https://github.com/AhmedKhalilinitiate/Ashveil/commit/a53e9223b67e066986c16e0c3641374dce54711e). To roll back, export both characters first and restore the previous index.html as a new commit. Keep current saves backed up separately.

Briar Wolves commit to a landing point, Iron Guards bring up a shield and Hexcallers raise two lights. Timed outlines, distinct shapes and stereo cues indicate the attacks. A visible silhouette helps locate the hero behind enemies. Reduced effects are a local preference. Character files remain version 2.

**Evidence.** The browser checks covered frontal blocks, a four-wolf pack, open and blocked lanes, hits at landing, evades, guard interruption, both hex marks, pose cleanup, stereo channel energy, keyboard, mouse, touch and both renderers at the four target sizes. Both synthetic First Light exports survived import and reload field for field. Save fault checks, trials, terrain, loot, crypt, Nightfall, armory, counters and First Light checks passed during development. After the final rendering optimization the Phase 2, counter and First Light browser suites passed again. Rebuilding produced identical HTML.

Five seeds per weapon style with scripted evasion produced 35/35 Court clears at level 5 on Hunt with gear [2,1,0]. At level 6 with gear [3,2,1] the crypt script cleared 35/35 Hunt and 34/35 Nightfall runs. One Glacial lance run fell short. These are regression checks with automated inputs.

**Performance.** Chromium 143.0.7499.0 with SwiftShader on Xeon Platinum 8573C, 844 × 390, Balanced. Each sample covers the wait for the next frame plus movement and drawing. Figures are median / maximum milliseconds for 18 samples after five warmup frames. The synthetic movement column measures work from setting a movement key through draw submission. Display and physical input latency remain unknown. Short software-rendered runs are sensitive to host load.

| Scene | First Light frame | Phase 2 frame | First Light movement | Phase 2 movement |
| --- | --- | --- | --- | --- |
| Four wolves | 328.5 / 537.9 | 323.2 / 578 | 3.4 / 13 | 12.1 / 43.5 |
| Two Watchers | 108.1 / 138.7 | 139.5 / 180.6 | 2.7 / 11 | 11.3 / 37.6 |
| Nine Nightfall enemies | 317.6 / 351.7 | 384.4 / 604.6 | 5 / 10 | 14 / 31.7 |

## Phase 2 timing follow-up · 30 December 2026

[Timing update PR](https://github.com/AhmedKhalilinitiate/Ashveil/pull/2) was independently tested and published. Actual browser frame function simulated one second at 30–144 Hz and across 384.4 ms slow frames. A one-second stall is capped at 500 ms to avoid runaway catch-up; menu resume does not add phantom elapsed time. Held movement, cooldown, evade and deliberate 34 ms hit-stop passed. This remedies discarded simulation time, not a claim of improved rendering FPS. Physical hardware and cue comprehension remain open.

## Phase 3 playable slice

[Chapter II design and implementation](docs/phase3-archive.md): follow the Court's north gate after defeating Oruun, open the sluice, fight the river serpent, descend to the keeper and unlock a persistent sanctuary shortcut. Archive progress and two new loot zones explicitly round-trip through the current save codec. Both classes passed actual browser route, checkpoint, tide/evade, reload, fresh-profile export/import and shortcut tests. Legacy First Light fixtures still round-trip exactly. Scripted balance runs cleared both encounters in 70/70 seeded attempts over seven weapon styles and two difficulties; this is not a human win-rate estimate. The compact 3D preview uses existing crypt geometry with new aquatic lighting, water cues and articulated serpent. It does not complete the full underwater environment or human/device quality gates.

## Phase 4 · Seal Forge

[Spellcraft and equipment reference](docs/phase4-seal-forge.md): after Archive victory, unlock six specialized branches of the existing three First Light powers, seven style-specific relics, a bounded irreversible spare-item salvage economy and visibly differentiated armor silhouettes. Optional validated save state preserves old equipment, first-light choices, Archives, inventory and uncollected loot. Previously saved v2 characters import unchanged until using spellcraft. Human/device gates from Phases 2–3 remain open; Phase 4 balance is also subject to real-player testing.

## Phase 5 · Age of the Lost Gods

The Observatory is the closing site of the First Age. Oruun, Neris and Vael give contradictory accounts of the disaster. Two tablet checkpoints lead to a permanent oath. The choice changes the final refuge, the sky after victory and a perfect-evade blessing. Chapter III adds a standalone WebGL arena, a Classic drawing, a two-winged boss and a once-only reward. All characters can choose either ending. Previous release for rollback is `f8a546b51da489ca609de5de2041cedc52ddfda8`. Back up current exports before rolling back.

**Browser evidence** — `phase5_test.py` uses two synthetic exports made with the previous Seal Forge build. It checks witness order, progression locks, both oaths, death recovery, cast boundaries, blessings, re-entry, reward duplication, malformed saves and equipment retention. `phase5_sim.py` runs fresh heroes from First Light through both Archive fights and the finale. Four seeds per weapon style completed all four encounters on Hunt, 28 out of 28 runs. The script uses no gear upgrades, reads attack positions directly and enters the Court immediately. This verifies that the story can be completed. Human difficulty, discovery and physical-device performance need separate checks.

## Phase 6 · The Shifting Wilds

This milestone adds repeatable two-camp expeditions from the sanctuary, three outdoor settings, six enemy groups, three rotating hazards and a choice of three optional echoes. These are linked encounters with a northern crossing. The older infinite wilderness remains separate. The Archive now has its own flooded hall, animated water, directional warning sounds and an articulated twin-trident Keeper. Rollback reference is `ca0b1b52faef535cf893e0392ad5254099acd8c5`. Retain exports before rollback.

**Balance method.** Each difficulty and strategy gets twenty first-attempt runs per weapon style at level eight, gear [3,2,1], Equinox, solar oath, rank one, seeds 700–719. The reactive controller reads cast geometry directly, moves away from hazards and uses evasion. The attack controller still approaches targets, attacks, casts and uses flasks. Neither script retries a death. The comparison covers the two camps and excludes optional echoes. A clear measures scripted completion, not human performance.

The first pass let the attack controller clear 133 of 140 Nightfall runs. Increasing enemy life, strengthening the second group, raising environmental damage and checking every hazard reduced that count. Even on the tuned build the three melee styles cleared all 20 Nightfall trials per style with each controller. Check ranged survivability and melee sustain with players before changing rewards again.


| Difficulty | Controller | Cleared / 140 | Hazard bonuses | Mean gold per attempt | Mean XP per attempt |
| --- | --- | --- | --- | --- | --- |
| Hunt | react | 140 | 122 | 103.8 | 220.2 |
| Hunt | attack | 140 | 6 | 83.1 | 182.9 |
| Nightfall | react | 140 | 132 | 137.6 | 283.4 |
| Nightfall | attack | 91 | 3 | 74.6 | 157.6 |

The browser checks import two synthetic Phase 5 saves, compare serialized fields, reload in both camps, exercise the northern crossing and the button, retry after death, open all three rematches, reject invalid records and check return to the sanctuary. The rematch checks use forced damage and advance the final seal to verify state transitions. They do not measure rematch difficulty. The story simulation separately reached both endings across 28 runs. Ten regression suites passed during development, covering earlier saves, storage faults, combat, controls, gear, loot, Nightfall, terrain and chapters I and III.

## Phase 7 · First reliability slice (published)

A frame exception pauses combat and prevents later autosaves from replacing the last successful checkpoint. A recovery dialog offers the stored original bytes for download and an explicit Classic retry. The same protection applies to both the full and lightweight mobile entry points. The screen vignette is cached by size and critical-health state. Menu buttons have larger minimum targets and visible keyboard focus. This is not a release-candidate sign-off; physical phone confirmation, broader character/terrain art, combat cue recognition and measured economy tuning remain required.

## Phase 7 · Second polish slice (published)

[PR6](https://github.com/AhmedKhalilinitiate/Ashveil/pull/6) shipped region-sensitive terrain texture blending, distinct armor/cloth/gem materials, critical feedback and automatic rendering budget adjustment; rank 5–8 expedition pressure increased while rank 1–4, rewards and saves were unchanged. [CI](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52795504392) compared 560 seeded runs: rank 8 responsive 35/35 before and after, attack-only 35→29/35. Software frame p95 in Nightfall improved 133.3→116.7ms with adaptive pixel ratio 0.86→0.72. Real device and external player acceptance remain open.

## Phase 7 · Core polish (published)

Bounded terrain mesh chunks retain the same original vertices, normals, material, UVs and picking plane; the renderer can cull distant triangles without reducing pixel resolution. Pose refinement incorporates distance-derived stride blending and toe-off, with recoil/thrust cues. Keyboard menu focus, action buttons and five-level saved volume preferences are independent of character saves. Compare equal-quality geometry counts, actual picking and sustained frame profile; sample intermediate and high-rank expeditions and rematches. No release-candidate sign-off or world expansion.

## Phase 7 · Monster art and endgame (published)

[PR8](https://github.com/AhmedKhalilinitiate/Ashveil/pull/8) added four original regional silhouettes and matching Classic/WebGL procedural animation, with 56 actual PNG captures. [PR9](https://github.com/AhmedKhalilinitiate/Ashveil/pull/9) tuned intermediate ranks 5–7, added fixed Neris/Vael reward premiums and charge/defeat art; 1,120 expedition and 336 echo before/after runs, 80 actual screenshots, no character save migration. Rank5 reactive 35/35 and attack-only 34→33 of 35 in isolated rank contexts; full-loop gold/second gap narrowed, not eliminated. No human or physical-device quality sign-off.

## Phase 7 · Static rendering (published)

Smaller spatial scenery batches allow frustum culling without changing geometry/detail. Cache the invariant minimap at the actual canvas density while rendering live markers and use a single-pass off-screen enemy priority. Gate equal resolution draw submissions and unchanged screen picking, actual minimap pixel differences, orientation/resize cache invalidation, landscape/portrait performance and full previous tests. See the [physical-device and external-player acceptance runbook](docs/phase7-acceptance.md).

## Phase 7 · Creative direction reset

The owner's feedback is clear: functional breadth is insufficient; menu clutter and prototype feel remain. [Creative direction and vertical-slice plan](docs/creative-direction.md). First candidate replaces the one-scroll pause panel with a smaller tab structure, persistent Resume and progressively disclosed controls; actual screenshots and navigation tests at the four target sizes. No further expansion until external player and physical-device gates have credible evidence.

## Next development session

1. Keep Phase 2 through Phase 6 quality acceptance open. Prioritize crowded frame times. Profile the terrain, character geometry and warnings separately on a physical Android phone and a GPU desktop for ten minutes. Check touch response during attacks.
2. Give five first-time players two encounters per enemy without coaching. Ask what predicted each attack and how to avoid it. Record correct answers separately for each enemy. Revise any cue scoring below four of five.
3. Retest Court reversal, Archive tide/shortcut and Seal Forge build choices with both classes. Review the new flooded hall, Keeper animation and directional water cues on speakers and headphones.

4. Check whether new players can find the tablets, understand that the oath is permanent, recognize the four seals and describe their ending. For Phase 7, test high ranks, late-game loot inflation, repeated retries, rematches and phone controls with real players before release sign-off.

## Standing release checks

- **Saves** — Import legacy JSON and the previous release. Verify both classes, inventory, equipped weapon style, upgrades, difficulty, ground loot, relics, location and quest progress. Exercise interrupted writes, a full storage quota, conflicting tabs and damaged files. Preserve the original on a failed import. Back up the current save before testing a rollback because older clients can discard newer fields.
- **Combat** — Run the browser checks for terrain, crypt, loot, Nightfall, armory, counters and First Light. Repeat the seeded simulations. Publish the build, loadout, number of attempts and limitations when reporting balance. Scripted clears are not human success rates.
- **Performance targets** — Aim for a 95th-percentile frame time under 16.7 ms on the reference desktop and 33.3 ms on a midrange Android phone during a ten-minute fight. Include the user's Android device when available. These are targets. No physical-device result has been established.
- **Interaction** — Check that the HUD does not cover the target or safe zone at 360 × 800, 390 × 844, 844 × 390 and 1366 × 768. Support touch and mouse. Use shape, movement and text alongside color cues.
- **Decision** — Log the build, evidence, largest remaining issue and next task in this file. A failed save check blocks release. A failed playtest sends the encounter back for revision before copying it into additional sites.

## Inspiration and boundaries

[UNESCO on Göbekli Tepe](https://whc.unesco.org/en/list/1572) and [the German Archaeological Institute's description of the enclosures](https://www.dainst.org/blogs/neolithic-gathering-and-feasting-at-the-beginning-of-food-production/) informed the ring of standing stones and two taller pillars. Ashveil invents the location, inhabitants and events. The game makes no claim about the site's original beliefs.

[Chesed, Gevura and Tiferet](https://www.chabad.org/kabbalah/article_cdo/aid/380796/jewish/Chesed-Gevura-Tiferet.htm) describes a relationship between giving, restraint and harmony in Jewish mysticism. The design borrows the idea of balancing opposing tendencies. The spells, effects and deity are fictional. There is no implied historical connection between Kabbalah and the archaeological site.

## Phase 8 · Godfall Vault (secret dungeon milestone)
A hidden stair in the southwest Barrows unlocks a three-guardian chain: Vhal the Stonebound, Ilyr the Hollow Warden and Aethrion the Unmaking. Walk to discover the entrance; the atlas only reveals it after discovery. Increasing fixed HP, contact damage, telegraph complexity and recovery time. Earlier victories remain cleared on retreat/death; each pays exactly once. Two intermediate legendary ground rewards and a final, soulbound God-tier weapon (24 item ranks, perfect evade heals 8% max life and restores 10 mana when worn). Full packs hold the divine cache; no sale/salvage/duplicate claim. Optional validated `abyss` checkpoint; old saves and old quality 1–4 loot semantics retained. Original rock-cut cavern architecture inspired by [UNESCO Cappadocia](https://whc.unesco.org/en/list/0357/); objective hints follow [Xbox XAG109](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/109/). The atlas labels real existing regions and player location; it does not teleport. Real physical device, player comprehension and commercial art quality remain open. Further weapons and additional hidden areas must be released only with compatible saves and independently verified gameplay/reward balance.

## Phase 9 · Witchwood Moonwell (ordered exploration quest milestone)
A hidden southwest Witchwood shrine opens a clue-driven root/water/moon route. The player must walk to each in-world stone, read the clue and attune in order; an incorrect choice is nonpunitive. The atlas progressively shows the next discovered destination and text compass guidance; returning to the physical stone well earns an ordinary legendary focus, 85 gold and 140 XP exactly once. Optional `moonwell` v1 record, no new room/ground zone/rarity domains; old saves readable, export before new progress and avoid older clients. Full-pack and failed-save rollback; sale of the reward does not enable repeat payout. Independent browser evidence [52900606817](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52900606817) passed both classes/renderers, actual ambient combat routes, prior 42 Godfall cases and old save regressions. Original water architecture inspired by [UNESCO Rani-ki-Vav](https://whc.unesco.org/en/list/922), redundant cues by [Xbox XAG103](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103). No new weapon mechanics or world map expansion; next priority is human playtest and stronger weapon/content depth after verified release. Physical Android/commercial quality remains open.

## Phase 10 · Opt-in device playtest diagnostic evidence
The next quality gate is real hardware, not another claim from software-renderer CI. Optional local diagnostics in Hero → Settings → Display & controls measure bounded frame intervals, safety-cap dropped wall time, intentional hit-stop, other unadvanced time, coarse renderer/quality/viewport and abstract input-handler acceptance/strike release. No save/schema changes, no transmission, memory-only capture and manual JSON download/discard. [Documentation](DEVICE-DIAGNOSTICS.md). The initial browser proof [52903600738](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52903600738) passed actual keyboard WebGL and touch Classic capture/stop/download/discard/reload, unchanged standing hero and no HTTP requests; short 1.2-second sample WebGL p95 150 ms, Classic 16.7 ms in CI software rendering (not hardware performance). Full physical ten-minute tests and new-player readability remain open. The latest public gameplay assessment [52902900170](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52902900170) completed the first hunt, loot, Pack/Atlas and sanctuary return in three isolated real-input browser profiles. Lane coordination and human-quality gates live in [issue #18](https://github.com/AhmedKhalilinitiate/Ashveil/issues/18).

Recovery refinement: captured synthetic frame fault direct-download (with and without active capture) verified in actual landscape WebGL and portrait Classic profiles, no raw error text or storage mutation; [52904378701](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52904378701). Matched scene software frame p95 unchanged with capture disabled or active (133.4 ms landscape, 133.3 ms portrait at matching .86→.72 adaptive pixel ratios), same 98/74 draw calls and geometry. CPU timing varies; this is not device FPS or a claim of commercial performance.

## Phase 11 · Ordinary surface reward pacing
Ordinary surface XP/gold only taper after level 5 Hunt / level 9 Nightfall and enemy level + 2, bounded at 24%/50% of prior payout. No change to XP thresholds, old save values, on-level/boss/dungeon/legacy/quest/trial rewards, combat stats or gear. Exploratory seed fixture aliasing flaw was identified and corrected; the corrected final candidate [52907471804](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52907471804) proved exact 112 duplicate outcomes per build and identical paired survival for 280 cases per build (276/280 each, same four failures). Normal median gained levels L1/5/10/25 from +10/+9/+7/+4 to +8/+5/+3/+1; Nightfall +11/+11/+9/+5 to +10/+8/+5/+1. Both Moonwell ambient routes cleared with the unchanged quest reward and slower level pacing. 144 actual reward contracts/old-save byte comparison, paired no-new-failure gate, full existing regressions. [Detailed evidence](ECONOMY-BALANCE.md); Lane A owns [Glacial Lance investigation](https://github.com/AhmedKhalilinitiate/Ashveil/issues/18#issuecomment-8244818529). Actual human pacing/feel remains open.

## Phase 12 · Visual equipment and pack
Actual live-game screenshots exposed a dense text inventory. Original icon-led three equipment slots, 24-item pack grid, single selected-item comparison/action panel and compact Pack/Equipped tabs replace repeated action rows; pack first above fold, responsive 44px controls, roving keyboard focus and explicit rarity/perk/delta labels. No save/loot/combat/economy change; preserve equip swaps, temper, sale confirmation/soulbound, Lost loot and Forge. [Four-viewport source proof](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52913494060) actual keyboard/touch actions and exact encoded reload, plus old crypt/save tests. [UX details](INVENTORY-UX.md). This is the second substantive representative change for CI shadow equivalence; original workflow triggers remain active. Actual human/device quality remains open.
