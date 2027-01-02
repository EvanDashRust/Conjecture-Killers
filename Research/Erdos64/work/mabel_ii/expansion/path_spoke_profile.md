# An ordered bound on signed excess at the hub, without a diameter or order ratio

2 January 2027 UTC. This extends the tests at [Vivian 977](https://github.com/EvanDashRust/Conjecture-Killers/blob/4dde05a2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-977.md) and [979](https://github.com/EvanDashRust/Conjecture-Killers/blob/4dde05a2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-979.md). We need no successive decrease of a path maximum, and in the first application no bound of square-root order on spread. The inputs include [the new signed interval at unbounded label count](path_proper.md) and, at the second scale, [the constant-threshold spread bound](path_spread.md#5-a-second-proof-with-an-absolute-excess-threshold-and-no-upper-bound-on-h).

## 1. A simultaneous order statistic

Use a connected finite simple graph F and k different sites \(v_1,\ldots,v_k\) of F, \(k\ge2\). From each site keep one genuine two-contact arm to a **single** x outside F. Its only site on F is its initial site. All open supports are disjoint, the arms meet only at x, and the union is simple, dyadic-free and strictly below the numerical one-defect order N. Nonterminal sites of every arm have degree at least three inside that arm. A direct edge is allowed. A slot with several alternatives is allowed if it has the same two exterior contacts and full open stars. Use its whole through menu. Let \(E_i\) be the greatest signed interval excess \(u-2l\) in the actual \(v_i,x\) menu. Let z count sites below degree three in F outside the k specified sites.

Write \(c_F=\max(3,\operatorname{circ}F)\). Arrange the menu excesses in nondecreasing order with repetitions. For every fixed \(\epsilon>0\), **simultaneously at all ranks**
\[
         \boxed{\quad E_{(r)}\le\epsilon c_F+C_\epsilon(1+z+r)
                           \qquad(1\le r< k).\quad}               \tag{1}
\]
In fact the first estimate needs only that the arms are physical, disjoint and can provide the stated intervals with their two endpoints. The full interior degree hypothesis on them is used below.

Indeed designate the last \(k-r+1\) sites on F. If \(E_{(r)}\ge1\) they are pairwise farther than \(2E_{(r)}\), since the real connecting path and two intervals must avoid a dyadic cycle. In particular [the proper test](path_proper.md#1-result) works at minimum distance at least three. Its unmarked low count is at most \(z+r-1\). The selected price excess on F **plus** both arm excesses is strictly negative by the simple physical closure. Hence
\[
                        (2+2a)E_{(r)}
                             \le\epsilon c_F+C_\epsilon(1+z+r).
\]
This proves (1) with slack. There is no uniform assertion on the single largest excess when no other arm is being compared.

Now suppose that F consists of through paths between some two terminals with maximum b and spread h. Then
\[
                \boxed{\quad E_{(r)}
                    \le\epsilon h+C'_\epsilon(1+z+r)
                                  \qquad(1\le r< k).\quad}       \tag{2}
\]
Indeed when \(E_{(r)}\) is below the absolute threshold of [the spread theorem](path_spread.md#5-a-second-proof-with-an-absolute-excess-threshold-and-no-upper-bound-on-h), enlarge the absolute loss. Otherwise at most \(z+r-1\) internal bivalents lack such arms. Supply only the required ones. If a chosen arm consists of several open components at the two contacts they can be retained together, since in [the free-split argument](path_spread.md#2-a-linear-number-of-free-decisions-on-one-path) their only use for the degree comparison is with both contacts present. For the actual endpoint intervals use the whole available arm, with one price per choice. Thus
\[
                    b\le C(1+h+z+r).
\]
As \(c_F\le2b+3\), (1) at tolerance \(\epsilon/(2C+2)\) suffices. Neither bound has a loss term for the k undropped sites proportional to k.

For example if \(c_F\le K D\) **or** the through data are present with \(h\le K D\), where K is fixed and \(D\to\infty\), choose a fixed \(\lambda>0\). Then provided \(z=o(D)\), at least
\[
                       \min(k-1,\lfloor\theta D\rfloor)          \tag{3}
\]
of the arms have \(E_i<\lambda D\), for a fixed \(\theta>0\) depending on \(\lambda,K\) and the stated inputs. Choose \(\epsilon K<\lambda/4\) first, then \(C_\epsilon\theta<\lambda/4\) in the appropriate inequality, and use the single rank in (3). All cuts and comparisons are on actual subgraphs.

## 2. In the high-hub reduction

Use the genuine rigid opening of [Pass 975](https://github.com/EvanDashRust/Conjecture-Killers/blob/4dde05a2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-975.md), with the hub x internal to its simple skeleton R. Write s,t for its marker ends and F for the real graph of all nonmarker slots of \(R-x\), expanded in full. Omit the x-slots entirely apart from their far endpoints. Use k of the latter slots with true minima \(d_i>D/3\). They are actual arms as in §1, with distinct other sites since the rigid skeleton is simple. Suppose there are at most four additional x-slots. Every remaining ordinary site is full in F except possibly the two root terminals and the at most four other sites at those additional slots, so \(z\le6\). No assumption on the number of incidences lost at a given site is needed.

The graph F is a genuine through core. In \(R-x\) use its marker for topology. This graph is 2-connected, so an edge lies on a circuit with that marker. On opening there every physical passage in its slot can be used. Every site and edge of a slot is on one such passage by the ordinary block-chain description. Thus all the slots, in the graph F alone, are covered by s,t paths. In particular the inherited bound on the **entire** x-avoiding spread is the h needed here. The marker has not supplied an extra real option.

Apply (3) at bounded \(h/D\), irrespective of the value of \(b/D\). Alternatively use (1) if \(b\le C_0D\), with **no extra spread assumption** and without the nested spread theorem. At retained physical degree at least thirteen, \(k\ge\lceil13/2\rceil-4=3\). Thus at least two of the true slots must have \(E_i<\lambda D\) eventually. At higher k the actual count (3) holds. There is no need for 3-connectivity of \(R-x\), for any further truncation of x-slots, or for the price bound \(h=O(\sqrt D)\) of the earlier descent.

By taking a single sufficiently small \(\lambda\), the conclusions of [the full branch test](path_star.md#3-the-cycles-and-the-order-losses-are-private-too) apply at each selected slot. To spell out the quantitative distinction, for each fixed R, \(P_i/d_i>R\) eventually on the same selected list. Each open interior has a cycle of length at least a fixed multiple of \(P_i\) by the four-loss test after fixing the first and last edges. With the extra fixed-power hypotheses the slot order exceeds \(d_i^A\) for every fixed A eventually. For the cycle proof it suffices to keep the component containing the fixed inner part, if the two outer sites have more than one intervening open component.

One can instead apply §1 **before any rigid descent** at a restored three-contact piece of [Pass 973](https://github.com/EvanDashRust/Conjecture-Killers/blob/b8b6c4ad/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-973.md). Keep the actual through core with the two boundary contacts and every intact private x-arm at a different ordinary site in the core. All lost sites outside this list must still be counted in z. A single genuine defect in F increases z by at most one. If it is in an arm, omit that arm and count its base. Thus, where there are at least two **intact full** arms left and the x-avoiding spread is through \(KD\), even bounded retained degree and this one loss do not permit *all* those arms to have bounded ratio. This statement needs the actual arm decomposition and individual lower price guards, without invoking the q-free construction of a rigid node in their absence. At a single eligible arm there is no rank in (1).

[Arithmetic controls](path_spoke_profile_check.py) and [receipt](path_spoke_profile_check.txt). The statement is about the individual slots at one real hub. It does not bound the number of unpriced exterior labels elsewhere or exclude every high-ratio two-contact arm.
