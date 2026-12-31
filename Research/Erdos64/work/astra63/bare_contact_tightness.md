# Boundedly many receivers capture the bare stations as well

31 December 2026 UTC. Written extension under the same comparison as [occupied tightness](occupied_tightness.md). The key extra issue is obtaining an actual independent run while preserving many stations, even when the original links are single bare edges. The terminals remain those of the original opening. We do not ask for the width of the menu of cycles centered at a different marker.

## 1. Result

Take an ordinary derivation strictly below the one-defect minimum N. Write M for the greatest opened logical circumference and w for longest consecutive interval width in the starting menu. Suppose \(M\to\infty,\ w=o(M)\). In a rigid opening with 3-connected completion R and marker e, take a simple logical terminal path L having \(n=\Theta(M)\) sites. At different sites x of L take one bare edge each, not an L step, to a label y in a set of \(h=o(n)\) actual sites disjoint from the starts. Labels may be on L or off it. We use no incidence bound.

If each receiving load is \(o(n)\) uniformly, **the total number of stations is \(o(n)\)**. In particular given any fixed \(\epsilon>0\), a bounded list of labels captures all but \(\epsilon n\) stations for all sufficiently large n, by deleting a slowly diverging number of highest-load labels in a contrary sequence. This combines directly with the analogous conclusions for nonbare edges in [off-path](offpath_tightness.md) and [occupied](occupied_tightness.md) tightness.

We will argue by contradiction from linear total size. Here and throughout n denotes the original scale even if new logical paths have different lengths. All references to prices use actual realizations of slots. Any simple logical path has \(O(n)\) edges, and aside from at most an absolute constant of slots all its nonbare slots have summed true maxima \(O(w)\), by [width rank §§2,5](width_rank_budget.md). Every terminal template in this opening lifts with the same earlier choices available in the starting menu.

### Two rules for independent intervals

A reserve is one particular nonbare slot of maximum tending to infinity. It provides a consecutive run of diverging width by [linear consecutive prices](linear_consecutive.md). It need not be cheap. It is reserved only on paths traversing that entire slot, independently of the choices under test.

