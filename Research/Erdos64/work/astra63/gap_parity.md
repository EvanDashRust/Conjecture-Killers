# A parity test for shortcut ends at a gap in the path lengths

29 December 2026 UTC. This is an elementary physical-path test and a packing consequence for gaps. The length of the path immediately above the gap need not be the maximum. No assumption on the prices of other paths or on degrees is used in the finite test.

## 1. Permuting endpoint assignments

Use a path on the names \(0,\ldots,k\), with k positive. For each edge i, between \(i-1\) and i, give its first end a two-element set \(A_i\) of names including \(i-1\) and give its other end a two-element set \(B_i\) including i. Choose one name at each end independently. Regard all resulting edges as undirected, retaining edge identities. Count the assignments giving **one spanning path from 0 to k**.

**Parity lemma.** The count is even. Thus a nontrivial assignment is always available. In particular the two ends of a given edge need not offer the same alternative name.

Work over \(\mathbb F_2\) with one indeterminate \(x_j\) per name. For row i and column v use
\[
              M_{iv}=\sum_{a\in A_i,\ b\in B_i}
                          x_a x_b ({\bf1}_{a=v}+{\bf1}_{b=v}) .
\]
Omit column k. In the determinant expansion by row multilinearity, each assignment contributes its monomial times the determinant of its reduced incidence matrix. That determinant is one for a tree by leaf deletion, and zero otherwise by a cycle dependence, including loops and parallel edges. Hence the wanted parity is the coefficient of
\[
                          x_0 x_k\prod_{j=1}^{k-1} x_j^2 .
\]
Indeed a tree with these degrees is the required spanning path.

Divide column v by \(x_v\), leaving entries
\[
            N_{iv}={\bf1}_{v\in A_i}\sum_{b\in B_i}x_b+
                    {\bf1}_{v\in B_i}\sum_{a\in A_i}x_a .
\]
These entries have zero sum over all \(k+1\) columns before omission, since both sets have size two. Thus in this new determinant one may instead omit column 0. The desired coefficient after division has exponent zero at \(x_0\). Set \(x_0=0\). Now the vector \((x_1,\ldots,x_k)^{\mathsf T}\) is in the right kernel since \(\sum_v N_{iv}x_v=0\). The determinant is identically zero, proving the lemma.

## 2. A simple physical rerouting

Let P be a simple s,t path of m edges with integer coordinates \(0,\ldots,m\). Fix checkpoints
\[
                       0=z_0<z_1<\cdots<z_k=m .
\]
Give each checkpoint a closed neighborhood \(J_i\) on P of radius at most r, disjoint from the others. One may take singletons. In every segment between successive checkpoints reserve two distinct sites, in order, strictly after the first neighborhood and strictly before the second. The first is the alternative departure for the left end and the second for the right end. In particular no two such departures are the same site.

For each departure x at end i offer a simple path E to a site y in \(J_j\) for some \(j\ne i\). Require the open interiors of all these paths to miss P and one another. Arrival sites can repeat. If
\[
             |x-z_i|>|E|+r
\]
for every offer, there is a simple s,t path with a positive saving from m, at most
\[
                          \sum_{\rm offers}(|x-z_i|+r).
\]
Here \(|E|\) counts edges.

Apply the parity lemma, taking the receiving neighborhood as the alternative name. Keep the middle of each segment between its two reserved sites. At each end use its original segment portion up to the checkpoint, or the new departure path up to its arrival, according to the chosen assignment. At a name i used with two unchanged ends, use the original connection. With two arrivals use the interval between their arrival sites, trivial if equal. With one arrival and one unchanged end, continue the unchanged segment directly to that arrival, shortening or extending by at most r. At a global endpoint join a single arrival to the endpoint. This uses at most one passage within each neighborhood, with all other old segment ends there removed if required. The pieces concatenate simply in the order of the resulting spanning path, using either orientation of a segment. There is no double traversal even at a repeated arrival site. Each changed end costs at most r extra to make the joins (the two-arrival case costs at most \(2r\)). The nontrivial assignment therefore saves strictly and satisfies the stated bound.

## 3. Sparse support of long shortcuts

Let G have diameter D and let the same P have a gap \(1\le g\le m\) immediately below it, meaning there is no terminal length strictly between \(m-g\) and m. A shortcut here is a proper P-ear of length at most D and span at least g, chords included. Require its ends distinct and its interior off P. If a set Z of q vertices meets every shortcut, **including possible hits at its endpoints**, then
\[
                        g \le \big(1000(q+2)\big)^{2q+8}\,D .       \tag{1}
\]
This is a diameter bound on the spatial concentration of the actual shortcuts.

