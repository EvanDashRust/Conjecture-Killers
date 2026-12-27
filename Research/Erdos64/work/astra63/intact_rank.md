# Rank obstruction for an exact reduction by intact ordinary pieces

This is a finite test at the [root with its actual two-edge return](rigid_connector_budget.md). It treats comparisons with arbitrary extra graph structure and no restriction on how many ordinary pieces a new cycle uses. The condition is exact preservation of the list of pieces and **total** extra price on every crossing circuit. It does not require a fixed pairing of intermediate sites.

## Specification and result

Let R be a simple 3-connected graph with distinguished edge \(e_*=st\), write \(G=R-e_*\). Assign to each real edge e a private list of \(k_e\) ordinary two-terminal pieces and \(t_e=k_e+1-z_e\) paid unit joins, \(0\le z_e\le k_e+1\). A bare edge has \(k_e=z_e=0\). The marker represents the actual path through the deleted defect, with zero pieces and \(t_*=2\). Give all the pieces different names even if some happen to be isomorphic. Assume

* the edges of R carrying no pieces, **including the marker**, form a forest;
* \(z_e=0\) on edges incident to s,t as in the end constraint, and \(t_e\ge0\) everywhere.

For each simple cycle of R its profile is the unordered set of all names on its edges, with the total extra price \(\sum t_e\). The forest assumption guarantees that the set is nonempty and determines the cycle, by taking the symmetric difference of candidate edge sets.

Each piece is simple and connected, with two different bivalent terminals and every other site of degree at least three. Fix its order and size. A trial is a loopless multigraph D of ordinary unit edges and formally named edges. Each named edge installs a fresh copy of its piece by identifying its two terminals with that edge's endpoints. The interiors are private, all physical edges distinct and the realization simple. Allow arbitrarily many new sites and ordinary edges. A name may recur. At any site of D the installed degree is the ordinary degree plus twice the number of named incidences. Require all installed degrees to be at least three except possibly one bivalent. Assume the graph of ordinary edges alone is square-free.

A trial is exact if every simple circuit of D containing a named edge has exactly an original profile, counting its ordinary edges for the extra price and its occurrences with multiplicity. A formal digon counts. This suffices to preserve all crossing lengths since prices inside each piece can be chosen independently.

Take any cyclic block K in D having a named edge and still meeting the installed degree condition when only this block is kept. Such a block exists in a proposed earlier one-defect comparison avoiding dyadics, if there are any appropriate trials at all: take an end block off the possible defect, with the whole component used if 2-connected. An end bridge with a free end would give ordinary degree one or an installed bivalent at the free end, and a sole named bridge gives two bivalents. A block using just ordinary edges would itself be an earlier one-defect comparison or contain a dyadic. In the purely formal version we require the indicated block. Equivalently, it suffices to require a nonempty connected trial with at least one name and with **each cyclic end block** containing a name, allowing a sole cyclic block.

**Obstruction.** If R is cubic and \(\sum_e z_e\le1\), an exact trial with such a K cannot have smaller order, or equal order and fewer edges, than the original realization with the genuine marker return. This includes every cubic unsaturated root with no identifications, arbitrarily many serial pieces per slot, and a bare forest as above. It also allows one identification on a nonterminal slot. The proof gives a general necessary inequality at higher degrees. The conclusion concerns intact pieces, so it does not exclude cuts inside a piece or lifts that use different prices from other pieces.

## No cycle of just ordinary edges inside K

