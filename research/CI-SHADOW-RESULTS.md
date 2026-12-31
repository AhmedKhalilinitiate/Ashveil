# First shadow equivalence result (PR23 production source)

Actual successful run [52910878107](https://github.com/AhmedKhalilinitiate/Ashveil/actions/runs/52910878107). All 13 jobs green; 60/60 substantive unique raw command bodies executed, 130 original invocations represented; 13 reconstructed original artifact sets exactly matched historical file counts, 497 artifact blobs hash-verified, zero coverage errors. Both generated HTML identities remained exact. Local negative fixtures proved missing, failed, duplicate, wrong count, wrong size and same-size tampered hash cases exit nonzero.

| Measured | Original PR23 | Shadow | Reduction |
|---|---:|---:|---:|
| Jobs | 20 | 13 | 35% |
| Runner minutes | 83.9 | 56.6 | 32.5% |
| Critical execution span (first job start → last finish) | 11.8 min | 9.0 min | 23.9% |
| Uploaded ZIP bytes | 938,660,719 | 248,012,519 | 73.6% |

Single-run comparison, same game source and preserved command/env/historical refs; runner scheduling and browser network vary. Content-addressed shadow artifacts preserve actual files and path mapping, not a claim that separate screenshots are pixel-identical. The original workflows and branch protection are **unchanged**. Second representative source change, status-name/required-check review and explicit rollback are still required before switching triggers.

The actual coverage report is saved as `ci-shadow-equivalence-report.json`. Download shadow-proof artifacts from the run and use `python research/ci_shadow_reconstruct.py --results /path/to/extracted --workflow "Phase 8 Godfall Vault verification" --output /new/empty/path` to reconstruct a conventional artifact set. The utility verifies each SHA-256; it refuses to overwrite an existing output directory. No automatic network action.
