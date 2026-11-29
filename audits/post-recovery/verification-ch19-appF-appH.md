# Chapter 19 and Appendices F and H

Separate same-agent source check after the recovery comparison. The source hashes below bind these claims. The independent recovered records remain separately attributable. Exact edition and page mappings remain open.

## Chapter 19

All heat-kernel claims use positive D and positive integer dimension. Positive-time formulas and statements use t > 0 unless a limit or t = 0 is specified.

- **19.1**. Differentiate the Gaussian and sum coordinate second derivatives. Scaling gives unit mass by the Gaussian integral. Dominated convergence after scaling gives the initial point mass in distributions.
- **19.2 and 19.3**. Independent centered Gaussian increments add their covariance matrices. Their sum identifies the convolution almost everywhere, then continuity gives pointwise equality. Absolute integrability for bounded Borel data permits Fubini. The operator identity extends to time zero with the identity convention.
- **19.4**. For bounded continuous data and joint convergence of space and time, Gaussian scaling gives a fixed integrable majorant. A common modulus and Gaussian-tail bound yield uniform convergence when the data are uniformly continuous.
- **19.5**. Brownian motion has the specified Gaussian density at each positive time. Evenness identifies the sign of the convolution displacement, and bounded Borel payoffs are integrable.
- **19.6**. For a bounded classical solution continuous to the initial data, evaluate along Brownian paths in reverse solution time. Stop in a ball and away from time zero for a bounded gradient and square-integrable Itô integral. The PDE cancels drift. Remove the spatial cutoff, then approach time zero by bounded convergence and path continuity. Time zero and the upper time boundary follow from the data and continuity.
- **19.7**. Positive dilation gives the same squared factor for the time derivative and spatial Laplacian and the inverse volume power for the kernel. Brownian scaling follows from continuity and the independent Gaussian increments.
- **19.8**. Add the coordinate variances of the centered scaled Brownian vector. The root-mean-square radius tends to zero as the initial concentrated law is approached.
- **19.9**. For fixed time and bounded continuous test, independent Brownian particles give IID integrable scalar observations, so the strong law identifies the empirical limit. The event can depend on both time and test.
- **19.10**. Induction after scaling gives one inverse power of time per time derivative and one inverse half-power per spatial derivative. Each remaining polynomial times a Gaussian is integrable. The bound permits blow-up at the initial time.
- **19.11**. On compact positive-time cylinders a polynomial times a Gaussian dominates the differentiated kernel. For bounded continuous data, differentiate under the integral and use 19.4 for the initial trace. Positivity and unit mass give boundedness without assuming differentiability of the data.
- **19.12**. Boundedness controls the difference of any two solutions in 19.6. Alternatively a heat-harmonic quadratic barrier dominates it on the lateral boundary of a large ball. The bounded-cylinder maximum principle and removal of the barrier for both signs give uniqueness in the bounded class.
- **19.13**. Combine existence, uniqueness and Brownian representation. Unit mass gives the supremum-norm contraction, including at time zero.
- **19.14**. For positive integer sample size and independent Gaussian draws, bounded Borel data give finite variance and the sample mean has the heat operator as expectation. Cross terms of centered independent samples vanish. At time zero the payoff is deterministic and both error and variance vanish. Seeded runs illustrate ideal sampling.
- **19.15**. For signed integrable data, the absolute double integral equals the input norm by Tonelli and unit mass. Fubini permits the signed calculation. Boundedness of the kernel gives pointwise existence.
- **19.16**. The positive kernel integrates an almost-everywhere nonnegative difference to a pointwise nonnegative result. The convolution exists under both the bounded Borel and integrable alternatives. At zero time almost-everywhere order need not imply pointwise order between representatives.
- **19.17**. Combine the Gaussian supremum with the integral of the absolute data. No corresponding finite estimate at zero time follows for arbitrary integrable data.
- **Disposition.** No correction identified. The generated browser benchmark and source fingerprint can support the pending Chapter 19 validation through the official review workflow.

## Appendix F

- **F.1**. For a fixed Brownian level, invoke the Chapter 11 fixed-level limit and measurable occupation density. The positive-part identity follows from Chapter 13 Tanaka with half the absolute-value coefficient. Gaussian densities, Tonelli and isometry eliminate the level-set integral; time zero has zero Lebesgue time measure.
- **F.2**. For positive total time and a strictly interior split time, fresh increments and reflection show that last-zero survival and the first-maximum comparison each reduce to comparing magnitudes of independent centered normals. Integrating the Gaussian quadrant gives the arctangent and arcsine. Limits exclude endpoint atoms. Countably many rational split times suffice to exclude two distinct maximizers by the continuous law of the independent future maximum.
- **F.3**. The half-line resolvent matches first derivatives at zero, so regularization gives no atom in the second derivative. Dominated convergence off the level and the isometry justify the generalized Itô calculation. Discount at rate at least one makes the infinite-time limit integrable. Scaling, Tonelli and the uniformly convergent geometric series identify all moments of the bounded occupation fraction. Bernstein polynomials and continuous approximations of closed sets determine the law. The zero-parameter case gives constant resolvent one; the endpoint singularities are integrable without endpoint atoms.
- **Disposition.** No correction identified. The figure evaluates the arcsine CDF at selected thresholds with display rounding.

## Appendix H

- **H.1**. The domain is the unsigned 32-bit seed integers. Reduction modulo the fixed power of two determines each next state and the cell midpoint lies strictly inside the unit interval. The contract permits requesting zero draws.
- **H.2**. Induction gives an identical state sequence for each replay. Math.imul retains the low 32 bits and unsigned conversion handles the signed intermediate. The sum is exactly representable and its dyadic cell midpoint takes at most 33 binary digits. For ideal independent uniforms the Box–Muller change of variables yields the correct polar density. Transcendental arithmetic can be platform-sensitive and deterministic replay does not imply independence.
- **H.3**. For independent square-integrable copies and positive integer sample size, centering removes the deterministic-bias cross term and independence removes the distinct-index covariances. Zero variance and sample size one are valid. The root-mean-square arithmetic correction uses an independently established almost-sure bound and the L² triangle inequality. The mixed tolerance requires finite readings.
- **Disposition.** No correction identified. The figure shows the finite deterministic stream; the sample mean is undefined with zero draws and the ideal uniform mean is a fixed reference.

## Source hashes

be83b32cadd91efe5330f6ef3647ae668eb4f13153904544ae2ad86c1ab76916  src/chapters/19.html
9edf559fdd5101ba5e5c23afa0045a824da03409d3c4f21c8ddab86b30c704d4  src/appendices/f.html
f6e51139515ac78864483c8aa5915e3c83002034f8652327df8d004a53c96669  src/appendices/h.html
