# Bounded spans on a longest physical rim force large cycles elsewhere

**Theorem.** Use a finite simple dyadic-free graph G of order at most the [one-defect minimum](terminal_comparison.md) N. Use h actual labels H including every site of degree below three. In \(G-H\) take f vertex-disjoint simple paths, called rails. Require each to realize a maximum length between its own ends in its component. Write \(r_i\) for those lengths, \(R=\sum r_i\), and J for an upper bound, at least two, on the number of powers of two between one and the longest physical simple path length in G.

Assume that every proper path in \(G-H\) with ends at distinct rail sites and open interior off all rails, using no rail edge, has both ends on one rail at distance at most B along it. This includes single-edge chords. Take \(B\ge2\). There is no circumference assumption. In particular the consecutive contact spans of different resources may overlap or interleave along a rail of unbounded length.

There are absolute \(C,c,\eta>0\) as follows. For any power of two \(K\ge (C B)^{10}\) set
\[
        g=\lfloor cK/\log_2(2K)\rfloor
\]
and let Y be the largest cardinality of a family of vertex-disjoint cycles of length at least g missing **all** rail vertices and H. Then there are real intervals of alternative lengths between the original rail tips, private across rails, with signed costs \(s_i\) (twice lower endpoint minus upper endpoint) satisfying
\[
                      \boxed{\sum_i(s_i+\eta r_i)_+
                              \le C B^3 Y + K B^C(f+hJ).}           \tag{1}
\]
Singletons can be omitted. There is no requirement of exact returns or a change in every off-rail component.

For one longest cycle, include at least one of its vertices in H and use its remaining arcs as the rails. More generally take a packing of vertex-disjoint cycles of length at least b, maximizing total length m over all cardinalities, and let H meet every cycle of the packing. The same conclusion holds under the stated proper-path condition on all surviving arcs together. Indeed any connection between two arcs contains a proper path between different arcs, impossible. Thus each arc is maximizing by substitution, and the choices can be made independently on the original cycles. There are at most h arcs and at most \(2h\) old cycle edges outside them. Since every resulting cycle interval starts at least at three and misses the dyadics, it has positive signed cost. Therefore
\[
                              m\le C' B^3Y+K B^{C'}hJ.             \tag{2}
