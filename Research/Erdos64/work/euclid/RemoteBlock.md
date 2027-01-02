# Remote sites in a block with controlled prices to one root

2 January 2027 UTC. A conditional metric estimate for physical blocks. The proof uses the uniform arbitrary-terminal comparison, the rail cut and the signed connected test with frozen visits. It needs no upper bound on the order of the block in terms of the price scale, and it permits the degree losses to be large in a few blocks. Constants are uniform only under the listed finite-test inputs. This is a tool for [the price of repeated visits](PassageBill.md).

## 1. Precise inputs and claim

Use a connected dyadic-free simple host with a fixed exterior path Q of s edges. The statements also allow Q absent with s=0. Take a list of actual connected tests, individually of order strictly below the numerical one-defect cutoff N including their labels. Each has

* an ordinary nonbridge block B (a 2-connected graph with at least three sites), and optional connected appendages each meeting B in one joint. Different appendages have disjoint open parts. A label is a true Q site. Retain its incidences into this test but no label-label edges. Ordinary sites are off Q. Direct label incidences at B vertices are permitted.
* Mark every site shared between different ordinary tests in each of those tests. The edge sets of different tests are disjoint. Count \(z_i\) ordinary sites low or marked, using all retained label incidences. A marked site has no degree bound.
* A scale D possibly different per test, fixed \(K\ge1\), a root o in B, and sites Y in B. Distances between different Y sites in the whole test, **including** its actual label sites, are at least D. In B every simple o-to-y path for \(y\in Y\) has length at most \(KD\). The circumference of B is at most \(KD\).
* Every proper passage between distinct labels costs at most \(KD\), and all used labels lie on a Q subinterval of length at most \(KD\). For each \(v\in Y\cup\{o\}\), every v-to-label path with no other label costs at most \(KD\).

All K bounds refer to the test, with no shortcut along Q. A zero-length root path is allowed. Let \(\ell_i\) count its true labels. For sufficiently large \(D_i\) (threshold depending on K and the written inputs),
\[
 \boxed{\displaystyle
        \sum_i (|Y_i|-1)_+D_i\ \ll_K\
        s+\sum_i z_i+
        \sum_{i:\ell_i\ge3}\ell_iD_i .}                         \tag{1}
\]
In the important unlabeled case this gives
\((|Y|-1)D\ll_K z\)
on a single 2-connected graph. One may take a root from Y and only postulate the o-to-Y cap if \(|Y|\ge2\), increasing K by a factor two for circumference. Indeed a longest cycle has disjoint approaches from two different root/marked sites to distinct cycle sites, with trivial approaches allowed. Its longer arc gives the bound.

The signed inputs, at Mabel's [4c22f73f65c1c46b7041893a6d451823f66eb16a](https://github.com/EvanDashRust/Conjecture-Killers/tree/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion), are as follows.

1. [radial_uniform_detour §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_detour.md). In a strict 2-connected test, distance is at most \(\nu p+C_\nu(1+z)\) for each fixed \(\nu>0\), p the maximum simple price between those same terminals.
2. [radial_joint_cut §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_joint_cut.md). In a connected strict test a route between specified terminals has value at least \(\gamma d-\nu p-C_\nu(1+z)\) with marked visits frozen. Here \(d,p\) are its distance and maximum price, and z includes the marks. A route has private variable sections with integer intervals and fixed portions. Its value is their summed excess less all fixed costs. We take \(0<\gamma\le1\).
3. [radial_rail_cut §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_rail_cut.md), in the explicitly checked two-path version below.

These imports are guarded by their own local and numerical hypotheses. None uses Broken Chain in this application.

## 2. Remote subtree lemma

Root a depth-first search (DFS) of B at o. Let U be a whole descendant subtree, not containing o. Every external neighbor in B is on the ancestor path P from o through the parent of its top site. Suppose \(|E(P)|\le KD\). Adjoin to U all appendages at its sites, retaining their actual incidences and all incidences of U to the ordinary ancestor sites and labels. Use P and the indicated Q interval as the two exterior paths. Suppose some \(y\in U\cap Y\) has distance at least \(\rho D\) from **all** contacts on those paths, in the subtree test. Here \(0<\rho<1/4\) is fixed. Suppose the count of low or marked ordinary sites in this subtree is at most \(\alpha D\) for sufficiently small fixed \(\alpha(K,\rho)>0\).

**Claim.** There is a route between two distinct actual contacts on the two exterior paths, with open part in this augmented subtree, value at least \(\gamma\rho D/4\), and frozen visits at all marks. The contacts can be on the same exterior path.

