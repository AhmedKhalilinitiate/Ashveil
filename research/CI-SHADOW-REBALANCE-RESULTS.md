# CI shadow third representative: measured shard rebalance
Controlled rerun against the exact PR24 source `fb527848b52601ce7145883b4d7841c2747fb190`, base `614b17ea01aed654d1fb0361be7bb2a92cc6bb7e`. Prior representative: [52928824694](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52928824694). New [53069053070](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/53069053070) at `8719b47aee98fdb79d2d142ab20395bc4df91557`, [coverage artifact](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/53069053070/artifacts/18373132139). The exact validated source was intentionally kept to isolate scheduling rather than introducing Crosscurrent changes. No production workflows or game source touched.

The original p4_2 job ran three 155–170 second bodies and lasted 541.25 seconds by log timestamps. All 24 profile-4 commands were measured from exact SHADOW_RECORD receipts, then rebalanced by longest-processing-time assignment with fixed five shards. The predicted sum for each was 334.57–340.13 seconds. The planner fails closed if exact source/base or measured ID coverage differs.

| Measure | Prior shadow #2 (logs) | Rebalanced #3 (logs) | Change |
|---|---:|---:|---:|
| Sum of job log spans | 49.11 min | 50.79 min | +3.43% |
| Earliest to latest job log | 9.85 min | 8.97 min | −8.94% |
| Longest p4 job log span | 541.25 s | 492.96 s | −8.92% |
| Uploaded ZIP bytes | 251,843,254 | 251,832,302 | negligible |
| Jobs | 13 | 13 | unchanged |

First/last timestamps in decoded job logs were used for both controlled runs, not billed duration, queue time or exact job API boundaries. Original legacy PR24 benchmark used job API timestamps (81.20 runner-min, 9.50-min critical span); do not treat a cross-method difference as exact. Scheduling reduced critical span in this controlled trial at the expense of slightly more aggregate time. Runtime remains variable: p4_4 measured 443.33 command seconds against ~339 predicted. Retain all original gates and test a newer source before an opt-in pilot; do not claim universal speed improvement.

Coverage logs report **62/62 unique commands mapped to existing 133 invocations, 14/14 exact artifact sets (1,830 file mappings), zero errors**. All 13 jobs succeeded. Same comparator and negative tests, generated-page bytes checks, SHA-256 receipt verification and exact artifact counts were preserved. This is not an assertion of byte equality for independently generated nondeterministic screenshots. No change to gameplay, main, existing triggers or branch protection. Classic protection remains unverified so automatic production migration is still blocked.

Reproduce by checking out exact research run commit, reading `research/ci-shadow-actual-timings.json`, and running the branch-specific workflow. For changed source the measured weights must be rebuilt under a new profile.

