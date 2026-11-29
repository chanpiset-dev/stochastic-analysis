# Independent academic review of Chapters 4–11

This review reconstructs the formal arguments, with particular attention to measurability, independence, filtration hypotheses, stopping-time restrictions, and exceptional sets. The reference table identifies the exact source bytes. The figure-script hashes record the associated sources. Figure geometry and browser-gate execution were outside this review. The findings support the arguments below within their stated scope.

## Source fingerprints

| Chapter | Manuscript SHA-256 | Figure source SHA-256 |
| --- | --- | --- |
| 04 | 2358ff50988d18fa176506b7cb83511444ea3450c92a8d0de88958d2630d73a4 | 7451355ff9ed39f53e6a15d27593f9c5a37146874a786a252734b4914cd9817d |
| 05 | dab88e21e75ba92220d89781011f67f749bc20224a9297b478b4115b442a45c5 | 0fef40d036f439868cccd7c595a57610c89061ff0f3ae10d8c9e0fcc90791c5a |
| 06 | 4c2a14f6c6b7b39dba500e2fe175d85563b67b0d87ec46a0476f4413c90140a2 | e6581aad66c61f93b5930d4e35c63b52fea8e2596a73a7fe4c2d8d034a925500 |
| 07 | 75090c585bc86c1547198bd9b8ccb454da73300c619d9dccdb7e071e8f82f3b0 | 1ce87220d4dae9c1e357f452b8aac3b0c259b4f024b408ea774149c5568a780c |
| 08 | a1c9c95e987003bc78237b6c3abfb3ad7ebf7d09673d22406332af3bcd2f6ec5 | 0457b3f9d4ab6c32e67d1fe950e73fde29b6ee3a32c56664abfe7a23e498364f |
| 09 | 5288f2cdedd320c2cad172bd68998795b791ed88cc9b8b0ac438ef087b70691e | 723affc86d3bee84289b4e5d096e81aff68922b7a8bcd5ab164298de8f1b64c0 |
| 10 | 5f4a3313d50551dd5918014ae8b60d5e580ab9c49dd93018dca8e23183611025 | ceb238142eaae29589898500c2ec9918c48bee481e7d60cf194f6fa1b80b4021 |
| 11 | a4fe82abbca40b83cb4a455c0f2925b419f2bf92a5480d1d06e9b9e8624a6b57 | 890fbb76d2a69ba515702d7a3f4660e857ca64856ee720592abeda34deaa8173 |

Chapter numbers identify src/chapters/NN.html and assets/chapterNN.js. Line numbers below refer to the manuscript at the listed fingerprint.

## Chapter 4

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 4.1–4.2, 4–14 | The pathwise, probability, and moment comparisons use common outcome spaces. Laws may live on different spaces. Dominated convergence handles indicators for almost sure convergence, and Markov applies to the \(p\)th power for norm convergence. Both comparison events in (4.1) retain their weak CDF inequalities at threshold equality. Continuity of the limiting CDF at the target threshold handles the outer limit. |
| 4.3, 20–21 | Countable subadditivity gives the summable case. In the divergent case, finite-family independence gives complement independence by Theorem 3.8 on the generating families containing the sure event. The finite product bound and continuity from above give zero probability for each infinite avoidance event. |
| 4.4, 22–23 | Inside every subsequence, choose an increasing selection with summable probability of errors beyond \(2^{-k}\). Result 4.3 establishes the pathwise limit. Failure of probability convergence produces a fixed tolerance and positive lower probability bound along an entire subsequence, incompatible with any almost surely convergent further subsequence by 4.2. |
| 4.5–4.6, 25–27 | The uniform tail condition bounds expectations and permits Fatou along an almost surely converging subsequence. Clipping is \(1\)-Lipschitz and bounded, so probability convergence gives mean convergence of the clipped variables at fixed cutoff. Integrable tails permit removal of the cutoff. The converse controls the excess using the \(L^1\) error and the limiting variable's tail, with finitely many early terms controlled individually. |
| 4.7, 30–32 | The first-crossing partition is measurable with respect to observations through the crossing index. The remaining centered sum is independent of that initial block via the rectangle generator. The mixed term vanishes by factorization and square integrability, including at the terminal crossing where the remaining sum is zero. |
| 4.8, 33–34 | The integrable tail bound justifies replacing only finitely many terms almost surely by 4.3. Identical distribution justifies using \(X_1\) for the tail series and means. The pointwise variance-series majorant \(2r\) holds at \(r=0,1\) and throughout each range. Result 4.7 and summability make the centered weighted sums Cauchy almost surely. Summation by parts recovers the sample mean. Variance cancellation uses only the extra finite variance hypothesis. |
| 4.9, 39–40 | CDF jumps are countable. Half-open intervals ending at continuity points recover bounded continuous tests using compact uniform continuity and the tail bounds. For tight laws, diagonal limits on rationals give a monotone envelope with the stated endpoint limits and right continuity. The rational sandwich establishes CDF convergence at the new CDF's continuity points. |
| 4.10, 41–47 | The first absolute Gaussian moment permits differentiation. Integration by parts has vanishing Gaussian boundary term. The Fourier sign in (4.3) yields the positive-sign characteristic function in (4.4) after translation. Fubini follows from the integrable Gaussian multiplier. Letting the smoothing width shrink identifies both CDFs at their common continuity points and then everywhere by right continuity. |
| 4.11, 50–55 | The quadratic Taylor remainder is bounded on the real line and vanishes at zero. An integrable square supplies domination. Independence gives the product for the characteristic function and unit variance gives tightness. Results 4.9–4.10 identify every subsequential limit, and the zero-variance case is handled separately. |

