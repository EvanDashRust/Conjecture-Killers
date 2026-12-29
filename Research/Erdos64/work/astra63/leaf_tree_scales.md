# Four scales of labels in one tree

29 December 2026 UTC. Written consequence of [the replica test](leaf_label_recurrence.md#1-a-finite-pattern-can-be-repeated-with-its-actual-label-names). The later stationary argument is unnecessary here.

Use a logical tree off \(Y\) touching disjoint bounded leaf blocks only at their joints. A label role chooses one of a block's interior spokes to \(Y\), with its variable passage from the joint. Fix uniform bounds on the logical sizes and number of roles per leaf. The prices on the tree, blocks and spokes may be arbitrary. If a route to the chosen label uses an active slot, select that route at its chosen lower \(a\), its increment of one, and its full weak sum interval for the large-distance test. The signed cost is at most the number of logical steps. Otherwise use the bounded bare menu from the leaf lemma, of difference gcd one or two, and its minimum \(a\). In either case the menu after subtracting \(a\) comes from a fixed finite list. This is the same arm convention as [replica tours](replica_tours.md). Require disjoint copies off \(Y\) of the tested finite pattern with the same **actual label names** on all the leaves and the same chosen prices. It suffices to have at least six copies and at least as many as the labels being tested. A simple projected cycle uses each label only once and one private replica per edge.

## The obstruction

Fix \(1/2<\alpha_1<\alpha_2<\alpha_3<\alpha_4\le1\). In a tree of logical diameter \(O(H)\), it is impossible, for \(H\to\infty\), to have four collections of the indicated leaf blocks satisfying both conditions at \(s_i=H^{\alpha_i}\).

* The joints of collection \(i\) lie in a subtree of logical diameter \(O(s_i)\).
* Their label sets together contain \(\Omega(s_i)\) distinct names.

The constants are uniform. The collections need not originally be disjoint. More generally it suffices to have \(s_i=o(s_{i+1})\), \(H=o(s_1^2)\) and \(s_4=O(H)\).

Select \(\Theta(s_i)\) names per collection, one per block, all blocks and labels distinct across the selections. Process the smallest scale first. The earlier choices exclude only \(o(s_i)\) names at the next scale, counting also the bounded number in each previously used block. A greedy selection of a name and one of its blocks costs at most the number of names on that block. Thin within each collection so the translated arm menu is constant there. This loses only a fixed factor.

Give each tree edge its chosen lower price and add a twig for each selected label of length the minimum arm price. Denote this common tree metric by \(d\). For two roles in collection \(i\) the real lift in one replica has \(O(s_i)\) logical steps. Its lower price is their metric distance. Its signed cost at the intervals of a minimum route is bounded above by the step count. By the six-replica, seven-interval comparison, four mutually separated sites at distance at least twice the common step bound are impossible. Three balls cover each collection. Retain one such ball per scale with \(\Theta(s_i)\) roles and diameter \(O(s_i)\).

Take one representative from each of the four retained collections. By the same comparison at the overall scale some two representatives have distance \(O(H)\). Write \(A,B\) for their collections at scales \(s,t\) with \(s=o(t)\). Thus
\[
 |A|=\Theta(s),\quad |B|=\Theta(t),\quad
 \operatorname{diam}A=O(s),\quad \operatorname{diam}B=O(t),
 \quad\max_{a\in A,b\in B}d(a,b)=O(H),\quad H=o(s^2).
\]

Order each collection so its consecutive distances sum to \(\Omega(s^2)\) and \(\Omega(t^2)\), respectively. Indeed a set of roles of one menu with **physical metric diameter** \(D\) has cardinality at most \(C(D+1)\) by the cyclic-order argument in [Section 2 of the recurrence note](leaf_label_recurrence.md#2-a-linear-bound-independent-of-the-prices-on-the-tree). That argument uses only the diameter in the insertion step, with jump at most \(2D\). Thus any ball of radius \(m/(10C)\) contains fewer than \(m/2\) of \(m\) roles of a common menu for large \(m\). For at least the first third of the ordering choose each successive role outside this ball about its predecessor. Append the others arbitrarily.

Use the cyclic order
\[
                     b_1,\ldots,b_j,a_1,\ldots,a_i
\]
with even baseline \(L_{j,i}\). The labels are distinct and each edge uses a separate replica. Vary only the \(2j\) arms at \(B\) labels. [The finite-menu sumset argument](repeated_leaf_groups.md#1-a-linear-number-of-different-label-sets) gives all even prices on
\[
                        [L_{j,i}+W,L_{j,i}+2j-W]
\]
for a fixed even \(W\), since the menu span is at least one. Take \(j_0=\lceil\operatorname{diam}A\rceil+W+4\), of order \(O(s)\) and eventually smaller than \(|B|\).

For fixed \(j\ge j_0\), successive insertions of \(A\) labels have increments between zero and \(2\operatorname{diam}A\) by the triangle inequality. The intervals therefore join. Their total span is at least
\[
       L_{j,|A|}-L_{j,1}\ \ge\
       \sum_{i<|A|}d(a_i,a_{i+1})-\operatorname{diam}A
       =\Omega(s^2).
\]
The successive starting prices \(L_{j,1}+W\) have increments at most \(2\operatorname{diam}B=o(s^2)\). Thus the intervals join again as \(j\) goes from \(j_0\) to \(|B|\). They start at \(O(st+H)=o(t^2)\) and reach \(\Omega(t^2)\), forcing a dyadic on one genuine finite lift.

## Complete binary branching

In an actual opening such a tree cannot be a complete binary tree of unbounded height with every leaf a distinct marked joint and every edge a **single real logical slot**. No restriction on other unused graph edges is needed.

In any full rooted descendant subtree keep the real tree slots, the leaf blocks at its leaves and their interior label spokes. Every nonroot internal tree site has three incidences, and every leaf joint has two in its block plus the tree edge. Only the subtree root among nonlabels can be bivalent. If every used label occurred in at least three of these leaf blocks, all labels would be full, contradicting the one-defect minimum \(N\). Thus some label occurs in at most two leaf blocks. This uses actual full slot expansions, without identifying different labels.

In a subtree of height \(d\ge2\) select one of its four grandchild subtrees missing this label and continue there. The labels chosen are different since each is absent in all later subtrees. Every subtree of height \(d\) therefore has at least \(\lfloor d/2\rfloor\) distinct names. Taking nested descendant subtrees of the four heights \(\lfloor H^{\alpha_i}\rfloor\) contradicts the obstruction.

Subdividing a tree edge by unsupported sites can create additional bivalents. The argument above makes no claim about those subdivisions or about a uniform bound on the full logical circumference.
