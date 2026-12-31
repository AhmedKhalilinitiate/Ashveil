# CI consolidation research checkpoint

Scope: production 84be7ad / exact PR22 head 90f9139. No changes to any active workflow, branch rule, release requirement, game or user save. PR23 adds another specialist economy workflow; update the manifest after release.

The 19 pull-request workflows contain 251 steps, 182 shell-run steps and 61 unique exact run-body/environment/shell/working-directory contexts (121 repeated run bodies). This is not an automatic proof every repetition is eliminable: setup dependencies, browser executables, baseline arguments, runner settings, artifact requirements and job isolation matter. Existing workflows repeat npm install19×, ImageMagick install16×, exact full deterministic build14×, timing/archive/spellcraft unit trio14×, and shared broad browser regression loop13×. Historical profile and screenshot tests remain distinct where arguments/baselines differ.

`ci-coverage-manifest.json` records each public workflow name/path, triggers, permissions, job runner/timeout/env, ordered steps, exact source commands/uses/with/conditions and step digest plus historical Git show refs. It is an audit baseline, not a replacement workflow.

## Proposed safe migration

1. Keep all existing triggers and required checks. Introduce one **shadow** workflow on an isolated branch with a reproducible shared build job (esbuild/Three versions, both generated pages, deterministic git diff) and content-addressed artifact tied to exact source SHA.
2. Separate unit tests, core browser regressions, visual/profile suites, save/migration and new feature suites into dependency-aware jobs. Reuse build output and identical dependency setup only when exact environment and baseline semantics match. Preserve all unique historical benchmark refs and named screenshot artifacts.
3. Compare the shadow job's actual executed invocation/argument/baseline coverage, expected pass/fail outcomes, artifact hashes and timing against the complete legacy suite on the same commit. Run on at least two representative changes, including a deliberately failing safe fixture in isolation, so a false green is detected.
4. Inspect branch-protection required check names with the owner's authorized access before changing triggers; do not silently disable workflows or remove a required status. If preservation of names requires a different implementation, choose it before switching.
5. Only after exact equivalence and owner coordination, remove duplicate trigger paths in a separately reviewed PR. Keep unique regression checks and baseline data. Measure total runtime, runner minutes, time to first failure and time to all gates; goal is faster evidence, not fewer tests.

Current release remains fully gated by legacy CI. No consolidated shadow workflow or trigger changes have been executed.
