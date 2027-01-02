# A separator when adjustable turns are interspersed with untested turns

2 January 2027 UTC. A private region can be used at a different pair of labels each time a new circuit is tested. We now allow arbitrarily many of the turns to have **no adjustment at all**. What matters is the longest price accumulated in sequence without a certified turn. In particular the private regions need not be 2-connected, and all direct edges between shared sites can remain present.

## 1. Projection and statement

Use a connected simple dyadic-free X of order n, with subpower bisection and the [surviving unit estimate](expander_surviving_units.md) at exponent 4. Take pairwise disjoint connected induced nonempty \(U_i\), with no edges between them, and Y disjoint from them containing every exterior neighbor of each \(U_i\). Use
\[
       Y_i=\partial_X U_i,\qquad V=Y\cup\bigcup_i U_i,
       \qquad R=\max(1,\max_i |Y_i|).
\]
For \(S\subseteq X-V\) require that every component of \(X-(V\cup S)\) meets at most one site of V by adjacency. One may use \(S=\partial_X V\). Form F on Y and the region names i, with all true edges in Y and one edge from i to each of its labels.

At name i a turn means two different incident labels x,y. We require price data only if the pair is admissible, meaning that x,y have a connection in \(X-U_i\). Its menu A consists of the prices of simple x,y paths with nonempty open part entirely in \(U_i\). Write d,p for minimum and maximum.

Allow an arbitrary omitted subset \(D_0\subseteq Y\). Choose \(L\ge1\). Assign each admissible turn one of the following three types, with all subpower allowances uniform.

* On an **untested** turn use only d, requiring \(d\le L\) even when an incident label has been omitted.
* On a **short adjustable** turn retain genuine choices \(u,u+1\) through L.
* On a **counted** turn require \(1\in A-A\), \(|A|-1\ge p n^{-o(1)}\) and \(p\ge L n^{-o(1)}\). Use d as its baseline.

Charge a direct edge in Y one. Assume every simple path in \(F-D_0\) between distinct Y sites using only untested turns has total charge through L including all direct edges, paying d at each turn. We call this the path condition. A path of direct edges alone is included.

For each name set \(\mu_i\) equal to its largest d on admissible pairs, using 1 if none exist. Designate some names as large, each having at least one admissible pair. Require
\[
 \begin{array}{ll}
      \mu_i\le L n^{o(1)} &\text{at every other name},\\
      \text{all admissible turns counted and }p\ge\mu_i n^{-o(1)}
                                      &\text{at each large name}.
 \end{array}                                                      \tag{1}
\]
In particular if all tested proper minima are subpower, the large list can be empty.

Then
\[
       \boxed{\quad
       1+\operatorname{tw}(F)\le
                \big[L^4+L(R+|S|+|D_0|)\big] n^{o(1)}.\quad}            \tag{2}
\]
For any nonnegative mass on V there is an actual separator of at most
\[
                  \big[R L^4+RL(R+|S|+|D_0|)\big]n^{o(1)}             \tag{3}
\]
sites of X, leaving each component with at most half the mass unless contained in one region. In the weighted version of (2), instead of one at a large name use any integer through \(\min(R,\mu_i)\). Thus in the centroid proof of (3) one may also charge the actual labels against these separate weights. With only the first edit ratio of [the survival input](expander_edit_ratio.md) replace 4 by 16.

Sections 4 and 5 give physical tests, including one using the incidence count per region. The path condition does not say that any one untested pair has an alternative.

## 2. Price on a surviving block

