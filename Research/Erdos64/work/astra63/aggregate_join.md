# Deleting sparse edges at small aggregate cost in a flexible pair

29 December 2026 UTC. Written extension of [the total price diameter argument](TotalGapDiameter.md) to many simultaneous paths. The optimization is over **all parity corrections at once**.

## Statement

Use the independent per-turn data of [geodesic contacts](GeodesicContacts.md), with each gap at least \(100b\), the two-path graph H on n sites with common ends, zero gap bits and total gap price at most \(nW\), \(W\ge100b\) tending to infinity. Allow the same four-port sites, distinct gap identities and genuine dyadic avoidance. Write
\[
 \lambda=\log_2 W,\qquad Y=2^{\lambda^7},\qquad \log n/\lambda^7\to\infty.
\]
Delete **any** set X of \(h\le n/Y\) edges. For every fixed \(a>0\) it is possible to delete a further \(o(n/W^a)\) edges so that every remaining degree is even. The remaining graph can be disconnected. There is no assumption about the total price of the h original deleted edges.

Equivalently any such X lies in an even subgraph of \(o(n/W^a)\) edges. No connectivity of that covering subgraph is claimed either. In particular, after deleting all gaps priced above \(WY\), an additional deletion of negligible **cardinality** suffices to restore evenness. This does not say the deleted edges together have cheap price.

The common-endpoint path order is used for evenness and the fact that any nonempty proper site set avoiding the two common ends has at least four edges leaving it. Accordingly the proof applies to an even graph of maximum degree four with these properties off two exceptional sites. One can replace 7 by any fixed exponent greater than \(6.2\) below, adjusting the asymptotic order requirement too.

## A minimum parity correction

Let \(\partial E\) denote the odd-degree sites of an edge set. Choose \(J\subseteq E(H)-X\) with \(\partial J=\partial X\), minimizing total gap and turn charge. The whole complement is available by evenness. At every site pair incident J edges, leaving exactly one unpaired at each odd site. Optimize the pairing choices too. The objective is the sum of the gap charges and the independent reference costs of these pairs of incidences.

The minimizing J is a forest. Otherwise delete the edges of one circuit. Each site it meets needs at most one new pair, at cost at most \(21b\), whereas the removed gaps cost at least \(100b\) per site. Only the prescribed odd set has to be preserved. The number of leaves is at most \(2h\), so there are at most \(2h\) branching sites.

Let Z include the two common ends, both ends of every X edge and all branching sites of J. The sites remaining on J outside Z all have J degree two and H degree four. Call their maximal consecutive runs paths P, retaining singleton runs too. Their number is \(O(h+1)\) by the degree bound and the forest property. Every such site has degree two in
\[
                             E_0=E(H)-(J\cup X),
\]
which is even. Fix one Euler tour in each of its components having an edge, and denote by \(w_i\) the reference cost of that tour. The sum of the \(w_i\) is at most \(4nW\). At any contact between a P and such a tour there is one occurrence in each. The turns used on P are just its degree-two charges. The P paths are vertex-disjoint. Write m for their total order. A failure of the assertion, increasing a if necessary, would give \(m\ge n/W^a\).

## Two comparisons

