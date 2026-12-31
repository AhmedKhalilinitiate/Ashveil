# Salt Meridian

Walk south beyond the Barrows. The survey map and minimap extend to the new shoreline. The playable rectangle grows by 560 units of depth, from 2,090 to 2,650, with unchanged width. Nine new camps share the existing surface. Vesper guards the bronze dial at (0, 1340). Hold the eye of the first warning or retreat past the outer edge. Escape the center before the second strike. Below half health both windups get shorter.

Ground loot shows a countdown and shrinking bar or a diamond for protected items. The timer uses 30 seconds of active simulation, including other zones. Menus, background suspension and offline time are excluded. On expiry a timed item leaves the floor and Lost loot together, without adding gold. Picked up items have no timer. Drops from elite and boss enemies, Legendary and Unique drops, and legacy items with unknown provenance are untimed. God-tier rewards retain their original handling. At the existing 150-item save limit, the oldest timed drop converts to gold. If no timed drop exists, a new drop converts instead.

The existing v2 codec retains optional remaining seconds on individual timed drops. Back up the original before trying a preview. North Gate cannot represent the new southern region or retain the timer on import. Use separate preview slots and do not move a preview save back into production.

Run the standard build and then python salt_test.py and python loot_expiry_test.py and python loot_recovery_test.py with Playwright. The optional python meridian_preview.py creates a standalone playtest using independent save keys. It gives fresh trial heroes level five and starter gear near the dial. The regular pages still start at Sunfall. Existing imported characters retain their level and location.

In Hero → Pack → Lost loot, timed drops appear first. Collect timed fills available slots in order of expiry, favoring higher rarity on a tie. Protected items stay available for individual pickup. On the ground, the last five seconds are highlighted.
