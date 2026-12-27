# A cheaper route through a large rigid skeleton is necessary

The [individual skeleton theorem](general_pole_bound.md) forces large skeleton order. The next implication puts a linear bound on the **physical through cost per traversed skeleton edge** after exempting at most one child. It works without any upper bound on skeleton orders, degrees or ranks. The conclusions here use a uniform existence argument and have no evaluated threshold.

Use the [physical pole model](general_pole_geometry.md), including its comparison licenses. Let \(X=1+L\) denote a charged terminal menu, \(m=\max X\) and \(f=|X|-1\). For clarity take a fixed \(0<\gamma\le1\) with \(m-2\min X\ge\gamma m\) on every body. This is available by the cited [multiplicative detour theorem](ordinary_margin.md) and additive test as in that model.

A maximizing route in a node has \(\ell\) slots and children of charged maxima \(m_1,\ldots,m_k\) **on those slots**. Fix z equal to the total number of identifications in those slots. Write
\[
       u=1+\ell-z,\qquad
       H=\sum_{i\ne i_*}m_i ,
\]
where \(i_*\) is a largest child, and \(H=0\) if there is no child. Thus \(m=u+\sum_i m_i\). The exceptional child is one body, even if its slot contains many more.

**Claim.** There is a constant \(\tau=\tau(\gamma)>0\) with the following property. For each fixed \(A\ge4\), a sufficiently large actual one-defect minimum in the genuine bivalent case must contain a rigid node at which **every maximizing route** satisfies
\[
                              u>A+\tau H .                         \tag{1}
\]
The no-defect case is bounded separately by the embedded estimate. Equivalently the proof gives a uniform interval result for any family of full poles in which at each node one can choose a maximizing route satisfying
\[
                              u\le A+\tau H .                      \tag{2}
\]
It is the interval result that will be used on a single terminal chain. In particular (2) at each member of a family does not require one common maximizing route in different graphs.

## Bounded advances without bounded skeletons

We verify that the local layer arguments of [the price proof](general_pole_price.md) need no skeleton order bound. The three-edge criterion, through-total formula, one-spare comparisons, nonplain step and plain rung tests are unchanged. A bounded advance \(\Delta\le T\) implies that the other slots compatible with the chosen one have bounded **prices**, since each appears on a through route. Each such physical price is at most T. Similarly all prices along the two serial flanks have bounded total. We do not need to estimate their numbers of interior vertices.

For a nonbare incompatible h, the through formula is the same. The two shores need not have bounded order. In a nonsingleton 2-connected shore every site lies on some simple e-to-g passage by a two-fan. That passage has length at most T. Thus an approach from the third contact to the first hit of the reference track can be taken of length at most T, by going towards an end and stopping. Singleton shores need no approach. This proves the bounded shift of the h menu.

### A short connection when all incompatible slots are bare

At a rigid node let the reference pair project to two tracks in the simple atom R with e,g omitted. Here e denotes the marker and g the continuing slot. Trivial tracks are allowed. We claim there is a connection of cost at most \(T(2T+1)\) in the physical remainder, internally disjoint from the tracks and the flanks of g. For a dipole with a unit opposite the assertion needs no argument.

The skeleton remainder is connected. A direct connecting edge works by the price bound, so take a connected component W off the two tracks that meets both tracks by edges. Write P,Q for the two sets of distinct contacts on the respective tracks. Every passage between different P contacts with interior in W has at most T skeleton edges. Indeed it can replace part of the first track without visiting the second and can be lifted with at least unit cost per edge. The maximum through advance is T or less. The same holds on the Q side.

