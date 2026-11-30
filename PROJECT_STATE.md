# Project state
As of 2026-11-28. Active branch feature/chapter-01; draft PR #2. Baseline before workflow documentation: b0b2e347af782832c5be813a738729e521a35405. Production main must remain untouched.
Implemented: Chapter 1 and Chapter 19; not final publication approval. Chapter 1 expanded proof revision 052608856dd80aa1c98240c4362fc689948703f5 passed CI 46153102897 and preview 46153111213. Later documentation commit b0b2e34 has no verified CI result recorded here. Preview https://chanpiset-dev.github.io/stochastic-analysis-preview/.
Open: exact theorem-level Chapter 1 reference mapping, independent mathematical review, full expanded-proof math checks, hosted browser and physical Safari checks. Node action deprecation warnings nonblocking. Do not mark these closed without evidence.
Active milestone: Part I, chapters 2–6, explicitly authorized 2026-11-28 14:34 UTC. G0 scope approved; G1 drafting next. No production merge or branch restructuring authorized. Internal checkpoints only; no routine individual approvals. Academic source availability and outstanding Chapter 1 issues remain to be checked.
On resume: inspect branch head and actual logs; reconcile this record with repository; read plans/part01.md and plans/chapter02.md. Record task status (planned, authorized, drafting, reviewed, implemented, validated, previewed, approved), commit IDs, test evidence, blockers, next action and approval scope at each checkpoint. Do not infer approval from passing CI.

Autonomous infrastructure checkpoint: task ledger, execution protocol, Codex handoff, technical gate runner and generic browser tests added. CI for this infrastructure revision pending; no new chapter source implemented. Next: Codex preflight and ch01-audit, then approved batch. No persistent agent launched.

Full-textbook infrastructure upgrade: master plans, DAG, ledger and scheduler created. Earlier CI 46155761182 failed; PR preview 46155761218 passed. New infrastructure not yet validated. Appendix build/navigation/browser support remains first infrastructure task. No chapter source changes. Full-textbook execution requires explicit Codex launch; Part I authorization preserved. Next: inspect CI failure, remediate infrastructure, execute dependency ledger. Historical Part I ledger superseded on launch.

2026-11-28 execution checkpoint. The author explicitly launched the full textbook workflow through final preview on feature/chapter-01. Infrastructure changes are locally validated on the published Chapters 1 and 19 and a temporary appendix fixture. The original CI environment's private step log was unavailable. An independent local reproduction found the expanded-math timeout and the deterministic rendering correction passed the development gate. See audits/infrastructure-2026-11-28.md. Next verify remote CI for the checkpoint and run the ledger scheduler. Appendix A manuscript is the first dependent task. No new academic unit has been completed, and the checkpoint does not attest to a hosted preview.

Infrastructure closure: GitHub validation 46158115445 and preview artifact 46158115405 succeeded on `20a24cbfa4f78e77644e1d3228223f57761b4a54`. Infrastructure is complete in the master ledger. The first eligible task is `appA-manuscript`. The hosted preview and production branch were not changed.

Appendix A manuscript checkpoint: `manuscripts/appendix-a.html` contains the original proofs of real completeness, metric compactness criteria, Euclidean compactness and uniform completeness, with tail bounds and worked examples. Versioned references inspected and recorded in SOURCE_LEDGER.md. Independent mathematical review is the next gate. The manuscript is not registered in the published manifest at this checkpoint.

Appendix A review complete. The independent reviewer found no substantive proof defects and identified four minor exposition corrections, which are recorded in audits/appendixA-review.md. Next implement and validate the figures and register Appendix A in the manifest.

Appendix A implementation registered at src/appendices/a.html with two interactive figures and an exact benchmark suite at tests/appendixA.py. The benchmark suite passed at all four required widths. Run the full development gate before completing appA-validate.

