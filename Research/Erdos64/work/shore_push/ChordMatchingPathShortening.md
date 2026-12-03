# Physical path shortening by a matching of chords

Let \(P=v_0\cdots v_{k-1}\) be a simple unit path in a finite simple graph. Let \(M\) be any matching of additional unit edges between nonconsecutive sites of \(P\). Work inside \(H=P\cup M\), ignoring every other host edge. Write \(m=|M|,\ U=k-2m\), and let \(d\) be the distance between the ends in \(H\).

1. If \(H\) is square-free, \(d\le k-1-m\).
2. If \(H\) is dyadic-free, its additional saving \(S=k-1-m-d\) satisfies

       S >= max(0,(k-7U)/40).

   In fact equality in the first bound holds exactly when every nonsingleton piece after removing bridges is one of the two explicit pieces below. The coefficient 7 in the density threshold is sharp. The assertion concerns a simple shortest path in the specified physical vertices; replacing part of a larger route additionally requires that this set be private to the replaced part.

## The layer bound with defects

Delete the bridges. Each chord belongs to the simple cycle along its top interval, so only spine edges can be bridges. A remaining component is a consecutive interval of the spine, possibly a singleton. A nonsingleton component is bridgeless and 2-connected: an articulation of a bridgeless graph would need degree at least four, since each of two sides needs at least two incident edges. Its two different terminal sites are matched to chords inside the piece and hence have degree two there. Every other site has degree three unless it is one of the unmatched sites. Distances and savings add over the pieces, with exactly one unit edge between consecutive pieces. Hence use \(k,m,U,d\) for a single nonsingleton piece for the moment.

Let \(L_i\) be the distance layers from its first terminal, and let the last terminal have distance \(d\). The two internally vertex-disjoint terminal paths give \(|L_i|\ge2\) for \(1\le i<d\). Thus \(E=k-2d\ge0\), and \(E\) pays for every interior layer wider than two, as well as a possible wider-than-two layer \(L_d\). Specifically the excess counts \(\sum_{i=1}^{d-1}(|L_i|-2)+(|L_d|-1)\) and all sites beyond \(L_d\).

Two consecutive width-two **interior** layers have the edges of a perfect matching between them. Each of the disjoint terminal paths must use exactly one site in each such layer and step directly between the two. In a width-two interior layer flanked by layers of size at most two, suppose both sites are trivalent. If the two sites were not adjacent, all six incidences must cross its two interfaces. Each interface contains at most three edges by square-freeness, so both would have three. One site in the preceding layer and one in the next would then each see both central sites, giving a square. Thus the layer has an internal edge. Two consecutive width-two layers having internal edges give a square with the intervening matching. This is the defect-counted version of the width argument in [TerminalWidth.md](TerminalWidth.md).

Write \(W\) for the number of layers of width greater than two through \(L_d\), so \(W\le E\). There are at most \(W+1\) runs of width-two interior layers. In each run set aside its end layer(s) when adjacent to a wide layer, at most \(2W\) such indices in total. The leftover layers in each run are consecutive. Every one without an internal edge must contain at least one of the \(U\) unmatched sites, and no two consecutive layers can both have an internal edge. Thus each leftover run has length at most twice its number of unmatched sites plus one. Adding the wide interior layers and set-aside ends gives

    d-1 <= 4W + 2U + 1,
    9d <= 4k + 2U + 2,
    18S >= k + 5U - 22.

For \(U\ge1\), \(d\le\lfloor k/2\rfloor\) already yields \(S\ge0\), with \(S>0\) for \(U\ge3\). For \(U=0\), a failure of \(S\ge0\) would require \(d=k/2\), hence \(E=0\) and \(d\le2\) from the first inequality. Two different length-two terminal paths give a square in the only possible order four. An order-two saturated simple piece is impossible because the chord cannot duplicate its spine edge. Singletons have zero saving directly. This proves the first assertion for all square-free hosts.

## A small direct check of the equality cases

The last layer inequality confines all nonsingleton dyadic-free candidates with \(S=0\) to the following ranges: \(U=0,\ k\le22\); \(U=1,\ k\le17\); or \(U=2,\ k\le12\), with \(k\equiv U\bmod2\). The archived [ordinary two-pole exclusion](../physical_dichotomy/atom_replay/two_port_check.log) separately rules out every pure candidate through order 28. The following smaller calculation explicitly covers all three defect profiles on the labeled spine and does not depend on replaying that larger search.

The [checker](chord_matching_shortening.js) decides the smallest remaining label's role exactly once: it is left unmatched if it is interior and a defect remains, or it is matched to one available later nonadjacent label. Both terminals must be matched. Keep only bridgeless completions, equivalently every spine step lies under some chord. There are two monotone prunings. If the current distance is below \(k-1-m\), later chords cannot increase it. If insertion of an edge closes a simple cycle of dyadic length, that cycle persists. A depth-first search checks for actual simple paths of length \(D-1\) between the two feet before insertion, for every \(D=4,8,\ldots\le k\). The saved computation visited 3,663 nodes over the 23 allowed order/defect pairs. [Exact counts and witnesses](chord_matching_shortening.json)

    node work/shore_push/chord_matching_shortening.js work/shore_push/chord_matching_shortening.json

A separate [complete-matching control](chord_matching_small_reference.py) enumerated all 27,391 labeled matchings of the required profiles through 12 sites before applying the graph tests. Its breadth-first distances and direct simple-cycle enumeration agreed with every one of those 15 rows and their two witnesses.

    python work/shore_push/chord_matching_small_reference.py

Only two labeled pieces survive:

| Sites | Chord set in zero-based spine coordinates | Terminal distance | Defects |
|---:|---|---:|---:|
| 3 | \((0,2)\) | 1 | 1 |
| 7 | \((0,2),(1,5),(4,6)\) | 3 | 1 |

Both have no square and fewer than eight vertices. In the latter the two terminals have disjoint neighbor sets and \(0,1,5,6\) is a three-edge path. The listed matchings are invariant under reversing the spine.

Every zero-saving piece, including a singleton, thus satisfies \(k\le7U\). A positive-saving piece has \(S\ge1\); if \(k-7U\le40\) this gives \(40S\ge k-7U\), and if \(k-7U>40\) the layer inequality \(18S\ge k+5U-22\) gives the same result. Summing these inequalities proves the global estimate.

Chaining \(r\) seven-site pieces with unit bridges gives \(k=7r,\ U=r,\ m=3r,\ d=4r-1\), and no dyadic cycle can cross a bridge. Hence \(S=0\) at exactly the threshold \(k=7U\). Square-freeness alone cannot even give a linear additional saving when every site is matched: the eight-site spine with chords \((0,5),(1,3),(2,7),(4,6)\) is square-free, fully matched and has terminal distance three, so its bridge chains have \(S=0\). It contains the simple eight-cycle \(0,1,3,2,7,6,4,5,0\). The two examples isolate the roles of missing incidences and the longer forbidden cycle.
