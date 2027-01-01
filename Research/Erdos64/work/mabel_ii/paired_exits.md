# Unequal scales in the iterative comparison

1 January 2027 UTC. The [common-scale iteration](iteration.md) can use different scales for all F edges. There is only one extra price question, at **two paths between the same two labels**. It concerns two of the larger menus in the actual proposed lift. The other two menus need no test below their own scales.

## 1. Two-window slack

Use (1) of [the quadratic comparison](flex.md#1-statement), including the own-maximum moving half estimate, and the upper bound \(\log(2+p)\le\log^d(2+H)\) on the F maxima at fixed \(d\ge2\). The latter can instead be \(\log(2+p)\le C \log^d(2+H)\), increasing d. Let R denote the fixed donor ratio in [unit toll](unit_toll.md), and use \(\beta\) of [the arbitrary third-set bound](outside.md#1-a-finite-threshold). Use dyadic bands \([s,2s)\) and fix
\[
                  0<\eta<1/(100R),\qquad
              t=\lfloor\eta s\rfloor,\quad L=\lfloor\beta t/40\rfloor.
\]
For two F positions in the same band put
\[
         d_{ij}=\max_{x,y}
        \big(t+1-|A_i\cap[x,x+t]|-|A_j\cap[y,y+t]|\big)_+ ,
\]
using all such integer windows inside the respective ranges from 1 to the maximum. Then \(d_{ij}=o(s)\), and the early-entry test of the cited estimate holds.

Consider a **real simple logical circuit**, with at most \(c_0 H\) logical steps at a sufficiently small fixed \(c_0>0\), having two such designated large positions and at least one more F edge of maximum \(p_k\). If
\[
              H\le p_k\le\eta s,\qquad
                  d_{ij}<(\beta/2)\min(p_k,L),                 \tag{1}
\]
it cannot exist. Indeed on just these three positions [the exact interval](outside.md#1-a-finite-threshold) has bottom at most \(p_k+2+t\) and top at least \(2s-t\). Top minus R times bottom exceeds s. Keep all outside choices as genuine exterior raws, with units costing at most the number of logical exterior steps beyond the raw count. The [donor inequality](unit_toll.md#2-keeping-the-entire-exterior) contradicts the length threshold. The third position can be any private subcollection of this circuit with nonbare price sum in the indicated range and meeting the same inequality in place of \(p_k\).

If \(p_k\) lies instead in \([\eta s,2s]\), three comparable menus already give the contradiction by the common-prefix calculation in [iteration §1](iteration.md#1-scope-and-claim) at scale \(\min(H',s)\), \(H'=p_k\). Use the upper bound 2s and the fixed ratio \(2/\eta\) for the early unit pair. Similarly a circuit with \(r\ge3\) F edges in one band has logical length at least \(c_1 r s\), even when other F edges lie far above or below this band.

## 2. A sufficient condition and a structural alternative

The conclusion (2) of [the iteration](iteration.md) holds with the original count assumptions here if the following additional obstruction is absent. On some real cycle of at most \(c_0 H\) steps there are two F edges i,j in \([s,2s)\) and two others k,l in a common lower dyadic band, with
\[
      \max(p_k,p_l)<\eta s,\qquad
       d_{ij}\ \ge\ (\beta/2)\min\{\max(p_k,p_l),L\}.           \tag{2}
\]
In particular it suffices to have \(d_{ij}<\beta H/2\) on all such pairs at this **single** window size per band. It is enough to lose \(\epsilon H\) prices from half **per slot** in those windows at a sufficiently small fixed \(\epsilon\). There is no rounding to the next integer in this test. In fact if (2) occurs, the minimum must be its first argument for large H by \(d_{ij}=o(s)\) and \(L\asymp s\).

More locally, in a failure of the resulting order bound one obtains a stage with \(\Omega(m)\) different active hanging pieces admitting short alternatives to two distinct labels, at lengths at most \(2a\) from their different rail starts. Here \(a\le H^{1/2}\), and m is the path total at that stage. Writing q for the number of occupied bands, one can select \(\Omega(m/q^2)\) **disjoint groups of four records**, giving genuine cycles of the type in (2) with different starts. Open piece and stem supports and the used rail segments are disjoint between groups. The two labels may be reused in different tests. All recorded positions from the four records may be chosen in advance by choosing one marked edge per offered exit. The disjointness assertion concerns the installed choices, not alternate uses of a single piece at different labels.

## 3. Verification of the changes

Increase the exponent of L in the iteration parameter \(\Lambda\) there to \(30+8d\). To avoid confusion write \(L_*=\log(2+H)\) here and \(q=O(L_*^d)\) for the number of bands. All constants in the growth comparison still suffice with this increased \(\Lambda\).

For (4) of the iteration, charge the F edges of the support K **per band**. This gives \(O(qb+m/H)\), charging the additive \(O(b)\) once per band and summing the inverse prices geometrically. For the matching count (5) and occupied arrivals in (6), classify each path by one F edge (the last in the arrival case), apply those same calculations per band with bin width a small constant times s, then sum. The result is \(O(u(qb+m/H))\). For arrivals off K the q-fold cost of the additive h in (6) is harmless only after controlling the number of hit sites.

For arrivals off K use the second bound of (6) per band and sum. The result is at most \(qh+O(u(qb+m/H))\). In the matching step, the auxiliary off-K labels there are hit sites on a selected list of size \(O(a(qb+m/H))\). If many distinct hit sites occur, pair consecutive distinct hits as there. Quantitatively the matching bound on the resulting paths of length \(4a\) and the one loss per selected path show that there are only \(O(a(qb+m/H))\) different hit sites. Thus even **q times** this count is \(o(m/\Lambda)\). In the sparse matching step the off-K labels are in S of size \(O(m/\Lambda)\), hence q times the count is \(o(m)\). No stronger general estimate for arbitrarily chosen h is needed. All uses of (6) require just these conclusions. The changed (4) still permits \(O(m/\Lambda)\) cut sites. The power comparison at a failed fold uses the same upper cap on F as before.

It remains to justify property 2 of [iteration §5](iteration.md#5-when-matching-is-sparse). If two distinct labels are available, fix two such paths at each record and one F edge on each. Order the two options at each record by nonincreasing dyadic band, resolving ties arbitrarily. Sort the records into their at most \(q^2\) ordered band pairs, denoted \(s\ge r\). Use the logical bins there of diameter at most \(\sigma H\), cut also at S sites, with \(\sigma\) sufficiently small for all the single-band constants and \(c_0\). Pair consecutive records of one type within each bin. Use the higher option on both if their labels differ. If they agree, use the higher on the first and the other on the second. Thus **every paired edge contains at least one s designation**, and its labels are different.

On the label multigraph a simple circuit of j edges for \(j\ge3\) has at least j high designations. It lifts as in the iteration. The \(j(4a+\sigma H)\) length bound contradicts the single-band toll. Therefore its underlying simple graph is a forest. Disjointly pair parallel edges for every label pair. A resulting cycle is of length at most \(8a+2\sigma H\le c_0 H\). Three s designations already contradict the single-band test. Otherwise the two lower designations and two higher ones give exactly the alternatives of §1, so (2) is necessary. The cost of leftover records or single edges over the band classes is at most
\[
                        O(q^2 (b+m/H+|S|))=o(m).
\]
If more than one class was used for the positive list, their intervening rail intervals need not be disjoint across classes. For the disjointness assertion of §2, use the common order of *all* records within each common bin. Select successive blocks of \(2q^2\) records, each of which contains a same-type pair, for an immediate bound \(\Omega(m/q^2)\) on paired edges with disjoint turns. When (2) is excluded the count is already sufficient for the full iteration. All supports in each one class are disjoint except at the selected S labels, as required for the proof.

### Separating the tests across classes

Without a bound on q, one should distinguish counting records from choosing disjoint turns across classes. The across-class guarantee by the common-bin argument is **\(\Omega(m/q^2)\)** disjoint four-record tests, pairing parallel edges among the selected records within each type and losing \(O(q^2 |S|)\) more. This remains \(\Omega(m/q^2)\) by the choice of \(\Lambda\). Within individual types there are \(\Omega(m)\) records in total over the types and a constant fraction can be put into such tests, with disjoint turns **per type**. This is the precise disjointness convention in §2.

The [two-hub example](mixed_pair.md) is why a short-exit argument needs to address numerical (2) or use more geometry. These are still conditional logical bounds on the actual price hypotheses.