Appendix A passed the full local textbook development gate on `f928971` and is complete through its unit validation task. The audit preserves viewport results and screenshots. The next eligible manuscript is Appendix C; Chapter 1's audit is also eligible. The existing source ledger's exact Tao mappings are still open.

Appendix C manuscript drafted and source locators checked. The draft is in manuscripts/appendix-c.html. Next run independent statement-level review, correct findings, implement the Picard figure, and validate. Chapter 1 audit can proceed independently once its required source is available.

Appendix C independent review completed. Endpoint and uniqueness corrections are recorded in audits/appendixC-review.md. The next task is the Picard iteration figure, manifest registration and exact browser benchmarks.

Appendix C is registered and its exact Picard approximation and keyboard tests passed at four widths. Full gate pending. A cross-reference defect identified during Chapter 1 review was fixed with a statement-type collision fixture and preserved Appendix A anchors. Chapter 1's selected Tao edition is still inaccessible from this environment. A separate independent review identified local proof exposition and prerequisite issues that can be corrected while source access remains open.

Chapter 1 manuscript audit and targeted proof clarifications are recorded in audits/chapter01-review.md. The independent reviewer exercised the existing figures on Chromium at four widths. Academic review remains blocked on the author-linked Tao preliminary PDF, which the cloud proxy refuses with 403. Resume by obtaining the exact edition through an authorized source, checking the ledger mappings and running the remaining technical validation. The lemma dependency and source conditions must be preserved when progressing to Chapter 2.

Appendix A remote validation and PR artifact runs 46158817922 (validation) and 46158817893 (artifact) succeeded on `ff2800d`. Appendix C completed the local full development gate on `062e120` with independent proof review, exact Picard benchmarks, and preserved browser evidence. No part milestone is ready for deployment. Once every currently eligible technical check finishes, the only ledger blocker is `ch01-review`. Plans for Chapter 2 and dependent units require this primary-source gate.

The author supplied the preliminary Tao PDF. The independent source audit and printed-page crosswalk close Chapter 1's academic verification gate. The manuscript now references the completed crosswalk. The PDF remains outside the repository.

Chapter 1 completed its full local development gate after the source update. All 31 numerical regressions, browser controls, expanded math and appendix fixture passed. The ledger now admits the Chapter 2 manuscript.

Chapter 2 manuscript is drafted in manuscripts/chapter02.html with exact printed source locators. Independent review and the seven planned figures are next.

Chapter 2 independent review is complete. Proof precision edits and source evidence are recorded in audits/chapter02-review.md. The next eligible task is Chapter 2 implementation and figures.

Chapter 2 is registered and complete through the local development gate. Seven figures and exact area/section benchmarks passed at 1280, 768, 390 and 320 pixels. Source, mathematical and technical evidence is in audits/chapter02-review.md and SOURCE_LEDGER.md. Appendix B is next in ledger order. No part milestone is ready for deployment.

Appendix B manuscript complete through drafting, with pinned reference locators and complete proofs independent of Radon–Nikodym.

Appendix B independent review complete through B.8. Next implement the two norm and projection figures and run the development gate.

Appendix B is registered with integral norm and orthogonal projection figures. The full development gate is running.

Appendix B passed the full development gate, with orthogonality, Pythagorean and integral-norm checks at four widths. Appendix D is next.

Appendix D manuscript drafted with heat, Poisson, uniqueness and Fourier proofs and verified source locators.

Appendix D review is complete. Next register the appendix, implement the sinusoidal heat-mode figure and run the full development gate.

Appendix D is registered and passed the full local development gate with four-width heat-mode benchmarks. Chapter 3 is next in ledger order.

Chapter 3 drafted through Gaussian existence and uniqueness including singular covariance. Source crosswalk recorded. Independent review and figures follow.

Chapter 3 independent review is complete, including the singular Gaussian proof. Next implement joint and marginal distributions and the covariance transformation figure.

