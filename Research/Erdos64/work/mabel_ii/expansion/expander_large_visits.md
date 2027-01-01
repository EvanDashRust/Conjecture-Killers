# Paying for repeated visits in the large classes

1 January 2027 UTC. This is the graph step after the [bound on the number of incidences](expander_rich_rank.md). There need be no girth bound between **all** classes. We cut only among small classes. Windows on a minimum price route then control simultaneous visits to larger classes. If minimum routing lost most of the original order, the shortcuts responsible give short return paths for a separate test on the original cycle. Both tests use genuine simple cycles.

## 1. Data and goal

Use the projected blue edges of [the one-edge cutoff](expander_local_ears.md#6-a-stronger-blue-edge-cutoff) and [the class rank test](expander_rich_rank.md#2-application-after-another-short-ear-test). Here is the precise abstract interface needed from them. Use a polynomially bounded number of vertices in t, say at most u, \(L=\lceil\log_2(2u)\rceil=O(\ln t)\), with
\[
 \Gamma=B/A=t^\rho,\qquad 1\le A,\qquad
 W=B/L^2,\quad V=B/L^6,\quad U=B/L^{10},\quad S=B/L^{16}.
\]
The simple graph has red and blue edges. On blue edges write \(w\ge0\) for light price, r for nonnegative integral charge, and \(p=w+A r\) for auxiliary price. All these functions are added along actual traversals. Require \(1\le p_e\le S/L^6\) on every blue edge. The true price is w plus the r individual heavy prices.

Group blue edges by overlap on one or more edges of simple blue cycles of price p at most S, including singleton classes for unused edges. Nonsingleton classes are 2-connected. Assume the following.

* At every blue edge and every simple blue cycle with \(p\le B/2\),
  \[
                              2w<A(1+r).                         \tag{1}
  \]
* Every class has auxiliary circumference at most T with \(S=o(T)\) and \(T=o(k)\). The following signed test is available on any two simple blue cycles of p-price at most \(2T\). For twice the difference of their true prices, adding or subtracting n doubled individual heavy prices, the absolute value z, if \(z\le B\), satisfies \(z<A(1+n)\). No terms of other types are needed.
* Choose a fixed \(0<\delta<\rho\) and put \(D=A t^\delta\). Call a class small if its circumference is at most D, using its single price in place of circumference for a singleton. The small classes have been partitioned into groups such that the subgraph of **all** edges of each group has auxiliary diameter \(o(S)\) and circumference at most D. Distinct groups may share sites.
* There is an original simple cycle \(C_0\) of at least k edges, \(k/(B^2L^{100})\to\infty\), on which each maximal run of small edges stays within one group. In case all edges are small require one group for the entire cycle.

Call nonsingleton classes of circumference greater than D rich. Every edge in a rich class lies on a simple cycle in that same class with
\[
                    p\le100 S,\qquad r\ge c t^\delta             \tag{2}
\]
for a fixed \(c>0\). Indeed at circumference at least \(10S\) use [the fixed-edge lemma](expander_rich_class.md#1-crossing-a-price-threshold-while-keeping-one-edge) with cutoff \(100S\); it gives \(p\ge S\). At smaller circumference keep the edge on a cycle of price at least half the circumference, by two disjoint approaches to a maximum cycle as in that proof. Use (1) in both cases. A nonsmall singleton edge has positive charge by (1).

**Claim.** Keeping the very same red edges, one can choose a simple cycle C satisfying
\[
           J=j+r(C)\ \ge\ k/(B^2L^{100}),\qquad
                              w(C)=o(BJ),                        \tag{3}
\]
where j denotes the number of red edges and the functions w,r count only blue edges. The lower bound may be reduced by an absolute factor without changing the use below. Only the last construction of a cycle needs to retain the charge in (3). No compatibility is assumed between all the arithmetic tests used in obtaining it.

## 2. A window test without a long return

Here and below all distances on a window refer to its **light** price w. A window is a consecutive set of sites with blue consecutive edges from a currently fixed simple cycle, with
\[
                            w\le W,\qquad Ar\le S/100.           \tag{4}
\]
The windows have disjoint sites. Other sites can be added as singleton windows or left out when the test explicitly restricts the contacts to the given windows. In the uses below all sites of the cycle will either be included or treated as specified outside sites as explained in §5.

Here is a convenient version using arbitrary disjoint simple paths as windows, with (4), together with possibly some isolated sites as windows. Let v be the number of windows. Mark any site of a window which can reach a site of a **different** window by a blue path of price at most \(300S\) with open part missing all windows. Include direct edges. In each window choose a maximal set of marked sites at pairwise light separation at least U. Then
\[
                      \#\{\text{chosen sites}\}=O(v).           \tag{5}
\]

To prove this, choose a witnessing path at each selected site. Use [the disjoint grouping construction](expander_rich_circumference.md#3-windows-and-nonlocal-ears) in the blue graph off the windows, counting a direct edge as a private group. It retains at least a fixed fraction of the witnesses with each nonempty interior in one of a disjoint family of connected sets of internal diameter \(O(SL)\). To recall the count, root every witness of nonempty interior at one of its interior sites, retaining multiplicities. Around one root in the remaining graph use radii \((j-1)300S,j300S,(j+1)300S\) at which the outer root count is at most twice the inner root count. Some \(1\le j\le4L\) works by doubling. Keep the paths rooted in the inner ball and remove all paths touching the middle ball, setting that ball aside. The latter paths have roots in the outer ball. Repeat until exhausted. Any two distinct contacts incident with a common kept set can be joined via its interior by a path costing at most \(L^2 S\) eventually. For a private edge use just that edge. If the same direct edge was proposed at both ends keep it only at one end, at most a factor-two loss.

Two selected sites in the same window cannot be incident with one such group. Their window interval and the joining path form a simple cycle of w-price at least U and auxiliary price at most \(W+S/100+L^2S<B/2\), with \(Ar\le S/100+L^2 S=o(U)\), contrary to (1). In particular an edge already on the window cannot produce this conflict since it would cost less than U.

Form the bipartite incidence graph of windows and groups with at least two retained starts, counting one edge for each retained start there. A cycle through \(d\le20L\) windows would join the two indicated sites in each window along its interval and use one private passage in each distinct group. This is simple. Its w-price is at least \(dU\), its p-price at most \(d(W+S/100+L^2 S)<B/2\), and its total \(Ar\le d(S/100+L^2S)=o(dU)\). Again (1) forbids it. The ordinary girth bound gives \(O(v)\) edges since the number of group vertices is at most half the number of edges. More explicitly in the pruned core the [entropy bound](basis_moment.md#3-localizing-the-girth-estimate) gives average degree less than 2.4 for sufficiently large u, since the number of nodes having incidences is at most \(2u\) and girth exceeds \(40L\). Thus edges are at most 1.2 times total nodes, also before pruning.

For the remaining groups take the chosen outside target for each retained start. Independently color windows red or blue for this count only and keep at least a quarter of the arcs, directed from red to blue. A cycle of at most \(20L\) edges in the underlying multigraph would give the same simple-cycle contradiction. On the red windows the starts are different and separated by U. On blue windows repeated targets merely need a trivial passage. The lower bound on light price now uses only half the windows. Parallel pairs are included, as the two different red contacts still produce a genuine simple cycle. The girth bound again gives \(O(v)\) retained arcs. This proves (5).

The change from the [ear test on a short cycle](expander_rich_circumference.md#3-windows-and-nonlocal-ears) is important. Each witness used here has very small **auxiliary** price. Thus the heavy contributions along the witnesses as well as along the window intervals can be paid in (1). There is no need to isolate twice the witness price by closing a large outside route.

## 3. Minimum routing with specified edges

Start with any simple cycle satisfying the small-run condition, and fix all its red edges and any specified collection of blue edges of positive charge, including all nonsmall singleton edges on the cycle. Decompose the rest, in cyclic order, into maximal passages in single rich classes and maximal small runs in single groups. Call either type a passage. We use this operation when there is at least one fixed edge or at least two passages, so every passage has distinct ends.

Minimize total auxiliary price on the passages, fixing their endpoints and cyclic order, realizing each within its own entire class or small group, and requiring one simple cycle with the fixed edges. This is feasible by the original choices. Denote the resulting cycle by C for the moment. Adjacent passages in the same rich class have already been merged unless separated by a fixed edge. Any shortcut between two sites on one passage in its allowed class or group, with open part off C and using no edge of another passage or fixed portion, costs at least their displacement along the passage in auxiliary price. Otherwise substituting it improves the total. This includes a chord. A common edge needs no estimate. We use such a comparison only when the two ends are in an interval cut away from all fixed edges, so the portion cannot be the entire complementary fixed edge. A portion in a distinct passage sharing those same two ends cannot be used as a shortcut within the allowed edge set unless it belongs to that same class or group. Consecutive passages with the same allowed set have already been merged.

Use consecutive windows covering the sites of C, cutting at every fixed edge and subdividing by (4). Open the cyclic order at an arbitrary edge if necessary. To avoid any exceptional fixed edge, make **each fixed endpoint** a singleton window. Use also singleton windows at the arbitrary opening edge's ends if one was used. Then an internal path with every C contact in one nonsingleton window cannot use a fixed edge. For windows with only these initial subdivisions the number is
\[
             O(v_0),\qquad v_0=1+j+r(C)+w(C)/W+A r(C)/S .             \tag{6}
\]
The number of fixed blue edges is at most \(r(C)\). Consecutive windows can be chosen greedily, since the first edge omitted after a maximal window exceeds one of its two bounds on inclusion. The edges incident to the singleton cuts are covered by the fixed cost. Omitted **blue** edges between windows together cost at most \(O(v_0 S)\). With b additional cuts the same counts use \(v_0+b\).

There are two displacement comparisons.

1. Suppose two C contacts in one window are joined by a path of price at most \(300S\) in a single rich class, with all its C contacts in the window. Their light separation is less than U. Split at every C contact. For a proper portion between consecutive visits join it to the intervening window interval. The resulting simple cycle has price at most \(W+S/100+300S<B/2\). By (1) the light displacement is \(O(S)\). If the portion costs less than \(S/10\), its cycle in fact has price less than S. Indeed its \(Ar\le S/100+S/10\) and (1) bounds its light price by \((A+Ar)/2\). Hence **all** intervening window edges are in this very rich class, by the definition of the S-classes. No fixed edge occurs inside the window. Thus this intervening arc lies in one passage, and by minimality its displacement is at most the price spent on the portion. A common edge of C between successive sites of the window satisfies the same inequality. A common edge cannot make a jump through the opening of the cyclic order, by the singleton cuts. There are at most 3000 portions of price at least \(S/10\). Summing gives \(O(S)<U\). A walk with these properties also suffices, by erasing loops.
2. If a window lies within one small passage, a path of price at most \(300S\) in that group with all C contacts in the window has displacement at most \(300S\). Use the same splitting and minimality within this passage directly.

In applying the comparisons at an interior site of a window we will use the following consequence. Suppose the site is at light distance greater than \(4U\) from its window ends and every selected mark of §2. Follow a path of price at most \(300S\) as in either comparison, starting there, allowing it provisionally to leave the window. Its first C contact in another window is impossible. The previous C contact still lies within U by that comparison on the prefix. It could not be a marked site, and a boundary edge of C could not be used either. This also proves the bound on displacement of every C contact reached on the path. For the second comparison the starting window must lie within one small passage.

## 4. Paying for the light length on a minimum routing

Write \(w=w(C)\), \(r=r(C)\). Suppose \(w\ge B(1+j+r)/L\). Otherwise the required small ratio holds whenever \(j+r>0\), and the case \(j+r=0\) will be handled below. More uniformly we only need the following implication:
\[
 w\ge B(1+j+r)/L
 \quad\Longrightarrow\quad
 \text{some cycle retaining all fixed edges has }
     w'=O(w),\quad r'\gtrsim (w/V)t^\delta .                    \tag{7}
\]
In particular \(Vv_0=o(w)\) under this assumption.

First split additionally at both ends of each small passage with light length at least V, making its endpoints singletons. If b counts these passages the mark count is \(O(v_0+b)\). Any window inside one such passage has no site at light distance greater than \(4U\) from its ends and all the selected marks. Indeed take a path within the group between that site and one of the window ends, of price \(o(S)\) by diameter. The second comparison and its consequence force the end within U, a contradiction. Since edge prices are at most S, the total light length of all these long passages is \(O((v_0+b)U)\), including omitted edges. As \(bV\le O((v_0+b)U)\), we have \(b=O(v_0 U/V)\). The entire number of windows remains \(O(v_0)\).

Consider the remaining light intervals at distance greater than \(10V\) from ends and selected marks, discarding also the long small passages. Their total length is \(w-o(w)\). Every such position is within light distance at most \(2V\) of a site on a rich edge of the window. Indeed each remaining small passage costs less than V and each fixed edge was separately cut. Distinct neighboring small groups without an intervening rich or fixed edge are excluded by the small-run condition, which is preserved by the minimum routing. Select sites on these rich edges by a maximal \(6V\)-separated choice per window, among the candidates within \(2V\) of these remaining positions. This gives \(\Omega(w/V)\) and \(O(w/V)\) sites altogether by covering and spacing.

At each site use a rich cycle from (2) through the indicated edge. All C contacts lie in the same window and within U of that site, by the first comparison and its consequence. The test cycles are disjoint. If two meet off C in distinct windows, segments from their latest C contacts to the meeting would give a joining path of price at most \(200S\) between the two windows after loop erasure, hence a mark near the chosen site. In the same window a meeting requires the two tests to be in the same rich class or in different such classes. For the former, the first displacement comparison on their joined walk forbids it. For the latter, an open path between the two contacts, obtained from the test cycles at that meeting, plus its window interval would give a simple blue cycle of price at most \(W+S/100+200S<B/2\) and \(Ar\le S/100+200S\). Its light price exceeds V, contrary to (1). This latter argument works in either case. A meeting on C is excluded by the disjoint contact intervals.

For each test replace the part of C between the first and last contacts in window order by the arc of the test with larger charge. The contacts are distinct since a rich edge was used. All other contacts of that test are on the deleted interval, and the intervals are disjoint. Hence the resulting cycle is simple. It respects the fixed edges and the small-run condition, since the substituted arcs lie wholly in rich classes. Its new light cost is at most \(w+O(S w/V)\), and at least \(c t^\delta/2\) charge is retained per tested arc. This proves (7).

## 5. Recovering order lost in a minimum routing

Let \(K=k/(B^2 L^{100})\). Apply §§3–4 to \(C_0\), fixing **every** blue edge with positive charge and all red edges. The entire cycle cannot be a single rich passage by \(T=o(k)\), or a single small group by its circumference. Thus the required initial decomposition exists. We have \(K\to\infty\).

If the original fixed charge plus j is at least K then the minimum route or (7) already proves (3). More generally if (3) has not followed, this minimum routing has total auxiliary blue price
\[
                                P=o(k/B).                        \tag{8}
\]
Indeed when (7) is used, either it proves (3) or \(w=O(K V/t^\delta)\) and \(j+r\le wL/B\), so \(P=w+Ar=o(k/B)\). Otherwise \(j+r<K,\ w<B(1+j+r)/L\), giving the same conclusion. The original count of positively charged blue edges, their total charge and the number j of red edges are all below K.

For each original passage compare it with its corresponding minimum passage. Read the latter's visits to the former in order. The intervals of original coordinates between consecutive visits cover the original passage, whether or not their orders agree. A proper portion between consecutive visits is a shortcut with open part off that original passage. Together with its spanned interval it is a simple cycle in one rich class or one small group, of auxiliary price at most T or D respectively. A common edge has price at most S. We only use this comparison between the two passages in question. A shortcut may still meet a **different** original passage.

The original blue passages have total light length \(w_0\ge k-j-K\), since every blue edge without charge has light price at least one. The total number of comparison intervals is at most P, since every minimum edge has price at least one. Intervals of light length below B cover at most \(BP=o(k)\). All the other intervals lie in rich passages since \(D<B\). Select disjoint closed intervals from these longer spans with total light length at least \(c w_0\), using greedy longest-first selection in each passage and coverage by triple dilations. Intervals on successive passages might share prescribed end sites. To avoid this, first restrict to one of at most three disjoint subfamilies of the passages retaining at least a third of the covered length, by coloring the cycle of passages. Here the original unfixed passages have only uncharged edges, hence positive light coordinates. There are at most \(w_0/B\) selected intervals.

For a selected interval I denote its own shortcut by Q. It gives a genuine simple cycle \(I\cup Q\) of price at most T, even if Q touches other parts of \(C_0\). To make the arithmetical use of these closures precise, apply §2 to the following windows.

* Cut the entire original cycle \(C_0\) into windows satisfying (4), cutting at all fixed edges and making their endpoints singletons as in §3. Cut additionally at the two ends of each selected interval and make them singletons too. Thus each interval is covered by windows within it and the intervening cut edges.
* Include as separate singleton windows every site of the selected shortcuts that is not already on \(C_0\). Their total number is at most \(2P\). A shortcut site on \(C_0\) outside its own selected interval is already counted as a window contact elsewhere.

The total number of windows is
\[
                     v=O(1+K+w_0/W+w_0/B+P).
\]
In particular \(vV=o(w_0)\) by (8). Use (5) on this family.

We need the displacement comparison for a short blue path of price at most \(300S\) between two sites of one nonsingleton window inside I, with every window contact still in this same window. The path misses the closure Q, including its two ends, by the singleton cuts and the extra singleton windows off \(C_0\). Its light displacement is less than U. Indeed split it at its visits to the window. If the displacement reached U then the proper portions, excluding common edges, would span intervals covering light length at least \(U-300S\). Take disjoint closed coordinate intervals of total light length at least \((U-300S)/3\) by the same greedy argument. The corresponding portions are disjoint since the comparison path was simple, and their interiors miss I and Q. Replace those intervals simultaneously in \(I\cup Q\). Both cycles are simple, and the new price is at most \(T+300S\le2T\). Take twice the difference of the true cycle prices and cancel the heavy terms on the deleted and inserted portions. This uses \(n\le(S/100+300S)/A\) doubled heavy prices and gives a positive value between \(U/2\) and \(2W<B\), impossible by the signed test. The comparison applies also to a walk by first erasing loops.

In the selected intervals the total loss from omitted edges and positions within \(10V\) of window ends or selected marks is \(O(vV)=o(w_0)\). Every edge there belongs to a rich class. We can therefore select \(\Omega(w_0/V)\) sites on rich edges, spaced by \(6V\) inside each window, away from the indicated ends and marks. At each such site take the test (2). Its contacts stay in this window within U of the chosen site: trace its path up to a possible first outside contact and use the last paragraph on the prefix. The preceding window contact would be a mark, impossible. The tests are disjoint by the same meeting argument as in §4, using (1) for a meeting in one window or (5) for different windows. Substituting all high-charge arcs in \(C_0\) is legitimate exactly as there. This gives one simple cycle obeying the small-run condition, with at least
\[
                        c(w_0/V)t^\delta\gg K
\]
charge on its actual blue edges. None of the shortcut closures Q was required to occur in this cycle. Their separate purpose was to allow a price comparison in their own windows.

Finally apply §§3–4 to this last cycle with **all** its charged edges fixed. Their number need not be small at this stage, since (6) pays one window per fixed edge out of the current charge. Every minimum routing still has charge at least K. Either that routing already has \(w<B(1+j+r)/L\), or (7) supplies the required ratio and retains those edges. This proves (3).

The distinction between the two window tests is useful. On a minimum route far-apart visits to the same rich class are allowed, but a short jump over another class has to pay a definite fraction of S. On the original unoptimized cycle no such minimum argument is used. Only the portions that were actually bypassed by a long displacement have been given their own return, and all possible interference with its sites was counted in (8).
