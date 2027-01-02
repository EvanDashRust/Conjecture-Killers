# A prescribed subgraph and one whole component per request

2 January 2027 UTC. We can keep both common endpoints on an initial 2-connected subgraph K and allow each requested passage to use only K and its own component. In one case all selected components retain **every** label on their own side. In the other we obtain two distinct systems of tree routes, with the uncertainty on omitted labels made explicit.

## 1. A finite theorem

Take a finite simple 2-connected G and any 2-connected subgraph K. A component C off \(V(K)\) has a set \(L_C\) of at least two different exterior vertices, all in K. A record has a nonnegative weight, belongs to one C, and specifies **two different** labels of C with a nonempty list of permitted proper passages between them. Each such passage uses a nonempty ordinary interior in C, with no visits to K except at its ends. The list can be all actual passages. One can also require use of a particular marker or one chosen price. Different records of a component need not agree on their two labels.

Normalize all weights to sum to 1. Assume that the total weight at each C is at most \(1/32768\). Then some \(p\ne q\) **in K** admit two groups of records of weight at least \(1/65536\) each, with these properties.

1. No component is used by both groups. There are two sets of K sites disjoint off p and q. For each selected record two fixed K tails on its own side turn **every** one of its permitted passages into a simple p,q path. A tail can have length zero.
2. Every cross choice gives one true simple cycle. There are no other excursions off K. With the tail prices added, the two groups' complete menus have a genuine Cartesian product.
3. If every bipartition of \(V(K)\) into two nonempty connected parts splits the labels of components of total weight **below \(1/1024\)**, we can insist that every selected C has **all** its labels on the corresponding side. The two K supports completed by an added pq edge can each be taken 2-connected. Every incidence at every open site of the selected components then stays on its side.

This is a statement for a common list whose labels and tests can be chosen before the endpoints. It differs from [TwoLists](TwoLists.md), which allows separate prescribed populations at the expense of freeing the terminals.

## 2. A connected cut carrying many prescribed pairs

First suppose some connected bipartition splits the **prescribed pairs** of weight \(W\ge1/1024\). Orient those records across it. Choose a spanning tree in each side and in each tree take a centroid of the weighted endpoints of this list. These are p and q. Every branch off its centroid has endpoint weight at most \(W/2\). Group the branches in each tree into two classes so that including the centroid in **both** classes gives both at least \(W/4\). Indeed accumulate branches until reaching \(W/4\); the sum is then at most \(3W/4\). If it is never reached the centroid suffices by itself.

Use the four combinations of classes. Some opposite two combinations each contain weight at least \(W/8\). Otherwise a combination of weight below \(W/8\) could be taken from each opposite pair. The chosen two are in the same row or column, contradicting its coverage. Double membership at a centroid is harmless in this argument. K tails along the trees for the two chosen combinations have disjoint interiors across families, and do not contain another record's end on the opposite side except at p or q.

To avoid reusing any C on opposite sides, assign each whole component independently and fairly to just one chosen group. With initial group weights a,b and contributions \(a_C,b_C\), the expected product is
\[
        \tfrac14(ab-\sum_C a_C b_C)
              \ \ge\ \tfrac14 ab(1-\max_C w_C/\max(a,b))
              \ \ge\ 3ab/16 ,
\]
since \(a,b\ge1/8192\). Here \(w_C\) is the total weight in C. A coloring attaining at least the expectation keeps at least \(3/16\) of each group. This suffices. The same estimates hold with integral weights before normalizing. No endpoint movement in K is priced as free. Each route has a fixed actual price, and the sum of all four tails of **one** paired choice is at most \(|V(K)|-2\).

## 3. Low crossing load

In the remaining case every connected bipartition has prescribed-pair weight below \(1/1024\). Give each record one of its two ends arbitrarily as its home. The home mass at any vertex is below \(1/1024\) by the connected cut isolating it. Apply [FreePair](FreePair.md) to K with the home masses. Write p,q for the selected ends, and A,B for the unions of actual path interiors. Thus each of \(K[A\cup\{p,q\}],K[B\cup\{p,q\}]\) becomes 2-connected on completing by pq. Each of A and B carries home mass at least \(1/512\).

Make a connected bipartition with A and p on the first side and B and q on the second. This is possible since the paths through A can be followed to p without q and similarly on B. Every remaining component outside \(A\cup B\cup\{p,q\}\) can be assigned to one side at which it has a neighbor.

For the first selection, put on the first side only those remaining components all of whose neighbors lie in \(A\cup\{p\}\). They each have two distinct neighbors there by 2-connectivity. Assign all others to the second side. The first part completed by q and pq is still 2-connected. Indeed on deletion of a site of the original support each added component still attaches; on deletion inside an added component every surviving piece reaches the old support by 2-connectivity of K. Retain the records with home in A whose two specified labels lie on this first side. Their weight is at least \(1/1024\) by subtraction of the crossing mass. For the second selection do the reflected construction, putting only the components forced to \(B\cup\{q\}\) there. These two **retained** parts are disjoint. This uses two different accounting cuts and not an assumption that all unassigned components were forced to one side.