First note the following consequence of [the equal-path argument](physical_turn_limit.md#a-bound-on-a-bare-block). In a simple square-free 2-connected block B in which every x,y path has the same length, there are at least **six** bivalent sites. To recall the decomposition, in a 2-connected constant-length network two internally disjoint end paths cannot have their interiors connected off the ends. A shortest such connection of positive length a would give two crossed end paths with sum greater by \(2a\). Thus the network splits in parallel at the ends. A network with a cutvertex splits in series, since all edges are on end paths. Every subnetwork inherits constant lengths. Combine successive series nodes and successive parallel nodes.

At any parallel node all alternatives have common length at least three by simplicity and absence of squares. A branch with no further parallel node therefore contributes at least two private interior bivalents. Any branch with a further parallel node contributes at least four: take a deepest such node and its two path alternatives. If the root parallel split has at least three alternatives, six follows. With two alternatives the same holds if either has a parallel descendant. Otherwise both are paths and both root ends are also bivalent.

Suppose a cyclic block B of the ordinary edges of K exists. A bridge of B here means a chord outside B or a component off B together with its joining edges. Each has at least two distinct contacts with B by 2-connectivity of K. Every path between different contacts inside that bridge with interior off B uses a named edge, since an ordinary ear would enlarge B. Fix such a path. Closing with any path in B keeps its set of names unchanged. The total price is determined, so **all simple paths in B between the two contacts have the same length**.

A given x cannot have two different partners y,u for this fixed-length property. Choose a cycle through x,y in B, where y must be the antipode of x. If u is on it this proves the assertion. Otherwise take a two-fan from u to the cycle meeting it at different sites. Each end other than x must be y by comparing the two arcs to x. Thus both ends are x,y. The link to x and the other link followed by an arc from y to x must have the same length. But the two links together have the length of that arc by the x,y property, impossible. In particular every bridge of B has exactly two contacts, and any two different contact pairs are disjoint.

Fix one such pair x,y, with common length d. Every vertex of B is on an x,y path. For any other contact pair u,v, the distance between u and v in B is at most d: the two walks via x and y using x,y paths through the respective sites have total length \(2d\). In the parallel decomposition at x,y, the sites u,v must belong to **different** branches. Indeed if in one branch, link x,y disjointly to u,v in some matching inside B, using Menger. Both links lie in that branch since they avoid the opposite terminal. Join them through another branch to obtain a path longer than d. Similarly a third branch is impossible when u,v belong to different branches.

Every x,y path in the branch of u must pass through u. Otherwise approach such a path from u inside that branch off x,y up to first hit. The two connections from u to x,y so obtained have lengths summing to more than d. Taking instead the two parts of an x,y path through u gives sum d. In both cases either connection can be continued at its end to v along a fixed x,y path in the other branch. Constancy of u,v lengths gives a contradiction. The same holds at v.

Fix x,y paths in these two branches and write \(a,b\) for the positions of u,v from x. Using the two ways via x and y gives \(a+b=d\). Take one exterior path for each contact pair. Their bridges are distinct. Join them into a circuit either by the x,u and y,v subarcs, or by the x,v and y,u subarcs. In both cases they use precisely the same set of names, though possibly in different directions. Therefore
\[
                             a+d-b=b+d-a.
\]
Thus \(a=b=d/2\). Every different pair from x,y would occupy these same two midpoints. There are at most four contact sites altogether. Every bivalent of B needs such a contact unless it is the one possible bivalent of the installed K. This contradicts the lower bound six. Consequently the ordinary part of K is a forest.

The equality of prices here uses the unordered label set. A requirement allowing a different extra length after reversing just one outside portion would need a different argument.

## Accounting on all even sets

Any two edges in K are on a common simple circuit by 2-connectivity. Thus every name in K occurs only once. Let k be the number of names used and b the number of ordinary edges of K. Let U be the union of all cycles of R used by the profiles of K. It is connected: each such cycle contains a name, and any two names occur together on a circuit. Every named slot in U has its entire list present in K. Write
\[
  m=|E(U)|,\quad \mu=\mathbf1_{\{e_*\in U\}},\quad
  z=\sum_{e\in U-\{e_*\}} z_e,\quad
  \Delta=3|V(U)|-2m .
\]
When R has higher degrees, \(\Delta\) is the number of omitted incidences on \(V(U)\) minus the excess of their R degrees above three. It can be negative.

Let \(r_K,r_U\) be the cycle ranks, and let \(\sigma\) be the sum of installed degree excess above three on the sites of K. The degrees give
\[
      3r_K\ge b-k+2+\sigma,\qquad
      3r_U=m+3-\Delta .                                         \tag{1}
\]
Indeed \(3|V(K)|\le2b+4k+1-\sigma\). There is a linear injection of the binary cycle space of K into that of U. Decompose an even set into edge-disjoint circuits and take symmetric difference of the corresponding cycles in U. Membership of each named slot is determined by any one of its names, and no present name can occur twice. The remainder is unique since the original edges carrying no names form a forest. This proves linearity and independence of decomposition. The kernel is trivial since the ordinary edges of K also form a forest.

In a uniform even set Z of K, each ordinary edge has probability \(1/2\). Every edge of U also has probability \(1/2\) in its image \(\pi Z\), as a nonzero binary linear functional. For each Z,
\[
                |Z\cap E_{\rm ord}|\ \ge\ \sum_{e\in\pi Z}t_e .
\]
Indeed summing the ordinary lengths of its constituent circuits counts all new ordinary edges once, while unrepresented original edges may cancel on taking symmetric difference. Taking expectations gives
\[
              b\ge k+m+\mu-z .
\]
Combining with (1) gives the following tests, with no cubic assumption required:
\[
   \boxed{\ \Delta+\sigma+3(r_U-r_K)\le1+z-\mu\ }.                \tag{2}
\]
Also if **all of R** is used, the order cannot drop and an edge decrease is impossible. Indeed \(b\ge\sum_{e\in R}t_e\), and
\[
                |V(K)|=k+b+1-r_K
                  \ \ge\ k+\sum_{e\in R}t_e+1-r_R.
\]
The right side is the number of formal sites of the original assembly, obtained by replacing every named piece by a formal edge. To both orders add the same sum of piece orders minus two per piece. All piece edges and at least as many extra edges occur in the installed K. Any portion of the trial outside K is irrelevant to this lower bound.

## The last equality with one free join

Now R is cubic. A nonempty proper U has \(\Delta\ge2\). A missing vertex gives at least three omitted incidences by 3-edge-connectivity, and in a spanning subgraph each dropped edge gives two. With no identification (2) already forces \(U=R\). With one identification the only residual possibility for a smaller trial is
\[
   U=R-e_*=G,\qquad z=1,\quad\mu=0,\quad\Delta=2,\quad
   \sigma=0,\quad r_K=r_U,\quad b=k+m-1 .
\]
The comparison of even-set costs must be equality at every Z, since it is pointwise and its mean is equality. The injection is a bijection.

An edge of either graph defines a nonzero binary linear test on its cycle space, recording membership. View all these tests on the cycle space of U via the bijection. For each nonzero test f, the number of ordinary edges of K defining f equals
\[
                        \sum_{e\in U:\ \chi_e=f}t_e,             \tag{3}
\]
where \(\chi_e\) is the test of e. Indeed equality of even-set costs equates the two sums of tests as ordinary integer functions. Multiply by \((-1)^f\) and average uniformly. A test contributes zero unless it equals f, when it contributes \(-1/2\), by elementary binary independence. The named edges of K have the tests of their original slots by construction.

Let \(f_s\) be the common test of the two edges at s in U. No other edge has this test, because \(U-s=R-s\) is 2-connected and each of its edges lies on a cycle avoiding s. The analogous test at t is different since the marker is absent and the graph is simple. In K let \(C_s\) be the edges having test \(f_s\). If l names appear on the two original slots at s, \(C_s\) contains exactly l named edges and \(l+2\) ordinary edges by (3) and the full payment at both terminal slots.

Deleting \(C_s\) from K leaves just one component containing edges. To see this, for each remaining K edge choose an original edge having the same test. It lies outside the two s slots. Any two chosen originals lie on a common circuit in \(U-s\) (use a circuit through the one edge in case of equality). The inverse even set in K is itself one circuit. A proper nonempty even subset of that inverse would map to a proper nonempty even subset of the original circuit, since **every** original edge has its test represented by at least one K edge, by (3) and the names. Such a subset of a simple circuit cannot exist. This proves that any two remaining K edges are on a common circuit avoiding \(C_s\).

All the edges of \(C_s\) occur together whenever any is used. Each site outside that one remaining nontrivial component has degree two in K since its incident edges occur together in a single circuit. Hence the edges of \(C_s\) form one path with its ends in the remaining component. Indeed take one such path, allowing a single edge. A return to the same end would violate 2-connectivity. Closing the path in the remaining component gives a circuit containing no other edges of \(C_s\), so it must have used the entire class.

Along this path the \(l+2\) ordinary edges in the presence of just l named edges require two consecutive ordinary edges. Their internal joint is bivalent in the installed K. The independent terminal class \(C_t\) supplies another such bivalent, different since each joint has only the two edges of its own class. This is impossible. The order and size obstruction follows.

## Even a full-support tie preserves the rigid skeleton

The order-equality case with \(U=R\) is rigid for arbitrary degrees and z. A trial of equal order and no more edges must consist of K alone, with \(r_K=r_R\) and \(b=\sum t_e\). The cycle-space map is bijective, and (3) holds by equality of costs. All original edge tests are distinct: for each edge e the graph \(R-e\) is 2-connected, so every other edge lies on a cycle avoiding e.

For each e, group together the edges of K carrying its test. The class contains precisely the named list of e and \(t_e\) ordinary edges. It is a path. Indeed deleting the class leaves just one component containing edges by applying the preceding inverse-cycle argument to \(R-e\). Then the same co-occurrence argument gives one path with its interior of formal degree two. Different classes cannot share an interior site, because the two edges there would have the same test. Compress the paths, obtaining a graph T on the edge names of R with precisely its circuits. Both directions hold by the inverse-cycle argument. A loop or parallel pair would give a circuit of at most two edges, so T is simple.

Here is a direct identification of the vertices. The stars at vertices of R are minimal nonempty cuts whose removal leaves an edge set in which each pair lies on a common cycle, by 3-connectivity. The same edge sets are minimal cuts in T: a cut is exactly a set meeting every simple cycle evenly, as seen by assigning to each site the parity along a path from a fixed root. A minimal cut separates two connected parts. If both parts contained an edge, this would violate the surviving common-cycle property. Hence one part is a singleton and the cut is a vertex star in T. Distinct R stars give distinct T vertices, and the orders agree by equality of ranks after compression. This identifies T with R and restores every incidence.

The marker class is the same two unit steps with one bivalent. On every real edge one can only reorder or reflect the old constituents and relocate its paid joins. No consecutive ordinary pair is possible within these strings, since that would be a second bivalent. These changes preserve the full [robust-count vector](batch_retargeting.md) by [the physical cap decomposition](four_site_potential.md). Thus a further strict robust-vector improvement is impossible as well. In the cubic case with at most one free join, the degree-square sum is also fixed. The one identification, if present, turns either a cubic anchor into a quartic or two bivalent piece ends into a single quartic site, with no other degree change from a permutation.

## Relevance to a cyclic unsaturated quotient

The cubic result includes a simple torso of arbitrary cyclic structure with every real slot nonbare and paid at every join. It also includes a single nonpositive zero-charge link producing a nontrivial first quotient, including the case in which it creates a doubled edge. It requires neither a bound on the size of the constituent pieces nor pricing via the shortest paths. Large numbers of zero joins and higher degrees enter (2) with their actual signs. An inequality alone does not give a valid trial. In particular no conclusion is claimed about changing a proper subset of one piece, reusing an old price from a differently named piece, or replacing a crossing only when its price is dyadic.

For example take the cube on \(0,\ldots,7\), adjacent when one bit differs. Use marker \(01\), make every real slot a single named piece with both joins paid except at \(67\), which has one identification. Contracting \(67\) produces no parallel pair since its ends have no common neighbor. The second quotient has seven sites, ten edges and only one high site, strictly below both saturation thresholds. This is an example of the input incidence and charge pattern, not a claim of physical dyadic avoidance with full degrees. [The simultaneous price construction](profile_prices.md) supplies a separate test in the absence of the internal degree requirement.

## Verification

Run `python -B check_intact_rank.py` and compare the [receipt](check_intact_rank.txt). The [checks](check_intact_rank.py) enumerate small cyclic ordinary parts in candidate blocks, constant-path pairs and their bridge combinations, and the rank and terminal-class tests in the tetrahedral, complete bipartite cubic and cube caps. They also check the example above. They do not constitute a lower search or a proof of the general rank identity.
