# CI shadow #4: First Hunt representative
[Run 53088320921](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/53088320921), exact isolated research commit `ece74403eef767845c82efc7b2221c75566d1bb5`, exact production-bound PR29 source `f8885c984350523fa69fbb0cb5be621d8226bb72`, original PR base `e766fe2fbae9b917c63d4f37459d0697fdada7c2`; source later merged in ef544384. No game modifications, merge, production triggers, required checks or protection edits.

All 21 legacy workflows green from exact PR29 head; baseline source logs and exact uploaded-file counts recorded in this branch. All 21 jobs had matching top-level Run group counts and API step names; durations estimated from consecutive group timestamps and used as source-specific dynamic shard weights. No older measured IDs mislabeled as new-source measurements. Five profile-4 browser shards were generated dynamically. [Shadow result](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/53088320921/artifacts/18381851310) confirms 62/62 unique command bodies mapped to 133 legacy invocations, 14/14 artifact sets, 1,830 file mappings, no errors. All 13 shadow jobs green; exact page checks before/after each command and hashed/size-checked captured artifacts. Valid comparator fixture passes; missing, failed, wrong-size, tampered hash, artifact count, and duplicate fixtures all reject. Artifact hashes are checks on actual captured shadow bytes, not claims of exact byte equality to independently generated nondeterministic screenshots.

| Measure | Legacy exact PR29 | Shadow #4 | Delta |
|---|---:|---:|---:|
| Job log span sum | 93.18 min | 50.24 min | -46.09% |
| Earliest to latest job log | 9.68 min | 8.79 min | -9.13% |
| ZIP bytes reported by API | 945,357,730 | 251,688,467 | -73.38% |
| Jobs | 21 | 13 | -38.10% |

Both timings computed from first/last timestamped job log line, not actual billed time, job API boundaries, or workflow queue-to-completion. Largest profile4 shadow span 456.47s. Single trial on newest source, concurrent runner contention not controlled; not universal performance promise. Branch protection still unverified and legacy triggers/check names remain unchanged. Next: owner verifies required checks/protection, then optional manual non-required pilot with explicit authorization; keep legacy required checks until equivalence and stability accepted.