Chapter 3 implementation is registered with joint/marginal and Gaussian covariance figures. The four-width figure suite passed after scoping redraws to the plot SVG so MathJax label rendering cannot redirect updates. Full development validation is running. GitHub validation and PR artifact workflows succeeded on Chapter 2 checkpoint c3acf4a and Appendix D checkpoint 5461f9b.

Chapter 3 completed local development validation and unlocked Chapter 4. The audit preserves four-width probability and covariance checks, expanded math, and cross-page anchor evidence.

Chapter 4 manuscript drafted in manuscripts/chapter04.html, including the strong law for integrable variables and a tightness-based proof of the independent CLT. Independent review is next.

Chapter 4 independent review complete. The next eligible task is implementing the coupled sequence, mean variance, and binomial-to-normal figures.

Chapter 4 is registered with coupled dyadic indicators, seeded Bernoulli averages and exact standardized binomial masses. Targeted numerical and keyboard checks passed at four widths; full gate running.

Chapter 4 passed the full local development gate. Its audit preserves exact convergence figure benchmarks, expanded mathematics and cross-page reference checks. Appendix E is next in ledger order; Chapter 5 is independently eligible. No integrated Part I preview has been deployed.

Appendix E manuscript drafted in manuscripts/appendix-e.html through Monte Carlo consistency, uncertainty, bias and midpoint discretization. Independent review follows. Git returned an authentication prompt when pushing the Chapter 4 validation checkpoint. Local branch history contains the validated work.

Appendix E independent mathematical review completed. The Git transport credential prompt cleared. Read access and a fast-forward push were verified on feature/chapter-01, including the Chapter 4 validation and Appendix E manuscript checkpoints. GitHub validation and PR artifact checks passed on the implemented Chapter 4 revision b5c3688.

On November 29 the retained Appendix E full development gate was reconciled with the local implementation. Appendix E is complete through validation. Chapter 5 is next.

Chapter 5 manuscript drafted. The original proofs cover the sigma-finite density theorem, conditioning, conditional Jensen, and the joint-density example. Independent review follows.

Chapter 5 independent proof review complete. Next register the chapter and validate the partition figure against exact weighted means and the tower rule.

Chapter 5 is registered. The weighted partition figure passed four-width exact means, tower identity and keyboard checks. The full development gate is now running.

Chapter 5 passed full development validation and unlocked Chapter 6. Its review audit preserves the exact partition and expanded-math evidence.

Chapter 6 manuscript drafted with discrete optional sampling, maximal inequalities and upcrossing convergence. Sources are pinned in SOURCE_LEDGER.md.

Chapter 6 independent review is complete. Implement and validate the stopped walk and exact maximal bound figure next.

Chapter 6 is registered. Exact walk trajectories, stopped mean, crossing probabilities and Doob bound passed targeted browser tests at four widths. Full gate running.

Chapter 6 passed the full local development gate. Part I is eligible for integrated preview. Coverage and cross-page evidence are in audits/part01-preview.md.

The Part I preview workflow is running on the separate preview repository. It pins source a81558a, whose GitHub development gate passed in run 46213224973. Resume by verifying preview run 46213467211.

Part I preview deployed successfully in Pages run 46213467211 from pinned textbook source a81558a and separate preview commit 2b19e53. The direct hosted route remains unavailable from this environment because of the proxy. Chapter 7 is next.

Chapter 7 draft is in manuscripts/chapter07.html. It covers the discrete law, exact scaled variance, finite-dimensional Gaussian limits and uniform path tightness. Independent review is next.

Chapter 7 independent review completed. The next step is to register the scaling figure and run the development gate.

Chapter 7 is registered. Targeted browser checks passed exact interpolated variance, seeded coordinates and keyboard time-zero reset at four widths. Full development gate running.

Chapter 7 passed the full local development gate. The next eligible manuscript is Chapter 8, the construction of Brownian motion.

