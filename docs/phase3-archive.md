# Drowned Archive · Phase 3 integrated preview

Development branch only until independent CI and integration review. The First Age fictional ruins take inspiration from [UNESCO's Alexandria underwater ruins](https://whc.unesco.org/en/tentativelists/1822/) and [the Shushtar hydraulic system](https://whc.unesco.org/en/list/1315/). This is a fantasy chapter, not a historical reconstruction.

## Preview route
1. Defeat Oruun. Walk to the northern gate of the Court and choose Drowned Archive from Court options or Hero.
2. Open the amber sluice near the causeway's southern landing. The bronze serpent predicts movement with ripples; dodge away and attack.
3. After defeating it, reach the northern gate. Confront the keeper in the second chamber.
4. A rising tide threatens the center; either outlined side shelf is safe. Current bands and localized ripple patterns have distinct warnings. Damage only resolves at the end of a cast; evades and reachable floor remain available.
5. The keeper gives a persistent shortcut, earned loot and completion; return to Sunfall and use the shortcut from the healing mosaic.

## Engineering boundaries
The branch adds a separate archive record to v2 saves only after discovery, explicitly validating stage/room consistency and new loot zones; old fixture encodings remain unmodified. Existing v2 clients before this change may reject new room/loot values or discard optional archive fields, so export both characters before rollback. Do not test preview on the same browser origin as production saves: query strings share localStorage. Use a fresh browser profile or genuinely separate origin. The archive is initially a compact two-chamber slice using the existing crypt base, new water overlay/lighting and articulated serpent geometry, not a fully authored underwater biome. No player telemetry upload.

Rules tests cover state, invalid records, duplicate completion, and 875 positions. Browser test exercises both classes, existing import fixtures, physical-route gate/sluice, checkpoint reload, tide/dodge, loot, complete return and fresh-profile export/import. Scripted tests do not certify real-player difficulty, physical Android performance, independent external playtesting, or commercial-grade art. Seven-style scripted balance passed 70/70 both-encounter clears over five seeds per difficulty/style at level 7 with gear [3,2,1]. Mean scripted times ranged 13.03–15.64 s (Hunt) and 17.08–20.73 s (Nightfall). Remaining: visually distinct submerged architecture, boss animation/sound, actual-device frame-time profiling, and five-player cue acceptance before closing Phase 3.

Run `node build.mjs`, `node timing_test.mjs`, `node drowned_archive_test.mjs`, and `python archive_test.py` using the repository's documented Node/Playwright setup.