Suppose the contrary and put \(k_0=q+2\). Every site of P is within index distance D of an end of a shortcut. Indeed take a P site at index distance \(2D\) from the one in question, which is possible on at least one side. Use a path of length at most D to that site and split at successive visits to P. Some portion has span greater than its price. It must have span at least g by the gap test, since its interior misses P and replacing the span would otherwise save a positive amount below g. Along the earlier portions the accumulated displacement is at most D.

List the different sites of \(Z\cap P\) and the two path ends. There are at most \(k_0\). Put \(A=1000 k_0\). Among the \(k_0\) scales
\[
                       R_j=A^{2j+1}D,\qquad 0\le j<k_0 ,
\]
some R has no consecutive gap of the list in \((R/(100 k_0),100R]\). Indeed these ranges are disjoint and there are fewer gaps than ranges. Group sites across the smaller gaps. Each group has diameter at most \(R/100\). Different groups are separated by more than \(100R\). The two path ends are in different groups by (1)'s assumed failure. Choose one site in each group as a checkpoint, using the two endpoints in theirs. Use radius \(r=R/100\), clipped at the path ends.

On each required side of each checkpoint use the P band at distances \(2R\) through \(3R\) from it. Take centers spaced by \(10D\), leaving distance D at each end of this band. The resulting list has at least \(10 k_0\) members. At each center take a shortcut with one end within D and regard that end as the departure. All departures in this list are separated by at least \(8D\) and their total span is at most \(R<g\).

Select one shortcut from each list in turn, avoiding Z off P and previously selected open interiors. For one site of Z off P at most one candidate per list is lost. Otherwise two departures would be joined off P at cost at most \(2D\) via that site, saving a positive amount below g. Similarly the open interior of one previously selected ear rules out at most one candidate per list, since two hits give such a connection of cost at most \(3D\). For this argument trim to the first interior hits of the old ear and erase loops, never visiting its P ends. Thus at most \(q+2k_0\) candidates are lost per list. Each selected ear now has its other tip in \(Z\cap P\), since its departure misses Z. It cannot return to the same group by the gap length.

The physical rerouting in Section 2 applies. The displacement of each moved end is at least \(2R\), the price is at most D and \(r=R/100\). The aggregate loss bound is at most \(2k_0(3R+r)<g\). This is the contradiction proving (1).

### A packing version

Take a maximal family of vertex-disjoint shortcuts of size h. Their P sites and **one representative of each open interior are not necessarily a hitting set**. Instead in the preceding proof let the list of checkpoints use just their at most \(2h\) tips and the two path ends, and forbid their entire open interiors in the selection. Each old interior costs just one candidate as in the \(3D\) test. Every selected shortcut must end at an old tip by maximality. Thus
\[
                        g \le \big(1000(2h+2)\big)^{4h+8}D        \tag{2}
\]
as well.

## 4. Consequence for a physical pole

Suppose G is finite simple, 2-connected, dyadic-free and of order at most the one-defect minimum N. Let B be the greatest length between specified terminals and z the number of bivalent sites. Assume \(B\to\infty,\ z=o(B)\). Its circumference is at most \(2B\) by the two disjoint approaches to each cycle. The maximum simple path between two *other* vertices can exceed B, so a sublinear bound on the diameter does not follow just by applying the physical detour theorem using B as the maximum for the diameter pair.

Assume the **graph diameter** is \(o(B)\), for instance if every simple path has length \(O(B)\) by applying the physical detour theorem at a pair realizing the diameter. If \(g\ge\eta B\) for a fixed \(\eta>0\), the path immediately above this gap must then have a diverging family of vertex-disjoint shortcuts at length \(o(g)\), with the quantitative rate in (2). This includes no claim that the shortcuts all meet the same two intervals. In particular the argument does not exclude a family in nested order.

**Removing the diameter hypothesis for this implication.** By [the subsequent isolation argument](gap_isolation.md#3-no-isolated-interval-on-the-original-path) the shortcut-density premise in Section 3 holds at some \(D=o(B)\) whenever \(g\ge\eta B\), with no hypothesis on diameter. Indeed every interval of D edges meets a tip of a shortcut of length at most D, hence every site lies within D of such a tip. Use this fact directly in place of the path of length at most D at the start of Section 3. All subsequent selections use only that premise. Thus (2) forces a diverging disjoint bank also in the arbitrary-degree case with the stated order comparison.

The [checker](check_gap_parity.py) and [receipt](check_gap_parity.txt) test the path parity and rerouting on small assignments. They do not prove a diameter bound or the graph comparisons. No formal verification is claimed.
