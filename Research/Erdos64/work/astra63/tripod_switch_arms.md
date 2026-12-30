# True two-unit switches at bounded bare tripods

30 December 2026 UTC. This extends the bank construction of [Vivian 541](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b1b33a6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-541.md) to the second case of [bounded crossing tripods](bounded_crossing_tripods.md). The arithmetic uses [directional projection](directional_projection.md) and the first cut uses [signed tripods](SignedTripodSaving.md). In particular the short arm does not have to belong to the first pair of heavily used bins.

## 1. Results

Take a qualified logical opening and its rim C as in [crossing arms](crossing_switch_arms.md). Use \(m=|C|=\Theta(M)\). Take \(\Omega(M)\) pairwise vertex-disjoint **bare tripods**, with three different logical feet on C, all other sites off C, bounded arm lengths and at least one arm a single edge. Two specified feet per tripod have shorter cyclic logical distance at least \(\epsilon M\) for a fixed \(\epsilon>0\).

Then one rim arc admits \(\Omega(M)\) disjoint switch steps in order, each with two actual choices differing by two. The entire midpoint axis has length \(O(M)\). There is also a linear set of reserved tripods with a tip on that arc at a step boundary. Each reserved tripod can reach another arc without using the interiors of the switch steps. These conclusions refer to one open bank and do not promise a simultaneous return on the other rail.