Any subpath of one P has reference length at most the reference cost of a competing trail between its ends in \(E_0\), up to \(100b\) for endpoint conventions. Indeed delete the J subpath edges and add the trail. This preserves \(\partial J\). At a site used separately by both the new trail and retained J, their own charges are compatible. At the two ends make the new turns, at cost at most \(21b\) per turn. Any remaining discarded charges help. When the two chosen contacts each have residual degree two, using the corresponding part of a tour gives exactly this comparison. We have the one-sided metric inequality and the actual closure along that tour portion and P, as in [the original metric test](GeodesicContacts.md#geodesics-in-the-compressed-graph). These are the only shortest-path properties needed.

Here is the second comparison. Cut the Euler tours of \(E_0\) into pieces of cost at most t, where \(t\ge100b\), or designate whole tours of cost at most t as pieces. These are consecutive portions using disjoint edges, including arbitrary subfamilies. A piece that meets two different P runs at their contacts is called mixed. There are at most
\[
                         O((h+1)t^2)                              \tag{3}
\]
contact occurrences on mixed pieces.

Choose a maximal list of links, at most one per piece. A link runs along that piece between two contacts in **different** runs. Require all selected ends on any one run to be separated in rank by at least \(2\lceil t\rceil\). The multigraph of selected links on the runs is a forest. If it has a circuit, including a parallel pair, take all its links. In each visited run delete the interval of J edges between the two corresponding tips and add all the chosen links. The endpoints were distinct and the parity change cancels at each. The added trails are edge-disjoint and compatible at every extra meeting by the degree bound. An endpoint site had just one residual visit, hence it is not used internally by a second link touching the same circuit. The surviving J incidences can retain their old turns except at the two attachment sites per link. The cost is at most \(t+42b\) per link even allowing for the two changed turns. Every deleted interval pays at least \(200b\lceil t\rceil\). This contradicts optimality.

By the forest bound only \(O(h+1)\) pieces were used. Every other mixed piece touches a rank within \(2\lceil t\rceil\) of some used tip, since otherwise any link across its two runs could be added. There are \(O((h+1)t)\) such ranks. A contact can lie in two pieces at a common end, and each piece uses \(O(t)\) contacts. This proves (3).

## Transferring the long-component estimate

Use the scales from [the total-bill proof](TotalGapDiameter.md#regular-blocks-and-long-components),
\[
  K=W^{a+10},\quad V=2^{\lceil\lambda^{4.1}\rceil},\quad
  J_*=\lceil\lambda^{2.1}\rceil,\quad r_j=V^{2j+1},\quad R_j=Vr_j.
\]
Write \(Q_*=r_{J_*+1}\). For any fixed C, \((h+1)Q_*^C=o(m/W^C)\), by the hypothesis on Y. In particular all additive losses polynomial in this local scale at each run end or each deleted edge are harmless. Use aligned R-blocks in rank on each run **separately**, for \(R=R_j\) or 1. Use the regularity test of the cited proof on rank intervals in that run. Irregular blocks still account for \(O(nW/K)\) sites in total at a fixed scale by the disjoint-interval charging, since the P prices sum to \(O(nW)\).

For \(w_i>VR\) cut that Euler tour into portions of price at most \(VR\), skipping a step that would overflow, and making cuts at the ends of skipped steps. This uses \(O(w_i/(VR))\) pieces and skipped steps. Count as steps individual gaps with their following turns. Omit boundary contacts and contacts incident to skipped steps in this estimate. Their number summed over tours is \(O(nW/(VR))\). By (3) the contacts in mixed pieces together affect \(O((h+1)Q_*^2)\) more blocks. Within each other piece with contacts, all of those contacts are on one run.

From one such piece take one contact from every third occupied regular block on its run. With scaled coordinates \(x,y\) divided by R, respectively on that run and along the piece, use \(N=2V\) even for a short portion. Distinct selected contacts are separated by at least R in rank. For a rank difference q their unscaled P coordinate difference lies between \(100bq\) and \(2Kq\) by regularity. The lower bound and first comparison give at least one unit spacing also on the scaled y coordinate. Closing the two portions uses at least q visits. All prices and endpoint errors are therefore exactly within the hypotheses of [the contact translation test](ContactTranslations.md) as applied in the total-bill proof, with \(A=W^{10}\) and \(100K\) there in place of its tuning parameter. No agreement of the run orders across different pieces is required. Since \(\log N>\lambda^{4.1}\), at most \(O(V/W^c)\) blocks per piece are touched for **each fixed** c. We get, summing,
\[
  \#\{\text{regular blocks hit by long components}\}
      =O(nW^{1-c}/R)+O((h+1)Q_*^2).                              \tag{4}
\]

There is a second use of (3). At once discard from all block tests every contact of a component of price at most \(Q_*\) that meets more than one run. This costs \(O((h+1)Q_*^2)\) contacts. Discard likewise contacts of the components of that size touching Z, at cost \(O((h+1)Q_*)\). This discard means declaring any block meeting such a contact dirty. It does not mean erasing a physical edge and keeping an old full-degree conclusion. For a larger component, (4) already covers its contacts in all the tests. A remaining eligible contact at scale \(R_j\) is on a tour of cost at most \(r_{j+1}\) with all its contacts on **one** run, with no visit to Z.

## Finding a single obstruction

We spell out how to use [the remaining proof](TotalGapDiameter.md#nested-eligibility-and-charge-densities); in particular it need not give a dense geodesic in one run as a fraction of the whole order.

1. Use the block exclusions just proved along with the same total-charge bound \(KR_j\), full blocks and doubled margins. Exclude also every block within \(2Q_*\) sites of any end of its own run. Summed losses in sites are \(o(m)\) over all levels, by (4) with \(c>a+5\) and the polynomial allowances. A component of price at most \(Q_*\) not ignored above has all its contacts on its run within \(2w_i\) ranks of a single fixed representative by the first comparison. Assign only such components in the measure. At rank scale one, all but \(o(m)\) contacts are on these components with price at most V. Each counts for at least a unit on its full tour. Thus the nested short-charge measures start with total at least \(m/2\) and end below \(4nW\).
2. The [concavity and coarsening argument](TotalGapDiameter.md#finding-uniformly-distributed-short-charges) sums unchanged on the disjoint ordered sets, padding each separately by zeros. The nonempty eligible blocks still occupy at most m ranks. Each selected medium component touches an admissible block, hence has its representative inside the enlarged eligibility set at the next level on that run. At a single level we have total medium cost \(o(S)\) relative to the short sum S, and asymptotically uniform short charges within the blocks carrying all but \(o(S)\) charge. The [insertion comparison](TotalGapDiameter.md#paying-for-overlaps-without-a-maximum-gap) applies to whole actual residual tours along one run, with all their edge identities preserved. Consequently there is one admissible block satisfying (2) and (3) of that proof. Its medium components have only \(o(R)\) overlap with it in rank.

3. If two cuts in this block were uncovered by the spans of the residual tours meeting the block, take the nonempty intervening interval and all residual components touching it. No such component meets Z or a different run. Every site on the interval has J degree two. A site off the interval in one of those components cannot have a J edge: it is outside Z and a J site there would be another contact on a run. There is no X endpoint in the set either. Hence the only two edges leaving it in the **original H** are the two J edges of this run at the cuts, contradicting the four-edge test. This is why a single-run condition for the touched components was needed even when their prices are modest.
4. The [three strands](LargeDiameter.md#three-paths-through-the-chain) on this run now use private and complementary turns exactly as before. The lower charge and rank-distribution tests of [the last step](TotalGapDiameter.md#retaining-enough-visits-in-three-strands) give a true dyadic on that one support. All the other runs have served only for estimates. This is the contradiction proving the assertion.

This gives a way to avoid a prescribed sparse set of expensive edges while preserving almost all sites and evenness. It does not establish one large remaining component, the old four-edge cut test after the deletion or a bound on the maximum price by a constant. Those would be additional claims.
## Checks

[Finite tests](check_aggregate_join.py) enumerate parity corrections for up to three deleted edges in the common-endpoint model through six sites, with fixed random gap prices per order and constant turn charge. They compare residual and removed-forest distances, including the forest condition. A separate ledger checks the cost sign on projected circuits at separated ranks. [Receipt](check_aggregate_join.txt). The large-scale distribution and realization arguments use the written proofs.