For each retained record, add a two-step dummy route between its labels in its own completed support. This preserves 2-connectivity. A p,q path through the new site has to use the route and cannot use a formal pq edge. Remove the route and use the resulting two real tails in K. Insert any of the record's actual passages. The open components for the two lists can now be separated by the same random assignment as in §2. All resulting paths have exactly the required support convention. The tail cost for one paired choice is again at most \(|V(K)|-2\), since the two families of tails together are a forest of two paths before the two outside passages are inserted.

For the additional hypothesis of §1 part 3, discard instead **all** records in a component whose entire label list was split by the corresponding accounting cut. This costs less than \(1/1024\) on either list. Every remaining C has its whole list on that side and thus cannot occur on the other list. Every label pair of a selected C can now use the dummy-route proof, even pairs not initially specified. With all selected components induced on their own side, all losses from original incidences are on K. This finishes the proof.

## 4. If a connected cut splits many whole components

There is a useful variant for a population of **markers**. Suppose the load of split **components** is at least \(1/1024\), even though the initially prescribed pairs need not be separated. For each marker in such a component choose a proper passage across that particular split by [FreePair §1](FreePair.md#1-theorem), before selecting the two tree centroids. This furnishes the high-load hypothesis of §2 with all those markers. The same works for a prescribed activated interval at each C if the activation theorem applies on that actual cut and no particular internal marker is required. Do not combine the two assertions without a joint witness. For an individual weight per C a single good crossing suffices to qualify it, regardless of the number of its contacts or the length of the other possible crossings.

In this case only the two requested labels are guaranteed access inside the respective tree branches. The other labels can remain on a different branch. The original test of C still keeps its full ordinary stars by retaining **all** labels as exterior sites. This does not imply full ordinary degrees when those labels are removed from a new induced side.

## 5. A small 2-connected K in a true minimum

Suppose H is an order-n 2-connected minimum, with the guarded uniform disjoint path inequality at exponent \(\delta>0\). For h vertex-disjoint paths in H the sum of their orders is at most \(C n^{1-\delta}(1+h)^\delta\). This follows from [Mabel radial_uniform_all §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_all.md#1-statement-and-order-convention) using \(n\le2N\) and at most one low site. It is an input here. The following construction uses no stronger rate.

For any \(2\le h\le n\) we can choose an induced 2-connected K with
\[
                 |V(K)|=O(n^{1-\delta^2}h^{\delta^2}),\qquad
                      |C|< n/h\quad(C\text{ off K}).            \tag{1}
\]
Take a depth-first spanning tree and keep all its vertices whose rooted subtree has at least \(n/h\) vertices. This is a rooted subtree with at most h leaves, since their full descendant sets are disjoint. It splits into at most h disjoint paths by keeping one downward edge at each nonleaf. Singleton paths can be counted separately at cost at most h. Thus its order is \(O(n^{1-\delta}h^\delta)\). Every remaining component lies in one omitted child subtree, by the ancestor property of depth-first search.

Use an initial cycle through two kept sites, adding one extra site to the request list if needed. For each still absent kept site add a single ear through it, by a two-fan to the current 2-connected subgraph. Its open part is disjoint from every earlier addition. The first cycle opened at one edge and the open ear interiors are therefore disjoint paths, at most one more than the kept order. Apply the same inequality again and induce on this vertex set to obtain (1). The fan construction also occurs in [Mabel expander_return_layers](https://github.com/EvanDashRust/Conjecture-Killers/blob/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion/expander_return_layers.md). Here inducing the graph means retaining all H edges between the selected sites. No minimum-degree claim is made on K.

Take \(h=\lceil n^\alpha\rceil\) for any fixed \(0<\alpha<1\). Then K has sublinear order and every component has sublinear order. Thus for all large n any linear set of sites outside K, each with a prescribed proper request through that site, gives a **quadratic** product at a pair on K. The available list could also be a linear number of pairwise disjoint bounded private networks. Mark the sites of K in the original private-network extraction so all selected open parts miss K. The actual exterior-neighbor labels of a network can touch K. A through path between K labels using one of its open sites must traverse it. If the network is inside just one component C off K, changing its private traversal adds no new visit to K.

A further consequence at one-defect minimality is that each omitted C has a distinct K site with degree two in K, missing a nonempty set of edges all going to C. Otherwise deleting C would leave at every remaining vertex degree at least its original requirement (three, or two at the specified defect). Such a site cannot be the designated defect and cannot pay for two components. This is the private contact observation of expander_return_layers. Summing gives at most \(|K|\) components. For any fixed \(0<\xi<(1-\alpha)\delta^2\), components of order below \(n^\xi\) have total order \(o(n)\). One can discard all their markers before applying the theorem. The conclusion then forces linear populations served by two groups of **whole, individually polynomial-sized components**, with no upper bound on arity and with no assumption of distinct prices.

## 6. Limits of the count

The two ends are on K but need not be on a previously specified smaller balanced cut. The theorem does not assert a polynomial lower bound on an individual passage price in terms of component order. That is a volume question. For a price obstruction one can now work with **one** component at a time against each fixed opposing choice, using its assigned tails. The high-load case still permits many unused labels and opposition through just two contacts at a time.