## Auditable timing receipts
```json
{
  "oldLogSpans": [
    {
      "name": "build",
      "start": "2026-12-31T08:08:57.9628186Z",
      "end": "2026-12-31T08:09:25.7810357Z",
      "seconds": 27.819
    },
    {
      "name": "shadow p4_1",
      "start": "2026-12-31T08:09:42.2925732Z",
      "end": "2026-12-31T08:15:13.1311836Z",
      "seconds": 330.839
    },
    {
      "name": "shadow p0",
      "start": "2026-12-31T08:09:33.9105948Z",
      "end": "2026-12-31T08:14:24.6700718Z",
      "seconds": 290.76
    },
    {
      "name": "shadow p5",
      "start": "2026-12-31T08:09:50.0159482Z",
      "end": "2026-12-31T08:14:40.6471393Z",
      "seconds": 290.632
    },
    {
      "name": "shadow p4_3",
      "start": "2026-12-31T08:09:35.6710957Z",
      "end": "2026-12-31T08:16:55.8200823Z",
      "seconds": 440.149
    },
    {
      "name": "shadow p1",
      "start": "2026-12-31T08:09:34.5676693Z",
      "end": "2026-12-31T08:10:53.6644616Z",
      "seconds": 79.097
    },
    {
      "name": "shadow p2",
      "start": "2026-12-31T08:09:33.4460064Z",
      "end": "2026-12-31T08:10:26.4781586Z",
      "seconds": 53.032
    },
    {
      "name": "shadow p6",
      "start": "2026-12-31T08:09:33.9458979Z",
      "end": "2026-12-31T08:10:41.5284109Z",
      "seconds": 67.583
    },
    {
      "name": "shadow p4_2",
      "start": "2026-12-31T08:09:30.4718430Z",
      "end": "2026-12-31T08:18:31.7217510Z",
      "seconds": 541.25
    },
    {
      "name": "shadow p3",
      "start": "2026-12-31T08:09:35.1209087Z",
      "end": "2026-12-31T08:12:57.7812589Z",
      "seconds": 202.661
    },
    {
      "name": "shadow p4_5",
      "start": "2026-12-31T08:09:30.2457383Z",
      "end": "2026-12-31T08:14:53.7731063Z",
      "seconds": 323.528
    },
    {
      "name": "shadow p4_4",
      "start": "2026-12-31T08:09:30.7562141Z",
      "end": "2026-12-31T08:14:21.1944723Z",
      "seconds": 290.438
    },
    {
      "name": "coverage",
      "start": "2026-12-31T08:18:40.5490864Z",
      "end": "2026-12-31T08:18:49.1123911Z",
      "seconds": 8.563
    }
  ],
  "newLogSpans": [
    {
      "id": 164331994096,
      "name": "build",
      "start": "2027-01-01T01:26:32.2571345Z",
      "end": "2027-01-01T01:27:01.2485268Z",
      "seconds": 28.991,
      "commandSeconds": 5.822000000000001,
      "entries": [
        "SHADOW_RECORD t001 rc 0 seconds 1.556 files 2",
        "SHADOW_RECORD t005 rc 0 seconds 1.187 files 2",
        "SHADOW_RECORD t006 rc 0 seconds 0.065 files 0",
        "SHADOW_RECORD t014 rc 0 seconds 0.314 files 0",
        "SHADOW_RECORD t016 rc 0 seconds 0.099 files 0",
        "SHADOW_RECORD t019 rc 0 seconds 0.136 files 0",
        "SHADOW_RECORD t057 rc 0 seconds 1.249 files 2",
        "SHADOW_RECORD t060 rc 0 seconds 1.216 files 2"
      ]
    },
    {
      "id": 164332209669,
      "name": "shadow p2",
      "start": "2027-01-01T01:27:07.1324743Z",
      "end": "2027-01-01T01:28:25.1198296Z",
      "seconds": 77.987,
      "commandSeconds": 45.326,
      "entries": [
        "SHADOW_RECORD t015 rc 0 seconds 45.326 files 0"
      ]
    },
    {
      "id": 164332209699,
      "name": "shadow p6",
      "start": "2027-01-01T01:27:06.6797791Z",
      "end": "2027-01-01T01:28:08.8941335Z",
      "seconds": 62.215,
      "commandSeconds": 38.992000000000004,
      "entries": [
        "SHADOW_RECORD t061 rc 0 seconds 16.942 files 0",
        "SHADOW_RECORD t062 rc 0 seconds 22.05 files 0"
      ]
    },
    {
      "id": 164332209706,
      "name": "shadow p4_4",
      "start": "2027-01-01T01:27:07.1987216Z",
      "end": "2027-01-01T01:35:20.1572800Z",
      "seconds": 492.959,
      "commandSeconds": 443.33200000000005,
      "entries": [
        "SHADOW_RECORD t024 rc 0 seconds 11.608 files 28",
        "SHADOW_RECORD t025 rc 0 seconds 63.0 files 80",
        "SHADOW_RECORD t029 rc 0 seconds 160.419 files 0",
        "SHADOW_RECORD t040 rc 0 seconds 43.64 files 60",
        "SHADOW_RECORD t046 rc 0 seconds 159.598 files 0",
        "SHADOW_RECORD t050 rc 0 seconds 5.067 files 0"
      ]
    },
    {
      "id": 164332209714,
      "name": "shadow p0",
      "start": "2027-01-01T01:27:06.8000665Z",
      "end": "2027-01-01T01:31:59.7061822Z",
      "seconds": 292.906,
      "commandSeconds": 261.38800000000003,
      "entries": [
        "SHADOW_RECORD t002 rc 0 seconds 3.757 files 0",
        "SHADOW_RECORD t003 rc 0 seconds 143.07 files 4",
        "SHADOW_RECORD t004 rc 0 seconds 8.699 files 0",
        "SHADOW_RECORD t012 rc 0 seconds 14.389 files 16",
        "SHADOW_RECORD t013 rc 0 seconds 11.794 files 0",
        "SHADOW_RECORD t058 rc 0 seconds 67.41 files 43",
        "SHADOW_RECORD t059 rc 0 seconds 12.269 files 0"
      ]
    },
    {
      "id": 164332209733,
      "name": "shadow p3",
      "start": "2027-01-01T01:27:21.7491356Z",
      "end": "2027-01-01T01:30:27.9994659Z",
      "seconds": 186.25,
      "commandSeconds": 126.80099999999999,
      "entries": [
        "SHADOW_RECORD t017 rc 0 seconds 39.543 files 0",
        "SHADOW_RECORD t018 rc 0 seconds 31.83 files 0",
        "SHADOW_RECORD t020 rc 0 seconds 7.499 files 0",
        "SHADOW_RECORD t021 rc 0 seconds 47.929 files 0"
      ]
    },
    {
      "id": 164332209755,
      "name": "shadow p4_2",
      "start": "2027-01-01T01:27:06.9902002Z",
      "end": "2027-01-01T01:33:21.8618516Z",
      "seconds": 374.871,
      "commandSeconds": 332.542,
      "entries": [
        "SHADOW_RECORD t026 rc 0 seconds 63.434 files 0",
        "SHADOW_RECORD t028 rc 0 seconds 15.862 files 36",
        "SHADOW_RECORD t042 rc 0 seconds 127.628 files 0",
        "SHADOW_RECORD t056 rc 0 seconds 125.618 files 0"
      ]
    },
    {
      "id": 164332209770,
      "name": "shadow p4_5",
      "start": "2027-01-01T01:27:06.9040762Z",
      "end": "2027-01-01T01:33:46.7243208Z",
      "seconds": 399.82,
      "commandSeconds": 360.645,
      "entries": [
        "SHADOW_RECORD t035 rc 0 seconds 9.042 files 0",
        "SHADOW_RECORD t036 rc 0 seconds 112.011 files 0",
        "SHADOW_RECORD t039 rc 0 seconds 111.824 files 0",
        "SHADOW_RECORD t052 rc 0 seconds 127.768 files 0"
      ]
    },
    {
      "id": 164332209774,
      "name": "shadow p1",
      "start": "2027-01-01T01:27:06.7124890Z",
      "end": "2027-01-01T01:28:15.5357550Z",
      "seconds": 68.823,
      "commandSeconds": 31.185000000000002,
      "entries": [
        "SHADOW_RECORD t007 rc 0 seconds 1.744 files 0",
        "SHADOW_RECORD t008 rc 0 seconds 5.954 files 0",
        "SHADOW_RECORD t009 rc 0 seconds 9.271 files 0",
        "SHADOW_RECORD t010 rc 0 seconds 5.401 files 0",
        "SHADOW_RECORD t011 rc 0 seconds 8.815 files 0"
      ]
    },
    {
      "id": 164332209779,
      "name": "shadow p4_3",
      "start": "2027-01-01T01:27:06.5468177Z",
      "end": "2027-01-01T01:33:52.5653675Z",
      "seconds": 406.019,
      "commandSeconds": 361.30199999999996,
      "entries": [
        "SHADOW_RECORD t023 rc 0 seconds 11.127 files 12",
        "SHADOW_RECORD t027 rc 0 seconds 134.018 files 0",
        "SHADOW_RECORD t037 rc 0 seconds 131.076 files 0",
        "SHADOW_RECORD t041 rc 0 seconds 57.912 files 112",
        "SHADOW_RECORD t054 rc 0 seconds 27.169 files 0"
      ]
    },
    {
      "id": 164332209823,
      "name": "shadow p5",
      "start": "2027-01-01T01:27:26.5612782Z",
      "end": "2027-01-01T01:32:15.9638767Z",
      "seconds": 289.402,
      "commandSeconds": 222.83800000000002,
      "entries": [
        "SHADOW_RECORD t030 rc 0 seconds 22.462 files 0",
        "SHADOW_RECORD t031 rc 0 seconds 54.178 files 0",
        "SHADOW_RECORD t032 rc 0 seconds 2.495 files 0",
        "SHADOW_RECORD t033 rc 0 seconds 3.275 files 0",
        "SHADOW_RECORD t034 rc 0 seconds 39.349 files 0",
        "SHADOW_RECORD t043 rc 0 seconds 19.24 files 0",
        "SHADOW_RECORD t044 rc 0 seconds 2.333 files 0",
        "SHADOW_RECORD t045 rc 0 seconds 41.208 files 0",
        "SHADOW_RECORD t047 rc 0 seconds 12.92 files 0",
        "SHADOW_RECORD t048 rc 0 seconds 1.235 files 0",
        "SHADOW_RECORD t049 rc 0 seconds 24.143 files 0"
      ]
    },
    {
      "id": 164332209883,
      "name": "shadow p4_1",
      "start": "2027-01-01T01:27:06.5972510Z",
      "end": "2027-01-01T01:33:07.4454418Z",
      "seconds": 360.848,
      "commandSeconds": 317.825,
      "entries": [
        "SHADOW_RECORD t022 rc 0 seconds 13.968 files 12",
        "SHADOW_RECORD t038 rc 0 seconds 40.738 files 56",
        "SHADOW_RECORD t051 rc 0 seconds 128.409 files 0",
        "SHADOW_RECORD t053 rc 0 seconds 98.126 files 55",
        "SHADOW_RECORD t055 rc 0 seconds 36.584 files 0"
      ]
    },
    {
      "id": 164335187438,
      "name": "coverage",
      "start": "2027-01-01T01:35:24.3730538Z",
      "end": "2027-01-01T01:35:30.5641556Z",
      "seconds": 6.191,
      "commandSeconds": 0,
      "entries": []
    }
  ],
  "artifactSizes": [
    {
      "id": 18373407278,
      "name": "shadow-proof-p4_1",
      "bytes": 60640135,
      "digest": "sha256:b0b3f5f9109c47e44c11ded4ebb904605e965f5af255723766f33e1a880557c6"
    },
    {
      "id": 18373371014,
      "name": "shadow-proof-build",
      "bytes": 2900440,
      "digest": "sha256:fa7824b684ffc8a3ff62ed26d57ae6547313cf852b44bc07b1c88df97d9d034d"
    },
    {
      "id": 18373211253,
      "name": "shadow-proof-p2",
      "bytes": 343,
      "digest": "sha256:347adf773bf36d75be77389101a633febe7f4781b590a5a77a00b947a2647502"
    },
    {
      "id": 18373151484,
      "name": "shadow-proof-p4_5",
      "bytes": 386,
      "digest": "sha256:5e9ca855538b47aa1e1c38d301efe84ebcd54f412213507b4e65ac6fbf3bbf17"
    },
    {
      "id": 18373132139,
      "name": "shadow-equivalence-report",
      "bytes": 4150,
      "digest": "sha256:72439db5769f3eb1d5f1f1aea38f6fc153d7f65f5b710348e38aad54986e5763"
    },
    {
      "id": 18373096400,
      "name": "shadow-proof-p0",
      "bytes": 18332343,
      "digest": "sha256:b19c47392d9907fe1c5372e77de21618db41ce56ec958235d259c1a5f4a6b5f4"
    },
    {
      "id": 18372961907,
      "name": "shadow-proof-p4_3",
      "bytes": 67415061,
      "digest": "sha256:86d6c9a8eef61f44e958b77268ee6cb8b7f8f037e3d14ddafd36781f262ede20"
    },
    {
      "id": 18372926315,
      "name": "shadow-proof-p6",
      "bytes": 361,
      "digest": "sha256:48474063a6f50d7e4c2f3bd69c277e6ee2476a6ab43cb6a56ef5887a0a098a2a"
    },
    {
      "id": 18372828585,
      "name": "shadow-proof-p4_2",
      "bytes": 17616399,
      "digest": "sha256:a76fc710124ebf80ede220fbbcb1c522633b022ef4888f57273f1f7640ee4b72"
    },
    {
      "id": 18372804133,
      "name": "shadow-proof-p5",
      "bytes": 457,
      "digest": "sha256:fa68888d8f62dea458c962dbf9d89c9310884960e5fd4e2c5ba3746b8e4b8645"
    },
    {
      "id": 18372797759,
      "name": "shadow-build",
      "bytes": 2908854,
      "digest": "sha256:e82ccdbca7d1986597365595159918666d5259a0372e2b6fb7aa7f24cdaf3a2d"
    },
    {
      "id": 18372717114,
      "name": "shadow-proof-p3",
      "bytes": 382,
      "digest": "sha256:a8c914324193799e5c4f09fa8a50f15510d28f6c060a9c823ae264374aab53ed"
    },
    {
      "id": 18372248696,
      "name": "shadow-proof-p4_4",
      "bytes": 82012599,
      "digest": "sha256:e80a5d69359926a308c5ee8b3eb9425c2c2606a6da24b594e25ec17e4a12e923"
    },
    {
      "id": 18371844007,
      "name": "shadow-proof-p1",
      "bytes": 392,
      "digest": "sha256:daeeb12935ea6fb31a275f482fec2d1c90c9c10b7d83987fe53e752613b8645b"
    }
  ]
}
```