## Chapter 5

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 5.1, 4–11 | For finite measures, \(\nu\le\rho\) makes the integral functional well-defined on \(L^2(\rho)\) and Hölder gives continuity. Appendix B applies to this real Hilbert space. Indicators identify the densities of \(\nu\) and \(\mu\) relative to \(\rho\). Inverse-integer sublevel tests handle positivity, and absolute continuity eliminates the \(k=1\) exceptional event for both measures before division. The common finite partition supports gluing and local uniqueness in the sigma-finite case. Zero measures cause no division problem. |
| 5.2, 13–16 | An integrable signed variable supplies two finite positive measures on \(\mathcal G\). The union of their \(\mathcal G\)-measurable exceptional null sets permits subtraction without any completeness assumption. Integral testing on sign sublevel sets gives uniqueness among integrable \(\mathcal G\)-measurable versions. |
| 5.3, 17–19 | The integral test yields linearity and order. Every \(\mathcal H\)-event is a \(\mathcal G\)-event, so the nested expectations have the same integrals there. |
| 5.4, 20–21 | The statement assumes \(X\) integrable and, for unbounded \(V\), \(VX\) integrable. Intersecting test events with simple-factor atoms gives the first case. In the general case truncate the absolute factor and use monotone convergence to dominate the right integrand by an integrable quantity. Signed clipping then has domination on both sides. |
| 5.5, 24–25 | Convexity on the full line supplies finite supporting slopes at each rational. Compact-interval secant bounds give continuity and local slope control. The supremum of the rational supports recovers the function. A countable union of exceptional events permits the conditional inequality. The lower affine support and upper conditional expectation also imply integrability of the convex function evaluated at the conditional mean. |
| 5.6, 26–29 | The event identity extends to simple pairs by finite linear combinations and to bounded variables, one measurable for each sigma-algebra, by uniform approximation and order. Countably many approximants suffice for each pair, so the passage to a joint full-probability event is valid. Testing indicators gives the converse. |
| 5.7, 36–40 | The Borel density under product Lebesgue measure gives Borel section integrals by Tonelli. Integrability gives almost-everywhere absolute convergence. Where \(q=0\) the nonnegative density section vanishes almost everywhere. Assigning zero outside the valid ratio region yields a measurable integrable version and the integral test on Borel inverse images. The unit-triangle example has marginal \(2u\) and mean \(u/2\), with the endpoint assignment immaterial. |
| 5.8, 41 | Adaptedness is a deterministic-time measurability requirement. Joint time-outcome measurability requires a further path or process argument. |

The nested partitions at lines 31–35 give cell means \(4/3\) and \(44/7\) with masses \(3/10\) and \(7/10\). Their weighted sum is \(24/5\). This matches the interpretation of the tower rule and the partition data.

