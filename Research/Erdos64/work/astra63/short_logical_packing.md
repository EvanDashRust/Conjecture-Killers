# Linear packing of bounded logical cycles with arbitrary private prices

29 December 2026 UTC. Written quantitative argument. Its main inputs are the [direct selected crossing bound](polynomial_active.md), the [physical high-girth theorem](explicit_girth.md) and the [mixed power access count](dyadic_access_bank.md) from [signed connectors](signed_connector_packing.md). These are previous written results. The constants below are absolute, expressed in terms of the fixed balanced-subdivision constants. They do not depend on a first failure, maximum degree, price cap, gap ratio or packing cardinality. No numerical value of the subdivision constants or exhaustive search is claimed.

## Statement

Use a finite simple logical graph on a set \(U\) and an external set \(Z\) disjoint from it, with \(|U|+|Z|\le N\) for the one-defect minimum. Every site of \(U\) has degree at least three counting \(Z\). Edges are bare units or supply a full positive integer interval \([l,2l+1]\). Independent sums around each simple cycle avoid every power of two at least four. This applies to any induced region of a real opening with all its external neighbors, after putting the two marker ends outside the region. Use only the true intervals guaranteed by the private slot model.

There are absolute \(g,C_*\) such that
\[
           \operatorname{girth}(G[U])>g\quad\Longrightarrow\quad
                    |U|\le C_* |Z|.                             \tag{1}
\]
A forest has infinite girth. If some sites of \(U\) have degree below three, move them to \(Z\) first. As a result, for every maximal packing of cycles of length at most \(g\) **inside** \(U\) with \(p\) members, and \(b\) low-degree exceptions in \(U\),
\[
                  |U|\le C_*|Z|+(C_*+1)(gp+b).                  \tag{2}
\]
This uses the union of the packed cycles as an additional boundary. In particular in each opened atom with at most two exceptions and order \(n\ge4(C_*+1)\), a packing with at least \(n/(2g(C_*+1))\) disjoint short cycles is compulsory. Thus \(q=\Omega(n)\), improving the rank-only \(n=O(q\log(q+1))\) at [pinned density](pinned_density.md). The cycles here have bounded **logical** length. Any disjoint packing lifts through private slots. It need not extend to a maximum packing with a particular tie-break.

## Fixed constants

Take \(C=2^{2^{39}}, T_0=2^{48}\) from [explicit girth](explicit_girth.md). Set
\[
 P=64C,\qquad a=64P,\quad t=a^2,\quad L=16t,\quad
 J=\lceil\log_2(16LP)\rceil .
\]
Let \(D_1\) be the first power at least \(4(L+3)\), \(D_i=2^{i-1}D_1\) through \(J\), and \(T=D_J,\ s=T+2\). Put
\[
  \beta=\frac1{1000P(T+3)},\qquad
  C_1=s(3K+2\lceil\log_2(4s)\rceil)
\]
with \(K\) the threshold in [the access count](dyadic_access_bank.md). Define
\[
 r=\lceil12/\beta\rceil,\qquad d_0=4,\qquad
 d_{i+1}=\left\lceil 2000(C_1+1)d_i^2/\beta\right\rceil\quad(0\le i<r),
 \qquad C_*=d_r,\qquad R=\lceil 200 d_r^2/\beta\rceil.
\]
Let \(\mathcal P(x)\) be a nondecreasing polynomial upper bound on edges per vertex in a simple projection by disjoint radius-\(x\) trees with one direct active crossing per edge. It exists by [polynomial activation](polynomial_active.md) for the nonbare edges here. Fix a positive integer \(h\) such that
\[
  2^{h-1}>\mathcal P(2R+(4R+1)16(2h+1)),\qquad
  g=(4R+1)(16(8h+2)+1)+2T+T_0 .
\]
Such an \(h\) exists by polynomial growth. All parameters have been chosen before seeing the graph.

