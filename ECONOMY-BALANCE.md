# Ordinary surface reward pacing

A cautious correction to opening-world farming feedback: ordinary Sunfall Vale foes far below the hero's progression award less XP and gold **after level 5 in Hunt and level 9 in Nightfall**. No existing character level, XP, gold, inventory, item value, XP threshold, boss/dungeon/quest/trial payout, save version or past progress is changed.

The gap is character level above both the grace level and enemy level + 2. Future ordinary surface XP/gold taper to a floor of 24%/50% of the previous payout. Existing elite, chain, rested and Nightfall multipliers are calculated first. On-level foes and protected domains remain unchanged. Higher-risk Nightfall gets a longer onboarding grace because slower level-up healing can otherwise worsen survival. This balances farming incentives without altering combat stats or enemy HP.

## Corrected controlled evidence

The initial exploratory audit assigned Math.random *after* the game captured its alias; its seed labels did not fully control all rolls. We identified and corrected that flaw before release. Those results are stochastic exploratory observations, **not** paired deterministic evidence. The corrected fixture initializes the random closure before game load, resets it per case, and proves exact duplicate outcomes. Candidate 2's corrected proof had equal aggregate survival but one newly failed early Nightfall case and one improved case. Candidate 3 retains the first nine Nightfall levels unchanged.

Final candidate [controlled verification run 52907471804](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52907471804): 112 exact duplicate-seed outcomes per build, then 280 matched cases per build (seven styles, four level bands, two modes, five seeds). All 280 paired survival outcomes identical, 276/280 alive each; the same three level-1 Nightfall Glacial Lance and one Frost staff failures occurred at identical simulated times. These are actual game-step synthetic runs, not human play rates.

| Start level | Hunt median gained levels, old→new | Nightfall old→new |
|---|---:|---:|
| 1 | 10→8 | 11→10 |
| 5 | 9→5 | 11→8 |
| 10 | 7→3 | 9→5 |
| 25 | 4→1 | 5→1 |

At level 25, median XP fell 2640→765 Hunt / 3295→944 Nightfall, median gold 469→281 / 606→354, while median kills stayed 40 / 35. Both classes completed the ambient Moonwell route after the change, reached level 8 from 6 instead of 10, and collected the unchanged 85 gold quest reward. Dedicated actual reward contracts (144 cases) preserve first-level/on-level/boss/dungeon/legacy payouts and exact prior encoded heroes for both classes; quest/Godfall/saves pass separate gates. A paired CI assertion checks no new survival failures, median kill throughput and high-level farming bounds.

Exploratory evidence: [baseline](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52904175103), [initial candidate](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52904502868), [gentler exploratory](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52904770982), [additional stochastic sample](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52905118774). [Corrected candidate 2](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52906913405). [Measurement correction](https://github.com/AhmedKhalilinitiate/Ashveil/issues/18#issuecomment-8245024615). [Lane A lance investigation](https://github.com/AhmedKhalilinitiate/Ashveil/issues/18#issuecomment-8244818529). No human quality or physical performance claim.

Design principle: meaningful level/area progression as discussed in [Last Epoch's developer blog](https://forum.lastepoch.com/t/end-game-system-update-monolith-of-fate/21650/1) and [official experience rules](https://support.lastepoch.com/hc/en-us/articles/46361669693595-Player-Experience); Ashveil uses original formulas, not copied game assets or mechanics.

Run `node economy-rules-test.mjs`, regenerate (`node build.mjs && node mobile.mjs`), and `python economy_reward_contract.py /path/to/prior-index.html`. Set `ECONOMY_PAGE`, `ECONOMY_SEEDS=13,71,101,211,307`, `ECONOMY_LABEL`, and `ECONOMY_OUT` for controlled runs; repeat gate uses `ECONOMY_SEEDS=13,13 ECONOMY_ASSERT_REPEAT=1`. Compare saved results with `python economy_compare.py economy-baseline.json economy-candidate.json`. Real players still need to validate progression feel and Nightfall weapon balance.
