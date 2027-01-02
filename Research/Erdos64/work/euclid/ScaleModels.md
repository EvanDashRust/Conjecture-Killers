# A physical scale family blocking two-color tests

2 January 2027 UTC. Level 4 simplicial graph examples with ordinary bivalents. **No minimum-degree counterexample.** The purpose is to identify which conjunctions of the price, compatibility and fold constraints can occur in one graph, and to expose an obstruction to promotion. See [the general comparison](InjectiveClosures.md) and [the generator](scales.py).

## 1. Geometry

Take \(d\ge128\) dyadic, \(m=d/32\). Start with a route Q with coordinates 0 through d. Add a private triangle tip on each edge starting at positions 2 and 5. Between the two ends install a separate bank in series with choices
\[
               (1,2),\qquad m\text{ copies of }(2,4),
                         \qquad m\text{ copies of }(2,5).
\]
Each pair means two internally disjoint new paths with the indicated lengths. The only cycles within the bank have lengths 3,6,7. Its full price set is the integer interval \([4m+1,9m+2]\). The unit option first joins the consecutive translates by two, and the resulting width permits all translates by three. Thus \(W=5m+1,\ E=m\), and
\[
                 T_Q=2,\qquad B=2d-d-(9m+2)-1=d-9m-3.
\]
The receiver excludes the bank edges and its private sites.

Use r groups, \(1\le r\le\lfloor(d-8)/80\rfloor\). Group i, indexed from zero, uses the six actual contacts
\[
                       x_j=8+80i+14j,\qquad 0\le j\le5 .
\]
Join \(x_0,x_1\) by a separate path of length 15 and let v be its position 7. Make a common ordinary hub c. Connect c to each of \(x_0,\ldots,x_5,v\) by an independent arm with prices described next. All new ordinary sites are private except the specified joints. Off Q this entire group is a single connected owner.

For group i choose dyadics P and T, \(P\ge128,\ T\ge4P\), denoting them by \(P_i,T_i\) when needed. Begin each arm with a base path of length \(P-3\). Give it three independent triangle options in its first fourteen edges. Specifically, take three successive two-edge stems followed each time by a triangle with the one-edge transit on the base, then five base edges. In parallel to the next eight base edges put a fresh path of length \(T-3\), giving this replacement three triangle options at the same initial offsets. The final \(P-25\) base edges are unchanged. Thus each arm has exactly the price set
\[
              A=[P-3,P]\ \cup\ [T+P-14,T+P-8].
\]
All nontriangle internal arm cycles have length between \(T+5\) and \(T+8\). In particular no internal cycle is dyadic. The high-degree sites have no high-degree neighbor.

Choose scales so that
\[
       S_i=d+9m+4+15r+\sum_{j<i}2(P_j+T_j)<2P_i,
                       \qquad 2P_i+S_i<T_i .                       \tag{1}
\]
For example start at \(P_0=8d\), take \(T_i=dP_i\), \(P_{i+1}=16T_i\). The previous sum is then less than \(P_i/2\) by geometric growth. One may increase the factors further, even with the first scale bounded and a later one arbitrarily large.

## 2. Exact avoidance in the physical graph

The owner contacts other than v are on Q, while v has distance at least seven to either end of its short corridor. Every simple cycle visiting a hub uses exactly two full arms there. Indeed those arms have unique first edges at the hub, and no other exit before their opposite end. Take the largest index of a visited hub. The rest of this cycle costs between 7 and \(S_i\). For the lower bound, its two actual arm ends are different and separated by at least seven outside that hub. For the upper bound, the remaining Q edges cost at most d, the global tips at most two extra units, the bank at most \(9m+2\), short corridors at most \(15r\), and each earlier hub at most two of its arms. An unused arm cannot supply an interior detour between other sites.

The two arms at the largest hub contribute either \([2P-6,2P]\), an amount in \([T+2P-17,T+2P-8]\), or an amount in \([2T+2P-28,2T+2P-16]\). Adding the remainder puts the three cases strictly between \(2P,4P\), between \(T,2T\), or between \(2T,4T\), respectively, by (1). No dyadic occurs.

Without a hub visit, any cycle not internal to an arm or the bank is a triangle, a short corridor closed along Q (length 29), or a full crossing with the bank. The last lengths lie strictly between d and \(2d\) by (1)'s base expression without the earlier scales. The corridor spans are disjoint and no proper ear shortens Q. Hence Q is an actual shortest receiver passage. The only full-tip options on Q are the two designated tips. All graph vertices have degree at least two. Many have degree exactly two.

## 3. The same witnesses pass the bank and block the binary folds

