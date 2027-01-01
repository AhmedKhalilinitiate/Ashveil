# P1 initial quality baseline

Baseline c784a47139047925122d6cf9cff67b6b51caf17a. Headless Chromium 143.0.7499.0, Playwright, SwiftShader on a shared software-rendering environment. This is not a physical-device or human playtest. Measurements are exploratory, not release acceptance.

Run from repository root with CHROME_PATH pointing at Chromium:

    CHROME_PATH=/tmp/chromium python phase7_first_hunt_test.py
    CHROME_PATH=/tmp/chromium python save_test.py
    CHROME_PATH=/tmp/chromium python frame_profile.py index.html

First hunt passed the scripted opening, tell, attack clock, reward, collection, reload and return on desktop Knight WebGL, touch-sized Frostweaver WebGL and touch-sized Knight Classic. The fixture positions enemies and forces combat state. It cannot establish unaided first-fight timing, subjective clarity or physical touch usability. Save migration, invalid data, quota, interrupted writes and recovery passed. See logs.

At 844x390 in WebGL with reduced motion, the existing profile recorded 30 measured frames per scene. Pack and Nightfall p95 frame intervals were 83.4 and 83.3 ms, while Watchers, Serpent and Keeper were 33.3, 33.3 and 33.4 ms. CPU submission is not GPU time. Shared-runner SwiftShader and synthetic scenes prevent any inference about physical hardware. Repeat on actual devices with sustained 10-minute traces before acceptance.

## Workstream review and integration risks

A and B reserved distinct files on c784a471. No P1 candidate was open when checked. Exact candidate heads need independent review once published. A must preserve tells and reduced motion. B must exercise one-time reward, full inventory, old save import, reload and protected loot. Merge A first, rebase B against resulting main and retest. Neither standalone success establishes integration.

## Release gates and study

Run both classes and both renderers on exact candidate head, plus save migration, import/export, recovery, progression and real-input public smoke after deployment. Reject crashes, missing hero, stuck input, corrupted saves, loss of protected rewards and unreadable attack warning. Record device, browser, resolution, quality, build hash and scenario. For matched 10-minute physical captures target p95 frame interval <=16.7 ms desktop and <=33.3 ms Android, without crashes or save loss. Report failed targets rather than hiding them with emulation.

Recruit five first-time players without coaching. Give each a clean save and ask them to play the first journey. Record time to first combat, whether they independently identify objective, enemy warning, reward and return, deaths, confusion and interventions. Target at least four of five identifying each item without intervention. Ask players to explain their choices before offering hints. These are proposed/roadmap gates and remain untested.

Commercial benchmark: Blizzard documents remapping, hold-to-toggle, loot audio cues, adjustable text and highlighting in Diablo IV (https://news.blizzard.com/en-us/article/23954932/combatting-demons-with-accessibility-in-diablo-iv). Audit Ashveil against each feature by real interaction before claiming a gap. Compare independent observable outcomes, not proprietary artwork.

## Still required

Matched fixed-resolution first-hunt captures across both renderers and both heroes, physical input latency and actual player trials, full progression/loot regression matrix, actual human review of telegraphs and visuals, candidate reviews, and a fresh isolated CI shadow experiment. Current CI research already reports coverage equivalence for a previous source snapshot, which is not evidence for this head.
