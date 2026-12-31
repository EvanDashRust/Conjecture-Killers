# A terminal path cannot leave a linear matching to an unused rail

31 December 2026 UTC. This uses [arbitrary tripods](arbitrary_tripod_count.md), [progressions without an individual gcd condition](free_step_interpolation.md), and [bookend interpolation](bookend_interpolation.md). The path on which the stations are retained need not be longest. The proof allows arbitrary positive integral prices on private rungs. No dyadic assumption or order threshold is needed here.

## 1. Setting

Use a simple path X of n physical sites with \(n\to\infty\). Also take vertex-disjoint paths outside X. At m distinct starts on X take rungs to **different sites** of those paths. The open rungs are private, avoiding all the paths including X. Call the resulting graph the test graph. Equivalently edges can have positive integer costs, each expanded into a path of its own. Assume

* the number h of outside paths is \(o(n)\),
* every simple path between the ends of X in the test graph costs at most \(C n\) for a fixed constant C, and
* the ordinary menu of these lengths contains no arithmetic progression of width \(\Omega(n)\) and bounded step, even on a subsequence.

Then \(m=o(n)\). In particular use a true terminal path retaining X and missing an interval Z of an earlier route. All test rungs to Z must be private from its exterior. If the original terminal maximum is \(O(n)\), then the stated price bound holds automatically. Any independent exterior consecutive run of diverging width and an initial terminal width \(o(n)\) suffice for the progression assumption. The price bound concerns the tested part only and does not need to include fixed exterior portions.

## 2. Assigned load on small bins

Suppose \(m\ge\delta n\) with \(\delta>0\) fixed. Cut each outside path into consecutive pieces with at most \(\lceil\sqrt n\rceil\) stations assigned to it by the rungs. There are \(o(n)\) pieces, called labels below. This uses distinct receiving sites. Empty portions and edges between pieces need never be visited. Write h' for the number of labels.

For each fixed integer q partition X into q consecutive bins of lengths at most \(\lceil n/q\rceil\) sites, using index intervals \([jn/q,(j+1)n/q)\) from site zero. For label y let \(m_y\) be its highest load in one bin. We claim that, with constant independent of q,
\[
                              \sum_y m_y=O(n/\sqrt q)+o(n).        \tag{1}
\]
The same estimate holds when using any sublist of stations.

