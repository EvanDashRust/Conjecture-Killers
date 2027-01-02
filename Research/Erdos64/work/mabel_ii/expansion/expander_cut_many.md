# Signed excess across any prescribed cut with many labels

2 January 2027 UTC. This continues [the bounded-label cut proof](expander_cut_signed.md) using the [central-ear transversal](expander_cut_torso.md). There is no factor for the number of labels multiplying the maximum price. The cost for many labels comes from **failed physical folds** at different powers. No bound on label degrees or order of the surrounding graph is assumed.

## 1. Result

Take the notation, graph and strict comparison of [the bounded-label result §1](expander_cut_signed.md#1-a-fixed-transverse-pair). In particular the open graph Z is connected, its actual exterior labels \(L=A\sqcup H\) have two nonempty classes, and z is the low count in Z, including all its listed label incidences in the degrees. Use only the minimum D and maximum P of passages from A to H with nonempty interior entirely in Z. Use the same \(\gamma\in(0,1]\) and guarded numerical inputs as there.

For every fixed \(\eta>0\) there is a finite \(C_\eta\) such that **some** \(x\in A,\ y\in H\) have
\[
        \boxed{\displaystyle
             E_{xy}\ge \gamma d_{xy}-\eta P
                       -C_\eta\big(1+z+|L|\log(2P)\big).}       \tag{1}
\]
Here \(E_{xy}\) is the maximum of \(u-2l\) over intervals of consecutive actual proper prices \([l,u]\) at that one pair, and \(d_{xy}\) its proper minimum. One may weaken \(d_{xy}\) to D. In fact the pair can be required to be the ends of **any shortest transverse path**. We use no assertion about pairs that do not attain D.

It suffices to prove this on a sequence with
\[
       D\longrightarrow\infty,\qquad P\le RD,\qquad
                    z+|L|\log(2P)=o(D)                         \tag{2}
\]
for a fixed R. Indeed failure for the ends of a shortest transverse path as \(C_\eta\to\infty\) implies these assumptions by the singleton excess \(-D\). We prove \(E_{xy}\ge(\gamma-o(1))D\) there.

Fix any small \(0<\kappa<1/10\). Write \(Q\) for one shortest transverse path from x to y. Use integer coordinates \(0,\ldots,D\) on Q. Let J be the subpath of coordinates in \([\kappa D,(1-\kappa)D]\). Every route from J to a label, with all sites before that label in Z, costs at least \(\kappa D\). For an A label take the Q suffix to y, and for an H label take the Q prefix from x, erasing loops if necessary. A route shorter than the corresponding coordinate requirement would contradict the minimum D.

We first prove that the maximum number of vertex-disjoint Z paths from J to neighbors of L is \(o(D)\). No disjointness at the true label sites is meant. The last step will turn this into a genuine signed interval.

## 2. Many exits would give private branches

Suppose to the contrary there are \(\Omega(D)\) such paths. Truncate each to leave J at its first site and to finish at a neighbor of L. No label is included. Fix
\[
                          \theta=\gamma\kappa/10^5 .
\]
Mark on each path its first site of Z-distance at least \(\theta D\) from J. This exists since every neighbor of a label has Z-distance at least \(\kappa D-1\). Use [the central-ear transversal](expander_cut_torso.md#1-statement), obtaining \(S\subseteq V(Z)\), \(|S|=O_{R,\theta}(1)\), hitting all J-to-J ears through those marks. Drop paths meeting S, at most \(|S|\).

In \(Z-S\) take the core C consisting of \(J-S\) and the union of all paths between two different sites of \(J-S\). It has no surviving marked site: a path through such a mark would give one of the prohibited ears by splitting at all J visits. In each component with a site of \(J-S\), every part off C has just one attachment to C, by the two-approach argument of [the core proof](expander_cut_signed.md#3-fixing-one-or-both-labels). This includes a component containing just one site of \(J-S\), with that site as joint.

Consequently on each surviving path the final part from a joint \(v_i\in C\) runs into a component \(U_i\) off C containing its marked site, and ends there. Indeed a return to C would repeat the joint. The initial part to \(v_i\) was entirely in C. These \(U_i\) are different since the paths are disjoint at their joints. They have the following properties.

* \(v_i\) has Z-distance at most \(\theta D\) from J, as it precedes the first mark. Thus every \(v_i\)-to-L passage off L costs at least \((\kappa-\theta)D\).
* The possible contacts of \(U_i\) are \(v_i,S,L\). It sees at least one L label. All its stars are retained with those contacts.
* We can and do take \(U_i\) disjoint from all of Q. Each consecutive portion of the ordinary Q path off S can meet at most two off-core components since any visit to one coming from C cannot return to C. Thus at most \(2(|S|+1)\) of the disjoint U need be dropped.
* We can also assume that every S site adjacent to an indexed U has a neighbor in at least two **other** indexed U. While some S site has only one or two incident indices, discard those indices. Each such step permanently removes that site from use, costing at most \(2|S|\) in total.

There remain \(\Omega(D)\) incidences \(v_i,U_i\), with open sets pairwise disjoint and avoiding all the listed contacts.

## 3. All local prices are bounded, before any label fold

In each \(U_i\) restore \(v_i\) and all its S and L contacts, keeping only edges touching \(U_i\). Every proper passage between two of these contacts costs at most \(2P\).

Indeed any real route between L labels, possibly equal, with simple open part entirely in Z and no repeated edge, costs at most \(2P\). For opposite classes this is immediate. For one class, reach the open part through Z from an opposite label, stopping at the first hit. Each direction on the route then gives a transverse path and their sum pays its price. The same argument allows a length-two passage with two distinct endpoints.

For an S contact in a tested passage, extend through a different \(U_j\) to an L label. At two different S contacts use different such \(U_j\), by the last condition of §2. These extensions meet only at a possibly repeated L label. If one end of the passage is \(v_i\), use the reversed initial approach in C from §2 up to the first Q site, then follow Q to an L end. The approach may be trivial. When the other contact is in S and itself on Q, choose the direction avoiding that contact; the first Q site is distinct from it since the approach avoids S. All used open sets miss Q. The core approach hits none of them. Thus this is an actual route as just tested, proving the bound.

## 4. One fold and two true incidences

Drop the at most z indices with any original low site inside \(U_i\). This costs \(o(D)\) by disjointness. In each remaining test **fold all contacts in \(S\cup L\) together** to a single site t, distinct from \(v_i\). A duplicate or a new dyadic opens to a path of power price between two different real labels in \(S\cup L\). At a duplicate this price is two. Otherwise the cycle must contain t and cannot open to the same real site, since that would already be a physical dyadic cycle. It can contain \(v_i\), so splitting there gives a price bound \(4P\) by §3. The open parts are pairwise disjoint off \(S\cup L\), including any visits to the different \(v_i\).

At each power the failed pairs form a simple dyadic-free graph on \(S\cup L\). Indeed repeated pairs would close at the doubled power. A simple dyadic in this projection would lift to one true dyadic by the private open supports. Since \(S\cup L\) belongs to the original graph of strict order below N, the projection is 2-degenerate by strict comparison. Thus the failed indices number at most
\[
                          2(|L|+|S|)\log_2(4P)=o(D).
\]
This common projection is the only place requiring a logarithmic factor on the label bill.

At each successful fold, t has degree at most two. The folded graph is simple, dyadic-free and of order below N, with all \(U_i\) sites of degree at least three. If t had degree at least three the only possible low site would be \(v_i\), which has at least one neighbor. Prune it if it is a leaf to get a forbidden one-defect test. Consequently there are at most **two actual incidences** from \(U_i\) to \(S\cup L\) in total. No distinct incidences were lost in a successful fold. At least one goes to L.

## 5. A fixed true label and a full interval near a power

Choose an actual L contact \(y_i\) at each remaining index. First consider those that also have a contact \(s_i\in S\) at Z-distance at most \(2\theta D\) from J. Take the real graph on \(U_i,v_i,s_i,y_i\), keeping edges involving \(U_i\). Its low count is at most three, since there are no other contacts. The minimum price between \(s_i\) and \(y_i\) is at least \((\kappa-2\theta)D\) by the distance of J to L. Its maximum is at most \(4P\), splitting at \(v_i\) if used and applying §3. In particular every such path is proper between \(S\cup L\) labels, allowing \(v_i\) internally.

On all other indices take the actual graph with just \(U_i,v_i,y_i\). All incidences from \(U_i\) to \(v_i\) are retained. Dropping the possibly remaining contact loses at most **one edge**, so again there are at most three low sites. The minimum \(v_i\)-to-\(y_i\) price is at least \((\kappa-\theta)D\); the maximum is at most \(2P\) by §3. All such paths have open part inside \(U_i\).

Apply the [guarded connected signed bound](label_detour.md#1-statement-and-price-input) in these actual graphs with tolerance \(\gamma\kappa/(100R)\). At all sufficiently large D each tested pair therefore has an actual interval \([l,u]\) with
\[
                        u-2l\ge\gamma\kappa D/2 .
\]
For \(r=\lfloor\gamma\kappa D/10\rfloor\), use the least power B at least \(l+r\). It satisfies
\[
                r\le B\le 2(l+r)\le u\le4P,\qquad
                              [B-r,B]\subseteq[l,u].
\]
There are only \(O_{R,\kappa,\gamma}(1)\) possible B at a given D. In the first case (a near S contact), choose the path of price B. For fixed B the pairs \(s_i,y_i\) are simple and dyadic-free by the same projection argument as in §4, since all extra visits to \(v_i\) are private. Thus only \(O_{R,\kappa,\gamma}(|S|+|L|)=o(D)\) such indices occur.

There remain \(\Omega(D)\) different \(v_i\) in the second case offering an interval \([B-r,B]\) to one actual \(y_i\), with a **common** power B after restriction. In particular none of the remaining \(U_i\) sees any S site at Z-distance at most \(2\theta D\) from J.

## 6. Projecting powers on one short tree

For each surviving \(v_i\) take a shortest Z route to J. It costs at most \(\theta D\) and misses **all** surviving \(U_j\). Indeed any S contact on it is at distance at most \(\theta D\) from J, hence cannot enter such a \(U_j\). The only other possible entry or exit is its sole joint \(v_j\), which cannot be revisited on a simple route with both ends outside the open set. This also works at the starting joint itself.

Group the route ends on J into consecutive bins of span at most \(\theta D\), keeping one bin with \(\Omega(D)\) indices. Its subpath with all the selected routes has a vertex within distance \(2\theta D\) of every retained \(v_i\) in this union, by using one end of the bin as root. Take a shortest-path tree there rooted at this site, pruning to the selected \(v_i\). The tree has diameter at most \(4\theta D\le r\), misses L and all the open \(U_i\) in this test. There is no maximum degree assumption on it.

Mark its selected \(v_i\). Repeatedly take a deepest node w with at least two marked descendants, counting itself. Each child subtree then has at most one mark. Group all the remaining marks at or below w and remove this entire subtree before continuing. At most one mark is left over. The w-to-mark tree paths in one group are disjoint except at w, allowing a trivial one. The subtrees used by the different groups are disjoint.

* In each group of size between two and seven take a pair. The tree distance a between the pair is at most r. Use one arm of price B and the other of price \(B-a\) to obtain a route of price \(2B\) between actual L labels. A repeated label would give a single simple dyadic cycle. For different labels project this edge on L. These routes have pairwise disjoint interiors off L. As in §4 there are at most \(2|L|\) such edges, paying at most \(14|L|\) marks.
* In each group of size at least eight, use **every** mark. If its tree distance to w is a, the arm of price \(B-a\) gives a route of price B from w to a real L label. Again these have disjoint interiors off their endpoint set. If their total number is t, their projection uses at most \(|L|+t/8\) sites. These are different physical sites of the original graph, so the same projection bound gives \(t\le2(|L|+t/8)\).

Both counts are \(o(D)\), contradicting the number of marked sites. We have proved the disjoint exit bound in §1. The use of the second case prevents a large star in the connecting tree from spoiling the private-interior requirement of the projection.

## 7. Keeping exactly the required terminals

By vertex Menger in Z there is a set T of \(o(D)\) sites meeting all paths from J to the Z neighbors of L. Such a path may meet a terminal of this cut problem in T. Retain in \(Z-T\) the components meeting \(J-T\), then restore T and take the induced graph. Every site off T in this retained graph has its entire true star: it has no incidence to L, and all its other neighbors were kept. In particular the graph contains J with every edge, even if T removed some sites there.

Take the component containing J. Use the **first and last** ordinary Q sites in this component as terminals, at coordinates a and b. They are distinct with
\[
                       b-a\ge (1-2\kappa)D-2 .
\]
Every price between them extends by the unchanged exterior Q portions to a simple transverse x,y path. In particular the maximum is at most P, and the minimum is at least \(b-a\) by shortestness of Q. The component has at most \(z+|T|=o(D)\) low sites and strict order below N. The connected signed bound, at each fixed positive tolerance and then letting that tolerance decrease, yields
\[
                    E_{xy}\ge\gamma(b-a)-\{D-(b-a)\}-o(D)
                         \ge \big(\gamma-2(1+\gamma)\kappa-o(1)\big) D .
\]
All choices use the same two exterior Q portions. As \(\kappa>0\) is arbitrary, the conclusion of §1 follows, including the assertion for each shortest transverse pair. The fixed Q portions are allowed to be empty in the vertex representation; all endpoint incidences are in fact the same as on Q.

## 8. Any rail and any distant subset

Here is the stronger intermediate conclusion. In the same graph on Z and L, let Q be **any** proper passage, and J any nonempty consecutive interval of its ordinary sites. Take a real scale \(d\ge1\), constants \(R\ge1,\ 0<\kappa<1\), and a subset \(F\subseteq L\). Suppose every proper passage between distinct labels has cost at most \(Rd\), and every route from J to a member of F with all sites before the label in Z has length at least \(\kappa d\). There is a set T in Z meeting every Z path from J to a neighbor of F with
\[
                \boxed{\displaystyle
                  |T|\ll_{R,\kappa} 1+z+|L|\log(2+d).}          \tag{3}
\]
Other labels can be arbitrarily close to J.

Apply Menger only for F and give each selected disjoint path a final **F** incidence. Divide L into two classes separating the ends of Q. Use the [central-ear proof](expander_cut_torso.md#1-statement) with scale d in place of D. Its geometric argument needs Q to be a proper transverse passage and the bound \(Rd\) on all transverse prices. The markings are at distance \(\lceil\theta d\rceil\), possible for large d. Bounded d costs at most \(Rd+1\) sites by taking J itself.

At each \(U_i\) remember its final F incidence. Section 3 uses all L and the same price bound, and §4 still folds all of \(S\cup L\), including labels near J. In §5 take \(y_i\) specifically from F. Any other L contact can be dropped at the expense of **at most one** missing incidence, since t had degree at most two. The lower price estimates of §§2 and 5 are needed only for passages ending in F. All upper prices are bounded by \(4Rd\). The short tree of §6 is in Z.

In counts, the initial exceptions at §2 cost \(O_{R,\kappa}(1)\). At §4 the loss is at most \(z+2(|S|+|L|)\log_2(4Rd)\). At §5 the first case costs \(O_{R,\kappa}(1+|L|)\). The rest fall in boundedly many power classes and boundedly many bins along Q, each having \(O(|L|+1)\) indices by the tree argument. Thus this is a packing bound of the order in (3), and Menger gives the separation.

In the fixed-label situation of §§5–6 the last projection can be shortened as in [the two-level proof](radial_cut_linear.md#4-pay-the-log-only-once). Two indices with the same terminal \(y_i\) and same bin of approaches give a simple connection between their \(v_i\) of length at most \(3\theta d\) by erasing loops. The two intervals of positive excess close directly with that connection and their common endpoint. The tree version is useful even when the terminal can vary with the price.

## 9. Checks and downstream results

Run `python -B expander_cut_checks.py` with NetworkX. The [script](expander_cut_checks.py) checks 350 folded cores with 8,386 priced paths, 980 cut routes, 1,175 retained geodesics, and 525 trees with both pair and common-root payments. [Receipt](expander_cut_checks.txt). The tests cover finite interfaces including the [bounded cut](expander_cut_signed.md), [central-ear lemma](expander_cut_torso.md) and [preserved-label forest](expander_cut_forest.md). They do not check the uniform detour thresholds.

The [two-level proof](radial_cut_linear.md) removes the logarithm in (1). For the use of (3) in a [full incidence forest](expander_cut_forest.md) it suffices to remove that logarithm when there are just boundedly many nearby contacts. [Two obstructions](expander_cut_obstructions.md) separate the free-pair and prescribed-pair losses.
