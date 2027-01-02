# Linear charge for labels on a prescribed cut

2 January 2027 UTC. This removes the logarithm on the number of labels in [the prescribed-cut argument](expander_cut_many.md), using its hypotheses, including the [central-ear transversal](expander_cut_torso.md#1-statement) and the [guarded signed estimate](label_detour.md#1-statement-and-price-input). The failed-fold projection is paid once across **the second collection of tests**, where each failure still needs many disjoint openings but the true boundary names can be shared. No incidence-degree cap is used.

## 1. Statement

Let G consist of a connected nonempty open graph Z with all the indicated real incidences to a label set \(L=A\sqcup H\), every label used, both classes nonempty, with no edges between labels. Let G be simple, dyadic-free and of order strictly below the one-defect comparison N. Let z count sites of Z below degree three in G. Denote by D,P the minimum and maximum lengths of simple paths with one end in each class and nonempty open part wholly in Z. These are the transverse paths. Fix the ends x,y of **any** shortest transverse path. Let \(E_{xy}\) be the maximum of \(u-2l\) over consecutive integer intervals \([l,u]\) of proper prices at this pair.

With the same absolute \(\gamma>0\) as in the guarded signed estimate, for each fixed \(\eta>0\) some finite \(C_\eta\) satisfies
\[
                 \boxed{ E_{xy}\ge\gamma D-\eta P
                                      -C_\eta(1+z+|L|).}         \tag{1}
\]
One can require the original first and last incidences throughout the interval. The logarithm is absent, while the charge for \(|L|\) remains.

It suffices to take a sequence with
\[
               D\to\infty,\qquad P\le R D,\qquad
                                z+|L|=o(D)                      \tag{2}
\]
for fixed R and prove \(E_{xy}\ge(\gamma-o(1))D\) with those incidences. Indeed a failure of (1) along \(C_\eta\to\infty\) implies (2) by the singleton of cost D.

## 2. Simultaneous cuts with one projection count

First take t tests as in §1 in a common simple dyadic-free graph of strict order below N. Their ordinary open sets are disjoint from one another and from the union Y of all their label sets. In each test use just its own ordinary edges and indicated incidences. Labels may be shared arbitrarily. Use an integer scale \(D\to\infty\), with individual minima \(d_i\in[\rho D,RD]\) and maxima at most \(RD\) for fixed positive \(\rho,R\). Assume
\[
       \max_i (1+z_i+|L_i|)=o(D),\qquad
                  (|Y|+t)\ln(2D)=o(tD).                         \tag{3}
\]
Choose one shortest transverse path per test. For any fixed \(0<\xi<\gamma\), all but \(o(t)\) tests give a proper integer interval on their chosen ends, with the chosen end incidences, of excess at least \((\gamma-\xi)d_i\).

Suppose a fixed positive fraction fail. Each failure requires \(\Omega_{\rho,R,\xi}(D)\) vertex-disjoint exits from a fixed central subsegment of its chosen geodesic to neighbors of its labels, with the labels excluded. Indeed choose a fixed \(\kappa<\xi/(10(1+\gamma))\) for the central portion, as in [the last step of the prescribed-cut proof](expander_cut_many.md#7-keeping-exactly-the-required-terminals). A subsequence of failures with only \(o(D)\) disjoint exits would have a cut of \(o(D)\) sites giving the signed interval there. This argument bounds the exit count from below uniformly on the failing tests.

In every such test apply [the branch construction and local cap](expander_cut_many.md#2-many-exits-would-give-private-branches), using \(d_i\) as the scale and \(\theta=\gamma\kappa/10^5\), decreasing \(\gamma\) to at most one in the input convention. These steps require the bounded ratio and small open loss, without a logarithmic assumption on labels. They give a private separator \(S_i\) of bounded size, and \(\Omega(D)\) different connected branches. Each branch has just one ordinary base in the return core, distinct across branches of its test, and all other exits in \(S_i\cup L_i\), including at least one in \(L_i\). The branch interiors avoid all these sites. Ears through the open set between distinct exit sites have price at most \(2RD\). We may drop the \(o(D)\) branches with any internal low site, retaining \(\Omega(D)\) per test.

Apply [the one-fold test](expander_cut_many.md#4-one-fold-and-two-true-incidences) coalescing \(S_i\cup L_i\) at a branch, leaving its base separate. A failed fold gives one genuine path of power price at most \(4RD\) between two different labels in the union
\[
                              Y'=Y\cup\bigcup_i S_i .
\]
Across **all tests** these paths have pairwise disjoint open parts off \(Y'\). Each open path lies in its own branch with just its own possible additional base. A base is an ordinary site of its own test outside the private separator. Thus for each power the projection to \(Y'\) is simple and dyadic-free. A repeated pair closes at twice the power, and a simple dyadic circuit lifts by private interiors to one physical dyadic cycle. The number of projected edges is at most \(2|Y'|\) by the common strict order. By (3) there are in total
\[
                            O((|Y|+t)\ln(2D))=o(tD)
\]
failed folds. Consequently one of the original failing tests has \(\Omega(D)\) successful folds.

For clarity, the last contradiction inside this test needs only \(|L_i|=o(D)\). Each successful fold has at most two actual incidences to \(S_i\cup L_i\), since otherwise keeping the ordinary root and pruning it if necessary violates the strict one-defect bound. The [two true menu tests](expander_cut_many.md#5-a-fixed-true-label-and-a-full-interval-near-a-power) give intervals of excess at least \(\gamma\kappa d_i/2\). When a private separator contact within \(2\theta d_i\) of the central portion is present, the route joins that contact to one label in \(L_i\), with the base allowed internally. A linear number of such routes gives two copies with the same endpoint pair as \(|S_i|\) is bounded. Their separate choices give one cycle with positive excess, impossible. For all other successful branches the routes join their respective bases to true \(L_i\) labels. Each base reaches the central portion within \(\theta d_i\), avoiding all these other branches: entering one would have to use its sole core joint twice or pass a separator site too far away. The paths are off \(L_i\). By binning the central portion in spans \(\theta d_i\), two bases in the same bin of approaches offer the same true label. Connect the bases outside these branches by a path of price at most \(3\theta d_i\), simplifying their approaches joined along the bin. This closes the two independent intervals at positive excess. This contradiction proves the simultaneous claim.

## 3. The first collection of branches

Return to (2) in a single graph. For a fixed \(0<\kappa<1/10\) use the middle portion J of a shortest transverse path Q between x and y, with coordinates in \([\kappa D,(1-\kappa)D]\). Every route from J to L with previous sites in Z costs at least \(\kappa D\). As before, suppose there are \(\Omega(D)\) disjoint paths in Z to the neighbors of L from J. Use [the branch construction](expander_cut_many.md#2-many-exits-would-give-private-branches), with \(\theta=\gamma\kappa/10^5\). Retain its actual separator S, of bounded order s, the distinct bases \(v_i\), and \(t=\Theta(D)\) private open branches \(U_i\), discarding any with a low site. Thus:

* Each \(v_i\) is within \(\theta D\) of J in Z.
* All \(U_i\) are disjoint from Q, S and the set of the bases. Their only contacts are their own base, some sites of S and some labels in L, with at least one L label.
* With all these incidences retained every proper passage costs at most \(2P\) by [the local price test](expander_cut_many.md#3-all-local-prices-are-bounded-before-any-label-fold).

We do **not** fold these branches. They are now the t tests for §2. We describe their open graphs and label classes separately for two possibilities.

**A branch with a nearby separator contact.** Suppose at least one S contact of the branch lies at Z-distance at most \(\kappa D/3\) from J. Put \(v_i\) in the ordinary open set together with \(U_i\), using only edges with an end in \(U_i\). This gives a connected open set and at most one low site there, namely \(v_i\). All its labels are in \(S\cup L\). Separate the S contacts by their Z-distances from J. Choose an empty open gap in the range \([\kappa D/3,2\kappa D/3]\) of length at least \(\kappa D/(3(s+1))\), by splitting at the at most s distances. Put the contacts up to the left end in the first class, the remaining ones and all L labels in the second. Both classes occur. A transverse path ending at an S contact in the second class must pay the distance difference in Z. One ending in L costs at least \(\kappa D/3\) by the original distance to L and the approach to the first label. The maximum is at most \(4P\), splitting at \(v_i\) if used. This last split is for bounding length only.

**Every other branch.** Keep \(v_i\) as the sole label of the first class. The other labels are its S and L contacts. The open set is just \(U_i\). Its transverse minimum is at least \((\kappa/3-\theta)D\), and its maximum is at most \(2P\). There is a route in Z from \(v_i\) to J of length at most \(\theta D\) avoiding every open branch in this second list. A simple such route cannot visit one of them and leave it merely by its own joint, since it ends on J and no branch interior meets Q. Leaving by an S site or entering at one would violate the distance bound on that site.

## 4. Pay the log only once

If the first list has linear size, apply §2 to it. Otherwise use the linear second list. In either case the ordinary open sets of the selected tests are disjoint, and all their labels are outside every such open set. This uses the different bases and the consistent choice of whether they are open sites or endpoints. They all lie in the same actual graph of strict order. There is a fixed \(\rho>0\) in §2 since s is bounded independently of D. Each individual label count is at most \(1+s+|L|=o(D)\). The **total number of different names**, including possible separate bases, is at most \(s+|L|+t=O(D)\). Hence (3) holds by \(D\ln(2D)=o(D^2)\).

With \(\xi=\gamma/2\), a linear number of the selected tests therefore give actual proper intervals at their own fixed labels. In the first list each such interval has excess at least a fixed positive multiple of D. There are only \(s(s+|L|)=o(D)\) possible endpoint pairs since the first end is in S. Two copies at the same pair give a simple cycle of positive excess. The bases were private ordinary sites in this case.

In the second list each interval has excess at least \(\tfrac{\gamma}{2}(\kappa/3-\theta)D\). Use the short approaches to J of §3. Among a linear number of choices two have the same second endpoint in \(S\cup L\) and the same bin of J of length at most \(\theta D\). Their bases have a connection of cost at most \(3\theta D\) outside the two open branches, avoiding also that second endpoint. Indeed the approach paths use only Z and stay within \(\theta D\) of J, while an S endpoint in the second list is farther than \(\kappa D/3\). Join the two actual intervals with this simple connection. They have disjoint supports off the one common endpoint, and their interiors avoid the connection. The excess remains positive by the choice of \(\theta\). Thus both cases force a forbidden dyadic.

This proves the \(o(D)\) cut bound. Apply [the original last step](expander_cut_many.md#7-keeping-exactly-the-required-terminals) at every fixed \(\kappa\), then let \(\kappa\downarrow0\). This proves (1). The extra round did not change the crossing coefficient \(\gamma\). It used a common physical host only for the second power projection.

The linear label term is substantive even when one asks about a shortest pair. The proof gives no logarithmic bound on it and does not treat pairs that never attain the prescribed transverse minimum.

[Finite controls](radial_cut_check.py) and [receipt](radial_cut_check.txt) cover the slack choices, disjoint count ranges, support conflicts, signed access joins and dyadic weights in these cut arguments. Run `python -B radial_cut_check.py` with NetworkX. They do not check the asymptotic input constants.
