# Pinned ownership removes the incidence term

29 December 2026 UTC. Written proof for the opened logical atoms of the order-then-edge least failure of the weak singleton test below the one-defect minimum. The result is independent of the unrestricted Eastern density inequality. It uses the merging idea of [Eastern WitnessMerging](https://github.com/EvanDashRust/Conjecture-Killers/blob/fb78a85e9135fe1edbc5f3e470981d93cf4874cb/Research/Erdos64/work/eastern_front/incidence/WitnessMerging.md) and the terminal triples of [Eastern Pass404](https://github.com/EvanDashRust/Conjecture-Killers/blob/fb78a85e9135fe1edbc5f3e470981d93cf4874cb/Research/Erdos64/work/eastern_front/unification/Pass404.md), each with the comparisons proved here.

Let \(G\) be an actual opened atom in [Vivian 364](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-364.md). Let \(n=|G|\), let \(H\) be the \(h\) anchors of logical degree at least four, and put \(L=G-H\), \(c=c(L)\), \(\mu=|E(L)|-|V(L)|+c\). Write \(S=\sum_{H}(\deg_G v-3)\), \(d=\sum_{\rm markers}(3-\deg_G v)\), and let \(q\) be the maximum cardinality of a packing by vertex-disjoint logical cycles. Use
\[
 K_0(x)=2\lceil\log_2(2x+1)\rceil+2,\qquad
 R(q)=\max\{x\in\mathbb Z_{\ge0}:x\le qK_0(x)\}.
\]
Let \(K\ge1\) be an absolute constant such that average degree at least \(2K\) forces a balanced subdivision of \(K_4\), by [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2). Set \(A=25+3K\). Then
\[
 \boxed{c\le h+1,\qquad h+\mu\le R(q),\qquad
             2(h+\mu)\le n-S,\qquad n\le A(h+\mu).}             \tag{1}
\]
In particular
\[
        S\le(1-2/A)n,\qquad n\le A R(q).
\]
Thus a sequence of larger opened atoms requires \(q=\Omega(n/\log(n+1))\) independently of the high degrees, slot prices, gap ratio and physical phases. No numerical value of \(K\) is asserted. The first three conclusions use no balanced-subdivision theorem. An explicit consequence without \(K\) is given below.

## 1. Pinned merging at degree four

The restored skeleton is simple and 3-connected. By [Astra's physical decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/109dba46/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition), the physical body at this node has two bivalent ports. Every nonmarker slot at a port consumes at least one physical incidence there. Distinct slots consume distinct incidences, even at identifications. The restored skeleton supplies at least three logical incidences, one being the incoming edge. On opening, each marker end thus has exactly two logical incidences, \(d=2\), and \(G\) is connected. The count below needs only \(2\le d\le6\). All other low vertices are cubic. By Vivian 364, the highs are independent, each nonmarker low vertex has a low neighbor, and there is no nontrivial deletion preserving both marker stars and at least three incidences at every surviving nonmarker vertex. This condition is inherited at every opened atom via the actual private slots.

The one or two components of \(L\) containing a marker are pinned. Let \(p\) count them and \(m=c-p\). For every nonempty union \(U\) of unpinned components there is a high vertex with one or two neighbors outside \(U\). Otherwise one can delete \(U\) and every high vertex with all its neighbors in \(U\), preserving the required stars and degrees. Call such a vertex a witness. Also \(U\) has at least three **crossing** high labels with a neighbor on each side. Indeed deleting the crossing labels in the restored skeleton separates \(U\) and all its internal highs from the markers. The restored edge stays on the pinned side.

Start with the \(m\) unpinned components. Whenever two current groups have a common witness, merge them and retire that witness. Its degree must be four with exactly two contacts in each child, since it has at least its degree minus two contacts in each. No future group can use the retired vertex, as all its contacts now lie inside a single group. At termination \(r\) mergers leave \(z=m-r\) groups with pairwise disjoint nonempty witness sets. Choose a distinct owner for each. Thus \(m=r+z\le h\). These owners need only witness the **merged** groups.

If \(h>0\), equality is impossible. Indeed it would imply \(z>0\) and every high vertex is retired or a chosen owner. Every final group needs at least two other crossing labels besides its owner. These can only be owners of other groups and require at least \(2z\) incidences outside the respective owners' groups. This exhausts all \(2z\) available exterior incidences. No high vertex would then touch a pinned component, contradicting connectivity. Consequently \(c\le h+p-1\le h+1\). For \(h=0\), connectivity gives \(c=1\).

## 2. Clipping and degree identities

The low degree sum gives
\[
  3(n-h)-d=2(n-h-c+\mu)+3h+S,\qquad
  n-S=4h-2c+2\mu+d\ge 2(h+\mu).
\]
Retain every low edge and three arbitrary incident edges at each high vertex. The resulting spanning subgraph \(J\) is subcubic, with all retained edges genuine and independent between different high vertices. Its rank is
\[
     \mu(J)=2h-c+\mu+c(J)\ge h+\mu .
\]
By [Vivian 405 §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-405.md) and [410 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-410.md), \(\mu(J)\le R(q)\). Each logical cycle used by this argument is a cycle before any projection. Distinct packed cycles expand into vertex-disjoint physical cycles.

For a completely numerical alternative to the final inequality of (1), let \(R=R(q)\), let \(t\) be the least positive integer with \(2^{2t}\ge R+1\), and let \(P\) be the least power of two at least \(4t\). [Vivian 405 addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-405-Addendum.md) gives for \(h\ge2\)
\[
          n\le(114P+72)R+18P+24.                              \tag{2}
\]
The cases \(h\le1\) follow directly from the small-label counts in Section 4. This is \(O(q\log^2(q+1))\) for positive \(q\).

## 3. Two projections on actual labels

Take any family of pairwise disjoint triples of consecutive nonmarker low vertices that each have exactly one high neighbor. For each triple consider its two rail edges and three high spokes. A bare slot is an actual unit edge. Every other slot admits an actual integer interval \([l,2l+1]\) by the proper-child singleton license. All slots have private interiors off the logical anchors.

If every one of the five slots is bare, use the outer spokes and rail as a path of price four. An equal-end path is a square, a parallel pair gives an octagon, and a simple projected cycle of dyadic length expands with multiplier four to a forbidden simple physical cycle. Thus the projected graph is simple and avoids dyadic cycles. It has order \(h<N\), where \(N\) is the one-defect minimum, since these are distinct anchors of the actual body of order below \(N\). Every nonempty subgraph must have a vertex of degree at most two. The number of these triples is at most \(2h\).

Otherwise choose two adjacent sites whose two spokes and connecting rail edge include an active slot. The three-slot price interval contains \([l,2l-1]\), with \(l\ge3\). Equal high ends yield a dyadic since every interval \([a,2a-2]\) for \(a\ge3\) contains one. A parallel pair is impossible for the same reason applied to its summed interval. Every simple cycle in this second simple projection admits the independent sum of its intervals on a real physical cycle, since selected interiors are disjoint off \(H\). No cycle is formed by mixing the two projections.

The second projection has at most \(Kh\) edges. Here is the short balanced-subdivision argument, adapted from [Astra's seven intervals](https://github.com/EvanDashRust/Conjecture-Killers/blob/109dba46/Research/Erdos64/work/astra63/disjoint_rails_loss.md). A balanced \(K_4\) subdivision of common branch length \(b\) would have branch lower price at least \(3b\) and upper price at least twice its lower minus \(b\). Every nonzero element of its three-dimensional binary cycle space is a simple cycle. For each such element \(C\) its lower price is \(L_C=D_C+j_C\), with \(D_C\) a power of two and \(1\le j_C<2b\), since the cycle uses at most four branches and the upper price is below \(2D_C\).

Among any three distinct nonzero elements \(X,Y,Z=X+Y\) a unique largest \(D_Z\) would imply \(D_X+D_Y\le D_Z\), hence \(L_X+L_Y-L_Z<4b\). But \(X,Y\) share a full branch, so the difference is at least \(6b\). Thus each strict sublevel set of the \(D\)'s, with \(D_0=0\), is a subspace. In every subspace there are at least as many even elements as odd ones under parity of **original clique** edges. By taking complements and summing the level increments,
\[
           \sum_{\triangle}D_C-\sum_{\square}D_C\ge\min_{C\ne0}D_C .
\]
The initial positive level contributes its full height, since there are four triangles and three quadrilaterals. Each branch appears twice in each family, so their lower-price sums are equal. This implies \(\min_{C\ne0}D_C\le\sum_{\square}j_C-\sum_{\triangle}j_C<6b\). Yet every \(L_C\ge9b\) and \(j_C<2b\), a contradiction.

## 4. Counting all sites

Let \(u,t,b\) now count nonmarker low vertices with zero, one and two high neighbors, respectively. Let \(g\) be the sum of the degrees of the two markers inside \(L\). Then
\[
         u=b+2\mu-2c+4-g.
\]
The shared-contact count of Vivian 364 gives \(b\le3h-4\) for \(h\ge2\) and \(b=0\) otherwise. It uses separate active two-slot forest and bare two-slot dyadic-free projections.

The \(t\) exclusive sites induce paths and cycles. Tile each component in disjoint consecutive triples with at most two sites left over. A path, even a singleton, consumes precisely two external low incidences. Their total is at most \(3u+b+g\). A cycle is a whole component of \(L\), so the number \(a\) of these cycles is at most \(c\). The triple count in Section 3 gives
\[
\begin{aligned}
 t&\le 3(K+2)h+3u+b+g+2a,\\
 n&=h+u+t+b+2\\
  &\le (7+3K)h+6b+8\mu-8c+18-3g+2a\\
  &\le (7+3K)h+6b+8\mu+12.
\end{aligned}
\]
At \(h\ge2\) this gives \(n\le Ah+8\mu-12\). With \(h=1\) no triple can occur since both projections have no loop. Hence \(n\le13+8\mu\). With \(h=0\), \(n=2\mu+d-2\le2\mu+4\) and \(\mu\ge1\), since removal of one edge from a simple 3-connected skeleton leaves cycles. These estimates prove (1).

## 5. Scope

The projection thresholds depend only on the cited fixed-clique theorem. The effective alternative (2) uses the stated prior logical arguments. Neither estimate bounds \(q\) or rules out all large atoms. No use is made of the order-then-edge least unrestricted counterexample as a comparison for a logical deletion. In particular the coefficient \(28/15\) does not follow for the opened atom.

Run [the finite check](check_pinned_density.py) under Python 3.10 or later and compare with [the receipt](check_pinned_density.txt). It tests all capped contact profiles on up to three unpinned groups for the indicated high counts, recursively checks every permitted merge order on qualifying profiles, evaluates 1,008,477 arithmetic bounds, and tests the seven-cycle phase inequality on five possible dyadic values per cycle. These are synthetic tests. No graph-level formalization is claimed.
