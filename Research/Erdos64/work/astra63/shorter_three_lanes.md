# Explicit power saving for three disjoint paths at physical order

31 December 2026 UTC. The [three-path argument](polynomial_three_paths.md) obtains a power saving with an unevaluated exponent. Here the actual signed count of choices in a guarded stretch controls its full central weight. A [positive ordered grid](signed_ordered_grid.md) then bounds the required physical travel. This proof needs only §§2–4 and the basic guards of §5 of the three-path argument, independently of that argument's own final power saving.

## 1. Results

Let G be a simple finite dyadic-free graph of order \(n\le2N\) with z sites of degree below three, where N is the one-defect order minimum, infinity allowed. Whenever s,t admit three internally vertex-disjoint paths in G,
\[
                 d_G(s,t)\ll z+n^{4/5}\log^{1/5}(2+n).          \tag{1}
\]
The constants are absolute, without numerical evaluation. If the same s,t remain connected in a component of order w after deleting any h vertices, use [the excursion estimate](excursion_cover.md#1-statement) to add only \(O(h^{1/3}w^{2/3})\) to the right side, up to an absolute factor. The triple itself need not survive. This extension includes arbitrarily high degree at the deleted sites.

Take n large and \(d_G(s,t)>1\). Let \(L=\log(2+n)\), \(R=\lceil(n/L)^{3/5}\rceil\) and \(H=\lceil(n/L)^{4/5}\rceil\).

## 2. The chosen windows and the baseline

Use [three physical paths §§2–4](polynomial_three_paths.md#2-orienting-actual-windows) with this R. We use their minimum-total lanes, subdivided into windows of height at most R by the compressed residual potential. A lane advances by at most R edges there. A cut portal on a lane may persist through consecutive windows. The summed open orders plus six per window are \(O(n)\). In all but the bounded number of special windows the comparisons are below N. The open sites have their full physical stars when the at most six portals are included, apart from the indicated marks whose summed cost is \(O(z+1+n/R)\). These include the losses when a mixed component with no unit or two-step change and no unit-arm tripod has been screened out.

An active window in this retained graph has a nonempty open part of each lane, with the three names connected by crossings at open sites. The choice of two occupied lanes is as in that proof, keeping straight portions across special and active windows and a minimum on each chosen inactive open component. Write P for the baseline total, \(w_i\le2R\) for the baseline weight of active window i and \(W=\sum w_i\). The signed comparison after at most four portal deletions used in that §4 gives
\[
                  2d_G(s,t)\le P\ll W+z+R+1+n/R^{1/3}.         \tag{2}
\]
Indeed the inactive chosen passages are independent on a single cycle and the sum of their signed excesses is less than the fixed cost. The summed \(n_i^{2/3}\) errors are \(O(1+n/R^{1/3})\) by Hölder. This argument for (2) uses no small-exponent condition on R.

In the list of active windows take the stretches consisting of one center with the preceding and following three active windows, including all intervening windows of any type. Retain centers whose whole stretch has charge at most H in open order plus six per window. The total charge over these candidate stretches is \(O(n)\) by multiplicity at most seven. Lost central weight, including the first and last three indices, is \(O(R+nR/H)\). Choose one index modulo nine in the active list maximizing the remaining retained weight. Different chosen stretches now have at least one complete active window between, hence strict separation on every lane.

## 3. Menu and exterior

Use the baseline entrance and exit states of each chosen stretch. In active windows 1,2 and 6,7 use the two guards before and after as in [three paths §5](polynomial_three_paths.md#5-short-groups-at-the-full-weight-scale). Guards switch using **open** contacts only. Windows 3 and 5 are straight. Keep the inactive portions inside the stretch straight at the chosen states. The state of the omitted lane at either face of central window 4 can now be prescribed arbitrarily. Fix entrance arrangements depending just on the entering central state and exit arrangements depending just on its departing state.

In the center allow one lane straight, keeping it reserved, and **any** simple path from the prescribed entering to the prescribed departing portal among the other two lanes, avoiding the reserved lane. Use the retained window including its closed lane portions. The unused portals of those two lanes may be visited. Indeed at its omitted end such a portal is unoccupied until a neighboring guard, and an intervening active window has a nonempty open lane section before the guard. Thus that repeated portal cannot be used anywhere else. At a prescribed end a visit is just the required terminal. This gives genuine disjoint through paths. Let V be the resulting menu of summed through lengths with **the original baseline option also included**. In particular \(V\subset[0,H]\). Across different stretches all choices concatenate with the exterior unchanged, even when the passage pairing changes.

The difference gcd g divides four by the central comparison of the cited §5. In particular for any cross price p the sum of the two directional switches minus the corresponding two straight choices is \(2p\), with the guard charges canceling. Thus V is nonconstant. There is a reference total \(b'\in V\) admitting a cross connector of price p between two occupied lanes, with open interior missing both tracks, by traversing those lanes straight there. The two caps l,r using that connector satisfy
\[
                       l+r=b'+2p\equiv \min V\bmod g .
\]
Their lengths are at most \(2H\). At two stretches the facing caps and any intermediate through choices form one simple physical cycle. In particular (1) of [the ordered grid](signed_ordered_grid.md#1-statement) applies with the minima and maximum individual bound \(2H\).

## 4. The entire rail charge in a central window

For one chosen stretch and its central window i take \(\Gamma=|V-V|\). With \(z_i\) the marks on open sites of the central window and \(\lambda_i\) the three original lane lengths there summed, we claim
\[
                        \lambda_i\ll \Gamma+1+z_i.                    \tag{3}
\]
Use the retained graph on the closed window. Call the three original portions X,Y,Z. Take a longest path Q between the ends of X avoiding **all** of Y,Z. It has price at least the length of X. Its actual price count minus one for these fixed ends in this deletion is at most \(|V|-1\le\Gamma\), by holding Y straight and using fixed flanks as in §3. The same is true for any subgraph of this deletion.

A component off Q,Y,Z is exterior here if it sees Y or Z. On Q mark every site seeing Y,Z directly or seeing such an exterior component. If there are q such sites, delete Y,Z and these exterior components. Keep Q itself and all remaining vertices with their mutual edges. Its number of low sites is at most \(z_i+2+q\), since the only lost edges at remaining sites outside Q would have led directly to Y or Z and their components would then have been deleted. The two endpoints of Q are the only remaining portals. The order is below N, and Q is still longest. By [the linear terminal count](linear_terminal_unbounded.md#1-statement),
\[
                           |E(Q)|\ll \Gamma+z_i+1+q.                 \tag{4}
\]

Assign each of the q sites to one such direct edge or exterior component. With m different assignments in use, \(q\le 4m+O(\Gamma)\) by the [tree charge](tree_normalization.md#an-ordinary-terminal-count) as applied in that linear terminal proof. Indeed each exterior component supports a tree with its assigned feet pendant, open part in that component. Every proper path from it back to Q lies in the graph with Y,Z deleted, where Q was longest. The direct assignments cost only one each. Choose one assigned site per used resource, and a path to Y or Z via that resource. By symmetry there are \(k\ge m/2\) rungs to one lane, say Y, with distinct Q tips, possibly repeated Y tips, interiors pairwise disjoint and missing Q,Y,Z.

We give the elementary estimate \(k\ll \Gamma+1\) for these rungs. Only one moving path through Q,Y is needed, holding Z straight. There is no restriction on the positive rung prices. In particular we do not need a power on these particular rungs.

### The rank calculation

Order rungs by Q and rank them by Y, breaking ties in **decreasing** Q order. Use the [ordered-block selection](dense_weighted_rails.md#3-signed-variation-across-ordered-groups) with all weights one. Here are details to specify the estimates including ties. Let d be the largest absolute displacement between the rankings on a current list. A tie in Y has size at most \(d+1\), since its two extremities are in reversed Q order. If d is positive, reverse both lists as needed so that a pivot of Q rank a has Y rank \(a+d\). There are at least d later Q ranks with earlier Y ranks. Select d of them, taking them together with the pivot as a block. Their Q and Y ranks are within \(2d\) of a. Recurse on Q ranks below \(a-10d-10\) and above \(a+10d+10\). These calls are strictly separated from the block on both actual axes by the displacement and tie bounds. At cost \(O(d+1)\) rows we have retained \(d+1\) rows. If d is zero, use all rows as separate singleton blocks. Thus the blocks in original order are strictly separated in both coordinates and their sizes sum to \(\Omega(k)\).

In a block of size \(d+1\) with \(d\ge2\), read it in the orientation making the pivot f first on Q and last on Y, allowing Y ties. Use coordinates x on Q, y on Y. For any partner e, one Q-to-Q path U crosses on f and returns on e along Y in reverse, using the zero segment in case of equality. A Q-to-Y path V crosses on e. With fixed block ends their length difference is
\[
                         |U_e|-|V_e|=\mathrm{constant}-2x_e .
\]
Indeed the e price cancels and the Y terms are \(y_f-y_e\) and the remaining suffix from \(y_e\). Thus the set of local differences has **cardinality** at least d. Repeated Y tips do not change the identity.

These local bounds add. Take alternate blocks, keeping the intervening skipped block as a guard between successive tested blocks. One rung at each skipped block lets the moving path stay on its rail or switch to the rail required by the next block, keeping all these guard costs fixed for the chosen types of tests. At the two extremes use the freely prescribed entrance and exit states from §3. A reversed local reading just reverses that local path when assembling in global order. Taking whole choices once with U and once with V shows that a translate of the sum of those local difference sets is contained in \(V_{\rm stretch}-V_{\rm stretch}\). The ordinary cardinality inequality for integer sums gives \(\sum_{d\ge2}(d-1)\ll\Gamma\), using both alternate sublists.

Finally the **number** of blocks is \(O(\Gamma+1)\). Take one rung from each, ordered strictly on both rails. In each successive disjoint triple the Q detours out and back through Y on pairs 12,23,13 have gains over straight Q satisfying
\[
                             G_{12}+G_{23}-G_{13}=2p_2>0
\]
for the middle rung price \(p_2\). At least one detour changes price by at least one. These choices are independent across triples, giving at least their number plus one ordinary prices. This finishes the rung estimate, hence (4) bounds X by \(O(\Gamma+1+z_i)\). Repeat for the other lanes to prove (3).

## 5. Summation and tuning

Put \(S=\sum\Gamma\) over the chosen stretches. The central weights satisfy \(w_i\le\lambda_i\). By our choice of residue class and (3),
\[
              W\ll S+z+R+n/R+nR/H.
\]
Replacing every selected stretch by its minimum leaves a cumulative price at most P by the baseline inclusion. Thus (2) verifies the hypothesis of [the ordered grid](signed_ordered_grid.md#1-statement) with error \(E=z+R+1+n/R^{1/3}+nR/H\). Its conclusion bounds S by \(O(E+H\log(2+H))\). Returning to (2) now gives
\[
               d_G(s,t)\ll z+R+1+n/R^{1/3}+nR/H+H\log(2+H).
\]
The specified R and H give (1).

More generally if each inactive use of order v and z' prior low sites has \(E_i\ge c\,d_i-O(1+z'+v^{1-\alpha}\log^a(2+v))\) for absolute \(0<\alpha\le1,\ a\ge0\), the same proof replaces \(n/R^{1/3}\) by \(n\log^a(2+n)/R^\alpha\). With \(R\) of order \(n^{1/(1+2\alpha)}\) and H of order \(n^{(1+\alpha)/(1+2\alpha)}\), this gives
\[
                    d_G(s,t)\ll z+
          n^{(1+\alpha)/(1+2\alpha)}\log^{\max(a,1)}(2+n).
\]
In particular an exponent \(3/5\) on the signed error gives \(7/9\) here, and a square-root error would give \(3/4\), up to the indicated logarithms. Formula (1) above does not require these further inputs.

**Using the [four-sevenths bound](four_sevenths_deletion.md#1-statement)** at at most four label deletions gives the more specific
\[
                       d_G(s,t)\ll z+n^{10/13}L^{10}.
\]
Indeed set \(R=\lceil n^{7/13} L^{19}\rceil,\ H=\lceil n^{10/13} L^9\rceil\). Now \(n L^{18}/R^{3/7}\), \(nR/H\) and \(H\log(2+H)\) all have this bound. This last statement uses the additional written input. The first bound, with log exponent \(1/5\), does not.

[Finite tests](check_signed_ordered_grid.py) and [receipt](check_signed_ordered_grid.txt) cover the rank selection and the positive-grid calculation with full modular reserves on synthetic lists, separately from the physical and asymptotic proofs.