First verify the price cap for this test. P-to-P passages through U close by P to cycles in B, since attached parts with no label visit can only return through the same joint. A P-to-Q passage extends along P back to o as a simple path. Q-to-Q passages are proper in the original test. Thus all three kinds have price at most \(KD\).

In this lemma require \(|V(P)|\ge2\), as in §3. There is a simple P-to-P path through y in B with interior entirely in U. Use a two-fan from y to distinct P sites stopped at first hit.

Fix a sufficiently small \(\kappa>0\) in terms of \(\rho,K\) and the comparison coefficients. Follow the two sides of the fan from y until the first sites at distance \(h=\lceil\kappa D\rceil\) from the exterior contacts. The section J between these sites has distance at least h from all contacts. The rail cut supplies an ordinary cut T meeting every ordinary path from J to a foot of an exterior contact. It can have size at most \(\kappa D\), for large D and sufficiently small \(\alpha\).

Here is the change to the rail cut. The proof in input 3 uses the central-ear transversal on the given proper path in the test. Partition the contacts to separate its two ends. Its private-branch extraction, and the internal cap \(2KD\), use only the all-proper upper bound and the distance from J to **every** foot up to one edge. They remain unchanged. The set of nearby distinguished labels can be empty. Equivalently choose one actual contact as the single distinguished label and put the other contacts in the far list, leaving both paths available for connectors between far contacts. In the first version, at each private branch the near contact is a bounded-separator site or the branch base. Use exactly the near-separator or base cut in §1 of that proof. The number of contacts is at most \(2KD+2\) plus the bounded separator. The signed cut thus gives the same positive intervals at scale D. For the far end use its separator identity or the **path index and short bin** containing its actual contact. There are still only constantly many such names. The two repeated offers use a connector inside that one exterior path, disjoint from the private ordinary interiors. The other connector lies inside the ordinary test and avoids the far connector. This is the only use of an exterior path in the proof. This argument gives \(o(D)\) cut size for \(o(D)\) original lows. For a fixed cut tolerance, the asserted fixed \(\alpha\) follows by contradiction along a sequence with \(\alpha\downarrow0\). No asymptotic choice depending on the unknown N is required.

In the ordinary graph minus T keep all components meeting \(J-T\), restore T, and take the connected component containing J. Outside T every retained site has all its ordinary neighbors and no exterior neighbor. Add a shortest h-edge tail from each end of J to the set of contacts, including the actual final edge. Restore only those final edges at the contacts. Call the resulting connected graph X. It has at most \(\alpha D+|T|+2h+2\) low or marked sites and contains the two walks from y along J and these tails. Tails may meet each other or J again. No disjointness of their union is required.

Call the attained contacts a and b. If one is on P take a on P, first in root order if both are there. Otherwise both are on Q. Every simple y,a path in X has length at most \(KD\). Indeed when the ends are distinct the other is a leaf, and when they coincide there is no other exterior contact in X. If a is on P extend by the ancestor prefix to o, avoiding the rest of X. This remains in B since internal appendages cannot be traversed without a label or a repeated joint. If a is on Q use the original y-to-label bound.

Consider the first block on the y,a chain in X. Let w be its exit toward a. For a nonbridge, all y,w paths in that block extend to y,a paths in X. The block has at most twice the actual low count of X in low sites. Indeed every joint losing an incidence to a hanging piece outside the block can be charged to a low site there by strict one-defect comparison with the joint restored and a leaf joint pruned. Different joints have disjoint charges. The arbitrary-terminal estimate now gives
\[
                           d_X(y,w)\le \rho D/4.
\]
For a bridge this holds directly. To arrange the constants first take \(\nu K\) small compared to \(\gamma\rho\) in inputs 1–2, then \(\kappa\) small for both error coefficients, then \(\alpha\) small for these errors and the cut tolerance. Increase D to cover additive constants.

Since \(d_X(y,a)\ge\rho D\), w differs from a and separates y from a. Neither short tail can meet w, since its sites have distance at most h from an exterior contact whereas w has distance at least \(3\rho D/4\). The two original subpaths of J leaving y are disjoint after y. At least one walk from y to an exterior contact therefore misses w. It must end at b different from a. Consequently every a,b path in X contains w and
\[
                    d_X(a,b)\ge d_X(a,w)\ge 3\rho D/4.
\]
The two contacts are leaves. All simple a,b paths are proper, hence cost at most \(KD\). Input 2 on X with the charged losses and all original marks gives the stated value. This argument is designed to handle early reconnection of the two short tails. A shortcut between the two sides cannot be silently excluded by the original distance of y alone.

## 3. Count across all subtrees at once

