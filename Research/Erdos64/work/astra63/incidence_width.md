# From a missing band to a small cut of every long cycle

30 December 2026 UTC. The conversion uses [the surviving incidence graph](healthy_core.md) and a tree decomposition of the **physical** graph. It costs just a logarithm of the physical circumference, with no logarithm of the graph order and no assumption on the number of neighbors of a cut site. It applies to a band missing only in specified components.

## 1. Statement

Use a finite simple dyadic-free graph G of order at most the [one-defect order N](terminal_comparison.md). Let c be its physical circumference increased to at least three, and \(S\) a nonempty set of s sites containing every site below degree three. Let \(L\ge4\). There are absolute constants C and d such that the following holds with
\[
                           K=C L^d\log_2(2c).
\]
Choose any components of \(G-S\) that have no cycle with length in \([L,K]\). There is a set of at most \(C s\log_2(2L)\) additional sites hitting every cycle of length at least L in those components.

If all components qualify and G is 2-connected, [polynomial cut pricing](polynomial_cut.md) therefore gives
\[
   \left|\bigcup_i V(P_i)\right|\le C L^d(s+k)
\]
for **any k vertex-disjoint simple paths** in G, even allowing visits to S. Enlarge C and d throughout if needed. The paths can be cut at the enlarged S, leaving at most k plus its size in disjoint fragments. There is no exponential-in-L loss in this path estimate.

## 2. Short-class incidence has polynomial treewidth in c

In the chosen components use one center for each short class and a node for every physical vertex, joined by membership. This includes bare edges as classes and real leaves as nodes. We claim this graph has a tree decomposition of bag size at most \(O(c^4)\). Simply contracting every class independently would not justify this assertion. A physical port can belong to arbitrarily many of them.

