# Sunfall west road · Lane A

Base 2c563c973d9dd447c0ebfae5ba4b0080344a8198. The images are real browser captures of a staged pounce at 190 ms remaining. The input and damage test separately walks from spawn and uses the game simulation. It does not wait for a human reaction.

| Renderer | Before | Candidate |
| --- | --- | --- |
| Classic 390 × 844 | ![Original mobile](classic-before.jpg) | ![Mobile timing cue](classic-after.jpg) |
| WebGL 844 × 540 | ![Original WebGL](webgl-before.jpg) | ![WebGL timing cue](webgl-after.jpg) |

## Playtest route

These are suggested human playtest checkpoints, not measured completion times.

- First minute — Leave the mosaic westward. Watch the first wolf, dodge as the two teeth close, then hold attack to counter. Try taking the hit on another run. The first pounce gives 960 ms of warning, with the existing 210 ms perfect evade window and 660 ms recovery cooldown.
- Second minute — Pick up the first item. Return to the mosaic for health. Reload to check the item. Push west past the opening area. One nearby wolf can move around the player while a packmate commits to a strike. Try approaching from both sides.
- Third minute — Line up a Sunder or bounce Shatter through the group. Compare switching between an attack and a spell while holding attack. Leave the road to test the regular open area.

## Profile

Run lane_a_profile.py with the base index and base knight paths as arguments. Each pair uses the same browser, DPR 1, viewport and canvas dimensions, with seeded randomness and a frozen encounter. One warmup batch precedes three batches of five draws. profile.json records CPU-side draw call duration and batch wall time with a small screenshot readback. These are software Chromium measurements with significant variance. They do not establish device FPS, sustained thermal performance or a speedup. Classic median submission went from 14.2 to 12.8 ms. WebGL went from 4.7 to 5.3 ms. Median batch wall time per draw went from 27.51 to 26.15 ms and 739.44 to 700.18 ms respectively.

## Limits

The four viewport checks validate opening HUD bounds, target sizes and overlaps. A DOM assertion checks the live status cue. Physical Android Chrome and in-app input, TalkBack, subjective feel, sustained frame rate and human readability need separate review. No save migration or Vault change. Review the PR and integration gates in issue 18 before release.
