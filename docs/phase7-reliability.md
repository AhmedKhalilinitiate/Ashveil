# Phase 7 reliability and polish

Baseline: 6347c6eb3cc64b001a7311b2dfcf4f0c761e8d07 (Focus pose fix). This branch never clears or migrates storage. Frame errors stop autosaves; recovery downloads the last durable record without saving a potentially partial simulation state. Reload in Classic mode to restore the record. A new query string is not an isolated save profile: export before rollback, and test in fresh browser contexts.

Acceptance: both entry points, all four Cinder styles and all five Focus rarities across four zones, synthetic frame failure, exact persisted download and safe reload. Rebuild both artifacts, run previous save/combat/story regressions, use a same-runner performance profile and sample low/high-rank expeditions. Synthetic runs are not actual owners or evidence of physical-device FPS. The high-rank data is diagnostic; do not rebalance progression without reviewing results.

Reference: [MDN Page Visibility API](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API) and [W3C target size enhanced](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html). The focus and target changes are incremental accessibility improvements, not WCAG conformance claims.
