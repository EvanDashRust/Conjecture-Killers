# Pass 782 — Canonical geodesic bottlenecks and an outward cost for mergers

1 January 2027 UTC. **Erdős #64 remains OPEN.** The sphere-path theorems through Pass 781 were developed using a chosen BFS parent tree. We now replace it by a canonical tree of vertices that **every** shortest path must pass. This makes the ancestor conditions independent of arbitrary parent assignments and yields a new general radial dichotomy. Where multiple mandatory-root branches merge, the new vertex cannot participate cheaply in a long flat exterior path: eligible mergers each require real outward-layer volume. No degree bound, triangle quotient or minimum-order premise is needed for these geometric results.

## 1. The mandatory-ancestor tree

In a finite connected simple graph G fix root o, depth function \(\rho(v)=\operatorname{dist}(o,v)\), and the directed acyclic graph of all shortest-path edges, oriented from depth i to i−1. A vertex a **dominates** v if every directed v-to-o path contains a. Each site dominates itself, and o dominates every site. Every nonroot has at least one strict dominator.

All dominators of a vertex lie on any one of its actual geodesics, thus have distinct depths and are linearly ordered by depth. Moreover if a,b dominate v and \(\rho(a)>\rho(b)\), then b dominates a: concatenate a fixed directed v-to-a prefix with an arbitrary directed a-to-o path. This is a genuine geodesic because depth strictly decreases, and b lies below the prefix, so must occur in its suffix. Dominance is transitive by the same argument. Thus each nonroot has a unique closest strict dominator, and these parent links define a rooted tree \(\mathcal D\) on actual vertices. Its ancestors are precisely the dominators. A parent link in \(\mathcal D\) need not be a graph edge and may skip several distance layers. It will never be used as a virtual edge below.

Let \(u,v\) be distinct actual vertices in the same sphere r, and \(a=\operatorname{LCA}_{\mathcal D}(u,v)\). Each geodesic from either vertex must pass a. There are actual directed shortest paths from u and v to a that are disjoint except at a. Indeed, otherwise directed vertex Menger, applied with a new source joined to u and v, gives a single vertex w other than the new source and a that meets all the directed paths from either u or v to a. Equivalently put unit vertex capacities on all original vertices except a, and capacity two on the two new source edges; if two disjoint paths are unavailable the unit vertex cut exists. Since the directed graph is acyclic, no cycles or non-geodesic path choices occur. Such a w is a mandatory vertex on every u-to-o and v-to-o geodesic, and has depth strictly greater than a. (It cannot be u or v, since the other start has the same depth.) This contradicts the least common dominator a.

Consequently there is a real simple physical u-to-v path consisting of those two actual geodesic arms, of total length
\[
                               2(r-\rho(a)).
\]
All its open sites have depth less than r. Crucially, **the joins for incomparable mandatory ancestors can be chosen simultaneously**. Every vertex on a directed prefix from a descendant v to its dominator a is itself dominated by a, by concatenating that prefix with any geodesic from its current vertex to o. Distinct incomparable dominators have disjoint descendant sets. Thus the separate chosen actual arm pairs inside their descendant regions have disjoint interiors and endpoints, no matter which one of the Menger choices is used in each region.

This is exactly the physical license needed by the earlier single-shift and mixed-record arguments. It is stronger than having a convenient fixed parent tree: a dominating vertex cannot be avoided by adopting any other shortest-path tree.

## 2. Canonical periodic ancestor constraints

Let P be a real path or cycle entirely outside the open r-ball, with records at sphere r and holes strictly farther away. Fix a mandatory ancestor a of height \(h=r-\rho(a)>0\) above that sphere. Give a record descending from a its actual immediate child of a **in the dominator tree** as its label. For records with two different such labels their least common dominator is a; §1 gives a real joining path of length \(2h\), internally missing P. Hence for every dyadic D>2h, any record pair separated by an actual P-arc of length \(d=D-2h\) and descending from the same a must have equal child labels. This is the physical ancestor shift of [Pass 692](Pass-692.md), with the stronger canonical labels.

For an exact-sphere path, take a to be the actual least common mandatory ancestor of *all* its sites. With \(D_h\) least dyadic strictly above \(2h\), the two shifts \(D_h-2h,2D_h-2h\) have the usual gcd \(g=2^{1+\nu_2(h)}\). The exact interval connectivity proof of Pass 692 gives period g for the actual lower dominator names once enough sites are available. For an exact-sphere cycle the analogous cyclic modulus is \(\gcd(L,g)\) by [Pass 778](Pass-778.md). This is a statement about mandatory nodes, not merely a chosen set of BFS paths. In particular a large path on which all records descend from o has at most g root-child dominator groups once both index shifts connect the residue classes.

