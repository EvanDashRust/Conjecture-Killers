# Separating the tips of long approaches to a path

31 December 2026 UTC. This is a finite localization estimate from [the linked cycle argument](linked_cycle_traversal.md). It uses no terminal path expansion, slot intervals or limit. The use below on long arms permits *repeated* actual receivers by taking distinct sites just before the receivers. There is a support qualification when the approach itself can be intercepted.

## 1. Setup

Let G have nonnegative edge weights such that every simple circuit can omit at most J of its edges and have remaining weight at most U. Let \(P_1,\ldots,P_q\) be disjoint simple paths and let W be a graph in G off these paths. Give a list of **distinct sites** \(t_i\) of W approaches from different sites of the paths. Each approach is simple and they are mutually vertex-disjoint. None meets the bases \(P_j\) after its start. Let \(z_i\) be the first W site reached on approach i and let \(w_i\) be the weight from its start up to that hit. The remainder of the approach may leave W and reenter arbitrarily, without visiting the bases.

For \(D>0\), assign any nonnegative vertex demands to the sites
\[
                            T_D=\{t_i:w_i\ge D\}
\]
and zero elsewhere in W. There is a separator of W of size
\[
                       O(q+J+U/D)                            \tag{1}
\]
leaving no component with more than half the original total demand. The bound is independent of the order of W, all maximum degrees and the number of listed sites. The count depends on the guaranteed weight to the **first hit**, not the sum through an earlier encounter with W.

## 2. Any balancing obstruction gives linked contacts