## Chapter 6

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 6.1–6.2, 4–8 | Product measurability gives finite-dimensional distributions. Repeated times duplicate coordinates of the corresponding distinct-time law. All three martingale definitions require adaptedness and integrability at each time. Conditional comparisons are pairwise in deterministic times. |
| 6.3, 9–11 | The tower rule iterates one-step tests. Bounded preceding-time factors preserve adaptation and finite-horizon integrability. The conditional pull-out rule establishes the martingale case and its order version uses nonnegative factors. The independent fair sign examples have the stated conditional first, second, and exponential moments. |
| 6.4, 14 | The stopping-time test implies measurability and the stopped event family is a sigma-algebra by intersecting each operation with the cutoff event. The infinite value is allowed. |
| 6.5, 15–22 | The increment indicator is measurable at the previous time even for an infinite stop. For bounded sampling the stopped values are integrable by a finite sum. The event test for \(M_S\) is a finite union over possible values of \(S\). The integrands in (6.2) use past-measurable coefficients; take conditional means and use the integral test and inverse-integer comparison. |
| 6.6, 25–32 | First crossings can occur at time zero and each event belongs to the filtration at the crossing index. For the strong bound, cut off before using Hölder and integrate \(\lambda^{p-2}\) near zero with \(p>1\). The zero truncation norm case needs no division. Absolute values of martingales qualify by conditional Jensen. |
| 6.7, 40–42 | The positive part is an integrable submartingale by conditional Jensen and monotonicity. The indicator of an unmatched start is predictable. Completed stretches earn at least the width, the unfinished stretch starts at zero and is nonnegative, and the complementary sum has nonnegative expectation. |
| 6.8, 43–44 | Monotone convergence yields finite counts for each rational band, and countability handles all simultaneously. Different extended upper and lower limits force infinitely many crossings of one rational band. Fatou for the absolute values then excludes both infinite limits. Result 4.6 gives convergence in mean under uniform integrability. |

At lines 45–46 the first-head example makes \(M_\tau=-1\) almost surely and each truncated expectation zero. The quantity \(2^n\mathbf 1_{A_n}\) is the absolute error at the truncated stop, so its expectation is one for every \(n\), including \(n=0\).

## Chapter 7

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 7.1–7.2, 4–8 | The half-open digit intervals handle dyadic boundaries. Summing over unspecified digits proves finite-family independence. Finite block grouping uses the rectangle generator, and binomial counting, mean and covariance hold also for a zero-length block or \(k=0\). |
| 7.3, 11–14 | The strict finite-index split makes \(S_k\) independent of \(\xi_{k+1}\). With \(r=0\) the variance is exactly the grid time. The defect \(r(1-r)/n\) is nonnegative and bounded by \(1/(4n)\). |
| 7.4, 15–16 | Distinct positive times make each block length tend to infinity with positive limiting proportion. Scalar CLT applies to each block. Coupling through independent uniforms and generalized inverses proves joint convergence through strict bracketing at a continuous strictly increasing normal CDF. Boundedness off a large cube and uniform continuity inside justify the interpolation perturbation. Zero and repeated coordinates follow by deterministic mapping. |
| 7.5–7.7, 24–28 | The laws live on the uniform Borel path space. A finite collection of signs produces finitely many measurable path values. Intersections with cells give valid weights including partial edge cells. Independent mean-zero signs leave only even powers in the fourth moment. The dyadic event is a countable intersection. One adjacent coarse increment and two geometric tails give a uniform modulus. Diagonal subsequence extraction and completeness give compactness by Appendix A. |

