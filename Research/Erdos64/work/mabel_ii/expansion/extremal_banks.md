# Covering almost the whole minimum by expanding physical blocks

1 January 2027 UTC. This combines [ambient extremality](ambient_extremal.md), [the power partition](expander_steeper_partition.md#1-the-statement), and [Vivian Pass 794 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/26f702c9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-794.md). We select actual exterior labels in several rounds with geometrically changing tolerances. Repeating a boundary vertex as a neighbor in many pieces does not incur a hidden degree factor. Small fixed-contact corridors need no individual lower bound on expansion beyond the one inherited from the closed side.

## 1. Statement

Let the ambient graph be the ordinary order minimum of order n. There is also a one-defect version below. Take
\[
    a=1/(3-\sigma),\quad 0<\sigma<2\delta
\]
as in [the expansion bound](expander_multiscale.md#1-setting), or independently **any** \(0<a<1/3\) using [the explicit partition](expander_partition.md#1-partition-statement). Fix \(0<\eta,\mu<1/4\). For a sufficiently large parameter R put
\[
           s=\lceil R^{(1+2\eta)/a}\rceil,\qquad n\ge4s .
\]
There are genuine 2-connected induced blocks K with marked sites, disjoint except for sites marked on every occurrence. Marks include each site with any missing ambient incidence or original degree below three. Each selected K of order v and mark count z has
\[
 \boxed{\begin{gathered}
  R^{1/2-\mu}\le v\le 2s<N,\qquad
  \alpha(K)\ge c/(R^{1+\eta}\ln s),\qquad
  2\le z\le 2+v R^{-1+\mu}.
 \end{gathered}}                                                   \tag{1}
\]
In particular if \(v<R^{1-\mu}\) then it has exactly two marks. It is an ordinary two-terminal body with those two bivalents by the strict order test. All unmarked parts of the selected blocks together contain at least
\[
       n-O\left(n\{R^{-\eta\log_2(6/5)}
                                + R^{-\mu}\sqrt{\ln R}\}\right)          \tag{2}
\]
different actual vertices. The constants are unevaluated. The family need not be a partition by induced components after deleting its marks.

## 2. Several thresholds inside a single partition

First let G be 2-connected, either the actual ordinary minimum or the one-defect minimum. Write n here for its order. Take a full-star partition at scale s as above, marking any original low site. Use its interiors \(I_i\), exterior sets \(A_i\) and deletion Y. Since \(d\le1\), at the stated a the total bill
\[
                  B_0=|Y|+\sum_i |A_i|\le C n s^{-a}.
\]
Every \(I_i\) consists of full stars in the original graph and has size at most s. In particular no original low site is in any interior.

Take \(q=\lfloor\eta\log_2 R\rfloor\), \(r_j=2^{q-j} R\) for \(0\le j\le q\), and \(\gamma=1/(4\ln s)\). In each round j add an inclusion-maximal family of disjoint nonempty U, each contained in one \(I_i\) and disjoint from all earlier selected interiors U. Choose each inclusion-minimal for
\[
                  |\partial_G U|\le |U|^{1-\gamma}/r_j .
\]
This is possible by taking a minimal candidate whenever one exists. Every proper subset is eligible for the same ambient test on its size, so the full minimality hypotheses in [the internal inequality](ambient_extremal.md#1-selection-and-the-internal-inequality) hold. We have
\[
 \begin{split}
       b_U=|\partial_G U|&\le |U|/r_j,\quad
       W_U=G[U\cup\partial_G U],\\
       \alpha(W_U)&\ge (2^\gamma-1)/(6e^{1/4}r_j)
                        \ge c/(R^{1+\eta}\ln s).
 \end{split}
\]
Each \(W_U\) is connected, even when U is not. The theorem in that section uses just connectedness of G in this step.

Let \(l_j\) be the total order left uncovered by the chosen U after round j, and \(D_j=\sum_U b_U\) accumulated through that round. Initially \(l_{-1}=n\) and \(D_{-1}=0\). The key estimate is
\[
                l_j\le 2 Q_j,\qquad Q_j=r_j(B_0+D_j).            \tag{3}
\]
Indeed remove the chosen interiors and all their exterior labels from each original \(I_i\). The whole remainder T in it has exterior contained in \(A_i\) and the removed **labels** inside \(I_i\). No site of T sees a chosen interior, or it too would have been removed. Summing these exterior bills gives at most \(B_0+D_j\), since the original \(I_i\) are disjoint. By maximality every nonempty T has exterior rate greater than \(s^{-\gamma}/r_j=e^{-1/4}/r_j\). To cover the other unchosen sites add at most \(|Y|+D_j\). This proves (3) for large R.

For \(j\ge1\) the new exterior bill is at most \((l_{j-1}-l_j)/r_j\). Hence
\[
                l_j+Q_j\le l_{j-1}+Q_{j-1}/2
                            \le (5/6)(l_{j-1}+Q_{j-1}).
\]
Initially \(l_0+Q_0\le n+r_0B_0=O(n)\), so \(l_q=O(n R^{-\eta\log_2(6/5)})\). We also have the direct bound \(D_q\le n/R\). Every closed piece has at most \(2s\) sites. Mark within each piece its own labels and any of its U sites occurring as **someone else's label**. The latter cost at most \(D_q\) altogether by disjointness of the U. This includes every overlap and every original low site at a total of at most \(2n/R\) marked occurrences. The regions can share marked edges. They share no private site.

## 3. Dealing with every corridor at once

Write Z for the total number of marks at the end of §2. Apply [Pass 794 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/26f702c9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-794.md) to the closed pieces, in this same 2-connected ambient G. The hypotheses are actual connected proper induced regions, full unmarked stars, intersections marked on both sides, and \(n\le2N-1\). Its block estimate gives for the total number m of blocks, including bridges,
\[
           m\ll\sqrt{n Z\ln(2+n/Z)}\ll n\sqrt{\ln R/R}.          \tag{4}
\]
For clarity, the marked incidence tree of each piece trims to the tree joining its marks without losing any block. Any lost open branch would have just one contact in G. Removing the branching positions and marked contacts leaves \(O(Z)\) genuine serial chains, with full private interiors. Each multi-block chain has an actual exterior bypass in G by avoiding an intermediate articulation. The simultaneous signed interval charge of [the local connecting forest](../../astra63/local_steiner.md#1-estimate) together with [the two-terminal distance charge](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison) gives (4) as in the cited pass. All bypasses used there are in G. Edges shared by closed pieces have both ends marked and cannot be internal to these chains. If no regions were selected there is nothing to sum, and (3) already excludes that case for large R.

In each block K mark every old mark it contains and every articulation in its closed piece that belongs to K. No private vertex of the block thereby loses a star. The incidence tree of block nodes and marked or articulation nodes has only marked leaves. Every block has degree at least two, since a private hanging part would separate G. Thus each block's number of marks \(z_K\) is at least two, and
\[
                 \sum_K(z_K-2)\le Z,\qquad
                 \sum_K z_K\le 2m+Z.                            \tag{5}
\]
These are degree sums on trees. Bridges also have both endpoints marked and contribute no private vertex, since their endpoints are either articulations or terminal sites of degree one. This argument gives a separate **linear bill on the excess over two**, despite the square-root cost for all block occurrences.

Expansion is inherited by every block, regardless of its fraction of the order. More generally if P is connected with expansion at least \(\alpha>0\), a nonbridge block K has expansion at least \(\alpha/(1+\alpha)\). For \(A\subseteq V(K)\) of size \(0<d\le |K|/2\) attach all parts of \(P-K\) with their unique joint in A. The enlarged set has exterior \(Y=\partial_K A\). If its size is at most half of P we have \(|Y|\ge\alpha d\). Otherwise the opposite side off Y has size at most half of P and at least \(d-|Y|\), with all its neighbors outside it in Y. This gives \(|Y|\ge\alpha(d-|Y|)\), including the empty opposite side. Apply this to \(P=W_U\). The blocks are induced since both P and its individual blocks retain all edges of G between their sites.

Discard all blocks smaller than \(R^{1/2-\mu}\) at total cost \(O(nR^{-\mu}\sqrt{\ln R})\) by (4). Discard those with \(z_K-2> |K| R^{-1+\mu}\) at cost at most \(R^{1-\mu}Z=O(n R^{-\mu})\) by (5). Even counting every marked occurrence as lost costs only \(O(n\sqrt{\ln R/R})\). This proves (1) and (2) for the two 2-connected applications. At a cutvertex of the ordinary minimum use [the two lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) separately. Each is of order \(N=(n+1)/2>2s\). The argument in §§2–3 needs just \(s\le |G|/2\) and \(2s<N\), which hold in each lobe. Their common site is the original bivalent in each and already charged, so every surviving private star is an ordinary ambient star.

## 4. Consequences and gap

On every selected K, the low sites are among \(z_K=o(v)\) marks uniformly. For each fixed depth threshold and fixed number of roots, [the crossing packing](crossing_packing.md) therefore gives \(\Omega(v)\) disjoint supports in the private part of **that block**, as R grows. Apply the physical packing on K and the ambient crossing proof on G. The witnesses can refer to trees in either K or G. Their cycles at different blocks have disjoint full supports. This conclusion uses no degree cap or choice of center common to the blocks.

For an absolute ceiling it would suffice, for example, to rule out this simultaneous family for one fixed sufficiently large R. The block orders in (1) can be too small to meet the [finite expander cutoff](expander_finite.md#1-the-finite-result) for the expansion we can guarantee, and \(z_K/v\) can exceed that expansion. Even when \(z_K=2\) we still have an unsolved two-port problem at intermediate order. The hypotheses on R do not assume the very existence of a qualifying expander.
