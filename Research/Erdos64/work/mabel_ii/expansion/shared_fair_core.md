# Using the whole narrow rail before folding any of its outside labels

2 January 2027 UTC. This replaces the two temporary cuts of [the growing-tail proof](shared_fat_growth.md). It uses the fair descent of [narrow decorations §2](../../astra63/narrow_decorations.md#2-a-path-with-near-total-service) **before** any assumption that the common apex is legitimate. A failed comparison now affects only the requesting poles, and only nested lists can cause substantial trouble. This note proves the geometric and order statements. [The count at repeated poles](shared_fair_poles.md) finishes the selection.

## 1. Price data

Use a simple dyadic-free host of order \(n\le2N\) with the numerical one-defect test strictly below N. Use either the actual simple path prices at two fixed terminals, or the simple cycle lengths. Let the largest price m tend to infinity, with \(z=o(m)\) sites below degree three. Assume that no saving lies strictly between W and H, where
\[
                  0\le W=o(m),\qquad H\ge\epsilon m
\]
at fixed \(\epsilon>0\). We can take \(H\le m\). Write \(L=\ln(2m)\).

Take the [deepest rigid occurrence](shared_fat_hubs.md#4-the-deepest-occurrence), with terminal route R of price between H and m, opening a cycle first as there. We will use the following properties from that proof.

* A replacement through the occurrence, keeping the specified outside fixed, is genuine. All its savings on R are tested. At most \(o(m)\) of the original R positions are off the skeleton. Only \(o(m)\) additional sites need marking for lost internal stars.
* The slots are true two-ended networks complete upon adding their terminal edge. They contain all their through material. Every simple physical path in the occurrence with both endpoints on the skeleton has length at most \(5m\) by [the weighted path bound](shared_fat_hubs.md#5-the-price-and-degree-bill-in-the-rigid-occurrence). This applies also to paths not known to extend through that occurrence.
* Every component off R has \(O_\epsilon(1+W)=o(m)\) distinct R contacts. Cut R into boundedly many intervals of length below H, and apply [the ordered forest count](central_gap.md#3-only-linearly-many-contacts-in-each-noncrossing-component) on each. Components or chords with a nonskeleton contact meet in total only \(o(m)\) positions, since they are confined to the corresponding traversed slots. We omit these from the off-rail system.

The statements below refer to choices on a common subsequence, as usual for the limiting small-error hypotheses.

## 2. One actual bin and all its contacts

Fix a sufficiently small constant \(\kappa>0\) in terms of \(\epsilon\). As in [the least-power construction §2](shared_min_power.md#2-remove-the-finitely-many-large-endpoints-before-building-a-rail), choose a maximal list of proper ears of price at least \(\kappa m\), with different off-R components and distinct tips. Their number is \(O_\kappa(1)\) by [the nested index sum](shared_fat_hubs.md#5-the-price-and-degree-bill-in-the-rigid-occurrence). Omit these components at a loss of \(o(m)\) positions by the individual bound above. Put their tips into Y. Every remaining proper price with both tips outside Y is below \(\kappa m\).

Apply [the alternating-bin argument](shared_fat_gap.md#2-a-window-with-only-a-fixed-number-of-possible-far-ends), in [the terminal order](shared_fat_hubs.md#2-the-off-rail-test-for-a-terminal-path), on crossings outside Y. Obtain a bin I of length \(a\asymp_\epsilon m\) below H and a bounded set Q of possible exterior labels, including \(Y-I\). Keep **the sites of \(Y\cap I\) on the rail**. No deletion of any local interval testing positive saving is made. For clarity, in the alternating-bin argument use \(r=\lceil\kappa m\rceil\), so the discarded neighborhoods and end margins cost \(O_\epsilon(\kappa m)+o(m)\) sites. Their coefficient is independent of \(\kappa\). Discarded individual components cost \(o(m)\) for each fixed \(\kappa\). Choose bin boundaries at skeleton sites by shifting at most \(o(m)\) positions, or use consecutive skeleton endpoints with edges shared at consecutive bin cuts only through the endpoint. In the latter convention assign vertices to only one bin for testing richness and use the resulting internal portion with skeleton endpoints. Equivalently one can move each original division of vertices by \(o(m)\) to a cut through a bare edge, since all traversed nonbare slots together have length \(o(m)\). The bins still have length below \(H/10\), and the fourth-ear and two-ear inequalities use these actual lengths.

For all remaining good interior sites, outside the indicated loss and Y, **every** incident off-R component has all its contacts in \(I\cup Q\). Indeed any contact outside Y not forming a crossing has displacement at most \(W+\lceil\kappa m\rceil\); the end margins suffice. Contacts in Y are already covered. Include each such component with all its original incidences, include the chords at good sites, and keep the whole original I path. All Q sites are skeleton sites outside I. No edges between Q sites are needed.

Remove Q for the through problem. Let F be the union of all terminal paths between the I endpoints in the remaining graph. It contains I. Its maximum is a, since the original R exterior stays disjoint and fixed. Its minimum is at least \(a-W\), since \(a<H\). Thus the spread, maximum minus minimum, satisfies
\[
                                 h(F)\le W.                      \tag{1}
\]
Sites outside F in the connected remainder hang at single joints by the terminal block chain. At each internal bivalent of F select a decoration to the **list** Q if possible, keeping one direct incidence or one whole hanging part with its joint and true Q incidences, required to see Q and to have all internal sites full. If this fails, mark the bivalent. There are at most
\[
                           k=O_\epsilon(\kappa m)+o(m)
\]
marks. A missing ordinary star is paid by the previous losses, and hanging parts with an ordinary low site can be charged once each. A full hanging part missing Q has order at least \(N-1\) after accounting for its joint, by strict comparison and possible leaf pruning. These cost \(O(1)\) in all. The decorations selected at different sites are disjoint off Q.

Test each individual decoration with all its own Q ends folded. A failure of simplicity or dyadic avoidance gives a real power passage, allowing two, between two **different** actual Q sites. Its length is at most \(5m\). Such openings at distinct decoration sites are disjoint off Q. A repeated unordered pair at one price would give a forbidden doubled cycle. Thus there are \(O_\kappa(L)\) failures. Excessive orders reaching N after folding cost \(O(1)\) by privacy, allowing the one new apex per test. Mark these bivalents too, absorbing them into k. A remaining decoration at a bivalent gives a power to a real label by [the direct, common-neighbor or identification test](../../astra63/large_gcd_service.md#assigning-the-arms). We have **not** identified Q jointly in the graph on F.

## 3. A fair choice in the bare graph

Decompose F along its terminal chain. At every nonbridge block U to be processed use terminal maximum \(b_U\), spread \(h_U\), and current internal mark count \(k_U\), including any internal site that lost a bare incidence. Put \(w_U=12h_U+k_U\).

* If \(b_U\le100w_U\), stop, using one actual terminal passage and allowing every position to be lost.
* Otherwise take two internally disjoint rails maximizing their joint length and use the two sides V and Z of [the rail split](../../astra63/folded_spread.md#2-the-decomposition-and-what-it-costs). Take one side fairly, recursing through all nonbridge blocks of its terminal chain. The same operation is used when \(w_U=0\). There is no terminal edge at a split, since a minimum of one would force a stop, or a simple nonbridge block of maximum one, impossible. All selected and omitted sides are actual bare subgraphs.

Write \(T_U=2b_U-b_V-b_Z\). The [bare rung count](../../astra63/rail_spread.md#counting-contacts-without-an-order-assumption) gives
\[
         h_V+h_Z\le 2h_U-T_U,\qquad k_V+k_Z\le k_U+6T_U .
\]
No common apex, graph-order or pristine-port hypothesis is needed for these inequalities. Internal stars on the two selected sides are retained except at the marked sites. In particular at \(T_U=0\) there is no rung between their interiors. A further component meeting just the two poles need not have been used on either side. This does not affect the internal stars.

Call the split paid if \(k_U+T_U>0\) and free otherwise. The expected sum of stop weights, internal bridge or block-chain joint marks removed from recursion, and payments \(k_U/2+3T_U\) over all splits is at most \(12W+k\), by [summing the conditional inequality](../../astra63/narrow_decorations.md#2-a-path-with-near-total-service). Indeed each side's spreads add on its chain and its internal marks partition into block interiors and joints. This remains true at zero weight. The tree is finite because each side is smaller and its two rails had length at least two. We can fix a realization with this bill at most \(4(12W+k)\). Write P for the resulting simple rail between the bin ends. Its length is between \(a-W\) and a. Every visited block and either of its whole side passages can be used with the exterior fixed on P. For disjoint interiors of reached block intervals with no ancestor relation, these choices are independent, including at common consecutive poles. In particular their summed spreads are at most W by (1).

Up to \(O(12W+k+1)\) positions, every internal P site is either an original equipped bivalent or a pole of a free split. To verify this, charge stops by their entire length plus one, and both poles at each paid split. At the chain level a site between two bridges is an original bivalent unless marked. A joint with a nonbridge block is one of its poles and so accounted for by its split or stop. Other sites are passed to a child. This is the same coverage argument as in the fair descent, independent of the validity of any larger fold. Decrease \(\kappa\) first so these losses are at most \(0.01a\) for large m. In particular a nonzero fixed tolerance on the earlier discarded neighborhoods suffices.

If desired the realization can also have no visited node of split depth exceeding \(O(\ln(2n))\). Precompute the entire binary choice tree with its lists of series children. Its number of nonbridge-block nodes is \(O(n^2)\), since the two sides and all children in the chains have disjoint edge sets and every side keeps at least one edge. More explicitly, include single-edge leaves for bridges; each split has at least two children, and all terminal leaves have disjoint nonempty edge sets. Each node reached after j specified fair selections has probability \(2^{-j}\). Use the union bound with \(j=\lceil 6\log_2(2n)\rceil\), together with Markov's inequality on the bill. This option does not assume n polynomial in m.

## 4. Which free poles remain usable immediately

At any free split all internal bivalents are equipped. Take the graph of U with their whole chosen decorations and their Q labels merged into one fresh apex. Call the split good if this comparison is simple, dyadic-free and of strict order below N. Otherwise call it bad. The names refer only to this local test.

At a good split each side starts and ends in a single incidence and has at least two internal bare bivalents. For \(h_U>0\) this is exactly [the positive free split argument](../../astra63/folded_spread.md#3-a-free-split-and-its-leads). In fact \(b_U>1200h_U\) and a side with j internal bivalents has \(b_U\le8(12h_U+j)+1\). At \(h_U=0\) a path side has at least three edges by square exclusion, and a nonpath side has at least three internal bivalents by [the two-spare step](../../astra63/fixed_two_spare_step.md). Thus the apex is full and the pole degree bound follows by strict comparison. Since there are at least two sides, each has exactly one incidence there.

For a requested pole x of a good split, take the unused side with its internal bivalent decorations, deleting the opposite leaf pole. It supplies a power to the folded apex by [the unused-side test](../../astra63/large_gcd_service.md#assigning-the-arms). All options in this source have the same station x. This graph is connected and full except at its terminals and at most the one former neighbor of the leaf. The last edge recovers the true Q label. Neither a path through a second label nor a folded cycle is used. Different spare sides of visited splits are private off P and Q. Two requests at opposite poles of **one** split can conflict, and we allow just this matching of conflicts.

## 5. The spectrum of bad intervals

Give each visited split the interval it occupies on P. They are nested or have disjoint interiors. Bad free splits on disjoint **closed** intervals number at most
\[
                                      r=O_\kappa(L).             \tag{2}
\]
Indeed an order failure costs \(N-1\) original sites, so only \(O(1)\) are possible in such a list. A duplicate at the new apex or a dyadic gives a genuine passage at a power between different Q sites. Its price is at most \(5m\). Incomparable visited block intervals have private internal supports and meet only at possible common poles before Q is restored. Closed disjointness ensures even those poles are distinct. As in §2 at each power the unordered pair of Q sites cannot recur. This proves (2).

In particular any antichain of bad free splits has size at most \(2r\), by keeping alternate intervals of a disjoint-interior list. They can be partitioned into at most \(2r\) nested chains, for instance by assigning each bad node a descendant leaf of the bad-node forest. Equal occupied intervals can only come from comparable nodes. With the optional depth bound in §3, all bad poles together therefore cost
\[
                                  O_\kappa(L\ln(2n)).
\]
Thus when \(L\ln(2n)=o(m)\) we already have power requests at at least \(0.98a\) different rail sites with true last label in Q. [The next argument](shared_fair_poles.md) treats larger n by paying directly for repeated poles.

## 6. Checking skeleton sites after the choice

Except for \(o(m)\) sites, the new P positions are skeleton sites not incident *on P* to a traversed nonbare slot. Indeed every new slot traversed on P is taken whole, since the bin ends are skeleton sites. If it was not traversed on R, its open vertices miss R and all its alternatives can replace it on the full terminal path through this rigid occurrence. To see the aggregate bound without assuming that every alternative was kept in F, hold the exterior of I fixed. Any substitution on the new slots stays off R outside I by slot privacy. Its through price is at least one on I and at most a by longestness, hence in \([a-W,a]\). The diameters of the visited new slots therefore sum to at most W. Slots already visited by R cost \(o(m)\) positions by §1. Use [the narrow-price bound](shared_fat_hubs.md#3-a-bounded-width-menu-has-a-short-maximum-even-above-n) on all new slots. Their private low counts sum to \(o(m)\), and each nonbare slot of strict order has positive diameter or an internal low site. The number of others reaching N is bounded. The nonbare prices and hence their endpoint counts are \(o(m)\) in total.

Discard those positions for requests. At a remaining pole x of a free split, the opposite pole y is also a skeleton site. Otherwise it lies inside a nonbare slot traversed on P. The spare passage from x to y, missing P internally, must enter that slot at one of its two poles, both already on P. This requires x itself to be a discarded slot endpoint, impossible. This verification permits the \(5m\) price bound also in the counting argument for bad free splits.

[Finite controls](shared_fair_check.py) and [receipt](shared_fair_check.txt) cover 2,406 actual vines, 18,550 simultaneous substitutions, 1,386 nested zigzags and 1,767 power openings in folded tests. These check selected finite operations independently of the asymptotic graph inputs.
