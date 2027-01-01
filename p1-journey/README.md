# The Bell That Rang Inward

Lane B1 draft for [#18](https://github.com/AhmedKhalilinitiate/Ashveil/issues/18). Tested against Combat Contact c784a47139047925122d6cf9cff67b6b51caf17a. The original fixture is retained only for history. This integration directly embeds bell.js and journal.js, not fixture.js, in both generated pages.

## Follow the keeper

A wolf carries a piece of bell rope. The story follows an erased name through the marks the people of Sunfall left on ordinary objects. A player can hide the guide, take another quest, die or leave the Vale. Accepted progress stays with that hero. An older hero can start by hunting the original wolf again.

1. Hunt the Briar Wolf on the brass road west of the Sunfall compass. Pick up the first label. Follow the diamond home. Open **Hero → Journey → Bell** and take Veyra’s oath.
2. Defeat the western elite wolf. Carry its collar into Witchwood and inspect the roots using **Bell**. The engraved direction answers the first question.
3. Take the guard’s orders from the eastern elite. Follow the wax print to Cinder Ridge. Compare the guard’s wording with the child’s extra tally. The journal offers a hint after a wrong answer, without consuming currency or a trace.
4. Take both impressions to the Barrows. Identify the object that can give the grave a voice. Listen at the existing Frost Abbey crypt door. Entering the dungeon is optional.
5. The Crownless appears at eight Vale kills. If the king intercepts the journey after the oath, that victory counts. A crypt boss or a trial never substitutes. The original boss reward and hunt reset remain in force.
6. Bring the name back to Sunfall. **Bind Aftertone** commits one permanent entitlement even at 24/24. A perfect evade now marks its living, nearby, unobstructed attacker in the Vale. Cast Sunder or Shatter during the normal mark window, or use the existing counter. No new damage, mana, cooldown, inventory or currency grant. Existing ready marks are not refreshed.

## Run locally

Use Node, Python 3, Playwright and Chromium. Run from the repository root. Set CHROME_PATH if using a separate Chromium executable.

```sh
node p1-journey/rules.test.cjs
python p1-journey/browser_test.py
python p1-journey/route.py
python p1-journey/compare.py
python p1-journey/play.py
```

The interactive last command needs a display. Add --classic for Classic. The temporary browser uses a private origin, normal input, real frame loop and regular game randomness. Closing it discards the test slot. Use test copies only. The current production decoder drops unknown fields. Never move a preview save back into production.

The test harness reads integrated generated pages directly. For paired comparisons set ASHVEIL_BASELINE to a separate checkout of reviewed main; both origins are disposable. The comparison script refreshes the three evidence images here. Baseline and candidate have identical 390 × 844 touch inputs and fixed 20 ms steps.

| Baseline after pickup and return | Candidate at the same instant | Candidate oath |
|---|---|---|
| ![Prior sanctuary](before.jpg) | ![Rope objective](after.jpg) | ![Oath and first clue](oath.jpg) |

## Isolated contract baseline results and limits

- Rules passed all six elite and king permutations, invalid state and wrong-domain rejection, site boundaries, replay and early binding attempts.
- WebGL and Classic passed on both classes in index.html. The direct knight.html is Classic by design and also passed. These are software-browser fixtures. The deterministic browser tests use forced positions and lethal hits to isolate events, actual journal taps/clicks, and actual JSON download, reload and file input. Quota failure and a stale writer cannot grant the effect. A malformed import leaves the current hero intact. Checked a full pack, owned God weapon, completed Moonwell, relics, boss drops, paused ordinary timer and expiry past 30 active seconds. Elite, boss, Legendary, Unique and untimed legacy drops survived.
- Touch replay used a fresh direct Knight, tapped the wolf, the floor label and the compass, then opened the oath. Both copies finished at 150 HP, 25 XP and 9 gold, with identical serialized hero fields except bell. Original slot imported unchanged in the candidate.
- Fresh Classic controller simulation used normal movement targets, spell, flask, combat, boss AI and healing. No position edits or forced damage. Knight reached sanctuary at 72.0 active seconds with 29 kills and two king victories. Frostweaver arrived at 70.1 seconds with 21 kills and one king victory. Both bound once and recovered to full life. This is an optimized path with instant answers and no reading time. Human 10–15 minute pacing remains unverified. Measure first objective, correct clue without hint, boss cue, reward comprehension and return with C1 before changing pacing. Do not gate progress with idle timers.
- Unverified gates include physical devices, five uncoached players, integration against A1, exact integrated workflows and Pages. No production release requested.

## Historical handoff after A1

1. C verifies A1 merge, Pages and live smoke. Refresh main, register ownership for shared sources and outputs on #18, then recheck IDs against the new map. For deliberate pre-integration rehearsal only, REVIEW_NEW_BASE=1 prints the new blob IDs without enforcing the old pins. Refresh pins after review.
2. Include bell.js and journal.js before slot loading. Move the fixture adapters into direct hooks. Validate optional bell with SunfallBell.read in decode and keep it in the v2 whitelist. Do not default missing fields or infer credit from lifetime kills. Call credit after base reward and before the kill save, perfect only in the accepted dodge branch, beat around first-hunt guidance, and card in Journey. Preserve the other quest priorities. Do not ship fixture.js.
3. Rebuild both pages once. Switch tests to the integrated pages without fixture injection, repeat the focused and full suites on that head, then request C review. A reversal after adoption must retain the codec field so previously earned progress survives.
4. P2 can test discovery of the existing crypt and Aftertone mastery. P3 can extend the stable sunfall.aftertone ID into alternative specializations and paired weapon tests. Keep Godfall’s ownership validator authoritative. No new equipment slots, dungeon gates, God drops or map bounds in this patch.
