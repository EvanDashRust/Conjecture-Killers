# A finite additive improvement for cubic triangles

1 January 2027 UTC. A computer-assisted result with **no assumed upper order**. It concerns the cubic branch, not a reduction of the general problem to that branch. Use the contraction of [triangle gap §1](triangle_gap.md#1-result-and-abstraction) and the first valuation from [the previous triangle test](../astra63/triangle_density_rank.md). The separate strict coefficient gain needs no calculation from this note.

## 1. Claim

In a nonempty finite simple dyadic-free cubic graph on n vertices let s count vertices outside triangles and t count triangles. Then
\[
                       \boxed{t\le7s-20,\qquad 22s\ge n+60 .}       \tag{1}
\]
Prove it on a connected component. The quotient Q contracting **all** triangles is simple cubic on \(m=s+t\) vertices. Its s original sites are rigid and its other sites are flexible. There is no all-rigid triangle. A simple cycle of order j containing k rigid sites supplies the entire interval
\[
                         [\,2j-k,\ 3j-2k\,] .
\]
It therefore misses all powers from four on. These conditions persist in subgraphs. Each passage used in a test is one simple physical cycle, with independent turns at its own flexible sites.

Work also on connected subgraphs of Q with z bivalents and all other degrees three, \(0\le z\le2\). Use m,s for their own data. Their cycle rank is \(r=(m-z)/2+1\). Put
\[
    a=8s-m,\qquad B=4s+m-3r=(a+3z)/2-3 .
\]
We will exclude \(a\le18\) for \(z=0\), \(a\le9\) for \(z=1\), and \(a\le8\) for \(z=2\). For the cubic case a is even and equals \(7s-t\).

## 2. The first valuation and the two binary budgets

For a cycle C use \(d_C\) the largest power strictly below j and \(a_C=4d_C-3j+2k\ge1\). Write \(\ell(F),s(F),d(F),a(F)\) for sums over vertex-disjoint cycle families F, equivalent here to even edge sets. Let \(\lambda(F)\) be the lost rank on deleting their edges. Consider
\[
                             P=\sum_F t^{\ell(F)-d(F)}
\]
over the binary field. The constant coefficient is one, and at one the polynomial vanishes since the graph has positive rank. Choose a nonempty F attaining its degree. By [the correction expansion](../astra63/triangle_density_rank.md#3-proof), that degree is at least the minimum of \(r-\lambda(W)+d(W)\) over families W including the empty one. Choose a minimizer W. Set
\[
 \begin{split}
    U &= m-\ell(F)+d(F),& V&=r-\lambda(W)+d(W),\\
    X &=4U-3m+2s=m-\ell(F)+2(s-s(F))+a(F),\\
    Y &=4V-3r+2s=r-\lambda(W)+3(\ell(W)-\lambda(W))
                                   +2(s-s(W))+a(W).
 \end{split}
\]
Both X and Y are positive, of parities m and r respectively. Let \(\operatorname{pc}\) count ones in binary. Since the d terms are powers and every cycle pays at least one,
\[
       \operatorname{pc}(U)\le X,\qquad \operatorname{pc}(V)\le Y,\quad
       X+Y=B-4(m-U-V)\le B.
\]
In particular \(a\ge0\) in our ranges. The three target thresholds make B at most 6, 3 and 4 respectively. For even m, \(X\ge2\). Consequently \(X+Y=B\) throughout, so \(m=U+V\) and the top score is V. Eliminate s to obtain
\[
        5U-11V=2(X-Y)-6+3z,\qquad 22s=4U+3a-X.                    \tag{2}
\]

The [first calculation](check_triangle_gap.py) solves the signed equation in binary. At carry c choose low bits u,v, reduce the two bit allowances by u,v and pass to \((c-5u+11v)/2\) if integral. A pair of zero bits reduces any nonzero admissible carry in absolute value. At zero carry omit the zero-bit self-loop, include the all-zero suffix and check that no positive suffix exists from any reached zero state. This last check matters since a positive homogeneous tail could be shifted arbitrarily. The recursion visits 137 states and leaves 18 rows after the order and integrality tests.

For a second bound on this recursion the carry always has absolute value at most 11. No positive homogeneous tail is possible. With only one allowed bit on either side this is immediate from \(5U'=11V'\). With two on the U side one needs \(U'=2^l(1+2^j)\), \(j\ge5\) by divisibility by 11. Thus \(V'/2^l\equiv15\bmod32\), since the inverse of 11 modulo 32 is three. This requires at least four V bits. The two plus four case would exhaust both original budgets with a nonzero initial carry. With four U bits and two V bits a positive homogeneous tail needs both V bits, leaving lower bits with nonnegative difference, whereas the initial carry is \(-2\). These cover all budgets with both counts at least two. Four successive zero-bit pairs require zero carry already, so no nonzero digit occurs above position 23, starting at zero. This bound permits a separate enumeration by sparse binary integers.

## 3. The second valuation uses both incidences

Set \(L_C=2j-k\), let \(D_C\) be the largest power strictly below \(L_C\), and put \(e_C=2D_C-3j+2k\). Here \(D_C\ge4\) because a base length three would require an all-rigid triangle, and four is itself prohibited. Avoidance gives \(e_C\ge1\). Use
\[
                      P'=\sum_F t^{\sum_F(L_C-D_C)} .
\]
Again the top family is nonempty. If its order sum is \(m-u\) then
\[
                    G=m-2\deg P'=u+\sum_F e_C>0 .
\]
G has parity m. If v of the omitted vertices are rigid, its sum of powers is
\[
          2(m-u)-(s-v)-(m-G)/2 .
\]
This is a positive multiple of four with at most \(G-u\) binary ones.

Use the principal price \(L_C\) in the correction expansion. A corrected cycle costs \(D_C\) orders at one because \(1+t^{D_C}=(1+t)^{D_C}\). At a remaining graph of rank q, with b original rigid sites not on corrected cycles, the principal sum has order at least
\[
                         R(q,b)=\max(\lceil q/2\rceil,\,2q-3b).      \tag{3}
\]
Indeed its weights count two per active edge and subtract one at every used rigid site. Expand the latter factor at each such site as \(1+(t^{-1}-1)I_v\), where \(I_v\) indicates nonzero local incidence. A choice of p factors costs p orders and imposes at most \(2p\) affine coordinate restrictions after splitting into the possible nonzero local patterns. The even condition at a site of degree at most three leaves at most two independent coordinates. On a nonempty affine slice of dimension w the sum of \(t^{2|X|}\) has order at least \(2w\). In the expansion over required occupied edges each required edge costs two orders, and fewer than w constraints have even fiber size. Thus the contribution costs at least \(p+2(q-2p)_+\), which implies (3). Vertices of corrected cycles have at most one residual edge so cannot be active there.

It follows that some correction family has
\[
              2\big(\sum D_C+R(q,s-w)\big)\le m-G,                 \tag{4}
\]
where w counts its rigid sites and \(q=r-\lambda\). Write \(b'=\ell-\lambda\), \(E=\sum e_C\), \(i=q-2(s-w)\) for this family. Then (4) gives
\[
        G+2w+3b'+E+\max(i,-2i+[i\text{ odd}])\le B .
\]
The empty family is checked separately. For a nonempty family \(\ell=r-q+b'\) and \((3\ell-2w+E)/2\) is a multiple of four with at most E binary ones. These are finite tests with \(G,w,|i|,b',E\le B\). Five rows are eliminated.

## 4. An exit requirement on one family cycle

Recover **all** possible top families F from §2 by listing the allowed \((j,k)\) with \(a_C\le X\). Take unordered lists with total rigid and flexible counts at most those available and
\[
                        m-\ell(F)+2(s-s(F))+a(F)=X .              \tag{5}
\]
The list length is at most X. This leaves 54 families.

For each cycle C in a list let q count its sites with no chord of that cycle. Use \(D=D_C,\ e=e_C,\ b=L_C-D\) here. When
\[
 \begin{gathered}
 D\ge8,\quad 1\le e\le3,\quad b+3\le D/2,\quad
       9(b-1)\le4(D-e),\\
          2\lceil j/3\rceil-k\ge b,\qquad
                         2(b+3)<L_C ,
 \end{gathered}                                                     \tag{6}
\]
the chord count forces
\[
                 q\ge j-k-b+1-2\lfloor k/2\rfloor .                \tag{7}
\]
The last subtraction can be omitted if the graph is 3-edge-connected and \(j<m\). In both versions round up to the parity of j. On a fully flexible pentagon \(q=5\) since a chord makes a prohibited flexible triangle.

Here are the finite details. For each chord choose the arc of smaller open upper cost U and denote its open lower cost by V. Then \(U\le\lfloor(2D-e-2)/2\rfloor\le D-e\) since each endpoint contributes at least one and \(e\le3\). Shortening the original cycle gives \(V\le b-1\). On the small chord cycle the low is at most \(b+3\le D/2\). Consequently its upper is less than \(D/2\), giving \(U\le D/2-3\). No disjoint collection of closed chosen arcs can have total V at least b. A minimal such collection of two costs at most \(D-6\) in U. With at least three the bound is \(9(b-1)/4\) as in [disjoint shortcuts](triangle_gap.md#6-a-disjoint-family-of-chord-shortcuts). Each would realize D.

If the arcs cover the circle, a minimal cover has at least three members by the last comparison in (6). The same circular count gives at least \(\lceil j/3\rceil\) open sites on disjoint closed arcs, impossible by (6). Otherwise the line count there gives \(2I\ge j-q-2c\) for I disjoint open sites, where c counts connected components of the arc union without an unmatched site. Each such component uses at least two rigid sites by the rank bound on its path and internal chords. If \(j<m\) and the graph is 3-edge-connected, it cannot exist since its entire vertex set has just the two exterior cycle incidences. Now \(2I-k\le b-1\) proves (7).

First apply this calculation without 3-edge-connectivity to the only surviving row with \(z>0\), namely \(z=2,m=26,s=4\). Its family consists of a \((3,1)\) and a \((23,3)\). The latter needs at least nine unmatched sites, but at most three go to the triangle and at most two are bivalent. Thus no such row exists. In a cubic violation a bridge would give two pieces with \(z=1\) and one with \(8s-m\le9\), by adding the two scores. With no bridge a 2-edge cut gives two pieces with \(z=2\) and one with even \(8s-m\le8\). The cut edges cannot share an endpoint since its third edge would then be a bridge. These are precisely the cases already excluded. Hence the stronger chord count is available for all the cubic rows when \(j<m\).

## 5. Counting cross edges and the last two patterns

For two different cycles in the proposed family, two edges between them make **four** simple cycle tests, one arc per parent in each. For a \((j,k)\) parent take the shorter separation d in edges, from one to \(\lfloor j/2\rfloor\). With z rigid endpoints and r internal rigid sites on the short arc, the two closed arc types are
\[
                  (d+1,r+z),\qquad(j-d+1,k-r).
\]
Test all feasible parameters. For every pair of arc types across the two parents add their components and test the resulting interval, also excluding an all-rigid triangle. If no pair of separations works the cross multiplicity is at most one. Otherwise, for a third edge, measure the other two separations relative to it in cyclic coordinates, allowing both signs on both parents. Their difference must give another allowed separation pair. If impossible the multiplicity is at most two. Otherwise use just the smaller parent order.

Thus an upper bound on q in (7) is z for the whole tested graph plus three times the number of vertices outside F plus the sum of the cross caps to the other members. Every listed family violates such a bound except two. These have one cycle, respectively \((7,3)\) and \((13,4)\), and one uncovered flexible site. Enumerate the rigid positions, the three neighbors of that site on the cycle, and a perfect chord matching on the other sites, checking both arcs of each proposed addition. In the first case no triple survives. In the second, 52 triples leave 26 matchings in total. The last check follows simple cycles in each of those graphs and finds a prohibited one every time.

This proves (1) under the finite calculations. [Checker](check_triangle_gap.py) and [receipt](check_triangle_gap.txt) include every step of the order-free arithmetic reduction and final matching search. The algebra and the reduction of tests to actual circuits are written arguments, not proof-assistant results.

A [second program](check_triangle_review.py) and [receipt](check_triangle_review.txt) check the 24-bit bound by direct sparse-integer enumeration, reevaluate the second valuation by residual rank, generate the same families via partitions into powers, and check cross caps by cyclic shifts. For both remaining cases they use a different matching recursion. All 26 completions give an explicit simple physical dyadic after replacing flexible sites by triangles. Enumeration of residual even-set polynomials in the subcubic graph atlas tests (3) separately.
