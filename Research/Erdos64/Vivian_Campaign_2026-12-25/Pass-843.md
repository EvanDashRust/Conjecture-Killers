# Pass 843 — Broken Chain: phase-sensitive variable-price projection and a periodic fan obstruction

**Status: two exact additional physical restrictions on shared-label structures, and removal of the multiplicity cap in Pass 842.** The variable-price projection works at arbitrary positive density when the attained interval has suitable dyadic phase. The fan comparison forbids four successive repeats of any terminal-menu word in a strict physical fan, without bounding the individual receiver prices. Neither establishes an absolute unrestricted class ceiling.

## 1. Project an interval of actual spoke prices, rather than a single power

Use the private-spoke geometry of Pass 842: actual rail Q with n positions, actual label set Y of size y, each selected start outside Y, a prescribed label in Y, and mutually private open supports avoiding Q and Y. One support per selected start is enough for this section. On each selected support suppose every integer price in a common interval [l,u] is attained by an actual simple route with the same two ends and with open part in that support. Choices on different supports stay disjoint. No interval of prices is inferred simply from its extrema.

Fix any power D and define the integers
\[
                    A=\max(1,D-2u),\qquad B=D-2l.
\]
Suppose \(1\le A\le B\). Two such starts at actual rail separation d admit a D-edge connector whenever \(A\le d\le B\): the exact sum of their two independently selectable price intervals and the rail segment is \([2l+d,2u+d]\), which contains D. If the labels are the same, the connector closes a forbidden actual simple cycle. Otherwise it is one simple path between different labels.

Partition Q into blocks of B+1 positions, omitting an incomplete tail. Discard blocks touching Y. A remaining block with more than A selected starts contains a suitable pair: its extreme selected starts have distance at least A and at most B. Choose one real D-connector for every such good block. Their open parts are private, since the blocks are disjoint and avoided all labels, and the physical supports are private. The quotient graph on actual labels with these D-edges is simple (a parallel pair would lift to power 2D); a power cycle lifts to a real power cycle. At strict order below N this quotient is 2-degenerate. It therefore contains at most 2y connectors.

If m is the number of selected starts of this interval class, the at most y discarded blocks, incomplete tail and good blocks give
\[
 \boxed{\displaystyle
 m\le\frac{A}{B+1}n+3y(B+1-A)+(B+1).}                       \tag{1}
\]
This is an explicit **phase-sensitive concentration inequality**, with no need to find an individually powered spoke in each support. Any density exceeding \(A/(B+1)\) forces linearly many actual labels for fixed l,u,D. Different interval classes can be tested separately; their actual connector graphs are never merged across different powers.

For example, if the interval contains \([p-r,p]\) with p dyadic, r≥1 and p-r≥1, choose \(D=2p\). Then A can be taken as one and B≥2r. In particular at any fixed positive start density, a sufficiently long downward unit reserve at a power beats sparse hub concentration. More generally an interval with \(u\ge2(l+r)\) supplies such a reserve: its largest attained power p≤u has \(p\ge u/2\ge l+r\). For an interval entirely in a bad phase, \(D-2u\) in (1) is a quantitative charge; a large arbitrary unit width alone is not asserted to suffice.

Mabel's concentrated adjustable passages have many independent switches but may have a large fixed exterior cost, no common downward powered interval, and density only a positive fraction. The new condition isolates the exact extra price-phase input needed for this projection. It is not a proof that Mabel's entire high-degree escape has disappeared.

## 2. Removing the multiplicity cap in the powered projection of Pass 842

For this section allow arbitrarily many chosen actual powered spokes at every selected rail position, with lengths at most a power M; all open interiors remain mutually private and avoid Q and the labels Y. Distinct spokes touching the same start with the same power p give a connector of price 2p via that start. For p=1 this is a two-edge connector between different labels; two identical direct edges to the same label cannot occur in a simple graph. In all other cases a same-label connector would give an original dyadic cycle. Thus the local endpoint-packing proof of Pass 842 still holds on a label-free block of L positions: if it has no powered pair, including equal-start pairs, the total number of its distinct spokes is at most \((L+4M-2)/2\).

As before let G count good complete label-free blocks and \(J=\lfloor\log_2(2M+L)\rfloor\). Select one actual powered connector per good block. Different blocks give private connectors, and the separate power quotients imply \(G\le2Jy\), also for price two.

The previous global estimate required a per-start cap. The independent review noticed that it can be replaced by a second physical projection. All spokes in special blocks (the G good blocks, at most y blocks meeting the labels, and the incomplete block) start at a set S of size at most \((G+y+1)L\). For each original spoke power separately, project **all** its selected spokes from these starts to their real labels. The starts and labels are disjoint actual vertex sets. The graph is simple: duplicate same-price spokes between two specified ends would form a power cycle (or be duplicate unit edges). Any power cycle of that quotient lifts physically. Its strict order below N gives at most \(2(|S|+y)\) edges. There are \(J_0=1+\log_2 M\) original spoke powers.