Assign each label to just one attaining bin. Within that bin take the whole path between the bin ends and all the assigned rungs there to their outside pieces. In a piece with a assigned stations, group consecutive receiving sites in sixes along the outside path. For each six the rungs and the intervening path give a tree with the X sites as leaves. Between three of the six leaves all three tree distances differ from the respective X gaps. Indeed color pairs by equality or inequality and apply the six-vertex triangle argument. A triangle of equalities is impossible, since the sum via the middle leaf would exceed the outer tree distance by twice a positive arm. Thus there is one tripod per six whose pair tests all change, and the chosen tripods are vertex-disjoint even at their X sites. The [arbitrary tripod count](arbitrary_tripod_count.md#1-theorem) pays the bin's assigned load, apart from five per piece, by a constant times the excess cardinality of its X-end price menu.

The maxima over the bins sum to at most Cn: independent maximizers concatenate on X with the unused cut edges. Omit bins with maximum exceeding \(D=\lceil n/\sqrt q\rceil\). There are at most \(C\sqrt q\) of them, costing \(O_C(n/\sqrt q)+o(n)\) stations. On the remaining bins the excess cardinalities sum to less than \(10^9D\) for large n at fixed q. Otherwise [free-step interpolation §1](free_step_interpolation.md#1-finite-statement) gives a progression of width \(\Omega_q(n)\) and step bounded in terms of q. This works with the omitted portions fixed. Restoring \(5h'=o(n)\) proves (1).

## 3. Finding four subbins even with a square-root loss

In (1) a factor \(\sqrt q\) was lost compared with what a longest rail would provide. We use conditional entropy to select **one** refinement scale at which this loss disappears for the purpose of finding witnesses.

Reserve the first and last thirds of the station list in X order for two end menus. Use disjoint consecutive X ranges containing these and the middle third, using any gaps to make the partition. Ignore rounding errors. On the middle list choose a station uniformly. Let Y be its label and \(T_q\) its original X bin at resolution q, using the whole rail partition. With base-two entropy
\[
     H(T_q\mid Y)
       \ \ge\ -\log_2 \mathbb E_Y\max_j\Pr(T_q=j\mid Y)
       \ \ge\ \tfrac12\log_2 q-O_{\delta,C}(1).
\]
Indeed the mean maximum is the sum of the greatest bin loads on the middle list divided by the number of its stations, and the first inequality follows by Jensen. The estimates hold for all q in any fixed finite range by taking n sufficiently large.

Take \(L=2^{16}\). For any sufficiently large fixed \(s_0\), some \(k=L^s\) with \(s_0\le s<4s_0\) has
\[
                    H(T_{kL}\mid T_k,Y)\ge \tfrac14\log_2 L=4 .
\]
Otherwise the chain rule from \(s_0\) to \(4s_0\), starting with entropy at most \(s_0\log_2 L\), contradicts the last display. The partitions refine exactly. Each k-bin has L subbins at the finer resolution.

In each bin, for each label separately, omit the starts in its first and last two occupied subbins, keeping the incidences as potential witnesses. The omitted starts of this label in this bin lie in at most three subbins. If a is the probability of retention in the whole middle list, the displayed conditional entropy is at most \(1+\log_2 3+a\log_2 L\), by first revealing retention. Thus \(a\ge 1/16\). Discard the at most two bins straddling the boundaries of the middle range. With \(B=\lceil n/k\rceil\), at least \(\beta k\) bins have at least \(\beta B\) retained starts for some \(\beta>0\) depending only on \(\delta\) and fixed data. In each take four fixed subbins in order with at least \(\rho B\) starts in the second whose labels each occur also in the first, third and fourth. This follows by choosing witnesses and taking the largest class of at most \(L^4\) possibilities. All coefficients are positive and **independent of k**. Only finitely many k are possible once \(s_0\) is fixed.

## 4. Menus on distinct exterior pieces

In each selected middle bin choose one of the candidate labels as guard, distinct over the bins. The number of labels needed is bounded at fixed k and each has \(o(B)\) stations, so this is possible. Use its first and third subbin occurrences \(a<b\) with one fixed detour of price g through their two rungs and the piece. Drop all those guard labels from every other role, losing \(o(B)\) stations per bin. For each remaining label represented in the candidate set S in one bin, choose its fourth-subbin witness z. We may take \(|S|\ge\rho B/2\).

Assign every non-guard label independently to one of the two reserved end ranges, each with probability \(1/4\), and otherwise uniformly to one of the selected middle bins. A label is usable only in its assigned range. The two end ranges each retain \(\Omega_\delta(n)\) assigned stations with probability tending to one: the expectation is a fixed proportion, and the variance is bounded by the product of the maximum label load and n. Hence their ordinary end-price menus have \(\Omega_\delta(n)\) different integers by the six-leaf argument of §2.

In a selected middle bin let A be its actual price menu under this assignment including its guard. For each assigned candidate x take a fixed jump from x to z via its piece, at price p. Compare its ordinary substitution with the route going first to a, over the guard to b, **backward** to x, then over the same jump to z. Both are simple since \(a<x<b<z\), and use disjoint pieces within either test. Subtracting the latter length from the former gives \(2x-a-b-g\) in \(A-A\). Thus
\[
                         2(x-x')\in 2(A-A)
\]
for any two assigned candidates. Here the right hand side denotes twofold addition.

There are \(\Omega_\rho(B)\) differences on S having \(\Omega_\rho(B)\) ordered representations each. Indeed there are at most \(2B\) differences, at most B copies of any one and at least \(\rho^2 B^2/4\) pairs. At any one such difference a specified label occurs in \(o(B)\) pairs uniformly. Thus greedily one can retain a diverging number of pairs with their label sets disjoint from one another. The chance of assignment to this bin is at least the square of its fixed probability, even if a pair uses just one label. The chance of losing every pair at this difference is therefore \(o(1)\). The expected fraction of these differences lost is \(o(1)\). There are only finitely many bins, so with probability tending to one each selected middle menu has
\[
                                |2(A-A)|\ge c B.                  \tag{2}
\]
Fix an assignment with all these properties. The coefficients in the end estimates and in (2) are independent of k. The assignment only tests the existence of the two paths separately for each difference.

## 5. Paying the diameters

All these menus add independently inside the end-price menu of X, up to fixed translations, by disjointness of the assigned outside pieces, their rungs and their X ranges. The maxima again sum to at most Cn. At least \(\beta k/2\) middle menus therefore have diameter at most \(K_0 B\) for a fixed \(K_0>2C/\beta\). Each such menu has positive difference gcd g bounded by \(8K_0/c\) for large n, since (2) counts multiples of g inside \([-2K_0B,2K_0B]\). Each has diameter \(\Omega_c(B)\) by the same bound on signed differences. Retain a common g on a fixed positive fraction of these bins.

For the end menus use **short price windows inside long physical ranges**. They lie in \([0,Cn]\) with \(\Omega_\delta(n)\) entries. Hence each has \(\Omega_{\delta,C}(B)\) entries on some interval of length B, by partitioning the price axis. Keep a largest residue class modulo g among the entries of each such window. Translate each menu to start at zero, then divide by g. The end menus are now dense at scale B. Each interior menu has gcd one and still satisfies (2) with the same cardinality. Apply [bookend interpolation §2](bookend_interpolation.md#2-full-central-interval) at this scale. Its constants are independent of k. Thus taking \(s_0\) sufficiently large first gives a consecutive interval of width at least B, since the summed normalized interior widths dominate \(kB\) times a fixed positive coefficient. On restoring g this is a bounded-step progression of width \(\Omega(n)\) in the original menu. Here \(k\le L^{4s_0}\) is bounded throughout the limit. This contradiction proves §1.

## 6. Variant for bounded degree outside X

One can replace the outside paths by \(o(n)\) disjoint connected graphs of bounded maximum degree, with uniformly bounded numbers of assigned rungs at any one receiving vertex. Keep the other hypotheses. Indeed take spanning trees and append the individual rungs as pendant paths. In a rooted tree of maximum degree \(\Delta\), whenever at least r assigned leaves remain take a deepest subtree with at least r of them. It contains at most \(\Delta r\) when \(r\ge2\), by the maximal depth. Remove it and repeat. Thus first one can split into \(o(n)\) connected pieces of load \(o(n)\) by taking \(r=\lceil\sqrt n\rceil\) and keeping the last remainder of each tree. Then within an assigned piece of t retained leaves, with other leaves discarded, one can pack at least \((t-5)/(6\Delta)\) disjoint subtrees with six leaves each, by the same argument with \(r=6\). Choose any six from each and trim their tree. The root can always be taken in the original outside piece, and no cut with two or more assigned leaves below it occurs in a pendant path. This verifies the two uses of the outside geometry. All other arguments use only paths between the two designated feet in a single piece at a time.

[Small checks](check_exposed_matching.py) and [receipt](check_exposed_matching.txt) test finite parts of the argument. The limiting statements and graph comparisons are written arguments.
