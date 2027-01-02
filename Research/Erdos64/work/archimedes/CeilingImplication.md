# The three ceiling ledgers

The common host H is the order-minimal one-defect graph of [DependencyMap](DependencyMap.md). Write \(n=N\), h for its minimum half-balanced separator order, and \(d(H)\le1\). It is 2-connected. With no bivalent it is cubic and, with the tie-break, 3-connected. With a bivalent its neighbors are cubic but arbitrary degrees elsewhere are allowed. The ordinary minimum has order at most \(2N-1\) by identification of the two defect copies. At its possible cutvertex one should work in one-defect lobes or just in H. Connectivity across that ordinary joint is not assumed.

## The closing calculation

Suppose for all candidates beyond a fixed threshold there are at least \(c n^\xi\) endpoint-disjoint crossing requests assignable to actual S sites with load at most \(C n^\theta\), for **one** minimum balanced S and one grouping. The same cost comparison follows from the t-moment bound in [CongestionMoments](CongestionMoments.md). Then
\[
                 h\ge c' n^\omega,\quad
                 \omega=\xi-\theta,\quad c'=c/C
\]
in the first version. If \(\omega>1/2\), choose a fixed \(1-\omega<b<1/2\) with \(b>0\). Taking E as input at b, [the one-descent bound](BridgeTheorems.md#5-a-single-balanced-cut-price-is-equivalent-to-the-primary-target) gives
\[
      h\le (e^\lambda-1)(1+n^{1-b}),\qquad
                         \lambda=\max(4,2C_b).
\]
Consequently n is at most the larger of the threshold and
\[
                \left(2(e^\lambda-1)/c'\right)^{1/(\omega+b-1)} .
\]
This is uniform only if every lower coefficient and the starting threshold are independent of N. Equivalently the physical descent produces an induced test of order more than \(n/2\) with the required small-o damage ratio. Neither argument assumes an endpoint estimate at \(b=1/2\). A single bound \(c'n^{1/2}\) falls short here. At \(\omega>2/3\) the separate [explicit F test](BridgeTheorems.md#6-a-finite-check-using-only-balanced-cuts) works eventually with its logarithmic factor and fully specified constants. A ceiling still requires resolving all orders below it.

## Route A — finite and unrestricted

* [JointMatching](JointMatching.md) gives exact Hall deficiencies, the joint packing and cover, and \(p_1=h\) when all cycles qualify and the two shores each have at least h sites. These are graph theorems. The same full-eligibility choice \(R=n\) has \(\xi=1\) without a path estimate. At \(h\le n/4\) one can group components between \(n/4\) and \(3n/4\) by first taking any component of size at least \(n/4\), or accumulating smaller ones. The larger h case already gives a linear lower bound.
* The trivial linear matching permits load \(O(n)\), so the guaranteed exponent is \(\theta=1\), net zero and deficit \(1/2\). One can bound the best load and moments in terms of h, but a bound depending on the missing lower estimate is not a ceiling. The [mixed core](MixedCore.md) localizes every unsaturated site to genuine two-contact interiors. Use its §§1–2 without any BC premise.
* E and F remain separate written expansion inputs, with their documented local computations. No new unconditional proof of those inputs is claimed. No lower bound beyond the required exponent has been established on this route.

## Route B — guarded path and generator inputs

Use M/cycle_neighborhood.md and M/cycle_reach.md with their guarded dependencies. At \(r=1/2-\delta/16,\ \xi=1/2+\delta/16\), either \(h\ge n^\xi/2\), already sufficient past a fixed threshold by E, or [the matching argument](JointMatching.md#1-do-not-fix-an-orientation-prematurely) supplies at least \(n^\xi/2\) demands at large n. Unrestricted contact choice still allows the trivial \(\theta=\xi\) at this prescribed demand scale, net zero. The [new transition estimate](SeparatorCongestion.md) converts assignment failure into a physical separation outside the saturated set and used endpoints, with only \(O(n^{1/2-3\delta/16+\delta^2/32})\) further sites in the standard regime. That exponent is for an **exceptional cut**, not a congestion bound.

With the additional bounded network test the complete product at M/expander_paired_cores.md yields the pair threshold \(\nu<\delta/8\) from \(\Omega(n^{2\xi})\) distinct requests, allowing common endpoints. M/expander_cycle_cover.md and M/nested_activation.md give still more repetitions using the same physical labels under their extra hypotheses. These are lower bounds on the number of demands, not upper bounds on load. [ScaleOptimization](ScaleOptimization.md) compares the radii. There is no obtained exponent surplus on this route.

## Route C — Broken Chain

In the all-cycle regime [the pocket move](MixedCore.md#4-capacity-is-asymptotically-attained-in-the-broad-regime) gives nearly full load capacity for one minimizing separator at \(K=o(\sqrt h)\), \(h\to\infty\), \(Kh=o(n)\) under BC-STRONG. Fixed K needs only BC-RADIAL under its listed inputs. At \(h\asymp n^\omega\) the net is \(\omega\) at that capacity and the deficit is \(1/2-\omega\). The calculation cannot establish \(\omega>1/2\). At bounded h use the explicit pocket test where it applies or the unit test. The additional detour and price statements carry their own inputs. None yet eliminates a single pair of real labels with many alternative high-ratio passages.

The current mathematical task is the saturated case. The existence of many demands permits neither replacing alternative paths by disjoint interiors nor assigning D different energies to D copies of the same cycle. A contradiction must use an independent consequence of minimum order or physical lengths.

## Convergence and a sufficient local alternative

[PairCongestionMoments](PairCongestionMoments.md) gives \(h\ge c'n^\omega\) with \(\omega=\xi-\nu/2\), \(c'=\sqrt{2c/C}\), when \(D\ge c n^{2\xi}\) and \(\sum m_{xy}^2\le CD n^\nu\) on the retained demands. Thus the same ceiling formula applies with this c' and exponent. At the full scale R equal to n the unrestricted ordinary product is available with no path input. Its adjustable version needs the fixed-k private network test. At M's standard radius the additional adjustable product assumptions are required.

**New sufficient premise using [PairAllocation](PairAllocation.md).** In the true minimum take just its largest component A at one minimum half-balanced S, \(T=N_H(A)\), and the other components behind T. Consider two true terminals x,y in T, an arbitrary union W of the other components seeing x,y, and the exterior \(H-W\). Count \(a_*\) marked A sites individually accessible on x,y paths in this exterior, and \(b_*\) marked sites individually accessible through a member of W with no other label. If for some fixed \(\tau<1\) one proves \(a_*b_*\le C n^\tau\) **for these actual disjoint interiors** whenever both lists count the selected kind of marker, then (2) there gives
\[
                   h\ge \sqrt{8ab/(27 C n^\tau)}
                        \gtrsim n^{1-\tau/2}.
\]
Thus E at any \(b_{\rm exp}\in(\tau/2,1/2)\) yields an absolute ceiling. Here a,b are the two linear original list sizes. It is enough to have the bound for unions produced by the proof, or for witnesses of a fixed positive fraction of the initial linear product with the same avoidance property. One can use the local network input for any **fixed** k first. There is no premise on all vertices in one matching, on routing short cycles, or on the maximum load before the two shores are made compatible. The independent physical upper bound remains open.

Conversely at any fixed \(\epsilon>0\) the E estimate forces, in a surviving large candidate, such a genuinely compatible rectangle with \(a_* b_*\gtrsim_\epsilon n^{1-\epsilon}\) at this pair. The direction is a constraint on the witness. It does not force its impossibility.

## Stronger conditional threshold after Mabel's path-rate update

[M/radial_path_rate §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/radial_path_rate.md#6-concentration-actual-expansion-and-boundary-size) gives the same upper form on arbitrary regions at every fixed \(b<1/(2-\delta)\), using its separate disjoint-path, long-chain arithmetic, majority and finite local inputs. Denote this package E+. Set
\[
          p=1/(1-\delta),\qquad
          \beta=1/(1+p)=(1-\delta)/(2-\delta),\qquad
          \lambda_*=1-2\beta=\delta/(2-\delta)>0 .
\]
The first calculation here now needs \(\omega>\beta\). In particular the sufficient pair threshold rises to
\[
                     \nu<2\xi-2\beta=2\xi-1+\lambda_* .
\]
At full scale a **linear** product cap at one compatible rectangle, in the sense of the quantified upper premise above on the allowed choices, would be enough. So would a cap \(O(n^{1+\epsilon})\) with fixed \(0<\epsilon<\lambda_*\). At the conservative standard scale the new threshold is \(\delta/8+\lambda_*\), with the product assumptions still required there. This is strictly stronger than E and remains a distinct guarded route.

For example apply E+ with \(b=1/2+\lambda_*/4\). Any surviving minimum must have \(h=O(n^{1/2-\lambda_*/4})\). Thus [PairAllocation (2)](PairAllocation.md#3-a-full-simultaneous-choice-at-a-minimum-balanced-separator) forces a **superlinear** truly disjoint-support rectangle at one pair with
\[
        a_* b_*\gtrsim n^{1+\lambda_*/2},\qquad
        \min(a_*,b_*)\gtrsim n^{\lambda_*/2},\quad
        \max(a_*,b_*)\gtrsim n^{1/2+\lambda_*/4}.
\]
These counts apply also to a fixed number of changes with the local network test. Independently [SaturatedPairGeometry §4](SaturatedPairGeometry.md#4-two-simultaneously-large-systems) forces both maxima to exceed \(c_\delta\ln n\) at a common pair with the stated access counts. The two constructions can choose different pairs. No uniform polynomial bound on **the price of an individual marker** was needed.