Use \(\rho=1/8\). First set aside the Y sites at whole-test distance less than \(\rho D\) from a true label. There are at most \(\ell_i\) of these by separation. Use the other sites as marks for the DFS count only. The term “mark” below in this paragraph refers to a counting point, with no new frozen visit. Their DFS depths are at most \(KD\) by the root cap.

Use a level partition as in [M radial_label_clusters §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_label_clusters.md#2-a-bounded-depth-search-with-decreasing-thresholds). Put \(a_0=\gamma\rho/100\). Split the DFS tree into pieces by cutting the edges to depths that are positive multiples of \(\lfloor a_0D\rfloor\). Each piece is a subtree of diameter at most \(2a_0D\). At most one counting point is within distance \(<\rho D\) of any piece, as \(2\rho+2a_0<1\). There are at most J pieces on a root path to any counting point, for a fixed \(J=4+\lceil 2K/a_0\rceil\).

Set \(\mu=20J,\ M_j=\mu^{J+1-j}\). Retain a piece at level j (root level zero) if all ancestors are retained and its descendant tree including itself carries at least \(M_j\) counting points. With at least \(M_0\) points the root is retained. Take whole DFS subtrees starting at unretained children of retained pieces, including all attached parts at their sites. A subtree is useful if one of its points is at distance at least \(\rho D\) from the ancestor path. That point also meets the label-distance condition of §2. Its ancestor path has at least two sites for large D and length at most \(KD\).

For r retained pieces and e useful subtrees, the number of counting points is at most \(r+M_0 e\). Each retained leaf has at most J points in its descendant tree near its own or an earlier ancestor piece. Each of its unretained children contains fewer than \(M_{j+1}\) points. Therefore there are at least \(\mu/2\) useful children per retained leaf. Since r is at most J times the number of retained leaves, \(r\le e/10\). This is a count of **whole** subtrees, not multiple charges to one occurrence of a repeated exterior name.

Discard useful subtrees with more than \(\alpha D\) low or frozen sites at a cost of at most \(z_i/(\alpha D)\) subtrees. From each remaining useful subtree take one route of §2. Add an edge for that route to a graph containing Q and one distinct abstract vertex per retained piece. Each end is a true label on Q or the vertex of its ancestor piece. Charge each such edge \(\gamma\rho D/8\) and each Q edge minus one. A visit to a retained piece uses a real tree connector of length at most \(2a_0D\), paid out of the uncharged half of the incident route values. Loops and parallel pairs are included as circuits.

Every simple circuit has negative charge. Otherwise expand the connectors and route choices, keeping all fixed visits and compressing each private variable section to an interval edge. The even multigraph has a nonnegative simple circuit. Pure fixed edges have negative charge. Each variable edge has a private interior disjoint from every other section or fixed visit, by the mark hypothesis and the distinct subtrees. Thus that circuit lifts to an actual simple cycle with a consecutive interval reaching twice its bottom, a contradiction. If a fixed unit edge could coincide with a variable one between the same endpoints, the variable choice must be from a different support, since the tests have disjoint edges and every exterior or connector edge is outside the chosen subtrees. This prevents an artificial two-edge cycle of identical physical edges.

All noncyclic route edges together, after identifying Q for the purpose of testing bridges only, form a forest on the retained vertices and one root. In each test at most r of its edges are noncyclic. Without Q the bound also holds. Sum the charges over a uniform element of the binary cycle space, which selects each cyclic edge with probability one half. This gives
\[
         \sum_i (e_i-z_i/(\alpha D_i)-r_i)D_i\ll_K s .
\]
The count proves the desired bound except for \(O_K(1+\ell_i)\) points per nonempty test.

## 4. Pay the final small list

For \(\ell_i\ge3\) the last term in (1) pays this list. Otherwise suppose at least two points occur. The original 2-connected block is contained in a nonbridge block of the graph with the at most two real labels restored. Every simple path between the two points has length \(O_K(D_i)\). Split it at label visits. The internal passages use different labels and the terminal parts use their respective marked end. Without a label visit, the path stays in B, and the longest-path triangle through o costs at most \(2KD_i\). This triangle inequality follows by approaching the path from o to a first hit and taking both continuations.

The containing block has at most \(2(z_i+2)\) low sites by the same hanging-part charge. Its two points are still separated by \(D_i\). The arbitrary-terminal estimate with a small fixed tolerance gives \(D_i\ll_K 1+z_i\), hence \(D_i\ll_K z_i\) beyond a fixed threshold. This proves (1).

## Scope

All distances are in actual graphs with no Q shortcuts. A high-degree exterior label cannot be charged once per incident edge as a low site. The cost for three or more such labels remains visible in (1). A geometric diameter bound without a maximum path cap to a root is not asserted. Nor is any independence between routes selected at different scales assumed.