The same two physical licenses apply to the half-period/quarter-period record arguments of [Pass 779](Pass-779.md), [Pass 780](Pass-780.md) and [Pass 781](Pass-781.md):
* different immediate dominator children of a common ancestor give an actual physical join of length 2h by §1;
* joins under distinct incomparable named ancestors are physically disjoint by §1;
* a descent to a child decreases its actual height by **at least** one, possibly more.

Every comparison uses either one ancestor join, or one join per separate incomparable role; no simultaneous choice of two paths under the same role is being assumed. The complete-slot bounds and the mixed-height parity case analysis in those passes use only these properties. In the even-height propagation cases, periods use the measured physical height of the parent, not the number of edges of the dominator tree. All descendant labels remain actual nodes. The bounds therefore carry through with the same constants.

As a consequence:
\[
\boxed{\begin{split}
 & |P|<4000(r+1)^2+4 \quad\text{for an exact-sphere path if }\nu_2(h)\le1,\\
 & L<4000(r+1) \quad\text{for an exact-sphere cycle if }\nu_2(h)\le1,
\end{split}}                                                    \tag{1}
\]
where now h is measured from the actual least common **mandatory** ancestor a. The period-two/four bounds apply because the initial shift theorem gives period at most four when \(\nu_2(h)\le1\). The initial linear shift threshold is much smaller than the displayed bounds. Thus if a path or cycle exceeds the indicated bound, its mandatory-ancestor height is divisible by four. If \(r\not\equiv0\bmod4\), such a large flat spine must be geodesically funneled through a proper actual vertex a at depth congruent to r modulo four. **Every shortest route to its root from every spine vertex passes that one vertex.** This is a stronger structural conclusion than finding a common ancestor in one selected tree. It is not a diameter cap for arbitrary layer components, and does not bound the case of a mandatory LCA height divisible by four.

## 3. Actual branch mergers, not artificial parent collisions

Call a record at sphere r **root-free** if its only dominators are itself and o. For r≥2 this is equivalent to existence of two internally vertex-disjoint geodesics from it to o by the directed vertex-Menger theorem; the r=1 definition remains unambiguous even when the single edge is the only geodesic. For a nonroot vertex v, its root-group label is the first nonroot node on its dominator chain viewed from o. This is itself a mandatory vertex, possibly v.

The exact recurrence for dominator sets in the shortest-path DAG is
\[
        \operatorname{Dom}(v)=\{v\}\ \cup\
              \bigcap_{u\in N(v),\,\rho(u)=\rho(v)-1}\operatorname{Dom}(u).
\]
Indeed every geodesic starts with one actual inward neighbor and continues with an arbitrary geodesic from that neighbor. It follows at depth r≥2 that
\[
 \boxed{v\text{ is root-free iff its actual inward neighbors
 belong to at least two distinct root dominator groups}.}       \tag{2}
\]
If all inward neighbors are in one group, that group's mandatory vertex dominates v. If at least two groups occur, their dominator sets have no common nonroot vertex. This is the precise birth of a new mandatory-root group from a merger of previously distinct groups. In particular every such site has at least two physical inward incidences. No counting of chosen parents is involved.

In addition, any inward neighbor of an open descendant of a dominator a is itself dominated by a (possibly equals a). This follows directly from the recurrence. Thus an edge between two incomparable mandatory subtrees cannot join different depth layers when the deeper endpoint is an open descendant of its own subtree root. The deeper endpoint may, however, be that subtree root itself. For the root-group partition, any actual between-group edge that changes depth has its deeper endpoint root-free: otherwise the deeper endpoint's actual first nonroot dominator would dominate its inward neighbor as well, giving the same group. Horizontal edges can of course cross groups. These statements identify actual geodesic branching and merging in the original graph, including at unbounded-degree vertices.

The same geometry is available inside a descendant set of a: depths measured from a equal the original depth differences on its dominated vertices (every shortest route to o passes through a). The shortest-path prefixes to a are exactly the geodesic prefixes through that node; they remain in its dominator region until a. This provides a potential recursive architecture for controlling bottleneck interiors and the outward routes that escape them.

## 4. A direct outward-vertex toll for merging sites on outside paths

Suppose P has p distinct sites \(v_0,\ldots,v_{p-1}\), all at depth≥r. Let Q be its actual holes (depth>r). If record \(v_i\) is root-free, then for **any** power \(D>2r\) and valid distinct index \(j=i\pm(D-2r)\), \(v_j\) must be a hole. Otherwise the two record sites have least common dominator o: the root-free site has no proper nonroot ancestor, and the other equal-depth record cannot be its descendant. Section 1 and the actual P interval then give the forbidden cycle of length D. This is true even if every intervening P site is at a different greater depth.

In an exact-sphere path put \(d=D_r-2r\). Every root-free site must lie at an index with fewer than d sites available in either direction. In particular there are **no** root-free sites anywhere in any actual exact-sphere path of at least \(2d\) sites; for shorter paths the number of potentially root-free indices is at most \((2d-p)_+\). Starting a simple sphere path at a root-free site, its length is always less than d. These are absolute local restrictions for every r, not just the four-period case.

