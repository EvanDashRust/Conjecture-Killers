# Paying for new short-route tests inside repeated projections

1 January 2027 UTC. This makes [the shrinking exceptional list](expander_nested_loss.md) compatible with [a further short-flow cut](expander_gate_slabs.md) at every generation. Simply paying a fresh upper bound for these cuts at every layer in the exceptional recurrence would leave a potentially nonzero floor. Here an expensive child trial is included in the deletion history of its parent and the arithmetic comparison is taken afresh.

## 1. Short geometry in the current graph

Fix \(0<\delta\le1/4\), \(0<\eta<\delta/2\) and \(0<\zeta<\eta\). Suppose
\[
 t^{2-\zeta}\lesssim u\le t^{2+\eta},\quad
 k=u/t,\quad L=\lceil\log_2(2u)\rceil,\quad
             r=\lceil t^{1-\eta}\rceil .
\]
In particular \(rL^c=o(k)\) for every fixed c. Assume the original host X satisfies
\[
             P_r(X)=O(k t^{-\delta+\eta})                         \tag{1}
\]
where \(P_r\) is the disjoint path count of [the cut alternative](expander_gate_slabs.md#1-the-cut-alternative). Use the [physical-mass skeleton](expander_physical_bags.md) at every working order \(u-o(u)\) and expansion \(\Omega(1/t)\).

Call a working graph short here when [the cleaning conclusions](expander_gate_slabs.md#4-a-cleaned-graph) hold at \(b=12\), including the private-opening and first-group condition. This is a property of the graph itself. In particular all its true link options cost \(O(r)\). Every simple path with interior in a single opening and up to two terminal edges at poles or labels also has length \(O(r)\). It is not necessary to make the **order** of that opening less than r. For any current one or two suppressed links we may remove their private regions and their direct edges, if present. This is an admitted ordinary subgraph for the cut lemma: after removing their at most four poles it consists of whole remaining components. It is also permitted to delete a bounded number of ordinary sites such as those poles. Thus all the following routings have price \(O(rL)\) by the cleaning condition, using current physical paths or lower priced projections.

* Shortest paths in the graph or after one or two such suppressions when connected.
* Two disjoint approaches from two distinct anchors to any set of at least two anchors when feasible, even with a link suppressed. Two internally disjoint paths between given poles use the same assertion after omitting both poles with the neighbors as terminal lists. A single shared neighbor permits a zero-edge portion. In particular the [theta return tests](expander_nested_loss.md#5-iteration-and-inherited-arithmetic) and the [common two-region returns](expander_nested_loss.md#3-short-returns-between-different-new-regions) now have this bound.
* The continuation test in [the position theta](theta_prices.md#2-a-short-theta-with-three-usable-gates) can be taken at this bound as well. One continuation starts at the specified pole b and the second at one of c,d, both ending at the specified pole a. To justify the bound when either choice of second start is possible, first use abstract feasibility to fix just one of the two. Omit a and request rank two from those two starts to the neighbor list of a in the suppressed graph. If the second start equals a, retain only the first path. Hence these are ordinary unrestricted-pairing demands of the cut lemma. The price of the extra ear within two openings is \(O(r)\) by their private path bounds.

Clean a graph by repeatedly deleting the sites of any such failure and cumulatively pruning at its current floor. By (1) this costs at most \(O(k t^{-\delta+\eta})\) explicit sites, even over nested cleaning steps. Each failure has disjoint paths of order r paying its cost up to an absolute constant, entirely absent afterwards. Where a new comparison needs a fresh pruning, its floor is a quarter of its parent's guaranteed rate; all further cleaning and deletions in that **same** comparison use the fixed new floor cumulatively. Thus any fixed depth keeps rate \(\gtrsim1/t\).

## 2. Geometry inside a comparison

For a price gap \(A=t^x,\ B=t^y,\ 0<x<y\le1/2,\ \rho=y-x\), use the [growing cycle](expander_growing_cycle.md) and the [exceptional projection](expander_nested_loss.md) with r in place of t in all *geometric path price bounds*. The powers A,B and \(\Gamma=t^\rho\) are unchanged. We detail the adjustments.

1. The current skeleton has a simple cycle of at least \(c k\) edges by [the physical bags](expander_physical_bags.md#2-bags-with-physical-masses). This exceeds \(rL^2\), so the middle-length test gives an initial cycle of price between \(rL^2\) and \(10rL^2\). In [the heavy-end proximity proof](expander_growing_cycle.md#2-every-site-is-close-to-a-heavy-end) use treewidth to exclude a light class on all sites with at most one complementary edge. Indeed a graph of circumference below A has a depth-first decomposition of bag size at most \(A+2\) by [the depth-first argument](gap_support.md#3-cutting-only-the-light-graph). Add the two ends of the complementary edge to all bags. This contradicts the physical bag lower bound since \(A=o(k)\). It avoids any requirement \(A^2=o(r)\).
2. Under a projection from P to a short child \(P'\), every simple path inside a new \(H_f\) has old price \(O(r)\). Lift that path using its surviving physical transits. Its internal sites lie in the child opening apart from the two possible poles. Even if a pole occurs internally, splitting at the poles gives at most three simple open portions. Apply the private path test in the **child**. Every other use of a short path in the growth and projection proofs is one of the short geometric comparisons of §1. Thus all signed tests still use individual cycle prices at most \(rL^{10}\), including after any bounded number of generations at fixed \(\rho\). The growth contradiction compares to \(O(ur)\) or \(O(r|F|)\) as appropriate.
3. A projection is allowed to remove explicitly a set Q of arbitrary physical sites **in addition** to both poles D of every exceptional edge. The [boundary count](expander_nested_loss.md#2-the-actual-boundary) changes to \(O(|D|+|Q|)\). Include the anchors of Q in D for the test. A first lost nonanchor of Q on an old transit charges at most two poles of that opening. Other first losses are covered by the surviving implicit boundary as before. The private regions in every case are those of the current parent. Thus if m heavy edges were exceptional and \(d_0=|D|\le2m\) before including Q, the number of exceptions in the new short graph satisfies
\[
                      m'\le C (d_0+|Q|)L^8/\Gamma .              \tag{2}
\]

## 3. Restarting at the right layer

Begin with a current trial at its ordinary fixed floor, clean it, and compute the exceptional list there. Its cost in poles is \(o(k)\) in the application, recomputed after any further change, using the cumulative explicit and implicit history. The root must remain within a specified additional trial budget much larger than the bound (1) times any fixed constant used below. At deeper layers take as exceptions precisely the unsuccessful heavy links relative to the preceding short graph as in §2.

If there is an exception, start a fresh child comparison from the **current** parent by deleting D consisting of its exceptional poles. Prune at the quarter rate and keep this rate as the child's floor. In the child, Q denotes all further explicit deletions since this fresh start, of two possible kinds. They are either ordinary cleaning cuts or the return of a deeper comparison as described below. Require \(|Q|\le |D|\) when computing the comparison projection, and during cleaning check this bound after each cut and its pruning. When the child is clean and within this bound, recompute the projection directly from the initiating parent before deciding whether to descend. The cost (2) gives
\[
                      m'\le C_1 m L^8/\Gamma .
\]
Thus the current nested list of accepted comparisons has bounded depth \(s\le\lceil 9/\rho\rceil+1\) for large t, by the integer argument in [the projection proof](expander_nested_loss.md#5-iteration-and-inherited-arithmetic).

If a child crosses \(|Q|>|D|\), let Z be the surviving boundary of all its implicit losses since that fresh start. Its current order is still \(u-o(u)\), and \(|Z|=O(|D|+|Q|)\) by cumulative pruning. Return the explicit set
\[
                                D\cup Q\cup Z
\]
to the parent for permanent deletion there, **in the parent's own cumulative history**. Abandon this child comparison. A connected new parent of order \(u-o(u)\) missing these sites is contained in the last child. Indeed all other sites available from the former parent are in the implicit loss set, now separated from the child and of total order \(o(u)\). Prune the parent, and first check its own threshold if it is not the root. Otherwise clean and recompute in the changed parent. A new child, if needed, starts afresh. No prices previously witnessed only in that abandoned child are assumed to persist.

Here are the budget and termination details. Throughout this search the actual sequence of working graphs is nested, even when returning upward, by the boundary deletion just described. Each individual cleaning cut has explicit cost at most a constant times the number of its disjoint long-path witnesses, and every later cleaning witness is disjoint from these. The total cost of such cuts is bounded by (1) up to a constant. At an upward move the new deletion set costs \(O(|Q|)\) since \(|Q|>|D|\). Charge this back to the entries of Q, recursively when a prior entry is itself the return of a deeper trial. Each entry can be passed up only once through each level. Thus at the bounded depth s these costs, including every returned explicit set at the root, are \(O_s(P_r(X))\). Initial D lists on a current descending branch separately cost at most \(o(k)\) per level. These estimates also justify the order statements inductively at any prospective first failure: the next ordinary cut costs \(O(P_r(X))\) even before knowing which connected component will be retained, and each return set already has its charge. So all fresh or cumulative pruning sizes stay \(o(k)\) at fixed floors comparable to \(1/t\), and the root's additional budget suffices.

There are only finitely many cleaning cuts as each removes sites permanently. An upward move without a new cut since that child's fresh creation is impossible: some returned entry would itself have required a cut in that subtree. Since descents have bounded depth and repeated upward moves are paid by the same bounded-depth charging, this procedure ends. At successful termination all graphs in the final comparison chain are short, all their prices and projections pertain to the actual surviving chain, and the last one has no exceptional heavy edge.

Apply the [growing-cycle procedure](expander_growing_cycle.md#6-termination) there and the [successful lifts](expander_nested_loss.md#5-iteration-and-inherited-arithmetic) backwards through this final chain. This gives one simple cycle in the **final cleaned root** with heavy price \(\gtrsim rL^2\), negligible light price and no root exceptional heavy edge. Its arithmetic inputs were cycles of the final cleaned root of price at most \(rL^{10}\). Any access or offers on that root must be licensed separately, as in the expansion application.