## Deleting hubs and blocking short power paths

Suppose \(n=|U|>C_*|Z|\) and the girth in (1) is larger than \(g\). Keep a minimal set of edges preserving the required degrees on \(U\). There are at most \(3n\) retained edges, since each must have a degree-three end in \(U\). Continue to use just these. For some \(0\le i<r\), the total degree at sites of \(U\) of degree in \((d_i,d_{i+1}]\) is at most \(\beta n/2\) by disjointness of the ranges. Call these the intermediate sites and put \(d=d_i\).

Take \(Y\) to consist of \(Z\) and all sites of \(U\) of degree above \(d_{i+1}\). Then \(|Y|\le7n/d_{i+1}<N\). Write \(F=G[U\setminus Y]\) in the retained graph. Use [the access exclusion](dyadic_access_bank.md#local-exclusion-after-a-cut) at \(s\) on \(Y\), giving sites \(B\subseteq V(F)\) with
\[
             |B|\le C_1|Y|<\frac{\beta n}{200d^2},\qquad
             \sum_{v\in B}\deg_Fv\le d|B|+\beta n/2<\beta n .      \tag{3}
\]
For nonbare edges use the given intervals throughout. No allowed path of logical length at most \(s\) through \(F-B\) between two boundary contacts, including its two spokes, can hit a power of two at least two. A return with coincident labels is tested only when it is a real simple cycle.

Call sites of \(F\) with a neighbor in \(Y\) marked. Each site off \(B\) has at most one such neighbor. Two different neighbors would give a two-slot path whose interval hits a power, including two for two bare units. Thus off \(B\) all degrees in \(F\) are at least two, and unmarked sites have degree at least three. No path of length two in \(F-B\) has two marked ends. With spokes the four slots are all bare and give four, or include an active edge and give \([l',u']\) with \(l'\ge4,\ u'\ge2l'-2\), which contains a dyadic. This works for different boundary labels by (3) and the packing exclusion, and for equal ones by the cycle test.

## Few internal nonbare edges

We prove that at most \(\beta n\) edges of \(F\) are nonbare. Otherwise more than \(\beta n/2\) of them have both endpoints of degree at most \(d\) in the retained graph. Greedily keep an induced matching among these candidates, deleting candidates meeting either endpoint or a neighbor of either endpoint at each choice. This deletes at most \(2(d+1)d\le4d^2\) candidates per step. The matching size \(m\) exceeds \(\beta n/(8d^2)\).

Delete this matching temporarily. Every component of order less than \(R\) that misses \(B\) is a tree by girth. It has at least three matching incidences. Indeed if there were at most two, the degree sum in \(F\), at least twice the order, would force exactly two and every site would have degree two in \(F\). Such a tree would be a path made of marks. A singleton cannot have two matching incidences. At least three sites give a marked pair at distance two. In the two-site case the sites cannot be endpoints of the same deleted edge by simplicity, or of different matching edges by inducedness. Thus the number of small components is at most \(2m/3+|B|\).

Keep each small component as a part. In every larger component partition into connected parts with tree radius at most \(2R\) and size at least \(R\) by taking nearest centers from a maximal set at mutual distance greater than \(2R\), using one fixed order to break ties. A center retains its entire \(R\)-ball. The total number of parts is at most
\[
                         2m/3+|B|+n/R<4m/5.
\]
Project just the \(m\) deleted active edges. A loop, pair of parallel edges or short simple circuit lifts by tree turns in the parts to a genuine simple cycle of at most \(4R+1\) edges per projected edge. A loop uses a positive return in its part, and simplicity forbids a duplicated edge. In particular the projection is simple of girth greater than \(16(8h+2)\).

Here are the remaining details of the [second compression](polynomial_groups.md#the-extra-compression). The surplus of edges over vertices exceeds \(m/5\). Remove degree-zero or degree-one vertices and isolated cycle components as available. Delete interiors of maximal chains with at least 16 internal bivalents, trimming again as needed. Each such deletion costs one surplus at a cost of at least 16 vertices, including chains returning to their start. The total lost surplus is at most \((4m/5)/16\). The remaining graph has positive surplus. Suppress the remaining bivalent chains. The kernel has minimum degree at least three and girth greater than \(8h+2\), since each edge cost at most 16 steps. It is simple.

If the kernel has \(v\) sites, repeat the nearest-center construction with radius \(2h\). Each part now contains a tree ball of at least \(2^h\) sites. Each part induces a tree and the contracted graph is simple by girth. Contraction preserves the surplus, which is at least \(v/2\). The resulting density is at least \(2^{h-1}\). In lifting, assign interiors of suppressed chains to one endpoint, retaining one crossing per interpart chain. This gives tree radius at most \(16(2h+1)\) before lifting the first partition, and at most \(2R+(4R+1)16(2h+1)\) in \(F\). All final crossings are original nonbare matching edges. This contradicts the direct projection bound at \(h\). This step needed no control of the prices along the turns.

## Boundary spokes of bounded access

Let \(A\) consist of sites outside \(B\) in \(F\) with a nonbare spoke to \(Y\). Denote its interval by \([c,2c+1]\) at such a site. We show \(|A|<n/P\). Run a stationary nonbacktracking walk in \(F\), reversing at leaves. A uniform directed edge stays uniform by summing the incoming transition probabilities. There is an edge since outside \(Y\cup B\) there are sites of \(F\)-degree at least two. Keep a window of \(T+1\) vertices \(v_0,\ldots,v_T\), with the incoming edge to \(v_0\) also known. A good window misses \(B\) on those vertices and uses only bare edges for its \(T\) steps. Its vertices are distinct by girth. With \(e=|E(F)|\), a union bound gives
\[
                2e\,\Pr(\text{not good})\le(3T+1)\beta n          \tag{4}
\]
by (3) and the internal nonbare edge bound.

Fix \(1\le c\le L\) and consider the event of a good window ending at a site of \(A\) with that value of \(c\). For every \(1\le i\le J\), put \(k_i=D_i/2-c\). At both times
\[
                           T-k_i,\quad T-(k_i-2)
\]
any prefix allowing success has **only one** possible successful next edge. Indeed two continuations from this prefix using different next edges reach two different end sites without ever meeting again, by girth. They form a bare path of length \(2k_i\) or \(2(k_i-2)\) between those sites. At both ends use \(c\) in the first case and \(c+2\) in the second. These options are in the interval even for \(c=1\). The total is \(D_i\) on a path of at most \(s\) logical slots including the spokes. This contradicts the access exclusion. The two times are positive, below \(T\), and the pairs for different \(i\) are disjoint.

At least one time in each pair is unmarked, because the two sites are joined by a good path of length two. At that time the unique successful step has ordinary conditional probability at most \(1/2\). To see the product bound directly, fix the initial directed edge. If success is possible, run instead the uniform process among the next edges still permitting success. Every successful trajectory then has new probability at least \(2^J\) times its original one. Summing and averaging over initial edges gives
\[
                 \Pr(\text{good},\,v_T\in A,\ c(v_T)\le L)
                      \le L2^{-J}\le 1/(16P).                   \tag{5}
\]
No independence between the tests at successive times is needed.

## Expensive spokes and the physical conclusion

On the first \(t+1\) vertices of any good window, consider indices of sites of \(A\) with \(c>L\). Write \(d_{ij}\) for index distance between two such sites. The connection along the window is bare. By the power exclusion, the preceding power \(E_{ij}\) for the sum of the two lower prices and \(d_{ij}\) satisfies
\[
      (d_{ij}+2)/2 < E_{ij}-c_i-c_j < d_{ij}.                    \tag{6}
\]
Indeed the upper endpoint \(2c_i+2c_j+2+d_{ij}\) must be below \(2E_{ij}\). Every \(E_{ij}\) is greater than \(2L\). This is the [four-spoke calculation](activation_hubs.md) with the new ability to use different labels simultaneously in the comparisons. Each comparison is on its own path.

There cannot be two pairs \(1,2\) and \(3,4\) of index distance at most \(a\) each, separated by more than \(2a\). Otherwise (6) gives
\[
                 0<E_{13}+E_{24}-E_{12}-E_{34}<2t ,
\]
after cancellation of all four spoke prices. This difference is divisible by the least of the four powers, greater than \(2L\), impossible. Thus there are at most \(5a+2+t/a\) such indices. If a close pair exists, remove the interval between it and \(2a\) additional positions at each side, at most \(5a+1\) positions in all. The remaining indices are mutually farther than \(a\). Without a close pair the spacing bound applies directly.

Average over positions \(0,\ldots,t\), using stationarity for the unconditioned walk. The large-access probability at any fixed time is at most \(7/a+\Pr(\text{not good})\). Together with (4) and (5), and since \(2e\le6n\), this gives
\[
 2|A|\le 6n\left(\frac{7}{64P}+\frac{1}{16P}\right)
                    +2(3T+1)\beta n <2n/P .
\]
The left inequality uses degree at least two at every site of \(A\).

Finally keep **only the bare edges** on the same vertices. This graph is dyadic-free. The set \(V(F)\) has girth greater than \(T_0\), outside neighbors only in \(Y\), and at most \(|B|+|A|+2\beta n\) vertices of degree below three in this bare graph. All lost spokes outside \(B\) that cost a degree are accounted for by \(A\). The [physical high-girth theorem](explicit_girth.md) is applicable at order at most \(N\). It gives
\[
          n-|Y|\le |V(F)|\le C\bigl(|Y|+|B|+|A|+2\beta n\bigr)
                  < n/2 .
\]
But \(|Y|<n/2\), a contradiction. This proves (1) and hence (2).

## What is and is not forced

The comparison through \(N\) enters at the equal-power projections and at the final bare graph. The proof never demands a power at a particular price of an unexpanded logical edge. The short-cycle packing is obtained by deleting logical vertices. Their degree sum need not be small. This is why replacing (3) by a raw count of removed stars would not justify the conclusion.

With the additional three-neighbor and small-mark hypotheses of [weak activation](weak_activation.md), its tightness by number for **chosen weak intervals** has a further consequence. Fix any such choice per active slot, with bare lows one. In a growing sequence of opened atoms take a packing as in (2) of size at least \(\alpha n\), \(\alpha=1/(2g(C_*+1))\). For a fixed sufficiently large lower-price cutoff there are fewer than \(\alpha n/2\) edges above it eventually, by that theorem. Discard each cycle meeting one. All remaining cycles have actual simultaneously realizable physical lengths bounded by \(g\) times the cutoff, by choosing their lows. By thinning, a linear number have the **same** physical length. They can also be taken off any fixed number of named sites, or off all logical sites above a sufficiently high fixed degree by the linear edge bound. The cutoff here is not evaluated. No bound on the remaining options of the slots, common usable order of turns, or packing of connectors follows just from this argument.

In particular this result does not exclude an unlimited supply of bounded parents. It is a structural constraint on growth, not a finite solution of the unrestricted conjecture.

## Review and finite tests

A separate reviewer checked the degree thresholds, two projection lifts, prefix bounds, four-point comparison and applicability of the physical theorem. The [finite controls](check_short_logical_packing.py) check the mixed-power multiplicity on lower prices up to 1024 and signed costs up to ten, test the four-point residuals and forced transition calculation, and exercise the matching argument on random trees and planted components. [Receipt](check_short_logical_packing.txt). These tests include smaller arithmetic models for the constant ledger. They do not enumerate all logical graphs or instantiate the extremely large displayed constants. The argument and its review are not Lean proofs.
