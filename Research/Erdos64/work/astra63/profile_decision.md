# A finite test on all intact-piece reductions at once

This combines [the profile rank argument](intact_rank.md) and [optimal series interfaces](series_interfaces.md). The test is exact for the stated notion of preservation. Its size is independent of the path lengths inside the pieces, including any vertices deep inside them. It does not decide whether a different assignment that only lifts dyadic cycles exists.

## A uniform order bound for the auxiliary graph

Use the loopless annotated multigraph of the rank argument with q distinct names available. Each name means an intact ordinary piece. Require a nonempty 2-connected formal graph K with a name and installed degrees at least three except at most one bivalent. A digon is allowed for formal cycles. The ordinary edges must be simple and dyadic-free. Every formal circuit containing a name must have one of the original profiles: exactly the specified set of different names and total extra ordinary price. In particular we are not fixing an order of use around such a circuit. Let T be the maximum extra price over the prescribed profiles. If there are no such profiles there is no K. The target is an earlier comparison by order first and edge count second, so once K is found keep track of the actual individual orders and sizes.

As in the rank proof one may look directly for K, an eligible end block. Any name appears at most once in K, since any two edges of K are on a common circuit. An eligible all-ordinary end block would already give a separate one-defect comparison. The same applies to any nonempty subgraph of ordinary edges of minimum degree at least three. The following bound therefore uses the usual alternative: find such a separate comparison or impose that this ordinary graph is 2-degenerate.

Every circuit in K has length at most \(l=2\max(2,q+T)\). This is immediate for a mixed circuit. For a bare circuit B choose a simple circuit through some named edge and one edge of B. The portion containing that named edge between consecutive hits of B is a path between two distinct sites of B, internally missing B. Closing by each of the two arcs gives mixed circuits, so their two lengths bound the entire length of B. Between any two sites the distance is at most l by a common cycle.

Any simple path has length at most \(l^2\). Take a shortest connection between its ends. Each consecutive pair of its hits on the given path has positions at distance at most l there, by closing the intervening section or using a shared edge. Summing along the shortest connection proves the bound, regardless of the order of hits. Hence a depth-first tree has at most \(d=l^2+1\) levels.

Mark all named endpoints and the possible physical bivalent at formal sites, at most \(2q+1\) marks. At a node of the depth-first tree, at most \(2q+1\) child subtrees contain marks. All the other child subtrees have only ordinary edges internally and to the ancestor stack through that node, and all sites in those subtrees are full. Each such subtree touches the stack. Keep just them with their stack incidences. By 2-degeneracy an incident stack site has at most two incidences. Delete that site and the subtrees it touches and repeat. The remaining subtree degrees are still full. Thus there are at most \(2d\) further children. In particular the order of K is at most
\[
                     \sum_{j=0}^{d-1}(2q+1+2d)^j .
\]
This also works when the original unrepresented slots contain cycles, such that one set of names may admit several different extra prices. One may enumerate up to this very conservative finite bound, using the true price profiles of the logical circuits and the order and edge bills of the installed pieces. No limit in N is involved.

## An exact subspace test when unrepresented edges form a forest