Suppose, in addition, that one foot of each tripod is within fixed rim distance r of a designated start of [Section 1 of crossing arms](crossing_switch_arms.md#1-statement). In particular the corresponding arm to an actual occupied label has bounded **logical** length, arbitrary slot prices and the prescribed privacy off the sparse label set. Then this many tripods are impossible. The nearby foot need not be at the one-unit arm or at the isolated side of the construction.

The first conclusion uses only a physical realization of the rim of length \(O(M)\), the tripods and physical dyadic avoidance. In both cases take all rim slots at their minima. No assertion is made about an arbitrary bare single passage of nonunit length without the third foot.

## 2. Preparation

Pass to fixed arm lengths and contact roles and to a subsequence as needed. Split C into a bounded number of vertex intervals shorter than \(\epsilon M/4\). On a positive fraction the same roles are in the same intervals. There is an interval U containing exactly one of the three feet, and the other two are on its complementary arc V. Call U the bank side. For an application with no assigned arms take the label set empty and omit all conditions on the arms.

In the marked case make the same bounded thinnings as in [private continuations](crossing_switch_arms.md#3-private-continuations-and-the-choice-of-rail). Keep distinct starts, with disjoint stubs on C from the start to the assigned foot, of bounded **full** cost by clipping. They remain on the correct side and miss all label sites. Drop tripods whose feet are in the label set and ensure no arm can hit another index's tripod. This costs only bounded factors besides \(o(M)\) losses and an arbitrarily small fixed loss for the stub prices. An arm and its own tripod can meet. Keep the case with the labels all on U or the case with the labels all on V.

In what follows a fixed bin partition of the rim at size B consists of disjoint path intervals of at most B physical sites in the chosen realization, cutting at logical boundaries and skipping an edge if its inclusion would overflow. Always split at label sites, omitting those sites. There are \(O(1+M/B)+o(M)\) bins at fixed B. A fixed-width footprint on a side means a closed interval on the side of bounded physical length. When the footprints are pairwise disjoint, the ones cut at bin boundaries cost \(O(1+M/B)+o(M)\) in number. This also applies to the bounded stubs, even as a separate list from all other footprints.

## 3. Producing stations

We make a linear number of stations. At each there is a baseline crossing from one distinguished contact on a primary rail X to one on another rail Z, with price p. Here one of X,Z is U and the other is V. A station has a bounded closed interval on X containing that contact. An approach from Z through the contact toward the left end of this interval has a fixed bounded menu \(S_-\) of changes from its baseline, and similarly \(S_+\) toward the right end. These approaches are genuine simple paths. Station intervals are disjoint. Internal auxiliary parts used away from these two rails are private. When two contacts are on V we spell out the additional bin restrictions permitting these assertions. Write a,b for arm costs of the first two roles and c for the third. In both cases
\[
             p=a+c,\qquad g=\gcd(a,b),\qquad
        \gcd(S_-\cup S_+)>0,\quad
        \gcd(S_-\cup S_+)\mid 2g,\quad \gcd(p,g)=1.             \tag{1}
\]
The last condition holds because one of a,b,c is one.

### Two close feet on V

Suppose a positive fraction have their two V feet within bounded physical distance. Keep these, fixing their order and distance d by thinning. Call the first foot s of arm length a, the second t of length b and the U foot z of length c. Use \(X=V\), \(Z=U\). The intervals \([s,t]\) can be made disjoint by a bounded factor since contacts are distinct. Take groups of three successive such records, retaining linearly many with bounded total V span by the summed rail length. The middle tripod supplies the baseline crossing z to s. Use as station interval the hull of all three V intervals.

The other two records allow a local detour in \([s,t]\) of gain \(\delta=a+b-d\) on either outgoing side. At the central record one may arrive via t instead, giving change \(b-a+d\) toward the left and \(b-a-d\) toward the right. Thus take
\[
       S_-=\{0,\delta,b-a+d\},\qquad S_+=\{0,\delta,b-a-d\}.
\]
The common divisor divides both \(2b\) and \(2a\) by adding or subtracting \(\delta\), proving (1). Only one local choice is ever needed at this station. The unused U feet of the flanks are not visited.

### Three separate bins

Otherwise the two V feet have uniformly growing physical separation on a linear subfamily, by discarding a vanishing fraction along a slow diagonal. Cut at a fixed sufficiently large \(B_0\). Every record has three distinct bins. For any fixed sufficiently large integer m, the records having no pair of bins of multiplicity at least m cost at most
\[
             O((1+M/B_0+o(M))\, B_0(B_0/m)^{-.001})
\]
by [signed tripods](SignedTripodSaving.md#statement) applied to just these records, allowing multiplicity m. The logarithm condition holds for sufficiently large fixed \(B_0\). Choose m large depending only on the arm bound, then \(B_0\) so large as to retain positive density. Assign one repeated pair to each remaining record and fix the two roles by retaining a third. Use the whole original list for the multiplicity at each such pair. If the two contacts in V can exchange their order between bins, their order was fixed in advance, and the bins are disjoint intervals, so the same pair of bins can have different roles only if one considers different fixed role pairs. Of the three role pairs at any m-fold bin pair one has multiplicity at least \(m/3\). Equivalently from the outset discard the subfamily whose **three role-specific** multiplicities are all below \(m/3\), which also has unordered pair multiplicity at most m. This last convention lets every assigned pair keep its stated roles on at least \(m/3\) original records.

Choose disjoint such bin pairs greedily. Each choice blocks at most \(2B_0\) of the assigned records since the contacts are different. Orient the naming so that if U occurs in this pair it is X, otherwise U will be Z. Call the two bins' roles X and Y', the remaining role Z, of arm lengths a,b,c in order. In particular Y' is always on V. Within each selected pair find five tripods in common order on X and Y' after possibly reversing the Y' bin. Require all X coordinates equal modulo \(2(a+b)\), and all Y' coordinates likewise, using separate residues. This costs only the fixed factor \((2(a+b))^2\) before the increasing or decreasing subsequence test, and m was chosen large enough. Let j be the middle record.

The baseline crossing joins \(Z_j\) to \(X_j\). The X interval is the hull of the five X tips. For two of the records \(i<k<j\) define
\[
               F_{ik}=2(a+b)+d_{Y'}(i,k)-d_X(i,k),
\]
and similarly for the other pairs, using the nonnegative physical gaps. To reach the left end via \(X_i\), besides the baseline use the following options.

* Arrive via \(Y'_j\), go back to \(Y'_i\), then cross to \(X_i\).
* Arrive via \(Y'_j\), go back to \(Y'_k\), cross there to \(X_k\) and proceed toward \(X_i\).
* Arrive via \(X_j\), go back to \(X_k\), then use the two crossings at k and i with the Y' turn between them.

The four changes are
\[
                        0,\quad F_{ij}-2a,\quad F_{kj}-2a,\quad F_{ik}.
\]
They are actual alternatives, each using at most one turn in each tripod. The first nonzero displayed formula minus the second, subtracted from \(F_{ik}\), gives \(2(a+b)\). Also \(F_{ij}\) is zero modulo \(2(a+b)\) by the residue test. Thus the common divisor divides \(2g\). Use the reflected calculation toward the right. All costs in a station are bounded by a constant depending on \(B_0\). Keep common change menus by finite pigeonhole.

Only the **central** record uses its Z foot in the station. Although Y' is physically on the same rim side V as one of X,Z, we ensure its auxiliary interval is disjoint from every bin used for the V turns in the next step. Already the Y' intervals are disjoint from one another and all chosen first-pair X intervals. Each belongs to the same V side as the other V foot of the central record but at a distance tending to infinity from that foot.


## 4. A second bin scale

Partition U,V at a much larger fixed \(B_1\), after the station parameters are fixed. Retain stations with their X interval in a single X bin, their Z tip in a Z bin, and their auxiliary Y' interval, if present, in a single V bin. Lose at most \(O(1+M/B_1)+o(M)\) by the disjoint intervals. In the marked case retain also the bounded stub at the central record within the same bin as its corresponding foot. Whenever the stub is on U it can be included in a slightly enlarged station footprint there. Thin at a bounded factor, before this partition if necessary, so no central stub meets any other station interval or auxiliary interval. Indeed the number met by one stub is bounded by its fixed length and the disjointness within each of the two interval lists. This step and the earlier thinnings only cost constants fixed before choosing \(B_1\).

In the three-separate-bin case, the auxiliary V bin differs from the V bin of the central crossing for \(B_1\) fixed and M large. Independently color V bins red or blue, retaining a station if its crossing bin is red and its auxiliary bin blue. This preserves a positive fraction. Thus all auxiliary turns lie outside the bins used as primary rails. When two auxiliary intervals belong to one blue bin they are already disjoint. No auxiliary interval is needed on U. In the close case no bin coloring is needed.

Retain one station per occupied pair of primary bins for the count. In any simple physical cycle of baseline turns and crossings, on the X turn use the station interval of each crossing only on its outgoing side, allowing the internal replacement there with the same external port. For the close case the alternate tip can use a little of the other side as well; it remains within the private interval. Distinct stations have disjoint intervals, so a turn between two contacts exits each through the indicated side and cannot visit any part of a different **used** station. This also holds at separate visits to one bin, since their turn intervals are disjoint and all used contacts are endpoints of turns. No other part of the cycle uses the auxiliary supports. In particular a choice never visits the unused foot of a tripod merely because that foot is on a primary rail. This proves that all the turn menus of Section 3 lift independently.

By [directional projection](directional_projection.md) there are at most
\[
                          o(B_1)(O(1+M/B_1)+o_M(M))
\]
occupied pairs. Choose \(B_1\) sufficiently large, then M large, to ensure linearly many stations on pairs with at least five. Greedily choose a matching of these bin pairs, losing at most \(2B_1\) stations per choice. There are \(\Omega(M)\) chosen groups with disjoint bins on **both** sides.

## 5. The true two-unit bank on U

Within each chosen group take three stations ordered on both primary bins, up to reversing the one other than U. Use the full U bin between its two outermost sites as fixed endpoints. Keep all other rail prices fixed. The straight layout is available and so is the detour between any two of the three central tips via their two baseline crossings and the intervening segment on the other primary rail. The three gains satisfy
\[
                            f_{12}+f_{23}-f_{13}=2p ,
\]
since the ordered coordinate differences cancel. For each of those detours use the directional changes of its two crossings as well.

Both directions at X occur in a single detour. Indeed if X is the turning rail, its turn runs toward higher coordinates at one tip and lower at the other. If X is U, it is the straight prefix and suffix of that rail that are used, hence the two outside directions. In this last case a station at the very end of a bin may have its outward contact equal to the bin end. This is allowed by the same fixed-port construction. Thus the gcd of differences of the U passage prices in this group divides \(2p\) and all the changes of (1), hence divides two. It is positive. Every route uses only the group's two bins, the indicated private off-bin supports and the auxiliary intervals.

There are only finitely many types of the bounded passage price sets. There is a fixed number of identical copies of each type whose sum contains two prices differing by exactly two. For instance use an integer combination of differences giving two, reversing the two choices for negative coefficients, and assigning every copy of a difference to a separate group. Therefore in every sufficiently long fixed list of groups in U order a two-unit change is possible, using one common type and leaving unused groups straight.

Reserve one group after every such list and take the central record of one station in that group. In the unmarked case use its U tip as the position. In the marked case use a contact in the same U bin as specified next. Form a switch between successive reserved positions using the intervening list. These switches are independent since the opposite bins are disjoint, the auxiliary portions are private and outside all primary V bins, and the bank follows U only outside the switching portions. Their midpoint axis costs \(O(M)\), since there are only \(O(M)\) bounded groups and the original U cost is \(O(M)\). By the [one-sided average argument](crossing_switch_arms.md#4-a-bank-missing-its-reserved-contacts), linearly many positions are regular.


## 6. Why the sparse arms contradict the bank

Two different uses of the same reserved record are needed. For the bank take contact \(u_i\) on U. For installation take a contact \(b_i\) on the rim arc **not containing the labels**, which could be U or V. In each use choose the relevant tripod foot, except that a start itself on the requested arc can be used instead as detailed below. The two uses are never requested together.

From \(y_i\) follow the designated arm until its first hit of the tripod, if any. If the first hit is internal, follow the tripod directly from that hit to the requested foot. This uses no other foot. If the arm reaches its old start without an internal hit, stop at that start when it is on the requested arc. Otherwise continue on its short stub to the original foot and use the tripod to reach the requested arc. This includes the case of a zero stub. All contacts on any one requested rail are distinct. Both possible approaches for i share the same initial path, and every continuation after that path has bounded full true price. In particular the two resulting maximum prices differ by at most an absolute constant at the fixed parameters.

The path to \(u_i\) meets the used switch support only at its own contact and possibly its receiver \(y_i\). Its only other possible rim visits are inside its reserved V bin or the passive V bin of its own auxiliary arm, which the bank misses. Its off-rim portions cannot meet a different station by the thinnings. When an old arm hits its own tripod early, only the part before the first hit is used. Thus the [occupied entropy](occupied_switch_hubs.md) and [donor colors](donor_color_entropy.md) apply at the bank contacts, with whichever of the labels happen to lie on the bank. Nothing here requires the new arm to preserve the cost of a dropped suffix.

For the installation paths to \(b_i\), orient from the label as above. Each meets its destination rail only at \(b_i\) and its other rim contacts are on the label rail. If it visits another site of that label rail, the remaining path has bounded entire price. Thus the [extra-contact estimate](extra_touch_crossings.md#1-a-finite-count) applies to one representative at each label in a price class. The contacts \(b_i\) need not follow U order.

For clarity, here are the remaining counts from [macroscopic switch arms](macroscopic_switch_arms.md) with these two positions kept separate.

1. From the U bank, keep scale-regular records losing at most a fixed small fraction. For every \(D\to\infty\) through M the number at a common label of clipped price at most D is \(o(D)\), by Sections 2–3 of that argument. Either arm price can now be used in this particular count since they differ by a bounded amount. For \(D\) comparable to M simply use the whole axis and the common \(O(M\log^C(2M))\) price bound. Discard also a vanishing number of records to make all prices uniformly divergent.
2. Use the clipped installation maximum \(P_i=\min(p_i,M)\) for selection. In the definition of isolation use **logical distance on the installation rail** at \(b_i\), with no reference to the U midpoint clock. The extra-contact estimate gives \(O(1+M/D)\) labels in each installation class \([D,2D)\) below M and \(O(1)\) above M, including the bounded continuation. Binning the installation rail at the true minima with sufficiently small diameter compared to D and with at most \(D/(2\lambda)\) logical steps gives one isolated contact per bin and label. The simple projected cycles in [the direct incidence estimate](donor_forest.md#3-a-direct-access-bound-at-each-price-scale) lift: the installation arms miss the rail except at their tips and their other visits are private apart from the actual labels. Thus at every fixed \(\lambda\ge1\) isolated contacts cost \(o(M)\) after summing the growing dyadic classes.
3. For each other record choose a same-label partner of no larger clipped price within \(P_i/\lambda\) logical steps. Greedy decreasing selection with disjoint closed spans and distinct labels uses one installation path, giving \(\sum_{\rm selected}P_i=O(M)\) by clipping. An interval at D blocks \(O(1+D/\lambda)\) other origins by span and \(o(D)\) by its label **using the U count in item 1**. The latter is independent of every order on the installation rail. Let \(\lambda\) increase after fixing the retained density, a contradiction.

Thus a linear matching of marked tripods as stated is impossible. The proof does not make the receiving sites available as fresh vertices while a curve still visits them. It also does not assume that the bank and its alternative installation occupy one common physical cycle.


[Finite controls](check_directional_projection.py) and [receipt](check_directional_projection.txt) cover the local arithmetic in the two tripod positions, the logical length adjustments of directional projection and the target-cell inequalities of [clock entropy](clock_entropy.md). They do not certify the limiting or density arguments.
