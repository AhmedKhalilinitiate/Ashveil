# Phase 3 · The Drowned Archive · rules prototype

This branch is an engineering prototype of the next roadmap milestone, not the playable Chapter II release. It does **not** change the production game, character saves, compiled HTML, or current route. Keep Phase 2 hardware and human-playtest gates open.

## Original encounter direction

Ancient submerged walls, displaced columns and harbor stones inspired by the documented underwater remains of [Alexandria, UNESCO World Heritage tentative list](https://whc.unesco.org/en/tentativelists/1822/). [UNESCO's Alexandria underwater heritage initiative](https://www.unesco.org/en/articles/unesco-chair-underwater-cultural-heritage-established-alexandria-university-egypt) records the regional archaeological research. The invented Archive, serpent, keeper, religious symbolism and storyline are fantasy; they do not claim to represent a historical practice or site.

Route: after defeating Oruun, discover an exit in the Court. The flooded causeway teaches ripple attacks from a bronze serpent. Then enter the keeper's archive: the keeper announces a rising tide and players reach either raised shelf or properly time an evade. The water hazard must not turn into a movement wall; otherwise a melee hero can be trapped. The keeper also uses localized ripples and transverse current bands. Victory unlocks a persistent shortcut back to the sanctuary. Repeat encounters are explicit and never award a duplicate completion from a replayed event.

## Implemented in this branch

- `drowned_archive.mjs` pure deterministic rules: validated checkpoint, chapter discovery gate, serpent-to-keeper transition, completion/shortcut, explicit repeat, capped predictive ripple, telegraphed tide and current bands, shelf calculation, evade resolution.
- `drowned_archive_test.mjs` migration, invalid-data rejection, duplicate transition and 875 positional grid checks.
- No game UI integration, assets, enemies, scaling/economy, or actual save storage yet. Node tests do not establish whether a real player can recognize a warning or reach a shelf under combat.

## Integration sequence (after Phase 2)

1. Import rules into a source module used by the browser build, expose discovery at the Court exit rather than another disconnected menu teleport. Keep the original Court origin and the two persistent defeated-stage bits independent.
2. Extend the current v2 codec with one optional validated archive record since it drops unknown keys; do not overwrite old slots or claim rollback through older clients is lossless. Add fixtures for both classes before and after serpent/keeper victories, recovery, repeat and return; verify corrupted or incompatible imports do not replace current saves. Preserve all existing weapons, First Light spells and equipment.
3. Author a new 3D chamber and serpent model with anticipation/landing/recovery, water-level cues visible in Classic and WebGL, matte geometry and depth separation. Provide an always-available dry shelf, no movement wall and safe positioning for melee and ranged. Preserve accessibility with shape + contrast + audio (not color alone) and reduced-effects.
4. Wire damage to exactly one encounter resolution and actual frame loop, never from the renderer. Tests must hit the water boundary, verify an evade, race/duplicate completion, reload each checkpoint, test all 7 styles for attacks from outside the arena and melee reach, and test shortcut return.
5. Run full regression and build determinism, compare real device frame timings and human warning cue comprehension before widening. Only publish once main is current, changes are tested and acceptance gaps are stated.

## Run

```sh
node drowned_archive_test.mjs
```
The next integration checkpoint requires a working game build and browser play-through; it is not satisfied by these standalone rule tests.
