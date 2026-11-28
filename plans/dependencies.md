# Global dependency graph
Edges point from prerequisite to dependent. Appendix prerequisites may be developed before their printed location. Chapter 7 introduces scaling; full Donsker proof belongs to 8. No forward proof dependency without established supporting lemma.

```mermaid
graph TD
appA["A: Real analysis"]
appB["B: Functional analysis"]
ch02 --> appB
appA --> appB
appC["C: ODE"]
appA --> appC
appD["D: PDE"]
appA --> appD
ch02 --> appD
appE["E: Numerical analysis"]
ch03 --> appE
ch04 --> appE
ch01["1: Measure theory"]
appA --> ch01
ch02["2: Lebesgue integration"]
ch01 --> ch02
ch03["3: Probability spaces"]
ch02 --> ch03
ch04["4: Convergence"]
ch03 --> ch04
ch05["5: Conditional expectation"]
ch03 --> ch05
ch04 --> ch05
appB --> ch05
ch06["6: Processes and martingales"]
ch04 --> ch06
ch05 --> ch06
ch07["7: Random walks"]
ch06 --> ch07
ch08["8: Brownian construction"]
ch07 --> ch08
appA --> ch08
ch09["9: Path regularity"]
ch08 --> ch09
ch10["10: Markov properties"]
ch08 --> ch10
ch09 --> ch10
ch11["11: Brownian martingales"]
ch06 --> ch11
ch10 --> ch11
ch12["12: Stochastic integration"]
appB --> ch12
ch11 --> ch12
ch13["13: Ito formula"]
ch12 --> ch13
ch09 --> ch13
ch14["14: SDE theory"]
ch13 --> ch14
appC --> ch14
ch15["15: Classical SDEs"]
ch14 --> ch15
ch16["16: Numerical SDEs"]
ch15 --> ch16
appE --> ch16
ch17["17: Measure changes"]
ch13 --> ch17
ch14 --> ch17
ch18["18: Markov semigroups"]
ch14 --> ch18
ch10 --> ch18
appB --> ch18
ch19["19: Heat equation"]
ch18 --> ch19
appD --> ch19
ch20["20: Kolmogorov equations"]
ch19 --> ch20
ch21["21: Elliptic boundary problems"]
ch20 --> ch21
ch10 --> ch21
ch22["22: Feynman–Kac"]
ch21 --> ch22
ch13 --> ch22
ch23["23: Statistical physics"]
ch20 --> ch23
ch16 --> ch23
ch24["24: Random transitions"]
ch23 --> ch24
ch21 --> ch24
ch25["25: Population biology"]
ch14 --> ch25
ch20 --> ch25
ch26["26: Biological transport"]
ch25 --> ch26
ch22 --> ch26
ch27["27: Market models (abstract theory)"]
ch15 --> ch27
ch17 --> ch27
ch28["28: Arbitrage and replication (theory)"]
ch27 --> ch28
ch29["29: Black–Scholes theory"]
ch28 --> ch29
ch22 --> ch29
ch30["30: Advanced pricing and limitations"]
ch29 --> ch30
ch16 --> ch30
appF["F: Advanced Brownian motion"]
ch11 --> appF
ch13 --> appF
appG["G: Notation"]
ch30 --> appG
ch26 --> appG
appF --> appG
appH["H: Algorithms and reproducibility"]
ch30 --> appH
ch26 --> appH
appE --> appH
```