\]
For \(K B^{C'}hJ=o(m)\) this forces \(\Omega(m/B^3)\) **disjoint** new cycles of length at least g outside all the old rims. At the smaller threshold g this increases total packing length by \(\Omega(mK/(B^3\log(2K)))\) when \(b\ge g\). When \(b\le g\), the new cycles already contradict maximality by inclusion. For a lone longest cycle the conclusion is an off-cycle packing, with no contradiction unless a separate estimate rules it out. If H is sparse enough, (2) forces a polynomially large span or polynomial amplification.

## Tiles and their genuine boundary losses

We use the [polynomial spacing test](polynomial_chain_prices.md#selection-at-the-spacing-scale) and the [damaged congruence lemma](damaged_gcd_service.md). Put \(T=C_0(B+1)^2\), rounding up, for a sufficiently large absolute \(C_0\). Use K sufficiently large against \(T^4\) as ensured by the hypothesis. Split the rails into disjoint tiles of \(T+1\) consecutive sites, paying one old edge between consecutive tiles and setting aside a last incomplete tile. The total untested length is \(O(R/T+fT)\). Set aside rails with length less than \(3(T+1)\) also, so every tile comparison omits an actual rail site.

Include within each tile all rail chords between its sites and every component off the rails and H whose nonempty set of rail contacts lies in this tile, with all those incidences. For the moment omit edges to H. Keep the entire terminal core X between the two outside sites, meaning the union of terminal paths. This is the block chain and becomes 2-connected on adding the terminal edge, or is just one edge. The original rail gives its maximum T because all open supports are private. Its minimum is at least \(T/B\). In fact between successive visits of any terminal path to rail sites it moves by at most B in the original coordinates, even if it reverses direction.

An omitted component touching this tile and another rail site beyond it can meet the tile only within B sites of one of its ends, by taking a passage between two contacts. The same holds for omitted chords. Thus at most \(2B+2\) internal bivalents in X need be left exceptional. At every other internal bivalent retain a complete decoration, either a direct edge to H or a hanging component with all its edges to that joint and H. Indeed every component removed in passing to the terminal core attaches only at one joint. It has a contact with H by restoring that joint and pruning a possible leaf in the strict one-defect comparison otherwise. No omitted direction at an off-rail interior vertex is lost to a neighboring tile. The decorations retain full degree at all interior sites, meet X only at their own bases and are private off H.

Call a tile ordinary if its X has few enough low sites, counting both ends, to apply the good-tile estimates of [the physical tile proof](physical_tile_cut.md#longest-physical-cycle). More precisely take \(T>J_0 z\) for the absolute threshold there and count z as both ends and all internal bivalents. The true through menu then has a unit pair and its maximum minus twice minimum is at least \(\xi T\) for an absolute \(\xi>0\). These are tests within X. Every remaining tile has a nonexceptional bivalent by choice of \(C_0\).

For each nonordinary tile identify the ends at H of all its chosen decorations to a single new z. A duplicate or new dyadic opens to an actual power path, of length at least two, between different old labels. Such openings across tiles are private off H. There are \(O(hJ)\) failed tiles by the [fixed-price projection](two_direction.md#two-local-comparisons). Every successful decorated tile has the data of [the damaged lemma](damaged_gcd_service.md). Use the following two classes.

* In a varying tile of difference gcd \(1\le d<G_0\), \(G_0=2000\), there is a through route with a compatible power offer of price p, where \(2^{\nu_2(d)}\mid 2p\). Indeed \(T/B\) exceeds the constant times \(2B+3\) in the bounded case of that lemma. The off-route arm may start at a tile end.
* In all remaining successful nonordinary tiles choose a through route of length l with offers at at least \(0.9l\) internal positions, except for the matching of possible conflicts between paired uses of a single unused branch. Here \(l\ge T/B\), and \(110/G_0<0.06\), so the additive loss in (1) of the lemma is absorbed on increasing \(C_0\). For exact length choose any \(d\ge G_0\) as modulus. The offers still meet their own route only at their starts.

In both cases a particular arm price unfolds to an actual H label. It consists of a bare prefix in X and a passage through a single final decoration. The folded apex is reached only at its last step.

## Expensive offers

Let X' count **all** the listed offers of prices exceeding K. Then
\[
                          X'=O(R/K+f+hJ+Y).                      \tag{3}
\]
This is the [large-offer proof](two_active_scales.md#the-cost-of-unbounded-attachments) with the following checks. Thin the expensive offers to a private half. In the second class the conflict pairs may depend on the chosen route, which is held fixed in this test. Across tiles the supports are private off H. Put those through routes on the rails, using original paths elsewhere. Their combined length is at most R.

A bare prefix has length \(O(T^2)\). In the completion of X by its terminal edge the circumference is at most \(2T+1\). For an old cycle, use two disjoint terminal approaches and a longer arc to bound it by \(2T\). Those approaches in the completion cannot use the added edge since both terminal sites are occupied. A cycle through the new edge costs at most \(T+1\). Apply the [2-connected path bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits) there. Consequently the last decoration's maximum at its prescribed actual exit is at least \(K-O(T^2)\). In that successful complete decoration, [fixed-exit omission](terminal_omission.md#recovering-the-arm-and-prescribing-a-label) gives either an internal cycle counted by Y or a genuine interval of signed cost at most \(-c_1 K\) after retaining the original prefix, with \(c_1>0\) absolute. The cycle avoids all rail sites and H because the decoration meets the core only at its base. The disjoint cycles cost at most Y, with the same factor-two thinning loss. For the intervals, pair consecutive occurrences in disjoint bins of length at most \(c_1 K/2\) on the selected rails, using the private arms and fixed rail pieces. Each pair gives a dyadic opening or a forbidden old cycle. There are \(O(hJ)\) pairs by projection, and \(O(R/K+f)\) unpaired offers. This proves (3).

## A spacing test with an additive cost

We record a useful refinement of the [spacing-scale argument](polynomial_chain_prices.md#selection-at-the-spacing-scale). Fix \(0<\beta\le1\), \(G_0\ge2\) and an absolute \(C_1\ge1\). Suppose n increasing integers \(F_i\) in W consecutive positions have spacing at least P and \(n\ge\beta W/P\). There are two versions.

* For \(1\le d\le G_0,\ P\ge G_0\) let the \(F_i\) be congruent modulo d. The arm prices \(p_i\le K\) are powers of two, also all in one residue class modulo d, with \(2^{\nu_2(d)}\mid 2p_i\). Each pair \(i<j\) offers
\[
                  F_j-F_i+p_i+p_j+d[0,j-i].                    \tag{4}
\]
* Take \(P=1\), \(T_0\ge1\) integral. The prices are positive integers at most K. Each pair offers
\[
                   F_j-F_i+p_i+p_j+[0,v_{ij}],\qquad
                   v_{ij}\ge(j-i)/T_0-C_1 K                   \tag{5}
\]
for nonnegative integers \(v_{ij}\).

In each case some pair hits a dyadic if
\[
                         W\ge K(2PT_0)^{C_2},                  \tag{6}
\]
where \(T_0=1\) in the first case and \(C_2\) depends only on the three fixed parameters. In particular the dependence on the arm cutoff K is **linear**. For the second case the number of possible changes can be much smaller than K on short gaps.

Subtract \(F_1\) and use the centered marks \(y_i=F_i+(i-1)\alpha/2\), where \(\alpha=d\) or \(1/T_0\), respectively. They retain their spacing and belong to an interval of dyadic length \(2W\le N_0<4W\) beginning at zero. Put \(s=\lceil\log_2(32/\beta)\rceil\), \(M=\lceil 4C_1+32\rceil\), and let \(\epsilon\) be the largest dyadic reciprocal at most \(\beta/(128s M P T_0)\).

For s rounds refine each current interval of length N as follows. Take a dyadic D between \(N/2^{G_0+2}\) and \(N/2\), congruent to \(2p_1\) modulo d in the first case. Above \(2K\), the residue occurs in every d consecutive exponents by periodicity modulo the odd part and the two-part condition. Put \(t=\epsilon D\). Throughout require \(t\ge\max(K,P)\), with D above \(2K\). All choices are possible by (6), since the number of rounds is fixed and the length ratio at a refinement is at most \(2^{G_0+2}/\epsilon=O_{\beta,C_1,G_0}(P T_0)\).

Partition the interval into chunks of length \(2D\), and the chunks into children of length t. Pair children in the first half with their translates by D. Discard the last \(M T_0t\) current marks in each aligned subinterval of length \(D/4\), or all if fewer. If paired children both have marks left, take one in each. Their separation is greater than \(D/4\), so \(j-i\ge M T_0t\). We have
\[
                   |D-(y_j-y_i+p_i+p_j)|\le t+2K\le3t .
\]
The half-width \(\alpha(j-i)/2\) exceeds \(3t+C_1K\), and the residue is correct when required. This realizes D in (4) or (5).

Otherwise retain just the occupied children. They have at most half the preceding total length in every round. The discarded marks total at most \(4s M T_0\epsilon N_0\le n/8\). By spacing and \(t\ge P\) the final retained intervals have total capacity at most \(2^{1-s}N_0/P<n/2\), impossible. Half-open intervals are used throughout and the centers need not be integral.

## Counting by the length of the selected routes

Call a failed tile and a first-class tile whose offer exceeds K set aside. Their number is \(O(hJ+X')\). A remaining first-class tile is variable. A second-class tile is served. Build one reference path per rail, using the designated routes on served tiles and original transits elsewhere. Write U for their total length. Then
\[
                         R/B\le U\le R .
\]
Denote by \(U_S,U_V,U_O\) the contributions from served, variable and ordinary tiles on these reference paths. Gaps and set-aside tiles contribute
\[
             D_0=U-U_S-U_V-U_O
                       =O(R/T+fT+T(X'+hJ)).                    \tag{7}
\]

Fix a sufficiently small absolute \(\delta>0\). Below write \(P_*(B)\) for an unspecified polynomial upper bound in B, with constants allowed to depend on \(\delta\). All window lengths will be chosen at most \(K P_*(B)\). We claim
\[
                   U_V\le\delta U+ K P_*(B)(f+hJ).             \tag{8}
\]
Use the reference coordinates. Divide into disjoint windows of W sites, omitting a last incomplete window from the count. Within each use bins of \(P=T^3\) sites. Take W a large enough multiple of P. Discard variable tiles not entirely within one full bin. This costs \(O(fW+TU/P)\) in length. Bins with fewer than \(G_0(2T+5)\) such tiles cost \(O(G_0T^2 U/P)\). Windows with fewer than \(\delta W/(4P)\) other bins cost at most \(\delta U/2\) in those bins. The errors containing \(U/P\) are absorbed by taking \(C_0\) large.

In each remaining window select a fixed positive fraction of the rich bins with a common type d having at least \(2T+5\) records in each selected bin, passing also to one parity of bins. Take the first such tile for an offer, and the next \(2T+3\) as a packet of step d. Indeed, subtract each menu minimum and divide by d. A two-element result already has a unit pair. Otherwise apply the [normalized sum argument](small_gcd_chains.md#packets-of-small-gcd) with diameter T and minimum set size three. This gives two genuine combined packet costs differing by d on restoring the scale.

Use the lower packet choices, the indicated offered routes and the reference choices elsewhere. The selected positions have span below W because every changed tile had reference price T. They have spacing at least P since an untouched bin lies between consecutive selected bins. Thin by coordinate residue and true power residue modulo d. The remaining count is at least \(\beta W/P\) for fixed \(\beta>0\) depending only on \(\delta,G_0\). Every pair has at least one full intervening packet per gap and hence gives (4). By (6) the length W can be chosen at most \(K P_*(B)\). Each tested window gives one actual power opening. Using a common label at both ends would contradict dyadic exclusion. The supports are private off H across windows since all changes and arm choices are within whole tiles and the unchanged portions are actual consecutive reference segments. Thus only \(O(hJ)\) such windows occur by projection, proving (8).

## Unit changes forced by image space

Now put one lower price from a unit pair in each ordinary tile. Leave the other choices as on the reference path. The lengths are now at most U in total. Use all offers at internal positions of served tiles, discarding prices above K. The matching of possible conflicts between paired offers remains in force.

On each resulting line assign the images \(i+p,i-p+4K\) at a position i with power p. A collision between different resources gives a power opening or a forbidden cycle on the intervening actual line. It spans at most \(4K\) steps. Keep a maximal disjoint family of such spans. A resource can occur at two positions, so thin the spans by at most a factor three to avoid resource reuse before projection, as in [the two-direction proof](two_direction.md#two-image-count-with-both-orientations). Thus there are \(O(hJ)\) spans before thinning. Delete positions within \(4K\) of them at cost \(O(KhJ)\). No remaining inter-resource collision is possible.

On **every** subinterval of a line, n remaining offers occupy at least \(3n/2\) images. Indeed a pair of offers from one resource at different bases occupies at least three different images, by their distinct midpoints, and a single offer occupies two. No two routes from one such pair are used simultaneously in the claim. For a subinterval of length l in edges this gives
\[
                              3n/2\le l+4K+1 .                   \tag{9}
\]

Place loss units on these lines, one per edge charged in \(D_0+U_V\) and one at each originally offered served position discarded for high price or proximity to a collision span. Their total is
\[
                      Z\le D_0+U_V+X'+O(KhJ).
\]
For a subinterval between two remaining offers let z count its loss units. Write u for the number of ordinary tiles traversed there, each completely available for a unit change. All complete served tiles there have reference length at most \(10/9\) times their original number of marked positions. At most two additional served tiles are partly traversed at the ends. It follows that
\[
                        l\le 2T+(10/9)(n+z)+z+Tu .
\]
Together with (9) this gives
\[
                        Tu\ge (7/18)n-3z-4K-1-2T.              \tag{10}
\]

Remove \(O(Z)\) further offers so that for every remaining pair the original count in (10) satisfies \(z\le n/32\). Indeed list all violating intervals in **rank order** among the marks in (9), on each line separately. Select a longest one, delete all meeting it from the list, and continue. The selected closed rank intervals correspond to disjoint physical intervals and have total rank size at most \(32Z\). Each interval removed from the list is in the enlargement of its selected interval by its own selected size on both sides. Discard all marks of these enlargements. Finally keep at least half the remaining offers avoiding the paired conflicts. For two retained marks of ranks i and j their original n in (10) is at least \(j-i\). We therefore have at least
\[
                            (j-i)/(10T)-10K                      \tag{11}
\]
distinct unit changes strictly between them. The loss proportional to K is **additive** in this spacing estimate.

Partition the lines into disjoint windows of W sites with W as in (6) for (5), taking \(\beta=\delta,\ T_0=10T,\ C_1=10\). Use all windows with at least \(\delta W\) retained marks. Their pairs realize (5) by (11). Each tested pair uses supported offers off the whole chosen line, while the changes are in separate ordinary tiles. One hit per window therefore gives openings private off H. In particular the selected arms are private even when a window boundary lies in a served tile. Every changed ordinary passage lies entirely between the selected marks. By projection the dense windows cost \(O(WhJ)\) sites altogether. Thus the total surviving mark count is \(O(\delta U+W(f+hJ))\). Including the losses, and using the original served count at least \(0.9U_S\), gives
\[
                   U_S=O\big(\delta U+Z+K P_*(B)(f+hJ)\big).
\]

By (3), (7), (8) and \(R\le BU\), for any sufficiently small fixed \(\epsilon>0\) we have
\[
              U-U_O\le\epsilon U + C_3 T Y
                                  + K P_*(B)(f+hJ).                \tag{12}
\]
Indeed fix \(\delta\) sufficiently small against \(\epsilon\), then take \(C_0\) large for the gap and bin errors, and the fixed constant in the K cutoff large for \(BT/K\). Constants multiplying \(\delta U\) are independent of the final window choice. All estimates hold on any subcollection of rails with the same Y and H, since every hanging support used here misses all the original rails.

## Reassembly

Write \(U_i\) for the initial reference length on rail i and \(P_i\) for its total ordinary tile length, so \(\sum P_i=U_O\). On rails with at least T ordinary tiles, reserve T of their unit steps. Add the extrema of each further ordinary tile. On each other tile use its reference length and its original length as the two choices. Every individual difference is at most T, so the sum contains a full interval with \(O(T^2)\) endpoint loss from the reserve. Use all original gaps. The ordinary upper-minus-twice-lower margin is at least \(\xi T\) per tile, taking \(0<\xi\le1\). Hence a true signed cost satisfies
\[
                    s_i\le -\xi P_i+2(U_i-P_i)-(r_i-P_i)+O(T^2)
                         \le -\xi r_i+2(U_i-P_i)+O(T^2).
\]
Every component admits these choices independently. The maximizing length \(r_i\) is also allowed as a singleton.

Choose minimum signed costs on the full terminal menus. Apply (12) with \(\epsilon<\xi/4\) to the indicated rails having \(s_i>-\xi r_i/2\). Since \(U_i\le r_i\), this pays their total positive bill in (1). On all rails with fewer ordinary tiles apply (12) separately. There \(\sum P_i\le fT^2\), so (12) bounds U itself and \(R\le BU\) suffices. In both cases the term for Y is \(O(BT Y)=O(B^3 Y)\), and all other errors are bounded by \(K B^{O(1)}(f+hJ)\). This proves (1) at \(\eta=\xi/2\).

The [numerical control](check_bounded_span.py) and [receipt](check_bounded_span.txt) test the spacing, local-density and reserve arithmetic. The structural deductions are written with the dependencies of the cited proofs. There is no formal verification or unconditional ceiling here.

## Removing the global power count

**Strengthening.** In (1), (2) one may replace J by **one**. The final tests still require a physical order comparison, but no bound on the maximum exponent is needed in the statement. Here are the details of every change in the preceding proof.

A family of genuine intervals of nonpositive signed cost between H labels, with private open supports disjoint from H and all prices at least two, has fewer than h members when nonempty. Its multigraph on H is a forest. A parallel pair or a simple circuit would give an interval of nonpositive signed cost on one physical cycle starting at least at four. With a single label already returning to itself, require that the combined passage gives a true simple cycle. We use this observation only for such actual paths. In (3) retain the whole negative interval for a pair of expensive offers, including the rail turn. The disjoint pairs thus cost \(O(h)\).

In the two-image count, choose a longest remaining collision span and discard all meeting it, repeatedly. For a selected interval of length d delete the positions on it and d farther positions on either side. A discarded interval is covered. For each price D through \(4K\), selected intervals with that price number \(O(h)\) by the same resource thinning and fixed-price projection as before, and have \(d\le D\). The total cost of deletions is \(O(h\sum D)=O(hK)\) summing over powers. Thus (9) holds with this smaller deletion charge.

Both window tests can choose \(W\le K P_*(B)\) and give a dyadic **above** \(2K\) and at most \(4W\), by the spacing proof itself. Consequently only \(O(1+\log B)\) exponents count. The window charges in (8) and after (11) are at most \(K B^{O(1)}h\). The polynomials are allowed to increase by absolute fixed powers.

### Failed tiles, including failures in a very large attachment

The step still needing attention is the number b of failed folds. We prove
\[
                          b=O(Y+f+R/K+h\log(2K)).               \tag{13}
\]
This suffices in (7), since \(T h\log(2K)\le O(KTh)\) and the relative new term \(TR/K\) is already allowed there.

At each failed tile inspect its selected hanging components. If one contains a cycle of length at least g, charge the tile to Y. Here the component excludes its attaching joint and H. For any remaining hanging component Q let p be the largest length of a passage between two **distinct** sites of H together with the joint x, with nonempty open interior wholly in Q. In this convention the allowed end set is \(H\cup\{x\}\). There is a passage from x to H by construction. A direct edge as a decoration only contributes cost one.

Fix \(M=K^{C_4}\) with a sufficiently large absolute coefficient in the exponent. In tiles where all these maxima are below M, an actual failed-fold opening has length at most \(2M+O(T^2)\). Indeed between its two H labels it can have at most two hanging passages, with at most a single bare part in X, of length \(O(T^2)\) as in (3). This allows two passages of the same hanging piece meeting at x, or a single one missing x. Consequently at most \(O(h\log(2K))\) such tiles occur by the fixed-price projections.

In the remaining tiles take one Q with \(p\ge M\) apiece. Write k for their number. Group by \(P\le p<2P\) for dyadic \(P\ge M\), with \(k_P\) in each group. Use one actual maximum passage per Q, fixing its first and last edge. Its inner ends are distinct and the intervening passage is maximizing inside Q. For this group retain just H, the selected joints and the selected Q's with their incidences to H and to their individual joints. Take H and these joints as labels. This is an actual subgraph, with at most \(h+k_P\) labels, all nonlabels full and residual circumference below g. Distinct selected Q's are different residual components.

Apply [polynomial chain pricing](polynomial_chain_prices.md) in this subgraph. In its proof every use of J is a count of private power openings between the labels, with open interior disjoint from the labels. In the present application every such opening has all its open sites in one Q and therefore has price below \(2P\). Thus \(O(\log(2P))\) suffices in that proof. No estimate on a path through a succession of different Q's is asserted. After restoring the fixed two end edges we get true intervals between the original chosen endpoints, with signed cost at most \(-c_2 p\) for an absolute \(c_2>0\) except for
\[
                   O\left(g^{C_5}(h+k_P)\log(2P)/P\right)
\]
members of this group, by (1) of that proof. This use only requires G to be simple and dyadic-free within the given order bound. The group subgraph need not be 2-connected. Summing over the dyadic groups gives \(O(h)+k/4\) exceptions at an appropriate \(C_4\), since \(\sum_{P\ge M}\log(2P)/P=O(\log(2M)/M)\).

Among all the other members, those whose two ends belong to H cost \(O(h)\) by the signed forest. For a passage with one end x, take a fixed path in its tile core from x to the first rail site, possibly x itself, at cost \(O(T^2)\). It misses H and the other chosen components off H, and the resulting arm still has signed cost at most \(-c_2 M/2\). The starts on the original rails are distinct, one per tile. Pair consecutive starts in disjoint bins of at most \(c_2M/4\) sites on each original rail. The paired intervals with intervening rail segments again have strictly negative cost. They are private off H because the open arms miss every rail site. A return to one label would be a simple dyadic cycle at some choice of lengths. The signed forest limits the pairs to \(O(h)\), with \(O(R/M+f)\) unpaired sites left. Therefore \(k=O(h+R/M+f)\), proving (13).

These replacements account for all projections. The bounds are preserved on any subcollection of original rails. In particular the resulting rim inequality is
\[
                          \boxed{m\le C B^3Y+K B^C h .}          \tag{14}
\]
The cutoff constants are absolute and may be enlarged.

## Three color tests convert a crossing packing into the cut

Take q disjoint rims as in (2), with union A. Let Z be any z predeleted sites, including all sites of degree below three. Let p be the maximum size of a vertex-disjoint family of paths in \(G-Z\) between distinct sites of A, with open interior missing A and with no rim edge, whose tips are on **different** rims or at cyclic distance at least B on the same rim. Tips count in the disjointness. For integer \(B\ge2\) the following version of (14) has no pre-existing separation condition:
\[
                    \boxed{m\le C B^3 Y+K B^C(q+z+p).}          \tag{15}
\]
Use \(K\ge(CB)^{10}\) dyadic with constants enlarged, and let Y count a maximum disjoint family of cycles of length at least \(g=\lfloor cK/\log_2(2K)\rfloor\) in \(G-(A\cup Z)\). The proof also works on a single physical longest rim with \(q=1\).

At each rim choose an opening site and exclude it and the B sites either way, possibly excluding the entire rim. Split the surviving line on the original coordinates, ignoring holes from Z when numbering, into consecutive bins of B sites except for a possibly short last bin. Use three tests. In test j temporarily omit every bin numbered j modulo three. Give each remaining run of at most two consecutive bins its own color, distinct across all runs and rims. Remove Z, the opening exclusions, the temporarily omitted rim sites and all rim edges. Use the remaining rim sites as terminals with potentials their integer colors, zero elsewhere. Label each oriented edge by the difference of its end potentials.

A nonzero terminal path has different end colors. Trimming between two consecutive terminal visits of distinct colors gives a path counted by p. Indeed two runs on the same line have a full B-site missing bin between them and the complementary arc crosses the opening exclusion. Thus by [Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour, Theorem 1.1](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf#page=2) a cut of at most \(2p\) sites meets every nonzero terminal path in each test. Retain these three cuts, restoring the temporarily omitted bins for the next test and thereafter. Every pair of tips not originally excluded is present together in at least one test, since each tip is omitted by just one residue. Two such tips on different rims or at **linear** separation at least \(2B\) are then differently colored. A proper return at these tips avoids all other rim sites, so it was tested even though some of those sites were omitted.

Take H to consist of Z, the opening exclusions and the three cuts, padding every removed rim site of Z and of the three cuts by \(2B\) original sites in both directions. Thus \(h=O(B(q+z+p))\). Any surviving proper return now has tips in a single arc with linear separation below \(2B\). Indeed a gap between remaining arcs of one opened rim is longer than \(2B\). The angular bound (14) applies with span \(2B\), and all the cycles it charges avoid \(A\cup Z\). This proves (15). The [local check](check_bounded_span.py) includes the three-test separation and coverage.
