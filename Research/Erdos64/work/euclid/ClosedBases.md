# The full two-neighbor closure of an augmented cell adds at most three sites

2 January 2027 UTC. This is an exact finite result for the twelve-site geometry of [Vivian 934–936](https://github.com/EvanDashRust/Conjecture-Killers/blob/d08e938d32817e3c5023d1ff71dbf8499259d935/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-936.md), with a separate proof of linear separation allowing intersecting connectors. For the general k-site closures see [HereditaryGap](HereditaryGap.md). No qualitative small-width input enters either the local enumeration or the separation.

## 1. Statement

Take at least 32 disjoint actual augmented bases in the simple dyadic-free host. Each consists of the bare pentagon \(v,p,w,c,b\) of the cleaned bank and one genuine eight-step path \(p,a_1,\ldots,a_7,c\) avoiding the hubs and the pentagon internally. Extra edges are allowed, subject to the original cubic stars of v,b, the single attachments \(s-v,b-y\) of the pentagon, and absence of an ordinary common neighbor at p,w or c,w (the definition of bare). The **only stipulated disjointness** of different bases is on their own sites. The 32 threshold leaves literal s,y prices 3, 6 and 12 in a spare base for any connector through price 26 or any of the following short tests.

Grow each base by adding any outside ordinary vertex with at least two neighbors in the current set until no further such vertex exists. Do not add either actual hub. There is **no** upper bound on the number of neighbors the added site can have outside at any step. The resulting set is the least closed set containing that base off the two hubs, independent of addition order by monotonicity.

Apart from at most one exceptional base, the following hold simultaneously.

1. Each resulting set has at most fifteen sites. Each new site is adjacent to the initial base.
2. The two hubs still have just the original incidence each. Any other exterior vertex has at most one incidence by closure.
3. At least three sites have degree exactly two in the graph consisting of this induced set with both hub incidences. In a true minimum omit at most one more set containing the possible original defect. These three sites require **three distinct ordinary external neighbors**.
4. Different such sets have distance at least six off s and y. Among the original list of m bases, at least \((m-2)/7\) closed sets can be chosen so that this distance is at least **nineteen**, and at least **twenty-one** by the extra calculation in §5. Their initial bases are at distance at least twenty-one there.

Thus keep at least three old arms to protect the hubs. Contract any nonempty selection of the eligible closed sets, dropping **both** hub edges of each. No external ordinary incidence is duplicated, all new sites have degree at least three, and every comparison is strictly smaller. This simultaneous comparison works even without the longer separation in part 4. The proof does not assume prior edge reduction.

## 2. A distance bound before growing anything

Use coordinates \(0,\ldots,8\) along the eight-edge path and 9 for w. Sites 10 and 11 are v and b, and 12 and 13 are s and y. Take at each of 0 through 9 all lengths to each hub using the listed edges of its base. These are precisely the minimal menus of V936 §1, recovered from the ten-cycle on 0 through 9 with the extra three-edge path \(0,10,11,8\) and the two hub incidences.

For a connector of length d off both hubs between two bases, with no internal visit to the two endpoint bases, combine these menus on a common hub, or on opposite hubs with one spare route of price 3, 6 or 12. Through length twenty, the only survivors are
\[
           (0,0,13),\quad (8,8,13),\quad (2,3,8),\quad (5,6,8)  \tag{1}
\]
and their reflections. Check against powers through 64. The endpoint bases are different. A spare can be chosen avoiding the connector because even a path of 26 edges uses at most 27 sites, each in at most one base. No simultaneous use of the alternatives is asserted. In particular all bases have distance at least eight off the two hubs.

## 3. Order of the exception and the finite test

Consider **all** traces of at most four additions at each initial base, also considering the trace with no additions. The fourth step is included to certify stopping. Every added vertex is at distance at most two from the base off the hubs. In fact a vertex farther away would need two earlier neighbors each of which was already at distance at least two when it was added. The first added vertex necessarily neighbors the base, and so does the second. There are at most three preceding additions. Thus the unions of all these traces at two different bases are disjoint, by §2. If an s,y path of length eight supported on one trace, plus the two hub incidences or other actual hub contacts there, occurs at two different bases, they make a 16-cycle. Hence **one exception suffices over all choices of trace**, before the order of closure is fixed.

For every other base any tested graph consisting of the base, up to four additions with some actual edges, and the hubs satisfies the following finite necessary tests.

* No simple cycle has power length.
* No simple s,y path has length eight. No such path has price t with \(t+3,t+6\) or \(t+12\) a power.
* No p,w or c,w pair acquires a common neighbor. The v,b stars stay fixed, and no other vertex of the original pentagon has an edge to a hub.

Only old edges occur. The spare route for the second test misses all internal sites of the tested path. Since the tests are hereditary under removal of optional edges, to upper-bound the number of steps it suffices to keep just two earlier neighbors at each addition, no extra hub contacts and no extra chords. A first true trace of length four would have a surviving such trace.

## 4. Reproducible finite certificate

[base_closure.py](base_closure.py) grows every trace retaining just two earlier incidences per addition. At each step choose any unordered pair of distinct old sites except v,b and the two hubs, omitting the two forbidden pairs with w. A new dyadic in the open construction must use the last two-edge path, so test all old paths between the chosen sites after adding two to their prices. Also recompute the entire two-hub price set. Previously tested paths and even already used predecessors can be chosen again. The inventory is

| Number of additions | Extensions rejected by cycle | Then rejected by hub test | Surviving ordered traces |
|---|---:|---:|---:|
| 0 |  |  | 1 |
| 1 | 26 | 8 | 9 |
| 2 | 365 | 84 | 28 |
| 3 | 1436 | 286 | 70 |
| 4 | 4756 | 564 | 0 |

Each pair actually used in every surviving trace contains an original site. A true addition with three or more incident edges could have chosen **any** pair, so the distance-one conclusion follows as well.

For the induced calculation reinstate every subset of optional edges between the ordinary sites and from them to the hubs, respecting the fixed incidences and the same tests. A failed extension can never become valid by adding edges. Forget only the names of the added vertices. Keep all ten original coordinates fixed. The possible counts with zero through three additions are respectively \(26,51,55,60\), or **192** in total. These are overestimates of what a minimum can realize. In every case both hub degrees in this test are one and at least three ordinary sites have degree two. The two shapes attaining three have, up to reflection, chords \(a_1a_7,a_4a_6\) and one additional site adjacent to \(a_2,a_5\).

[check_base_closure.py](check_base_closure.py) independently constructs the labeled graphs. It starts with the possible induced graphs on the original twelve sites with hub incidences. Each added site gets its **whole neighbor set at its time of addition**, including any hub choices. A candidate subset of earlier ordinary neighbors must have all its pairs individually legal, so these subsets are exactly screened by clique enumeration followed by the full graph test. This implementation enumerates simple cycles and hub paths with NetworkX. Both full lists coincide after all permutations of just the added vertices. See the [receipt](check_base_closure.txt) for the numbers and inventory digest. With the additional no-high-high restriction 158 candidates survive, classified separately. Neither proof of the size and exterior degree results needs that restriction.

## 5. Eliminating intersections and passing to the larger separation

Work first with the original family. Make a simple graph of pairs of indices admitting any hub-free connector through twenty edges. If there is such a connector use one of (1). Its interior misses every third base, for otherwise just the first and last approaches to a third base already cost at least \(8+8>13\).

Fix a base and one of its six possible contact types in (1). Two connectors to **different** other indices would have the same length d and the same outer contact type in their respective bases. If their open parts are disjoint, join at their common start. If they intersect, use a shortest-path tree from that start in the union of the two paths. Both outer ends have distance exactly d. Indeed a shorter path would still join the prescribed contact types off their bases, contrary to (1). The union meets each of the three bases just at the indicated site. Thus the tree path between the outer ends has **even** positive length through \(2d\). It misses both endpoint bases internally even if it uses the initial site. For \(d=8\) the list (1) forbids this for the outer types. For \(d=13\) check the equal-type table through 26 rather than 20. Its only allowed entry at 0,0 or 8,8 is still 13. This contradiction covers every possible intersection pattern. Therefore the graph of indices has maximum degree at most six and a greedy independent set has at least one seventh of the indices.

After setting aside the two exceptional indices, select in this way. The distance off the hubs is at least twenty-one. With at most one edge of growth at either end, distances between the closed sets are at least nineteen, and at least six for the full nonexceptional bank. In fact the 192-set computation gives a stronger result. Use the hub prices from **each** ordinary contact site other than v,b in all 192 graphs. There are 477 pairs of sets of prices to s and y. The 19 componentwise minimal pairs suffice, since keeping additional costs cannot enlarge the permitted list. Applying the same two-end test to them still leaves only lengths eight and thirteen through twenty. As the two selected closed sets already have distance nineteen, their distance is at least twenty-one.

In case enough disjoint s,y paths of price seven are also available, the same menu test leaves **no connectors through twenty** even before thinning. At least 52 such internally disjoint paths suffice, since a tested path of at most twenty steps off the hubs and both entire endpoint sets together encounter at most 51 of their open parts. This ensures the chosen seven also misses the two hub approaches. The basic one-seventh selection uses no such availability premise.
