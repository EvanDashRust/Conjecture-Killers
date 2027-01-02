# One true interval per source path, with a common list of forbidden sites

2 January 2027 UTC. In [the terminal occurrence](ap_terminal.md), work on the hypotheses of [the arbitrary path charge](radial_ap_path.md), [the terminal path cover](radial_ap_cut.md#2-a-fixed-list-of-terminal-routes) and [the bounded-step denial](radial_turn_gcd.md). We need every possible short replacement, including a path that may run along other selected rails. A path spanning two different prescribed end pairs is never assigned a signed test on that basis alone.

## 1. A covering with separate guards

Use the rails and notation of [the family bound](ap_mass_returns.md#1-every-sparse-cut). Suppose the fixed power saving for protecting bounded sets there is \(\eta>0\). Choose any fixed \(0<\delta<1\) and \(0<\theta<\min(\eta,\delta)/10\). Write
\[
             L_0=\lfloor D^{1-\theta}\rfloor,\qquad
                 L_1=\lfloor D^{1-\delta}\rfloor .
\]
Take a prescribed constant number t of signed differences, for example ten. For each original rail one can take at most twenty true terminal paths in \(T-e\), with specified physical lifts and colors. They cover all its rail edges. On each lift divide the internal sites into consecutive disjoint intervals of order at most \(L_0\), at most \(O(D^\theta)\) per lift. Use the same physical lifts throughout.

There is a set Z of at most
\[
                qD^{1-\min(\eta,\delta)+o(1)}                 \tag{1}
\]
T sites. In each lift declare at most \(D^{o(1)}\) intervals unavailable. On every remaining interval I with ends a,b, take all the following prices S.

* Keep I itself. Allow any unchanged initial and final portions of I with a **single** simple replacing path of at most \(L_1\) physical edges between them. The ends of this replacement are T sites of the corresponding original rail in I outside Z. Its interior must miss the two unchanged portions and the fixed terminal flanks outside I.
* Use a simple path in \(T-Z-e\), with true physical choices on its links, for the replacement. All the unchanged portions retain their original physical choices. Require that this really is a simple replacement including on lifting and with the same outer terminal incidence.

Then
\[
                              t(S-S)\cap [1,g]=\varnothing.      \tag{2}
\]
The choices for I may meet one another and can use any other rails consistent with these conditions. A different interval may have a different price test. We do not use extra incidences inside a deleted link expansion.

Here and below intervals are on lifts. The **active** sites in an interval are sites of the original source rail, and one may use the test at any two ordered active sites for which the unchanged exterior and the full lift stay simple. Z is a deletion for replacements only. A fixed portion can still run through Z.

## 2. Paying for the uniformity

For each rail use the fixed cover in the cited proof. Protect its ends and the marker ends. The added support has cost \(O(D^{1-\eta})\) at minima. The whole rail was bare, and by projection its retained pieces stay unchanged. Use the ten torso cycles, taking both possible sides on approaching a cycle off the marker. This gives the twenty paths. Put both marker ends, every T site of the extra support including the incidences on the rail, and the two rail ends into Z. It suffices to protect from the start, for every rail separately, before considering any comparisons. Away from this Z, a T site of a fixed terminal path can only belong to that path's own original rail and must be visited along both of its rail edges. An active site and an unchanged active edge have the original physical realization.

Process every interval on every chosen terminal path in a fixed order. Test (2) with the current Z. If it fails, select at most \(2t\) options realizing a forbidden signed sum, declare this interval unavailable and add every logical site of the selected replacing paths to Z. In particular an old bare portion used as part of a replacing path is also charged. Each such step costs at most \(2t(L_1+1)\). This process does not put all the unchanged portions in Z. The final tests at the remaining intervals hold by monotonicity.

On a single terminal lift all failures so selected are independent. Earlier replacing paths miss every later old interval, and later replacing paths miss the earlier old intervals as well. They avoid earlier replacements by Z, including their ends. At logical links the physical opening interiors are private. Thus we may choose one option per failed interval on this same terminal path, including the old option, preserving its last incidence. At most \(k F(t,2D)=n^{o(1)}\) failures are possible, with F from [signed accumulation](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route). Otherwise take just that number of failures. The starting cost is through \(D/8+o(D)\), including the new support and with the fixed slack of the terminal test. Replacing portions adds at most \(kF(t,2D)L_1=o(D)\) while the diameters of the individual options are certainly through \(2D\). Signed accumulation contradicts the gap guard. We never combine choices made on different terminal lifts. This proves (1) and (2).
All but at most
\[
                      qD^{1-\theta+o(1)}                       \tag{3}
\]
of the original rail sites can now be assigned to an available interval in a lift of their original rail. Exclude Z and its two rail neighbors per site, lift and interval ends with their rail neighbors, and every site in any unavailable interval of a lift for its own source. End losses cost \(O(qD^{\theta+o(1)})\), and the lost intervals cost \(qD^{o(1)}L_0\). These exclusions give (3), since outside Z an internal visit necessarily follows both rail edges. Also on one specified interval the surviving active sites on the source rail form consecutive runs. Across the **whole family** of lift intervals, before the unavailable intervals are omitted, the total run count after splitting at Z is
\[
               O\big(qD^{\theta+o(1)}+|Z|\big).
\]
Indeed every original site is on just one rail, and at most twenty lifts of that rail can visit it. A run can be broken by an interval end or by entering or leaving the extra support only at the paid sites. For using this count do not split the runs further at arbitrary choices of which lift is assigned to each position. Use the entire surviving run at any one lift where needed.

## 3. A simultaneous bound for connections between different pieces

Fix \(0<\nu<1\) and take
\[
  \delta=\min(\eta,\nu,1/2)/8,\qquad \theta=\delta/100,\qquad
         \gamma=\theta/4,\quad
         r=\lfloor D^{\delta/10}\rfloor,\quad L=\lfloor D^{1-2\delta}\rfloor.
\]
Divide the original bare rails into any \(b_0\le q D^{\gamma+o(1)}\) disjoint consecutive pieces partitioning their vertices. Apply §§1–2 to the **pieces** as separate source paths. The proof uses the upper bound on their number only, so the total order is still m and the bounds (1),(3) are now multiplied by \(D^{\gamma+o(1)}\). In particular a set Z of size at most \(qD^{1-\delta+\gamma+o(1)}\) suffices. At least all but \(qD^{1-\theta+\gamma+o(1)}\) original sites have some available interval. Use the same Z even if additional forbidden sites are specified later.

Consider either of the following systems of actual paths in \(T-Z-e\). All arms and legs have open parts off A, with all their logical links lifted at the stated physical prices. At every use in a physical support require genuine privacy at open link expansions. Use one fixed realization per logical link in the system. In particular ordinary **bare** paths qualify. Use one start per original position at most, and take all endpoints on the surviving pieces.

1. Disjoint arms of length through \(g/2\) ending on a piece different from their starting piece, allowing repeated final tips. They can meet only in such tips. The same count works allowing a tip to be another start when all open parts are disjoint off A, using the coloring below.
2. Tripods with first leg through \(g/2\) from the start to the center off A. The other two legs end at different sites on pieces **other than the starting piece**. They may be on the same such piece. Their combined price is at most \(D^{1-\nu}\). The centers are different and the initial spokes are disjoint. Strict interiors of these spokes avoid every other leg. Other overlaps between tripods are allowed. The two other legs of a single tripod are disjoint after leaving its center.

In either system the number of starts is
\[
                            O_g(qD^{1-\theta/2}).               \tag{4}
\]
This is an aggregate power saving even if the number q of source rails is a large power of D. No degree bound is used.

First discard the unassigned sites at the stated cost. Assign every other start to one available interval in one of its at most twenty true paths. Color the pieces independently red or blue with equal probabilities. Retain red starts going to blue ends. For each red piece keep just one interval of a single lift, sampled uniformly among all its available intervals. There are \(O(D^\theta)\) of these. Keep only the starts assigned to that specific interval. In expectation we retain at least \(cD^{-\theta}\) times the number before selection, since the color cost is at most eight. Fix a realization achieving this. The graph for the comparisons still retains the entire selected interval on its physical lift as the reference, including all unselected positions.

Use as active bins **all** consecutive surviving runs on each selected interval, cut further to at most r sites apiece. Their number b is at most
\[
               O(m/r+|Z|+b_0 D^\theta)=qD^{1-\delta/10+o(1)}
\]
as an upper estimate. Indeed these are disjoint portions of the red source pieces and the omitted supports break them only at Z. Each physical blue piece misses every active interval outside Z. The total number of blue runs after splitting at Z is \(O(b_0+|Z|)\). The full red intervals may intersect each other away from the bins, but all such intersections are outside the graph used for the central connections.

Use [the multi-source lemma](radial_ap_many.md). Take the graph of active bins, selected records and the surviving blue subpaths. Ordinary off-A sites in the records cannot lie on a selected reference interval, since they avoid Z and every T site on that reference outside its own original piece was put into Z. Open sites in nonbare slots are also safe when used on genuine logical paths. All exterior support links have their T ends in Z. Thus at any red interval the entire test graph meets its lift only in the active bins there. The true interval and the outer terminal flanks are always available in its own comparison. This last assertion does not require that the other intervals be used in that comparison.
In case 1 split the blue runs into paths of order at most r. By [the disjoint contact count](radial_ap_many.md#2-disjoint-contacts-to-outside-donors) the retained count is \(O(b+m/r+|Z|+b_0)\). In case 2 use [the overlap count](radial_ap_many.md#3-two-disjoint-exits-per-center-with-arbitrary-overlaps-between-centers), extending to ends of blue runs split to order through \(L/4\). The two original other legs have combined length below \(L/2\). Thus there are \(O(m/L+|Z|+b_0)\) passive sites. With H retained tripods the volume bound is \(O_g(m+H D^{1-\nu})\) by individual path lengths. The lemma gives
\[
                   H\ll_g b+|Z|+b_0+
                            (m+H D^{1-\nu})\ln(2n)/L .
\]
The last coefficient of H tends to zero. In both cases the central portions of all needed witnesses cost
\[
                  O_g(Lr^5\ln^{12}(2n))=o(L_1).
\]
Here we use the **support** version of the finite lemma. Use [the central-path verification](radial_ap_many.md#5-when-only-the-replacement-not-the-fixed-flanks-has-a-small-cap). The two common flanks on the chosen reference are not part of the replacing path, and the compact turns, bin movements and donor paths together have this displayed bound. At a middle tripod or a five-path test it is enough to use the three individual pair substitutions. In the compact test use first and last real hits on the chosen interval. These hits are T sites in the active bins, the intervening replacement lies off Z, and every option extends by the common exterior. Thus (2) applies. In particular the use of the finite lemma needs only this subset of its price comparison, even if the formal bound \(2|I|+C_g Lr^5\ln^{12}(2n)\) there exceeds \(L_1\). For this proof use just one fixed realization per logical link throughout the system, so every through path between logical tips is a genuine lift.

Multiplying back by \(O(D^\theta)\) and including (3) times the number factor \(D^{\gamma+o(1)}\) gives (4). The two relevant savings are \(\delta/10-\theta\) and \(\theta-\gamma\), both strictly above \(\theta/2\). The proof concerns one physical end pair at a time. It never requires common path prices between different reference intervals.

## 4. The same two-exit test without a length bound

Use the maximum family of [the return packing](ap_mass_returns.md#3-select-the-packing-and-its-geometric-price-together), with the [path-count profile](expander_ap_returns.md#3-a-power-below-the-square-root). Take \(\nu=\lambda/2\) in §3 and use its constants. Include in B the original omitted sites, the set Z from §3 and any further \(qD^{1-\epsilon}\) sites of T, \(\epsilon>0\) fixed. One can add at most \(qD^{1/8+o(1)}\) more sites so that (4) holds for arbitrary **topological** tripods in \(T-B\) with initial bare edge and distinct centers. Here tips are on the surviving pieces, open sites are off the original A, and both other tips must be on pieces different from the starting piece. In particular the initial edges over the list have disjoint ends.

Indeed apply [the componentwise cleanup](puncture_rigid.md#5-all-components-at-once) in \(T-(A\cup B)\), with the [small suppression allowance](expander_gate_slabs.md#1-the-cut-alternative) through a fixed number of losses, at \(r_*=\lceil D^{1-\lambda}\rceil+1\). The stated count follows by the ratio of packing numbers, since every paying path is in the original T. Put all the deleted sites into B. Every feasible rank-one or rank-two demand inside a remaining component, including after one site loss, now has a solution through \(O(r_*\ln(2n))\) links.

For a proposed tripod keep its center c and the two original terminal incidences. If both terminal incidences have inner ends different from c, delete c and take a linkage of rank two from its neighbors in that component to the two inner ends. The ends are different and an old linkage exists. If both paths lie in one component before deleting c, apply the allowed suppression directly there. If using separate components of the deletion, one can also use the two rank-one tests. Possible trivial paths are allowed. Restore the center and terminal incidences. With either direct terminal incidence from c, use just the rank-one bound for the other path, or take both edges directly. All these choices have combined price through \(D^{1-\nu}\) for large D at the actual minimum prices since \(R=n^{o(1)}\). They preserve the two distinct terminal hits and each chosen first spoke. Applied separately at each center, this suffices for §3. A price bound for an arbitrary prescribed pair of disjoint paths was not needed.

Take one such system representing as many **different centers** as possible, with at most one per starting site. Its center list and start list together hit every such tripod in its first edge, by maximality. Their union has order \(O_g(qD^{1-\theta/2})\). Add it to B. No further cleanup is needed for this topological exclusion, since deleting more sites cannot create a new tripod with open parts off the original A. In particular high multiplicity at a center can be handled by putting the actual center into B **once**. Any cost of using this larger B as exterior labels must still be paid.

In the same way the length-one and length-two off-rail connections to other pieces can be killed by the ends and interiors of a maximal vertex-disjoint family, at the same cost by §3. In all these applications require physical unit links along a short connection or initial leg. On taking Y to include the [marked-return transversal](expander_ap_gallai.md#2-long-consecutive-bare-pieces), every rail-to-rail path avoiding Y consists of such links. The erasures leave B of size at most \(qD^{1-\epsilon'}\) for some fixed \(\epsilon'>0\). Thus [the one-third lower bound](ap_mass_returns.md#1-every-sparse-cut) and [the packing](ap_mass_returns.md#3-select-the-packing-and-its-geometric-price-together) both still apply with all these erasures.

[The checks](ap_panels_check.py) and [receipt](ap_panels_check.txt) test retention by sampling exactly one interval, the exponent losses and the center-preserving rank reductions.
