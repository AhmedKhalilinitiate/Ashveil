# Independent C1 supplement — PR31 and PR32

Reviewed exact 925f65dd1b35561c209de9406ffc94deaeaed632 against c784a47139047925122d6cf9cff67b6b51caf17a and isolated PR32 36eee6c7d6b634b5f5510ccd5bf69758d7d270d8. Main subsequently advanced to 4b5ea7647ec6a697bc81f570b68333ff8b0f028d by the coordinator. No production edit or merge by C1. GitHub issue 18 records the coordinator's Pages and three-mode public smoke. Candidate generated blobs 16114e6c646ba85158ed33905de7953065784730 and 3f0c47f27bce1bc7695d6dbe993ceef31d89b528 match those reported publicly.

## PR31 pass/block matrix

| Gate | Disposition | Evidence |
|---|---|---|
| Frozen head and base; build | PASS | Exact Git worktrees. Build/mobile generation produced no diff (previous executor). 21/21 exact-head GitHub PR workflows successful. |
| Actual keyboard and tap; seven styles | PASS | Independently reran directional_recoil_test.py with baseline pages; 14 paired contact states identical, including both heroes, both renderers. Matched.py independently sends real browser key/tap across six class/mode contexts with matching HP and strike simulation time. |
| Locomotion | PASS bounded | p1_motion_test.py independently reproduced identical 12 input steps and a WebGL Knight boot forward sample range 8.109127 -> 0.014537 world units. Controlled straight stance only. |
| Attack readability / reduced motion | PASS bounded | Generated screenshots examined on desktop and portrait modes. Orange ring, directional chevrons and written dodge instruction stay visible. Both renderers preserve cast geometry and suppress enemy recoil with reduced motion. Partial wolf occlusion near pillar is shared with baseline. Human comprehension and other attack patterns remain open. |
| Fixed quality geometry | PASS | Four paired WebGL contexts match full renderer metrics, pixel ratio .86; table below. |
| Software frame pacing | PASS for no demonstrated consistent candidate regression; P2 BLOCK | Short samples vary; Frostweaver Classic extremely slow on both baseline and candidate, including direct Classic entry. Investigate before claiming performance acceptance. |
| First hunt / save recovery | PASS | Independent phase7_first_hunt_test.py and save_test.py exited 0 in prior executor. First-hunt paths, reward pickup, reload and return; migration, quota, stale writer, corrupt import and recovery. |
| Physical devices / human judgment | BLOCK P2 | No physical desktop/phone or five uncoached-player evidence. No commercial parity claim. |

Independent reruns before the workspace restarted passed build determinism, motion, contact, first hunt and save. The raw temporary console logs from those runs were not retained across restart; the original pinned PR includes motion/contact/save evidence and the coordinator has independent CI logs. Here the matched harness and raw new measurements are retained. Reproduction:
- In candidate root: CHROME_PATH=/tmp/chromium python p1_motion_test.py /path/to/base/index.html index.html
- CHROME_PATH=/tmp/chromium python directional_recoil_test.py /path/to/base/index.html /path/to/base/knight.html
- CHROME_PATH=/tmp/chromium python phase7_first_hunt_test.py
- CHROME_PATH=/tmp/chromium python save_test.py
- From the parent of both checkouts: CHROME_PATH=/tmp/chromium python /path/to/matched.py /path/to/base /path/to/candidate
- Set P1_SWITCH_CLASSIC=1 with mode argument classic for the earlier renderer-switch variant.

The new matched harness uses Chromium 143.0.7499.0, SwiftShader, fresh pages and reduced motion, 960x600 desktop and 390x844 touch, DPR1. A scripted staged three-enemy encounter receives a real key or tap and then advances in 20 ms steps; observed delay after the first step to HP change was 120ms Knight, 160ms Frost, identical before/after. These are simulation intervals, not physical input-to-photon latency. Cast is injected as a fixed warning for frame/readability comparison. Draw-only RAF intervals are 12 samples (p95 is the sample max), not full gameplay FPS. CPU submission is not GPU time. Other suite execution and shared runner load confound wall-time measurements.

