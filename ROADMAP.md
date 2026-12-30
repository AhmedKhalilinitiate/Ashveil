# Ashveil development plan

**Direction** — An original dark fantasy action RPG in which each ancient site teaches a combat skill, reveals a piece of the world's history and changes how an existing hero can fight. A player should be able to finish a short hunt on a phone, export the hero and carry on at a desktop.

## Current milestone · First Light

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

## Next development session

1. **Record a baseline.** Profile a common wolf pack, the two Watchers and a crowded Nightfall fight. Record browser, hardware, viewport, frame times and input delays. The current scripted runs do not measure real-phone performance.
2. **Rebuild one enemy.** Start with the Briar Wolf. Make the crouch, takeoff, airborne arc, landing and recovery distinct. Align damage to landing. Use the same timing in Classic and WebGL.
3. **Test before widening the change.** Check one wolf, a pack, narrow paths, shield facing and perfect evasion. Compare against the baseline. Then apply the same approach to the Iron Guard and Hexcaller.
4. **Keep development reproducible.** Add a documented source build and automated browser checks alongside the deployable HTML. Keep dated save fixtures and record the exact release commit for rollback.

## Standing release checks

- **Saves** — Import legacy JSON and the previous release. Verify both classes, inventory, equipped weapon style, upgrades, difficulty, ground loot, relics, location and quest progress. Exercise interrupted writes, a full storage quota, conflicting tabs and damaged files. Preserve the original on a failed import. Back up the current save before testing a rollback because older clients can discard newer fields.
- **Combat** — Run the browser checks for terrain, crypt, loot, Nightfall, armory, counters and First Light. Repeat the seeded simulations. Publish the build, loadout, number of attempts and limitations when reporting balance. Scripted clears are not human success rates.
- **Performance targets** — Aim for a 95th-percentile frame time under 16.7 ms on the reference desktop and 33.3 ms on a midrange Android phone during a ten-minute fight. Include the user's Android device when available. These are targets. No physical-device result has been established.
- **Interaction** — Check that the HUD does not cover the target or safe zone at 360 × 800, 390 × 844, 844 × 390 and 1366 × 768. Support touch and mouse. Use shape, movement and text alongside color cues.
- **Decision** — Log the build, evidence, largest remaining issue and next task in this file. A failed save check blocks release. A failed playtest sends the encounter back for revision before copying it into additional sites.

## Inspiration and boundaries

[UNESCO on Göbekli Tepe](https://whc.unesco.org/en/list/1572) and [the German Archaeological Institute's description of the enclosures](https://www.dainst.org/blogs/neolithic-gathering-and-feasting-at-the-beginning-of-food-production/) informed the ring of standing stones and two taller pillars. Ashveil invents the location, inhabitants and events. The game makes no claim about the site's original beliefs.

[Chesed, Gevura and Tiferet](https://www.chabad.org/kabbalah/article_cdo/aid/380796/jewish/Chesed-Gevura-Tiferet.htm) describes a relationship between giving, restraint and harmony in Jewish mysticism. The design borrows the idea of balancing opposing tendencies. The spells, effects and deity are fictional. There is no implied historical connection between Kabbalah and the archaeological site.
