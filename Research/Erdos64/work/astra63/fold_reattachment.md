# Reattaching a successful fold at the actual order minima

**Finite result.** At an unrestricted minimum the allowance for removing one such side is at most the actual order gap \(m-N\). At the one-defect minimum a same-order comparison supplies direction-sensitive price identities, and with a cubic entry and high labels of degree at least five, **each label must have a through price unavailable at the other**. No interval, stationary hypothesis or order bound for the side is used.

## Hypotheses and accounting

All graphs are finite, simple and dyadic-free before a stated comparison. Dyadics are \(4,8,16,\ldots\), and all paths and cycles are simple. Write m for the least order with minimum degree at least three and N for the least order with minimum degree at least two and at most one bivalent. Where one-defect and unrestricted representatives are discussed, use different graphs.

* In H of order N use the [terminal convention](terminal_comparison.md#exact-reduction), with edge count minimized second. Take the branch with the genuine bivalent q. For the degree comparison also minimize the degree-square sum after the usual tie-breaks, as in [terminal coverage](terminal_coverage.md).
* In G of order m one can again minimize edge count, then degree-square sum in the **unrestricted** class. The basic order comparison does not require these extra choices.

Use a physical side as in [successful block](successful_block.md). Its nonempty open U has all stars in the ambient graph, all its sites have degree at least three, and the only edges from U to its outside are two to v and one each to y,z. The three sites are distinct. Both labels y,z have degree at least four and v has at least one further incidence. Require \(q\notin U\cup\{v,y,z\}\) when working in H. Form F from U with v and a fresh terminal r by redirecting the two label edges to r. Retain only the edges meeting U. Assume this fold is simple and dyadic-free. Thus v,r are bivalent in F and nonadjacent, and all other sites are full. This paper uses the actual U and these two particular attachment edges. A formal expansion which has not preserved these hypotheses is insufficient.

Write \(L_y,L_z\) for the sets of v,r lengths in F according to the last edge, and \(L=L_y\cup L_z\). These are exactly the physical prices from v to the indicated label via U, with no other exterior sites.

First suppose the entry has degree four, or has degree three and its remaining neighbor w is cubic, different from y,z and from the defect if present. Use this convention:
\[
\begin{array}{c|c|c|c}
 d(v)&\sigma&S&w\\ \hline
 4&0&U&v\\
 3&1&U\cup\{v\}&\text{the remaining neighbor}
\end{array}
\]
Let R be the graph after deleting S. It retains exactly w as a new bivalent. In H the other bivalent is q. The old labels now have one fewer incidence apiece and remain full. The orders and edge counts in the ambient graph A satisfy
\[
 |S|=|F|-2+\sigma,\qquad |E(A)|=|E(R)|+|E(F)|+\sigma.            \tag{1}
\]
The actual arm sets from w to y,z are \(\sigma+L_y,\sigma+L_z\), with interiors in S. With \(P_{ij}\) the entire set of simple i,j path lengths in R, one has
\[
        (P_{wy}+\sigma+L_y)\cap\mathcal D
       =(P_{wz}+\sigma+L_z)\cap\mathcal D=\varnothing.           \tag{2}
\]
A path in R can even visit the unused label. The chosen arm does not visit that label, so this does not introduce a repetition.

## The gap and the actual location of the side

At G every such side satisfies
\[
                           |S|\le m-N.                          \tag{3}
\]
Indeed R itself is a one-defect witness. This argument does **not** require that the fold succeed. In particular no such side is present in an unrestricted witness on N vertices, even if that witness was obtained by adding just one edge to a one-defect graph. No conclusion that \(m=N\) is being assumed.

More generally the removal condition uses only its outcome. An entry of degree at least five is impossible by deleting U in either minimum, as the two labels still have at least three incidences and the entry stays full. A cubic entry's remaining edge cannot go to an unrelated high site for the same reason on deleting \(U\cup\{v\}\). In H it cannot go to q, since the new leaf q could be pruned. If it goes to y or z, that label loses two incidences and must have had degree four. It becomes the extra bivalent and the same bound (3) holds at m. The price comparisons below are stated for the distinct-w setup so as to retain both identities (2). In particular it suffices that both labels have degree at least five and the entry has at least one further incidence.

The physical-boundedness implication of (3) applies to the **union** of any removed sites with a one-defect complement, including the case of a leaf pruned from the complement. It does not apply to a union whose deletion leaves several defects.

## Two independent endpoints for a folded donor

For two distinct sites a,b in R, insert F between them. Either identify its designated terminal with the site (lead zero) or use one new edge between them (lead one), at each end independently. Let the total lead length be j. Either terminal orientation is permitted. The graph has order and size
\[
                        |A|+j-\sigma,\qquad
                        |E(A)|+j-\sigma.                       \tag{4}
\]
It is simple even if a,b were adjacent in R, since F has no terminal edge. The new sites on unit leads have degree three. An identification adds two incidences to the chosen R site, a unit lead adds one. A simple cycle not in either original piece must pass once through each interface, using a terminal passage in F and a simple a,b path in R. This follows by using the two distinct interface sites or edges. A return through just one interface would repeat that site or edge. Conversely every pair of such paths lifts simply. Thus the crossing price set is **exactly**
\[
                              P_{ab}+L+j .                     \tag{5}
\]

For \(\sigma=1\), at H either root \(a\in\{q,w\}\) and **any** \(b\ne a\) of R satisfy (5) meeting a dyadic at \(j=0\). The order drops by one and only the other root can remain bivalent. At G exactly the same conclusion holds with \(a=w\) and any \(b\ne w\), because the new graph has minimum degree three and order \(m-1\). This latter argument applies even when \(|R|\ge N\).

At H take \(a=q,b=w\). For every \(0\le j\le\sigma\), the crossing hit is mandatory. The graph is full, and at least one seam is an identification of two bivalents into a degree-four site. For \(j=\sigma\), delete any edge at that site. The result has the same order as H, strictly fewer edges and at most one bivalent. For \(j<\sigma\) the order is already smaller and the same deletion is permissible. Thus the crossing hit must be available after forbidding **each individual incidence** at the identified seam. In particular, for either F terminal and either R terminal, make this pairing the identified end. This works for either j because \(j\le1\). In the two-by-two array of choices of their terminal incidences, mark those used by some realization of (5). Avoidance of one incidence at a time means no empty row or column. Thus there is a perfect matching of realizable cells. The paths proving the two cells need not be disjoint or have equal exponents. For instance there is a matching of the two label prices to the two first edges out of q, with the full leading charge \(\sigma\).

At the same endpoints q,w at H, any other lead choice with
\[
                            N+j-\sigma<m
\]
also forces (5) by **unrestricted** order. The incidence deletion conclusion need not persist in this last range. In particular \(m\ge N+2\) permits both leads when the entry is cubic. In the equality case \(m=N\), only the preceding one-defect and edge-count comparisons have been used.

## Exact concentration cost and the private prices of the two labels

Use the original degree-square **minimum**. At H take one root \(a\in\{q,w\}\), and any \(x\in V(R)-\{q,w\}\). At G take \(a=w\) and \(x\ne w\). In either case let \(c=d_R(x)\), with x allowed to equal y or z. Use \(j=\sigma\), a unit at x if \(\sigma=1\). Compared to A the degree-square change is
\[
  \begin{cases}
       4c+6-2(d_A(y)+d_A(z)),&\sigma=0,\\
       2c+10-2(d_A(y)+d_A(z)),&\sigma=1 .
  \end{cases}                                                  \tag{6}
\]
Indeed one R root of degree two becomes four. In the original graph the entry-side root of degree two instead became \(4-\sigma\). The old labels formerly gained one incidence each over R, while x now gains \(2-\sigma\) incidences over R. The extra cubic site when \(\sigma=1\) occurs on both sides. These computations compare to R, so remain valid when x is itself one of the labels.

A negative value in (6) forces (5) with \(b=x\). The order and edge count are unchanged. At H one bivalent remains, at G none. In particular with \(\sigma=1\), taking \(x=y\) makes the change \(8-2d_A(z)\), **independent of the degree at y**. Combining with (2) gives
\[
 \begin{split}
       d_A(z)\ge 5&\ \Longrightarrow\
          (P_{wy}+1+(L_z\setminus L_y))\cap\mathcal D\ne\varnothing,\\
       d_A(y)\ge 5&\ \Longrightarrow\
          (P_{wz}+1+(L_y\setminus L_z))\cap\mathcal D\ne\varnothing .
 \end{split}                                                    \tag{7}
\]
Thus both label menus are **incomparable** if both labels have degree at least five. These are actual private-price witnesses from the same exterior, with no supposition that the fold itself is a physical subgraph. For \(\sigma=0\), the corresponding test at y holds when \(d_A(z)\ge d_A(y)+2\), with charge zero. Taking \(x\) ordinary with \(c=3\) gives the two rows at every such x as soon as \(d_A(y)+d_A(z)\ge10\) for a degree-four entry, or at least nine for a cubic entry.

For comparison only, a different representative that **maximizes** rather than minimizes degree-square sum after the earlier criteria permits the opposite transfer. Whenever \(d_A(y)\ge d_A(z)\), send just the z exit of U to y. The square sum rises by \(2(d_A(y)-d_A(z)+1)>0\). Successful folding guarantees simplicity and no internal dyadic, so (2) forces \(P_{wy}+\sigma+(L_z\setminus L_y)\) to meet a dyadic. This excludes equal menus also at a degree-four entry under that different tie-break. These two degree preferences must not be imposed on the same representative without a separate proof.

## Gap in the inference back to H

Equation (7) selects a price from the *other* label. The path in R has its correct end at y, but using the forced arm back to z does not close a cycle. It gives two actual incompatible pieces of an opening. The same warning applies to (5) even with the matching of all incidence rows. A completion needs an additional way to align the endpoint and price, or a reason the two private differences cannot both be realized. The implication at the original finite minimum is not asserted for the same side found solely inside an auxiliary folded graph unless the full-star, original-incidence and degree checks are made there.
