# A positive crossing at four contacts

**Written theorem under the earlier detour inputs.** Let X be finite, simple, 2-connected, dyadic-free, of order strictly below the [one-defect minimum](terminal_comparison.md#exact-reduction) N, allowing infinity. A dyadic is a power of two at least four. The minimum is over nonempty dyadic-free graphs of minimum degree at least two with at most one bivalent. Let two disjoint pairs of sites be designated. Every site outside the four has degree at least three. For some x and y on opposite sides the simple path lengths from x to y satisfy
\[
                         M(x,y)\ \ge\ 2d(x,y)+1 ,
\]
where M is maximum and d minimum. The other two sites may occur internally.

The input results include computer-assisted detour estimates. This proof does not assume a common comparison at all four starts, an upper degree bound, 3-connectivity of a cap, or a minimal member of the four-contact class. It fixes one bivalent x and assigns the two *actual* targets the separate charges \(-d(x,y_j)\). There is at most one spare in this transport. We never pay for a fictitious target edge in a cycle.

Assume to the contrary that every crossing satisfies \(M\le2d\). Write \(x,x'\) on one side and \(y_0,y_1\) on the other. Throughout an individual argument x is bivalent. Call \(x'\) the spare only if it is bivalent. We can exchange sides. We run the fixed-start argument only when **at least one** of the following holds.
* The other site \(x'\) is full.
* Both targets are bivalent or both are full.
* \(x,x'\) are adjacent.

These choices suffice for the final case split. This restriction keeps a possible high target from being used twice in the first deletion comparison.

## Distances and deletion

Fix \(y=y_j\). Crossing distance one is impossible. Every vertex lies on an x,y path by 2-connectivity, and at most one two-edge route exists by square exclusion.

Suppose deleting x,y disconnects X. There are exactly two components, each meeting both ends and receiving exactly one x edge. With its edges to x,y each is a chain of blocks between them. Indeed a part off that chain has only one attachment in X. A chain with no interior bivalent has maximum at least twice its minimum plus one, by the [ordinary three-edge theorem](full_third.md) on each nonbridge block. There is at least one such block, and at most one more bridge than nonbridge blocks. Hence both components must contain a further bivalent, one in each.

In particular \(x'\) and the target other than y are bivalent. Thus the case of two full targets never reaches this branch. If y is high we now have \(x,x'\) adjacent by the restriction above.

Take the chain C containing \(z=x'\). Put \(D=d(x,y)\) and let its through minimum be \(D_C\). On either chain the through maximum is at least twice minimum minus two, and equality requires a two-edge path or a single block with the spare off its ends between two leaf edges. For this count a nonbridge block containing the spare off its ends contributes at least zero, and a spare junction between bridges permits at most one extra bridge. This is the [one-spare private-piece count](four_bivalent_equality.md#private-pieces-and-the-alternatives-before-the-chain). Thus \(D_C\in\{D,D+1\}\). Also the x,z maximum in C is at least twice its distance s **in C** minus one. To see this, on the initial block chain to z every nonbridge block contributes at least three to maximum minus twice minimum except possibly the last block if z is internal to an original block. That block contributes at least zero by [one spare](spare_detour.md), allowing the unused exit as the spare. The x end may have a bridge. There are no successive bridges before reaching z, since the only possible such junction is z itself.

If \(D_C=D\), a longest x,z passage in C can be taken avoiding y when y is bivalent, since the latter then has just one incidence in C. If y is high take the edge \(xz\) instead, which still gives \(2s-1\) at \(s=1\). Thus no passage through the other chain from y to x will also use y on the returning leg. The x,y and x,z shortest routes in C share the first edge, so \(d(y,z)\le D+s-2\). Going by the other chain to x, then to z in C gives
\[
                   M(y,z)\ge2D-2+2s-1>2d(y,z).
\]
Otherwise C attains equality in the private-piece count. Since \(D\ge2\), C has a single nonbridge block with ends u,v at x,y respectively, distance \(r=D-1\), maximum \(2r\). In that block write \(p=d(u,z),q=d(v,z)\). The preceding route by x now gives
\[
        2+2q\ge M(y,z)\ge 2r+1+M_C(u,z)\ge 2r+1+2p.
\]
Here \(M_C(u,z)\) uses the block and the last bound is [one spare](spare_detour.md). Thus \(q=r+p\) by integrality and the triangle inequality. In the block a u,v path through z gives \(2p\le r\), and a u,z path through v gives \(2r+p\le M_C(u,z)\le1+2p\). This is impossible for \(p\ge1\).

Hence \(X-\{x,y\}\) is connected. Distance two is also impossible. Let the neighbors of x be a,b with ay present. In the deletion any a,b path has at most two edges by appending xb and ay. Two close a square through x, so ab is present. A b,y path avoiding x,a exists by 2-connectivity, starting from x in \(X-a\). It has length at most two by prefixing xa,ab. Length one closes a square through x,a, and length two closes a square through a. In summary
\[
                         D_j=d(x,y_j)\ge3 .                  \tag{1}
\]

## Pruning with two separate targets

In \(X-x\) mark the two neighbors of x on the left and the two targets on the right. Use [arm pruning](core_detour.md#core-and-arms). For clarity, add an auxiliary terminal t joined to the two targets for connectivity only. This preserves 2-connectivity and deleting x,t leaves a connected graph. No order, degree or short-cycle estimate is used on the augmentation. No component after a pruning deletion can be missing the left marks, by 2-connectivity of the original X with the represented arms restored. Thus we only bundle left arms and leave the right targets fixed. In the final connected core K, both mark sets have size two by 2-connectivity, and every component after one deletion meets both surviving sets. A common mark \(y_j\) would give either an edge \(xy_j\) or a private arm with interior disconnected from the rest after deleting \(x,y_j\), both impossible. The two left arms are private and have 2-connected completion or are edges. Write their minima \(a_i\) and maxima \(2a_i-1+\sigma_i\). The [private comparisons](spare_detour.md#the-single-loss-in-a-private-piece) give zero surplus for a bare arm, at least two for an ordinary nonbare arm, and at least minus one if the spare is inside. Off the marks all degrees are retained.

For every left mark i and target j, every simple core crossing length h satisfies
\[
 z_{ij}=D_j-a_i,\qquad z_{ij}\le h\le 2z_{ij}+1-\sigma_i.       \tag{2}
\]
Use the short or long arm separately. Both matching sums of z agree.

If K has a cut vertex or has no separator of the two mark sets of size at most two other than the whole sides, use the [leaf-block selection](fixed_chart.md) and [complementary charts](chart_ports.md). For the cut-vertex case the two marks on each side must already lie one in each of two leaf interiors, so the leaf argument applies directly. Let p,q be the matching sums of proper minima, forbidding internal visits to the other two marks. A matching of unrestricted maxima has sum at least \(2\min(p,q)+\max(p,q)\) by traversing the two charts in separate choices. By (2),
\[
                    \max(p,q)\le2-\sigma_0-\sigma_1\le3 .
\]
If both sums were two the four edges make a square. Consequently one arm contains the spare with surplus minus one and the other is bare. By (1) both proper distances in the bare row are at least two. Hence both are two and the remaining row is \(1,1\). In particular \(D_j=3\). The chart traversal starting in the nonbare row costs at least five, but (2) there gives at most four since its arm minimum is at least two. This is a contradiction.

Thus K is 2-connected and has an interior separating pair. We use a maximal ordered chain including one such pair, between its two extreme pairs of marks. The ordering works with auxiliary terminals joined to the two pairs. All comparisons below take place in X.

## The budget

Use the [chain and listed steps](core_budget.md#the-steps-and-the-numbers), applying the [one-spare versions](spare_detour.md#budget-and-ordinary-approaches) whenever required. These require ordinary degrees only off the marks, with the one possible exception. A listed step is a rung (the longest available path using resources on a pair), an active overlap or a disjoint interval. A gap consists of the remaining private rail moves between listed steps. The first listed step meets the left extreme, and the last meets the right extreme, by core connectivity as in the chain proof. They are distinct since the extreme pairs are disjoint and the chain has an interior pair. The open sides of each step intersect only at the specified interfaces. Only a spare internal to a tested piece, including a whole moving rail of a gap, costs a charge. Different such interiors are disjoint.

On the left take actual paths from x beginning with the arms. On the right take paths from either target. At each current pair let \(f_i,F_i\) be minimum and maximum for paths avoiding the other site of the pair, and \(U_i\) maximum for all paths. On the right only, add \(p_j=-D_j\) to a path from \(y_j\) for a minimum and \(2p_j\) for a maximum. Before any right step the data are \(f_j=p_j,\ F_j=U_j=2p_j\). Write
\[
 \begin{split}
 Z&=f_0+f_1,\quad H=F_0+F_1-2Z,\quad
 \Phi=\max U+\min F-2Z,\quad \Psi=U_0+U_1-2Z,\\
 I&=\max(\Phi,H+1),\qquad O=\min(\Phi,\Psi-1).
 \end{split}
\]
The [join at a common pair](full_transport.md#two-estimates-at-the-same-cut) gives
\[
        I_L+O_R\le0,\qquad O_L+I_R\le0,\qquad H_L+\Psi_R\le0.   \tag{3}
\]
Indeed a clean prefix and an unrestricted suffix, or vice versa, concatenate simply. Every resulting maximum score is at most zero since its endpoint is an actual \(y_j\). For each matching site the sum of the two shortest scores is nonnegative by the definition of \(D_j\). If \(I_L=\Phi_L\), use one maximum unrestricted path from each side joined to a clean maximum from the other at its own site. Otherwise use the two left clean maxima and the right unrestricted maxima. Both calculations use two distinct choices of paths, with no disjointness between choices.

All local extensions add the new physical length in either scoring convention, as in [the adjusted-start calculation](four_start_charges.md#transport-with-unequal-starts). In particular the same estimates apply on the right, including the one-loss versions. The following are the precise bounds used.

* A rung of length h gives \(O'\ge\max(I,H+h)\). A nontrivial ordinary resource has length at least fourteen by the ordinary private bound cited above. A resource with the spare inside has length at least two.
* A gap gives \(I'\ge O+\sum\sigma\) by [rail transport](paid_rails.md), using the same surplus rules as for arms. This includes the empty gap.
* An ordinary active or disjoint interval gives \(O'\ge I,\ O'\ge H+2,\ \Psi'\ge H+4\) by [(4) and its derivation](spare_detour.md#budget-and-ordinary-approaches). An [ordinary active interval](strict_active.md) gives \(O'\ge H+3\). For an ordinary disjoint interval, equality \(O'=H+2\) forces one of the two graphs in [prescribed-input equality](input_equality.md), with the output minimizing \(F'\) serving as prescribed input in the reversed cell. Indeed \(\Psi'\ge H+4\), and the reverse two-unit comparison combines the two different entering clean maxima, one to that output and one to a maximum unrestricted output. Any strict improvement in that comparison would force \(\Phi'>H+2\). The local ordinary two-contact pieces have the requisite spread by the cited private comparisons. We record the graphs below.
* With the spare inside an active or disjoint interval, \(O'\ge I-1,\ \Psi'\ge H+3\) by [(5)](spare_detour.md#transport-across-an-interval-containing-the-spare). For an active one the same proof gives \(\Phi'\ge H+1\), so \(O'\ge H+1\).
* An **ordinary left** approach before a listed step has \(I\ge-1\), and if \(I\le0\) then \(H\ge-2\). An ordinary left approach just after a listed step has \(O\ge-1\), with \(O=-1\) possible only at the initial bare triangle. These are the local [ordinary approach dichotomy (3) and its proof](spare_detour.md#budget-and-ordinary-approaches). The use is only with physical x, the actual two arms and full incidences on ordinary interiors. In particular a first ordinary interval with two bare arms gives at least two there. No claim about bounded-length prefixes is used on the charge-adjusted right.

We will sometimes decrease a minimum after a left rung by allowing the walk to a site via the other site. This is legitimate as a numerical bound, since all later extensions of minima need only be walks, and after concatenation the physical walk to \(y_j\) costs at least \(D_j\). Maximum paths and their cleanliness are unchanged. Use this only to propagate an already sufficient lower bound, never to invoke the ordinary approach dichotomy.

## A first interval with the spare

Here is a local addition to the budget. Beginning with two bare left arms, a first disjoint interval containing the spare internally has \(O'\ge-1\).

Call the neighbors of x in this interval a,b and its new exits c,d. We have \(H=-2,\ \Psi'\ge1\). Suppose instead \(\Phi'\le-2\), naming c to minimize \(F'\) and writing \(h=f'_c,\ g=f'_d\). By the two charts, with a,b named suitably, the orders \(a,d,b,c\) and \(b,c,a,d\) occur. The corresponding paths from x have lengths at least \(2g+h-2\) and \(2h+g-2\). Each proper constituent from a left port to c costs at least \(h-1\), and similarly for d. Since \(F'_c\ge h\), we must have
\[
  F'_c=h,\qquad \max U'=2g+h-2,\qquad g\ge h .
\]
Thus every x,c path avoiding d is exact, and every traversal \(x,a,d,b,c\) is tight on each of its three constituent channels after x.

In the interval with the arms and with d deleted, take T to be the union of all simple x,c paths. The second chart provides two internally disjoint such paths, so T is 2-connected by the block-chain description of this union. Both paths have length h, and hence \(h\ge3\) by square exclusion. Their interiors cannot be linked off them in \(T-\{x,c\}\). Switching at a link would give two paths with sum strictly above \(2h\). Since x has exactly the two neighbors, T has precisely two branches off x,c, one at each neighbor. Each component outside T attaches to T at at most one site, by the same block-chain description. In the original prefix any such component attached at an interior site must also see d by 2-connectivity of X.

Select a branch without the spare, including in the test all off-T components attached to its internal sites. There is one since these two collections are disjoint. We need not exchange the two charts when choosing the branch. Write b for its first vertex and a for the opposite first vertex. A proper a,d path staying on the opposite branch until d exists by the original chart, avoiding b and c. It cannot change branches without x or c, since off-T components have only one attachment. In the b branch, consider any contact from a site v to d, either an edge or via an off-T component. If a route \(v,b,c\) in this branch exists (allow \(v=b\)), concatenate from x via a to d, use the contact backwards to v, and continue through b to c. This is a simple traversal in the indicated order. Its three channels have the lower bounds used above, whether or not the names were exchanged. It must therefore be tight. For the selected spare-free branch the contact must be an edge, since every nonedge ordinary contact has positive spread.

If b has just one neighbor toward c in T it needs such a contact, since its degree in the prefix is at least three. The edge bd would imply \(g\le2<h\), impossible. Otherwise the first block B toward c from b in this branch is nonbridge, with exit e, possibly c. All b,e paths in B have the same length by extending to x,c. Every internal bivalent v of B needs a contact to d since all its neighbors in T lie in B. The order \(v,b,e\) is available by a fan at b, so the contact is an edge by the previous paragraph. This contradicts the [rigid shared-apex argument](apex_width_one.md#rigid-parts) in B with apex d. This proves the local addition.

## Both equality graphs

For use at either end, label the inputs of an ordinary disjoint interval c,d, and its outputs a,b with a minimizing the clean maximum. Up to exchanging c,d, [the equality list](input_equality.md) has edges
\[
 \begin{array}{c|l}
 1& av,\ vx_*,\ x_*a,\ vc,\ x_*d,\ bc,\ bd\\
 2& dx_*,\ x_*k,\ kd,\ ax_*,\ kb,\ ac,\ bc .
 \end{array}
\]
Here \(x_*,v,k\) are internal names, unrelated to our marks. In each graph both inputs have degree two, at least one of them lies on no triangle **within the graph**, and there is a three-edge c,d path. Both unrestricted maxima from either input to either output are five. For reference the proper minima and the clean maxima (avoiding the other output only), in rows c,d and columns a,b, are
\[
 \begin{array}{c|c|c}
 &\text{proper minima}&\text{clean maxima}\\ \hline
 1&(2,1),(2,1)&(3,4),(3,4)\\
 2&(1,1),(2,2)&(1,1),(3,3).
 \end{array}                                                   \tag{4}
\]

## Eliminating adjacent bivalents on one side

Suppose \(x,x'\) are bivalent and adjacent. In \(X-x\) the vertex \(x'\) is a leaf. It is not a target, so pruning puts it inside a left arm. In particular there are no further spares. At the right end we always get \(O_R\ge1\) from the first step inwards, since \(H_R=0\). By (3) and ordinary transfer the first listed step on the left must give \(O_L\le-1\).

The left arms have \(H\ge-3\). If the ordinary arm were nonbare then \(H\ge-1\), impossible even at a unit rung. So the ordinary arm is bare. Let m be the minimum on the arm containing \(x'\), necessarily \(m\ge2\). A nonbare rung gives too much. At a unit rung \(m=2\) makes a square through the two arms. If \(m\ge3\), decrease the left minimum m to two via the bare arm and rung. The bound \(O_L\ge H+1\ge-2\) increases by at least two, impossible.

Thus the first step is an ordinary interval. We must have \(H=-3\) and \(O_L=-1\). It must be disjoint by strict active transport, hence one of (4). The two inputs have minima \(m,1\) and maxima \(2m-2,1\) respectively. In graph 1, the bare input alone gives \(Z'\le5\). The maxima give \(\max U'\ge 2m+3,\ \min F'\ge2m+1\). Thus \(\Phi'\ge2\). In graph 2, if c has the bare arm then \(Z'\le4,\ \min F'\ge2m+1\), also impossible. If c has the nonbare arm, \(Z'\le6,\ \min F'\ge\max(2m-1,4)\) and \(\max U'\ge2m+3\). This excludes \(m\ge3\). In all cases \(\Psi'\ge H+4=1\).

The only remaining assignment is graph 2 with m equal to two at c. The nonbare arm has maximum two and consists precisely of \(x,x',c\) by the block chain and bivalence at x. The other is xd. Now start at \(x'\) instead of x, with the same remaining core, same left pair and same two targets. Its arms are \(x'c\) and \(x',x,d\). This reverses exactly the two input costs. The bound for the bare arm at c just proved contradicts (3), since the right scores can be set afresh for this start. We have excluded adjacent bivalents on one side.

## The two ends with a nonadjacent target pair

First suppose the targets \(y_0,y_1\) are nonadjacent. More generally, we also cover the case that they are adjacent and both have degree at least three, subject to the end adjustment below. In the following argument take the first right step to be an active or disjoint interval, or a rung from a nonedge resource. For an adjacent high pair with just an edge on its pair, omit that edge when the adjacent inward interval starts there. The degrees and contact paths required in this interval are internal, so this omission does not change its estimates. The ordering chain itself is unchanged.

If the spare is inside a right first interval, \(O_R\ge0\) and \(\Psi_R\ge3\) since its initial \(H=0\). By (3) the opposite ordinary approach has \(I_L\le0\), hence \(H_L\ge-2\). This contradicts \(H_L+\Psi_R\le0\). A right first rung containing the spare gives \(O_R\ge2\), also impossible against the ordinary left approach. There is no spare hidden in a discarded edge.

Consequently the right step is ordinary and \(O_R\ge2\). We check the first left step if its resources or arms include the spare.

* With the spare internal to the first rung, the bound \(H\ge-2\) and rung length at least two suffice. If it lies inside the first interval, either a nonbare ordinary arm gives \(I\ge1\), or both arms are bare. In that case the active estimate and the local disjoint addition above both give \(O_L\ge-1\).
* With the spare inside an arm, \(H\ge-3\), so an ordinary interval or a rung of length at least two gives \(O_L\ge-1\). At a unit rung only \(H=-3\) needs attention. Then the other arm is bare and the arm with the spare has minimum at least two. Equality makes a square. A larger minimum can be decreased to two as before.

In each case \(O_L\ge-1\) with no remaining spare loss. This contradicts (3). Thus both first steps are ordinary. The total possible loss across all intervening pieces is at most one. As \(O_L\ge-1,\ O_R\ge2\), (3) forces
\[
           O_L=-1,\quad O_R=2,\quad\text{one actual spare}.      \tag{5}
\]
The first left step is the bare triangle at x. The first right step cannot be a nonedge rung of ordinary length at least fourteen, or active by strictness. It must be a disjoint equality graph (4). In the nonadjacent case the two inputs, namely the targets, have no further incident edges outside the cell. Both are bivalent and at least one is off every triangle. Indeed all its incident edges are inside, and the only possible new edge between its two neighbors would join the two output sites. In graph 1 those output sites have no common input neighbor. In graph 2 the output sites a,b have c as a common neighbor, but adding ab would close a square along \(a,x_*,k,b\).

## Adjacent targets of high degree

If the two targets are adjacent and both high, an extra component on the pair was already covered by the nonedge resource case. If there is just the edge and the preceding gap is empty, ignoring the edge at the first inward interval was justified above. That interval is distinct from the first left listed step because the chain has an interior pair and the first left step meets the left extreme. Either graph (4) gives a three-edge route between the two targets, making a square with their actual edge.

It remains to consider a nonempty private gap directly before the target rung. Every moving rail in this gap has a nonempty interior. Indeed the moving final site has at least two incidences on the rail after omitting its target-pair edge, and its only other incidences would have to be resources on the final pair. This gap pays at least two surplus units per ordinary moving rail. The right rung itself gives \(O_R\ge1\), and the left approach before the gap gives \(O_L\ge-1\) if ordinary, at least minus two with a spare loss. Thus no ordinary moving rail is possible.

There is exactly one moving rail, containing the spare. Its actual surplus is at least zero. For equality at minus one the [private-piece count](four_bivalent_equality.md#private-pieces-and-the-alternatives-before-the-chain) requires both ends leaves, contrary to the high final site. Hence the ordinary left approach immediately before the gap has \(O_L=-1\). This is just the bare triangle at x. One site of that triangle stays stationary until the target pair, so x has a target neighbor, contrary to (1). This exhausts the adjacent high case.

## Conclusion

A graph below N has at least two bivalents under the degree assumptions. If there are just two and they are on opposite sides, the ordinary three-edge theorem already contradicts the hypothesis. If both lie on one side, take one as x. The target pair is high, ruled out above, whether adjacent or not.

With three bivalents take x on the side with just one. The target pair cannot be adjacent by the adjacent-bivalents argument. But (5) requires a bivalent spare on the side of x. With four bivalents neither pair can be adjacent. Apply (5) at a bivalent x. At least one opposite target is off every triangle by the equality analysis. Reversing the sides and fixing that target as x forces it to lie on a triangle, the final contradiction.

## Scope

The positive gain concerns separate extrema of a single physical turn. It gives no interval or upper bound on the first large gap in a turn's spectrum. In [the consecutive cuts application](double_cut_coverage.md) it eliminates the count v of all-nonpositive nongood transitions, keeping the early-gap alternative. Thus for all-bivalent middles the stated construction has excess at least \(g+1+2\lceil u/2\rceil\ge k\) when the indicated early gaps are absent. This does not force the cuts to exist.

Run `python -B check_positive_cross.py` with assertions enabled and compare the [receipt](check_positive_cross.txt). The [small controls](check_positive_cross.py) test 600 ordered partitions on 64 generated physical hosts of order through nine, 51 first intervals with two bare arms (41 with an interior spare), and 512 arm assignments on the two equality graphs. The last test isolates just the exceptional assignment reversed in the proof. No enumeration is used as a replacement for the transport dependencies or as a bound on the order of a possible counterexample to the conjecture.