Take the rank setting, so the set of original edges carrying no names, including the real marker return, forms a forest. Now K can have no ordinary-only cycles by the [bare block argument](intact_rank.md#no-cycle-of-just-ordinary-edges-inside-k). With k names and b ordinary edges in K,
\[
                         b+1\le |V(K)|\le(2b+4k+1)/3 .
\]
Thus \(b\le4k-2\). The following gives an alternative to enumerating all graphs. The tests are stated in terms of binary linear subspaces, the actual extra-price counts and the numbers of cyclic blocks. They include any image rank loss allowed by the rank inequality.

1. Select a nonzero subspace Z of the binary cycle space of R. For each original edge e write \(f_e\) for its coordinate functional restricted to Z. For every nonzero functional f on Z place
   \[
                 k_f=\sum_{e:\ f_e=f} k_e
   \]
   pieces in its list, with their original names. Require \(k=\sum k_f>0\). Choose nonnegative numbers of ordinary edges \(b_f\) with \(b=\sum b_f\le4k-2\).
2. Use the distinct nonzero coordinates \(\mathcal F=\{f:k_f+b_f>0\}\). For each \(u\in Z\) its support on these coordinates is \(S(u)=\{f\in\mathcal F:f(u)=1\}\). This representation is injective, since the named coordinates alone determine each original even set. Use all minimal nonempty supports.
3. Require that for each such minimal support the original even set u itself is one simple circuit in R, and
   \[
                         \sum_{f\in S(u)} b_f
                                  =\sum_{e:\ f_e(u)=1} t_e .
   \]
   This is tested on the given R. No nonminimal support needs an extra-price equality.
4. For more than one coordinate require a 2-connected loopless multigraph on the edge set \(\mathcal F\) with precisely the minimal supports as its simple circuits. This is a finite test: enumerate endpoint assignments on \(1+|\mathcal F|-\dim Z\) vertices. For just one coordinate use a single ring as the separate case.
5. For f in \(\mathcal F\) let \(d_f\) count the components of the graph on the other coordinates whose adjacencies mean co-occurrence in a minimal support avoiding f. This counts zero for an empty graph. Require
   \[
               \sum_{f\in\mathcal F}(b_f-k_f-d_f)_+\le1.          \tag{1}
   \]
   Finally, writing \(v_i,e_i\) for actual order and size of the used pieces, require the pair of bills
   \[
                \left(1+k+b-\dim Z+\sum_i(v_i-2),\
                                  b+\sum_i e_i\right)
   \]
   to be strictly earlier than the original order and size in lexicographic order.

These conditions are necessary and sufficient for an earlier K of the indicated type.

### Necessity

Take for Z the image of K from the rank proof. The linear injection identifies each edge of K with a nonzero test on Z. A named edge has the test of its original slot, with all names of an activated slot used once. Use \(b_f\) equal to the number of ordinary K edges with that test. A nonempty even set is a simple circuit exactly when it is minimal in support. Grouping identical nonzero coordinates preserves inclusion, giving the third test.

For the fourth test contract all but one edge from each series class. The contracted edges form a forest since no original cycle can lose an entire participating class. Projection of the binary cycle space is injective by that forest condition and surjective by the rank formula after contracting a forest. Support inclusions are unchanged. The contracted graph therefore has exactly the indicated circuits. It is connected. Any two remaining edges lie on one circuit, excluding a loop or a separating vertex when more than one coordinate remains. Each class in K contributes all its edges or none on each simple circuit, so \(d_f\) counts its surviving cyclic blocks as in [the optimality proof](series_interfaces.md#exact-optimality-for-the-same-circuit-data). That proof gives (1). The order bill is the usual rank formula and the sum of the installed private interiors.

### Sufficiency

On the graph of step 4 use the \(k_f\) pieces and \(b_f\) ordinary edges as a string on edge f. Every circuit uses the prescribed original names and ordinary total by steps 2–3. No class is empty. Different coordinate tests are different on some minimal support, since such supports span the cycle space. Thus the classes before installing the strings are single coordinates. The full reassembly of [series interfaces](series_interfaces.md) applies, giving at most one bivalent by (1) and keeping the order bill. It also applies when different formal edges have parallel ends: the proof by bridge trees and equal circuit memberships only needs a loopless 2-connected graph, including cyclic digon blocks in the count. If a pair of physical edges were duplicated by the installation or reassembly, their two-edge circuit would have an old profile of physical length two, impossible in the original simple graph. The one-coordinate case uses the ring rule with the same length-two exception excluded. The terminal edges travel in different positions only as prescribed by the reassembly. An internal dyadic is unavailable, and every crossing length is an actual original circuit length. This is the required earlier graph.

## Which extra identifications of classes could help?

There are two further restrictions on this test.

**Uniqueness of the ordinary counts.** Once Z and its represented coordinate set \(\mathcal F\) are fixed, there is at most one solution for all \(b_f\). If two solutions differ by \(a_f\), the sum \(\sum_f a_f f(u)\), evaluated over ordinary integers, is zero on minimal supports. Every support splits into disjoint minimal supports by successively subtracting a contained minimal vector. Thus the same equation holds at every u. Multiply by \((-1)^{f(u)}\) and average over Z to isolate \(a_f\), as in the [rank proof](intact_rank.md#the-last-equality-with-one-free-join). This also gives the unique answer by inspection if all nonzero original edge tests \(f_e\) are represented:
\[
                              b_f=\sum_{e:f_e=f}t_e .            \tag{2}
\]
In that case no additional coordinate can occur. The hypothesis is automatic if all activated edges carry names, or if the only activated unnamed edge is the marker and its test belongs to \(\mathcal F\).

**The subcubic case with all tests represented.** Let U be the activated part of R. It is the union of the simple circuits used in step 3. Suppose its maximum degree is at most three and every nonzero original edge test is represented. Every two original activated edges lie on a common circuit in U by the common-circuit property of the formal graph and step 3. In particular U is 2-connected. Suppose U is not a single cycle.

The partition into \(P_f=\{e:f_e=f\}\) groups together entire original series classes of U, as Z is a subspace of the even sets of U. For any f, a simple circuit of the coordinate graph avoiding f has an image avoiding \(P_f\). Through every other coordinate there is such a circuit, by distinctness of the binary tests. Its image contains every original edge of that coordinate. Thus the cyclic blocks remaining in the coordinate graph after f is dropped map to connected unions of cycles covering \(U-P_f\) apart from isolated sites. Different such unions have disjoint edges because they have disjoint coordinate sets. They are even vertex-disjoint, since each would require at least two incident edges at a common site and U is subcubic. Consequently
\[
                 d_f=\#\{\text{nontrivial components of }U-P_f\}.
\]

Every bivalent site of U has both edges in one original class. No cubic site has two edges of \(P_f\), since the third would have zero test by evenness. Suppress the bivalents with both edges in \(P_f\). The residual edges of \(P_f\) number
\[
          m_f=\sum_{C\subseteq P_f} b_C ,
\]
where C runs over the original series classes and \(b_C\) has the meaning in [series interfaces](series_interfaces.md). Indeed \(U-C\) is bridgeless and subcubic, so has no articulation in its nontrivial components. This gives \(b_C=|C|-\beta_C\) there. Contract the nontrivial components of \(U-P_f\) after the indicated suppressions. The resulting connected multigraph on \(d_f\) sites is Eulerian, since a circuit activating f traverses every edge. Thus \(m_f-d_f\ge0\), and equality would give a single ring. In that case all edges of \(P_f\) were already in a single original class, since any cycle meeting a ring edge must use them all.

Set \(x_C=t_C-k_C-b_C\) with signs retained. By (2), the new contribution in (1) equals
\[
                       \left(m_f-d_f+\sum_{C\subseteq P_f} x_C\right)_+ .
\]
Hence to improve the original minimum bivalent count, at least one grouping must join a positive \(x_C\) with total negative credit **strictly greater than \(m_f-d_f\)**. Every actual merger has \(m_f-d_f\ge1\). A merger with just one unit of negative credit can never help. This conclusion is independent of the sizes of the individual pieces. The argument for disjoint unions of projected cycles uses the degree-three bound and does not silently apply at high shared sites.

## What can be gained in a nonsaturated quotient

If equality of ranks and charges holds on the activated original support, the test reduces to its original class data and the interface formula. When it does not, step 2 makes the additional identifications of previously different incidence classes explicit. A nonzero rank loss costs three units in [the rank inequality](intact_rank.md#accounting-on-all-even-sets). Thus the remaining reduction cannot be inferred from quotient edge density alone, even when [the gap of Vivian 296](https://github.com/EvanDashRust/Conjecture-Killers/blob/75852ad70c78dea8ff7538981abcb9f0eacc5adb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-296.md) applies. This procedure tests whether the specified kind of comparison exists. It does not establish that one always exists.

The [marker-parity and switch argument](class_switch.md) proves that the represented-test hypothesis is automatic when every real slot is nonbare. It also identifies the higher-contact configuration required for a grouping to benefit from dispersed credits. See its [finite control](check_class_switch.py) for the support identities.
