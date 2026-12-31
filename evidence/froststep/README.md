# Froststep playtest · Lane A · #18

From 614b17e. No economy, persistence, boss, rematch, combat clock or CI edits. Try Frostweaver → Hero → Armory → Glacial lance on the west road. Stop in a danger ring. Follow the blue diamond with Blink or steer to override. The marker predicts movement, never guarantees safety against a moving enemy. No automatic evasion. Boss proximity, duels and interiors suppress assistance. A deliberate directional input takes priority over residual velocity in eligible surface encounters.

| Renderer | Before | After |
|---|---|---|
| Classic | ![before](classic-before.jpg) | ![after](classic-after.jpg) |
| WebGL | ![before](webgl-before.jpg) | ![after](webgl-after.jpg) |

## Findings

The route controller attacks the closest target, zeros velocity and aims away from the center of a warning. A centered warning resolves due east. With long reach and long recovery, this can pull play toward Cinder Ridge. Shortening range to 330 or recovery to 520 ms each eliminated the three initial deaths on five seeds. Faster projectiles, earlier dodging and filtering obstructed targets each left three deaths. Aiming away from the attacker left one. These probes change encounters as well as exposure, so they cannot isolate one human difficulty cause.

Froststep samples twelve directions and favors clear return fire. A retreat beyond effective range could otherwise pull an attacking hero straight back across a poison pool. The first prototype introduced a level 5 death on seed 101. The revised scoring removed that regression in this sample. Damage, piercing, range and recovery are unchanged.

Keyboard and emulated touch at 20 ms steps, level 1 starter equipment, fixed target 70 units away. Release was 140 ms throughout. Measured first hit and second attack start in ms follow.

| Weapon | First hit | Next attack |
|---|---:|---:|
| Longsword | 140 | 560 |
| Twin sabers | 140 | 340 |
| Sword and shield | 140 | 600 |
| Ember pistol | 180 | 360 |
| Frost staff | 200 | 520 |
| Twin wands | 200 | 340 |
| Glacial lance | 180 | 780 |

Both input paths canceled the second windup. The stationary landing error was below 0.001 world units. The keyboard and stick overrides, boundaries, a pillar, poison, nearby boss suppression and duel suppression are covered. Prior build file inputs restored and reloaded both heroes in clean browser contexts. The old Phase 7 pixel test expects changes on every weapon against its historical reference. Pointing it at 614b17e fails on the unchanged longsword. Leave that test and its historical reference intact.

## Interpretation and release limits

Paired 60-second runs across levels 1, 5, 10 and 25, both difficulties and five seeds reached 279/280 alive from 276. No new deaths. Frost staff Nightfall level 1 seed 101 still dies. The 240 non-Lance rows were identical. Twenty additional level 1 Nightfall Lance seeds reached 20/20 from 2/20 with median kills 25 from 7.5. The controller rarely reaches even the first waypoint on that setting. This is a survival stress test, not a campaign clear.

The 40 Lance rows reached 103 route markers from 85 but boss kills fell from 57 to 32. Level 5 Nightfall incoming damage rose from 558 to 2419 in aggregate. Check north gate routing against intentional boss pursuit and manual steering before shipping. Do not infer boss balance from an uncontrolled encounter count. Check physical Android and first-time human comprehension separately. Matched headless draw timings in profile.json were slower on CPU in this sample. Readback includes software rendering and browser automation. No phone performance claim.

## Reproduce

Build both pages normally. Export the base index.html as baseline.html. Set CHROME_PATH if using a system browser. All browser sessions are disposable.

```sh
python froststep_test.py
python froststep_import_test.py baseline.html
python froststep_profile.py baseline.html
PAGE=baseline.html OUT=probe.json python frost_probe.py
export ECONOMY_SEEDS=13,71,101,211,307
for page in baseline.html index.html
do
  ECONOMY_PAGE=$page ECONOMY_OUT=$page.json python economy_pacing_audit.py
  PAGE=$page OUT=$page-extra.json PROBES=base LANCE=1 SEEDS=23,37,59,83,139,167,229,311,353,419,463,521,659,743,827,967,1009,1201,1301,1409 python frost_probe.py
done
```
