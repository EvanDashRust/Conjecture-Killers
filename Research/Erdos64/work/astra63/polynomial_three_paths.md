# A polynomial distance bound from three physical paths

31 December 2026 UTC. This gives the remaining three-path input of [the diameter reduction](three_path_reduction.md). The simultaneous argument uses the density agent's dual windows, unit tripods and two occupied lanes. The new step to obtain a **fixed power saving** is to charge the spacings of the adjustable positions by the travel actually used in connected windows, after minimizing the other windows. Windows with expensive surroundings are screened by their order, without charging all that order to each spacing. We give the complete argument here.

## 1. Statement

Let N be the minimum one-defect order, infinity permitted. Take a finite simple dyadic-free graph G on \(n\le 2N\) sites, z of degree below three. If s and t are joined by three internally vertex-disjoint paths, then for some absolute \(\alpha>0\)
\[
                               d_G(s,t)\ll z+n^{1-\alpha}.       \tag{1}
\]
In particular for **either the one-defect or the unrestricted order minimum**, diameter is \(O(n^{1-\tau})\) for some absolute \(\tau>0\) by [the local sum](three_path_reduction.md#5-local-comparison). In the unrestricted case the comparison on orders is only \(n\le2N-1\). The estimates are physical and the exponents are unevaluated.

Use the following parameters, rounding upwards to integers, with a small absolute \(\epsilon>0\) to be chosen last.
\[
             R=\lceil n^\epsilon\rceil,\quad H=R^2,\quad U=R^6 .
\]
We will use a contradiction sequence with \(d=d_G(s,t)\) and
\[
                       z+n/R^{1/3}=o(d).                        \tag{2}
\]
Take \(\epsilon<1/100\). All constants before its final choice will be uniform. In particular \(d>1\), so the straight paths below do not repeat the edge st.

## 2. Orienting actual windows

Take three paths as in §1 of minimum total length, called lanes, oriented from s to t. Use [the residual potentials](fan_height_dual.md#2-the-dual-intervals). Split every other site into input and output, with an arc in that order of capacity one and cost zero. Every undirected edge supplies both directions from output to input at cost one and capacity four, with s,t unsplit. The chosen integral three-flow is minimizing since circulations can be dropped. Take shortest residual distances from a fresh source adjacent by zero-cost arcs to every node. There is no negative residual cycle by optimality. Each used physical edge raises the value by exactly one, using the two residual directions. At each occupied site the output value is at least the input value, by its reverse split arc. Give it the closed interval from input to output. At an unoccupied site use the input value as a scalar since the output value is no larger. At each unused edge the endpoint intervals are at distance at most one by the two forward inequalities.

Translate to start s at zero. Clamp the other heights to the range ending at t. Contract each unit of height that is not traversed on an actual lane edge by any of the three paths. These are nondecreasing 1-Lipschitz operations fixing the unit increases used by the lanes. The height at t is now at most \(n+1\), the bound on the summed lane lengths. On each lane each integer height is on exactly one site interval and the site stays or advances one step as height increases by one.

Cut this height range at all interior integers of one residue modulo R, including the two range endpoints as additional cuts. Choose the residue so that \(O(n/R)\) off-lane sites are within one height unit of any interior cut, by averaging. In each closed window between successive cuts use the three lane portions between their cut sites, called portals. One portal may remain stationary across many windows on its lane. Every portion has at most R edges.

Call a window's open sites the lane sites strictly inside its portions and all off-lane sites of height strictly between the two cuts. The first and last windows and those with at least \(n/4\) open sites will be special. There are at most six special windows. In every other window use the open sites with all the real edges among them and to their at most six portals. Mark every original low open site and those that may have lost incidences. The summed mark count is \(O(z+1+n/R)\). In fact an off-lane site can lose an incidence only within one unit of a cut. An interior lane site can do so only among the first and last open sites of its portion. This follows from the interval inequalities. A portal of large degree can have neighbors in many windows. The marks do not charge these edges since the portal itself is available for each separate degree test. Each nonspecial closed window has order strictly below N, using \(n\le2N\) and n large.

## 3. Ensuring a bounded divisor

In a nonspecial window consider the components W of its open off-lane sites. A contact is any actual neighboring site on one of the closed lane portions. A proper passage joins two different contacts with open interior in W. We need only screen those W with **open** contacts on at least two different lanes. Call them mixed. Retain a mixed component when it supplies at least one of the following using its actual contacts, including portals when needed.

1. Some fixed proper terminal pair has two prices differing by one or two.
2. Three different contact sites on at least two lanes are joined by a tripod with open sites in W, and at least one arm has length one.

Also retain direct edges between open sites of different lanes. They supply unit crossings. A power of large unknown two-part alone is deliberately omitted from these criteria.

Discarding the other mixed components costs at most three lost lane sites per mark in the discarded components. Here are details.

* With just two contacts an unmarked W supplies test 1. Use W with all its edges to the two contacts but no direct edge between them. Its internal sites are full. In any such network with connected nonempty open part below N, both terminal degrees are positive and every block is on its terminal chain by pruning a one-contact side. It cannot consist solely of bridges because of the internal degree condition. A nonbridge block has both chain ends bivalent by the one-defect comparison and gives a unit step by [unit variation](spare_unit.md), with the rest fixed.
* With at least three contacts take any contact x. In W with all incidences of the other contacts consider the union of proper paths between these other contacts. This core includes all their incident W neighbors by connectivity. Every component of W off this core has a unique joint on it by the [through-core rule](r2.md#the-return-core-and-a-separator-lemma). The joint is in W since no other contact sees such a component.
* If a W neighbor v of x is on the core, take a proper path through v and append the edge to x. This gives test 2 unless all these contacts are on one lane. In that case reach the open part of the path from a contact on a different lane, stopping at first hit in W. Follow the direction retaining v up to an old contact. This gives a new proper path through v and the xv edge now gives the required tripod.
* Otherwise choose a component \(D_x\) off the core containing a W neighbor of x. Its only possible exits from its own interior are its joint and x. If it is unmarked the first bullet applies to this terminal network, keeping only edges touching \(D_x\), then extending from the joint in the core to another contact. Thus in a discarded W each \(D_x\) has a mark.
* The charged components for different contacts are disjoint. A component \(D_x\) misses every neighbor in W of another contact. If two such components meet, each contains the other's joint, by following a path from the chosen neighbor into the intersection. Thus their union has no neighbor in the rest of W. It misses a neighbor of a third contact, contrary to connectivity.

Mark the affected open lane sites and omit those discarded components. Retain all components that were not mixed. In each nonspecial window graph the three lane names by the availability of a retained proper passage between their **open** parts, including direct edges. Open portions on one lane are connected when nonempty. Call a window active if this graph is connected. Every active window has an open site on each lane and provides one of the two tests above or a direct unit crossing. The additional tests can use the closed lane intervals.

## 4. Minimizing in every inactive window

We send two paths from s to t simultaneously. At a cut use two of the three portals. Use a state specifying the omitted lane. Stay straight across every active and special window. On remaining windows there are either no connections between open lane portions, or just one connected pair. In a paired window require the omission on either side to belong to this pair. This can be arranged throughout, holding the omission constant across each string without paired windows by choosing a common name in the pairs on either side. Use a name in the sole pair when there is just one, and any fixed name if there are none.

In a paired window traverse its pair component once, from the occupied entrance in this pair to the occupied exit in it. Use the third lane separately. In an unpaired inactive window traverse each occupied part individually. Whenever a lane continues straight with no open site, keep its trivial or unit passage fixed. For each other required passage take the corresponding open component with its incident edges to the at most six portals. Delete all but the two required portals for this single test. A traversal exists by open connectivity and the original end edges. The resulting choices are independent between the two components and between different windows.

A portal repeated at several consecutive cuts belongs to a lane with no open step between those cuts. Its occupied status does not change across that string and no other route visits it. The open vertices never occur as portals in other windows. Hence all choices concatenate to two internally disjoint simple paths, with only s,t repeated between them. These paths form a single simple cycle. We never use two separate copies of a stationary site.

Write \(n_i,z_i\) for the order and low count of each test just before deleting its unused portals, d_i for its terminal distance and \(E_i\) for its signed interval excess after deletion. The charges above give
\[
        \sum n_i=O(n),\quad
        \sum z_i=O(z+1+n/R),\quad
        \#\{i\}=O(1+n/R).
\]
Indeed each open component is used at most once, the total loss from screening is bounded by the mark charge, and the portal cost is bounded per test. By [the signed deletion estimate](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut) with at most four deleted portals,
\[
           \sum E_i\ge c\sum d_i-O(z+1+n/R^{1/3}),
\]
where the \(n_i^{2/3}\) terms are summed by Hölder.

Let \(w_j\) be the **actual summed advance of the two occupied straight portions** in active window j, and set \(W=\sum w_j\). Each \(w_j\) is positive and at most \(2R\). The other fixed cost F is \(O(R+1+n/R)\) since only a bounded number of special windows occur. All intervals used in the sum lie on compatible portions of one cycle. Therefore
\[
          \sum E_i<W+F,\qquad 2d\le L=W+F+\sum d_i .
\]
Here L is realized on the two tracks by taking minima in the inactive tests. By (2), for an absolute \(C_0\)
\[
                         d\le L\le C_0 W,\qquad W\le L\le n.     \tag{3}
\]
The weaker lower bound d in (3) suffices.

## 5. Short groups at the full weight scale

Index just the active windows in order. Around each except the first and last two take the stretch from the beginning of the second preceding active window through the second following one, **including all intervening windows**. Its size counts open sites plus six per window. These sizes sum to \(O(n)\) because any window is in at most five stretches. Call a center eligible if its size is at most H. The lost active weight is \(O(R+Rn/H)=o(W)\) by (2)–(3).

On such a stretch keep the entrance and exit states of the two baseline paths. Between active windows inside it we may use the straight portions on a chosen pair of lanes, holding that pair unchanged and ignoring the optimizing choices of §4. In each of the two active windows before the center one may either stay or move the omitted lane along an edge of its connected graph of names. This uses just one proper crossing with open tips from an occupied lane to a free one, continuing the unaffected occupied lane straight. After these two guards **any** state is reachable at the center: after the first at least two are reachable, and connectedness at the second reaches the third. The same holds in reverse for the two exit guards. Fix one guard arrangement per desired state at each side of the central window.

At the center use all straight choices as well as any one proper crossing from an occupied to a free lane or a proper substitution on one occupied lane. Use both directions for crossings. A contact at a portal is permitted. The center has distinct entrance and exit portals on every lane. Its neighbors between the guards use only straight choices, so repetitions of such a portal outside the center amount only to trivial waits on that name. The affected portion may leave at its entrance or arrive at its exit. If a crossing would arrive at a repeated entrance portal of the previously free lane, that portal was unoccupied, and if it leaves at a repeated exit portal of the newly free lane it will be unoccupied thereafter. Thus every indicated operation remains simple.

Let V be the menu of summed lengths of these two paths through the stretch, including all guards and straight intervening choices. All values are at most H by disjointness. As in the ordered three-lane test, the difference gcd g of V belongs to \(\{1,2,4\}\).

* For each crossing of cost a subtract the two straight totals at the relevant states from the sum of the two directional totals. The four guard costs cancel and all central straight pieces cancel. This gives \(2a>0\), proving nonconstancy and \(g\mid2a\). A direct unit crossing settles the claim.
* The first test of §3 equally gives \(g\mid1\) or \(g\mid2\) by taking the same operation twice at the two prices, in separate realizations.
* For the tripod use all its two-leaf prices. For any same-lane price b between tips of separation j we have \(g\mid b-j\). The proper crossings to the third contact have prices a,c and the same initial and final state in the same direction, so \(g\mid a-c\pm j\). Double the last difference and subtract the contributions of \(2a,2c\). Thus \(g\mid2j\) and \(g\mid2b\). Now the sum of twice the two prices containing the unit arm minus twice the third price gives four. This proves the assertion whichever lanes contain the leaves.

Choose a reference with two central lanes straight and an available crossing of price a between them, taking its tips open. The upper and lower caps using that crossing and the corresponding two prefixes or two suffixes of the linkage have lengths \(l_i,r_i\). For the total \(b_i\) of the reference,
\[
                  l_i+r_i=b_i+2a\equiv b_i\pmod {g}.             \tag{4}
\]
Both caps cost at most \(2H\). Two caps at different separated stretches close all intermediate linkage choices into one simple cycle, for either pairing. Only one cap per endpoint stretch is needed.

## 6. Placing stations by the weight W

Thin eligible centers to one index modulo seven in the **active list** and to a common g, retaining a fixed positive fraction of W. Distinct retained stretches are disjoint even on the closed lane portions, since an intervening active window advances every lane. All outer states in each stretch remain fixed. The paths on the intervening windows connect the indicated two sites at each cut. Consecutive pieces therefore work together by the same argument as §4, including the case of stationary names. In particular a vertex shared with the fixed exterior can be visited only at its assigned interface.

Partition the retained centers in order into groups by closing at the first cumulative **original straight weight** \(w_j\) at least U. Each group has total in \([U,U+2R]\). Ignore the final incomplete group. The number of complete groups is \(\Theta(W/U)\), since \(W\gg d\) and \(U=o(d)\). Use alternate complete groups, leaving an entire untouched group between uses.

In a used group choose its first retained center as the station. Use the next \(2H\) retained centers as an adjustable list, possible since every center weighs at most \(2R\) and \(U=R^6\). The sum of those menus has two realizations differing by g. Indeed subtract their separate minima and divide by g. The resulting sets are primitive with positive diameter at most H. Sort by diameter. The first H sets added together cover every residue modulo every positive integer at most H, since every addition before coverage must increase the number of occupied residues by generation. Their ordinary sum has at least \(H+1\) members. Appending a set of diameter t now adds at least t members by translating the largest old member of each residue modulo t by t. The last H diameters total at least half of the full diameter. Thus the sum contains consecutive integers. Undo the normalization and the artificial sorting. Only two choices on this actual ordered list are needed.

Replace only the indicated stretches on the earlier baseline, with (4) at each station and the lower total on each list. This adds at most
\[
                      O((W/U)H(1+2H))=o(W)
\]
to the baseline length. In particular it now costs at most \(C_1 W\) with a fixed absolute constant. Let \(s_i\) be its cost to the beginning of station i, counting both paths. Successive \(s_i\)'s have **spacing at least U**, since all the active windows of the intervening untouched group still pay their original \(w_j\). Intervening changes elsewhere in the used groups do not reduce that payment.

Thin to one residue of \(s_i+l_i\bmod g\), keeping \(\Theta(W/U)\) stations and relabeling from zero. For any two kept stations \(i<j\), all the lengths
\[
        s_j-s_i+r_i-b_i+l_j+g[0,j-i]_{\mathbb Z}                \tag{5}
\]
are lengths of simple physical cycles. Use the lower cap at i and upper cap at j, with the adjusted list after i and the lists after subsequent kept stations strictly before j. All other choices are fixed as on the new baseline. The caps do not use their own two full tracks in addition. Every length is divisible by g by (4). Put
\[
                          y_i=s_i+ig/2 .
\]
The center of (5) is within \(5H\) of \(y_j-y_i\). The placements have spacing at least U in a range of length \(O(W)\). Their density **on the U scale** is bounded below absolutely, even if \(W/n\to0\).

## 7. A constant number of halvings

Translate the y coordinates together to start at zero, and enclose them in \([0,L_0)\) with \(L_0\) a power of two comparable with W. For some absolute \(0<\beta<1/2\) their count is at least \(\beta L_0/U\). This is where (3) is essential. The following [spacing argument](polynomial_nonbare_chains.md#4-the-spacing-scale-argument-with-an-absolute-number-of-rounds) gives a contradiction for small enough \(\epsilon\).

Choose a fixed integer q with \(2^{1-q}<\beta/2\), and a dyadic reciprocal
\[
                      \frac{\beta}{4096qU}<\lambda
                               \le\frac{\beta}{2048qU}.
\]
In each remaining parent interval of length \(2D\) take children of length \(t=\lambda D\). Discard the last \(32t\) remaining points per consecutive aligned quarter of the parent, or all if fewer. Children in its first half and their translates by D cannot both retain a point. In fact the two points would have original rank gap at least \(32t\) from discards after the first, and their difference would be within t of D. Since \(t\ge U\) and \(D\ge4\), the center error \(5H+t\) is less than \(g(j-i)/2\). As \(g\mid4\), the power D then appears in (5), impossible. Thus keep only occupied children, of at most half the parent length in total.

Take q rounds. The finest children have length \(L_0(\lambda/2)^q\), exceeding U for large n by choosing
\[
                   6\epsilon(q+1)<1-\epsilon/3 ,
\]
since \(L_0\gg d\gg n/R^{1/3}\). Thus the scale and integrality conditions at every round hold. Total point loss is at most \(64q\lambda L_0<\beta L_0/(2U)\). The last children have total length at most \(2^{-q}L_0\), containing at most twice their total length divided by U by spacing. This contradicts the choice of q.

This contradiction proves (1) with \(\alpha=\epsilon/3\) for a sufficiently small absolute \(\epsilon\). The constants \(C_0,C_1,\beta,q\) used in choosing it do not depend on \(\epsilon\), by the absolute signed estimate and the fixed number of states and residue losses. This is a polynomial saving in **order**, with no claim of a numerical diameter floor meeting it or a uniform upper bound independent of n. Two separate reviews found no blocking issue with the minimum-flow dual, portal handling, order licenses, congruences and spacings. The [replay](check_polynomial_three_paths.txt) checks the guard states, portal switches, cap identities, weighted placement and finite arithmetic on synthetic data. The randomized guard examples achieved gcd one and two. The arithmetic test separately includes four. It does not formally verify the signed estimates or the asymptotic threshold.
