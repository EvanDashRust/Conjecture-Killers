# A single missing range above the shortest price forces many cycle-space directions

1 January 2027 UTC. This strengthens [the one-direction test](gap_direction.md) in the **near-minimum** setting. There is no upper comparison of the distance d with the gap size. The essential change is to cut the low-edge graph at a sphere measured from each terminal, separately, so even a path using different original low routes can be attached at both ends. The maximum price on the full graph can be arbitrarily large relative to the two tested scales.

## 1. Finite statement

Take a connected simple dyadic-free graph G on \(w\le2N\) sites, with N a numerical one-defect cutoff and z sites of degree below three. Let d be the distance between distinct terminals x,y and A a nonnegative integer. Suppose for some integer m
\[
        d\ge64m,\qquad A\le m/8,\qquad
        m\ge1024\lceil\log_2(2w)\rceil
\]
that **no** simple terminal path has price in
\[
                               (d+A,\ d+16m].                      \tag{1}
\]
Let D be the union of all terminal paths of length at most \(d+A\), as a graph with just their edges. Write \(\tau_s(G)\) for the codimension in the binary cycle space of the span of all simple cycles of length at most s. Then
\[
 \boxed{\qquad \#\{v\in V(D):\deg_D v<3\}\ge d/25,\qquad
                 2\tau_{15m}(G)+z+3\ge d/25 .\qquad}             \tag{2}
\]
The 3 may be omitted in a 2-connected graph or at strict order \(w<N\). The only dyadic-free numerical input to the first bound is the [proper crossing estimate](../../astra63/weighted_crossing.md#application-to-proper-crossings), in the [explicit form (W)](shared_margin.md#3-local-uniform-inputs-before-scale-selection), with zero weights. The conclusion does not assume a large gap above **every** price or the absence of all large price differences.

## 2. Two opposite spheres

Measure \(f(v)=d_G(x,v)\) and \(g(v)=d_G(y,v)\). Every site of D satisfies
\[
                           d\le f+g\le d+A .
\]
For \(i=0,2m,4m,\ldots\) with \(i+2m\le d\), put \(j=i+m\) and take the open region in D
\[
                       F_i=\{v:f(v)>i,\ g(v)>d-j\}.
\]
The actual exterior contacts are on the two disjoint sets \(f=i,\ g=d-j\) since both labels are 1-Lipschitz and sum to at least d. We use just D incidences. The \(F_i\) are disjoint, since in \(F_i\) we have \(i<f<j+A\). A fixed shortest x-to-y path gives a proper crossing of each region.

In a temporary graph \(T_i\) keep \(F_i\), identify all the first contacts to a terminal s and all the second ones to t, ignoring edges internal to the exterior and suppressing parallel edges. Any simple terminal path in \(T_i\) opens to a proper crossing with actual contacts. Join it to a shortest x-prefix to the first contact and a shortest y-suffix from the last contact **in G**. These outside paths have respectively \(f\le i\) and \(g\le d-j\). They are disjoint from each other since the sum of their two upper bounds is \(d-m\), and they miss the open portion of the crossing. Consequently each price l in \(T_i\) gives price \(d-m+l\) in G. In particular the minimum price in \(T_i\) is m, and the interval \((m+A,17m]\) is missing. This step would not follow by taking both end cuts perpendicular to f alone when the last exit is reached on a different route.

Every vertex v of \(F_i\) lies on a global low path in D. Following that path backward to the first exterior contact costs at most \(m+A\). Indeed the original prefix before this portion has length at least i, since the first boundary has \(f=i\) and the other has \(f\ge j\). The original suffix from v has length at least \(g(v)>d-j\). The path uses only edges of D. Thus \(T_i\) is connected and has a spanning tree from s of height at most \(2m+A\) by using a shortest-path tree. Each fundamental cycle there has length at most \(4m+2A+1\).

We conclude that **every** proper crossing of D here has length at most \(m+A\). Otherwise take the consecutive gap \(a<b\) in \(T_i\) with \(a\le m+A,\ b>17m\). In particular \(b\ge3a+2\). By [the elementary one-direction test](gap_direction.md#1-finite-statement) the least cycle-span threshold in this finite simple graph is at least \(b-a+2>4m+2A+1\), contrary to its fundamental cycles. No dyadic exclusion was applied to the folded graph.

## 3. Returning to the actual labels

For each i choose the component W of the open graph \(D[F_i]\) containing the open geodesic section. Restore in D all contacts of W on both actual boundary sets. Every W site has exactly its D degree. Use the two groups of distinct exterior labels and write \(Z_i\) for its number of D-low sites. Discard the cases \(|W|+2\ge N\). There are at most three for the large orders here since these W are disjoint and \(w\le2N\). In the other tests the explicit two-label-fold bound (W) with weights zero applies, at strict comparison order \(|W|+2<N\). Its label count and maximum of any proper passage between different labels are at most w. Thus its \(M_0\le 4w^3\) and the total error except for \(6Z_i\) is at most \(140\lceil\log_2(2w)\rceil\). The minimum crossing price is at least m, while §2 gives the upper bound \(m+A\) on all such crossings. Therefore
\[
               m+A\ge 2m-6Z_i-140\lceil\log_2(2w)\rceil ,
                     \qquad Z_i\ge m/10 .
\]
There are at least \(\lfloor d/(2m)\rfloor-3\) retained regions. Summing proves the first bound in (2). In particular a large degree at one boundary label of a test has not been charged many times as a missing interior degree.

## 4. Independent directions

Every simple cycle of length at most \(15m\) lies wholly in D or contains no edge of D. In fact take a witnessing low path for one shared edge. Any remaining cycle edge outside that path occurs on an arc between consecutive path contacts. Substituting this arc gives a simple terminal path costing at most \(d+A+15m\le d+16m\), hence low by (1). This is [the low-edge propagation](gap_direction.md#2-propagating-the-lower-prices).

Take the components \(H_j\) of the edges outside D, dropping isolated vertices but keeping their actual contacts with D. Put \(a_j=|V(H_j)\cap V(D)|\), at least one by connectivity. The difference of cycle dimensions
\[
    \dim\mathcal C(G)-\dim\mathcal C(D)-\sum_j\dim\mathcal C(H_j)
                        =\sum_j(a_j-1)                          \tag{3}
\]
follows from edge counts and the \(a_j\) common vertex occurrences. All the subspaces subtracted have disjoint edge supports. Thus
\(\tau_{15m}\ge\sum_j(a_j-1)\). Every D-low site that was full in G is among these mixed sites.

If \(a_j=1\), the component gives a hanging part at the sole joint. It contains a real original low site off D, or itself has order at least N by the usual one-defect comparison including the attachment and pruning it if a leaf. The latter case accounts for at most three components under \(w\le2N\), none under \(w<N\). The former low sites are distinct and different from original low sites of D. In a 2-connected G no such component occurs. For \(a_j\ge2\), \(a_j\le2(a_j-1)\). These estimates with §3 prove the second bound in (2).

## 5. Consequences and limits

Under the uniform [short-span estimate](expander_basis_moment.md#1-statements) at a 2-connected true minimum, with \(q=1+1/(1-\delta)>2\), (2) implies
\[
                w\gtrsim d\,m^q/\ln^{\,2q-1}(2m).
\]
If the initial missing range has size proportional to d then the power of d in this order bill is \(1+q>3\), up to the displayed logarithm. Even the unweighted graph argument (3) keeps an independent direction for every two different mixed sites, up to the one-joint charge. In contrast a gap at high prices may have lower endpoint far above d, and the assumptions \(A\ll m\ll d\) need not hold.

This argument applies separately to components, adding their ranks. After a vertex deletion the number z in (2) must count the **new** low sites in the tested graph. It would be incorrect to substitute the original count without further work on the removed-label incidences.