* Suppose that for arbitrarily large fixed k we have \(\Omega(k)\) independent local menus on a terminal path, with cardinalities at least \(c n/k\), for fixed positive coefficients independent of k. Use actual local traversals, counting each edge once and concatenating every combination with fixed portions. This is impossible if there is a reserve in the fixed exterior. Indeed as in [occupied tightness §1](occupied_tightness.md#1-statement-and-the-independent-menu-test), discard the bounded number of local menus which can use a slot of maximum above w. Hold those portions at fixed choices. The remaining maxima sum to \(O(n)\) by simultaneous choice. After omitting a further half at most, keep \(\Omega(k)\) with maximum \(O(n/k)\). Their summed excess cardinality is \(\Omega(n)\). [Free-step interpolation](free_step_interpolation.md#1-finite-statement) gives a progression of width \(\Omega(n)\) and bounded step for sufficiently large fixed k. The consecutive reserve supplies all missing residues, impossible. No gcd test on these local systems is needed. With a unit change in each local menu the same prohibition holds **without** an exterior reserve by [uneven addition](uneven_sumsets.md#an-uneven-sumset-test).
* If a fixed nonbare slot anywhere on a terminal path is available and a linear number of diffuse bare starts lie on that path with their labels off it, use [bare off-path bookends](bare_bookend_stations.md#1-the-path-test). Split at that slot and at the boundedly many other slots above w. A linear number of starts remain on one segment of fixed physical length \(O(n)\), and the slot supplies the exterior unit. Thus there are only \(o(n)\) such starts. This second rule requires just a unit, even when the slot is not a reserve. All station edges must be unused on this new path; this is automatic with their labels off it.


## 2. Putting a reserve on a station-rich terminal path

Take a nonbare slot g of diverging maximum, disjoint from e. Such slots exist. For each fixed J the [marked slot estimate](marked_slot_loss.md#fixed-interval-data-on-a-partial-logical-region) after omitting all edges with maxima above J and marking their ends and the two marker ends forces \(\Omega_J(n)\) such edges. All retained slots are bounded at J, so its large-slot condition is vacuous; all unmarked stars are retained. At most four eligible edges can touch the marker poles since they have logical degree three. Take J tending to infinity slowly.

We claim that on some genuine terminal route through g we can preserve \(\Omega(n)\) of the original station sites. If L uses g this is immediate. Otherwise assign weight one on the forward L edge after each original station (except possibly the last), zero elsewhere. For any two disjoint tracks in \(R-\{e,g\}\) between the e ends and g ends in either pairing, restoring g gives a terminal path. If the maximum weight t on such linkages were \(o(n)\) along a subsequence, each open circuit in \(R-\{e,g\}\) would contain at most \(7t\) of these weighted edges by [the weighted two-path theorem](two_track_circumference.md). Thus any off-L resource after dropping e and g has its contact ranks within \(o(n)\) of one another, where ranks count the original stations up through each L site. Indeed any passage between two distinct contacts closes with the intervening L section.

Here is the tiling detail used also below. At fixed k choose k separated bands of ranks each containing \(\Omega(n/k)\) stations. Put their boundaries inside trimmed margins of ranks, of lengths themselves \(\Omega(n/k)\), arranging that the rail sites at ranks within the largest contact span plus two of any boundary number \(o(n)\). Such boundaries exist by averaging. Each site belongs to only \(o(n)\) of the candidate collars over the \(\Omega(n/k)\) possible boundary ranks. Ranks at a station jump by one. There are \(O(n)\) sites overall. Keep each band with the L steps there and all whole resources having all contacts there, assigning any ambiguity once. Restore actual slots. Apart from endpoints of e,g, only those collars can have lost degree. Every retained internal vertex of an off-rail component retains its full star. Thus the number of deficient sites is \(o(n)\) per band for fixed k, and its terminal maximum is at least a fixed multiple of \(n/k\) by the old path.

By [ordinary counting](linear_terminal_unbounded.md#1-statement) and [the unit test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), each band has \(\Omega(n/k)\) actual prices and a unit change. The constants are independent of fixed k. These tests are on genuine physical subgraphs; all passages project through whole slots. The disjoint systems substitute independently on L, contradicting the no-reserve version of the first rule in §1. This proves the claim.

On this new route, still called L, at most \(2h\) of the old station edges can be route edges. Keep the retained starts and drop these exceptions. The loads are still uniformly sublinear. The second rule of §1 gives only \(o(n)\) off-path destinations counted with their assignments. Thus we have a linear list of actual chords with both ends retained. We keep g in this reference as a reserve.

## 3. Two common tests on ordered axes

For the rest of the proof, assign station tips on one oriented rail X and their destinations on a disjoint rail Y. For a list of size m the rank on X counts stations up through the current site, and the rank on Y counts records up through the current site, with each site carrying its full load. The X jumps are at most one and the Y jumps are \(o(m)\) for a linear list. We call the ranks aligned if the two ranks of each record differ by \(o(m)\) uniformly. A fixed positive fractional rank interval then carries its length in records up to \(o(m)\) error, even requiring both ranks there.


We will use the following two field tests whenever an actual terminal route, with a reserve retained, skips the stated portions. The station edges in use are direct logical edges. A particular one used as a pivot is omitted as a candidate, losing also all records at its label when necessary, a loss \(o(n)\).

1. Keeping a linear number of stations while skipping their labels is impossible by the second rule of §1. The X and Y orders need not be aligned.
2. On aligned lists, skipping a whole fixed positive fractional interval of X ranks while retaining the matching Y section straight is also impossible. Use the middle part of the interval, splitting it into k equal rank ranges for any fixed k. In each, take one guard record with both ranks in the first quarter and all records with both ranks in the last half. From the earlier Y end of the range go to the guard label, use its edge to X, then use any crossing from the first X tip to the last Y tip in the later group, with straight flanks. Read backwards if appropriate. There are \(\Omega(n/k)\) different prices by [the equal-price crossing count](power_rail_count.md#1-statement-and-the-only-pair-test), as the rungs are single edges with distinct X ends. The choices are independent on disjoint rail portions. Use the first rule of §1.

In these tests the new route skips the indicated **whole** rail portions, and any new open connectors avoid them. The tested labels are actual sites, never additional copies. In particular no arm into an occupied label is installed through a second visit.

## 4. No linear diffuse bank across a reserve

Suppose a linear number of records straddle g. Keep one direction of assignments, orient the two flanks X and Y from e toward g, and let m be the remaining count. Order the records by X. Their ranks on Y, breaking ties in increasing X order, form a permutation \(\pi\) of \(1,\ldots,m\).

For each inversion \(i<j,\ \pi_i>\pi_j\), use the two chords to exchange exits of X,Y, retaining g. The skipped intervals have endpoints \(x_i,x_j\) and \(y_j,y_i\), respectively. If the second rank gap exceeded the first by a fixed positive fraction of m, a linear number of records would have their labels strictly skipped and starts retained. Here we lose at most two endpoint loads and boundedly many starts. The first test of §3 prohibits this. Uniformly,
\[
                   \pi_i-\pi_j\le j-i+o(m)\quad\text{on inversions}.       \tag{1}
\]

For every permutation the sum of the two kinds of gaps on its inversions is the same:
\[
              \sum_{\rm inv}(j-i)=\sum_{\rm inv}(\pi_i-\pi_j)
                                  =\tfrac12\sum_i(i-\pi_i)^2 .
\]
Indeed the coefficient of i in the first sum is the number of earlier larger values minus the number of later smaller values, namely \(i-\pi_i\). Apply the result to the inverse permutation as well. Thus (1) gives
\[
                     \sum_{\rm inv}|i+\pi_i-j-\pi_j|=o(m^3).
\]
There are two alternatives up to subsequences.

* With \(o(m^2)\) inversions, all but \(o(m)\) positions satisfy \(|i-\pi_i|=o(m)\), by the sum of squared displacements. Keep these; the ranks are aligned even at ties.
* With \(\Omega(m^2)\) inversions, there is a linear sublist on which all \(i+\pi_i\) lie in an interval of length \(o(m)\), by keeping close inversion pairs and taking a vertex of linear degree. On this sublist reverse Y. The new ranks align: inversion of the required order against any given record is possible only at X-rank distance \(o(m)\) in the old list. Restoring actual ties changes ranks by \(o(m)\).

In each alternative use the new m and the new ranks. The directions of the arms are still from X to Y. The following two cases differ because a reversal of the Y orientation changes which ports must be matched.


### Both rails still directed from e toward g

A resource is now a nonrail edge other than the two marks, or a component off both rails with all its contact edges. Every resource has rank span \(o(m)\) uniformly. A long same-rail passage skips one of the two portions in §3 and preserves g. For a cross connection whose endpoint ranks differ by at least a fixed fraction of m, take a record near the midpoint of the gap in both ranks. The connection and that rung are strictly inverted, so can be used together in disjoint paths between the two marks. The omitted X and Y gaps are on opposite sides of this middle rank, up to the rank error. A linear number of skipped labels therefore have retained starts. This is again impossible by §3.

Divide the rank range into k successive rectangles with both rails in a common range, using k fixed before n grows. The [local ordinary count](occupied_tightness.md#4-a-local-through-menu-is-large) gives \(\Omega(m/k)\) distinct through totals per rectangle, with an absolute coefficient. Indeed the sole assumptions for that count were the 3-connected completion, sublinear rank spans of resources, alignment of the records, \(o(m)\) labels and maximum load \(o(m)\), and the available powers at the designated direct rungs. Bare price one satisfies the same sign-injectivity and pair tests. No unit on a rung is needed in §4 of that argument. The local linkages concatenate in either pairing, preserving g as an actual independent reserve. Apply §1 for the contradiction.

### Y now directed from g toward e

Here the left-to-right directions along X,Y coincide with the order on the original terminal route L. Any resource touching the central third of the rank range has rank span \(o(m)\) uniformly. A same-side connection spanning many ranks is impossible as before. If a cross connection has a contact in the central third and is far in rank from the other end, there is room **outside** its two endpoint ranks on at least one side for a fixed positive fractional interval. Use a station in this room as the other crossing. The two are inverted in the original directions from e toward g. Thus they can exchange the two continuations while keeping g. In the working directions the omitted gaps on both axes now start at approximately the same exterior rank and reach the two different contact ranks. Between those two ranks, trimming ends, one axis is skipped and the other retained straight. This is impossible by §3. This argument applies to each contact paired with the nominated central one.

In fact every slot of a resource meeting the central third, and every rail edge well inside that third, must be bare. To check the resource assertion, any specified edge in it occurs on a proper passage. For a direct edge this is immediate. The graph \(R-e\) is 2-connected; in it any edge off L is on an ear with two distinct L contacts, by disjoint approaches to L from its ends, with a trivial approach at an existing contact. These contacts are in the same resource. They have central ranks up to \(o(m)\) error.

If a cross connection at such ranks uses a nonbare slot, take it alone to bypass g. This gives a terminal path from the X first end to the Y **last** end. A linear number of earlier X starts remain while their Y labels are now skipped. This contradicts §1 since we have a unit from the nonbare slot. If the activation is in a same-side passage, combine that passage with a single station crossing at later ranks for an X passage, or at earlier ranks for a Y passage. Use e.g. ranks near \(5m/6\) or \(m/6\), respectively. The same contradiction holds on starts from the first twelfth. A nonbare rail edge there is used in the same manner. All the indicated passages leave the first-twelfth X starts and omit their Y labels. Unlike the tests preserving g, these need only one unit on the new route.


Choose an interval of ranks of length at least \(m/20\) well within the central third, with both boundary collars containing \(o(n)\) rail sites. This uses §2's averaging, now with the collar width larger than the maximal indicated resource span **and** the maximal rank jump, both \(o(m)\). Retain the two rail segments and every entire resource whose contacts are there. All their slots are bare. Only the collar sites can have lost R incidences. Apply [embedded loss](embedded_loss.md) with those sites marked. The genuine bare subgraph is of order \(o(n)\), impossible since the X interval contains linearly many stations. This finishes both cases of §4.

## 5. A linear bank on just one side of the reserve

We may now suppose a linear bank has both ends on the same flank of g. Orient the reference so this is the part **before** g. If a linear sublist has uniformly sublinear spans in logical steps, apply the short-span test below.

Split at the boundedly many slots above w (and at g), discarding starts whose chord straddles such a split. They number \(o(n)\) by the span bound. In fixed physical coordinates all remaining spans are still \(o(n)\), by [width rank](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). Split into bins of \(B=o(n)\) physical sites, B tending to infinity much faster than the maximum span. A random shift discards \(o(n)\) starts whose chord leaves its bin. Within each bin use only original straight steps at their fixed prices and the kept chords. [Short changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) give excess cardinality linear in its starts after separating the two directions. A chord cannot have price equal to its span, since the skeleton is simple. The bin diameters are at most B. The sum of excesses is \(\Omega(n)\), and the number of bins is \(O(n/B)\). By [free-step interpolation](free_step_interpolation.md#1-finite-statement) this gives a linear-width progression of bounded step, impossible with the exterior reserve g.

Thus by diagonalization and a fixed partition, keep linearly many records whose starts and labels occupy two separated intervals, each on the given flank. We may have the earlier interval on the **label** side. To specify orientation, denote by X the portion ending on the station side and Y the portion ending on the label side of a cut edge h' strictly between the two intervals. These are the two pieces of the original flank after removing that edge. Orient each toward the cut. One of the two starts at e and one at g. Denote the other flank after g by Z', oriented from g to e. Thus in L we have either
\[
                   X,\ h',\ \overleftarrow Y,\ g,\ Z'
       \qquad\text{or}\qquad
                   Y,\ h',\ \overleftarrow X,\ g,\ Z' .
\]
The symbols X,Y always distinguish stations from labels, not earlier from later. We may take h' disjoint from both marks. All statements in §§5–7 use actual resources off **L**: direct chords or whole off-L components with incidences, omitting e.


Whichever order holds, taking any one designated chord gives a terminal path retaining the two **prefixes in these orientations**, and retaining g. Hence \(r_X(x)-r_Y(y_x)\le o(m)\) uniformly by the first test of §3. The [sum of ranks argument](occupied_tightness.md#2-two-rails-and-approximate-agreement-of-ranks) gives alignment after \(o(m)\) omissions, keeping m for the new linear size.

The ranks within any one resource on \(X\cup Y\), ignoring its \(Z'\) contacts, have span \(o(m)\). For a same-rail passage skipping a large rank interval this is §3, using g. For a cross passage with widely separated ranks, use it alone instead of h' and the two tails: the X and Y prefixes are kept and g is untouched. On the interval of ranks between the two endpoints, one of X,Y has been skipped and the other retained straight. Apply §3. This proves the claim even for components with additional contacts on \(Z'\).

## 6. A uniform bound at the central contacts

All slots in resources meeting a central X or Y site (rank between \(m/3\) and \(2m/3\)) have bounded true maximum, and so do the rail steps strictly inside this rank region. Suppose instead that some such slots have diverging maxima. In a resource we can take a proper passage containing that slot with one end at the central contact. Indeed take a passage through the slot as in §4. If it does not use that contact, join it to the open part of this passage through the connected interior at a first hit. Continue in the direction of the given slot. This is a proper passage and uses the slot in full. Call that slot the new reserve.

If both ends are on \(X\cup Y\), they are at central ranks up to \(o(m)\). Replace the intervening portion of L, keeping the rest fixed. All records in the first twelfth of ranks have their two ends on opposite sides of the new reserve in this new terminal path. The result of §4 applied to this path gives a contradiction. The same reasoning covers a new reserve on one rail itself. The new reference has \(\Theta(M)\) logical sites by the retained starts and [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw).

If the other end is on \(Z'\), replace that L interval, omitting g. In the first order of §5 all X stations in the first twelfth remain and their Y labels are omitted. In the second order all Y labels in the first twelfth remain on a straight retained Y portion and the corresponding X interval is free. Apply §3 in either case, using the **new** reserve. If the second order is used, the detours insert the omitted station segments strictly inside that first-twelfth range and therefore meet the new connection nowhere. The new reserve was assumed to have diverging maximum exactly for the test needing the arbitrary bounded step. This proves a fixed bound J for all the slots indicated in this section.

## 7. Exits from the central contacts to the other flank

Unlike §4, there may be real exits from central parts of X,Y into \(Z'\), which is why local 3-connectivity across h' was not assumed. We will use many such exits. All rank bands below are strictly inside the central third.

First there is an order restriction. Suppose two vertex-disjoint proper paths from sites of the same rail, X or Y, into \(Z'\) have their two starts separated by a fixed positive fraction of m in rank. In the actual order along L, their two Z' endpoints cannot be in **the same order** as their starts. If \(a<b\) are starts and \(c<d\) the corresponding endpoints, \(a<b<g<c<d\) in this traversal of L. The central reversal using the two paths goes from a to c, backward on L through g to b, and from b to d. It skips the whole interval between a and b. On the other rail X or Y the corresponding rank interval is still held, possibly in reverse. Both connectors are proper off L, and g remains independent. Thus §3 is contradicted. The prohibition holds for any two such paths, with arbitrary individual prices.


Fix k large. Take k bands of ranks, each of length at least \(m/(30k)\) and separated by at least this amount, inside the central third. Take both boundaries of each as in §4 with collars of logical size \(o(n)\) on the two rails, paying for the largest resource span **on X,Y** and for the largest single rank jump. This is possible by allowing a margin of \(m/(100k)\) for each choice and using k fixed. Denote the two rail segments in a band together by D.

We claim that each D admits \(\Omega(n/k)\) vertex-disjoint proper paths to \(Z'\), with a coefficient independent of k. Retain D and all resources that meet D and have **all** their X,Y contacts in D. Include each actual incident \(Z'\) site for these resources, but no \(Z'\) rail steps. This graph has only slots of bounded maximum at most J by §6. The only lost R incidences outside \(Z'\) are at the boundary collars on D: a resource meeting both D and X or Y outside D has all its D contacts in the collars, and is omitted whole.

Take a minimum vertex separator S between D and the \(Z'\) sites in the retained graph, allowing deletions on either side. Keep the components after deletion meeting \(D-S\), and restore S with the edges into these components. Any vertex retained outside S and the collars has its entire R star: no remaining component on this side meets \(Z'\). In particular every unmarked set has the three-neighbor property by R. These are original logical edges with genuine slots of maximum at most J in the actual graph strictly below N. Applying [marked slot loss](marked_slot_loss.md) with S and the collars marked, the number of retained vertices is at most
\[
                          C_J(1+|S|+o(n)).
\]
Yet D alone has \(\Omega(m/k)\) sites and is retained. Thus \(|S|\ge c_J n/k\) for all sufficiently large n for fixed k, where \(c_J>0\) is independent of k. By vertex Menger take this many disjoint paths, trimming each to its last D site and first \(Z'\) site. They are proper off L. In particular no disjointness of the *resources* containing these paths is required within a band.

Keep the larger family according as the D sites are on X or Y, and retain a common choice on at least half the bands. Use V for that rail. The open paths in different retained bands are disjoint, since a component used for one has all its X,Y contacts there. By the order restriction the \(Z'\) ranges of the retained families are ordered (allowing reversal of one rail) and have disjoint interiors. They may touch at a common extreme when the two paths to that extreme meet there. Drop just the first and last member in \(Z'\) order per band for strict separation. The count per band is still at least \(c_J n/(3k)\) for large n. In what follows orient V and \(Z'\) so the bands occur in the same order on both.


## 8. A single chord makes the entire supply usable

Take one of the original station chords with both ranks near \(m/12\). Replacing its interval on L skips **both** central rail portions, regardless of the order in §5, and keeps g and the entire \(Z'\) flank. From now on we may use the selected V portions for detours on \(Z'\).

Pair successive retained bands. Use the first in each pair for just one guard crossing. In the second, our paths between V and \(Z'\) are a matching of rungs in the two rail ranges, with **arbitrary order and prices inside that band**. Fix actual realizations of the rails and the rungs. We use [unpriced rail counting](unpriced_rail_count.md#1-statement) on these families, with its auxiliary bill measured between the two V ends. In detail, let \(s_i\) count the second-band rungs, and let \(U_i\) be the greatest summed rung cost of a simple traversal between the two V ends in this system. The number of simple passage prices from the first V end to the last \(Z'\) end is at least
\[
                      10^{-64}s_i/(1+U_i/s_i)^2 .                \tag{3}
\]
We have \(\sum U_i=O(n)\). Indeed take maximizing V-end paths in all the second bands, joining along V in order. The \(Z'\) ranges are disjoint, and all the rung open supports are disjoint as logical paths and in their true expansions. These substitutions make a single simple logical path. By [width rank](width_rank_budget.md) it has \(O(n)\) bare steps; the nonbare steps on the rungs have maximum at most J by §6. This pays their bill without any restriction on the slots of the intervening rail. A simple traversal in this fixed union of realized passages uses whole slots, since different logical edges have no shared internal sites.

Hence in \(\Omega(k)\) of these pairs \(U_i=O(n/k)\). As \(s_i\ge c_J n/(3k)\), the lower bound in (3) is \(\Omega(n/k)\) for all those pairs with a coefficient independent of k. Detour on \(Z'\) from the earlier guard, along V up to the second band, then through any one of the counted crossings and along \(Z'\) as required. Read a whole detour backwards when necessary. Successive pairs have disjoint footprints and supports. Every such choice leaves the selected station chord in place, and g is still available to supply its independent run. The first rule of §1 is contradicted.

This completes the one-sided case, and hence the proof of §1. The only use of a marked-slot order bound with an unspecified threshold J was **after** excluding any diverging slot at the central contacts. Neither an exceptional set of bounded degree in the whole opening nor a predetermined order for the final crossing bill has been assumed.


[Finite checks](check_bare_contact_tightness.py) and [receipt](check_bare_contact_tightness.txt) test both gap sums for permutations through eight letters and verify representative exchange, skipped-axis, reserve and detour layouts. These do not substitute for the analytic, selection or comparison arguments.
