# Order growth without a common price scale

1 January 2027 UTC. This is the strongest order implication in this branch using an approximation to half on each individual price range. It uses [separation of terminal occurrences](separation.md), allowing a short new route through a high slot at **any** step, and the [single-band toll](unit_toll.md). There is no mixed-pair assumption, no palette bound, no maximum degree bound and no condition on the number of overlapping star groups. All ambient results on genuine ordinary bodies are used with their original hypotheses.

## 1. Theorem

In the notation of [the quadratic comparison](flex.md#1-statement), take a qualified rigid opening of logical circumference at least \(cM\), \(c>0\) fixed. The completed rigid host is 3-connected. The opened graph has n logical sites, marker omitted. Use true prices, optionally restricting some actual price-one offers to the unit edge. At fixed \(J,\gamma>0\) let F be all slots with \(p>J\) and best signed interval excess \(E<\gamma p\), except for disregarded edges incident in total to \(o(M)\) sites. Suppose, as \(M,H\to\infty\), uniformly on F,
\[
       p\ge H,\qquad |A\cap I|\ge |I|/2-o(p)
                                 \quad(I\subseteq[1,p]).          \tag{1}
\]
Then for some \(\delta>0\)
\[
        \boxed{\displaystyle
          n/M\ \ge\ \exp\left(\frac{\delta\log^2(2+H)}
                                           {\log\log(4+H)}\right).}      \tag{2}
\]
In particular any upper bound \(n\le C M H^k\) at fixed C and k gives a **conditional ceiling**. Equivalently (2) holds with fixed sufficiently small loss \(\epsilon p\) on each window, at most \(\epsilon M\) exceptional sites, and H and M both above a fixed threshold. If there were no simultaneous \(\epsilon,\delta\) and threshold, take denials with tolerances and coefficient tending to zero and thresholds tending to infinity. All constants depend only on the fixed data and earlier comparison results, and have not been evaluated.

One may replace the upper order assumption for this corollary by any bound with \(\log(n/M)=o(\log^2 H/\log\log H)\) in a sequence. The order n is the order of the opening **itself**. No control of the size of the expanded interiors is part of (1) or (2).

## 2. Prices and the initial system

Here is a direct proof. The [iteration at a common price](iteration.md) and [the endpoint parity improvement](ports.md) give related arguments, but neither their common scale nor the [two-large two-small test](paired_exits.md) is used here. In particular a putative cycle with two designations in one band and two in another is not required to fill by itself.

Suppose (2) fails along a sequence with the coefficient tending to zero. Set
\[
     L=\log(2+H),\quad \Lambda=L^{60},\quad P=H^3(1+n/M).
\]
Then \(\log(2n/M)=O(L^2)\). By [unit toll](unit_toll.md) the slots of F above P have a vertex cover Z of size \(O(1+n/P)=o(M)\). This uses only the original qualified macroscopic opening. The q dyadic bands on the rest number \(O(L^2)\), taking \(q\ge1\). On each band \([s,2s)\) we have \(s\ge H/2\) and whenever a real simple circuit has r designated edges of this band, \(r\ge3\),
\[
                    \text{logical length}\ge\beta r s             \tag{3}
\]
for a fixed \(\beta>0\). This is [unit toll (2)](unit_toll.md#2-keeping-the-entire-exterior), using two large menus and a third actual menu with a short prefix. Extra edges of any other price remain whole in the donor comparison. Formula (3) holds for any choice of r such edges on the circuit.

Use the maximum mixed-score rim C of the original opening and the [first bank](two_pass.md#3-a-first-bank-returning-to-c), obtained by the marked-return transversal, marked slot loss and the off-rim price test. There are \(\Omega(M)\) proper C-ears with an F edge and private open interiors. They can be oriented with different starts avoiding the final contacts. Drop ears using Z off C or beginning there, at most \(o(M)\). Keep D equal to the C sites and Z. On the opening avoiding C edges and disregarded edges minimize as in [the separation lemma](separation.md#1-feasibility-and-minimality). Require one terminal end at each start, allow any number at the other C sites, and forbid terminal ends elsewhere. Take as an upper bound the number of starts also for the sum of the free-end counts. The initial family supplies feasibility, and all exchanges preserve every current count.

By [short extraction](separation.md#3-extracting-ordinary-paths-from-a-second-routing) and [the arm theorem](arms.md), the total logical length m is \(\gtrsim MH\). More explicitly a denial of this would give a linear number of starts paired to short routes of \(o(H)\) steps. Every paired leaf at a start meets a different identity since it occurs exactly once as an end. The extraction is from those paths touching paid starts only, at least half the number of paid starts, regardless of any additional free-end paths. Attach the resulting system to C. On restoring identities every edge is cyclic because every selected edge lies on a trail between C sites and there is no bridge to a part without a C site. Alternatively use even degrees away from C, as in §5. No terminal pair in this price calculation uses the missing marker.

## 3. Inductive data and a local estimate

Each stage has the following data in the **same** original graph. The parameter b starts at M and \(R=H^{1/2}\). We keep \(m\ge Rb,\ b\ge M\) and will use stages with \(H^{1/3}\le R\le H^{1/2}\).

* A support K has one connected part with edges, and possibly isolated protected sites. It has at most \(3m\) edges. The current routing of m edges in K is a minimum as in [separation §1](separation.md#1-feasibility-and-minimality). Each of its edges is cyclic in K. Its domain U is a subgraph of the original opening, with \(O(b)\) marked sites containing every vertex missing any original incidence, all exceptional sites present and all retained Z sites. Disregarded edges remain absent. The minimization can exclude earlier support edges, all in K. Its protected sites D are in K, possibly isolated. Include Z sites present in U in D.
* There are \(O(b)\) end occurrences and protected sites. Break the routing at all branch sites of the split forest, all D visits, marks and earlier support contacts. The remaining degree-two rails in K are disjoint and number \(O(b)\), covering all but \(O(b)\) current edges. Write B for their vertices, \(|B|=m+O(b)\). Only \(O(b)\) other vertices and \(O(b)\) nonrail edges of \(K\cap U\) occur. The bound on the edges follows also from 2-degeneracy and at most two exterior incidences per rail. Earlier support outside U is only used for circuit pricing.

These assertions hold initially by the forest degree sum, counting the C and Z sites as breaks. The number of F edges of \(K\cap U\) is \(O(qb+m/H)\). Indeed charge the nonrail edges once. On a rail charge at most two positions per band for free. In a uniform even subset of K, each rail with at least three positions of a given band is included with probability one half and lies in a single simple circuit of any decomposition, by degree two. Apply (3), sum over the edge-disjoint circuits and average to get \(O(m/s)\) for the remaining positions of that band. Sum geometrically. An edge priced above P touches Z and therefore cannot be internal to a rail.

Put \(a=\lfloor R/\Lambda^2\rfloor\). Use new paths within U avoiding K edges, meeting K only at indicated ends, through F, with at most \(u\le 4a\) steps each. We will need the following bounds, uniform in the stage. In the arm cases allow repeated ends but disjoint starts and privacy off the shared labels, with no interior visit to any other label. First require starts outside the set of labels.
\[
\begin{array}{ll}
 O(J_u) &\text{vertex-disjoint returns between different B sites},\\
 O(J_u) &\text{arms from B to labels in K},\\
 qh+O(J_u) &\text{arms from B to h labels off K},\\
 J_u=u(qb+m/H).
\end{array}                                                       \tag{4}
\]
For the second bound one may remove the separation of end roles by a random two-coloring and a factor four. A return to the very same start is never included. Unlike the previous routing, **none** of these three tests requires F on any particular edge of the new route.

Here is the full charge. Paths using a price above P must encounter Z. They can only do so at a label in K, and all arrivals to Z cost \(O(ub)\) by [arm exchange](separation.md#2-the-exchange-operation). Classify each other path by one of its F edges. At a fixed band s the matching cost between different rails is \(O(ub)\) by exchange. Single-rail returns have span at most u by minimality. Greedily retain disjoint closed spans, losing \(O(u)\) starts per choice. The same construction applies for repeated destinations on the very same rail.

For j such disjoint changes of length at most \(2u\), with one chosen F edge per change, the [segment payment](quadratic.md#3-paying-the-changes-in-a-genuine-graph) gives
\[
                              j=O(b+m/s).
\]
Indeed omit the selections on rails with at most two, costing \(O(b)\). Replace the indicated sections **in the real K**, removing the old open sections. The changed segments are still cyclic since they replace degree-two sections by internally fresh paths. End identities, even at previous cuts, are unchanged. The support now has at most \(3m+2uj\) edges. Each selected position is present in a uniform even subset with probability one half and occurs on a simple circuit with all other selections of its segment. The entire modified rail is a degree-two chain apart from its ends. Use (3) and absorb \(O(uj/s)\). This pays all same-rail changes.

For labeled arrivals at K outside the rails use arm exchange at \(O(b)\) sites. For different rails subdivide into \(O(b+m/s)\) disjoint bins of logical diameter at most \(\sigma s\), \(\sigma<\beta/10\) fixed. Between bins keep one representative per unordered pair. A simple projected circuit lifts by genuine turns costing at most \(\sigma s\) per bin, forcing (3) to fail. There are \(O(b+m/s)\) occupied ordered bin pairs. At a pair supporting two different labels any two origins with different destinations are within \(2u\), by cutting at both gaps and using the two new paths in [the exchange test](separation.md#2-the-exchange-operation). Thus all origins there are within \(4u\) of one another. For all pairs with just one label the total number of labels is \(O(b+m/s)\), so cut at these labels and use arm exchange. This proves the second bound per band.

For labels off K with starts on different rails use one pair from different rails per label. Those pairs give a multigraph on the bins. A circuit including two parallel edges lifts with at least four F positions of the band, contradicting (3). Thus there are \(O(b+m/s)\) such labels, paid by arm exchange. At each remaining label set one fixed mate aside and join every other arrival separately through that label to the mate. The spans are at most \(2u\) by (1) of the exchange lemma. The preceding disjoint changes apply because a selection with disjoint spans uses a common mate at most once. Add the cost of one set-aside mate per label. Summing over the bands gives (4). In these arguments using an actual projection circuit has different hypotheses from changing a minimum routing, where cutting and re-pairing need no physical cycle.

## 4. The matching step

Seek a matching of paths through F between different B sites in U, with no internal K visits and no K edges, without restricting length. If there are at least \(m/\Lambda\), keep \(\lceil m/\Lambda\rceil\). Take as required ends both ends of every chosen path, each once, with all K sites in U protected, and no other end authorized. Minimize by separation in U with K edges omitted. This is feasible.

In the new minimum there are \(o(m/\Lambda)\) leaf-to-leaf paths of at most a steps in any pairing at the internal vertices. Apply [the second-routing extraction](separation.md#3-extracting-ordinary-paths-from-a-second-routing) with \(J=O(J_{4a})\) from (4). It gives
\[
                 O((q+1)a(qb+m/H))=o(m/\Lambda).
\]
All the truncated returns have their interiors off K, including the protected isolates. This argument uses separation between any two different terminal occurrences even when they were not paired in the new routing.

Hence \(m'\ge ma/(2\Lambda)\). Keep U and enlarge K by the new selected edges. Every new edge is cyclic since all ends are in the old connected part, and every new component contains ends. The new split forest has \(O(m)\) branch incidences and occurrences of old K sites. For clarity, at a degree-two site there is just one unsplit visit, and all additional visits are paid by branch degree or by the terminal count. Cut at these sites and at current marks. The additional cuts, the number of marks and all of the retained old K edges or sites cost \(O(m)\). This supplies the next rails.

## 5. The sparse matching step

Otherwise use the marked-path transversal of [two passes §2](two_pass.md#2-a-supply-of-paths-through-f-from-any-large-set) to get a cut S of size \(O(m/\Lambda)\). The test is on U with \(K-B\) and K edges omitted. Include in S all \(K-B\) in U, all marks and both ends of every F edge of K in U. The extra charge is \(O(qb+m/H)=o(m/\Lambda)\). Pad to three if necessary. Take the return core on \(B-S\) in \(U-S\), restoring the K edges. This core has no F edge, by breaking between successive B visits. A single K edge in F cannot survive the cut. A component outside the core touching it has just one joint x.

As in [iteration §5](iteration.md#5-when-matching-is-sparse) call x active when a direct edge to S in F or a component at x with its incidences to x and S supplies F. In the core there are \(\Omega(m)\) disjoint stems from distinct surviving B sites to different active joints with \(O(L^2)\) steps each. To verify this use [the flow estimate](growth.md#2-a-finite-flow-estimate). For any subset avoiding the active joints restore its entire stars, the hanging pieces there with their incidences and the incident S sites. Mark the core boundary and S. There is no F in this test, no unmarked vertex loses an edge, and three neighbors follow from the original completion. Marked slot loss gives the flow expansion premise with a fixed coefficient, and \(\log(2n/m)=O(L^2)\). Trim each stem at its last B visit. The remaining open portions avoid K. Choose one designated arm per reached joint.

Every chosen arm allows a path from x to S through F. This is immediate for a direct arm or an incidence to S. For internal F, retain the component W with its contacts to x and S, merge the S ends to one abstract sink for connectivity only and add the edge from x to the sink. Deleting either terminal leaves a connected graph. Deleting any internal vertex leaves every piece incident to x or S by the original host connectivity, since no original W star is missing. There must be a label in S, or x alone would separate W. Thus a cycle through the added edge and the prescribed edge gives the desired passage. Restore its real final label. The merged graph has no role in the price test.

**All but \(o(m)\) of the reached arms have no such passage of length at most a, to any S label.** Otherwise choose one short passage per such arm and prepend its stem. The resulting paths have length at most \(2a\) since \(a/L^2\to\infty\). The stems and pieces are disjoint off S, and the starts lie outside S. No K edge was used, since the only possible direct such F edge had both ends put in S. By (4) there are at most
\[
                           q|S|+O(J_{2a})=o(m)
\]
such paths. This works even when F is far from the last step and the same two labels receive all the arms. It bypasses the otherwise necessary two-exit arithmetic.

For each remaining W take **one** label admitting such a passage. Drop one assignment per label off the connected part of K when necessary to leave an even assignment count there. This costs \(O(|S|)\). Keep \(\Omega(m)\) pieces. Form the next domain \(U'\) from the W interiors with all their edges to their respective x and all S contacts, including the contact sites but no other edges. All W interior stars are complete. Mark and protect the x sites and S. The x sites and W interiors of different pieces are distinct. Each x requires exactly one end. At S use the assignment counts as upper bounds and retain their individual parities, as in [the parity construction](ports.md#2-terminal-multiplicities-in-the-routing-forest). The individual assignments provide a feasible separated system by splitting the end occurrences.

Minimize in \(U'\). From any x end, the first S hit on its paired trail is reached inside its own piece. Before this hit there may be an internal revisit to x. Start at the last such visit. The resulting proper passage through W contains F by separation of the protected occurrences. It has more than a steps by the bold assertion. Therefore \(m'\gtrsim ma\), allowing two x ends per paired trail.

Adjoin these new edges and the corresponding stems to K. Every vertex outside the old connected part now has even degree. At a new x one end incidence and a stem meet, and at S off that part endpoint use is even. Any component still disjoint from the old connected part would contain no x, so deleting it preserves all endpoint conditions, including the even caps, and decreases cost. Thus the nontrivial part is connected. It has no new bridge because every shore off the old part has even degree sum. Every new edge therefore lies on some real simple cycle. The old stems cost \(O(m L^2)=o(m')\) edges. Their open portions lie **outside** \(U'\). In \(U'\) the older support has only contact sites, all protected. The marks, end counts, branch degrees and contact cuts together cost \(O(m)\). Retain unused protected sites as isolates in K. No degree bound, fold, or payment for the number of incidences to a deleted label has been used.

## 6. Uniformity and accounting

In both steps the next support has at most \(3m'\) edges. With \(b'=C_0 m\) for a sufficiently large fixed \(C_0\), all bounds of §3 hold again. One can choose the constants uniformly. At the matching step the entire old support has at most \(3m\) edges, and its nontrivial sites number at most \(3m+1\). The inherited isolated sites and marks cost \(O(b)=o(m)\). At the sparse step the contacts cost \(O(m)\) with an absolute coefficient and the old stem interiors disappear from the domain. The new forest degree cost is bounded by a constant times the end count. Thus summing old error constants at every stage is unnecessary.

Use \(R'=R/\Lambda^4\). Since \(m'\gtrsim mR/\Lambda^3\), the next lower ratio holds for large H. Take \(\lfloor\log H/(30\log\Lambda)\rfloor\) steps. At each one \(R\ge H^{1/3}\) and \(m'\ge mH^{1/4}\) eventually. The initial \(m\gtrsim MH\) and the universal \(m'\le 2n\) prove (2). This is a single finite-graph growth argument on each sufficiently large member of a denial sequence. No asymptotic pricing constant is reselected inside the iteration.

If all F possess the common usable prefixes of [ports §1](ports.md#1-results), use one scale for (3) directly with the common choices. Then \(q=1\), Z is unnecessary and the stronger exponent \(\delta\log^2 H\) follows by the fixed-\(\Lambda\) argument there. Without common prefixes the displayed (2) uses only individual maxima. In both cases this is an **order lower bound**, not an unconditional upper bound for M. It says nothing by itself about a finite least obstruction.
