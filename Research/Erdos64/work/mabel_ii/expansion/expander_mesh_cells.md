# Producing one affordable longitudinal price on almost all of a strip

2 January 2027 UTC. Use the ambient metric, D, and the notation for an isolated trim in [positive-price detours](expander_mesh_detours.md). The complementary case is handled in small **actual** blocks. The order of each such block is kept strictly below the numerical comparison threshold via a separate finite measure. No contraction of the two rails is used.

## 1. Required ordinary input

Use some \(0\le\Delta\le1\) with the following extremal property, on sequences at the stated inputs. In any actual simple dyadic-free 2-connected host K of order \(n_K<N\), with \(z_K\) sites of degree below three and the same strict comparison, write
\[
     T_K=z_K+n_K^c \quad\text{or}\quad
     T_K=z_K+\exp(C\ln^{3/4}(3n_K)),
\]
using the **same** branch and constants as for X. At ordinary specified ends let m be a target between their minimum and maximum simple path prices. Whenever \(T_K=o(m)\), there is a price between
\[
                             (1-\Delta-o(1))m,\qquad m .          \tag{1}
\]
In [the extremal application](expander_mesh.md) this follows just by definition of the worst limiting ordinary deficit.

We prove the following input to [the strict parity estimate](expander_mesh_parity.md). For each of finitely many separated closed isolated trims, let W be its combined rail length in g units and F the length in its parameter of flats. For any \(\eta>0\) one can realize a longitudinal passage, free to choose its entering and leaving rail, of normalized price
\[
                            [(1-\Delta)W-F-\eta,\ W+\eta].       \tag{2}
\]
The passages are simultaneously simple, mutually disjoint, and meet P only in their own trims. All selected exterior links miss their open parts. The hypotheses on terminal stars, a connected exterior for a proper price cut, and the preliminary isolation and collapse are as in the detour note. We also use the inputs of [the four-pair comparison](expander_mesh_local.md).

## 2. Small cells at a typical position

