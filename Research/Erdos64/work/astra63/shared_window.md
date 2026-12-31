# A finite bound for the two intersecting parents in Vivian 651

31 December 2026 UTC. This treats only the last case of [Pass 651](https://github.com/EvanDashRust/Conjecture-Killers/blob/680fef98/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-651.md). The local chord tables here use a separate [finite enumeration](check_shared_window.py) with [receipt](check_shared_window.txt).

## 1. Conclusion and setup

In a connected simple graph of minimum degree two with at most four bivalents, with no dyadic and no length in
\[
                       {\cal W}=\bigcup_{D=2^j}(D/2,2D/3)\cap\mathbb Z,
\]
the last possibility of Pass 651, a pair of intersecting equal parents of length \(m\ge11\), must have
\[
                              m\in\{11,43,171,683\}.
\]
No survival or exclusion is claimed here for these four values. In particular the order in this case is at most 1365.

Use the setup of that pass. There are edge-disjoint simple cycles A,B, each of length
\[
                       m=4a-1,\quad D=6a-2,\qquad
                       a=3,11,43,171,683,2731,\ldots
\]
with D a power of four. The sequence of a uses \(a\mapsto4a-1\). The cycles cover every vertex. Shared vertices have degree four with exactly the incidences of these two cycles. The remaining edges form a matching on private sites. A matching edge from one parent to the other is called a seam. The other matching edges are called private chords, with \(l_A,l_B\) their numbers. All arguments below concern \(a\ge683\).

## 2. Consecutive contacts give a matching of short ears

A contact on A is a shared vertex or a site of a seam. Map it to its position on B, itself in the first case and its partner in the second. The map is injective. The \(u_A\) remaining sites of A are its bivalents and the tips of its private chords. Thus \(u_A=2l_A+b_A\) with \(b_A+b_B=4\).

Any consecutive pair of contacts adjacent along A gives a proper B-ear, using the one A edge and the seams at its private ends. Its length p is 1, 2 or 3. The shorter B span d of its tips satisfies
\[
 \begin{array}{ll}
 d\le p: & (p,d)=(2,1)\text{ or }(3,3),\\
 d>p:   & a+p+1\le d\le (3a-3)/2-p
                 \quad\text{or}\quad 2a-p\le d\le2a-1.          \tag{1}
 \end{array}
\]
Indeed \(p=d=1\) would repeat a physical edge. For \(d\le p\) check \(d+p\) against four and five. For \(d>p\), use the complementary cycle \(m-d+p\) to exclude \([3a-1,m-1]\) and the short cycle \(d+p\) to exclude \([(3a-1)/2,2a-1]\). Call the first row near and the second far. Each private chord of B is also in the far row with \(p=1\).

No two near edges can meet at a private A site. Indeed if that site is between two other contacts take the full two-edge segment along A with seams at the outer ends as necessary. It is a proper B-ear since the middle is private. Its B span is the absolute sum or difference of the two near displacements, nonzero by injectivity. If both other sites are shared, the new ear has length two and span two, giving a square. With one shared it has length three and span two or four, giving five or \(m-1\). With neither shared it has length four and span six, giving \(m-2\). These are forbidden. There is no near edge with two shared ends by (1). Thus a run of near edges has length at most two.

Choose a maximum matching of far edges along A of size \(v_A\). Then
\[
                              m\le4u_A+4v_A.                    \tag{2}
\]
Indeed at most \(2u_A\) edges have a noncontact end. The other edges consist of near and far runs around the cycle. For each run of q consecutive far edges count q, plus at most two near edges immediately following that run. This costs \(q+2\le4\lceil q/2\rceil\). The number of remaining near runs preceded by noncontact segments is at most \(u_A\), each costing at most two. If the cycle is all far use \(m\le4\lfloor m/2\rfloor\). It cannot be all near.

The matched far edges give B-ears with mutually disjoint closed supports. Each has its prescribed tips on B and any open sites are private to A. They are also disjoint from all private chords of B, since those tips are not seam contacts or shared vertices. Apply the same construction in the other direction, as a **separate** test.

## 3. Coordinates on one parent

On B keep these \(v_A\) far ears together with the \(l_B\) private chords. Orient each along its shorter span and let x be the initial position modulo m. Its doubled center is \(c=2x+d\) modulo \(2m\). Give each record of price one weight two and all others weight one. This counts at least \(2l_B+v_A\), even when a shared-shared ear also has price one.

Restrict to any window of \(a+3\) consecutive coordinates modulo \(2m\). Lift the centers to one actual interval. For two records write
\[
             h=|c_i-c_j|,\quad b=|d_i-d_j|,\quad P=p_i+p_j .
\]
Their shorter intervals have endpoints \((c-d)/2,(c+d)/2\). These intervals overlap because \(h\le a+2<d_i+d_j\), and their union has length below m. No equality \(h=b\) is possible by endpoint disjointness. Thus there are just two cases.

* If \(h>b\) the intervals interlace and the two gaps between respective starts and respective ends total h. The complementary gaps with both ears give length \(m-h+P\). We must have \(h\le P\), since otherwise this length belongs to \([3a-1,m-1]\) by \(P\ge2\). The shorter pair of gaps with the ears gives length \(h+P\).
* If \(h<b\) the intervals nest and the two between-tip gaps with the ears give length \(b+P\).

Consequently
\[
       h\ne b,\qquad h<b\text{ or }h\le P,\qquad
       \max(h,b)+P \text{ is neither dyadic nor in }{\cal W}.     \tag{3}
\]
This uses two actual disjoint ears and one physical parent only. It does not close simultaneously by complementary arcs of both original parents.

## 4. Integer bounds and conclusion

The finite calculation gives the following upper weights under (3), for any subfamily in the center window with d in an interval of the indicated number of consecutive integer values:
\[
                       3\longmapsto4,\qquad 18\longmapsto10 .
\]
For clarity, translate the least d to zero and the first center among such records to zero. At this first record choose p in \(\{1,2,3\}\). All other centers have the parity of their translated span, and their absolute values are at most the larger of six and the span interval length, by (3) with this first record. List all these records, forbidding a nonpositive center at translated span zero. Retain just those satisfying (3) against the first. On this finite graph of pair compatibilities solve maximum-weight clique by deleting one candidate or taking it and retaining just its neighbors. This is an upper bound regardless of further global restrictions.

On 338 consecutive span values the upper weight is 80. Partition into nineteen blocks of eighteen values, padding the last one. Differences of block indices 8, 16 or 17 are impossible between occupied blocks. Indeed \(b>6\) then and all possible \(b+P\) are forbidden. At most eight blocks can therefore be occupied, by the [binary subset recurrence](check_shared_window.py). At the first remaining block, delete it or take it and delete all three prohibited later indices. This proves the claim together with the eighteen-value bound.

The ordinary interval of (1) lies in a common interval of \(w=(a-7)/2\) span values, starting at \(a+2\). The other range lies in just three values. For \(a=683\), \(w=338\). After j further steps \(a\mapsto4a-1\), we have
\[
          w=338\cdot4^j+10(4^j-1)/3 .
\]
Partition into \(4^j\) intervals of length 338 and \((4^j-1)/3\) of length ten. A ten-value interval costs at most ten by the eighteen-value estimate. Counting also the long spans, the weight per center window is bounded by
\[
                        H_j=80\cdot4^j+10(4^j-1)/3+4 .
\]
Each record appears in exactly \(a+3\) windows. Thus
\[
                       2l_B+v_A\le \frac{2m}{a+3}H_j<8H_j,
\]
and the reverse test gives \(2l_A+v_B<8H_j\). But summing (2) on the two parents gives
\[
                         2m\le16+4(2l_A+v_B+2l_B+v_A)<16+64H_j.
\]
At \(a=683\), \(2m=5462>5392=16+64H_0\). At each next step m increases to \(4m-1\) and \(H_{j+1}=4H_j-2\), so the strict numerical contradiction persists. This proves the finite bound.
