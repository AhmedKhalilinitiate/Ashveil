# Ashveil CI shadow — second representative (inventory grid)

Source PR24 exact head `fb527848b52601ce7145883b4d7841c2747fb190`; PR base `614b17ea01aed654d1fb0361be7bb2a92cc6bb7e`. [Strict shadow run 52928824694](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52928824694), [shadow commit](https://github.com/AhmedKhalilinitiate/Ashveil/commit/5ca5831ad615345227b651ea0c7eac1f64d2f2fc), [download coverage report](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52928824694/artifacts/18314943523). All 21 original PR workflows and one original push workflow succeeded (the duplicate push run is excluded from fair comparison). Shadow all 13 jobs succeeded with zero equivalence errors. Actual report: 62 unique exact bodies covering 133 original invocations; 513 verified artifact blobs; 14 artifact sets matching all 1,830 legacy file mappings. Checks certify committed page bytes and shadow blob hashes, not equality of independent nondeterministic legacy screenshot content.

| Metric | Legacy | Shadow | Change |
|---|---:|---:|---:|
| Jobs | 21 | 13 | -38.1% |
| Runner minutes (sum of job durations) | 81.20 | 49.73 | -38.75% |
| Critical execution span (earliest job start to latest end) | 9.50 min | 9.90 min | +4.21% slower |
| Uploaded ZIP bytes | 945,368,270 | 251,843,254 | -73.36% |

First independent representative [PR23 shadow](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52910878107) reduced runner minutes 32.5%, span 23.9%, and ZIP bytes 73.6%. Both representatives preserve coverage under the strict shadow protocol. However, this second representative's p4_2 job took 9m04s, causing a 24-second slower execution span; a speedup cannot be asserted universally. Avoid automatic switch. Next: profile the p4_2 actual tasks and rebalance by measured cost, only splitting validated independent units; then verify on another real baseline. Manual-pilot proposal must keep all current required gates/triggers, avoid changing branch protection, expose rollback, and remain opt-in until owner validates legacy classic branch protection (403 before). No gameplay edits or production merge; Lane A current state remains unconfirmed.

## Auditable metrics
```json
{
  "summary": {
    "b": {
      "jobCount": 21,
      "runnerMin": 81.2,
      "spanMin": 9.5
    },
    "s": {
      "jobCount": 13,
      "runnerMin": 49.73333333333333,
      "spanMin": 9.9
    },
    "artifactBytesBefore": 945368270,
    "artifactBytesAfter": 251843254,
    "runnerReduction": "38.75",
    "spanReduction": "-4.21",
    "artifactReduction": "73.36"
  },
  "report": {
    "sourceCommit": "fb527848b52601ce7145883b4d7841c2747fb190",
    "baselinePrHead": "fb527848b52601ce7145883b4d7841c2747fb190",
    "expectedUniqueCommands": 62,
    "executedUniqueCommands": 62,
    "originalCommandInvocations": 133,
    "verifiedArtifactBlobs": 513,
    "commandSeconds": 2458.677,
    "errors": []
  },
  "legacyArtifactSets": [
    {
      "workflow": "Phase 11 ordinary surface reward pacing",
      "name": "economy-release-proof",
      "baselineCount": 6,
      "shadowCount": 6
    },
    {
      "workflow": "Phase 12 visual equipment and inventory grid",
      "name": "inventory-grid-proof",
      "baselineCount": 18,
      "shadowCount": 18
    },
    {
      "workflow": "Phase 7 authored Sunfall verification",
      "name": "sunfall-art-and-regression-screenshots",
      "baselineCount": 132,
      "shadowCount": 132
    },
    {
      "workflow": "Phase 7 Briar anatomy verification",
      "name": "briar-art-and-regression-screenshots",
      "baselineCount": 168,
      "shadowCount": 168
    },
    {
      "workflow": "Phase 7 endgame and boss verification",
      "name": "boss-and-monster-state-screenshots",
      "baselineCount": 80,
      "shadowCount": 80
    },
    {
      "workflow": "Phase 7 first hunt verification",
      "name": "first-hunt-and-regression-screenshots",
      "baselineCount": 120,
      "shadowCount": 120
    },
    {
      "workflow": "Phase 7 monster art verification",
      "name": "monster-state-screenshots",
      "baselineCount": 56,
      "shadowCount": 56
    },
    {
      "workflow": "Phase 7 original hero form verification",
      "name": "hero-form-and-regression-screenshots",
      "baselineCount": 340,
      "shadowCount": 340
    },
    {
      "workflow": "Phase 7 premium menu verification",
      "name": "menu-and-monster-state-screenshots",
      "baselineCount": 108,
      "shadowCount": 108
    },
    {
      "workflow": "Phase 7 static render verification",
      "name": "boss-and-monster-state-screenshots",
      "baselineCount": 80,
      "shadowCount": 80
    },
    {
      "workflow": "Phase 7 weapon contact verification",
      "name": "weapon-contact-and-regression-screenshots",
      "baselineCount": 280,
      "shadowCount": 280
    },
    {
      "workflow": "Phase 8 Godfall Vault verification",
      "name": "godfall-and-regression-screenshots",
      "baselineCount": 395,
      "shadowCount": 395
    },
    {
      "workflow": "Phase 9 Moonwell ordered quest proof",
      "name": "moonwell-proof",
      "baselineCount": 45,
      "shadowCount": 45
    },
    {
      "workflow": "Local opt-in device diagnostics verification",
      "name": "diagnostics-build",
      "baselineCount": 2,
      "shadowCount": 2
    }
  ],
  "shadowJobs": [
    {
      "id": 163866374707,
      "name": "build",
      "start": "2026-12-31T08:08:57Z",
      "end": "2026-12-31T08:09:27Z",
      "conclusion": "success"
    },
    {
      "id": 163866649826,
      "name": "shadow p4_1",
      "start": "2026-12-31T08:09:41Z",
      "end": "2026-12-31T08:15:16Z",
      "conclusion": "success"
    },
    {
      "id": 163866649832,
      "name": "shadow p0",
      "start": "2026-12-31T08:09:33Z",
      "end": "2026-12-31T08:14:27Z",
      "conclusion": "success"
    },
    {
      "id": 163866649840,
      "name": "shadow p5",
      "start": "2026-12-31T08:09:49Z",
      "end": "2026-12-31T08:14:43Z",
      "conclusion": "success"
    },
    {
      "id": 163866649842,
      "name": "shadow p4_3",
      "start": "2026-12-31T08:09:34Z",
      "end": "2026-12-31T08:16:58Z",
      "conclusion": "success"
    },
    {
      "id": 163866649847,
      "name": "shadow p1",
      "start": "2026-12-31T08:09:34Z",
      "end": "2026-12-31T08:10:55Z",
      "conclusion": "success"
    },
    {
      "id": 163866649848,
      "name": "shadow p2",
      "start": "2026-12-31T08:09:32Z",
      "end": "2026-12-31T08:10:28Z",
      "conclusion": "success"
    },
    {
      "id": 163866649856,
      "name": "shadow p6",
      "start": "2026-12-31T08:09:33Z",
      "end": "2026-12-31T08:10:42Z",
      "conclusion": "success"
    },
    {
      "id": 163866649857,
      "name": "shadow p4_2",
      "start": "2026-12-31T08:09:29Z",
      "end": "2026-12-31T08:18:33Z",
      "conclusion": "success"
    },
    {
      "id": 163866649885,
      "name": "shadow p3",
      "start": "2026-12-31T08:09:34Z",
      "end": "2026-12-31T08:12:59Z",
      "conclusion": "success"
    },
    {
      "id": 163866649905,
      "name": "shadow p4_5",
      "start": "2026-12-31T08:09:29Z",
      "end": "2026-12-31T08:14:55Z",
      "conclusion": "success"
    },
    {
      "id": 163866649913,
      "name": "shadow p4_4",
      "start": "2026-12-31T08:09:30Z",
      "end": "2026-12-31T08:14:24Z",
      "conclusion": "success"
    },
    {
      "id": 163870697370,
      "name": "coverage",
      "start": "2026-12-31T08:18:39Z",
      "end": "2026-12-31T08:18:51Z",
      "conclusion": "success"
    }
  ],
  "shadowArtifacts": [
    {
      "id": 18315580804,
      "name": "shadow-proof-p4_5",
      "size": 60097431,
      "digest": "sha256:b8d97221c5d24569232f80441fa4357067927bd928e9a8361dae79f76e2659dd"
    },
    {
      "id": 18315546084,
      "name": "shadow-proof-p4_4",
      "size": 82047729,
      "digest": "sha256:cace4bbdf197779fc4864161c1a7250eb5d54df843c2a4be501fd6ec64c735ee"
    },
    {
      "id": 18315296841,
      "name": "shadow-proof-p0",
      "size": 18330726,
      "digest": "sha256:3cbc4648b05f48aec957dd5975cb6a950caa44fa2c34959040007a13cc9c89b8"
    },
    {
      "id": 18315133643,
      "name": "shadow-proof-p4_2",
      "size": 7312902,
      "digest": "sha256:e96e492de05c74266025c5474937d3d9424d4abd05223202e15ef70a49190062"
    },
    {
      "id": 18314943523,
      "name": "shadow-equivalence-report",
      "size": 4150,
      "digest": "sha256:5924eb04cac5428124530e20a78ece9b54079bb1417f12a57ef3a27771ea5a7e"
    },
    {
      "id": 18314707065,
      "name": "shadow-proof-build",
      "size": 2900440,
      "digest": "sha256:5987eeb2ebc4c59f50c21b66e5851b5434306bbedfe7d9d167fb3297903ccde0"
    },
    {
      "id": 18314691769,
      "name": "shadow-proof-p6",
      "size": 360,
      "digest": "sha256:bc5e74513bc29544451d3aad95b55beae2523d45bc469cf89e5c93211637373f"
    },
    {
      "id": 18314667282,
      "name": "shadow-proof-p4_1",
      "size": 51673759,
      "digest": "sha256:227a790639330454cbe9f4ac44273cccc7e34e02537381f83cf2582bed20e208"
    },
    {
      "id": 18314433867,
      "name": "shadow-proof-p4_3",
      "size": 26565397,
      "digest": "sha256:d0873f48a76d261e897062ae7d3e249a2503615a07f1ee095fa777ed6733f15e"
    },
    {
      "id": 18314412841,
      "name": "shadow-proof-p2",
      "size": 342,
      "digest": "sha256:ac8b71d4bae37a47a2ed6e69b4bd964bbf9671affade5d47cdd43b775bebe10b"
    },
    {
      "id": 18314298547,
      "name": "shadow-proof-p5",
      "size": 456,
      "digest": "sha256:e1a721b1626cde46f46930716f3533fae4d005a5421c8d1e4c556def3499c79a"
    },
    {
      "id": 18313894630,
      "name": "shadow-proof-p3",
      "size": 384,
      "digest": "sha256:0cc3f6132d5d762b32860a5141df7d693a44baf8961545fbde431de5b93c5062"
    },
    {
      "id": 18313819366,
      "name": "shadow-build",
      "size": 2908785,
      "digest": "sha256:6fb4006e968586f5fa0132acbcc077f2ff34bf1b907350ee4595b31ee0fa879d"
    },
    {
      "id": 18313499588,
      "name": "shadow-proof-p1",
      "size": 393,
      "digest": "sha256:df19c270d805bbd8b1c353a41983e463b21b88d05db4f375a4ff082f05f13f2a"
    }
  ]
}
```

Complete strict baseline is committed on the [exact shadow branch commit](https://github.com/AhmedKhalilinitiate/Ashveil/tree/5ca5831ad615345227b651ea0c7eac1f64d2f2fc/research), with source SHA and actual legacy artifact IDs and counts.