Every proper owner passage on its original six contacts is either the length 15 between \(x_0,x_1\) or has price in
\[
                   (A+A)+\{0,7,8\}.
\]
The exact menu depends on the ends. In particular every contact pair has the **whole** \(A+A\), via c without the short corridor. All high passages in the same owner meet c. There is a common gap between 15 and \(2P-6\). After deleting the ordinary union of low paths and taking its new contacts, the high-only component has seven contacts (including v), and every pair has exactly \(A+A\). The least price, maximum price and ratio there are
\[
          2P-6,\qquad 2T+2P-16,\qquad (2T+2P-16)/(2P-6).
\]
This diverges with \(T/P\) at **every** pair. The original different-label high minima are also \(2P-6\). The upward alternatives are not forced to interpolate. The forbidden intermediate band between the two arm choices can be arbitrarily long. Every incidence at a new contact has the same large maximum toward any other incidence of another contact. The original minimum-degree condition for the analytical high-band estimates is absent.

A proper ear avoiding the hub gains one. Any ear visiting it gains at least \(2P-6-70>W+T_Q+1\). Thus no such high gain is absorbable in V868's prefix test. Every subset of short corridors and global tips is independently insertable. After subtracting the actually consumed tips its net gain is at most r, which fits \(B-T_Q\). This checks every eligible prefix. In V859's separate growing-cutoff saturation every low gain is below any \(K\ge2\) and every high gain is above the initial width plus one. For large d one may take \(K=\lfloor\sqrt d\rfloor\), a span allowance 70, \(a=K+69,\ b=W+2\). Then \(b>6a+4\) eventually and \(a/b\to0\). With maximal r, linearly many Q sites have only such expensive owners. This is a statement about their actual incidences, not a claim that every Q site is full.

Any selected family with at least six labels includes a whole group, since the two tip children alone have only four labels. Every pair of its six labels has a proper powered path at \(2P\), so no two-coloring can pass even the one-path clauses. The high-only test after low deletion has the same obstruction on seven labels. Its pair menus contain \(2P,2P-1,2P-2\) simultaneously as options. Hence a one-group fold, a one-edge closure and a two-edge closure can each be witnessed, including an adjacent pair in any one odd-cycle closure. The different price choices need not be disjoint. The high-only packing is exactly one.

This obstruction also persists after deleting the open part of **any shortest** passage of the high-only test. By symmetry the two arms used are arbitrary. Their shortest choices are unique base paths. The other five arms become children with menus A. Each used arm leaves three private tip children of price two and its remote bypass with menu \([T-3,T]\). Each of the thirteen children has two contacts, allowing repetition of the original hub. Every type forces separation, by a conflict or a powered option. Two of one type give equal-powered paths with disjoint interiors. A tip together with either other type also blocks the fold, since the other type supplies a price two below its power. Every selection reaching six actual contacts uses at least three children, so one of these obstructions occurs. This covers the two levels specified here. It does not purport to satisfy all comparisons in H.

## 4. A genuine obstruction to promotion

Take three groups and assign their corresponding six labels to six new vertices, once per owner. No two labels inside an owner coalesce. Cross-owner simple cycles must visit at least two owners. They have at most six proper passages. A low passage costs 15 and at most one high passage from each owner occurs because all such passages visit its own c. Each high passage includes at most eight extra units from a corridor. With \(h=6\), \(d_0=a=15\) and \(M_i=2(T_i+P_i)\), condition (2) of [InjectiveClosures](InjectiveClosures.md) follows from (1), since \(8+90\le d+9m+4+15r\). Hence this six-vertex grouping is dyadic-free. Each new vertex has degree at least three over the chosen copies. The transformation leaves the ordinary degree defects unchanged.

Consequently no actual minimum with three owners of the stated **compatible high-subtotal and low-price types**, and the degree and order guards of InjectiveClosures, can survive. This is stronger than testing any one binary core. An owner acquiring multiple disjoint high alternatives could evade this proof even with the same pair extrema.

## 5. Reproduction

The [generator](scales.py) represents every wire as a path with fresh private sites. Commands are relative to this directory.

```text
python -B scales.py --literal
python -B scales.py --three --literal --emit host.edges
python -B scales.py --three --mode fold --literal --emit folded.edges
python -B check_scales.py
```

In the three-group instance \(d=256\), \((P_i,T_i)=(256,1024),(2048,8192),(16384,65536)\). The literal host has 654,431 sites, 654,618 edges, 654,091 bivalents and 14,112 distinct cycle lengths. The literal six-color quotient has 654,089 sites, 654,251 edges, 653,783 bivalents and 3,137 distinct cycle lengths. Both pass direct simplicity, connectivity, biconnectivity and no-adjacent-high checks. Both dyadic lists are empty. For the smaller single-group control use \(d=128,P=128,T=1024\).

Exact reduction suppresses degree-two sites and takes sumsets of the two incident networks. When networks become parallel, their cross sums are recorded as internal cycle lengths before taking the union of their end menus. Different current edges retain disjoint private interiors. Thus simple cycles in the remaining graph expand by full sumsets, never by arbitrary products of overlapping alternatives. The optional block-chain step removes the surviving bank edge and computes a terminal sum along the true through blocks. The [test](check_scales.py) compares the reduction to direct simple-cycle enumeration on 142 small graphs and checks 16,010 descendant selections. All checks are at their recorded level.