## Chapter 8

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 8.1, 4–5 | Independent Gaussian increment factors realize the minimum kernel. A zero-time coordinate has zero variance and is allowed. Projection remains Gaussian, with restricted mean and covariance determining its law by 3.12. |
| 8.2, 6–9 | Finite Euclidean Borel measures are regular by approximation of open sets and a complement/union closure argument. Consistency gives a well-defined cylinder algebra measure. For the descending sequence in the proof, only countably many coordinates occur. Compact base losses sum to less than the common mass lower bound. A diagonal sequence of points has a coordinatewise limit satisfying every chosen closed base. This gives continuity at the empty set, countable additivity on the algebra, and extension by Theorem 1.8. |
| 8.3, 12–13 | Positive \(p,\beta\) allow a strictly positive dyadic exponent below \(\beta/p\). The increment events are countable and summable. Dyadic chaining uses finite chains before extending. Every fixed-time extension value is a measurable limit. Agreement with the given variable follows from convergence in probability to both candidates. No common null set for agreement at all times is inferred from the modification definition. |
| 8.4, 14–15 | The fourth moment follows from integration by parts and the second moment in 3.11. Independent increment laws survive a finite collection of fixed-time modifications. Matching on rational overlaps and continuity yield one pasted continuous process, including the required zero start. Countably many evaluation times suffice for norm balls, and separability supplies a countable topological base on each compact interval. |
| 8.5, 18–19 | The half-increments are independent with equal variances, so their difference and sum have zero covariance. Joint Gaussianity and 3.13 give independence. Across intervals, disjoint blocks give joint independence of innovations and grid increments. The induction applies to every finite grid. |
| 8.6, 26–27 | The bridge is a continuous linear adjustment with zero endpoint values and zero cross-covariance with the removed endpoint. Joint Gaussianity gives independence in each finite vector, and the cylinder generator extends it to the path. |
| 8.7, 30–31 | All scaled paths start at zero and share the compact containment of 7.7. Brownian increments satisfy the same bound. On the common compact set, grid interpolation converges uniformly by finite covers and contraction. A compact subsequence argument transfers uniformity to bounded continuous tests. At each fixed grid, 7.4 supplies convergence. |

## Chapter 9

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 9.1–9.2, 4–8 | The scaling uses positive \(c\), preserves continuity and independent increments, and gives the required variance. The path law follows from 8.4. The Hölder constant can be zero. |
| 9.3, 9–11 | An exponent below one half admits the required moment so that dyadic probabilities are summable. Scaling covers integer horizons, and a countable sequence of larger exponents covers all lower exponents. For the endpoint an independent uniform partition gives a probability tending to zero at each fixed bound, then use rational subintervals and integer bounds. The Hölder event is measurable through countable dense time pairs. |
| 9.4, 14–15 | Every finite right derivative at a point implies three successive short increments of order \(\delta\) eventually, also if the point lies on a grid or at the nominal horizon. Bounded normal density and independence give order \(\delta^{3/2}\) per candidate position and order \(\sqrt\delta\) after the union bound. Countable horizons and derivative bounds give the simultaneous path statement. |
| 9.5, 18–22 | The partition is deterministic. Gaussian fourth moments and independent increments yield the variance. The summable-mesh assertion correctly permits a separate exceptional set for each fixed sequence and uses a countable positive tolerance family. |
| 9.6, 23–24 | Use positive-length rational intervals and one countable full-measure event. A finite-variation continuous path would have squared sums bounded by its variation times the largest increment, which tends to zero, contradicting the positive interval length. |

## Chapter 10

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 10.1–10.2, 4–6 | Independence holds on disjoint increment blocks for the raw past and extends to the generated sigma-algebras by Chapter 3 and the path description in 8.4. Adjoining all global null events preserves factorization by replacement modulo null sets. For the right-limit past, deterministic shifts down to the reference time and bounded continuous tests pass by continuity and domination. Closed-set approximations and cylinders recover measurable tests. |
| 10.3, 9–11 | The dyadic ceiling has countable range and \(A\cap\{S_m=r\}\) belongs to \(\mathcal F_r\), including at \(r=0\). The a.s.-finite case follows by deterministic factorization and limits of continuous tests. For the infinite case \(A\cap\{S\le n\}\) passes the stopped-sigma-algebra test for \(S\wedge n\), and increasing limits give the restricted identity. The stopped value is measurable on each bounded cutoff and joint evaluation of continuous paths is continuous on finite times. |
| 10.4, 14–19 | Continuity makes the maximum measurable by dense evaluations and gives the first-hit event. Positive barrier and positive fixed time allow use of the normal density to discard an exact deterministic-time hit. The independent future path at a positive random lag has the required conditional half-probability by product integration. The differentiated CDF and divergent tail integral have the stated limits. |
| 10.5, 27–30 | In dimension one continuity and countably many integer hits give arbitrarily late returns. In dimension two the moment bounds provide a lower bound independent of the start even though how large the time must be can depend on the start. The infinite occupation probability is Borel by the path integral. Conditional expectations at integers converge to the event indicator by the increasing sigma-algebras and the integral test. In dimension at least three the occupation expectation is finite and the spaced entrance times are stopping times. A coordinate maximal estimate and strong Markov factorization give a uniform lower probability for occupation in disjoint post-entry intervals. Countability gives the simultaneous conclusion over balls. |
| 10.6, 31–32 | A nonzero deterministic start yields an integrable upper heat bound near zero up to a finite time. On a completed hit, the strong Markov lower bound has the divergent factor \(\int_{r^2}^1 t^{-d/2}\,dt\). The hit probability thus vanishes for every finite horizon in \(d\ge2\). Starting at the point, the positive rational-time positions have densities, and a Borel finite-horizon hitting event supports conditioning at each such time. |