In the graph of W with its P contacts and only their incident edges to W, take X to be the union of vertices of all such P passages, or P itself if a singleton. Define Y similarly at Q. This is the [two contact hull construction](cut_clock.md#prices-for-closing-at-one-layer). A component outside X has at most one neighbor in X in the first graph. Two different neighbors link disjointly within X to different P contacts by Menger, since after any one deletion a surviving start still reaches a surviving contact along a defining passage. Traversing the outside component would contradict the definition of X. This applies also for starts already on P.

Hence a component of \(W-(X\cup Y)\) can have at most one neighbor in each hull. There are no other exterior neighbors, including in R, since all ends of e,g are on the tracks. This contradicts 3-connectivity. Accordingly X,Y intersect or an edge goes between them, since W is connected and both contact sets are attached to it. Every hull site is at distance at most T from the corresponding contacts by an internal path. Join via the intersection or edge and trim to a simple contact-to-contact path. This gives at most \(2T+1\) skeleton edges. All used slots are compatible or bare. Lifting and taking first hits proves the claim.

These two cases give all required bounded cap and approach costs. Thus the full clock argument remains available, even if the skeletal region has many sites not on the chosen route.

## Charging an arbitrarily long route

Take initially \(\tau\le\min(1/8,\gamma/16)\), and fix choices at every node satisfying (2). We prove \(f\ge\beta m\) for some \(\beta>0\) depending on A. Take \(\beta=1/(8A)\). Every charged set has \(f\ge2\), since a two-element set of difference gcd one has diameter one, impossible for the charged minimum and margin. Use induction. For a sum of chosen child sets with largest maximum \(m_*\) we have
\[
                  f(\text{sum})\ge\beta m_*+(3\beta/2)H .
\]
Indeed in each binary sum comparison [of Lev and Smeliansky](series_density.md#series-addition), the larger-diameter term Y and the other term Z give the lower bound
\[
        \min\{\operatorname{diam}Y+f(Z),\,f(Y)+2f(Z)-1\}.
\]
The first term pays at least \(3\beta m(Y)/2\) on discarding Y, and the second pays at least \(3f(Z)/2\ge3\beta m(Z)/2\) on discarding Z. Follow the retained part down to a single child. Its charge is at most \(m_*\), which gives the displayed bound. The argument uses also the elementary sum bound on groups of children. If \(H\ge4A\) then \(u\le H/2\) and this suffices. For \(H<4A\) with a selected child we have \(m-m_*\le6A\) and f gains at least one over that child, by a step or by addition. At a leaf \(m\le A\). This proves the induction.

Now use \(F_\alpha=f-\alpha m\). Suppose \(F_\beta\) is bounded below on all bodies in the family and their nonempty sums. Increase to \(\alpha=\min(3\beta/2,1/2)\). The [binary sum argument](general_pole_price.md#approaching-half-density) can take
\[
                         c=\min(\gamma/4,\alpha/6).
\]
Indeed \(2\beta-\alpha\ge\alpha/3\). At sufficiently large size the constant error in the second term is absorbed. For bounded smaller-diameter terms the full diameter increment works as there, by the base cardinality bound. This gives either a lower bound \(c\sum m_i-C\) on \(F_\alpha\) of the sum or a lower bound of
\[
                      F_\alpha(X_j)+c\sum_{i\ne j}m_i-C
\]
for one j. In the latter case let \(W=\sum_{i\ne j}m_i\), which is at least H even if j was not a largest child. For the direct case put \(W=\sum_i m_i\). Passing to the parent costs at most \(\alpha u\). We have
\[
        cW-\alpha u\ge (c/2)W-\alpha A,\qquad
                       W+u\le (1+\tau)W+A .
\]
These follow from \(\alpha\tau\le c/2\). Thus the parent comparison has a strictly positive coefficient for the actual advance \(W+u\) in the retained case, or for m in the direct case, with a new fixed additive constant. A negative u causes no loss. This proves the required descent inequality, including at \(\alpha=1/2\).

### Transferring the surplus and height proofs

Use [the price proof](general_pole_price.md) from the negative descent onwards, with the following explicit checks.

1. For \(\alpha<1/2\), bounded advances with an incompatible nonbare h obey the same extra diameter gain when \(F_\alpha\) is sufficiently negative. All other nonplain negative exceptions have the bounded caps proved above, with a step of one or two, hence are sparse by the positive-density clock. Plain steps pay \(1-2\alpha\). This iterates the lower bound up to the step producing (2) of the price proof at half density.
2. Every slot can be reached on an atom route. Thus an incompatible h under the maximum M has all prices at most M, and its sum of child maxima is at most \(2M\) by the true slot formula. The reflection test and the resulting \(o(M)\) nonplain count are unchanged. The present descent only needs the prescribed maximizing route **at each node**. This accounts for choices at nodes off the selected route which occur in the menu of h.
3. The two-parity mesh uses a descent through the selected routes only. It uses no bound on their number of slots once the advance inequality is established. The run test, lower bound, equality chain and diverging surplus then hold as in [the exact step](general_pole_price.md#exact-surplus). Finally the physical clock and the strict record maxima give the same \(o(M)\) height. In particular no estimate with an error proportional to the number of slots has been carried through a long chain.

We obtain \(f\ge M/2-o(M)\) and sublinear height for the chosen maximizing trees. All constants so far may depend on the fixed A. The parameter \(\tau\) will be decreased once more using **only** \(\gamma\) and absolute constants.

## A uniform proportional choice of the allowed cost

For the [unequal size sum](atom_clock.md#many-terms-of-unequal-sizes), the loss at each end can now be taken to be
\[
                          C_*W+O_{A,\tau}(1),\quad C_*=5000       \tag{3}
\]
when every charged maximum is at most W. Indeed above a fixed cutoff the half-density estimate gives at least \(m/6\) prices. Use the proof there at the density parameter \(1/6\), with dyadic classes starting at a fixed power at least 128 and above that cutoff, taking 384 members to seed an interval in a sufficiently populous class. This costs at most \(6\cdot384 W\) at each end, including all the discarded larger classes. When no such class qualifies, the remaining bounded terms cost just a fixed loss by the bounded sum lemma. This separates the leading coefficient from the lower-order cost of A.

Choose \(0<\epsilon<\gamma/(100C_*)\) and decrease \(\tau\) if necessary so that
\[
           2\tau(2+\log_2(2/\epsilon))\le\gamma/10 .
\]
These choices may be fixed before A. In a maximizing tree with root charge M retain the nodes of charge greater than \(\epsilon M\). As in [the signed fringe calculation](general_pole_bound.md#from-short-hierarchy-paths-to-a-whole-interval), \(m-1\) is superadditive down the tree, so the retained nodes number \(o(M)\) by the height bound.

At any retained node v the sum \(H_v\) charges just the children other than a largest. Distribute \(M-1\) tokens down the tree, giving a child its maximum minus one, stopping any unneeded tokens at the current node. Stop also on entering the fringe. Each charged move to a nonlargest child takes a token into a subtree with at most half the preceding token count. While still retained it has at least \(\epsilon M/2\) tokens for large M. Allowing a last move to the fringe and using \(m_i\le2(m_i-1)\) gives
\[
                \sum_{v\ {\rm retained}}H_v
                     \le 2M(2+\log_2(2/\epsilon)).
\]
Consequently the total fixed translation at the retained nodes satisfies
\[
             q=\sum_{v\ {\rm retained}}u_v\le o(M)+\gamma M/10 .
\]
As before this is just an upper bound. For the first unretained children the independent sums \(q+\sum X_i\) include a full interval by (3), because \(\sum m_i=M-q\), each maximum is at most \(\epsilon M\), and the excess above twice the lower endpoint is at least
\[
                 \gamma(M-q)-q-3C_*\epsilon M-O_{A,\tau}(1).
\]
This is at least \(\gamma M/2\) eventually. All prices are realized on the original selected upper route. This proves the uniform interval assertion under (2).

## At the actual minimum

If all nodes satisfy (2) with their chosen routes, apply the interval assertion to the individual large nonbridge blocks in \(H-q\), here q denoting the bivalent vertex. Each has a charged interval of positive linear excess when its maximum is large. For the remaining blocks, all with bounded charged maxima, use the bounded integer sum lemma with the one-unit margin. With k blocks around the root the exact cycle price set is \(1+\sum X_i-z\), where z counts identified interfaces. Its extra shift costs at most one. Thus the sum of charged maxima at the root is bounded in terms of the fixed parameters, or a whole interval containing a dyadic results.

For clarity, a bound on the maximum forces a bound on physical order here without assuming bounded skeleton size. For any 2-connected full body whose maximum terminal length is b, every cycle has length at most \(2b\) by two disjoint links from the terminals to that cycle and its longer arc. Its diameter is at most \(2b\) by a common cycle. Any simple path P has length at most \(4b^2\). Take a shortest connection between its ends and partition it at successive P hits. Their distances along P are each at most \(2b\), by closing with the corresponding subpath or using one common edge. Sum these distances. Use [the depth-first order test](large_congruent.md#degrees-and-the-short-diameter-test) with at most two exceptional vertices and that path bound. For each ordinary child subtree, seeing two stack sites from one vertex gives price two. Otherwise identifying all contacts with one new site is a simple one-defect test, or with just one incident edge use the subtree alone. The new graph cannot exceed the original body order, since a stack site was outside. Thus a power passage is available. No two disjoint child subtrees can give the same power between the same stack pair. This bounds the branching by induction at bounded depth. The root series has bounded number of blocks by its charge sum.

This proves the claim. Its quantifiers can also be read with explicit comparison assumptions replacing the global minimum. The argument uses the local pole, shoulder, power and detour tests in the cited proofs and the last depth-first comparisons. It excludes growing size at fixed A in that model. There is no claim of a computed threshold uniform over all A.

## What failure of (2) provides

At a node of (1) take any maximizing route. It has \(\ell>A-1\). Remove the entire slot containing a largest child if present. The two remaining stretches together have uncharged physical maximum at most \(\ell+H<\ell+(1+\ell)/\tau\), since the remaining identifications only help this estimate. If there are no children use the route itself. Thus there is a contiguous stretch of at least \((\ell-1)/2\) skeleton edges whose total maximum physical price is at most a fixed multiple of its length. The multiple is independent of A. At a parallel node the inequality (1) cannot hold, since \(1+\ell-z\le2\). All choices along the original maximizing route use the individual slot maxima.

A stronger interpretation keeps both stretches. In the case with a child **also keep all the other children in its slot** as two flanks. The sum of the resulting two track lengths, including actual interfaces, is \(\Delta=u+H\), between \(A\) and \((1+1/\tau)(1+\ell)\). No different pairing and through routes at these same slots can raise this sum since the chosen child could be reinserted. This is a maximum total through cost for the two marked edges. In particular the two tracks together visit a number of distinct actual skeleton sites bounded below by a positive constant times their total length. The physical order of branches not used on those tracks has not been bounded. Ruling out this concentration on a longest route or a maximizing pair of tracks would close the large-order implication of this reduction. A finite threshold and treatment of the remaining orders would still be required.

At a [lowest such violation](lowest_route.md), all circuits in the opened skeleton also obey the interior cost inequality. The [prefix test](majority_ears.md) applies on the maximizing tracks. For [finite arithmetic and switch checks](check_maximizing_routes.py) use Python 3.10 or later with assertions enabled. The [receipt](check_maximizing_routes.txt) covers bounded prefix counts, retained formal-edge positions within the reversing portions, signed coefficients and subtree weights. These are checks of individual steps only.
