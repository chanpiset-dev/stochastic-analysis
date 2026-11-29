# Stochastic Analysis — UM Chanpiset
Preserve Infrastructure V3 and the approved Chapter 19. Do not implement new chapters without authorization. Work on feature branches; open a PR with source ledger, proof audit, numerical and browser results. Never merge new chapter PRs without explicit author approval. Keep complete mathematics in source files; chat summaries concise. Use rigorous hypotheses and equation-driven complete proofs, stable anchors, LaTeX, accessible responsive SVG, seeded reproducible experiments starting/resetting at t=0, and takeaways/checks instead of exercise lists. Do not redistribute source textbooks. Build with python build.py; run node tests/numerical_test.js and python tests/generated.py. Report failures rather than claiming unexecuted tests passed. See SPECIFICATION.md and ROADMAP.md.

## Academic typography and design
Use LaTeX for every mathematical variable, including single letters in prose and captions. Use type-first numbered headings, stable anchors, distinct restrained definition/theorem/example/remark boxes, and unboxed narrative. Center standalone display math; place equation tags at the right edge independently of the expression. Left-align compact enumerated axioms with concise semantic labels. Use static side-by-side diagrams for categorical comparisons; reserve interaction for meaningful exploration. Number and explain figures. Verify desktop/mobile layout, expanded proofs, math errors and all figure controls before approval.

## Scientific figure and semantic notation requirements
Never convert isolated letters in prose to math using blanket replacements. Review articles, mathematical context, captions and nested delimiters. Use sliders for ordered parameters with visible current values; use buttons for categorical selections. Every plot must identify quantities, scales and colors directly. Retain only figures with a clear pedagogical purpose. Avoid duplicating sidebar navigation. Test interactive state and mathematical labels at mobile and desktop widths.

### Formal mathematical exposition
Definitions must specify domains, codomains, quantified conditions and defining formulas where applicable. Theorems must state hypotheses and conclusions explicitly. Integrate formulas into proofs at the step where they are used; do not append symbolic summaries as a substitute for reasoning. For constructive results give the actual construction, verify admissibility, and prove convergence or other claimed properties. Provide concise interpretation and concrete examples after formal statements where appropriate.

### Pedagogical coherence
Place formal definitions before dependent examples. Restate the minimal local data (space, sigma-algebra, function, measure) in examples; show explicit preimages or calculations. Prove connecting results, especially finite partition measurability before simple functions. Use short mathematical transitions and preserve stable cross-reference identifiers. Audit each section for forward dependencies, examples, proof completeness and notation.

### Authorship and final audit
Display UM Chanpiset on the book title page only, not chapter content or chapter browser titles. Retain author metadata. Verify sequential statement numbering, valid section nesting, local cross-reference targets, and mathematical hypotheses before release. Do not claim exact reference correspondence or browser validation without evidence.

## Batch workflow
Read MASTER_PROMPT.md, PROJECT_STATE.md, DECISIONS.md, DESIGN_SYSTEM.md, QUALITY_GATES.md and SESSION_RECOVERY.md. Explicit launch of the full-textbook Codex workflow replaces routine chapter and part approvals within that scope. Until launch, newly expanded scope is planning only. Record evidence and state at every checkpoint. No production merge without separate explicit approval.

## Autonomous execution
Follow AUTONOMOUS_PROTOCOL.md and CODEX_EXECUTION.md. Use tasks/textbook.json as the dependency ledger; run scripts/quality_gate.py. Checkpoint actual evidence and never mark blocked tasks complete.