In each actual block of the chosen components take a depth-first tree, using a two-vertex tree on a bridge. Take as bags the paths from its root to each vertex inclusive. Every edge joins comparable vertices and the bags of each vertex form the subtree rooted there. The bag size is at most \(1+c^2\) by [the elementary path bound in a 2-connected block](vine_triples.md#a-vine-and-the-path-intervals-it-omits). Connect these decompositions according to the block tree, joining the bags at each cut vertex by a singleton bag containing it. Use singleton bags for isolated vertices and join components with an empty bag if needed.

Every short class B lies in a single actual block. Within that block add its center to the bags containing **at least two vertices of B**. These bags are nonempty and connected. Indeed the shallowest vertex v of B is its unique topmost site, an ancestor of every other B site by connectivity. The indicated bags are exactly the union of the subtrees for the sites of \(B-v\). This union is connected because \(B-v\) is connected, a singleton for a bare edge, and the subtrees for the endpoints of every edge overlap. These bags cover the incidence at every member, including v. Different short classes share at most one vertex. Thus each pair in an old bag pays for at most one new center. This proves the bag bound, independently of all port degrees.

The same bag bound holds under taking minors. On contracting an edge replace the two labels by one, with connected bag set because their bag sets intersect. Also every nonempty simple minor has a vertex of degree less than the bag bound. Suppress any leaf bag contained in its neighbor until none remains. A site private to a leaf has all its neighbors in that bag. A single bag is immediate.

## 3. No branching graph survives

Retain in G just S and the chosen components, with all their incidences. All sites outside S keep their full stars. Use [core string pricing and bounded resuppression](healthy_core.md#pricing-the-core-strings) at this cut. Only the construction of J, its girth and the counts of discarded edges and separate cycles are used. To check the local hypotheses, a hanging side without a label incidence would give a smaller forbidden graph by restoring its joint and pruning a possible leaf. It omits at least S. The local price estimate is on full stars outside the cut, and disjoint openings project on S itself. The long paths outside the chosen components are never involved. The order estimate using the 2-connectivity of the original G is not required here.

Thus after discarding \(O(s\log(2L))\) suppressed edges and separate cycles we have J, empty or of minimum degree three and girth at least \(K/A(L)\) for an absolute polynomial A. This is a minor of the incidence graph by deletion and suppression of degree-two strings. Take an integer \(b=\lceil 12\log_2(2c)\rceil\) and choose C,d so \(K/A(L)>8b+4\). If J is nonempty, partition J by nearest centers in a maximal set at mutual distances greater than \(2b\). Ties use one common ordering. Each part has a spanning tree of radius at most \(2b\) and contains the radius-b ball of its center, hence at least \(2^b\) vertices by minimum degree and girth.

There is no extra intra-part edge or parallel inter-part pair by the girth inequality. A part of order t has at least \(3t-2(t-1)=t+2\) edges leaving it. Contract the part trees. The resulting simple minor has minimum degree at least \(2^b\), exceeding
\(1+c^2+\binom{1+c^2}{2}\), a contradiction. So J is empty.

Take one actual port on each discarded edge before suppression and one on each separate cycle component. More precisely on every discarded Q edge use a port of its expanded incidence chain, as in [core ancestry](core_ancestry.md). This suffices also for a loop or a direct center-port incidence. Any physical cycle of length at least L is mixed and gives a closed incidence trail by changing classes, even if a class is repeated. It would have to traverse one of the broken chains, since J was empty. This proves the claimed cut.

For any disjoint family of cycles and low-excess paths satisfying the local contact conditions of [the path payment](local_path_cut.md#3-arbitrary-terminal-paths-can-be-protected), the same conclusion applies in local form. Namely if every component off S meeting those paths or cycles avoids \([L,K]\), apply that payment at the enlarged cut. A cycle of length at least L continues to pay its entire length. With t paths and no cycles shorter than L, their lengths \(m_i\) (including the cycles) and true upper bounds \(e_i\) on terminal excess, zero on cycles, obey
\[
                         \sum_i(\eta m_i-e_i)_+
                                   \le C' L^{d'}(s+t).
\]
There is also a global option \(K=C' L^{d'}(1+\log(2s))\) if the band is missing throughout \(G-S\) and G is 2-connected. First apply [the arbitrary band theorem](arbitrary_band.md) to get \(\log(2c)\le\log(2n)=O(L^a+\log(2s))\). Thus this larger polynomial cutoff suffices, with no ambient size parameter. This use of the order estimate is separate from the local argument.

The local version removes the surviving-core term in [Vivian 519](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e02412c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-519.md) at the stated larger cutoff. A remote component missing the family needs no hypothesis.

## 4. Near-linear packing and access at polylogarithmic lengths

Let G be 2-connected and have a fixed simple path of length p. Suppose the circumference is at most \(p^{C_0}\) for a fixed \(C_0\). In an ordinary raw body below N take a longest terminal path. Then \(c\le2p\) by two disjoint approaches from the terminals to any cycle, using its longer arc. In a general 2-connected graph one can instead take a longest path of the graph.

Let W be the union of **any inclusion-maximal** disjoint packing in \(G-S\) of cycles whose lengths belong to \([L,K]\). Apply §1 with the cut \(S\cup W\), now a transversal of this band. With q its number of cycles we obtain
\[
                p\le C' L^{d'}(s+1+qK).                        \tag{1}
\]
In particular for every fixed \(b,\epsilon>0\), take \(L=\lceil\log^b(2p)\rceil\), \(s\le p^{1-\epsilon}\) including all deficient sites. Then at least \(p/\log^{O_b(1)}(2p)\) vertex-disjoint actual cycles remain, **all at polylogarithmic lengths above the nominated threshold**. This follows from every maximal choice, including when all deleted sites were chosen adversarially inside the body. Taking L to be a small positive power of p instead gives a two-sided power-range version.

For a prescribed cycle bank or low-excess path bank with total length m as in the last paragraph of §3, apply [the grouped access argument](local_path_cut.md#4-simultaneous-access-without-crossing-other-source-rims) to these same targets W. Every component meeting surviving sources after a flow cut avoids W and S, hence avoids the band by maximality. This is precisely the local hypothesis just proved. With capacity one per group of at most A sites on each side, at least
\[
                        (m/(C' L^{d'})-s-t)/A
\]
private accesses exist when each path has excess at most \(\eta/2\) times its length.
Internal vertices avoid all sources and targets. Shared vertices give only trivial accesses. For sources much larger than K, a single source supported entirely on W must therefore spread its sites over many different short targets. No such source can be repeated as an entire target cycle.

These are graph-theoretic bounds with the prior comparison and arithmetic dependencies. [Control](check_incidence_width.py) and [receipt](check_incidence_width.txt) test the bag construction including shared ports and small deletion instances. They do not certify all earlier inputs. No claim of a power among the cycles in (1) is made.
