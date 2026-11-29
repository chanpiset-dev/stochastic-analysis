# Shared standards
Author: UM Chanpiset. English, advanced undergraduate and graduate. Six parts, 30 chapters, eight appendices.

- Visible precise theorem statements; complete equation-driven proofs in semantic details. Define notation and hypotheses; distinguish formal derivation from proof. Stable anchors and numbered equations.
- MathJax for mathematical prose, proofs, captions and checks; local overflow only.
- Editorial serif reading, sans-serif controls, restrained colors, SVG preferred.
- Seeded scientific simulations, actual trajectories, zero initial time, play/pause/reset, calibrated axes and numerical benchmarks.
- Integrated takeaways and comprehension checks, no exercise lists.
- Source ledger: source, page/theorem, claim, proof classification, verification status.
- Test numerical accuracy, expanded math, viewport overflow, controls, screenshots, accessibility and hosted deployment separately.
- No remaining chapters until approval.

## Academic typography and design
Use LaTeX for every mathematical variable, including single letters in prose and captions. Use type-first numbered headings, stable anchors, distinct restrained definition/theorem/example/remark boxes, and unboxed narrative. Center standalone display math; place equation tags at the right edge independently of the expression. Left-align compact enumerated axioms with concise semantic labels. Use static side-by-side diagrams for categorical comparisons; reserve interaction for meaningful exploration. Number and explain figures. Verify desktop/mobile layout, expanded proofs, math errors and all figure controls before approval.

## Scientific figure and semantic notation requirements
Never convert isolated letters in prose to math using blanket replacements. Review articles, mathematical context, captions and nested delimiters. Use sliders for ordered parameters with visible current values; use buttons for categorical selections. Every plot must identify quantities, scales and colors directly. Retain only figures with a clear pedagogical purpose. Avoid duplicating sidebar navigation. Test interactive state and mathematical labels at mobile and desktop widths.

### Editorial benchmark implementation
Use the heat-equation exposition's editorial CSS and scientific controls as a reference: reading width 748px, serif body 18px/1.76, compact sans-serif figure titles and controls, muted explanatory captions, plot frames, restrained semantic academic blocks, and optional model details. Group label, slider and current value in one responsive control row. Do not claim visual parity without rendered browser inspection.

### Formal mathematical exposition
Definitions must specify domains, codomains, quantified conditions and defining formulas where applicable. Theorems must state hypotheses and conclusions explicitly. Integrate formulas into proofs at the step where they are used; do not append symbolic summaries as a substitute for reasoning. For constructive results give the actual construction, verify admissibility, and prove convergence or other claimed properties. Provide concise interpretation and concrete examples after formal statements where appropriate.

### Pedagogical coherence
Place formal definitions before dependent examples. Restate the minimal local data (space, sigma-algebra, function, measure) in examples; show explicit preimages or calculations. Prove connecting results, especially finite partition measurability before simple functions. Use short mathematical transitions and preserve stable cross-reference identifiers. Audit each section for forward dependencies, examples, proof completeness and notation.

### Authorship and final audit
Display UM Chanpiset on the book title page only, not chapter content or chapter browser titles. Retain author metadata. Verify sequential statement numbering, valid section nesting, local cross-reference targets, and mathematical hypotheses before release. Do not claim exact reference correspondence or browser validation without evidence.

## Release gate and chapter planning
Each chapter requires a dependency-ordered manuscript plan approved individually or within an explicitly approved batch before implementation, a statement-by-statement proof review (including infinities, null sets and boundary cases), and a source ledger that distinguishes verified theorem correspondence from section-level references. Use separate figure tests with exact mathematical benchmarks; record full expanded-math checks separately from smoke tests. For simple-function graphs use half-open endpoint markers and subtle fading fills; reserve explicit area emphasis for integration. Record actual CI and preview run IDs, and distinguish generated local-browser checks from hosted and physical-device checks. Author approval is required before production merge.
