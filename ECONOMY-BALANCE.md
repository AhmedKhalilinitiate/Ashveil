# Ordinary surface reward pacing

A cautious change for the opening-world farming feedback loop: ordinary Sunfall Vale monsters far below a hero's progression award less XP and gold **after the first five levels**. No level threshold, character level, existing XP, gold, inventory, item value, boss reward, dungeon reward, story/quest reward, trial reward, save version or past progress changes.

The reduction starts when the character is above both level 5 and enemy level + 2. The gap is used to taper future XP and gold, bounded at 24% and 50% of the previously calculated payout respectively. The original elite, chain, rested and Nightfall calculations occur first. On-level foes, first five levels and protected reward domains remain unchanged. This preserves the power fantasy of returning to an earlier area but encourages progressing into substantive challenges. The rule is deliberately not an across-the-board enemy damage or HP change.

## Evidence

Fixed 60-second synthetic route, seven weapon styles, four level bands, two difficulty modes, two initial seeds: 112 trials per baseline/candidate. Candidate 1 was rejected after reduced early Nightfall survival. Gentler candidate 2 retained the first five levels. Three independent held-out seeds added 168 cases per baseline/candidate. In holdout, both had identical paired survival (165/168; same three early Nightfall Glacial Lance failures). Ordinary Hunt median level gains for starting levels 1/5/10/25 changed +10/+9/+7/+4 → +8/+5/+2/+1; Nightfall +11/+10/+9/+5 → +8/+6/+3/+1. Combined initial + holdout survival 275/280 in each build, but two individual original-seed outcomes swapped (one improved, one worsened). This is evidence of reduced synthetic runaway reward pacing, **not** human fun or a claim that every weapon is equally viable. Lane A has the separate Glacial Lance combat task; do not silently rebalance it here.

- [Original baseline proof](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52904175103)
- [Rejected stronger candidate](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52904502868)
- [Gentler candidate initial proof](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52904770982)
- [Independent held-out comparison](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52905118774)
- [Lane A lance assignment](https://github.com/AhmedKhalilinitiate/Ashveil/issues/18#issuecomment-8244818529)

Design inspiration is the principle of meaningful level/area progression described in [Last Epoch's developer blog](https://forum.lastepoch.com/t/end-game-system-update-monolith-of-fate/21650/1) and [official experience rules](https://support.lastepoch.com/hc/en-us/articles/46361669693595-Player-Experience), not their formulas or assets.

Run `node economy-rules-test.mjs`, regenerate both pages (`node build.mjs && node mobile.mjs`), and execute `python economy_reward_contract.py /path/to/prior-index.html` with Playwright. Real-step stress fixtures use `ECONOMY_SEEDS=13,71,101,211,307 python economy_pacing_audit.py`. They intentionally simulate scripted targeting/evades, not player input rates. Actual human/device pacing and challenge calibration remain open.
