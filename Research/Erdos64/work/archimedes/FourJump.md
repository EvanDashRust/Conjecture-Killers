# Four real shortcuts, and the obstruction at a repeated physical destination

## 1. A gap bound

Take the hypotheses of [M/jump_prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/c0931256c53849bd580cfed457e80369c931b811/Research/Erdos64/work/mabel_ii/expansion/jump_prices.md), in particular a simple 2-connected dyadic-free X of order \(n\le2N\), original low count z, the strict numerical comparisons, and protected intervals of **any fixed slope**. At fixed \(c>0\) let
\[
                        T=z\ln^2(2n)+n^c .
\]
The quantitative substitute from that note can also be used with its extra rate hypotheses. Assume one of the following.

* The maximum degree of X is bounded by a fixed constant. Put \(T'=T\).
* Use the actual component distance repair
\[
           d_{X-J}(v,w)\le d_X(v,w)+O_j(z+n^{1-\beta})               \tag{1}
\]
  for \(v,w\) in the same surviving component and \(|J|\le j\), for each fixed j, at a fixed \(0<\beta<1\). Put \(T'=T+n^{1-\beta}\). Degrees are unrestricted.

For every fixed \(\epsilon>0\) and consecutive attainable prices \(a<b\) we obtain
\[
                        \boxed{b\le(1+\epsilon)a+O_\epsilon(T')}       \tag{2}
\]
for ordinary simple paths between two prescribed terminals, cycles through one prescribed edge, and the list of all cycle lengths. For a connected open region having exactly two actual exterior contacts, its **proper** lengths obey (2) with \(T'+h\) in the error when there is a genuine exterior connector of length at most h. On the union of proper prices over an arbitrary number of labels, with such a connector at the pair attaining the least high price, we obtain
\[
                        \boxed{b\le(3/2+\epsilon)a+O_\epsilon(T'+h).}   \tag{3}
\]
No attempt is made here to force an exact missing power from a sublinear gap alone.

The repair input at unrestricted degree is [M/radial_repair §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/c0931256c53849bd580cfed457e80369c931b811/Research/Erdos64/work/mabel_ii/expansion/radial_repair.md#1-statements), including the guarded path and signed estimates there at \(\beta>1/2\). The proof also admits any fixed \(1/2<\beta<p/(1+p)\), \(p=1/(1-\delta)\), with the extra [signed-rate inputs](https://github.com/EvanDashRust/Conjecture-Killers/blob/c0931256c53849bd580cfed457e80369c931b811/Research/Erdos64/work/mabel_ii/expansion/radial_signed_rate.md#1-result). Indeed in [the isolation calculation §§3–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/c0931256c53849bd580cfed457e80369c931b811/Research/Erdos64/work/mabel_ii/expansion/radial_contact_layers.md#3-isolating-the-long-parts-off-a), at \(j=O(1)\) one uses \(r\asymp n^{1/(1+p)}\), so both the margin and cut charges are \(O_j(z+n^{1/(1+p)})\), absorbed by the new signed error. Apply physical repair with just one prescribed pair. No exponent at equality is asserted. A version without either extra assumption is the explicit hub alternative of §6.

## 2. The least high path and its contacts

On a denial sequence put \(g=b-a\), so \(T'=o(g)\), and \(h=o(g)\) when used. We can take the limit \(b/g\to L<\infty\), and \(L<3\) for (3). Take a path P attaining b. In a cycle test remove a designated edge of the b-cycle, reducing a and b by one for the path argument, with that edge forbidden. A proper test retains just the ordinary region and the actual two end incidences are allowed to vary. A jump is an ear otherwise off P joining positions \(i<j\), of price r strictly less than \(j-i\), admissible in this test. The direct edge between two exterior labels is not an admissible proper replacement. Thus
\[
                              j-i\ge g+r.                            \tag{4}
\]
Every price is physical, without a walk through an additional P site. In particular two jump interiors meeting in one vertex give a connection between any two distinct selected tips, at cost at most the sum of the two prices, otherwise off P, by using their approaches and erasing loops. For positions at a fixed positive limiting separation below 1 in coordinates divided by g, this is impossible at cost \(o(g)\). This last use concerns two tips **inside one small interval**, never the two outer labels together.

Use the limiting set S of pairs of coordinates of jumps of cost \(o(g)\), as in M/jump_prices §2. Pass to a subsequence making the finite sets of scaled triples for prices at most g converge, allowing empty sets. Use the points at limiting height zero. Every limit of jumps of costs \(o(g)\) is in S, and each point of S is attained along the entire subsequence in that limit.

Here are the exact cover consequences needed from M §§3–4.

1. In the cycle and two-contact proper tests the two projections together cover \([0,L]\). In the many-contact proper test they cover the two end intervals \([0,1]\) and \([L-1,L]\), taken inside \([0,L]\).
2. In the ordinary terminal test S is nonempty and one may use a whole component I of the union of its closed chord intervals. The projections cover I, with every tip in I paired inside I.

For clarity the proof works at arbitrary fixed finite L. A clean open subinterval of the required cover would contain a geodesic subarc of length \(\alpha g\) within rounding, at small fixed \(\alpha>0\). A shorter approach cannot first shorten at another P visit there without a jump. In the proper problem an early escape at a third label requires both continuations to be low, putting the last tip between \(g\) and \(a\) up to the respective inward margins. In the cycle problem the forbidden edge cannot be reached. The protected choices at the geodesic avoid the rest of P by the same check and can be taken through a fixed upper multiple greater than \(100(L+1)/\alpha\). The actual closure gives a dyadic. In the ordinary problem close the subarc within a covering jump, which is missed by the protected choices since both its tips are outside the interval by a fixed margin. If S is empty use the two-route comparison of [M/radial_jump_gap §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/c0931256c53849bd580cfed457e80369c931b811/Research/Erdos64/work/mabel_ii/expansion/radial_jump_gap.md#6-ordinary-terminal-prices-with-no-fixed-short-closing-path), taking its fixed parameter M larger than \(100(L+1)\) as well as its slope threshold. There are no jumps through any fixed multiple of its \(o(g)\) test scale. The resulting \(b\le(1+6/M)a+o(g)\) is impossible. These are fixed choices after taking the limit, with no slope growing along the sequence.

## 3. A robust supply of actual destinations

There are integers \(r_n=o(g)\) so that the projections required in §2 are approximated uniformly, to \(o(1)\) in scaled coordinates, by jumps of cost at most \(r_n\). Use compactness or the Hausdorff distance in the preceding construction. Enlarge to a second cutoff
\[
                   R_n=3r_n+\lceil\sqrt{g\max(1,T')}\rceil=o(g).
\]
On the interval under consideration, consider rational open boxes in the plane of ordered tip coordinates. In each form the graph of jumps at cost at most \(R_n\) with scaled pairs in that box. Its vertices are the **actual P sites**. By a countable diagonal subsequence the matching numbers in each box are either bounded or tend to infinity. Call a pair robust if every rational box around it has the second property. The robust set is closed and contained in S.

**Claim.** The projections of robust pairs still cover the same intervals. Suppose there is a small open interval J of required coverage, with closure away from the ends and, for many labels, contained in the strict outer zone, missing those projections. Compactness supplies finitely many bounded-matching boxes covering all possible \(R_n\)-jump pairs with a tip in a smaller closed interval inside J, for large n. Indeed cover the compact subset of S first, since any escaping sequence has a limit in S. The endpoints of maximal matchings in these boxes give a set H of at most a fixed j actual P sites meeting all these jumps **at a tip**. Pass to a subsequence fixing the limiting locations of these sites and choose a still smaller open interval J' avoiding them, of length below \(1/4\), with a positive margin inside the covered interval.

There are arbitrarily many fixed distinct positions of J' with approximating jumps of cost at most \(r_n\). Their variable tips are outside H. Hence the other tips are in H. For a bounded degree hypothesis, choose more than j times that bound. Two at the same site must share its incident edge. If the edge goes directly to their respective distinct starts this is impossible. Otherwise they have a common open site, violating (4) at the two near distinct starts.

For arbitrary degrees take more than j starts, and two sharing an actual final site. Their distance in X is at most \(2r_n\). They lie in the same component of \(X-H\) since the **whole P subinterval** between them survives. By (1) they can be joined avoiding H at cost at most \(2r_n+O_j(T')\le R_n\) eventually. Follow this path from one start. Until its first shortening between successive P visits, the absolute coordinate displacements sum to at most the price already spent. Thus the first shortening starts in J, indeed in the smaller covered interval. Such a shortening must occur since the desired two tips are a fixed positive scaled distance apart. A forbidden edge cannot be reached first. In a proper problem neither terminal can be reached before the shortening, and an escape to a third label is excluded by the two-continuation test in the strict outer zone. The shortening therefore gives an admissible \(R_n\)-jump with neither tip in H. This contradicts the finite cover. The claim follows by closedness, including endpoints.

The second scale matters. An \(r_n\)-jump need not survive the deletion at price \(r_n\). The new jumps are only required to beat a larger cutoff still negligible compared with g.

## 4. No interleaving of two accumulating robust pairs

Use the accumulation set A of the robust set, so every neighborhood of its points contains infinitely many robust pairs. Its projections cover the same required intervals. Indeed isolated pairs are countable in the plane, and the projections of A are compact. Missing a nonempty open piece cannot be repaired by countably many projected points.

Suppose two members of A have tips \(a<b<c<d\) in the interleaving pairs \((a,c),(b,d)\). Use four disjoint small coordinate intervals about these points, each of width less than \(1/20\), in the same order. Inside each of the two corresponding boxes select **four distinct robust pairs** which differ at one common choice of coordinate, possibly the second. This is possible since at least one projection of the local infinite set is infinite. Pass to smaller boxes separating those four values by positive fixed margins. At large n select one actual jump in each small box, with both physical ends different from all previously selected ends, using the unbounded matching numbers. The two ends in one coordinate band may coincide in the **limit**, but are distinct physical vertices.

Inside each group of four the open jump portions are disjoint. A meeting contradicts (4) using the separated coordinate of that group. Also, a jump of one group cannot meet two of the other group in open sites. Otherwise join the two separated-coordinate tips of the other group via the two approaches and the intervening part of the first jump, erasing loops, for the very same contradiction. Thus choose two in one group and then two surviving disjoint ones in the other. These are four genuinely independent ears off P.

Within either chosen pair the two jumps must be nested. If the tips were strictly increasing at both ends, the one reversal using both jumps gives an allowed price with saving equal to the sum of the two coordinate differences **in edges** less the two jump prices. This is positive, since one separation is macroscopic, and strictly less than g. It is impossible by the gap. Therefore the actual tip order and jump list have the form
\[
    a_0<a_1<b_0<b_1<c_0<c_1<d_0<d_1,\qquad
    a_0c_1,\ a_1c_0,\ b_0d_1,\ b_1d_0 .
\]
The notation for each link means its physical ear. Retain the P prefix to \(a_0\), then travel
\[
        a_0\ \longrightarrow\ c_1
           \ \xrightarrow{P}\ d_0
           \ \longrightarrow\ b_1
           \ \xrightarrow{P}\ c_0
           \ \longrightarrow\ a_1
           \ \xrightarrow{P}\ b_0
           \ \longrightarrow\ d_1
\]
and finish with the P suffix. The four ordinary P portions between consecutive paired tips in the **same** band are the only omitted edges of P. Every other used P site occurs once and all open ear sites are private. The replacement is simple and achieves saving
\[
        (a_1-a_0)+(b_1-b_0)+(c_1-c_0)+(d_1-d_0)
                 -\sum_{\text{four ears}}|E(\text{ear})|.
\]
This belongs strictly to \((0,g)\) at large n. The middle links on P are nonempty. Neither the proper rule nor the removed edge is violated. This proves the claimed noninterleaving. One nested pair alone would have left a separate circuit. The other pair rejoins it.

## 5. The shortest remaining chord

A nonempty compact collection of noninterleaving pairs of spans at least one has a shortest span. Its open interval contains no tip of any member. Such a tip could only be paired to another point of the closed shortest interval, making a shorter span, or to a point strictly outside, interleaving. This contradicts full projection coverage. In the ordinary terminal case restrict A to the component from §2. All pairs there have both tips in that component and the same reasoning applies. In the many-label case a missing open interval of length at least one cannot fit between the covered end intervals when \(L<3\). This proves (2) and (3).

## 6. What a lower-scale counterexample would have to do

Even without (1) or a degree hypothesis, §§2,4,5 have a consequence when \(T+h=o(g)\) in the indicated denial regimes. Use any enlarged cutoff still \(o(g)\) containing \(3r_n\). The robust pairs cannot cover the required intervals. The finite cover from §3 therefore exists on an open interval, with a genuinely bounded number of actual P destinations and a dense family of variable starts approaching them. The starts can be chosen at any fixed finite number of separated positions there. The open approaches from these positions are disjoint by (4). For two that end at the same physical hub, every path between the starts avoiding the covering set costs more than the enlarged cutoff, even though they remain connected by the P subinterval. Otherwise the first-shortening proof would supply a new jump. This is a statement about a **common small deletion**, not a separate forbidden vertex per pair.

In fact one may insist on surviving distance at least a fixed fraction of g on such a subinterval along a subsequence. To see this, perform the same diagonal test on rational boxes using the following stronger definition of robustness. In a box require, for every fixed j, matchings of size at least j at prices \(o(g)\). For each box and j take the least normalized maximum price of such a matching, with infinity for no matching; pass to convergent extended-real subsequences for all these values. A nonrobust box now has a bounded matching number below some fixed positive cost fraction. The finite covering uses just finitely many boxes, hence admits a common positive fraction. In §4 only finitely many jumps, each of cost \(o(g)\), are needed and they can be selected with distinct tips as before. Choose the subinterval short and with its margin to the boundary larger than a still smaller fixed fraction. Any path of at most this smaller fraction times g missing H still fails the first-shortening test. This gives an additive detour \(\Omega(g)\) after deleting the same bounded set H.

The conclusion uses the true order of P, the prohibition on a **single** shorter path, and actual jump intersections. It neither assumes a second disjoint completion for the same hub nor adds independent price changes on incompatible alternatives.

## 7. The actual degree cost

There is an intermediate version with \(T'=T+\Delta\Lambda\), where \(\Lambda\) is the largest cycle length used by a short generating set in X, and \(\Delta\) is its true maximum degree. One can even use just the degrees along the tested P in the additional term.

Indeed for any removed vertices H and connected pair u,v of the same surviving component let R be a shortest u,v path before deletion. Together with an arbitrary path in the surviving component it gives an even edge set by symmetric difference. Project the cycle space onto all edges incident with H. Its rank is at most \(\sum_{h\in H}\deg_X h\). A subset of the generating cycles of that cardinality spans the image. Add to R a subfamily realizing its own incidence projection, by symmetric difference. The result has no removed edge, retains u,v as its only odd sites and therefore contains a path between them. In particular
\[
                     d_{X-H}(u,v)
                    \le d_X(u,v)+\Lambda\sum_{h\in H}\deg_X h .
\]
This is a binary repair of one ordinary connection. Repeated edges are not billed twice in the conclusion. Thus under the guarded generator hierarchy (2) holds above any fixed power exceeding the maximum degree exponent, allowing fixed positive exponent slack. This includes polylogarithmic maximum degree and uses no moment hypothesis for the deleted vertices. Conversely at lower scales a bounded cover H in §6 must contain a **specific actual P site** of degree \(\Omega(g/\Lambda)\). It cannot be inferred solely from a large number of matched endpoints elsewhere.
