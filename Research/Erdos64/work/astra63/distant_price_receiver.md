# A common distant receiver must take linearly many actual proper prices

31 December 2026 UTC. A consequence of [long private service](long_private_service.md) in the lowest macroscopic opening of a width failure. There is no lower bound on the order of growth of the individual passage prices, and no upper bound on the number of contacts with the sparse set. The proof uses [the fixed-fraction argument](fixed_fraction_parity.md) on much shorter bins. Only its tagged counting and width tests, rather than its small-prefix hypothesis, enter here.

## 1. Statement

Take the maximum-score linkage and the sets \(S,Z,H=S\cup Z\) of the sparse bins. Fix different W, each assigned a different fresh station x of L. Use one whole flank per start, and write \(b=b_W\to\infty\) uniformly for their maximum proper prices, as in [the service conclusion](long_private_service.md#1-statement). A linear family of such records is necessary.

For every fixed \(\epsilon>0\) there are fixed \(c,\delta>0\) and a bounded list of actual labels in H such that, outside at most \(\epsilon M\) records, one of these labels y is a contact of W with
\[
                       |A_{xy}|\ge c b_W.                         \tag{1}
\]
Here \(A_{xy}\) is the set of all actual prices of proper x,y passages through W. A chosen y is either off the two tracks, on the opposite track, or at logical distance at least \(\delta M\) from x on its own track. A contact on an occupied track is still just the end of a proper passage in (1).

In particular a single actual label must have (1) on \(\Omega(M)\) of these distinct W, by taking a sufficiently small loss and passing to one source flank. Thus the degree of some logical vertex is \(\Omega(M)\). The physical volume in the W's of just this one receiver is \(\omega(M)\). The conclusion strengthens an incidence sum to a degree bound in this **interval-width denial**. It does not transfer to an arbitrary order-minimal graph.

## 2. Many tagged prices at each assigned entrance

Use the [aggregate entrance bound](originating_rail.md#2-an-aggregate-projection-bound), with common size parameter M. Its proof requires just the restored physical interiors with full degrees off all contacts, different W, an \(O(M)\) total universe of possible contact sites, strict order below N and uniformly diverging b. None requires a common upper bound \(o(M)\) on b. In particular
\[
                    \sum_{v\ne x}|A_{xv}|\ge c_0 b               \tag{2}
\]
outside \(o(M)\) records, for an absolute \(c_0>0\). In that proof every exceptional power family is private within a record and between records off the common contacts. On \(B\le b<2B\), there are \(O(M\log(2B))\) exceptional paths, from projecting each fixed power separately. Thus the number of records losing at least \(\eta b\) such paths is \(O(M\log(2B)/(\eta B))\), summable over the diverging dyadic range.

We shall also use [the deletion version](fixed_fraction_parity.md#3-a-local-count-with-deletions-at-the-reference-path). For each record one may choose a contact u and a longest proper x,u passage R of price \(t>1\). Drop any other set of contacts, deleting also each component of the open interior off R incident with one of them. Retain the component on the open part of R. Let d count affected internal R sites. Each has an approach to a dropped contact, otherwise off R and in the open interior. For the remaining labels F other than x,u we have
\[
             t\le C_1(1+d+|A_{xu}|+\sum_{v\in F}|A_{xv}|+e_W),
                                \qquad e_W=o(b),                  \tag{3}
\]
with the same negligible losses over the records. For this last error choose **one** test per W and apply the same band sum. The exceptional powers are proper passages in the original W. One need not use the same dropped set for different W.

## 3. Neighborhoods on the same track cannot take all the tagged mass

Call a contact local if it is on the source flank within \(\lambda M\) logical steps of x, and include x itself. We claim that given any fixed loss fraction, there are fixed \(\lambda,\beta>0\) such that at least \(\beta b\) of the tagged prices in (2) have nonlocal contacts, off that loss.

Otherwise on a linear list with starts on the same flank we can require \(\lambda\to0\) and
\[
                        \sum_{v\ \rm nonlocal}|A_{xv}|=o(b).    \tag{4}
\]
By diagonally selecting the failures, take \(\lambda\) decreasing slowly enough that the at most four fresh contacts are local. Indeed increasing the radius can only help (4).

Use **new** bins of \(o(M)\) consecutive logical sites on this flank, much longer than the largest indicated radius. The number can be taken to tend to infinity arbitrarily slowly. Drop starts within the indicated radius of their boundaries, costing \(o(M)\). Include the rail sections with all actual slots. For every listed W include its whole open interior and **all** incidences to its local contacts, even those at S. Keep no other incidences of W in the bin. These systems are disjoint across bins. No open piece in the list meets another via Z, since Z is not among the local contacts. There is no visit to the other rail or the reserve.

As in [sparse linkage bins §2](sparse_linkage_bins.md#2-constructing-the-systems), omit the bounded number of expensive bins and measure the others at true rail maxima. The total excess cardinality of their end menus is \(o(M)\). For precision at fixed k use bin size \(\lceil M/k\rceil\), then let k increase slowly enough that \(k\lambda\to0\) and the free-step bound holds. Any failure of the fixed-k bound would give a linear-width bounded-step progression with g held independently. Write \(K_j\) for the actual number of prices and \(t_j\) for the rail length in a retained bin.

Thus \(\sum_j K_j=o(M)\), \(\sum_j t_j=O(M)\). Longestness for each new bin is by maximum linkage score and the omission of every bin admitting an expensive traversal. In particular every local proper passage has cost at most the actual rail distance between its contacts. All the comparisons below occur on these same bins.

Write \(a_v=|A_{xv}|\). Outside \(o(M)\) records one has \(\max_{v\ {\rm local},v\ne x}a_v=o(b)\). Otherwise take a single destination with \(a_v\ge\eta b\) per offending record for fixed \(\eta>0\). The [ordinary dense ear bound](bounded_labels_prefix.md#2-ordinary-dense-systems) with all those prices gives at most \(O_\eta(K_j)\) such starts per bin. For each such arm its price count is at least two eventually and pays a fixed fraction of its maximum, so the divided diameter argument there applies even without a unit. When a target can also serve as another start one can retain at least a quarter by coloring sites in two colors and requiring opposite prescribed colors. This proves the assertion. In particular the total at fresh contacts is \(o(b)\) outside \(o(M)\) exceptions.

## 4. Selecting two usable contacts

We summarize the localized use of [fixed fraction §§2–5](fixed_fraction_parity.md#2-cleaning-and-choosing-the-extreme-contacts). The proof uses
\[
          \text{local proper price}\le\text{physical span},       \tag{5}
\]
which holds here even at the labels in S. Use one continuous system of integer coordinates for the held lifts of the bins, in order with positive gaps. The ambient range is \(O(M)\). For any forbidden lists of \(o(M)\) signed pairs \((v,x+p)\) or \((v,x-p)\), all but \(o(M)\) records have \(o(b)\) offers hitting them by [the signature argument](originating_rail.md#3-a-small-cover-of-actual-signatures). Include the signatures for equal-span prices toward the target on S, at cost at most \(2|S|\).

Use just the local contacts in S with at least one remaining price, called candidates. On each side of x separately group them by dyadic floor of \(\min(|v-x|,b)\). Classes of size below three contribute only \(o(b)\) in total \(a_v\). At scales \(\le\gamma b\) use (5) and geometric summation, above that use the individual \(o(b)\) estimate and then take \(\gamma\) small. If there is a class of size at least three, take the three farthest members of the highest such class. There is a pair y,z in increasing distance order whose mutual proper passage has a changed price, since three pendant contacts on a tree cannot have all pair distances equal to the three gaps. Use available prices to y,z separately. By (5) and the dyadic classification the price to z is at most \(2|y-x|\). Keep all candidates up to and including z on this side with **all** their proper incidences. If there was no such class keep none on that side.

Including x, the retained set D is nontrivial by (2) and
\[
                             \sum_{v\notin D}a_v=o(b).           \tag{6}
\]
Indeed the cost beyond z was at most one further candidate in that class and the small classes beyond it. Equation (4) covers all nonlocal losses. Every represented side now has the indicated two designated transits with the farther ending at the extreme.

Let S' be the span of D and s the savings diameter with that rail segment and just this W restricted to D. The [width argument](fixed_fraction_parity.md#4-forcing-width) gives \(s\ge\xi S'\) for some absolute \(\xi>0\) outside negligible losses. We recall the two cases to identify the exact price scale used here.

* For \(S'\le\gamma b\), with sufficiently small fixed \(\gamma\), take a longest proper path from x, of length at least \(b/2\) by first hit on a maximum passage. Its other end is outside D. Drop \(D-\{x\}\) in (3). Every loss lies within \(S'\) steps of x by its approach and (5). Thus \(b/2\le C_1(\gamma b+o(b))\), impossible.
* For \(S'>\gamma b\) and \(s<\xi S'\), take a farthest extreme u and a longest proper x,u path of length \(t\ge S'/2-s\), dropping \(D-\{x,u\}\). A loss toward a label strictly between x and u is one of at most \(9s\) sites by [rail spread](rail_spread.md#counting-contacts-without-an-order-assumption) on the two x,u paths, since every resulting traversal can be used in the D hull. A loss toward the other side has distance at most \(3s/2\) from x by testing the two halves separately as in the cited width argument. Thus (3), (6) and \(a_u=o(b)\) give \(S'/2-s\le C_1(11s+o(S'))\), impossible for sufficiently small \(\xi\).

Select a maximal list of such wide records with all designated signs injective at each receiving site. Only the y,z comparisons on each represented side require this. If the list were \(o(M)\), forbid their designated signatures and repeat the construction on the other records, producing a new one. This contradicts maximality. The exceptional projections in (3) were counted just once on that contrary list, after the signatures were specified.

Now in each retained bin apply [the guarded bound](guarded_wide_returns.md#1-records-and-bound) without a cutoff. Every other contact retained is in S and no x is. Proper supports are private, and all local choices there are actual choices in this bin. Its prescribed-end maximum is at most \(t_j\). For the selected count \(m_j\) one obtains
\[
         m_j\le C_\xi \sqrt{(1+2t_j)K_j}.
\]
Summing and applying Cauchy–Schwarz gives \(o(M)\) over all bins. This contradicts the maximal list being linear. It proves the nonlocal mass assertion of §3. In particular the contrary hypothesis needed only (4) on a linear list, with no relation between b and a price cutoff.

## 5. From mass to a single common label

Use the \(\lambda,\beta\) of §3 at a smaller tolerance. Every nonlocal contact lies in H since all fresh contacts on the original bin systems are on the same flank and at uniformly sublinear distance. On each flank choose the continuous physical coordinates from its original bin lifts at maxima, minima elsewhere. These have total price \(O(M)\). Use all offers \((v,p)\) with v nonlocal and \(p\in A_{xv}\).

For each choice of at most one per record, the arms have disjoint open supports. A selection with both signs injective within labels and all loads \(o(M)\) is sublinear by [off-track concentration](signed_arm_concentration.md#2-real-arms-at-the-lowest-opening) and [the occupied rank argument](signed_occupied_rank.md#1-scope). The latter uses just the fixed macroscopic span for same-flank contacts, and the former works at these lifts by the same bill check as in [the service proof](long_private_service.md#4-simultaneous-control-of-the-actual-labels).

By [simultaneous tagged concentration](signed_arm_concentration.md#3-a-reusable-passage-from-one-chosen-price-to-every-price), at \(D=b_W\) all but \(\beta b_W/2\) of these tagged prices use a bounded list of actual labels, outside the remaining permitted losses. At least \(\beta b_W/2\) thus occur on that list. One of the labels gives (1). This use allows b to grow at completely different rates on different records. Restoring the assigned passages to that one common receiver gives the stated logical degree bound since every W is a different component. The volume bound uses one proper path of length at least \(cb_W\) in each, with disjoint interiors.

The same calculation confines **all** power offers to nonlocal destinations to a bounded list up to the allowed losses. For powers at a target on the same flank take each orientation separately before using the automatic sign test, so the target is not in the intervening rail segment. This does not assert the existence of such a power in every dense menu. In particular neither the high degree nor the physical volume estimate licenses inserting multiple passages through the common site into one traversal.
