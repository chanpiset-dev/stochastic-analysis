# Stochastic Analysis — infrastructure V1
Run `python build.py`, then open `docs/index.html` or serve docs statically. Only Chapter 19 is present. Shared CSS, seeded RNG and SVG helpers, laboratory module and template are extracted from V7. Navigation is still Chapter 19-specific; global search, automatic theorem cross-references, lazy MathJax and shared playback scheduling are pending.

## V2
Open docs/index.html (or serve docs using python3 -m http.server). Build with Python and beautifulsoup4. Generated chapter search covers published content only. Numbered result/equation anchors are generated; automatic prose cross-reference resolution is not yet implemented. MathJax renders wrapped expressions near viewport or on proof expansion. One laboratory plays at a time. Dedicated trajectory panel shares the ensemble's sampled paths. Browser checks use embedded generated assets, not HTTP or Safari. Run python tests/generated.py and node tests/numerical_test.js. Older V1 standalone tests are historical and not applicable to this layout. Full proof correspondence and accessibility remain pending.

V3: two-panel trajectories, integer path slider, planned contents, local prose cross-links. Embedded Chromium checks in audits/generated-results.json; full accessibility and hosted validation pending.
