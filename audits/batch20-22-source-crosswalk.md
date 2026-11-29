# Chapters 20–22 — dependency and academic source crosswalk

## Repository baseline and archival provenance

- Source snapshot: user-uploaded `stochastic-analysis-4d8143660d3f307ea34c8c6f42cd1c2520cb5918(1).zip`; branch `feature/chapter-01`, commit `4d8143660d3f307ea34c8c6f42cd1c2520cb5918`.
- Current GitHub branch SHA and successful historical workflow run `46219008271` were verified read-only using the GitHub connector on 2026-11-29. This is **historical baseline evidence**, not CI evidence for the offline modifications.
- Uploaded Chapter 20 Revision 2 archive contains its original manuscript, two reviews, two figure specifications and historical local tests; the offline implementation reuses its mathematical content (reformatted to the site's standard `.display-math` wrapper). First/second review files preserved as `audits/chapter20-review-pass1.md` and `audits/chapter20-review-pass2.md`.
- The uploaded local-validation and CI-artifact archives contain evidence of earlier runs, not evidence that this batch's code was executed in GitHub Actions.
- Project instructions read: `AGENTS.md`, `MASTER_PROMPT.md`, `PROJECT_STATE.md`, `SESSION_RECOVERY.md`, `QUALITY_GATES.md`, `DESIGN_SYSTEM.md`, `AUTONOMOUS_PROTOCOL.md`, `CODEX_EXECUTION.md`, `tasks/textbook.json`, and `plans/textbook.md`.
- The uploaded archives contained no separately installable finalized academic skill files. Existing project instructions and historical Chapter 20 reviews were used; no claim of consulting unavailable private academic skills.

## Exact inspected internal dependencies

| New chapter | Internal source location | Role |
|---|---|---|
| 20 | `src/chapters/03.html#gaussian` | Gaussian density and moment facts; the cosine transform is re-proved in Chapter 20 rather than falsely attributed to Chapter 3 |
| 20 | `src/chapters/13.html#ito-formula` | Time-dependent Itô formula |
| 20 | `src/chapters/14.html#picard` and `#localization` | Strong solution and localization |
| 20 | `src/chapters/15.html#ou` | OU dynamics |
| 20 | `src/chapters/18.html#kernels`, `#feller`, `#generator` | Transition kernels, generator, Feller semigroup |
| 20 | `src/chapters/19.html#s1` | Heat-equation convention; **formal validation remains pending** |
| 21 | `src/chapters/10.html#strong-markov` and `#reflection` | Stopping and Brownian hitting tools; Chapter 21 supplies an independent stopped-Brownian derivation where needed |
| 21 | `src/chapters/20.html#ch20-forward`, `#ch20-backward` | Generator and stochastic PDE context, **offline only** |
| 21 | `src/appendices/d.html#extrema` | Classical maximum principle; not invoked to claim new existence |
| 22 | `src/chapters/13.html#ito-formula` | Product and time-dependent Itô formulas |
| 22 | `src/chapters/21.html#ch21-domains` | Stopped verification and boundary data, **offline only** |
| 22 | `src/chapters/19.html#s9` | Exact Brownian Fourier benchmark |

The actual generated new-chapter pages were checked by `tests/batch20_22_structure.py` for consecutive equation tags, duplicate IDs, local/cross-page link targets and figure counts. The verified cross-chapter links in Chapter 22 include `Equation 20.1` and `Theorem 21.6`.

## External source bibliography (verified bibliographically, not exact result locators)

1. **Ioannis Karatzas and Steven E. Shreve**, *Brownian Motion and Stochastic Calculus*, 2nd edition, Springer Graduate Texts in Mathematics 113. Publisher DOI: https://doi.org/10.1007/978-1-4612-0949-2 . Springer explicitly lists the chapter *Brownian Motion and Partial Differential Equations*, pp. 239–280. The chapter scope, edition and pagination are publisher-verified; no precise theorem-to-page proof mapping has been verified.
2. **Lawrence C. Evans**, *An Introduction to Stochastic Differential Equations*, American Mathematical Society, 2013. Book and title confirmed on the author's Berkeley webpage https://math.berkeley.edu/~evans/ , and AMS title record https://doi.org/10.1090/mbk/082 . The historical Chapter 20 audit references the older **lecture notes version 1.2** (distinct from the 2013 book); the current uploaded materials do not contain that PDF. Previously reported exact PDF page numbers are not independently reverified here.
3. **Lawrence C. Evans**, *Partial Differential Equations*, 2nd edition, American Mathematical Society, 2010. Edition confirmed on the author's page https://math.berkeley.edu/~evans/ and publisher-facing bibliographic listings. No exact theorem/page locator for the interval Green formula or the divergence theorem was independently verified.

## Scope of source assurance

The chapter proofs are original internal mathematical derivations, not transcriptions. Bibliographic existence, editions and a broad chapter range have been externally checked. The following remain **open**: authoritative edition-specific external theorem-to-page mapping, independent human mathematical certification, and the Chapter 20 first-pass source's historic page references that cannot be checked from the current uploads. These open items do not convert into false claims of complete source verification.
