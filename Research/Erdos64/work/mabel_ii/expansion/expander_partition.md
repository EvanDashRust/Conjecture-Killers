# Quantitative full-star partitions and logarithmic depth

1 January 2027 UTC. This sharpens the [one-third profile](../third_separator.md) using [the effective all-bare expansion obstruction](expander_finite.md), then groups small pieces to remove any fixed-depth restriction in the **volume and privacy** conclusions of [Pass 747](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-747.md). The ancestors are actual induced regions. Their private parts need not be connected, exactly as in the controlled split. The distance estimate still uses [radius_N](../../astra63/radius_N.md) at one fixed radius.

## 1. Partition statement

Let X be a finite nonempty simple dyadic-free graph of order \(n\le2N\) with N the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction), allowing infinity. Mark d sites including every site of degree below three. For each integer \(2\le s<n\) there is a set Y containing the marks, and a partition of \(V(X)-Y\) into nonempty groups \(I_i\) with their **actual** distinct outside neighbors \(A_i\subseteq Y\), such that
\[
 \begin{aligned}
           |I_i|+|A_i|&\le s,\\
             |Y|+\sum_i|A_i|&\le C
              \left(n\,s^{-1/3}\ln(2s)+d(n/s)^{1/6}\right),
                  \qquad C=2^{340000}.                           \tag{1}
 \end{aligned}
\]
One can require every \(X[I_i\cup A_i]\) to be connected. Different groups are nonadjacent, and every site of \(I_i\) has its full X-star in this induced region. Boundary sets can intersect. Formula (1) counts a boundary name **each time** it appears at a different group, as well as once through Y. It improves the logarithmic power \(4/3\) to one at the fixed exponent \(1/6\) for the second term. The variable-exponent proof works as in [the earlier potential](../third_separator.md#3-induction-including-small-cuts) if constants can depend on that exponent.

## 2. The expanding case of the partition

Use only \(s\ge s_*=2^{1000000}\) for now. At a node of order \(m>s\), with b inherited marks, put
\[
  \ell(m)=\ln(2m),\quad D(m)=m^{2/3}\ell(m),\quad
  L=\lceil\log_2(2m)\rceil,\quad
  t=\left\lfloor m^{1/3}/(2^{17000}L)\right\rfloor.
\]
Then \(t\ge1\), \(1/t\le 2^{17003}D(m)/m\), and \(m\ge2^{50000} t^3L^3\). Suppose the current induced graph has expansion at least \(1/t\). In [the final trial](expander_finite.md#7-paying-for-all-original-low-sites) charge links having **any** inherited mark in the open part instead of just low sites. Nothing in construction used the marked count before that last charge. At most \(j\le b\) links are charged. There are at most \(2^{24}q L\) exceptional anchors, for q explicit deletion sites, and every simple path of T missing these anchors and charged edges has at most \(20000t\) edges.

Let F consist of the explicit losses Q, the remaining neighbors of the implicit pruning losses U, and the exceptional anchors. The deletion bounds there give
\[
 |U|\le 2^{208}t^3 L^2\le 2^{-50000}m,\qquad
 |F|\le 2^{231}t^2L^3\le D(m).
\]
Take \(R=2^{54}\). When U is nonempty make \(U\cup F\) one child, marking F. Keep earlier marks in all children where present. The unmarked sites in U have intact stars. No other child contains U.

For the rest use the [one-end preorder construction](../third_separator.md#2-at-one-expanding-node). Here are the details for the present constants. In T on the surviving anchors off F, ignoring the charged edges, take a depth-first forest. Place the surviving open part of each ordinary link on its own chain under the deeper remaining anchor if both survive, under its sole anchor if just one survives, and on its own if neither survives. Do the same with groups hanging at a single anchor. For a charged link with both anchors surviving, choose one to own that chain and temporarily ignore its incidences with the other, called the remote end. All remaining edges off F have comparable ends. Indeed a nonignored link with both poles is an edge in the original depth-first search, and its open part has no outside neighbor beyond those poles, apart from already set-aside sites. The resulting height is below \(2^{16}t\).

Break a preorder into windows of size at least \(\lceil m/R\rceil\) except possibly the last, finishing each appended chain as a unit. Include in each window all of F and all ancestors of its first site. Include the remote end for any charged chain there if necessary. Take the induced child on that union. Mark F, the included ancestors, ancestors of the last window site and all remote ends, marking **also the original occurrences** of every repeated site. Ancestors here can include the site itself. A neighbor of an interior site earlier than the window is an ancestor of its first site unless paid separately. An interior site with a later external neighbor is an ancestor of the last site unless paid separately, by contiguity of descendant intervals. The remote end is charged once in addition to its original place, even at a vertex with many incidences to that chain, since all open sites lie in the one window. Therefore every unmarked site occurs only once, with its entire star.

If there are no window sites use F itself if necessary. There are at most \(R+2\) children. Each window has at most \(\lceil m/R\rceil+8t\) sites before additions. At most that many remote ends are added in any one window, since each requires a nonempty separate chain. The height and |F| together are much less than \(m/R\) at these thresholds. The U child also fits. With child counts \(m_i,b_i\) we obtain
\[
     m_i\le3m/R,\qquad m\le\sum_i m_i\le m+b+2^{80}D(m),
            \qquad \sum_i b_i\le3b+2^{80}D(m).                 \tag{2}
\]
Indeed the remote additions and their original occurrences cost at most \(2j\) marks. F and at most two ancestor lists per window, including the original occurrences, cost at most \(4(R+2)(|F|+2^{17}t)\) in total. The original marks are counted once apart from the already charged repetitions.

## 3. Potential with explicit constants

For real \(x\ge s\) write \(g(x)=x^{-1/6}\ln(2x)\). Put
\[
 P(m)=K m s^{-1/6}(g(s)-g(s+m)),\quad K=2^{20000},\qquad
 w(m)=\begin{cases}1&m\le s,\\100(m/s)^{1/6}&m>s.\end{cases}
\]
The derivative satisfies \(1/8\le -xg'(x)/g(x)\le1/6\) on this range. Hence \(0\le P'(m)\le2K s^{-1/3}\ln(2s)\le1\).

Bound the total number of marked occurrences in final leaves by \(P(m)+w(m)b\) inductively, stopping at \(m\le s\). In the nonexpanding case take an x-set, \(1\le x\le m/2\), of exterior size \(y<x/t\). Use the two actual children of sizes \(x+y,m-x\), retaining old marks and marking the y boundary sites in both. Each is smaller. Before adding y, the potential decrease is at least
\[
 Kx s^{-1/6}(g(s+x)-g(s+m))
    \ge (K/64)x(m/s)^{1/6}D(m)/m.
\]
Indeed integrate \(-g'\) over a length at least \(m/2\) at rate at least \(g(s+m)/(8(s+m))\), and use \(s<m\). The cost of adding y is at most \(y+2w(m)y\). This fits since \(y<2^{17003}xD(m)/m\). No lower bound on x is used.

In the expanding case (2) gives \(w(m_i)\le w(m)/100\). Also \(g(s+m_i)-g(s+m)\ge g(s+m)/32\). Thus
\[
 P(m)-\sum_i P(m_i)
     \ge (K/64)(m/s)^{1/6}D(m) - (b+2^{80}D(m)).
\]
The first term uses \(\sum m_i\ge m\), the second the extra occurrences times \(K s^{-1/6}g(s)\le1\). The gain in weighted marks pays this b cost, and the \(2^{80}D(m)\) errors even with their weights fit in the first term. This proves the induction.

Let Y be the sites marked in any leaf. A vertex not marked appears just once with its true full star, by induction through the splits. The unmarked part of a leaf is one group, with exterior contained in the marked occurrences there. Delete empty groups. The left side of (1) costs at most twice the total mark count. If desired, split each induced \(X[I_i\cup A_i]\) into its connected components. Every outside name of a resulting private part belongs to its own component, so this operation does not increase the bill. This proves (1) for large s. At \(2\le s<s_*\) take \(Y=V(X)\); \(C s^{-1/3}\ln(2s)\ge1\).

## 4. Comparable leaves and an actual hierarchy

At either of the two order minima mark only the initial low sites, so \(d\le1\). Put \(C_1=2C\) and \(g_s=C_1s^{-1/3}\ln(2s)\). The bill in (1) is at most \(n g_s\), since \((n/s)^{1/6}\le n s^{-1/3}\). Fix \(0<\epsilon,\eta\le1/4\). Choose any s with
\[
       g_s\le\epsilon\eta/4.
\]
For example \(a=4C_1/(\epsilon\eta)\) and \(s=\lceil(32a\ln(2a))^3\rceil\) work by taking logs. Suppose \(n\ge 8s\). In X of order n, discard all groups with \(|A_i|>\eta|I_i|\). The missing private sites including Y number at most
\[
                     (1+1/\eta)n g_s\le \epsilon n/2 .
\]
Each remaining **connected** region \(X[I_i\cup A_i]\) has a mark. Otherwise its full stars would make it a witness of order at most \(s<N\). Thus its private size is at least \(1/\eta\), its order at most s. We have disjoint nonadjacent private parts of total size \(V\ge(1-\epsilon/2)n\).

Let
\[
                        h=\lfloor\log_2(n/(4s))\rfloor,\qquad k=2^h.
\]
Concatenate an arbitrary ordering of the retained groups, cutting after the first whole group crossing each cumulative threshold \(jV/k,\ 1\le j<k\) (cut at equality too). No two thresholds are crossed together because \(V/k\ge(1-\epsilon/2)4s\). We have k leaves with private sizes in \([V/k-s,V/k+s]\), hence between s and \(9s\). For each union take the actual exterior, a subset of Y, as its marks. This costs at most the sum of the corresponding \(|A_i|\). Each leaf region has order at most \(12s\) with all marks included.

Pair consecutive leaves and repeat up to the root, taking unions of the private pieces and including the actual exterior at each step. Use G itself for the root. These regions can be disconnected. Every nonroot node has mark ratio at most \(\eta\), even measured against its private order. Each pair of children has nonadjacent disjoint private parts inside the parent private part. Both boundary sets lie in the parent for the nonroot nodes, since disjoint nonadjacent unions have exterior equal to the union of the individual exteriors. The only possible original low site was included in Y. All private sites retain their full original stars. At every level the total private order is at least \((1-\epsilon)n\), and **at each nonroot level** the total mark count with multiplicity is at most \(n g_s\). Over h levels the resulting upper bound is \(h n g_s\). It is not a disjoint charge across levels.

For fixed r use \(C_r^*=\max(1+C_r,2k_r,1)\) from [the radius test](expander_audit.md#3-deficiencies-after-pruning), and take \(\eta\le1/(2C_r^*)\). Then each leaf provides at least its order divided by \(2C_r^*\) actual vertices whose radius-r balls are entirely private. For the proof apply radius_N in the leaf with its marks and the vertices farther than r from them as the boundary, as in 747. This remains true for disconnected leaves. In particular these k banks have pairwise ambient distances at least \(2r+2\). This strengthens the growth of the number of banks to \(\Omega_{\epsilon,\eta,r}(n)\) and their depth to \(\log_2 n-O_{\epsilon,\eta,r}(1)\) at fixed parameters. The far-bank threshold itself is unevaluated. No arbitrary-depth recursion on the unknown sequence of 747 thresholds is used.

## 5. Why the volume bound alone does not finish the contradiction

At s proportional to n, (1) gives a balanced separator of order \(O(n^{2/3}\ln n)\) at either minimum. Averaging at any smaller fixed s pays \(O(s^{-1/3}\ln s)\) in exterior names per private vertex. For a contradictory lower bound it would suffice to exceed this at *one* sufficiently large fixed s on all qualifying private groups in the minimum. A single positive lower bound independent of s would do so. Neither the order test excluding one exterior contact nor a fixed-radius estimate on sets already contained near their own boundary supplies this. In particular many levels can inherit the same fixed boundary vertices. The actual incidences across one level and the admissibility of simultaneous returns are separate questions.
