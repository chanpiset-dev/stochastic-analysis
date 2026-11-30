# Batch P-B checkpoint

Chapters 11–20 were reviewed and revised. The most consequential exposition gaps were the mathematical reasons for particular constructions. The revision derives the time correction caused by right-endpoint weights, explains the complementary estimates that make Picard iteration contractive, gives an operator derivation of weak-error accumulation, and computes the finite-sample variance that separates empirical particle behavior from the exact law. The exercise of comparing numbered result text verified 57 results and their proof text against the accepted academic baseline. [Chapter findings and examples](CHAPTERS.md)

| Figures | Playback disposition |
| --- | --- |
| 11.1, 12.1, 13.1, 14.1, 15.1, 17.1 | Automatic time playback using the shared scheduler. Existing controls, seeded paths and mathematical readouts are retained. |
| 16.1, 18.1 | Static parameter explorations. The first compares step sizes at one fixed horizon. The second compares one-step and two-step evolution at independently chosen durations. |
| Chapter 19 kernel, particles, smooth and mc | Existing time play, pause and reset retained, with reduced-motion handling and keyboard focus improvements. Numerical code and control limits are unchanged. |
| 20.1 | Existing density and current Play/Pause toggle preserved and placed under the shared scheduler. |
| 20.2 | Added automatic time playback on the two sides of the duality identity, with independent manual frequency selection. |

The [P1–P13 coverage matrix](../coverage.json) now records Chapters 1–20. The [inventory](../simulation-inventory.json) contains 14 validated Chapter 11–20 entries. Later manuscripts remain pending. Historical P-A evidence is bound to its original commit.

The final build and all nine chapter-specific tests passed. The existing Chapter 19 generated-reader suite and approved Chapter 19 and 20 routed regressions also passed. The numerical suite passed all 31 checks. The routed reader passed 40 chapter and viewport combinations at 1280, 768, 390 and 320 px. It compared 1,263 expressions with source, checked 47 equation tags and 106 internal link occurrences, and opened proofs by keyboard. No raw TeX, browser errors or page overflow were detected. [Routed results](reader.json)

The controlled-clock playback suite passed 44 figure and viewport combinations, including scheduler handoff between the two Chapter 20 figures. The existing Figure 20.1 toggle passed its four separate routed checks. The P-A playback regression passed all 16 cases. [Playback log](playback.log)

The official scheduler still selects global-review, pending. No production, deployment or gate changes were made. Physical-device, hosted, and whole-book development validation remain open. The next unit is Chapter 21, Elliptic Boundary Problems, in Batch P-C. [Continuation instructions](../RESUME.md)
