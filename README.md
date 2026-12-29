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

## Sunfall Vale

The gold strip tracks level XP and weapon mastery. Hunt Briar Wolves to the west, Iron Guards to the east and Hexcallers in the north. Kill again within seven seconds to build up to a 40% XP bonus. Ordinary Vale enemies return after 14 seconds if you have moved at least 117 world units away from their spawn.

Every 12 mastery marks add 3 attack power. At rank 1 every third basic attack becomes a circular cleave or a fan of shards. Rank 3 expands the special attack. Bosses grant four marks. Stand on the central sun to recover life and flasks. Leaving your hero there when you log out earns up to six rested kills, each worth 50% extra base XP.

Choose **Hero → Travel to wilderness** to visit the original procedural map. Travel resets the current position and active enemies. Older characters start at the sanctuary with their earned stats and equipment. Recent ordinary kill locations are tracked only in the wilderness.

## Development

Open index.html directly or serve it with a static HTTP server. No external assets, dependencies or build step. GitHub Pages serves the repository root. This first playable version repeats four region themes and one scaling boss across procedurally populated terrain.