Start with a robust central block B in F after deleting \(D_0\) and a further list D of t actual labels. The weighted selection and nesting are as in [the linear argument §3](shared_port_linear.md#3-a-robust-block-for-weighted-bags). That proof applies unchanged to F allowing edges between labels. Write M for the maximum \(\mu_i\) among the large names in B, using 1 on the empty list.

In X contract precisely the private regions named in B. Take the underlying simple graph. B is induced there and each outside component avoiding \(S\cup D_0\cup D\) has at most one neighbor in B, by [the projection proof](shared_port_linear.md#4-iteration-and-transfer). Thus we can retain a graph G containing B with subpower bisection and
\[
                      \Lambda=(1+|S|+|D_0|+t)n^{o(1)}
\]
edges **outside B on any one simple circuit**, by the [linear exterior bill](shared_port_linear.md#2-a-linear-exterior-bill). Every circuit lifts independently using the chosen genuine menus on the contracted names and the actual physical edges elsewhere. In particular each turn on any tested circuit is admissible, using the rest of a lift for the exterior connection.

Let Z be such a simple circuit. Write b for its physical baseline, paying u on short adjustable turns, d on all other turns, and one on each edge not incident to a contracted name. The latter charge includes all direct label edges, with no bound assumed on how many occur within B. Put \(A_0=M+L^4+L\Lambda\). We claim
\[
                 b+\sum_{i\in Z\ {\rm large}}\mu_i
                                          \le A_0 n^{o(1)}.     \tag{4}
\]

Read Z as a cyclic list of the terms contributing to b. Each contracted name contributes one term using both its edges, since names are independent. Call an untested turn or single-edge term an interruption if it uses at least one edge outside B. Such a term costs at most L. There are at most \(\Lambda\) such interruptions. All remaining runs of untested turns and direct label edges between successive other terms cost at most L. Indeed any nonempty such run is a path in B between two Y sites, and they are different by simplicity. Even if there is just one other term, its ends differ. If there is no other term at all, remove one term of cost at most L and use the same path test, giving \(b\le 2L\). No large name occurs then.

Fix a small \(\epsilon>0\) and suppose \(b\ge A_0 n^{2\epsilon}\). On the genuine physical cycle at these prices, take each short adjustable term with the following run as one active window of length at most \(2L\). Every alternative has the same actual ends as its own adjustable term. It may meet that term internally and it misses the rest of the cycle and the interiors of all other alternatives. Thus [the unit survival test](expander_surviving_units.md#2-two-variations) bounds the total in these windows by \((1/2+o(1))b\). For the exponent check, on a subsequence with \(\ln L/\ln n\to x\) take \(\delta>x\) sufficiently close to x and \(4\delta<\epsilon'<4x+2\epsilon\). Then \(2L=o(n^\delta)\) and \(b\ge3n^{\epsilon'}\).

Interruptions with their following runs cost at most \(2L\Lambda=o(b)\). The remaining total, on counted terms and their following runs, is at least \(b/3\). The latter runs do not themselves need any choices.

Use [the weighted interval calculation](shared_port_recursion.md#2-a-uniform-circuit-estimate-in-the-presence-of-exterior-edges) on just the counted terms. Use common density \(c=n^{-o(1)}\le 1/2\), bands of ratio \(1+c/2\) and trimming \(n^{-\epsilon/4}\). The set-aside terms number at most \(n^{\epsilon/4+o(1)}\). Their baselines with their following runs are each at most \((M+2L)n^{o(1)}\) by (1), hence total \(o(b)\). Each retained term and following run costs at most \(d+L\le p n^{o(1)}\). Thus the sum P of retained maxima is at least \(b n^{-o(1)}\). Vary just those terms at fixed actual pairs. The resulting integer interval on the one circuit begins between b and \(b+P n^{-\epsilon/4}+n^{o(1)}\), ends at least at \((1-n^{-\epsilon/4})P-n^{o(1)}\), and has width at least \(cP/2\). In particular \(P=O(b)\) by dyadic exclusion. The interval starts within \(b n^{-\epsilon/4+o(1)}\) of b and reaches at least \(b+b n^{-o(1)}\).

Put half the price of each turn on each of its two edges and price all remaining edges one. The maximum charge is at most \(A_0 n^{o(1)}\), and Z has at least \(n^\epsilon\) edges eventually. Use [the weighted edit](shared_port_weighted.md#1-weighted-edit) at \(\delta=\epsilon/20\). Any changed old turn has lost at least one of its edges. Its new baseline at that site, if visited, is nonnegative. Consequently one obtains a strictly shorter circuit in G with new baseline at least \(b(1-2n^{-\delta})\). Repeat on the new projected circuit if still above threshold. If an initial baseline exceeds \(A_0 n^{3\epsilon}\), take a dyadic in \([2A_0 n^{2\epsilon},4A_0 n^{2\epsilon})\). At the first crossing below \(1-n^{-2\delta}\) times this dyadic, the baseline is still above threshold and at least \(1-O(n^{-\delta})\) times the dyadic. Its physical interval therefore contains the dyadic. Such a crossing occurs because projected circuit length decreases strictly. This contradiction proves \(b\le A_0 n^{o(1)}\).

For all Z use the same band argument at trimming \(c/10\) on the counted terms. Keeping the others at baseline and comparing upper endpoint with twice lower gives \(\sum p\le O(b+n^{o(1)})\) after at most \(n^{o(1)}\) omissions, as in the cited interval calculation. By (1) every large name is counted and costs at most \(p n^{o(1)}\) in the \(\mu_i\) sum or at most M if omitted. This proves (4).

## 3. From (4) to bags

Set \(H=L^4+L(R+|S|+|D_0|)\). Suppose (2) fails, using the permitted weights at large names. Take robust terminal mass \(h\ge H n^\epsilon\) as in [the weighted selection](shared_port_linear.md#3-a-robust-block-for-weighted-bags). The omitted set \(D_0\) costs \(o(h)\) and is kept deleted. At total weight \(o(h)\) deleted, the current central block has a cycle of weight \(\gtrsim h\).

While \(M>H n^{6\gamma}\), for fixed \(0<\gamma<\epsilon/20\), apply (4) with \(t\le R n^{4\gamma+o(1)}\). This gives \(L\Lambda\le H n^{4\gamma+o(1)}\). Every central cycle uses at most \(n^{\gamma+o(1)}\) large names with \(\mu_i>M n^{-\gamma}\). Disable them by [the marked-link step](shared_port_recursion.md#5-disabling-all-the-most-expensive-names), which applies to an arbitrary central block regardless of the direct edges within Y. This costs \(n^{4\gamma+o(1)}\) incidence sites. Replace each deleted name by all its actual F-neighbors, through R labels each. The restored isolated names cannot affect the block. The next M, if still above the stopping threshold, has decreased by at least the factor \(n^\gamma\). There are only \(O_\gamma(1)\) steps, preserving the t bound.

At termination (4) bounds every cycle weight in the remaining central block by \(H n^{6\gamma+o(1)}\), since at a baseline of b there are at most b non-large sites on the projected circuit. Indeed each passage has price at least two and every ordinary edge costs one. This contradicts the weight lower bound. The centroid transfer for (3) is [the usual one](shared_port_linear.md#4-iteration-and-transfer), directly retaining the edges within Y and paying at most R labels for each bag name. No cover of those direct edges is added.

## 4. A test via the true through cores

Suppose \(n\le 2N\) with strict comparisons below N and the inputs of [the global proper count](shared_cell_count_global.md) and [the private test](finite_private.md). For an admissible pair x,y at i let Q be the set of all open sites on proper x,y passages in \(U_i\), and write
\[
        a_Q=|\{v\in Q:v\text{ sees }U_i-Q\}|,\qquad
        r_Q=1+|Y_i|+z_i+a_Q
\]
where \(z_i\) counts sites low in X in the original region. Use \(r=\max(1,\max_Q r_Q)\).

The induced Q is connected and every component of \(U_i-Q\) meets at most one Q site by adjacency. To see this, adjoin x,y to Q with their incidences and add the marker xy. Every site lies on a cycle through the marker, so this graph is 2-connected. Every Q site already lies on an allowed passage. If a component off Q has two different neighbors there, use disjoint approaches from them to x,y in the augmented graph. They cannot use the marker because the two paths reach different terminal sites disjointly. Joining through the component gives a forbidden new member of Q. Thus each off-core component has at most one attachment to Q. Since \(U_i\) is connected, so is Q.

Call an admissible pair small in this test when
\[
                              |Q|\le C_* r_Q
\]
for the constant required by [the unit test with joint losses](shared_cell_compact.md#2-a-unit-on-the-same-actual-pair). Take D at least one bounding the sum of the **number** of small turns and direct Y edges on every simple path in \(F-D_0\) between labels having only small turns. Let
\[
          L=\left\lceil (C_*+3)(D+1)r\ln^2(2n)\right\rceil .
\]
Make the small turns untested. Their individual baseline is at most \(|Q|+1\), so the path condition holds. Every other admissible turn has a unit at its very same pair, with Q used in the private test. When \(p\le L\) take such a turn short adjustable. Otherwise it is counted. Indeed work on \(X[Q\cup Y_i]\) with the other labels omitted from the menu. The actual low count in Q here is at most \(z_i+a_Q\), so the count proof gives \(|A|-1\ge p n^{-o(1)}\) by the choice of L.

One sufficient extra check for (1) is
\[
          \mu_i\le (L+\min p)n^{o(1)}                          \tag{5}
\]
on each name with any admissible turn, taking the minimum over its admissible pairs. Declare a name large if all admissible pairs are counted and their list is nonempty. At such a name \(\min p>L\). Otherwise a nonempty list includes a pair with \(p\le L\), so (5) verifies the other half of (1).

For an elementary check of (5), suppose that for each Q every label of the name has a foot meeting Q or at U-distance through \(L n^{o(1)}\) of Q. Then the diameter of Q is at most \(3p\). Indeed take two vertices on possibly different x,y passages in Q. If the open parts intersect, connect them at cost at most \(2p\). If disjoint, connect the open parts by a shortest path in Q between them. This connection has cost at most p, by using the first passage from x to the connection and the second afterwards to y. Thus the two vertices are at distance at most \(3p\). Connecting any two labels via their nearby feet proves (5). This applies in particular if every Q is the whole region, without requiring the region to be 2-connected.

## 5. Actual disjoint paths of small through cores

Here is a version with neither (5) nor a condition on the maximum number of regions at any label. Assume X is 2-connected with binary cycle space generated through \(s=n^{o(1)}\) and with the inputs of §4. Put
\[
           I=\max_i(1+z_i+|E_X(U_i,Y_i)|).
\]
This counts true incidences **at one region**, so may be larger than its number of different labels. At each off-core component in §4 another Y incidence is necessary, since otherwise its one attachment would be a cut site of X. Thus \(r_Q\le 2I\). Also every admissible proper minimum is at most \(2+sI\). Indeed the two selected labels have an exterior connection. Use prescribed feet in \(U_i\) and connect them by the walk through those labels and the exterior. By [incidence parity](expander_cell_wave.md#1-an-inside-forest-for-all-substitutions) the feet lie in one class of the graph on all boundary feet of \(U_i\) with steps at intrinsic distance at most s. This class has at most I sites, proving the estimate after simplification. Hence (1) holds on the empty large list when using \(2I\) in place of r.

Fix \(D\ge1\) an integer. Choose a maximal family of q pairwise **vertex-disjoint** simple paths of F between labels, with exactly D terms apiece. Here each term is one direct edge within Y or one admissible small turn of §4. Then
\[
 \boxed{\qquad
       1+\operatorname{tw}(F)
            \le \big[(DI)^4+DI(|S|+qDR)\big]n^{o(1)} .
       \qquad}                                                   \tag{6}
\]
Indeed place into \(D_0\) all labels of the chosen paths and all labels adjacent to names on those paths. This costs \(O(qDR)\), and every simple path in \(F-D_0\) made of the indicated terms now has fewer than D terms. Any longer one would have an initial subpath contradicting maximality. Use the §4 test with the omitted list \(D_0\) and with \(2I\) in place of r. Equations (2) and (3) give (6) and a physical separator upper bound R times its right hand side.

Every member of the chosen family has a true lift between the same real labels of length at least D and \(O(DI)\), with all lifted paths pairwise vertex-disjoint. Within each visited name **every** eligible physical passage between the two chosen labels has its open part in a set of order \(O(I)\), even if the region itself is enormous. Use any realization there. No omission of labels has been applied inside this lift.

As an example, suppose \(I,1+|S|=n^{o(1)}\) and the incidence width \(h=1+\operatorname{tw}(F)\) grows at least as a fixed positive power of n. At any fixed \(0<\eta<1\) take \(D=\lfloor h^{(1-\eta)/4}\rfloor\). Then (6) forces at least \(h^{(1+\eta)/2-o(1)}\) disjoint paths of D terms each. The conclusion includes direct label edges. When V covers at least \(3m/4\) vertices of a parent of order m, with each open region at most \(m/2\), one can test the actual separator against \(\alpha m/8\) by [grouping small components](port_depth.md#3-consequences-for-the-lower-selection). Here \(\alpha\) is the parent's vertex expansion. For an induced parent containing V, any deleted sites outside the parent can simply be ignored in the test. No radial ball growth is assumed.

Neither (5) nor the incidence cap in (6) is guaranteed after deleting high shared labels. In particular one label may have many different neighbors in the same private component. The unresolved cases include long true paths on which all admissible through cores are tiny. A condition just on the total order of each closed cell would not discharge this alternative.

[Finite checks](shared_port_runs_check.py) and [receipt](shared_port_runs_check.txt) test the open sets at different turns, interruptions at actual omitted sites, and the passage and deletion counts.