If the total demand is zero there is nothing to show. A set S meeting all connected subgraphs of W carrying more than half the demand is exactly a balancing separator. Take a smallest S, of size r. Then S is node-well-linked in W. Here are direct details. In any separation \((A,B)\) with separator Z, if both closed sides contain more than \(|Z|\) sites of S, both \((S-A)\cup Z\) and \((S-B)\cup Z\) have size less than r. Some strict-majority connected set misses the first and another misses the second. Each set meets S and avoids Z. By connectedness they are in opposite open sides. This is impossible since two strict-majority sets intersect in positive demand. Thus S has closed-side bound one as in [two linked clusters §1](two_linked_clusters.md#1-statement-and-terminology).

Further, every S to \(T_D\) cut in W has at least r sites. Otherwise a strict-majority connected set avoiding the cut would meet S and \(T_D\), giving a path. Menger gives r disjoint paths to different sites in \(T_D\), with trivial paths allowed. Denote these tips by T. Their separation bound in W is at most two. Indeed a separation of order b hits at most b of the selected paths, and on a closed side carrying at most b of S, all other T endpoints count at most b there.

Enlarge W by the actual tails \(z_i\) to \(t_i\) on these r approaches, retaining H as the name of this enlarged base. The tips T still have separation bound two there by restriction to W. These tails are disjoint, so the identical calculation gives separation bound three for the r first hits \(z_i\) in H. The possible conflict of a tail with the earlier S linkage has not been excluded or used in one simultaneous traversal.

Thin the first hits to a node-well-linked subset of size \(\Omega(r)\) by the [tight-side proof](two_linked_clusters.md#4-common-thinning-of-the-matched-tips) with one list and bound three. In particular one can keep at least \(r/60\) when \(r\ge120\). None of the initial approach interiors touches H. This is precisely the first-hit condition and the original disjointness.

## 3. Pairing on the bases

On each \(P_j\) pair the retained starts in consecutive order, losing at most one per path. Each pair supplies a single exterior path for H: use the two initial approaches at their first hits and the intervening base subpath. These new paths are mutually vertex-disjoint and miss H except at their retained tips. Each has weight at least \(2D\). Their number is at least \((r/60-q)/2\) in the nontrivial case. By [the clipped circuit charge](linked_cycle_traversal.md#2-a-bound-using-only-the-weighted-circuit-budget) it is at most \(10+10J+5U/D\). This proves (1).

In this argument arbitrary disjoint terminal windows of a single circuit are also permissible as the list of base paths. If the arrivals lie *on* the unused portion of that circuit, this portion may be part of W. The count does not permit a receiving site on the same base subpath as a pairing through it.

## 4. Fragments and the logical application

For any integer \(b\ge1\), the labels in \(T_D\) can be separated in W into components containing at most b such labels each by at most
\[
           O\left((q+J+U/D)\,|T_D|/b\right)                     \tag{2}
\]
deleted sites. Recurse with uniform weight on the labels of each current component above b. At each pass one may use (1) in the original W and restrict the separator to the component being tested. In each size range \((2^j b,2^{j+1}b]\) the contributing sets of labels are disjoint, so the total follows by a geometric sum. This avoids an extra logarithm. For \(q,J=O(1),\ U=O(M)\) and \(|T_D|\le CM\), one may take \(b=\lceil M/\sqrt D\rceil\), giving \(O(1+M/\sqrt D)\) cut sites for \(1\le D\le M\).

For an ordinary logical opening one can use logical lengths, or the genuine sum of true slot maxima, with \(U=O(M)\) and \(J=O(1)\) by the [unqualified circuit bound](clipped_routes.md#1-scope). In particular any bank of private arms from one or a bounded number of source intervals to distinct occupied receiving sites on the rest of the rim obeys (1) on the receiver side off the source intervals and the open arm supports. With repeated receiving sites, first truncate at distinct internal positions. One can use a site directly before each receiver when it is distinct and the required price was already paid there. Otherwise use any earlier distinct internal positions with certified approach prices. In this latter application W may contain the repeated receiving vertices, and they may be part of the cut. There is no bound on their occurrence count. If the price is concentrated only on a last edge into a repeated site, it cannot be credited to the truncated approaches.

More generally one may choose W in advance as the part of G at weighted distance at least D from the bases, or make the same choice after deleting arbitrary forbidden labels for the approaches and their tails. This automatically verifies the first-hit test for each surviving approach, regardless of subsequent intersections with W. No claim is made that the final cut in W separates paths allowed to leave W through that earlier region.

[Local checks](check_terminal_access.py) and [receipt](check_terminal_access.txt) exercise minimum strict-majority cuts on all graphs with two through five sites and sampled larger graphs. The structural proof remains a written argument.

## 5. All prices at once in each bag

There is one tree decomposition of W, of width \(\operatorname{tw}(W)\), with the following **simultaneous** property. It is independent of the base paths and the approaches. At **every bag** T and for **any** allowed approach list whose different final sites are in that bag, the weights to first W hit obey
\[
       \sum_i \min(w_i,D) \le C_0\big(U+(q+J+1)D\big)
                    \qquad (D>0),                             \tag{3}
\]
with an absolute constant. Thus after omitting \(O(q+J+1)\) of the largest weights the **whole remaining sum** is \(O(U)\). For a fixed list, assigning arbitrary demands to the end sites and taking a centroid bag gives (3) at a balancing separator, including when the visit weights vary by many powers of two.

Use the [lean tree-decomposition theorem of Thomas as in Bellenbaum and Diestel](https://www.math.uni-hamburg.de/home/diestel/papers/LeanTDs.pdf). With both reference nodes at the same bag, any two disjoint equal-sized subsets of it are linked by a full vertex-disjoint packing in W. Consequently each list of distinct final sites in one bag has closed-side separation bound at most two there. Indeed for a separation of positive order r, if each closed side contained more than \(2r\) list sites, there would be \(r+1\) on each open side, impossible. Zero-order separations present no exception.

As in §2, adjoining all post-first-hit tails gives separation bound at most three on the first hits. At lists of order at least 120 use [Vivian 621 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d7bc3574c346c5e5c0c9696dce153c76da3eabd/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-621.md) on this one list, equivalently using two copies with the identity pairing. For the weights \(\min(w_i,D)\) retain a node-well-linked subset of at least a fixed fraction of the original total weight. Pair the surviving starts along their original paths. This loses at most q unpaired terms, and each pair now has weight at most \(2D\), the sum of the two capped approach weights. With at least ten pairs use [weighted cycle traversal §4](linked_cycle_traversal.md#4-weighted-consequence-with-two-separate-bases-allowed) on this matching. The chosen cycle uses a tenth of the total paired weight. Omitting J actual cycle edges can spoil at most J of those pairs, costing at most \(2JD\). All other chosen pairs pay the actual paired weight since the path-base turns have nonnegative prices. This proves (3), incorporating also lists with fewer than ten pairs or fewer than 120 sites. To remove the caps use the price at rank \(\lceil 2C_0(q+J+1)\rceil+1\) in decreasing order as D. If this is absent or zero the tail vanishes; otherwise the preceding capped terms already pay the D term of (3).

There is a second version. If the budget U with J exceptions holds on **paths**, the same proof works using Vivian's weighted path theorem directly, with no cycle-cover theorem. In a width failure in [the width-rank setting](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root), for example, take weight \(\min(p_e,w)\) on nonbare slots, zero on bare slots. The sum of these first-hit bills at a single bag is \(O(w)\) after at most \(O(q+1)\) exceptions. No comparison of bare to nonbare costs on an arm is needed. With the ordinary circuit budget instead, the sum of the true first-hit maxima after \(O(q+1)\) exceptions is \(O(M)\) without the width assumption.

## 6. Reading the estimate at occupied sites

In particular choose a source interval I of the rim, a set of receiving labels in its complement and the designated private arms of [individual clearance](individual_clearance.md#1-setting-and-conclusion) starting on I and ending at those labels. Within an arm's alternatives use one actual simple logical route with its whole slot prices. Take W off I and off all open supports of the indicated arms, but **including** the part of the rim containing the labels. Each approach now pays its whole weight. For each label one may use its largest such bill, the starting sites remain different and the chosen arms have disjoint supports since they have different recipients. If the alternatives use other supports as well, they are irrelevant once the single testing route is chosen. Thus (3) bounds the sum of the largest bills over **different receiving labels of one bag**, independently of how many arms each receives, on a single decomposition for all weight choices. In this application one may include the constant amount per logical step in the score by adding it to the circuit budget. The width-failure version charges only the indicated nonbare weights.

The marker-free opening has treewidth \(o(M)\) by [the opening argument](sublinear_opening_treewidth.md) or its [root extension](unqualified_treewidth.md). Taking W as above therefore gives the bill bound on bags with \(o(M)\) sites, simultaneously. The statement does not cover every label of the whole graph in a single bag. It also does not require that the separator remain a separator when the old source interval and deleted arm interiors are put back. These distinctions matter for a high-multiplicity receiver.
