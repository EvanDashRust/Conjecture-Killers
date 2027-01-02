# Activating long returns from both ends at almost half their cost

2 January 2027 UTC. In the [common-base estimate](expander_long_ear_bill.md) the charge was at d much smaller than the least ear price. For the **true shortest** nontrivial ears used on missing rows, we can take d almost half that price. Use a narrow range \([d,2d]\) of guarded tests rather than requiring the supports of fixed d-tests to have mutually separated collars. The selection uses distances avoiding all base sites in the open part, which need not be the ambient X distances.

## 1. Statement

Let X be simple, finite and dyadic-free. Fix \(0<\mu\le1,\ 0<\epsilon\le\mu/10\), and write \(\xi=\mu/100\). Take an integer \(d\ge1000/\mu\). Use the [guarded test](aggregate_intervals.md#1-statement-with-a-reusable-input) with these slopes. Its inputs are a connected **induced** subgraph J and two poles at intrinsic distance q. Every site of J missing an X incidence has J-distance at least \(q-1\) from at least one pole. Success requires simple paths in J between the two poles at all integer prices in
\[
                           [(1+\epsilon)q,(2+\mu)q],
\]
with open sites strictly in both intrinsic q-balls. Let \(G_d\) be the maximum sum of q over vertex-disjoint failed tests with \(d\le q\le2d\). This is only a finite definition; no sparsity, order or rank upper bound for \(G_d\) is used.

Let A be a subgraph of X. At m different sites \(x_i\) of A take the minimum \(l_i\) of prices of all paths to a **different** A site with nonempty open part off A, assuming these prices exist. Require
\[
                       l_i\ge L\ge (2+20\xi)d .                  \tag{1}
\]
Let \(B\subseteq A\) be a paid subgraph with c nonempty components including singleton sites. Every site of A must be connected to B in A by a path of length at most \(T\le\xi L\). In particular one can take \(A=B\). Then
\[
              \boxed{\displaystyle
                  m\ll_\mu c-1+\frac{|E(B)|+G_d}{L}.}            \tag{2}
\]
The coefficient in (1) can be taken arbitrarily close to two from above by decreasing \(\xi\) throughout and taking d sufficiently large in terms of \(\xi\). There is no need for separation of the first neighbors or restrictions on coincidences of the other ends.

## 2. A packing at one price scale

For the moment use a bin
\[
                     M\le l_i<(1+\xi)M
\]
at \(M\ge L\). For two different A sites let \(\rho(x,y)\) be the least cost of a path with a nonempty open part outside A, or infinity if none. For x in A and w outside, write \(f_x(w)\) for the distance to w allowing no A site after x. In particular a meeting of two such approaches from different starts at an ordinary site gives a \(\rho\) bound by the sum of their lengths, even if they require loop erasure.

Start with all the bin's sites, mutually at \(\rho\)-distance at least \(\lambda=M\). While \(\lambda<2M\), take a maximal matching of pairs at distance at most \((1+\xi)\lambda\) among the current sites. Drop its ends and increase \(\lambda\) by the factor \(1+\xi\). The remaining sites obey the new separation. There are \(O_\mu(1)\) stages. Select the single stage accounting for the most sites, including as one more possibility the sites still remaining at the end. The selected sites number at least a fixed positive fraction, depending only on \(\mu\), of the bin population.

* At a matching stage use one shortest proper path at each selected pair. Its price is in \([\lambda,(1+\xi)\lambda]\). Keep its first and last
\[
                       h=\lfloor(1-2\xi)\lambda/2\rfloor
\]
steps as arms from their respective ends. Leave the middle fixed, at cost at most \(3\xi\lambda+2\).
* In the final case use one shortest original ear at each selected start. Keep the first \(h=\lfloor(1-2\xi)M\rfloor\) steps and leave the remaining at most \(3\xi M+1\) steps fixed.

In each case \(d\le h<M\) by (1). All arms have \(h\ge0.45M\). Every selected path is a true \(\rho\)-geodesic with internal sites outside A. In particular every initial portion from an end x to an ordinary site w on it has price \(f_x(w)\). Otherwise a shorter approach and the remaining portion could be simplified to give a shorter proper return with the same two ends. We are using all nontrivial returns, irrespective of their first edge.

## 3. Actual inward domains

For every selected arm from x to its h-step site w, take the induced graph J on
\[
         \{x,w\}\ \cup\ \{z\notin V(A): f_x(z)<h\}.
\]
The arm lies in J and has intrinsic length h between its ends at minimum. Each included site with \(f_x<h\) has its shortest approaches available there. J is connected. It has the required guard:

* at x or w the opposite pole is at distance h,
* at any other ordinary site with \(f_x<h-1\), every ordinary neighbor is included and there can be no incidence to another A label, since such a return would have cost less than M.

In fact the latter absence holds even at \(f_x=h-1\). A loss away from x can therefore occur only at distance at least \(h-1\) from x. This is an intrinsic test, not an application of X-geodesicity after deleting A.

The selected J are pairwise vertex-disjoint. A common ordinary site would give a proper approach between two selected starts at price at most \(2h\), less than the initial separation \(\lambda\) of the selected matching stage or \(2M\) in the final case. Other selected paths, including the fixed connectors, miss every open domain they do not use. Indeed at a matching stage each point on a different path has an approach from a nearer selected end of price at most \((1+\xi)\lambda/2\). Adding h is still strictly below \(\lambda\). In the final case use the approach from the other selected start along its own ear of length less than \((1+\xi)M\), giving a sum below \(2M\). Another selected start cannot be the final A contact of such an ear by the same bound. On its own path the portion beyond the arm misses J by the exact values of \(f_x\). This checks all interactions of variable pieces with the portions not used for activation.

Divide the h-step arm into intervals of integer lengths q in \([d,2d]\) by grouping the final remainder with its preceding d steps. On an interval with poles at arm coordinates i and \(i+q\), restrict J to the component on that interval in the intersection of its two open q-balls with the ends restored. This is a guarded induced test in X. An old loss at x is at J-distance \(i+q\ge q\) from the right pole. Any other old loss has J-distance at least \(h-1-i\ge q-1\) from the left. A new loss has the same guard by the ball cut. Distances cannot decrease under restriction. The specified interval is still geodesic there.

Use alternating colors on each arm. For two intervals with one between them, a common test point is impossible by the distance between the extreme poles on this J-geodesic, including the separate restoration of endpoints. The failed length in this bin is therefore at most \(2G_d\). All simultaneous successful choices miss the remainder of their arm outside the tile and one another on open parts by the two open-ball argument in J. In particular, no test path is required to avoid the other A sites by an assumption on its price. Those sites are not in its domain.

## 4. Different price bins with disconnected old bases

Use consecutive bins \(M_j=L(1+\xi)^j\). Split the bin indices into a bounded number (depending on \(\xi\)) of residue classes so successive scales in one class increase by a factor at least \(10/\xi\). Process one class in increasing order. At every bin the paid graph begins with B and certain fixed walks paid at earlier bins. All these walks have both ends in B and consist of an A approach at both ends and one proper path from the earlier selection. The full walk costs at most \(4M_i\) at an earlier bin i.

A current inward domain has **no ordinary site** on an earlier paid walk. Otherwise one could reach an A end of the earlier proper portion at extra cost at most \(4M_i\) outside A. At least one of its two ends differs from the current start. A proper return from the current start would then cost at most \(h+4M_i<M_j\). This contradicts its original minimum. The A approaches of the earlier walk have no ordinary sites at all. This check does not require alternatives at any two successive scales to be compatible.

At the current bin add each selected proper path as a walk between B sites, using the two prescribed approaches in A. Use actual sites with separate fixed edge copies as in [the multigraph calculation](expander_long_ear_bill.md#5-the-accounting-takes-place-on-genuine-cycles). For the first additions choose a forest of the component connections: whenever a walk has ends in different components of the **current paid graph**, include it permanently in that graph. Recheck after each such inclusion until no remaining walk joins different components. Let \(c_j\) count these permanent additions. Their walks, with no variations, are carried forward for later bins. For the analysis at this bin all selected paths are installed, and we allow variations on the permanent additions as well. All walks besides those first \(c_j\) additions have both endpoints already connected, so every edge occurrence on them is cyclic. Full new additions sharing A sites or fixed connectors do not change the argument.

With \(N_j\) selected arms, the total cyclic successful length is at least
\[
                       h(N_j-2c_j)-2G_d .
\]
The fixed edge occurrences cost at most
\[
                 |E(B)|+\sum_{i<j}4M_i c_i+
                              6\xi M_jN_j+2G_d ,
\]
with i in this class only. This includes up to \(2T\) in approaches per selected path and the remaining portions of §2. For each successful step charge value \(\mu/2\). Failure and fixed occurrences cost one per step. The independence in §3 shows that every simple circuit has negative value; otherwise one could use its variable price intervals to obtain a genuine simple dyadic cycle. Each original tile has internally private sites and length at least d, so a digon cannot use it. Averaging over binary even sets gives
\[
   \tfrac{\mu}{2}\{h(N_j-2c_j)-2G_d\}
                \le |E(B)|+\sum_{i<j}4M_i c_i+
                               6\xi M_jN_j+2G_d .
\]
Since \(h\ge0.45M_j\), absorb the fixed charge on \(N_j\). Dividing by \(M_j\) and summing over the class uses
\[
         \sum_j c_j\le c-1,\qquad \sum_j 1/M_j\ll 1/L,\qquad
                       \sum_{j>i} M_i/M_j\le1 .
\]
This gives (2) because each bin selection kept a fixed fraction of its records and the number of classes is fixed. A separate \(c-1\) bill at **each** bin would not justify this conclusion.

When B is connected and all prices lie in a single bin, this proves the direct bound \(m L\ll_\mu |E(B)|+G_d\). At many scales the proof sums the **counts**, without asserting a bound on summed lengths with no scale loss. The earlier [fixed d-collar result](expander_long_ear_bill.md) supplies that different length statement at a larger ratio.

## 5. The missing rows at the same distance as the generator

Use the hypotheses in [the multiple-history argument](expander_long_ear_bill.md#9-different-historical-bases-with-a-common-short-approach), but suppose the first condition there holds through price \(3d\), and the approach allowance \(T\le\xi d\). Do **not** impose its old requirement that the generator be much larger than d. Each listed v has a shortest nontrivial A ear of cost greater than \(3d-T\), since a shorter path could be extended off v to its own local base and simplified retaining its first edge. Existence follows by 2-connectivity as before. Thus (2) with \(L=(3-\xi)d\) gives
\[
          \boxed{\displaystyle
           \#\{\text{listed sites}\}\ll_\mu
                               c(B)-1+(|E(B)|+G_d)/d .}         \tag{3}
\]
All conditions here hold at a positive active depth of [the historical prefix construction](expander_long_ear_bill.md#10-active-prefixes-suffice-at-the-original-generator-threshold) with the four cases tested at **\(D=d\)**. Indeed absence of case 1 excludes prices up to \(4d\) above the low threshold. The two low approaches used at an incomplete component cost \(o(d)\) together. Shrink the fixed displacement candidates so (5) there is at most \(\xi d\) throughout. The enormous price separation from §1 of the earlier argument has been removed in this version.

This pays only the empty and incomplete rows. It does not show that a **failed** guarded section of size d must supply many rows at generator d. It also does not replace the current demand in (3) by failed tests at substantially larger scales.

The [shared finite controls](expander_ear_bill_checks.py) test 90 inward arms and 208 guarded tiles on synthetic hosts, including 18 cases where an ambient shortcut defeats use of the ambient geodesic test on the selected arm. [Receipt](expander_ear_bill_checks.txt).
