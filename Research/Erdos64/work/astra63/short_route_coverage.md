# The short routes still cover every relevant edge after sparse deletions

29 December 2026 UTC. Written consequence of [the one-sided stretch obstruction](gap_isolation.md#4-a-one-sided-stretch-consequence), with an elementary two-route exchange. It uses no split at a vertex whose two copies could reappear together on a cycle.

## A short ear inside each attached component

In a sequence of finite simple dyadic-free graphs G with orders at most N, let p tend to infinity, \(\operatorname{circ}(G)=O(p)\), and let \(o(p)\) sites have degree below three. These assumptions survive deleting \(o(p)\) edges. Take **any** connected subgraph W on at least two vertices. Let U be any component outside W seeing at least two distinct W sites. Then there is a simple W-ear of length \(o(p)\) through U, uniformly in W,U. Its endpoints are distinct W sites, its open interior lies in U and it uses no W edge. W need not be induced or small.

Take such an ear Q of minimum length L, with ends x,y. Close it using a W path to a physical simple cycle C. Thus \(L=O(p)\). If L has positive linear order, take a middle third J of Q. No path of length below \(L/4\) starting in J can hit W. Otherwise follow it to its first W site and join it to one Q end different from that site, using the segment from the start to that end and erasing loops. We obtain a strictly shorter W-ear through U. Likewise a path avoiding W between two interior Q sites cannot shorten their Q segment. Substitution followed by loop erasure would give a shorter x,y path with all internal sites in U. The path still uses U, since both terminals keep their incident edges into U.

Consequently for \(v\in J,\ w\in C\),
\[
                        d_G(v,w)\ge\min(d_C(v,w),L/4).
\]
Pass to the block containing C. It has \(o(p)\) bivalents by [the block charge](short_generators.md). The same lower bound holds there, and L is a positive fraction of the circumference there. This contradicts the cited one-sided stretch result.

## Two elementary facts about the union of short paths

Let W now be the union of all simple s,t paths of at most a edges, assuming one exists. We count ordinary edge lengths.

**Access.** For distinct \(x,y\in W\) there are two disjoint paths within W joining \(\{s,t\}\) to \(\{x,y\}\) in some order with total length at most a. Indeed if one short path contains both, take its end portions, allowing trivial paths. Otherwise take one short path containing x and one containing y. Split each into two arms directed **toward** its designated site. Use half a unit on each arm, making a unit of total outflow at s and at t, and a unit of demand at each of x,y. The total length cost is at most a. No vertex carries more than one unit. The two paths from the same split use disjoint sites except at their destination, which is absent from the other original path. Shared source and destination sites permit zero-length service. In the usual split-vertex network give each vertex gate unit capacity and each graph step unit cost. Integral minimum-cost flow gives the assertion. For example when a source equals one destination, fill that gate first using the trivial path and the other short path already gives the remaining link.

**A compulsory edge.** If some edge e occurs in all the short paths, it separates s from t in W. First, e cannot appear in opposite orientations in two of these paths. Cross their prefixes and suffixes at the ends of e to get two walks avoiding e, of summed length at most \(2a-2\). A shorter one simplifies to a short path.

Now orient e from u to v as in every short path. If the union of all pre-e prefixes to u is disjoint from the union of the post-e suffixes from v, then e is separating in W. Otherwise choose a vertex w on the prefix of one such path P and the suffix of another Q. One walk uses the P prefix to w and the Q suffix from w. The other uses the Q prefix to u, goes backward on P to w, backward on Q to v and takes the P suffix from v. Together these use all the edges of the two paths with multiplicity apart from the two uses of e. Again one walk simplifies to a short path missing e. This proves the assertion.

## Application at a gap

Let s,t be distinct and take their consecutive simple path lengths \(a<b\) with \(b-a\ge\delta p\), where \(\delta>0\) is fixed. In this use p may be the maximum terminal length in a two-connected G, so the circumference is at most \(2p\). In a disconnected residual graph one can instead keep the original p as normalization. Call paths of length at most a short.

**Coverage.** Whenever a short path remains, every edge lying on any simple s,t path lies on a short one. Otherwise form W as above. An additional edge between two W sites can be inserted between two disjoint accesses, producing a simple terminal path of length at most \(a+1<b\), impossible by definition of W. Any path leaving W and coming back would use an exterior component meeting W twice. The short-ear result gives an ear of length \(o(p)\) through that component. Insert it between the two disjoint accesses to get a terminal path of length at most \(a+o(p)<b\) with a new edge. This too contradicts the definition. The argument only needs the absence of prices strictly between a and b, not the continued availability of b.

**Robustness.** After deleting any \(o(p)\) edges that leave s,t connected, a short path still exists and covers, one at a time, every edge on any surviving simple terminal path. Otherwise stop just before the first deletion killing the last short path. The preceding argument applies uniformly at that step. The edge being removed is compulsory for short paths, so by the compulsory-edge lemma and coverage its deletion separates the terminals even in the full remaining graph. This contradicts the retained connection.

In fact for fixed \(\delta\) and fixed circumference coefficient, the same holds for all deletion counts at most \(\epsilon p\), provided the initial number of low sites is at most \(\epsilon p\) and p is sufficiently large, for some \(\epsilon>0\). This follows by negation, letting \(\epsilon\downarrow0\) and \(p\to\infty\). The degree charge here is at most two sites per deletion.

Consequently take any simple terminal path, and any of its contiguous sections for which the number of **other** edges incident with internal sites is at most \(\epsilon p\). There exists a short path traversing that entire section, possibly backwards. Delete those incidences and use coverage on one section edge. The internal sites now have exactly their two section edges. This does not require that any two of the resulting short paths coexist. In particular, on a path of length b, a set of nonpath edges hitting every shortcut must have size greater than \(\epsilon p\). Indeed without a shortcut every simple terminal route has length at least b, by summing the absolute displacements between its successive visits to this path.

These are statements at the scale p of the hypothesized gap. They do not show that deleting a vertex of large degree preserves a short path, or that every terminal path can be shortened one step at a time.

The [finite checker](check_short_route_coverage.py) verifies the access and compulsory-edge assertions on every labeled simple graph through six vertices, fixing s,t by symmetry. [Receipt](check_short_route_coverage.txt). Its short-path thresholds range over actual prices. It does not test the asymptotic stretch input.
