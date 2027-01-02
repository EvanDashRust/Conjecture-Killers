# Terminal mass and the degree of a single receiver inside one metric bag

2 January 2027 UTC. This implication uses the [timed linkage conclusion](timed_linkage.md#1-result) as an **explicit input**. In any version where it requires a degree hypothesis, the same hypothesis applies here. We record also a direct concentration conclusion involving the maximum degree, independently of any order-versus-width rate. The terminal count in the short support argument can be the entire size of the bag witness, even though a treewidth guarantee inside that support alone may lose logarithms.

## 1. The short linkage input

Let X be simple, 2-connected and dyadic-free of order \(n\le2N\), with at most one site below degree three and the numerical comparison strict below N. Use subpower bisection and short generation in X as in [port pressure](expander_port_pressure.md#3-a-compact-support-or-a-fan-at-one-site). Suppose H is any subgraph of X with \(w(H)\ge n^\beta\), fixed \(\beta>0\). Take \(h\asymp w(H)\) terminals A in the [one metric bag](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag). We require the following:

* For all disjoint sets of j terminals each, \(1\le j\le h/2\), there are at least \(c j\) disjoint simple paths in X between them, each of price at most \(D=n^{o(1)}\), at fixed \(c>0\).

Indeed these sets have a linkage of size j in H even before the price restriction. Any deletion of fewer than j sites leaves each set meeting the same giant since at most that many terminals are missed. Thus the timed conclusion at any fixed positive fraction gives the input, reducing c to absorb rounding. At bounded j with rounded size zero, one shortest path suffices by the bag diameter, reducing c again if necessary. No deletion is made before applying the timed conclusion.
## 2. Quadratic rather than cubic logarithms in the mixing loss

Let \(L=\lceil\log_2(2h)\rceil\). Apply the [terminal averaging construction](expander_terminal_support.md#1-a-single-support), starting with the h coordinate vectors. In one step average both vectors at every matched pair simultaneously. Use no more than \(O_c(L^2)\) steps. The following choice of the sets to be matched gives this improvement.

After subtracting the common mean and normalizing the sum of squared norms to one, let the current vectors be \(u_i\). If all agree there is nothing to do. Put \(e_i=\|u_i\|^2\), and call an index heavy at \(e_i>16/h\). We claim that one can drop the original sum of squared deviations by a fraction at least \(c'/L\), fixed \(c'>0\). In the normalization the drop is half the sum of \(\|u_i-u_j\|^2\) on matched pairs.

If the heavy indices carry at least half the energy, sort them in decreasing order. Some j has
\[
                          je_j\ge 1/(2(1+\ln h))
\]
by summing the harmonic bound otherwise. Match the first j indices toward any j with \(e_i\le2/h\), using the hypothesis of §1. There are at least \(h/2\) available, while \(j\le h/16\). Every cross pair has squared distance at least \(e_j/4\) by the difference of norms.

Otherwise on the other \(a\ge15h/16\) sites the energy exceeds \(1/2\), and
\[
       \left\|\sum_{\rm other} u_i\right\|^2\le h/32
\]
since the missing sum is its negative. Subtract the mean of these a sites. The energy still exceeds \(1/3\), and every resulting squared norm is at most \(40/h\) by the triangle inequality. Renormalize these a vectors to total energy one. The squared norms now are at most \(120/a\).

Use [the fourth moment and median projection](expander_balanced_paths.md#2-a-separated-pair-of-large-sets) at this larger fixed cap. More explicitly the expected sum of fourth powers is at most \(360/a\), so bounds \(11520/a\) before and \(276480/a\) after subtracting the median suffice. The square sum before centering can still be at least \(1/2\) and the pairwise projection loss at most \(16L\). The indices with centered absolute projection at least \(1/(2\sqrt a)\) carry at least \(1/4\) of square sum. By Cauchy–Schwarz there are at least \(a/(16\cdot276480)\) such indices; match the larger strict side of this list against the opposite closed median side using equal set sizes. A constant times h paths are supplied. Each original normalized squared distance is at least \(1/(192aL)\) by restoring the last energy factor. This proves the same drop in both cases.

The initial sum of squared deviations was below h, so \(O_c(L^2)\) steps suffice to put all entries within \(h^{-2}\) of \(1/h\). Take U induced in X on the union of these paths and A. It has order \(O_c(hDL^2)=h^{1+o(1)}\). It lies inside the D-neighborhood of A, and A itself has subpower X-diameter. In the walk interpretation each pair moves half the mass at either endpoint along its chosen path. Any physical site sees at most two mass per step, even including its own stationary mass at a terminal. Thus deleting d physical sites in U affects \(O_c(dL^2)\) total expected mass over all origins. If \(d\le c'' h/L^2\) with \(c''\) sufficiently small there is a component containing all but
\[
                                  O_c(dL^2)                       \tag{1}
\]
terminals. Indeed if none has a majority then at least \(h/3\) total mass pays for the deletion by comparing the final near-uniform coordinates with the origin components. Once there is a majority, each terminal outside it has at least \(1/3\) final mass in it. This argument includes deleted origins.
## 3. The receiver

Assume the geometric, arithmetic, private and wave inputs of [the activated terminal fan](radial_terminal_fan.md#1-result-and-scales). With \(p=|U|\) the support of §2 meets the hypotheses at the original parameter h, since \(p=h^{1+o(1)}\). Take fixed \(0<\xi<1/4\). In particular \(p\le h^{1+\xi/100}\) eventually. Here it matters that we do not replace h by a bound on \(w(U)\).

In the [terminal stabilization](expander_terminal_trials.md#1-input-and-working-domains), use \(B=C_0L^2\) as the actual terminal expansion loss at the pruning steps. Its starting inequality follows from (1). All subsequent estimates written with \(O(L^3)\) remain true. The same expansion accounting gives the more precise statement that after d further deletions up to \(c_1h/L^2\) the majority in a pruned graph misses at most \(O_c(dL^2)\) of its current terminals. In particular every **fresh** trial of the preliminary activated-arm phase can retain this sharper bound. The optional openings for the later subgroup phase are unchanged, with the old witness conditions there. The explicit reservations and cleaning budgets do not increase.

Consequently in [the fresh cycle proof](expander_terminal_trials.md#3-a-fresh-cycle-and-a-short-tree-of-prescribed-capacity) take \(c_2h/L^2\) for the threshold of the deletions before finding a hitting path. The projected giants are nonempty, connected and pairwise intersecting exactly as there, using the sharper bound for two simultaneous lists and that any part cut off by at most two sites has at most \(O_c(L^2)\) terminals. Thus the same proof gives \(\Omega_c(h/L^2)\) linked anchors on one genuine cycle. Every tree for the later operations may still use the original weaker rank estimates.

Write s now for the stabilized divisor. A bounded s is excluded by [the bounded-divisor wave](width_wave.md#3-a-bounded-private-change-cannot-be-reached) since h is polynomial in n and there is at least one seed block. Its argument needs the bounded s, without an a priori constant upper bound on \(p/h\). Thus \(s\to\infty\), while
\[
                       s\ll pL^3/h=h^{o(1)} .
\]
The [available matching](radial_terminal_fan.md#4-later-trials-and-actual-availability-of-the-arms) in each fresh trial now has \(\Omega_c(h/L^2)\) links by the improved cycle count. Each discard of \(o(h/L^3)\) there stays smaller still. The same service statement applies because the chosen passages have at least this many distinct positions and all terms in (3) there are \(o(h/L^3)\). In the [stopped family](radial_terminal_fan.md#5-a-logarithmic-number-of-labels) a fixed positive fraction of the positions per passage receive adjustable arms to a set Z of \(O(\ln(2s))\) actual sites.

Taking one option per such link and one common end by counting, for any fixed k the bound is
\[
 \boxed{\quad
   \deg_X y\ \gtrsim_{c,k}\ \frac{h}{L^2\ln(2s)}
                =\omega_{c,k}\big(h/L^3\big)
          \quad\text{at one real }y .\quad}                     \tag{2}
\]
Indeed the corresponding paths are disjoint off y. Each comes from a different old opening in U, and has k independently available unit changes in a bounded private network. The arm, including each alternative, costs at most \(n^{o(1)}\) at the ambient short span. In particular y is within \(n^{o(1)}\) of **every** terminal in A, and its receiving incidences have that same proximity. We have not identified separate activations as one route through y.