Chapter 8 manuscript is drafted in manuscripts/chapter08.html, including extension, continuity, Wiener measure, dyadic refinement, bridge, and functional convergence for symmetric walks. Independent review follows.

Chapter 8 independent review complete. Next register and validate the midpoint construction figure and covariance checks.

Chapter 8 is registered. Targeted dyadic covariance and replay checks passed at four viewport widths. Full development gate running.

Chapter 8 passed the full local development gate and unlocked Chapter 9. Exact Brownian variances and covariance match the dyadic coefficient computations at every tested refinement.

Chapter 9 drafted with scaling, the sharp Hölder threshold, nowhere differentiability, deterministic quadratic variation and infinite total variation.

Chapter 9 independent review complete. Implement the variation-by-mesh figure and validate next.

Chapter 9 registered. Targeted four-width variation tests passed, including analytic mean and variance and nested seeded partitions. Full development gate running. GitHub development and PR artifact workflows passed for Chapter 8 source ec0be41.

Chapter 9 passed the full local development gate and unlocked Chapter 10. Exact analytic and observed variation evidence is in the Chapter 9 audit.

Chapter 10 drafted with usual-filtration strong Markov, reflection and first passage, and dimension-dependent return proofs.

Chapter 10 independent review complete. Next register the first-passage figure and test the reflection CDF.

Chapter 10 is registered. The reflection CDF matched an independent error-function implementation, and the scaling and keyboard checks passed at four widths. Full development gate running.

Chapter 10 passed the full local development gate. Chapter 11 is the next eligible manuscript.

Chapter 11 drafted through Brownian stopping, fixed-level local time and fixed-time occupation density, with a closed form for expected occupation.

Chapter 11 independent review complete. Implement the expected occupation figure and run the full development gate next.

On resume, Chapter 9 and Chapter 10 validation were already checkpointed and pushed. Chapter 11 implementation was recovered from the working tree and matched the retained test snapshot.

Chapter 11 regression completed successfully. Part II is eligible for its integrated preview; use the validated source at 475f4d0.

Part II source CI passed. Preview workflow 46215983463 is running for immutable source 475f4d0 in the designated preview repository.

Part II Pages deployment succeeded in run 46215983463. The immutable source and coverage evidence are recorded in audits/part02-preview.md. Chapter 12 is next.

Chapter 12 drafted through the Itô isometry, continuous extension and locally square-integrable integrands.

Chapter 12 independent review complete. The exact adapted-step isometry figure is next.

Chapter 12 is registered. The exact adapted-step benchmark and time-zero keyboard reset passed at four widths. Full development gate running.

Chapter 12 passed the full local development gate. Chapter 13 is eligible.

Chapter 13 manuscript covers Itô processes, multidimensional Itô formula, products, stochastic exponentials and Tanaka formula.

Chapter 13 independent review complete. The Brownian square correction figure is next.

Chapter 13 is registered. The exact finite-partition identity and keyboard checks passed at four widths. Full development gate running.

Chapter 13 passed the full local development gate. Chapter 14 is eligible.

Chapter 14 drafted through the strong solution construction, pathwise uniqueness, localization, explosion and synchronous coupling.

Chapter 14 independent review and source verification are complete.

Chapter 14 is registered. Exact coupling, second moment, bound and keyboard tests passed at four widths. Full development gate running.

Appendix F manuscript completed on the independent dependency lane during Chapter 14 validation. It derives all three Brownian arcsine laws.

Appendix F independent mathematical review complete. The arcsine CDF figure is next.

Appendix F is registered. Its exact arcsine CDF and keyboard tests passed at four widths. Full development gate running separately from Chapter 14.

Chapter 14 passed the full local development gate. Chapter 15 is eligible.

Chapter 15 drafted through linear SDEs, drifted and geometric Brownian motion, Ornstein–Uhlenbeck and Brownian bridge.

Chapter 15 independent mathematical review complete.

Chapter 15 is registered. Exact OU moments, path grid and keyboard checks passed at four widths. Full development gate running.

