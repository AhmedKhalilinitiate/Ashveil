# Ashveil · North Gate

This release brings together the inventory grid from #24, the Frostweaver changes from #25 and a new way to find the Crownless.

- Defeat eight foes in Sunfall Vale. Follow the crown on the map or press Pursue (G) to walk toward the North Gate. Steer, dodge or press Stop to take over. The short gold trail points around pillars. Other enemies can still attack you.
- Travel stops when the Crownless begins to rise. The gold ring shows time until arrival. Choose your own opening attack. Selecting the dormant boss directly now closes to summoning distance even with a long-range weapon.
- Equip Glacial Lance in Hero → Armory. Stand still inside a warning and use Blink to follow the blue diamond, or steer to aim.
- Open Hero → Pack to compare and equip loot. Existing upgrades and save files carry over. Before changing browsers or devices, export your hero in Save & heroes.

## Verification

Build with node build.mjs and node mobile.mjs. Run north_gate_test.py with Python and Playwright Chromium. It exercises the controls on desktop and two touch layouts, all seven weapons, cancellation, direct ranged targeting and 158 starting positions with ambient combat isolated. Run froststep_test.py for combat input and froststep_import_test.py with the previous index.html path for file import. The Phase 12 workflow checks inventory actions against the prior release. Device emulation cannot establish physical phone performance.
