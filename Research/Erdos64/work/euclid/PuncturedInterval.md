# Every large gap after deletion requires a large internal cycle

2 January 2027 UTC. **Conditional theorem.** Use [ApexSections](ApexSections.md) and the end-change argument in [Mabel path_sections §§3,5](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/path_sections.md). No upper bound on the greatest price relative to the gap is needed.

## 1. Statement

In a finite simple dyadic-free graph G of order \(n\le2N\), remove any set Y of h sites. Take one connected component F of the remainder and any two different s,t in it. Count z sites in F below degree three **in G**, and put \(c=\max(3,\operatorname{circ}F)\). If desired charge only the members of Y actually touching F, using that count for h. Let d,p be the true minimum and maximum simple s,t prices in F. For every fixed \(\epsilon>0\), with constants uniform on the assumptions of ApexSections, the menu contains
\[
       \boxed{\qquad [d+B,\ p-B]_{\mathbb Z},\qquad
                     B=C_\epsilon n^\epsilon c(1+h+z).\qquad}   \tag{1}
\]
It also has an interval of signed excess at least \(a p-B\) with some \(a>0\). The intervals need not be the same. One can replace n by the order of F together with its actual Y neighbors and use only the incidences into F at those neighbors.

In particular for **any** missing integer r between the extrema,
\[
            \min(r-d,p-r)\ll_\epsilon n^\epsilon c(1+h+z).
\]
For two adjacent achieved prices \(u<v\) this bounds \(v-u\) by \(2B+2\). The bound cannot be circumvented by placing another huge maximum beyond the specified gap. If an exterior test disjoint from F internally and on edges supplies a full interval of excess at least \(-b\), \(b\ge0\), then \(p\ll_\epsilon b+B\), since the two intervals at that pair add independently.

## 2. A bounded reserve of usable sections

We can reduce \(\epsilon\) to be below \(1/4\). The signed assertion follows from [PuncturedCircumference §§2–5](PuncturedCircumference.md) for one path at a smaller exponent, including the trivial bound \(-p\) when its length hypothesis fails. Work now with \(T=\lceil c n^{\epsilon/3}\rceil\). Use a longest s,t path P and its true panel path of the cited Mabel result. If \(p=O_\epsilon(T(1+z+h\log(2n)))\) the conclusion follows by enlarging the constant. All direct fixed-order exceptions can also be absorbed. Hence assume p exceeds this quantity by a sufficiently large fixed factor. Then \(h<N\) at large n.

Select sections with transition targets \(2iT,(2i+1)T\) for \(1\le i\le L\), where L is largest with \((2L+3)T\le p\). Each transition can be taken within \(3c\) above its target. As in PuncturedCircumference §4 at most
\[
                              j=z+4+2h\lceil\log_2(2n)\rceil
\]
tests need be set aside. The others fold successfully with at most six sites charged before deleting the one folded label. The actual internal circumference is at most c, actual maximum \(T+O(c)\). Use ApexSections with upper order parameter n and exponent \(\epsilon/5\). Uniformly each retained section has a real interval of width at least \(\alpha T/2\) in the **unfolded ordinary section**, with the upper price within \(o(T)\) of the original P span. Indeed its maximum differs from that span by \(O(c)\), using the shoulder calculation. Take the **first** \(K=\lceil100/\alpha\rceil\) retained sections and let \(i_0\le j+K\) be the index of the last of these. The chosen size threshold ensures that many exist.

Only these K sections will ever be adjusted. This is why the qualitative \(o(T)\) loss at the upper endpoint does not accumulate over \(p/T\) calls.

## 3. One real change to a shortest suffix

For each \(i_0\le i\le L\) use the two split targets
\[
                    (2i+1)T+10c,\qquad (2i+1)T+50c
\]
to make the fixed-prefix and shortest-suffix path of path_sections §3. Keep P to the first hit of the earlier split, use a shortest connection in the intervening panels to the last hit of the second split by one fixed shortest s,t path Q, and retain the rest of Q. These actual paths have prices \(b_i\), and set \(b_{L+1}=p\). In the notation of the cited calculation the transition coordinate on Q at the later split is \(r_i'\), so
\[
    b_i=(2i+1)T+d-r_i'+O(60c),\qquad
          |b_{i+1}-b_i|\le 8T,\qquad b_{i_0}\le d+(2i_0+2)T .
\]
The transition coordinates are nondecreasing with successive increases at most \(2T+5c\). The last jump uses the remaining P length and the same two-contact connection. All K sections still occur on the preserved part of P, disjoint from the new connection and suffix by the separated interfaces. For each i their K intervals can be used simultaneously with that outside route. Thus every integer from \(b_i-20T\) through \(b_i-T\) occurs. The sum of the K upper losses is at most T for large n, and their widths sum to at least \(50T\).

These intervals overlap at every step even if the \(b_i\) are not monotone. They prove (1), since \((j+K+1)T\ll_\epsilon B\), absorbing fixed coefficients into \(C_\epsilon\). No extra label used in any local test survives as a visited internal site.

## 4. One common price for many prescribed pairs

The same B works for **every** pair in the chosen F, all using the same c and z. Consequently for any disjointness-free list of demands with \(d_{ij}\le r-B,\ p_{ij}\ge r+B\), the prescribed integer r is available at each. For disjoint tests inside different ordinary components with actual external interfaces one may use those choices independently. For overlapping demands inside one F a common price is not a simultaneous linkage.

For an actual proper label pair if there are no edges between labels, remove all other labels and retain the two ends with their true incidences. The result then applies with the circumference of that retained graph. To use the smaller **open** circumference one can fix endpoint incidence edges as well and apply the test inside the connected open component at their two different feet. This last version uses the extrema at those very incidences, adding two to both. It does not interchange a minimum at one entrance with a maximum at another.

## 5. Removing the incidence qualification by closing at a real label

In fact suppose F is a connected open graph with its actual incidences to a set Y of h used labels and no label-label edges. Take z open lows counted with those incidences. Still use only \(c=c(F)\) for the circumference, before restoring **any** of the labels. For each pair of **different feet of one label**, all F prices between those feet cost \(O(B)\). Indeed their two edges to the same label give a true exterior path of cost two. Use the signed conclusion of §1 at those two feet. Assign maximum and minimum zero at identical feet.

For any two fixed different labels x,y, write \(d^\circ,p^\circ\) for their actual proper extrema. Changing one incidence while keeping the other fixed changes the ordinary minimum by at most \(O(B)\) by the metric triangle inequality. The same is true of the maximum by the longest-path triangle, now in the actual connected F. Consequently **every** choice of the two incidences has minimum at most \(d^\circ+O(B)\) and maximum at least \(p^\circ-O(B)\), with the two endpoint edges included. In the case of coinciding feet the price two is the only price at those incidences, and this inequality already makes the assertion below vacuous there. Otherwise apply (1) to their two feet.

Thus for some fixed \(C\) after fixing the input tolerances, **every** proper price in
\[
                            [d^\circ+C B,\ p^\circ-C B]
\]
can be realized with **any prescribed pair of actual incidences** at x,y. Moreover at a choice realizing \(p^\circ\), §1 gives a proper interval of excess at least \(a p^\circ-O(B)\) after translating by two, including the trivial bounded case. This is at the prescribed label pair, and costs only the open circumference. A different proper pair can still require overlapping ordinary sites.