## Auditable receipts
```json
{
  "baseline": [
    {
      "name": "Local opt-in device diagnostics verification",
      "run": 53070127788,
      "job": 164335423625,
      "first": "2027-01-01T01:36:04.0968505Z",
      "last": "2027-01-01T01:37:20.0776344Z",
      "counts": [
        "2027-01-01T01:37:18.3381975Z With the provided path, there will be 2 files uploaded"
      ],
      "sample": 62759
    },
    {
      "name": "Lane A Sunfall encounter",
      "run": 53070127658,
      "job": 164335423414,
      "first": "2027-01-01T01:36:07.5792406Z",
      "last": "2027-01-01T01:37:41.3897221Z",
      "counts": [],
      "sample": 85391
    },
    {
      "name": "Phase 12 visual equipment and inventory grid",
      "run": 53070127556,
      "job": 164335422995,
      "first": "2027-01-01T01:36:04.1739658Z",
      "last": "2027-01-01T01:37:28.0059570Z",
      "counts": [
        "2027-01-01T01:37:26.0783140Z With the provided path, there will be 18 files uploaded"
      ],
      "sample": 261149
    },
    {
      "name": "Phase 11 ordinary surface reward pacing",
      "run": 53070127563,
      "job": 164335423198,
      "first": "2027-01-01T01:36:04.0537363Z",
      "last": "2027-01-01T01:38:29.0207475Z",
      "counts": [
        "2027-01-01T01:38:27.1464340Z With the provided path, there will be 6 files uploaded"
      ],
      "sample": 389990
    },
    {
      "name": "Phase 9 Moonwell ordered quest proof",
      "run": 53070127647,
      "job": 164335423225,
      "first": "2027-01-01T01:36:23.5572927Z",
      "last": "2027-01-01T01:38:48.6573525Z",
      "counts": [
        "2027-01-01T01:38:45.6780964Z With the provided path, there will be 45 files uploaded"
      ],
      "sample": 185408
    },
    {
      "name": "Phase 7 static render verification",
      "run": 53070127749,
      "job": 164335423620,
      "first": "2027-01-01T01:36:03.9708502Z",
      "last": "2027-01-01T01:41:33.8084193Z",
      "counts": [
        "2027-01-01T01:41:30.9704638Z With the provided path, there will be 80 files uploaded"
      ],
      "sample": 100297
    },
    {
      "name": "Phase 4 Seal Forge verification",
      "run": 53070127699,
      "job": 164335423816,
      "first": "2027-01-01T01:37:36.2919751Z",
      "last": "2027-01-01T01:39:47.9434020Z",
      "counts": [],
      "sample": 78360
    },
    {
      "name": "Phase 3 Drowned Archive integration",
      "run": 53070127724,
      "job": 164335423704,
      "first": "2027-01-01T01:37:13.8544797Z",
      "last": "2027-01-01T01:39:22.0146958Z",
      "counts": [],
      "sample": 57567
    },
    {
      "name": "Phase 7 core polish verification",
      "run": 53070127531,
      "job": 164335423337,
      "first": "2027-01-01T01:36:22.9896172Z",
      "last": "2027-01-01T01:39:18.2891862Z",
      "counts": [],
      "sample": 103053
    },
    {
      "name": "Phase 7 monster art verification",
      "run": 53070127714,
      "job": 164335423590,
      "first": "2027-01-01T01:36:03.9242163Z",
      "last": "2027-01-01T01:40:20.3758504Z",
      "counts": [
        "2027-01-01T01:40:17.9401972Z With the provided path, there will be 56 files uploaded"
      ],
      "sample": 93207
    },
    {
      "name": "Phase 7 visual polish and balance verification",
      "run": 53070127689,
      "job": 164335423740,
      "first": "2027-01-01T01:37:35.7911449Z",
      "last": "2027-01-01T01:40:23.7135307Z",
      "counts": [],
      "sample": 96693
    },
    {
      "name": "Phase 7 first hunt verification",
      "run": 53070127852,
      "job": 164335423870,
      "first": "2027-01-01T01:37:47.6961946Z",
      "last": "2027-01-01T01:42:54.9810586Z",
      "counts": [
        "2027-01-01T01:42:51.5079699Z With the provided path, there will be 120 files uploaded"
      ],
      "sample": 110229
    },
    {
      "name": "Phase 7 Briar anatomy verification",
      "run": 53070127663,
      "job": 164335423422,
      "first": "2027-01-01T01:36:03.6490215Z",
      "last": "2027-01-01T01:42:01.5914425Z",
      "counts": [
        "2027-01-01T01:41:58.3071938Z With the provided path, there will be 168 files uploaded"
      ],
      "sample": 118536
    },
    {
      "name": "Phase 7 weapon contact verification",
      "run": 53070127571,
      "job": 164335423355,
      "first": "2027-01-01T01:36:03.9270372Z",
      "last": "2027-01-01T01:44:00.6811795Z",
      "counts": [
        "2027-01-01T01:43:55.0259923Z With the provided path, there will be 280 files uploaded"
      ],
      "sample": 128235
    },
    {
      "name": "Phase 8 Godfall Vault verification",
      "run": 53070127544,
      "job": 164335423129,
      "first": "2027-01-01T01:36:04.0769706Z",
      "last": "2027-01-01T01:45:44.2879766Z",
      "counts": [
        "2027-01-01T01:45:37.7996951Z With the provided path, there will be 395 files uploaded"
      ],
      "sample": 512497
    },
    {
      "name": "Phase 7 recovery and quality verification",
      "run": 53070127473,
      "job": 164335422817,
      "first": "2027-01-01T01:36:03.8952855Z",
      "last": "2027-01-01T01:39:01.3895370Z",
      "counts": [],
      "sample": 88044
    },
    {
      "name": "Phase 7 premium menu verification",
      "run": 53070127489,
      "job": 164335423202,
      "first": "2027-01-01T01:36:15.3735104Z",
      "last": "2027-01-01T01:40:41.3970694Z",
      "counts": [
        "2027-01-01T01:40:37.8445728Z With the provided path, there will be 108 files uploaded"
      ],
      "sample": 101258
    },
    {
      "name": "Phase 2 frame timing",
      "run": 53070127498,
      "job": 164335422981,
      "first": "2027-01-01T01:36:04.3169285Z",
      "last": "2027-01-01T01:40:28.0353035Z",
      "counts": [],
      "sample": 45555
    },
    {
      "name": "Phase 7 authored Sunfall verification",
      "run": 53070127469,
      "job": 164335422849,
      "first": "2027-01-01T01:36:04.3015237Z",
      "last": "2027-01-01T01:41:41.4326878Z",
      "counts": [
        "2027-01-01T01:41:37.7926276Z With the provided path, there will be 132 files uploaded"
      ],
      "sample": 111679
    },
    {
      "name": "Phase 7 original hero form verification",
      "run": 53070127499,
      "job": 164335423102,
      "first": "2027-01-01T01:36:04.1069478Z",
      "last": "2027-01-01T01:44:45.3464344Z",
      "counts": [
        "2027-01-01T01:44:38.6052573Z With the provided path, there will be 340 files uploaded"
      ],
      "sample": 139487
    },
    {
      "name": "Phase 7 endgame and boss verification",
      "run": 53070127492,
      "job": 164335423099,
      "first": "2027-01-01T01:36:04.2623943Z",
      "last": "2027-01-01T01:45:34.3872647Z",
      "counts": [
        "2027-01-01T01:45:31.2272588Z With the provided path, there will be 80 files uploaded"
      ],
      "sample": 119863
    }
  ],
  "shadow": [
    {
      "name": "build",
      "id": 164393792414,
      "last": "2027-01-01T04:27:51.7791577Z",
      "records": [
        "2027-01-01T04:27:42.9089913Z valid exit 0",
        "2027-01-01T04:27:42.9090371Z missing exit 1",
        "2027-01-01T04:27:42.9090877Z failed exit 1",
        "2027-01-01T04:27:42.9091195Z wrong-size exit 1",
        "2027-01-01T04:27:42.9091678Z bad-hash exit 1",
        "2027-01-01T04:27:42.9092008Z artifact-count exit 1",
        "2027-01-01T04:27:42.9092371Z duplicate exit 1",
        "2027-01-01T04:27:43.0213076Z CI_PLAN 21 legacy workflows 133 invocations 62 unique bodies 12 jobs before coverage strict artifacts True",
        "2027-01-01T04:27:44.1411984Z SHADOW_RECORD t001 rc 0 seconds 1.074 files 2",
        "2027-01-01T04:27:45.0481778Z SHADOW_RECORD t005 rc 0 seconds 0.907 files 2",
        "2027-01-01T04:27:45.0976329Z SHADOW_RECORD t006 rc 0 seconds 0.049 files 0",
        "2027-01-01T04:27:45.3413584Z SHADOW_RECORD t014 rc 0 seconds 0.243 files 0",
        "2027-01-01T04:27:45.4178467Z SHADOW_RECORD t016 rc 0 seconds 0.076 files 0",
        "2027-01-01T04:27:45.5080635Z SHADOW_RECORD t019 rc 0 seconds 0.09 files 0",
        "2027-01-01T04:27:46.4467041Z SHADOW_RECORD t057 rc 0 seconds 0.938 files 2",
        "2027-01-01T04:27:47.3726717Z SHADOW_RECORD t060 rc 0 seconds 0.926 files 2"
      ],
      "first": "2027-01-01T04:27:04.3152799Z"
    },
    {
      "name": "shadow p1",
      "id": 164394184100,
      "last": "2027-01-01T04:29:10.7774523Z",
      "records": [
        "2027-01-01T04:28:28.8444994Z SHADOW_RECORD t007 rc 0 seconds 1.699 files 0",
        "2027-01-01T04:28:34.7535089Z SHADOW_RECORD t008 rc 0 seconds 5.909 files 0",
        "2027-01-01T04:28:55.8945692Z SHADOW_RECORD t009 rc 0 seconds 21.141 files 0",
        "2027-01-01T04:29:00.8817314Z SHADOW_RECORD t010 rc 0 seconds 4.987 files 0",
        "2027-01-01T04:29:09.5023520Z SHADOW_RECORD t011 rc 0 seconds 8.62 files 0"
      ],
      "first": "2027-01-01T04:27:56.9391884Z"
    },
    {
      "name": "shadow p2",
      "id": 164394184101,
      "last": "2027-01-01T04:28:46.6434339Z",
      "records": [
        "2027-01-01T04:28:45.3302889Z SHADOW_RECORD t015 rc 0 seconds 27.978 files 0"
      ],
      "first": "2027-01-01T04:27:57.0005414Z"
    },
    {
      "name": "shadow p6",
      "id": 164394184118,
      "last": "2027-01-01T04:29:11.5008674Z",
      "records": [
        "2027-01-01T04:28:38.6975137Z SHADOW_RECORD t061 rc 0 seconds 20.121 files 0",
        "2027-01-01T04:29:09.8755959Z SHADOW_RECORD t062 rc 0 seconds 31.178 files 0"
      ],
      "first": "2027-01-01T04:27:57.2603281Z"
    },
    {
      "name": "shadow p3",
      "id": 164394184132,
      "last": "2027-01-01T04:31:37.1631885Z",
      "records": [
        "2027-01-01T04:29:23.9110649Z SHADOW_RECORD t017 rc 0 seconds 56.617 files 0",
        "2027-01-01T04:30:11.8883224Z SHADOW_RECORD t018 rc 0 seconds 47.977 files 0",
        "2027-01-01T04:30:22.3348357Z SHADOW_RECORD t020 rc 0 seconds 10.446 files 0",
        "2027-01-01T04:31:35.3342612Z SHADOW_RECORD t021 rc 0 seconds 72.999 files 0"
      ],
      "first": "2027-01-01T04:27:57.7677522Z"
    },
    {
      "name": "shadow p4_2",
      "id": 164394184134,
      "last": "2027-01-01T04:34:01.3063043Z",
      "records": [
        "2027-01-01T04:29:28.9824681Z SHADOW_RECORD t026 rc 0 seconds 59.402 files 0",
        "2027-01-01T04:31:28.7082137Z SHADOW_RECORD t037 rc 0 seconds 119.725 files 0",
        "2027-01-01T04:33:28.7166827Z SHADOW_RECORD t042 rc 0 seconds 120.008 files 0",
        "2027-01-01T04:33:32.7391254Z SHADOW_RECORD t050 rc 0 seconds 4.022 files 0",
        "2027-01-01T04:33:59.6055762Z SHADOW_RECORD t054 rc 0 seconds 26.866 files 0"
      ],
      "first": "2027-01-01T04:27:57.6726699Z"
    },
    {
      "name": "shadow p4_1",
      "id": 164394184147,
      "last": "2027-01-01T04:34:13.0969498Z",
      "records": [
        "2027-01-01T04:29:02.5987984Z SHADOW_RECORD t023 rc 0 seconds 27.39 files 12",
        "2027-01-01T04:29:11.7690920Z SHADOW_RECORD t024 rc 0 seconds 9.17 files 28",
        "2027-01-01T04:30:02.2341477Z SHADOW_RECORD t025 rc 0 seconds 50.464 files 80",
        "2027-01-01T04:32:02.5147173Z SHADOW_RECORD t046 rc 0 seconds 120.28 files 0",
        "2027-01-01T04:34:10.2613889Z SHADOW_RECORD t051 rc 0 seconds 127.746 files 0"
      ],
      "first": "2027-01-01T04:28:00.9453473Z"
    },
    {
      "name": "shadow p4_4",
      "id": 164394184155,
      "last": "2027-01-01T04:34:42.7634521Z",
      "records": [
        "2027-01-01T04:29:01.1127716Z SHADOW_RECORD t022 rc 0 seconds 13.692 files 12",
        "2027-01-01T04:30:56.3696927Z SHADOW_RECORD t036 rc 0 seconds 115.257 files 0",
        "2027-01-01T04:31:54.1970144Z SHADOW_RECORD t041 rc 0 seconds 57.827 files 112",
        "2027-01-01T04:32:30.5649279Z SHADOW_RECORD t055 rc 0 seconds 36.367 files 0",
        "2027-01-01T04:34:39.4605923Z SHADOW_RECORD t056 rc 0 seconds 128.895 files 0"
      ],
      "first": "2027-01-01T04:27:57.1770164Z"
    },
    {
      "name": "shadow p4_3",
      "id": 164394184162,
      "last": "2027-01-01T04:34:03.1818660Z",
      "records": [
        "2027-01-01T04:29:21.1435274Z SHADOW_RECORD t035 rc 0 seconds 6.835 files 0",
        "2027-01-01T04:29:57.4208231Z SHADOW_RECORD t038 rc 0 seconds 36.277 files 56",
        "2027-01-01T04:31:36.3080735Z SHADOW_RECORD t039 rc 0 seconds 98.887 files 0",
        "2027-01-01T04:32:07.7611217Z SHADOW_RECORD t040 rc 0 seconds 31.453 files 60",
        "2027-01-01T04:33:59.5772619Z SHADOW_RECORD t052 rc 0 seconds 111.816 files 0"
      ],
      "first": "2027-01-01T04:28:13.0777466Z"
    },
    {
      "name": "shadow p0",
      "id": 164394184173,
      "last": "2027-01-01T04:31:57.8179299Z",
      "records": [
        "2027-01-01T04:28:22.9177793Z SHADOW_RECORD t002 rc 0 seconds 2.939 files 0",
        "2027-01-01T04:30:16.8720881Z SHADOW_RECORD t003 rc 0 seconds 113.954 files 4",
        "2027-01-01T04:30:25.3209016Z SHADOW_RECORD t004 rc 0 seconds 8.448 files 0",
        "2027-01-01T04:30:38.3091757Z SHADOW_RECORD t012 rc 0 seconds 12.918 files 16",
        "2027-01-01T04:30:48.3286502Z SHADOW_RECORD t013 rc 0 seconds 10.089 files 0",
        "2027-01-01T04:31:45.6548378Z SHADOW_RECORD t058 rc 0 seconds 57.326 files 43",
        "2027-01-01T04:31:55.7304955Z SHADOW_RECORD t059 rc 0 seconds 10.075 files 0"
      ],
      "first": "2027-01-01T04:27:57.0621529Z"
    },
    {
      "name": "shadow p5",
      "id": 164394184184,
      "last": "2027-01-01T04:33:50.1444508Z",
      "records": [
        "2027-01-01T04:29:08.3499780Z SHADOW_RECORD t030 rc 0 seconds 28.947 files 0",
        "2027-01-01T04:30:23.8371041Z SHADOW_RECORD t031 rc 0 seconds 75.487 files 0",
        "2027-01-01T04:30:27.1860086Z SHADOW_RECORD t032 rc 0 seconds 3.349 files 0",
        "2027-01-01T04:30:32.0009998Z SHADOW_RECORD t033 rc 0 seconds 4.814 files 0",
        "2027-01-01T04:31:26.5643291Z SHADOW_RECORD t034 rc 0 seconds 54.563 files 0",
        "2027-01-01T04:31:52.3111307Z SHADOW_RECORD t043 rc 0 seconds 25.746 files 0",
        "2027-01-01T04:31:55.7789203Z SHADOW_RECORD t044 rc 0 seconds 3.467 files 0",
        "2027-01-01T04:32:54.5261933Z SHADOW_RECORD t045 rc 0 seconds 58.747 files 0",
        "2027-01-01T04:33:11.9583678Z SHADOW_RECORD t047 rc 0 seconds 17.432 files 0",
        "2027-01-01T04:33:13.8090825Z SHADOW_RECORD t048 rc 0 seconds 1.85 files 0",
        "2027-01-01T04:33:48.1562117Z SHADOW_RECORD t049 rc 0 seconds 34.347 files 0"
      ],
      "first": "2027-01-01T04:27:57.8979674Z"
    },
    {
      "name": "shadow p4_5",
      "id": 164394184232,
      "last": "2027-01-01T04:35:33.7007151Z",
      "records": [
        "2027-01-01T04:30:57.9530149Z SHADOW_RECORD t027 rc 0 seconds 145.548 files 0",
        "2027-01-01T04:31:15.3538354Z SHADOW_RECORD t028 rc 0 seconds 17.4 files 36",
        "2027-01-01T04:33:40.7579049Z SHADOW_RECORD t029 rc 0 seconds 145.404 files 0",
        "2027-01-01T04:35:30.9852173Z SHADOW_RECORD t053 rc 0 seconds 110.227 files 55"
      ],
      "first": "2027-01-01T04:27:57.2316783Z"
    },
    {
      "name": "coverage",
      "id": 164396693957,
      "last": "2027-01-01T04:35:51.9605124Z",
      "records": [
        "2027-01-01T04:35:50.5198673Z SHADOW_ARTIFACT Phase 11 ordinary surface reward pacing 6 6",
        "2027-01-01T04:35:50.5243968Z SHADOW_ARTIFACT Phase 12 visual equipment and inventory grid 18 18",
        "2027-01-01T04:35:50.5246568Z SHADOW_ARTIFACT Phase 7 authored Sunfall verification 132 132",
        "2027-01-01T04:35:50.5250186Z SHADOW_ARTIFACT Phase 7 Briar anatomy verification 168 168",
        "2027-01-01T04:35:50.5251387Z SHADOW_ARTIFACT Phase 7 endgame and boss verification 80 80",
        "2027-01-01T04:35:50.5253598Z SHADOW_ARTIFACT Phase 7 first hunt verification 120 120",
        "2027-01-01T04:35:50.5254465Z SHADOW_ARTIFACT Phase 7 monster art verification 56 56",
        "2027-01-01T04:35:50.5261158Z SHADOW_ARTIFACT Phase 7 original hero form verification 340 340",
        "2027-01-01T04:35:50.5262941Z SHADOW_ARTIFACT Phase 7 premium menu verification 108 108",
        "2027-01-01T04:35:50.5264187Z SHADOW_ARTIFACT Phase 7 static render verification 80 80",
        "2027-01-01T04:35:50.5279323Z SHADOW_ARTIFACT Phase 7 weapon contact verification 280 280",
        "2027-01-01T04:35:50.5280239Z SHADOW_ARTIFACT Phase 8 Godfall Vault verification 395 395",
        "2027-01-01T04:35:50.5280843Z SHADOW_ARTIFACT Phase 9 Moonwell ordered quest proof 45 45",
        "2027-01-01T04:35:50.5281582Z SHADOW_ARTIFACT Local opt-in device diagnostics verification 2 2",
        "2027-01-01T04:35:50.5288609Z SHADOW_COVERAGE 62 / 62 commands; 14 artifact sets; 0 errors"
      ],
      "first": "2027-01-01T04:35:43.1718155Z"
    }
  ],
  "artifacts": [
    {
      "id": 18381851310,
      "name": "shadow-equivalence-report",
      "size": 4150,
      "digest": "sha256:53cbfb31b1cee49d520664060a3c2995ee8fb2d8ded0f36cc77ab54264a2f1ac"
    },
    {
      "id": 18381820743,
      "name": "shadow-proof-p4_5",
      "size": 36985685,
      "digest": "sha256:a75a77a347091173c52cd0e17334366fa79d6396d3efd13e7bbac8ff62f75175"
    },
    {
      "id": 18381685764,
      "name": "shadow-proof-p6",
      "size": 361,
      "digest": "sha256:eaf4a683d7be29d6c04defd508fad921605bd5108c058eeabbc2a079d23076b7"
    },
    {
      "id": 18381476373,
      "name": "shadow-proof-p4_3",
      "size": 60688535,
      "digest": "sha256:adfa5f3fe91b3f8ee39e115ca61abe3a445836c9f15ea38115e9122bd9ab256b"
    },
    {
      "id": 18381456539,
      "name": "shadow-build",
      "size": 2924661,
      "digest": "sha256:0eaa0c7b7ee6ae078412eb94a6f2349d076dc9a3a373f811620874b6097069fa"
    },
    {
      "id": 18381391606,
      "name": "shadow-proof-p4_1",
      "size": 60870882,
      "digest": "sha256:cf65bf45eda0f462912823ff0b02515664ea11069794ba87b748d8f4cf94039e"
    },
    {
      "id": 18381346429,
      "name": "shadow-proof-p0",
      "size": 18243452,
      "digest": "sha256:552005265116b8f8dc42cd20e6671c1de1ca8b192d6142d809d526984a79ae1b"
    },
    {
      "id": 18380787488,
      "name": "shadow-proof-p1",
      "size": 392,
      "digest": "sha256:bc521436c18ab9c042bf7d26025aa3b3a83f828926c413f9b33eb2e166a0894b"
    },
    {
      "id": 18380718044,
      "name": "shadow-proof-p3",
      "size": 384,
      "digest": "sha256:5f21544178c16411bbb68560a9049590feb9d8021b3c8437629631bb90848a51"
    },
    {
      "id": 18380543584,
      "name": "shadow-proof-p4_2",
      "size": 401,
      "digest": "sha256:3eca2c1f5e0f1cdfa10ae366d5e10a1b84e2c7d620b69b08be584a87ce336a66"
    },
    {
      "id": 18380493638,
      "name": "shadow-proof-p5",
      "size": 455,
      "digest": "sha256:a966678b145c8cdbcd1186c03daf65f454f16551960bdad45484d7c241c2c99f"
    },
    {
      "id": 18380414936,
      "name": "shadow-proof-build",
      "size": 2915595,
      "digest": "sha256:f28ab84f4fbb1185eff6667ed8ecd031ca30de5ac24b8115a53a53c21de3cabf"
    },
    {
      "id": 18380373367,
      "name": "shadow-proof-p2",
      "size": 342,
      "digest": "sha256:2e12a59b370f360eef9f87722048e11ee3da828d07e22b1e2a6207078a3afac9"
    },
    {
      "id": 18380323947,
      "name": "shadow-proof-p4_4",
      "size": 69053172,
      "digest": "sha256:73b2a50bf58e4f3f07b0920ca865d37696b70ebf467689140ac7c5e4bcb006d6"
    }
  ],
  "timings": {
    "old": {
      "sum": 93.1823,
      "critical": 9.6773
    },
    "now": {
      "sum": 50.2386,
      "critical": 8.794083333333333
    }
  }
}
```
