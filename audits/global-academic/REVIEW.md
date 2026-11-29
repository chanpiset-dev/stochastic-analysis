# First global academic refinement pass
Scope: all 38 registered units inventoried structurally; targeted mathematical reading of Chapters 14, 16, 19, 24, 28–30 and Appendices F–H. This is not a completed statement-by-statement proof audit. No external references checked.

## Findings and corrections
- Build indexed only `.display-math`, omitting numbered `.math-block` equations. Both classes now indexed and excluded from prose autolinking. Existing anchors retained. Combined Chapter 19 Result 19.2–19.3 now registers both labels to the same existing anchor.
- Chapter 19 Result 19.14: independent Gaussian draws, bounded Borel data and positive integer sample count previously appeared only in proof or were implicit. Move into visible statement, specify zero-time convention. Results 19.16–17: expose data classes and positive-time hypotheses from proofs. Gaussian example: specify positive width.
- Chapter 30 Example 30.2: unconditional fair-coin probability alone does not imply conditional continuation value 1; specify trivial initial information. Example 30.3: explicitly require positive horizon.
- Chapter 14 Theorem 14.1: proof follows intervening notation paragraph; not missing. Chapter 24 exit proof: checked endpoint cancellation and sign of generator. Chapter 28: checked positivity via projection and kernel perturbation. Chapter 29: checked stated growth and square-integrability argument at a high level; full proof audit still open. Appendix H: deterministic versus ideal independent sampling distinction retained.

## Outstanding
Full mathematical dependency graph, exhaustive symbol inventory, exact bibliography mapping, all remaining statement-level proofs, independent review, full development/integration gates and hosted/device evidence remain open. Static inventory does not establish mathematical correctness. No official task closure.
