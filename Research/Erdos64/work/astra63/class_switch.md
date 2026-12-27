# A marker parity and a six-contact obstruction for lower-rank comparisons

Use [the subspace test](profile_decision.md) with its notation. Write T for the loopless 2-connected graph of step 4 with edge set \(\mathcal F\), one edge per represented nonzero coordinate. Begin with the case of more than one coordinate. The single-ring case is immediate wherever needed. Two distinct edges of T have different cycle memberships, so \(T-f\) is connected and bridgeless for every edge f. Its blocks form a chain between the two ends of f. This also follows by the [interface argument](series_interfaces.md#one-class-including-its-remote-articulations) for a singleton class. Digon blocks can occur.

## A single omitted test is impossible

Suppose a nonzero binary linear functional \(\psi\) on the cycle space of T agrees on simple circuits with a real sum of edge charges,
\[
                        \psi(C)=\sum_{f\in C}a_f .
\]
The left side is read as zero or one. Then \(\psi\) is one of the edge tests, its coefficient is one, and all other coefficients vanish.

Fix an edge f. For a block of \(T-f\), use its two through ends along the chain. If \(\psi\) is nonzero on the block's cycle space, two end paths in it have different parities when extended by fixed choices elsewhere and f. Indeed take a simple cycle where \(\psi\) is one and link the two ends disjointly to distinct sites of that cycle within the block. Keep both links and use the two cycle arcs. The resulting circuits differ by precisely that cycle over the binary field. The same argument includes a digon.

At most one block of \(T-f\) has such a change. If two did, varying the two through choices independently would give opposite diagonal sums of zero and two in the two-by-two parity table. Real additivity requires those diagonal sums to agree.

In every block choose two internally disjoint end paths and concatenate the first choices and the second choices, closing both by f to give \(C_1,C_2\). The two paths in each block give a simple cycle \(B_j\) there. Then
\[
                    2a_f=\psi(C_1)+\psi(C_2)-\sum_j \psi(B_j).
\]
At most one term on the right is subtracted as one, and the result is even by the binary symmetric-difference identity. Thus \(a_f\) is zero or one. Any two distinct edges occur on a common circuit, so at most one can have coefficient one. This proves the assertion.

Consequently **all nonzero original edge tests are represented** if at most one test of an active old edge carrying no names is missing. Indeed in the price equations of step 3 subtract the represented contributions. If one test is missing, divide through by its positive total price. Its parity would agree on all simple circuits with a real sum of the T charges, giving the contradiction. In particular this applies whenever every real slot is nonbare and only the genuine marker has no names. No condition on the price being one was used.

## What a merged class actually does

Assume now the activated original support U is subcubic, is not a single cycle, and all its nonzero tests are represented. For an edge f of T let \(P_f\) be all edges with that restricted test in U. Recall that the cyclic blocks of \(T-f\) correspond bijectively to the nontrivial components of \(U-P_f\). Every such component contains exactly the edges of the tests in its corresponding block. This follows from [the disjoint image argument](profile_decision.md#which-extra-identifications-of-classes-could-help), which needs the subcubic condition.

Suppress all bivalent sites of U whose two edges are in \(P_f\), and contract the nontrivial components of \(U-P_f\). Denote the resulting Eulerian multigraph by Q, with loops and parallel edges allowed. The edge count is \(m_f\), the vertex count \(d_f\), and put \(\alpha=m_f-d_f\). Its edges represent just the surviving links of \(P_f\). At every cubic site at most one incident edge has test f. Thus each incidence at a vertex of Q uses its own distinct boundary site in the corresponding component of \(U-P_f\), including two separate boundary sites on a loop.

There are two independently selectable matchings on the half-edges at each vertex of Q, with two important properties.

* The two matchings at a site form one alternating cycle on its half-edges. At degree two this is the repeated pair.
* **Every** combination of the local choices gives a single Euler tour on Q.

For the proof choose, separately at each block of \(T-f\), two internally disjoint through paths as in the parity argument. Every combination gives a simple circuit of T through f. In U its prescribed profile is one simple circuit using all of \(P_f\). Its edges within a particular component of \(U-P_f\) are determined just by the chosen local path there. They pair all the boundary sites by disjoint paths because this is one circuit crossing the component. The two local through paths have disjoint edge sets, so their two systems in U are edge-disjoint. They cannot share an internal site since U is subcubic. Their union is the image of the block's simple cycle, which is one simple cycle in U by step 3. Hence the two pairings form one alternating cycle. Recombining arbitrary choices proves the second property.

## A restriction where every contact count is at most four

Suppose every vertex of Q has degree at most four. Then its simple cycles form a cactus, meaning that every edge lies on just one simple cycle. Here is a direct proof which also allows loops and parallel edges.

Take an Euler tour from one choice of all the matchings. At a four-valent vertex v, changing the pairing while keeping an Euler tour necessarily joins the two incoming half-edges and the two outgoing half-edges, relative to that tour. Indeed the third pairing separates its two excursions. The change reverses one segment of the Euler tour between the two visits to v. If a second four-valent vertex w alternated with v around that tour, exactly one visit to w would reverse. Its prescribed alternative pairing would then be the separating one, so making both changes would give two circuits. This contradicts independence. There is no such alternation.

At any four-valent vertex, cutting the tour at its two visits gives two closed subtrails with no other vertex in common, by nonalternation. Repeat in each until only cycles remain. Each split joins the two parts at just one vertex and no simple cycle can cross both. This proves the cactus description. The number of its cycles is its cycle rank \(\alpha+1\).

Now any simple cycle of U projects to an even edge set on Q when restricted to \(P_f\). Hence it uses every edge of any one of the cactus cycles together. All edges belonging to that cactus cycle thus came from one series class of U, including any suppressed portions. In particular \(P_f\) merges at most \(\alpha+1\) old classes.

For each old class C put
\[
                 x_C=t_C-k_C-b_C
\]
as in the interface test. Suppose no class in U has more than one unit of unused credit, that is, \(x_C\ge-1\) for all C. In a grouping with every contact count at most four, the new bivalent contribution
\[
                 \left(\alpha+\sum_{C\subseteq P_f} x_C\right)_+
\]
cannot be smaller than the sum of the old positive parts. If there is a positive term there are at most \(\alpha\) negative ones, and otherwise the claim is immediate.

**Conclusion.** Under these assumptions any reduction improving on the original optimal interface count must exhibit an f with a connected component of \(U-P_f\) meeting at least **six** edges of \(P_f\). Its six or more distinct boundary sites support two disjoint systems of choices with the alternating and independent-tour properties above. The systems are edge-disjoint and internally vertex-disjoint, with common boundary sites. A reduction using only two- and four-contact changes cannot help in this setting. In applications where every real slot is nonbare, the preceding marker argument removes the extra represented-test hypothesis. Multiple unused credits in one class or a higher-degree activated support are separate possibilities.

The local independence alone does not exclude a six-contact pair. Take two vertices joined by six parallel edges. A one-factorization of the complete graph on six edge names supplies five disjoint perfect matchings. Choose two for one end and another two for the other. Any two different factors form a single alternating cycle, since a decomposition of six into smaller even cycle sizes would require a repeated pair. This tests the local limitation rather than graph realizability at a finite minimum.

## Verification

Run `python -B check_class_switch.py` and compare the [receipt](check_class_switch.txt). The [finite control](check_class_switch.py) checks cycle-space subspaces on the tetrahedral, complete bipartite cubic and cube caps, the parity representation statement by rational elimination, and all two-switch tests on cyclic diagrams through five repeated vertices. It also checks the six-contact matching example. The subspace rows are tested for the indicated incidence properties without claiming that every candidate code is graphic.