Consequently the total number m of actual selected spokes, including repetitions of start positions, satisfies
\[
 m\le n/2+2Mn/L+2J_0(((2J+1)y+1)L+y).
\]
If \(m\ge(1/2+\epsilon)n\) and \(L\ge4M/\epsilon\), this yields
\[
                   \boxed{ y\ge
 \frac{\epsilon n/(4J_0)-L}{(2J+1)L+1}.}                    \tag{2}
\]
This removes the per-start cap entirely. For example, greater-than-one-quarter distinct-site coverage with two simultaneously private powered spokes each now meets the half-density record threshold. The independence is real: two alternative paths that reuse the same open vertices are not two private spokes here.

## 3. A new actual smaller-order fan comparison

Let R be a strict sub-N dyadic-free receiver (at most one additional bivalent). On consecutive actual Q vertices \(x_0,\ldots,x_{n-1}\), suppose there is one physical rung body for each site, with ports \(x_i\) and a common actual label y outside the interval. Include the rail edges and all the selected physical rung bodies. Require their open sites to be disjoint, off the rail and off y, and to have all their original stars; at either port each rung contains at least one actual incident edge. Write \(M_i\) for the true proper rung menu from \(x_i\) to y with interior in its rung. In particular, choices from two different rungs have private interiors. No assumption about bounded rung orders or identical price ratios is needed.

Take any consecutive interval of k≥3 starts and its actual rungs. Its interior rail sites are full, the hub has at least k distinct incidences, and the two ends have at least two incidences. Add an edge between the two rail ends (not present in this selected fan for k≥3). It is a simple graph below N with all sites full apart from the possible one original defect, hence a dyadic cycle is forced. It must use the new edge since every other actual edge was in R. A real terminal path between the rail ends either uses just the rail or passes through y exactly once, with two distinct rungs. In the latter case their starts occur in increasing order along the rail: the reverse order would revisit earlier rail sites. Thus its closing cycle has one of the exact prices
\[
              k,\qquad k-(v-u)+p_u+p_v,\quad
                0\le u<v<k,\ p_u\in M_u,\ p_v\in M_v.        \tag{3}
\]
Every original pair of these rungs also gives the genuine cycle \(p_u+p_v+(v-u)\), which cannot be dyadic. Equation (3) is therefore a new family of *necessary* complementary-distance witnesses for every actual interval, independently of its physical rung orders.

For k≥4 one may additionally identify the two rail ends instead of adding the edge. They are nonadjacent in the selected fan. The only possible common neighbor is y (if both rungs contain a direct port edge); suppress the duplicate there if necessary. It then still has degree at least three because k≥4. The merged rail end has degree at least three and other original degrees are preserved. This comparison is smaller in order, retains the possible original defect, and its forced dyadic cycle must open through the identified vertex to an actual old terminal path (same-preimage lifts were already forbidden). Hence one of
\[
              k-1,\qquad k-1-(v-u)+p_u+p_v                 \tag{4}
\]
must be dyadic. In (3) no pair with \(2(v-u)=k\) can give the forced witness, since it would already be an original dyadic cycle; in (4) the analogous prohibited pair separation has \(2(v-u)=k-1\). We do not assume the separate comparisons use the same pair or exponent.

## 4. Absolute periodic-fan obstruction, without a price bound

The complement prices in (3) give an actual contradiction when the menus repeat as a word. Suppose **four successive copies of a common nonempty word of actual rung menus** of length t occur along a full contiguous fan rail. Physical rung graphs may be different and huge; only their attained proper menu sets must agree at the corresponding positions. Close the rail on the first 3t starts by the added-edge comparison. Its rim length is 3t, not a power of two. A forced dyadic must therefore have price \(3t-(v-u)+p_u+p_v\) from two rungs u<v among those first 3t starts.

Set \(i=v\bmod t\) and \(j=i+3t-(v-u)\). Then \(0\le i<t,\ i<j<4t,\ j\bmod t=u\bmod t\). Thus the original four-repeat physical fan contains two **different rungs** at i,j with menus respectively identical to those at v,u. Their actual independently chosen prices \(p_v,p_u\) and the original intervening rail segment give a simple cycle of length
\[
                             p_v+p_u+j-i
                              =p_u+p_v+3t-(v-u).
\]
This was the forced dyadic; contradiction. No data from the newly added edge except its exact price were used in lifting.

Hence no strict sub-N full fan of this form can contain four consecutive repeats of *any* nonempty terminal-menu word. If t itself is not dyadic and t≥3, the same proof closes the first t starts and needs only two repeats. Three consecutive starts of exactly the same menu are also impossible, since their original pair separations one and two already realize both complementary distances in (3) for a triangle closure. These conclusions have no bound on p_i or on the rung physical orders.

This is an absolute physical periodic-fan exclusion by an actual allowed comparison. It is not asserted that every long finite-type word contains a fourth power (aperiodic words can avoid it), nor that all returns to a high hub form disjoint full-star rungs at every intermediate position. Those are genuine residual combinatorial and physical issues.

## 5. Verification

[Deterministic controls](check_pass843.js), [receipt](check_pass843.txt) check 82,740 exact interval-distance comparisons, 79,632 block-span tests, 777,600 cyclic pair-index lifts for all word lengths one through 80, and the exact full cycle spectrum after adding a rim edge to 24 actual synthetic fan fixtures. These fixtures can have low sites and dyadic cycles, and are not claimed to be actual minima. The powered multi-record projection is the independent review's exact multiplicity-cap repair to Pass 842, with the physical order and duplicate-edge checks above. No unrestricted solution or absolute general class ceiling is claimed.