For an actual outside path choose t≥1 powers \(D_j=2^j D_r\), \(0\le j<t\), and let \(a_j=D_j-2r\), \(B=a_{t-1}\). Let F consist of the actual root-free record indices in the interior range \(B\le i\le p-1-B\). If F is nonempty, define \(E=\{-a_j,a_j:0\le j<t\}\). Every index in the finite integer sumset \(F+E\) exists in P and is in Q, as just proved. The elementary sorted-sums bound for two nonempty finite integer sets is \(|F+E|\ge|F|+|E|-1\): take the increasing sums from the smallest F through all E followed by all the remaining F plus the largest E. Thus
\[
                 \boxed{|Q|\ge |F|+2t-1.}                   \tag{3}
\]
For a two-layer annular path \(S_r\cup S_{r+1}\), every Q vertex belongs to the actual next sphere, and F at depth r≥2 identifies bona fide geodesic group mergers by (2). Equation (3) makes those mergers pay **at least one outward vertex each**, plus the dyadic-shift toll. There are no incidence multiplicities in this charge.

## 5. Cyclic version without any end margins

Let C be a real length-L outside cycle, choose t≥2 powers as in §4 with all \(a_j<L/2\). Then the positive and negative shifts are all distinct modulo L. Every root-free record still has every shift-neighbor a true hole. In particular a fixed shift gives an injection from the set F of all root-free records into Q, so \(|Q|\ge |F|\), and if F is nonempty then \(|Q|\ge2t\).

For odd or twice-odd L we get another additive cost. Write \(s=1\) or 2 respectively, \(M=\mathbb Z/(L/s)\mathbb Z\) of odd order. Work in any residue class modulo s containing nonempty root-free set \(F_c\); translate and divide indices by s. Let \(E_c=\{\pm a_j/s:0\le j<t\}\). Then
\[
                   F_c+E_c\subseteq Q_c,\qquad
                   (F_c+E_c)\cap F_c=\varnothing.
\]
The sumset is proper in M. By [Kneser's finite abelian addition theorem](https://arxiv.org/abs/1303.3539), with stabilizer K of size k,
\[
            |Q_c|-|F_c|\ge |E_c+K|-k .
\]
Crucially \(E_c\) cannot lie in one K-coset: the difference of its first two positive shifts is \(D_r/s\), a power of two and hence a unit generator in this odd cyclic group. A proper K cannot contain this difference. Thus \(|E_c+K|\ge2k\); also \(|E_c+K|\ge2t\). Hence
\[
              \boxed{|Q_c|\ge|F_c|+t,}                       \tag{4}
\]
using \(\max(k,2t-k)\ge t\). If the cyclic class order is prime its stabilizer is trivial and the stronger \( |Q_c|\ge |F_c|+2t-1\) holds. This cost is per residue class having at least one root-free record. There is no claim that every class must have such records. For arbitrary other L, retain the general injection bound \(|Q|\ge|F|\); the nonzero-shift differences need not generate the entire even class, so (4) is not asserted there.

For any vertex-disjoint bank of eligible paths or cycles in a two-layer annulus, the outward sets counted by (3) and (4) are strictly disjoint. Summing the inequalities gives a direct actual next-sphere lower bound by the number of root-free interior records in those spines, plus the separate shift costs. This is a growth-versus-bottleneck statement: a slow-growing annulus cannot accommodate a large bank of freely merging geodesic branches on long flat routes without paying distinct sites at larger depth. Its surviving alternative is concentration through mandatory vertices (or free records near open path endpoints or outside the eligible banks). We have not yet proved that an arbitrary slow-growing annulus contains the necessary bank of free records. Accordingly this is not an unrestricted radial expansion theorem.

## 6. Verification and next target

[Deterministic controls](check_pass_782.js), [receipt](check_pass_782.txt) test 2,500 ordinary graph geometry fixtures, 32,827 actual pair-disjoint-geodesic checks, 221,615 dominator-prefix checks, 37,491 inward closure incidences, 12,725 root-free merger equivalences, and exact integer/cyclic outward-sumset controls. The fixtures need not be dyadic-free; they test the general dominator and index geometry, not graph-order counterexamples. The argument relies on the standard directed Menger theorem and established Kneser addition theorem, not an end-to-end Lean formalization.

Next: exploit a slow annulus's alternative concentration in canonical mandatory subtrees, particularly the genuine routes that avoid each mandatory vertex in a 2-connected minimum. The shortest-path closure and precise merger birth law make these into actual radial objects rather than arbitrary BFS-tree choices. General fixed-layer exponential growth, increased universal radius floor, an unrestricted finite ceiling and Erdős #64 itself remain open. Native Dot compute only.
