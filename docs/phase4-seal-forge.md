# Phase 4 · The Seal Forge

## Unlock and use

Defeat the Drowned Keeper, return through the sanctuary shortcut, and open **Hero → Seal Forge · Spellcraft** on the Sunfall healing mosaic. Advanced paths and relic crafting are available only there; a hero can inspect the catalog away from the sanctuary. Original First Light spell behavior is preserved until a branch is selected. Select a path, then choose one of its two specialized branches or the unchanged base.

| Path | Branch | Healing | Special damage | Radius | Cost / extra |
| --- | --- | ---: | ---: | ---: | --- |
| Still Water | Wellspring | 18% | 92% | −12 | Standard |
| Still Water | Stoneveil | 8% | 100% | Standard | 20% injury protection for 1.8 s |
| Searing Light | Solar Needle | 0% | 150% | −45 | +8 mana |
| Searing Light | Cinder Halo | 0% | 122% | +38 | +3 mana |
| Equinox | Tide Balance | 9% | 110% | +12 | Standard |
| Equinox | Ember Balance | 4% | 122% | Standard | +4 mana, refund 6 on a successful cast |

Healing/refunds/ward apply once per successful cast, never to empty casts. Damage percentages multiply the existing class special. Radius adjustments add to the current skill radius in world units. Stoneveil is a timed mitigation, not invulnerability; it clears when combat resets.

## Style relics and salvage

Craft a permanent seal with six shards and 100 gold. A forged relic applies only to its matching style and cannot be resold or reforged. One binding per style; no stacking. Unrelated equipment, uniques, previous gold and item sale values remain unchanged.

| Style | Relic and effect |
| --- | --- |
| Longsword | Sunsteel Edge: +8% basic damage |
| Twin sabers | Twinned Seal: −8% basic cooldown |
| Sword and shield | Pillar Ward: 40% frontal block instead of 35% |
| Ember pistol | Ember Coil: reload surcharge 0.55s instead of 0.70s |
| Frost staff | Frost Lens: +8% shot damage |
| Twin wands | Twin Reservoir: 12 rather than 8 mana on third landed main bolt |
| Glacial lance | Glacial Prism: +36 world-unit reach |

Spare Tempered/Rare/Legendary items produce 1/2/3 shards; the pack item is destroyed after confirmation. Unique and equipped items cannot be salvaged. No conversion from gold to shards or from relics to shards exists, and the storage cap rejects rewards before destroying an item. Transactions require a successful pre-save and post-save; on failure the in-memory craft resources and pack roll back and the save warning remains visible. A character can switch back to the original spell choice without resource loss.

Equipment rarity now changes 3D shoulder/leg geometry, layered armor and colors, and bound relics add a visible inlay on the active weapon. Classic mode has additional shoulder silhouettes and inlay geometry. The WebGL armor and weapon tier signature now uses the correct item-slot order.

## Save and evidence boundaries

The existing v2 character save retains optional v1 spellcraft state only after first use; old Archive and First Light character files remain compatible, and all item fields and existing values are preserved. New state is validated against earned Archive victory and class-specific relic bounds. Do not roll back with only an old client on the same storage origin: older builds may silently discard unknown optional fields. Export heroes before rollback; perform destructive tests only in isolated browser profiles.

The browser regression exercises both classes, new/old-file round-trips, all nine spell choices, seven relic hooks, armor geometry, unique protection, transaction failure and corrupted state. Fixed-gear seeded replay compares healing, actual damage, clears, deaths and time to kill across two styles per class. A second pressure policy deliberately misses alternate warnings to exercise injury, spell healing and flask consumption; scripted clean-policy results alone cannot demonstrate healing tradeoffs. Short scripted trials are not a measurement of real-player difficulty. Physical Android/GPU profiling and human cue/readability studies from prior phases remain open.

## Design references

The Metropolitan Museum's [Wedjat Eye Amulet](https://www.metmuseum.org/art/collection/search/587566) and [Djed Pillar Amulet](https://www.metmuseum.org/art/collection/search/329788) document ancient protective and permanence symbolism. The British Museum's [Seal showing Darius I hunting](https://www.britishmuseum.org/sites/default/files/2023-04/Luxury_and_power_large_print_guide.pdf#page=9) documents clay seals as impressed marks of authority. Ashveil uses these as broad inspiration for durability, restoration, crafted seals and geometric inlay. All names, effects, symbols and rituals in the game are invented, not claims about historical or religious practice.
