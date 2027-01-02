# A single separation for a forest of shortest approaches

2 January 2027 UTC. In [the inverse-power argument](radial_incidence_rate.md#3-serving-a-growing-list-off-one-short-path) the union of k cuts had price \(O_R(k(1+k+z))\). Here we pay **one linear cut** \(O_R(k+z)\). The proof uses the [central-ear torso](expander_cut_torso.md) on many rails, the [prescribed-cut sign](radial_cut_power.md) with marks and the [ordinary price comparisons](label_detour.md#1-statement-and-price-input). Price bounds before any projections are for true proper passages.

## 1. An auxiliary result on disjoint rails

Use a connected ordinary graph U with two disjoint nonempty label classes A,Y, every label used. Each proper A-to-Y path has length at most \(RD\), with \(R\ge1\). Let K be a union of h vertex-disjoint nonempty ordinary rails. Each rail is an interval of the ordinary part of such a path, beginning at the neighbor of its A end and running toward Y. Different rails may use different paths. Put marks M at U-distance at least \(\theta D\) from K for \(0<\theta<1\). Assume the marks have vertex-disjoint ordinary continuations off K to neighbors of Y. A final Y label may repeat.

Some \(S\subseteq U\), of order \(O_{R,\theta}(h)\), meets all K-to-K ears through a mark. Such ears have different ends in K and nonempty open part off K.

Take a packing of vertex-disjoint such ears. Use the [through core and torso](expander_cut_torso.md#2-the-auxiliary-graph-and-retained-positions). Fold A to s and Y to t for this calculation, keeping one edge at duplicates and adding \(st\). Write H for the through core on \(st\) and the ordinary s-to-t paths. The rails lie in H. Every ear lies in H too, by the [one-joint property](expander_cut_torso.md#5-details-of-projection), since a part outside H cannot be entered from one core site and left at another on a simple path.

Use the retained sites of that torso. The omitted pieces are disjoint and nonadjacent, have two contacts, avoid s,t and have no t incidence. The [block price cap](expander_cut_torso.md#3-an-actual-price-cap-inside-one-block) gives length at most \(5RD\) to any simple path inside one nonbridge block of \(H-t\) with both ends retained.

Choose one mark per packed ear. From either tip of its ear there is a route to t with no further K site, using the ear to the mark and the assigned continuation, erasing loops. Such a route is in H by the one-joint property. If a tip on rail J belongs to an omitted piece, that piece has a contact outside J. Hence its occurrence on the particular s-to-t extension of J crosses one of the two edges bounding J on that extension, even for a singleton J. Each rail thus accounts for at most two such pieces. At most two packed ears can meet a given piece and leave it, using a contact. An ear wholly in the piece has its mark continuation leaving through a contact distinct from t. The continuations are disjoint before t, costing at most two further ears per piece. Discard these \(O(h)\) ears. All other tips are retained. In particular the only marked-path data needed are the disjoint continuations stated above.

For ears returning to their own rail J use [the one-rail packing proof](expander_cut_torso.md#4-the-packing-bound-and-the-cut). Its interval calculation uses just the ear length lower bound and the retained-tip estimate. It includes the case where an ear hits its extending path outside J. Thus there are \(O_{R,\theta}(1)\) per rail.

For ears between different rails draw an edge between their two rails. At a fixed pair of rails every such ear lies in a single common nonbridge block of \(H-t\). Indeed the two rail portions from its tips to their A ends, now s, close the ear into a cycle using both fixed s incidences. The two rails have disjoint ordinary sites. The block contains the between-tip rail portions as well. A monotone subsequence on the two orders of tips gives a simple path zigzagging across entire ears, using alternate between-tip intervals. Its ends are retained. Thus by the block estimate the subsequence has length at most \(5R/\theta\), and by Erdős–Szekeres multiplicity is bounded.

Suppress multiplicities temporarily. A simple path of l edges in this rail projection lifts using one ear at each step and the intervening portions of its **distinct** rails. These pieces lie in one nonbridge block of \(H-t\), since the cycles for adjacent steps share the s incidence at their common rail. Both path ends are retained ear tips. Consequently \(l\theta D\le5RD\). Every subgraph of this simple projection has a vertex of degree at most \(\lfloor5R/\theta\rfloor\) by a longest path. This gives \(O_{R,\theta}(h)\) edges including multiplicities.

The total packing is \(O_{R,\theta}(h)\). Apply the marked A-path transversal theorem of [Thomas and Yoo as used in the torso](expander_cut_torso.md#4-the-packing-bound-and-the-cut), now to K and M in U. This proves the assertion. There has been no forbidden-length argument on the folded graph.

## 2. The prescribed-cut result with frozen sites

We need only the following version. Consider a test of [the prescribed-cut theorem](radial_cut_power.md#1-result) at transverse minimum d tending to infinity, maximum \(p=O(d)\), and \(O(d)\) actual labels. In addition to \(o(d)\) low open sites, mark \(o(d)\) actual open sites arbitrarily. Some true transverse pair has one proper route of value at least \(\gamma d/2\) with fixed visits to all marked sites. Variable sections of the route contain no marks or labels in their interiors. Value means the sum of their actual integer interval excesses less the entire fixed cost.

Here is the proof change. In the [connected signed estimate](label_detour.md#1-statement-and-price-input), require frozen visits to all m specified sites. It holds for the route value with m added to the low-site count. Indeed on the chain of blocks freeze the geodesic transit on every block meeting such a site. At most \(2m\) blocks are affected. Group the rest into at most \(2m+1\) consecutive runs. In the chain of blocks the number of low sites is at most twice the original number, by the disjoint hanging-part charge of [the actual chain proof](radial_label_metric.md#2-distances-in-the-graph-with-labels-restored). On splitting into the indicated runs and single blocks, the sum of low counts increases by at most two per piece. The sum of corresponding maxima is exactly the path maximum. Apply [the arbitrary-terminal estimate](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) on frozen nonbridges and the connected signed bound on the remaining runs. The frozen minimum cost, counting bridges as one, is at most \(\nu\) times the total maximum plus \(O_\nu(1+m+\text{original low count})\) for each fixed \(\nu>0\). That cost is charged with coefficient \(1+\gamma\). Reducing the tolerances proves the claimed change for the connected bound, with unchanged \(\gamma\).

Use now [the family proof](radial_cut_power.md#2-a-family-induction) at \(t=1,\ s=2,\ D_0=d,\ \rho=1,\ \xi=\gamma/2\). Its size hypothesis holds by the linear label count. At each active bin omit all child tests whose **open set** contains any marked site. This costs \(o(d)\) choices since these sets are disjoint in one bin. Apply the same unmarked family assertion at \(s=1\) to the surviving children. Marked sites on an access or at an end of a chosen offer are fixed. The only other variable part in [the final assembly](radial_cut_power.md#6-two-offers-from-different-bins-and-one-middle-piece) is the connected signed estimate in C. Use the frozen version just proved there, with the corresponding coefficient \(C_\nu\) chosen before all the count bands. This adds \(o(d)\) to the loss and leaves the price comparison unchanged. The resulting route has the stated properties. All tests remain within their previous order guards.

## 3. Common prefixes in a single forest

Return to [the short outside path setting](radial_incidence_rate.md#1-a-rail-cut-with-a-growing-number-of-mutually-separated-labels). Thus F consists of a connected ordinary graph U and the indicated incidences to L and B, with \(k=|L|\ge1,\ B\ne\varnothing\), under strict comparison. In the same simple dyadic-free host, B lies on a path P off U and L of length at most \(RD\). All proper prices in F are at most \(RD\), every two different L sites have F-distance at least D, and z counts U sites below degree three in F. Fix \(0<c<1/3\), call an L site remote if its F-distance to B is at least \(cD\). Let A denote these remote sites and \(Y=B\cup(L-A)\). We can assume \(A\ne\varnothing\).

Fix \(0<\kappa<c/10\). In U with incidences to Y take one multisource breadth-first forest rooted at Y. For each remote x take a neighbor minimizing depth in this forest, and its parent path towards Y. With the x incidence this is a shortest proper x-to-Y path. Keep its ordinary prefix down to depth \(\lceil\kappa D\rceil\), starting at that chosen neighbor. As in [the one-prefix proof](radial_incidence_rate.md#3-serving-a-growing-list-off-one-short-path) every site of the prefix has F-distance at least \(\kappa D\) from **all of Y**. Indeed a shorter approach cannot meet another A site, since each A site is at distance at least \(cD\) from B and at least D from \(L-A\). A shorter route to Y would therefore shorten the chosen proper path by erasing loops.

Let K be the union of these prefixes. It is a subforest of the breadth-first tree edges. Each leaf at its deeper end is one of the chosen neighbors. At every nonleaf keep just one link to a deeper child. This partitions K into at most k disjoint rails, each starting at an A incidence and contained in its corresponding proper path. Every A site has an incidence to K even if its chosen neighbor is internal on a rail.

We claim that for some sufficiently small fixed \(a_{R,\kappa}>0\), when \(k\le a_{R,\kappa}D\), a cut T in U of size
\[
                         |T|\le C_{R,\kappa}(k+z)                     \tag{1}
\]
meets all U paths from K to neighbors of B. This simultaneous assertion replaces the sum of per-label costs.

## 4. One bounded-ratio test at each disjoint branch

Argue on a denial sequence with \(k=o(D)\) and a disjoint path count from K to B neighbors in U whose ratio to \(k+z\) tends to infinity, using Menger. This suffices by taking \(a_{R,\kappa}\) tending to zero and the proposed constant in (1) tending to infinity. Necessarily \(D\to\infty\).

Trim the disjoint paths to leave K at their first site. Set \(\theta=\gamma\kappa/10^5\). Mark on each the first site of U-distance at least \(\theta D\) from K. The paths continue disjointly off K to B neighbors, so §1 gives a transversal S of order \(O_{R,\kappa}(k)\). Discard paths meeting S.

In \(U-S\) take the core of \(K-S\), consisting of these sites and all simple paths joining different such sites. It misses all surviving marks, as is seen by splitting paths at their visits to K. Each component touching this core from outside has just one joint to it, by [the two-approach argument](expander_cut_many.md#2-many-exits-would-give-private-branches), applied in each connected component. On each surviving path there is thus an off-core component \(W_j\) containing the mark and its final B-neighbor, through one joint \(v_j\) in the core. The bases \(v_j\) are different by disjointness, at U-distance at most \(\theta D\) from K, with their initial approaches in the core. These \(W_j\) are disjoint, miss S and K, and have contacts only at \(v_j,S,L,B\).

Prune the indices until every S site touching a remaining \(W_j\) also touches at least two others, costing at most \(2|S|\) by removing the last one or two indices at a site. Discarding branches containing any of the z original U losses costs at most z. Do the latter deletion **before** pruning, or keep the pruned witnesses available just for extensions. The remaining count still has unbounded ratio to \(k+z\).

Write \(S_0=\{s\in S:d_F(s,K)\le2\theta D\}\), \(S_1=S-S_0\). At each \(W_j\) keep edges with at least one end in \(W_j\). Include as **ordinary marked sites** all its \(S_1\) contacts. In particular a vertex of \(S_1\) may occur inside several tests. Give its visits fixed behavior by §2. Use two types of cuts.

* If \(W_j\) has an \(S_0\cup A\) contact, include \(v_j\) in its ordinary open set as well. The near class consists of its \(S_0\cup A\) contacts.
* Otherwise keep \(v_j\) as the sole near label.

In both cases use all Y contacts as the far labels. There is one at least in B. Every vertex of \(W_j\) has its full original star. The open set in each test is connected, the number of low sites plus marks is at most \(2|S|+1=o(D)\), and the label count is \(O_{R,\kappa}(D)\). Its graph has strict order as a physical subgraph of F. By the F-distances to K the transverse minimum is at least \((\kappa-2\theta)D\).

The upper bound \(2RD\) requires care. Paths can now visit **many** \(S_1\) sites internally. For a near end in A the path is already proper in F. If its near end is a base, extend from the base by the reversed initial approach in the core to K, then in K along a chosen prefix to its actual A end. The first part avoids S and the second part misses \(S_1\). Neither enters \(W_j\). For a near contact in \(S_0\cap K\), use just such a prefix back to A. For a near contact in \(S_0-K\), extend by a different adjacent \(W_\ell\) using just its open sites and a final B incidence, available by pruning. This extension misses \(W_j\), its base and every other S site. A repeated final label in this last case gives a simple cycle with just one label. Reach its open part through U from a different label up to first hit, then use the two directions to that repeated label. Their proper prices sum to at least the cycle length. This proves the upper bound, including the case of many marked visits.

Use §2. For all sufficiently large D, each of these tests offers a single real near-to-far route with frozen visits at all \(S_1\) sites and value at least \(\gamma\kappa D/4\). Its variable interiors and ordinary edges are private away from the frozen visits. No choice has another label inside.

## 5. Closing with real fixed connectors

Partition the outside path P into consecutive bins of diameter at most \(\theta D\). In both types represent a far end in B by its bin, a far end in \(L-A\) by its actual label. There are \(O_{R,\kappa}(k)\) such names in total.

In the first type represent a near end by its actual site in \(S_0\cup A\). The multigraph of offered routes on these two classes of names is a forest. At a visited P bin of a simple circuit use the actual subpath between its two contacts, possibly trivial. At a shared true site no connector is needed. The value remains positive since each bin payment is at most \(\theta D\). Visits to \(S_1\) are fixed, so compress variable sections and use the [positive circuit lifting](radial_incidence.md#5-a-projected-forest-with-the-extra-pieces). This yields a single true dyadic cycle, impossible. The used ordinary edges in the branches are disjoint since each touches its own \(W_j\).

For the second type take shortest U approaches from its bases to K, of length at most \(\theta D\). They avoid **all second-type** \(W_j\). A visit would have to reuse the unique base or use an S contact, which for this type is in \(S_1\) and farther than \(2\theta D\) from K. The approaches avoid all of \(S_1\). Partition each rail of K in bins of span \(\theta D\) or less, and give a base the name of its approach-foot bin. This costs \(O_{R,\kappa}(k)\) names because every rail has length at most \(RD\). In the corresponding projection, a simple circuit joins the two bases at any visited bin using their approaches and the bin interval, erasing loops, at cost at most \(3\theta D\). The other connectors on P cost at most \(\theta D\). The value remains positive. All fixed connectors are off the variable interiors. They may meet, and two approaches might even use one fixed edge more than once. Keep the repeated **negative** edges with multiplicity in the compressed even graph. A positive simple circuit cannot consist of two copies of one such edge. Every other used edge belongs to a private branch or is an actual fixed edge, so a positive circuit still lifts to one genuine simple cycle with independently variable sections and a dyadic price. This projection too is a forest.

The two counts together bound the number of branches by \(O_{R,\kappa}(k)\), proving (1). The marked-site device in §4 is useful because an order-k separator need not have a distance gap of order D among all its contacts.

## 6. A sharp dependence on the private labels when losses are small

In the grouping proof of [the inverse-power argument](radial_incidence_rate.md#3-serving-a-growing-list-off-one-short-path), we can now replace its hypothesis (4) by
\[
                              k+z\le\tau_R D                         \tag{2}
\]
at \(c=1/5\), for sufficiently small \(\tau_R>0\). In fact take precisely the prefixes of §3 and their **single** cut (1). The retained ordinary graph W and the forest after contracting its components are unchanged in definition. The proof of [its low count (5)](radial_incidence_rate.md#paying-the-short-tails-just-once-per-request) now bounds the low count per requested test by
\[
                w\le z+C_{R,\kappa}(k+z)+2\lceil\kappa D\rceil+1.
\]
First choose the constant a for [one individual request](radial_incidence_rate.md#2-an-individual-request-with-a-possible-extra-endpoint), then \(\kappa<\min(c/10,a/20)\), finally \(\tau_R\) small enough for both (1) and \(k+1+w\le aD\). This gives the very same grouping under (2). In particular Y includes the nonremote labels by design, and no tail needs to go through another root.

Apply this in [the depth-first projection](radial_incidence_rate.md#4-projection-and-rates), with \(4R\) in place of R for each unretained subtree. Keep the notation \(D_i\ge d,\ P_i\le RD_i,\ z=\sum_i z_i\), r for incidence cycle rank and \(\lambda\) for labels private to one list. Every test has strict order. The common host need only be simple and dyadic-free. Choose a common integer threshold
\[
                       8J<M\le \sigma_R d
\]
for a sufficiently small fixed \(\sigma_R>0\). Now every unretained subtree U with fewer than M labels passes (2) provided its own low count is at most \(\sigma_R D_i\). The small-list tests under the same low count qualify by the [individual request estimate](radial_incidence_rate.md#2-an-individual-request-with-a-possible-extra-endpoint). All the projection and identification steps hold, including splitting records ending at nonremote labels **after** the forest count. The charge for discarded tests and subtrees becomes
\[
            b_0=\frac{M}{\sigma_R}
                       \sum_{i:\ z_i>\sigma_R D_i}\frac{z_i}{D_i}.
\]
Thus at all sufficiently large d,
\[
 \boxed{\displaystyle r\ll_R
          \frac{\lambda}{M}+M
              \sum_{i:\ z_i>\sigma_R D_i}\frac{z_i}{D_i}.}          \tag{3}
\]
In particular
\[
  \boxed{\displaystyle
         r\ll_R\frac{\lambda+z}{\sqrt d},\qquad
         r\ll_R\frac{\lambda}{d}
                    \quad\text{if every }z_i\le\sigma_R D_i .}       \tag{4}
\]
For these take M of order \(\sqrt d\) and d, respectively. A single cycle in a clean sublist now requires \(\Omega_R(d)\) private labels in that sublist. This is the order of the [two-copy bare-path obstruction](expander_cut_obstructions.md#3-a-cycle-of-physical-tests) whenever its donor and order assumptions are available. The obstruction is conditional, so (4) does not assert that a family of counterexamples of arbitrarily large scale exists.

All smallness choices here use only the fixed ratio and the stated signed inputs. Neither the numerical threshold nor the coefficient in (4) is evaluated. This statement controls rank even when the constituent orders and arities are very different. It has no lower bound on the minimum proper price in the physical separating sets of a putative minimum.

[Finite controls](radial_joint_check.py) and [receipt](radial_joint_check.txt) cover 1,430 rails, 5,456 individual requests in 602 contracted groups, 1,000 traversals in single blocks and 2,000 splits at actual label roots. Run `python -B radial_joint_check.py` with NetworkX. These synthetic controls do not test the signed constants.