Chapter 17 manuscript prepared independently of Chapter 15 validation, as allowed by its prerequisites. It covers Novikov, Girsanov, deterministic shifts and Stratonovich conversion.

Chapter 17 independent mathematical review complete. Its likelihood figure is next.

Appendix F passed the full local development gate.

Chapter 17 is registered. Likelihood quadrature and four-width figure checks passed. Full development gate running.

Chapter 18 drafted through transition kernels, the Feller property, generators and bounded-stop Dynkin identity.

Chapter 18 independent mathematical review complete. The convolution figure is next.

Chapter 18 is registered. Gaussian convolution quadrature, composition and keyboard checks passed at four widths. Full gate pending.

Chapter 15 passed the full local development gate. Chapter 16 is eligible.

Chapter 16 drafted through strong Euler and Milstein rates, a weak Euler rate, stability and the exact OU kernel benchmark.

Chapter 16 independent mathematical review complete.

Chapter 16 is registered. OU kernel quadrature and keyboard checks passed at four widths. A full development gate covers both Chapters 16 and 18.

Chapter 17 passed the full local development gate. Chapters 16 and 18 share the in-progress gate on 72f5f8f.

Chapters 16 and 18 passed the shared full local development gate. The Part III editorial check requires one further regression on the source that will be deployed.

Part III editorial review added visible theorem statements, expandable proofs and comprehension checks to Chapters 14–18. Validate this exact revision before the Pages milestone.

Part III Pages deployment succeeded on source bed364a. Chapters 12–18 and Appendix F passed independent reviews and full local gates. Chapter 19 is the next scheduled audit of the retained heat benchmark.

Chapter 19 retained manuscript audit clarified the radial kernel derivation, the terminal-time verification and dimensions in worked examples. The existing figures remain in place.

Chapter 19 independent proof review and input verification complete. Previously displayed exact sections for two further-reading books remain unverified and are recorded in the source ledger.

Chapter 19 retains the approved figures. The scientific benchmark passed 31 checks in staging. Full development gate running.

Chapter 27 drafted on its independent dependency path. The model and gain classes are purely theoretical.

Chapter 27 independent mathematical review complete. The discounting figure is next.

Chapter 27 is registered. Its discounting identity and keyboard checks passed at four widths. The full development gate shares the validated snapshot with Chapter 19.

## Batch 4 recovery checkpoint

Chapters 28–30 completed targeted academic and technical validation on recovery/academic-audit. The 12-entry ledger proposal awaits independent review. See audits/integration-batch4/REPORT.md and audits/post-recovery/RESUME.md for evidence and the next action.

## Part VI recovery checkpoint

All Batch 4 chapter entries and part6-preview are complete. The unchanged local and hosted gates, public preview and browser evidence are recorded in audits/part6-integration/REPORT.md. Nine integration prerequisites remain. The scheduler selects appG-manuscript for the next authorized batch.

## Batch 5 recovery checkpoint

Appendices G and H completed targeted G1–G4 validation. Eight proposed ledger closures await independent review and approval. The official count remains nine. Applying all eight would leave global-review. See audits/integration-batch5/REPORT.md and audits/post-recovery/RESUME.md.

## Global Batch A checkpoint

The Appendix G and H closures are accepted, and global-review is the only counted integration prerequisite. Chapters 1–10 completed the first editorial and academic refinement batch. See audits/global-review/RESUME.md for coverage, validation, and continuation at Chapter 11.

## Global Batch B checkpoint

Chapters 11–20 completed targeted global review. The coverage matrix and validation evidence are in audits/global-review/. The next authorized scope is Global Batch C, beginning with Chapter 21. The official global-review task is pending.

## Global Batch C checkpoint

Chapters 21–30 completed the targeted academic and technical review. The evidence and coverage matrix are in audits/global-review/. The official task global-review is pending. The next authorized batch begins at Appendix A.
