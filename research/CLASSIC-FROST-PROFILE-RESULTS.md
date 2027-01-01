# Classic Frostweaver — causal rendering profile
January 1, 2027. Source production: `4b5ea7647ec6a697bc81f570b68333ff8b0f028d`; both page Git blobs asserted in CI (index 16114e6..., knight 3f0c47f...). No production code, workflow or protection modified.
## Result
Classic Frostweaver delay is caused by hue-rotate Canvas2D filtering applied to each procedural polygon of the chilled Briar Wolf. Real Frost attack introduces slow=1.38s; forcing slow on Knight reproduces cost, while removing slow or suppressing only hue-rotate during hero(m) returns frame timing to baseline. This is stronger than a correlation with class. Filter costs deferred raster/composition, not necessarily JS submit. Exact physical GPU behavior not established.
- [Fixed scene experiment](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/53144896500) (2 reversed-order repeats, 21 measured RAF intervals per configuration after warmup; frozen render state, actual tap to contact)
- [Advancing gameplay-clock cue experiment](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/53145224913) (2 alternated repeats; actual tap, same hit and slow, normal game frame(t) advancing for >3.5 sec, isolated cue wrapper).
- [Source and scripts](https://github.com/AhmedKhalilinitiate/Ashveil/tree/16371d3ef0823312f5050dd90d6ff541d0711e17/research).
## Fixed same scene (390x844, DPR1, reduced effects, same seed)
| Repeat | Renderer/class | Variant | p50 ms | p95 ms | CPU submit p50 ms | Filter observations |
|---|---|---|---:|---:|---:|---:|
| 1 | classic/Knight | idle | 16.7 | 16.7 | 3.9 | 0 |
| 1 | classic/Frost | idle | 16.7 | 16.7 | 4.1 | 0 |
| 1 | classic/Knight | hit | 16.7 | 16.7 | 4.0 | 0 |
| 1 | classic/Frost | hit | 316.6 | 333.4 | 5.1 | 26 |
| 1 | classic/Frost | no-slow | 16.7 | 16.8 | 3.9 | 0 |
| 1 | classic/Knight | forced-slow | 316.7 | 333.4 | 5.2 | 26 |
| 1 | classic/Frost | no-filter | 16.7 | 16.7 | 4.3 | 26 |
| 1 | webgl/Frost | hit | 66.7 | 83.4 | 2.2 | 0 |
| 2 | webgl/Frost | hit | 66.7 | 83.4 | 2.3 | 0 |
| 2 | classic/Frost | no-filter | 16.7 | 16.8 | 4.2 | 26 |
| 2 | classic/Knight | forced-slow | 316.7 | 333.4 | 5.2 | 26 |
| 2 | classic/Frost | no-slow | 16.7 | 16.7 | 3.6 | 0 |
| 2 | classic/Frost | hit | 316.6 | 333.3 | 4.7 | 26 |
| 2 | classic/Knight | hit | 16.7 | 16.7 | 4.1 | 0 |
| 2 | classic/Frost | idle | 16.7 | 16.7 | 3.6 | 0 |
| 2 | classic/Knight | idle | 16.7 | 16.7 | 3.7 | 0 |
For no-filter case observation counts reflect the incoming filter at wrapper entry; the underlying hero draw is performed with filter none, then original state restored. WebGL comparison used engine.economy() with runtime quality Performance; do not treat it as matched pixel ratio versus Canvas2D, only as a contrast.
## Advancing simulation
Prototype replaces only incoming hue-rotate in the scoped procedural hero call and draws a simple cyan ellipse on the slowed foe, restoring context afterwards. Not production code. Source files unchanged.
| Repeat | Variant | Slowed frames sampled | p95 frame interval (ms) | Hit time (sim s) | Enemy HP | Cue draws | Sim/wall |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Original | 3 | 516.7 | 0.16 | 480 | 0 | 0.983 |
| 1 | Prototype | 83 | 16.8 | 0.16 | 480 | 84 | 0.997 |
| 2 | Prototype | 83 | 16.7 | 0.16 | 480 | 84 | 0.997 |
| 2 | Original | 3 | 516.7 | 0.16 | 480 | 0 | 0.983 |
Original p95 516.7 ms in both repetitions; prototype 16.8/16.7 ms; approximately 96.8% reduction. Original only 3 slow frames, prototype 83; p95 before is a max of a tiny sample; longer repeated profiles needed before performance acceptance. Both identical hit t=.16s, HP 480, slow expired, no runtime faults or page errors. Prototype cue generated 84 times per trial; screenshot artifacts present (not independently visually reviewed in this investigation).
## Next bounded production change
When shared source reservation is free, replace per-polygon Canvas filters only for procedural creatures with inexpensive readable status cue (e.g., cyan elliptical outline), retaining sprite-image hue filter where it is cheap. Preserve hit brightness precedence, reduced-motion cue, cast warnings, entity anchor and gameplay state. Test slowed and hit creatures of all procedural types, elite/boss, multiple enemies, both classes/renderers, saved/load, screenshots at portrait and landscape, actual taps/keyboard. Require whole advancing frame intervals and simulation parity; independent review and exact-head gate before release. No intervention on production while B1 integration is underway. P2 physical device/human assessment remains open.
