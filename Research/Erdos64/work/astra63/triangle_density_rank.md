# Triangle density forced by two packing tests on one quotient

31 December 2026 UTC. A finite obstruction allowing any mixture of triangles and ordinary sites. No minimality assumption or order threshold. It also applies to mixtures of flexible turns and turns with only a common physical site. The calculation extends [the high window](upper_window.md) to a quotient which **may itself contain dyadic cycles**. The cost of the inflexible turns is counted in each of two possibly different families.

## 1. Cubic consequence

A finite nonempty simple cubic graph on n vertices with no dyadic cycle has at least
\[
                         (n+36)/22
\]
vertices outside triangles. More precisely in a connected such graph with t triangles and s vertices off them,
\[
                              t\le 7s-12 .                       \tag{1}
\]
There is no order comparison. The argument allows adjacent triangles and paths through unused ports within a region. There is a version for unrestricted degrees in §4.

## 2. Flexible and rigid turns

Let Q be a finite simple graph with
\[
       r=|E|-|V|+\kappa(Q)>0,\qquad M=\sum_{v\in Q}\lfloor d(v)/2\rfloor ,
\]
where isolates count toward the component count. The letter M here is a local capacity. For each simple cycle C of length j assign a nonnegative integer \(s_C\le j\). Require that the whole integer interval
\[
                            [2j-s_C,\ 3j-2s_C]                  \tag{2}
\]
miss powers of two. For example keep one physical seam edge per logical edge with each visited logical site furnishing a private turn. Allow \(s_C\) turns having zero internal length, and at the other turns allow one or two edges independently. For a turn using a triangle at two distinct sites use either triangle arc. A turn at one common site needs no edge. Every sum must be on a **single** simple physical cycle, which holds for separate physical pieces and a simple quotient cycle.

For a family F of edge-disjoint cycles write \(l(F)=\sum_{C\in F}|C|\) and \(s(F)=\sum_{C\in F}s_C\). Set \(\lambda(F)=r-r(Q-E(F))\). For each C use
\[
               d_C=\text{largest power of two strictly below }j,
          \qquad a_C=4d_C-3j+2s_C.
\]
Since \(j\le 2d_C\), the bottom of (2) is at most \(4d_C\), which is itself dyadic. Thus \(a_C\ge1\). Put \(a(F)=\sum_{C\in F}a_C\).

**Claim.** There exist a nonempty F and a possibly empty second family W, each edge-disjoint internally, such that
\[
\begin{split}
     2s(F)+2s(W)\ \ge\ &3r-M\\
       &+M-l(F)+a(F)\\
       &+r-\lambda(W)+3(l(W)-\lambda(W))+a(W).                 \tag{3}
\end{split}
\]
The last two lines are both positive, of parities M and r respectively. Indeed \(a_C\equiv j\bmod 2\), \(l(F)\le M\) by counting the incident edges, and \(\lambda(W)\le\min(r,l(W))\). If W is empty the last charge equals r. In particular if every family has \(s(F)\le S\), then
\[
                  4S\ge 3r-M+2+[M\text{ even}]+[r\text{ even}]. \tag{4}
\]
No disjointness between F and W is required.

## 3. Proof

In characteristic two take
\[
           P(t)=\sum_F t^{\sum_{C\in F}(|C|-d_C)} ,
\]
including the empty family. Since every score is strictly positive, \(P(0)=1\). At \(t=1\) its value is zero by odd cycle decomposition and \(r>0\). Thus a nonempty F attains its degree. In particular
\[
                    4\deg P=l(F)+2s(F)-a(F).                  \tag{5}
\]

Use [the deletion identity](dyadic_slack_rank.md#2-the-deletion-identity) with the principal edge weight t. For each cycle the difference of the assigned monomial and the principal product is
\[
                    t^{j-d_C}(1+t)^{d_C}.
\]
Expanding in the family W of corrections leaves a sum of products on the even edge sets of \(Q-E(W)\). That sum vanishes to order at least \(r-\lambda(W)\) at one. This follows by expanding one plus a first-order difference at every edge. Fewer than the rank many prescribed ones in a binary cycle space leave each nonempty affine fiber of even size. The use of that cycle space counts edge-disjoint decompositions with their parity, as required by the identity.

Choose W minimizing \(r-\lambda(W)+\sum_{C\in W}d_C\). Regardless of cancellation the order at one is at least this quantity. Consequently
\[
          4\deg P\ \ge\ 4r-4\lambda(W)+3l(W)-2s(W)+a(W).
\]
Combining with (5) gives (3). In particular a simple dyadic cycle of Q had to be scored at **half of its own length**, since its unaltered length need not occur in the assembly. No congruence from a half-integral edge labeling is used.

## 4. Counting physical triangles

In any simple dyadic-free graph choose a family of vertex-disjoint triangles, contract each to one vertex, and keep all other edges. The quotient is simple. Two edges to the same outside site give a square using the two-step triangle arc. Between different triangles two seams at distinct sites on both sides give a square by the one-step arcs. Coincidence on just one side is the preceding two-step case.

Use (2) for every quotient cycle. A turn costs zero internally at an original site not contracted. At a triangle it costs zero at a common corner and one or two at distinct corners. This is an actual independent choice even when there are other edges at the third corner. Thus in (4) one may take
\[
          S=\sum_{v\text{ off the chosen triangles}}\lfloor d_G(v)/2\rfloor
             +\sum_{v\text{ in the triangles}}\lfloor(d_G(v)-2)/2\rfloor.
\]
Every zero turn spends two different external incidences at its particular original site. This proves a finite test at arbitrary degrees, with r and M taken on the quotient whenever it has positive rank. Equivalently, for t chosen triangles we have \(S=M(G)-3t\) and \(r=r(G)-t\). If \(e_T\) counts the chosen triangles with at least two odd external corner degrees, then \(M=S+e_T\), by adding the three half-degrees inside each triangle. Consequently
\[
                    5 M(G)\ge 3r(G)+12t-e_T+2+
                                [M\text{ even}]+[r\text{ even}]. \tag{6}
\]

For a connected cubic graph all triangles are mutually disjoint. Two sharing an edge would make a square and two sharing just a vertex would require degree four. Use all t of them. Their vertices each have just one seam, so \(S=s\). The quotient is cubic on \(m=s+t\) sites, with \(M=m\) even and \(r=m/2+1\). In (4) this gives \(4s\ge m/2+6\), hence \(t\le7s-12\) and \(n=3t+s\le22s-36\). Sum over components for the first claim. More generally for an arbitrary connected graph of minimum degree three in which **the contracted triangles have only cubic corners**, all other sites contribute at their displayed capacity. Then
\[
            t\le\sum_{v\text{ off the triangles}}
                 (10\lfloor d_G(v)/2\rfloor-3(d_G(v)-2))
                            -10-2[M\text{ even}]-2[r\text{ even}].
\]
No parity alignment of the different types of turns was assumed. This does not force a positive density of triangles in the first place.

[Finite checks](check_triangle_density_rank.py) and [receipt](check_triangle_density_rank.txt) test the polynomial and the two family budgets on small quotients, including quotients with dyadic cycles, and the physical contraction calculation. They do not cover arbitrary orders.