The corrected wording at line 30 expressly includes a hit at \(V\). This matches the rational criterion with \(r\ge V\). If \(X_V\) is already in the closed ball on \(V<t\), rational times can approach \(V\) from above with distances tending to zero. In the reverse direction, compactness yields a time in \([V,q]\), allows equality at \(V\), and gives membership by closedness. If \(V=\infty\) the criterion has no admissible rational \(r\). Right continuity gives the stopping-time test with a weak deterministic cutoff.

## Chapter 11

| Result and line | Hypotheses, dependencies, and adversarial checks |
| --- | --- |
| 11.1, 4–7 | The usual filtration and 10.2 give future independence. Gaussian moments and the moment generating function give the stated corrections and integrability. The cubic expansion uses the vanishing odd centered moments. Unbounded factors have enough moments for the integral test. |
| 11.2, 10–12 | Up-round both bounded times to preserve their order and the discrete stopped-event criterion. Continuity and an integrable supremum over the enlarged horizon give dominated convergence. Finite dyadic approximations on a bounded cutoff give measurability at the original stop. Reflection and Gaussian tails give all needed supremum moments and exponential moments, with \(T=0\) covered by the initial condition. The unbounded-stop paragraph adds uniform integrability before passing to the limit. |
| 11.3, 15–20 | Continuous path evaluation gives joint measurability in time and outcome. Countable additivity follows from integration in time. Tonelli gives the expected measure. Integration by parts for (11.3) and the substitution \(v=a/\sqrt{s}\) give the two Gaussian-tail terms with the stated signs. Time zero is assigned zero occupation. |
| 11.4, 21–23 | For each fixed level and time, mixed second moments use the joint Gaussian density and an integrable ordered-time kernel. All mixed moments converge to the same limit, giving Cauchy convergence in the complete \(L^2\) space. For each fixed level the fourth moment of time increments is bounded by \(C(t-s)^2\), first uniformly for approximations, then by Fatou after subsequence selection. Result 8.3 supplies a time-continuous modification. Adaptation persists under the completed filtration because each fixed-time occupation average uses only the path through that time. Countably many rational comparisons plus continuity preserve monotonicity and nonnegativity. |
| 11.5, 24–27 | The level-uniform second moment yields a product-\(L^2\) class on bounded level intervals. Summable subsequence errors identify this class with the outcome-\(L^2\) limit at almost every level. The proof constructs a joint version for fixed time. Compactly supported continuous tests give the occupation identity, followed by countable interval approximations and equality of finite measures to reach every nonnegative Borel test on one event. |

The corrected caption at line 33 identifies \(a\) as the half-width and \(2a\) as the full width, agreeing with (11.2) and the factor observed divided by \(2a\) in assets/chapter11.js. The words “grid estimate” correctly restrict the observation to the fixed seeded left-endpoint estimate. The convergence statement at line 34 uses the normal density at positive deterministic times and Tonelli to make the boundary-time set Lebesgue-null almost surely.

## Disposition

The two wording findings are resolved in the source versions listed above. This pass found no substantive defect in the formal arguments reviewed. Browser behavior and release gates are recorded separately.