Use the common D and limits of [§2 there](expander_mesh_detours.md#2-a-common-external-set). Assign each P vertex a mass \(1/n\) at its P position divided by g. For every component C of \(X-D\) with any contact on P, add mass \(|C|/n\) at **one** arbitrarily chosen such P contact. These measures have mass at most one on a common compact interval. Pass to a weak limit. Exclude parameters where either rail position in the P coordinates is an atom. Among strict parameters this excludes at most countably many by injectivity.

Consider a strict non-rich parameter u with both derivatives positive, a density point of the strict non-rich set, avoiding these atoms. Choose successively smaller **fixed** closed parameter intervals \(I_j\ni u\), with endpoints from the sample, containing u internally. Write \(w_j=|I_j|\). They can be taken with u in the middle half, and \(w_j\downarrow0\). Both coordinate lengths are \(\Omega_u(w_j)\) by differentiability. The rich parameters of each \(I_j\) have measure \(o_j(w_j)\), using density at u. The notation \(o_j\) refers to the limit in j. For each fixed j all physical sizes below are considered first as the index of X increases.

Fix one such cell I. Use the two actual net rungs at its ends and truncate each rail to the two physical tips on it. Thus their combined number of edges m is \(wg+o(g)\), \(w=|I|\). Retain in \(D_I\) the two rail portions and all net rungs of this trim with parameters in I, including the boundary rungs. Sites off the rails cost \(o(g)\) in number. In particular no interior of an exterior connector is required.

Take also a simple route \(W_I\) of price \(o(g)\) between the paired first and last ends up to \(o(g)\) errors along their own rails. Its ends lie on the truncated rails, and it meets P only there. This follows from the short route of [metric collapse](metric_jump_core.md#4-a-short-crossing-on-an-isolated-pair), or [the proper version](shared_jump_proper.md#4-a-paired-trim-admits-no-short-third-exit) using [the two-color conventions](metric_jump_cut.md#3-coverage-collapse-and-interior-switches). Indeed the new bounding parameters are strict, so the subtrim still satisfies isolation with interior approximants. First work on a slightly smaller fixed subtrim and let its distances from the chosen corners go to zero slowly. This ensures the visits are within the physical rail endpoints. The route stays in the allowed open region in a proper test. No bound on the number of its switches times an activation scale is imposed.

Take a small positive rational h, to be chosen separately for each cell. Keep in their entirety the components C of \(X-D\) satisfying **all** the following.

1. They touch the truncated rails.
2. All their labels lie in \(D_I\).
3. \(M_C<hg\).

Use these components with all their incidences, \(D_I\) with every X edge among its sites, and the actual route \(W_I\). Denote the resulting graph by Y. The edges of \(W_I\) are included whether or not their components were kept. Its extra sites will be charged individually. The P contacts of Y lie only on the two truncated rails.

For all sufficiently large j this graph has order \(<n/2\) eventually, hence \(<N\). Every vertex of the two truncated rails and all kept components were charged to P positions inside one of the two truncated coordinate intervals. In fact each selected component's chosen representative must be on those rails by condition 2. The additional sites cost \(o(g)=o(n)\). Upper-bound the two limiting coordinate intervals, including their rounding errors, by slightly enlarged closed neighborhoods of the two u positions with total limit mass below \(1/3\), possible by the atom exclusions. Weak convergence gives the assertion. This order proof does not rely on prior disjointness of the resulting K graphs.

## 3. Counting actual low sites

Trim margins of total normalized length at most \(\epsilon_j w_j\) near the four rail ends, with fixed \(\epsilon_j\downarrow0\), only for this counting argument. Away from these margins an incidence into D outside \(D_I\) is impossible eventually. So is an incidence to C having a label outside \(D_I\) and \(M_C<hg\), when h is chosen sufficiently small for this j.

Indeed otherwise let h decrease to zero and pass to a diagonal subsequence. In the second case join the starting site to the other label through C. The two labels differ and the cost is bounded by \(M_C\), giving a route of price \(o(g)\). In the direct case use the edge itself. A landing in H gives an exit. Continue a landing inside any net rung or exterior link along it to a P tip or exterior label, at total cost \(o(g)\). These routes have open part off P by construction. For a net rung outside the retained subinterval both tips are outside the corresponding open rail portions, by the strict boundary cuts and the common net order. Other closed trims and the exterior candidates likewise land outside. Any arrival on the same rail outside the truncation thus yields a positive limiting displacement, and an arrival on the opposite rail outside it violates the partner condition at the starting interior site. A limiting contact elsewhere or an exterior exit is excluded by isolation. If using a prescribed closing edge, that edge cannot itself leave the interior. This proves the two assertions uniformly away from the margins.

Fix one sufficiently small h for each j. The remaining sites on the two rails which can lose any star are incident to components with \(M_C\ge hg\). By the compact limits used to define richness, their upper asymptotic count divided by g is at most **twice** the measure of the rich set in \(I_j\). For detail, on either coordinate the limiting positions lie in a compact set restricted to the corresponding closed coordinate interval. This set is contained in the image of the rich part of \(I_j\) under its 1-Lipschitz coordinate map. Cover the compact set by finitely many open intervals of total length arbitrarily close to its measure. For late indices all the sites in question lie in that cover, and their positions on the same rail are \(1/g\) separated. This proves the count, with no dependence on the number of missing incidences.

The open components kept whole retain all their stars. Count the original z sites and every added site on a net rung or \(W_I\) as potentially low as well. Writing \(z_Y\) for the degree-below-three count in Y gives
\[
               \lim_{j\to\infty}\limsup_X z_{Y_j}/(w_j g)=0 .    \tag{3}
\]
The two rails and their corner rungs form a simple cycle by the net construction. Take the nonbridge block \(K=K_I\) containing it in Y. The whole \(W_I\) belongs to K by its two distinct rail ends, splitting at further visits. Every newly low site of K charges an attached part of Y through that single joint. These parts have disjoint off-joint interiors and each has a Y-low site away from its joint, by strict comparison at order \(<N\) after adjoining the joint and pruning a possible leaf. Thus \(z_K\le z_Y\) and (3) holds there too.

## 4. Obtaining the local price

Fix \(0<\xi<1/100\). For all sufficiently large j, eventually on this sequence there is a first-to-last path of K in some choice of the four local terminal pairs, of normalized price in
\[
                   [(1-\Delta-\xi)w_j,\ (1+\xi)w_j].            \tag{4}
\]
Suppose infinitely many j have arbitrarily late failures. Use that diagonal, taking the X index late enough for (3), the order inequality, vanishing coordinate and corner errors relative to \(w_j\), and \(T=o(w_jg)\). Then \(m\sim w_jg\), \(|W_I|=o(m)\), and \(T_K=o(m)\) by (3) and \(n_K\le n\). Both rail lengths are \(\Omega_u(m)\).

If some first-to-last maximum is at least m, that pair also has a path of price below m, by a straight rail and, when needed, a corner rung. Apply (1) in the actual K. Otherwise all four maxima are at most m. All the displacement and inversion tests of [the local comparison](expander_mesh_local.md) apply. A path otherwise off these rails in K is internally off P and retains the proper or prescribed-edge restrictions of the original problem. Thus the high path's two substitutions give exactly those tests. The local comparison gives a price \(m-o(m)\). In either case we contradict the chosen failures.

## 5. Selecting a finite family

The parameter interval outside flats consists of strict points up to countably many endpoints. Use differentiability almost everywhere of each Lipschitz coordinate and the Lebesgue density theorem for the measurable sets above. Up to a null set outside the flats we have arbitrarily small closed cells, containing the point internally and having both ends in the net sample, of the following types.

* At a rich point with both slopes positive use [the protected cell](expander_mesh_detours.md#4-protecting-a-rectangle) and its two path options, one straight, one of price at least \((1-10\xi)|I|\) and at most \(2|I|\) up to vanishing error.
* At a non-rich point with both slopes positive use (4).
* At a strict density point with one zero slope take arbitrarily small sample-bounded intervals around it with the two distances from the point comparable. The faster straight rail already has price at least \((1-\xi)|I|\) up to vanishing error, by differentiability.

Use the Vitali covering theorem on this bounded real interval. For any \(\rho>0\), keeping only cells of length at most \(\rho\), one can take finitely many pairwise disjoint closed cells strictly inside the trim missing at most \(F+\rho\) in parameter. The countable disjoint selection covers almost every point of the eligible set, and its total length is finite, so a finite initial part suffices. A cell may itself straddle some flat portions. No demand is placed on a flat of positive length away from the selected cells. Make these selections on the finite list of trims with common \(\rho,\xi\). Every statement about a chosen fixed cell holds eventually along the same X sequence. In the detour case this uses the common limit of the records, not separately chosen subsequences.

Between any two consecutive cells, and between a trim edge and the first or last cell, one can connect the chosen rails by going straight or by one actual net switch strictly between. Such a rung exists since each cell endpoint is approached by further sample points from both sides. These connections use no backward motion and their total price is bounded by the total uncovered parameter length up to vanishing rounding and net errors. If there is no cell use one whole rail.

## 6. All these choices fit together

The P supports lie in disjoint closed cells; the connectors meet them only at the indicated sites from outside. In particular a K path can visit an unused corner of its own cell. The following checks concern open support away from P.

1. The D parts assigned to distinct cells are disjoint, including their in-cell net rungs, by their strict endpoint orders and the private nets. They meet no exterior candidate in use. No two cells in §3 retain the same component of \(X-D\), since each retained component has all labels inside its own \(D_I\). A positive-price detour also uses no such component of another cell: its own genuine initial label belongs to the detour's rail portion. A possible net-rung extension at the other tip lies on an in-cell net rung by [the shelter margins](expander_mesh_detours.md#4-protecting-a-rectangle).
2. No added short route \(W_I\) meets any D portion assigned to another cell or an intervening switch. A meeting with a net interior would connect a P visit of \(W_I\) to the **same rail** at the net rung's tip by a walk otherwise off P of cost \(o(g)\), despite positive limiting separation on this trim. Use a simple subpath after loop erasure. Across trims, or against an exterior link, use isolation as in the common net argument. Two added short routes in separated cells likewise cannot meet. If nearest P hits lie on opposite rails within a trim, compare their joined path by inversion with a strict net point between the cells. The same first-hit argument prevents an added route from entering a component retained at another cell: the last D site before entering it would have to belong to that other cell.
3. The remaining possible meetings of two positive-price detours or a detour and a short route are excluded by [the two half-price charges](expander_mesh_detours.md#6-privacy-of-different-detours). All off-D pieces in a proper problem lie in the open U. This includes components retained by a K since they meet a rail internally in U by an edge and avoid H.

These are physical support comparisons, including when a local K is solved by (1) and nothing is known about which of its available vertices the chosen path uses.

## 7. Selecting the total price

First use the straight choice in each positive-price detour cell. The total cost on this trim is at most \(W+\xi W+o(1)\) by the upper bounds for the other cells and the connecting cost. In each detour cell we can raise the straight choice to the larger of its two alternatives. This does not change its connecting rails, since both use the faster one for entry and exit. With all increases made the cost is at least
\[
                (1-\Delta-10\xi)(W-F-\rho)-o(1)
\]
when the coefficient is nonnegative; a zero lower bound suffices otherwise. Every single increase is at most \(2\rho+o(1)\). Make increases until the lower endpoint of (2) is reached, if needed. Choosing \(\xi,\rho\) sufficiently small for the given W and \(\eta\) proves (2) on one simple physical passage with the required privacy. The endpoints may be rounded by \(o(g)\) as usual at a closed trim. This step uses no additive menu assertion beyond the existence of the individual paths.

[Finite controls](expander_mesh_checks.py) check the accounting and local block extraction. [Receipt](expander_mesh_checks.txt).