| Mode/class | WebGL triangles before = after | Calls | p95 ms old -> new (direct) |
|---|---:|---:|---:|
| Desktop Knight | 46796 | 81 | 83.3 -> 116.7 |
| Desktop Frost | 45462 | 81 | 250.0 -> 183.3 |
| Touch Knight | 51338 | 84 | 150.1 -> 83.4 |
| Touch Frost | 50004 | 84 | 100.0 -> 133.4 |
| Classic Knight | n/a | n/a | 33.4 -> 33.4 |
| Classic Frost | n/a | n/a | 783.3 -> 699.9 |

Earlier two repeat runs switching from WebGL to Classic yielded Frostweaver Classic p95 733.3 -> 699.9 ms and 666.7 -> 633.4 ms. The direct Classic result reproduces the issue without starting WebGL. Candidate is not consistently worse; Classic Frost is a significant pre-existing software-renderer performance signal. CPU submission median ~8.2 ms both in direct mode, so inspect composition/raster cost and contrast with simple idle and spell effect scenes on hardware. Do not interpret as physical FPS or clear the P2 device gate. See matched-direct.jsonl and paired captures. For bounded A1 release coordinator independently confirmed alternate repeated CI; no reopening on noisy sample alone.

## PR32 isolated acceptance

| Gate | Disposition | Evidence |
|---|---|---|
| Scope | PASS isolated | 12 files only under p1-journey. Production pages unchanged. Existing 21/21 workflow checks run unchanged game; do not imply fixture coverage. |
| Reward provenance | PASS | Node six order permutations, right/wrong clues, site boundaries, no early binding or repeated grant. |
| Class, renderer, persistence | PASS isolated | 5 browser cases including both heroes in both modes and direct knight.html. Full pack, God item, Moonwell, protected drops, expiry, quota/stale writes, invalid import and reload/export/import. |
| Aftertone eligibility | PASS isolated | Extra independent reward-negative.py 4 cases: unbound, arriving/dead/far/blocked/out-of-domain attacker cannot mark; existing ready mark is not refreshed at 3.9s, expires after 4s. Test deliberately constructs state; browser_test.py exercises actual dodgeTest, mark and release. |
| Meaningful progression | PASS contract | Controller reached sanctuary 72.0s Knight (29 kills, 2 king clears), 70.1s Frost (21 kills, 1 king clear). Optimized instant decisions and simulated time. |
| Reward balance | OPEN | A ready mark introduces spell chain/line on perfect evade without extra mana cost. Lane B reports 64->99 Knight and 46->71 Frost damage in one controlled fixture. Need paired no-reward/Aftertone trials across seven styles, counter vs spell usage, boss and Nightfall; compare survival, time to kill and mana. Preserve existing counter payoff and avoid free refresh. |
| Integration / release | BLOCK standalone | No production hooks yet. Rebase against 4b5ea76, reserve shared sources and install direct hooks with codec preservation; do not ship fixture. Repeat browser tests without injection, migration and protected loot; 21 exact-head checks plus focused tests, C review and public smoke. |
| Journey comprehension | BLOCK P2 | 10–15 min uncoached journey, Abbey interaction, clues and safe return require five first-time players. No idle timers to force duration. |

The fixture tests in this directory were independently rerun after workspace restart on original #32, not newer main. Use the pinned checkout for the commands:
- node p1-journey/rules.test.cjs
- CHROME_PATH=/tmp/chromium python p1-journey/browser_test.py
- CHROME_PATH=/tmp/chromium python p1-journey/route.py
- CHROME_PATH=/tmp/chromium python /path/to/reward-negative.py /path/to/PR32

## Handoff

A1 already released by coordinator. Continue review only and track Frostweaver rendering investigation in P2. B1 standalone contract passed, but integrated behavior, route pacing and Aftertone balance are not cleared. No production triggers, required checks, protections or shared game sources modified.
