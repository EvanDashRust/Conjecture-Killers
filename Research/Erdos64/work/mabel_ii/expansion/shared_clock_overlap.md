# Intersecting clock tripods with two exits outside the starting bin

2 January 2027 UTC. This is a volume version of [the private tripod bound](shared_clock_tripods.md). The first two steps at the origin are enough. The remaining paths can intersect each other arbitrarily between records. We bound **starts**, one witness per start. The exceptional separation with no decrease in the terminal count can reappear many times. We concatenate the discarded paths at this separation and apply the [signed donor bound](shared_clock_donors.md).

## 1. Statement and scope

Use the fixed \(g\ge2000\), signed tests through \(L^6\), and intervals on the disjoint original rails in [the clock chord statement](shared_clock_chords.md#1-statement), with \(L\ge n^\epsilon\) for some fixed \(\epsilon>0\). The physical graph is dyadic-free. In each of b disjoint chosen intervals partition its sites into bins through \(h=\lfloor g/20\rfloor\) sites. Write N for the total number of chosen sites, \(v\le21N/g+b\) for the number of bins.

At different chosen sites x suppose there are simple tripods with three distinct tips x,p,q among the chosen sites. Every open vertex is off **all** original rails. The x leg to the center has length one or two. Each other leg has length at most \(L^3\). Let W bound N plus the number of actual open vertices in the union of the witnesses. All are in the graph giving the signed tests. No privacy between different tripods is imposed. Count the x satisfying either of the following.

* The three tips are in three different bins.
* Both p and q are on rails different from the one supporting x. They may be on the same such rail and in the same bin.

Then the number of these x is
\[
             \boxed{\quad O\!\left(v+ W\ln^2(2n)/L\right).\quad}        \tag{1}
\]
The coefficient is absolute once n is sufficiently large for fixed g and the price hypothesis. Only the displayed rail of x is needed for the endpoint comparisons in the recursive test. The two-direction comparisons are available as well and used in the initial reductions.

In [the clock core](clock_core.md#1-setup-and-conclusion) apply this separately to tripods in each J whose ordinary interiors avoid all the original selected rails and whose tips belong to the retained portions. The summed W is \(O(M L^{1/10})\), with M the linkage order. Thus the combined starts cost \(O(M/g)+o(M)\), even for unbounded overlap of the off-rail arms. An x with one further tip in **its own bin** and one on a different rail needs a separate test. We make no claim from (1) on such an alignment.

## 2. Two initial reductions

Treat each class separately. In the first class color bins independently red or blue. In the second color entire original rails. Retain records with their starting bin red and both targets blue. Some coloring keeps at least one eighth of the records in either case. Work with that choice. We can also separate the two possible short-leg lengths. Below we first prove the bound at length one, then use it in the reduction for length two.

For short-leg length one the starting edges are different. For length two write the first leg \(x,c_x,b_x\), the last site its center. Drop all x whose \(c_x\) occurs twice or more among the first neighbors. This costs \(O(v)\) by [the multiple-incidence count](shared_clock_chords.md#6-counting-all-incidences-into-multiply-attached-vertices). If \(c_x\) lies anywhere on the path between the two blue tips of some retained record, it has a genuine tripod using \(x,c_x\) as its first leg and that blue-to-blue path as its other two legs. Its first edge cannot meet that path elsewhere because x is red. Thus we can discard all such x by the length-one case. In this single use allow each of the two other legs length through \(2L^3\) in the length-one result. All later uses of \(3L^3\) in the two-fixed-site test can be replaced by \(5L^3\), still with support below \(L^5\). More directly the combined price between blue tips is still at most \(2L^3\). No extra order is used. In the remaining list each interior short-leg site is disjoint from all other arms and centers.

Repeated centers now cost only \(O(v)\) starts. Use one pair of short legs per repeated center, giving private two-tip contacts, with all the tips different and all prices the same \(u=2\) or \(4\). In one bin such a contact must cost its span, giving a dyadic \(2u\)-cycle. Between bins the [fixed-price calculation](shared_clock_chords.md#2-multiplicity-at-a-pair-of-bins) applies with u in place of two. At a fixed bin pair two advances have to agree. On different rails the resulting alternate traversal adds \(2u\), impossible. On one rail any two advances must be u by the crossed replacement, so there are at most two contacts. The [dense graph and splitting argument](shared_clock_chords.md#3-a-compact-robust-graph-on-bins) still uses light weights, since \(2h+u<g/2\). Thus the number of repeated centers is at most \(80v\). Applying [the donor count](shared_clock_donors.md#1-one-light-arm-to-an-actual-donor) to those actual singleton centers pays all their incidences.

We henceforth have distinct centers \(b_x\) with disjoint spokes from their starting positions. Any interiors of those spokes miss all the blue-to-blue paths. The two other arms can still intersect other centers and one another arbitrarily.

## 3. A graph with two kinds of terminals

In the first class take all bins as active terminal vertices, contracting each separately to one site. Any use of an active vertex in a path can be restored by the actual passage in its bin of cost at most h. In the second class only the red bins are active and contracted, and we stop requiring avoidance of the original blue rails in auxiliary supports. Use each blue bin of size at least two as an actual path with both endpoints marked as passive terminals. Singletons can be marked at their single site. For the second class with two tips in **different** bins one can use the first class instead. For the rest they are in one blue bin and we extend the two arms in opposite directions to its endpoints. These extensions are disjoint and the sum of their costs is at most h.

In both classes use precisely the off-rail sites and edges of the arms, with the described bin operations, representing every spoke by a single edge. Keep the actual expansion for every edge. Simplifying parallel edges for connectivity causes no problem since one real representative suffices. No internal spoke site is used elsewhere. Thus an ordinary simple path in the auxiliary graph lifts to a physical simple path, at cost \(O_g(1)\) per step. In particular if a physical site is lost it suffices to avoid its representative vertex, its whole active bin or, in the case of an internal spoke site, the active bin incident to that spoke.

We now have the following problem on a graph of order at most W. Each marked center \(b_x\) is outside the terminal set and adjacent by its own spoke to an active terminal A. It carries two paths disjoint apart from their common start, running to **different** terminals other than A. They meet no terminals internally and use no spokes. Their combined cost before contracting the bins is at most \(2L^3+h\). The active terminals may also be used as ends of those paths in the first class. Passive terminals are genuine individual sites and are never used as starting bins. The total number of terminals initially is at most \(2v\).

At all later nodes the paths from a center are initial portions of its two paths, stopped at first terminal. All their open sites remain free of **all** active bins. In particular when their two ends are passive, the whole route between these ends avoids all rails carrying active bins. This last condition uses the coloring by **whole rails** in the second class. We retain it for the physical comparisons, even when some earlier terminals have disappeared from the current node.

## 4. Split only when centers cannot be joined cheaply

Give each active terminal weight three and each passive one weight one. Write w for the terminal weight of the current graph, initially at most \(6v\). The following recursive procedure always retains some centers in each child.

* Stop when \(w\le6\). If centers remain there can only be one active terminal, with at most three passive ones. With two active terminals and no others, two distinct targets off the starting terminal would be impossible. For each pair of passive ends there are at most four centers by [the two-fixed-site test](shared_clock_donors.md#3-a-bounded-number-of-roots-between-two-fixed-outside-sites). Thus at most twelve centers remain.
* Also stop if after deletion of any two or fewer auxiliary vertices, any surviving two centers can be joined within L edges. There are then at most seventeen centers for each active bin. Otherwise restore that bin and the eighteen spokes there. Any two surviving centers among them after two **physical** losses have connections of cost \(O_g(L)\) in the restored graph by §3. When a loss is on a bin or an internal spoke, deleting the indicated active bin suffices and does not remove any surviving center. Connections through active bins extend inside their individual true portions. [The inseparable endpoint test](shared_clock_donors.md#2-inseparable-endpoints-suffice-for-the-star-test) gives a contradiction.
* Otherwise some set of at most two sites separates two surviving centers or leaves their distance above L. In the first case take it as a cut S with sides partitioning the rest into two nonempty sets with no link between them, separating these two centers. In the second case enlarge it by one nonempty distance layer separating these two centers, as described below. Use both induced sides **including S**, marking all formerly ordinary sites of S passive on both sides. Drop the centers in S, at most \(|S|\) of them. Every other center stays with its active terminal and has both paths available by stopping on first hit of S if necessary. Two new ends cannot coincide because the two original paths were disjoint after their start and their old ends were distinct. All centers retained in one child are different from those in the other.

For the distance case work after the first at most two deletions. Balls of radius \(\lfloor L/3\rfloor\) at the two centers are disjoint. Pick one with at most half the surviving sites. Within this radius some positive layer has size at most \(10\ln(2n)/L\) times the preceding ball order. Otherwise repeated multiplicative growth exceeds n, since L is at least a fixed positive power of n. Use this layer with the deleted sites as S, with the preceding ball as one open side. The other open side is at least as large. Thus every cut of size at least three satisfies
\[
               |S|\le 30\ln(2n)\min(a,b')/L,                    \tag{2}
\]
where \(a,b'\) are the two open side orders. If the survivors were disconnected at the chosen centers no layer was needed.

Over the entire procedure put \(E=\sum_{|S|\ge3}|S|\). Then
\[
                        E=O(W\ln^2(2n)/L).                      \tag{3}
\]
Indeed each split retaining a center on either side gives at most W splitting nodes in all, by the disjoint center counts. A cut copies its S sites. Regard one copy as continuing the old site and the other as a new site, so at most \(W+2W+E\) site histories ever begin. In (2) charge the **smaller open side**. Each history can so be charged only \(O(\ln(2n))\) times because each charge moves it to a child of at most \(0.6\) times the preceding order, by (2), and orders are otherwise nonincreasing. This proves (3) by absorbing the multiple \(O(\ln^2(2n)/L)\) of E. We may stop on the bounded discarded sides below without running any further splits there.

## 5. The low-weight exception

Use the nonnegative integer budget \(\Phi=(w-6)_+\). At a cut of size at most two the two child weights together are at most \(w+6\), since an active site duplicated costs three, a new passive site costs two, and an old passive duplicated costs one. When both child budgets are positive their sum is therefore at most the parent budget. If neither is positive the whole positive parent budget is released.

With only one positive child consider the open side of the other, called the small side in this section. Relative to w the larger child's weight loses exactly the old terminal weight in the small open side and gains one per new passive site on S.

* If S contains no active terminal the small open side has at least one active terminal since it retains a center. Its weight of three outweighs at most two new passive sites.
* With two active terminals on S the small open side needs some further terminal for a center there, since each center requires two ends other than its own active bin. No new passive is needed.
* With one active terminal A on S, the small open side needs at least one terminal, since even one other cut site cannot suffice by itself. If its old terminal weight is at least two, or there is no new passive on S, the budget decreases again.

Thus the only possible failure of strict decrease in this one-positive-child case is the following step,
\[
       S=\{A,y\},\qquad
       A\ \text{active},\quad y\ \text{new passive},\qquad
       \text{one old passive p and no other terminal in the small open side}.
                                                                    \tag{4}
\]
All centers there attach to A and have disjoint legs to p and y within the side. There are at most four, by the same two-fixed-site test as before. At least one is present. In the continuing child p is replaced by y and the terminal weight is unchanged. Count the possible center at y as an additional loss at this step only.

Except for (4), the total number of splits and the total weight over stopping nodes are \(O(v+E)\), excluding the small sides discarded at (4). Here are details of the accounting. Each large cut with at least three sites increases total positive budget by at most \(3|S|+6\). Contract the steps (4) in the tree of positive budgets. The number of other nodes consuming at least one budget unit, including terminal positive nodes, is \(O(v+E)\), as is the sum of terminal positive budgets. The remaining small cuts have two positive children. Their number is bounded by the number of leaves in this tree, since large cuts already cost \(O(E)\) nodes. This also bounds the number of zero-budget terminal children after excluding (4). A positive terminal weight is at most seven times its positive budget. The zero-budget nodes each cost at most six. All dropped centers at paid cuts, and the centers left at paid stopping nodes, have therefore cost \(O(v+E)\) in all.

## 6. Pay every step with no decrease

At each step (4) choose a single center of its small side. Its two disjoint legs give one physical p,y path through that center, avoiding all the active rails. Its short spoke is disjoint from the path except at the center. The whole interior of this p,y path disappears from the continuing graph. The path contains no other passive vertex. Thus consecutive transfers of a passive terminal, using y as the next p, can be joined into **one actual path**. We specify the join convention across the branching tree to avoid any claim of disjointness at a repeated cut site.

Start a token at each initial passive terminal. At any paid split send each continuing passive token to its unique child, or if the terminal is on the cut, end the token there and start a new token at that site in each child. Start new tokens also for all new passives on a paid cut. Only \(O(v+E)\) tokens are started. At an unpaid split (4) continue every other token on the large side. Continue p's token along the chosen p,y path to y. No new token at y is required.

For any one token, concatenate its successive chosen paths, leaving out times of no movement. This is simple since all sites of a movement except its endpoint are lost from the continuing graph. The open interiors of distinct movements are pairwise disjoint. More precisely two movements in different branches can intersect only on an earlier paid cut. Such an intersection must be at an endpoint because the earlier cut sites remain terminals while present, and the paths avoid all active bins and all internal passive terminals. In the same branch a former last point can first be reused only as a passive starting point. If responsibility for that point has changed there was a paid split there. Consequently deleting the first and last sites of each nonempty token path makes all these paths mutually disjoint without losing any selected center. A selected center lies strictly inside a movement and cannot be one of the deleted endpoints, even if a cut site elsewhere had been copied. The interiors of different short spokes miss these paths by §2. Every remaining path misses all rails designated active at the outset, including the whole original rail of each selected start.

Partition the remaining paths into disjoint consecutive donor portions through L sites. Their total order is at most W, giving \(O(v+E+W/L)\) portions. For each step (4) its chosen center is on one such portion and has its actual short spoke from a different start. Apply (1) of [the donor test](shared_clock_donors.md#1-one-light-arm-to-an-actual-donor), using only the active rails in the second class. Thus there are \(O(v+E+W/L)\) such steps. Each costs at most five centers including the possible loss on its own cut. Together with §§4–5 and the initial reductions this proves (1).

The control calculation [here](shared_clock_overlap_check.py), with [receipt](shared_clock_overlap_check.txt), tests the small-separation budgets, repeated zero-decrease configurations, the chain and contact bounds, and the count of site histories. It does not check the price inputs. The use of connectivity is for a small support or a genuine tripod. Connections from different losses need not coexist on one traversal.
