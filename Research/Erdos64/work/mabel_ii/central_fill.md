# One total count on the first two menus, exact additions on the third

1 January 2027 UTC. This is a direct three-position result separate from [the single-count ceiling](one_count.md). For comparable heights it needs only the **combined size** of the two main lists, a lower bound on each individual size and true access to short and long prices. The third menu is neither required to have half density nor to cover an interval. We also give a finite directional test using the actual deficit.

## 1. The two directions at a single target

Write \(A,B\subseteq[0,n]_{\mathbb Z}\), \(D=n+1-|A|-|B|\), and let C be another finite list of integers. For target \(z=n+v\) take any \(c\in C\). Use either sign \(\sigma\in\{1,-1\}\) and any
\[
 U\subseteq\{\sigma(c'-c):c'\in C,\ \sigma(c'-c)\ge0\}
                         \quad\text{with }0\in U,\quad k=|U|-1>0 .
\]
Set \(t=n+\sigma(v-c)\), \(H=\max U,\ g=\gcd U\). Use \(A',B'=A,B\) for the plus sign and \(n-A,n-B\) for minus. Suppose \(a\in A',\,b\in B'\) permit
\[
      g\mid t-a-b,\qquad
      t-a-b\ge H(3+\lceil2H/(gk)\rceil).
\]
Then
\[
                \boxed{\quad D+|v-c|<k\quad\Longrightarrow\quad z\in A+B+C .\quad}    \tag{1}
\]
Indeed the combined deficit at t is at most \(D+|v-c|\), by losing at most \(2(n-t)\) prices if \(t<n\). Apply [the sharp deficit cut](deficit.md#1-sharp-deficit-explicit-approach-length) to \(A',B',U\). In the minus direction a representation
\[
                   (n-x)+(n-y)+(c-c')=n-v+c
\]
gives precisely \(x+y+c'=z\). One can substitute any stronger reach bound or the exact cut. The inequality uses the *signed* D and is strict. For \(A=B=[0,m-1],\ n=2m+k-1,\ C=[0,k],\ z=n\), the reach holds for large m, \(D=k\), and the target is missed.

**Small third menu.** Fix \(0<\eta\le1,\,0<\mu\le1\). Suppose \(n-\min A'-\min B'\ge\mu n\) in both orientations. Let \(q=\max C-\min C\ge1\), and suppose C has at least \(\eta q\) adjacent-pair starts. For example take
\[
          q\le\frac{\mu n}{2(3+\lceil 6/\eta\rceil)},\qquad
          D+\operatorname{dist}(v,C)<\eta q/3,\quad
                    \operatorname{dist}(v,C)\le\mu n/2.          \tag{2}
\]
Then the target is covered. Pick a nearest c. Every adjacent pair lies on one side including c, so the richer side has at least \(\eta q/2\) such pairs and at least that many increments, with gcd one. The inequalities now imply (1). This works simultaneously throughout \(\min C\le v\le\max C\) if the largest distance there meets (2). In particular \(D_+=o(q)\) and mesh \(o(q)\) suffice when \(q=o(n)\) and the other constants are fixed. No density estimate on a moving subinterval of A or B was used.

## 2. A missed interior sum forces uniformity

For a finite version suppose \(C\) has a price within h of every integer in \([v-r,v+r]\), where \(r\ge1\) and \(h\ge0\) are integers. Suppose z is missed. Fix \(c_0\in C\) within h of v. The reflected set \(Q=z-c_0-B\) is disjoint from A. It lies in \([-h,n+h]\), so at most \(D+2h\) positions of \([0,n]\) are in neither A nor Q. For every \(c\in C\) also
\[
                           (A+c-c_0)\cap Q=\varnothing .         \tag{3}
\]
For an integer interval I and its translate \(I+d\), both in \([0,n]\), with \(|d|\le r\), choose c within h of \(v+d\). Each point of \(A\cap I\) moves into \(I+(c-c_0)\), of which at most \(2h\) sites lie outside \(I+d\). By (3) and the hole count,
\[
        \left||A\cap I|-|A\cap(I+d)|\right|\le E,\qquad E=D+4h.
\]
Use the opposite d for the reverse inequality. The same proof works for B. Put \(K=\lceil n/r\rceil\). Chaining translations within the range shows the count difference on any two equal-length intervals is at most KE. For a circular interval of the same length split into at most two ordinary subintervals and compare with the respective subintervals of I. Average over all cyclic translations in \(\mathbb Z/(n+1)\). We have proved for **every** I
\[
    \left||A\cap I|-\frac{|A|}{n+1}|I|\right|\le2KE,\qquad
    \left||B\cap I|-\frac{|B|}{n+1}|I|\right|\le2KE .            \tag{4}
\]
This is a deduction from **a single assumed miss**, even if the tested menus originally had unknown local densities. The shifts in (3) are implications of that miss. Adding two shifts to the physical price is never required.

Here is a precise final test. Choose a sublist \(C_1\subseteq C\) of minimum c, diameter H and k increments, of difference gcd one, and an integer \(t\le n\) with
\[
 \begin{gathered}
           t\le z-c\le 2n-t,\qquad
             t/2\ge H(3+\lceil2H/k\rceil),\\
         k>D_++4KE,\qquad
         \frac{\min(|A|,|B|)}{n+1}(\lfloor t/4\rfloor+1)>2KE .    \tag{5}
 \end{gathered}
\]
Under the mesh assumption z is then attained. The case \(D+2h<0\) is immediate. Otherwise, on a miss, choose two windows of \(t+1\) positions inside the n ranges, whose starts sum to \(z-c-t\). Their combined deficit is at most \(D_++4KE\) by (4) and both hit their first quarter. The sharp deficit cut gives the contradiction. As before, true cheap residue offers can be used in place of gcd one by checking the corresponding reach on the actual two windows.

## 3. A central interval from three lists

Let \(n\to\infty,\ A,B\subseteq[0,n]\), with \(|A|,|B|\gtrsim n,\ D_+=o(n)\). Take \(C\subseteq[0,n]\) with mesh \(o(n)\) over the whole n range, including the two endpoint gaps, and \(\Omega(n)\) adjacent-pair starts. For every fixed \(\xi>0\),
\[
                    [(1+\xi)n,(2-\xi)n]_{\mathbb Z}\subseteq A+B+C          \tag{6}
\]
eventually. Indeed apply §2 at \(r=\lfloor\xi n/2\rfloor\), using the uniform maximum approximation error h. Here \(KE=o(n)\). For \(t=\lfloor\xi n/2\rfloor\) any c passes the first test in (5). Divide C into bins of width \(\zeta n\) for a sufficiently small fixed \(\zeta\), retaining in one of them at least \(c_1\zeta n\) adjacent pairs with \(c_1>0\) independent of \(\zeta\). There are only \(O_\zeta(1)\) straddling pairs. Use its entries as \(C_1\), so \(H/k\) is bounded independently of \(\zeta\), and choose \(\zeta\) to fit the reach. The remaining inequalities of (5) hold for large n.

The assertion persists if C ends at \(n+o(n)\) rather than n. One can just omit higher entries for (6). More generally to test a single \(v\in(0,n)\) separated from the two ends by a fixed fraction it suffices that C has the mesh on a **neighborhood** of v and a dense adjacent-pair bin in \([0,n]\) as in (5). These two resources may have completely different locations.

## 4. The two boundary powers together

Do not infer an endpoint from (6). Suppose instead that **both** \(z_1=n+o(n)\) and \(z_2=2n+o(n)\) are missed. Use the same C as in §3, allowing maximum \(n+o(n)\). Take \(c_1=\min C=o(n)\), \(c_2=\max C=n+o(n)\). For each j the set \(Q_j=z_j-c_j-B\) misses A and fills its complement in \([0,n]\) up to \(o(n)\). For a displacement d between zero and \(n/2\), in the proof of (3) use the first target and choose \(c\in C\) with \(c-c_1=d+o(n)\). For \(-n/2\le d<0\) use the second target and choose \(c-c_2=d+o(n)\). The mesh makes both errors uniform. Therefore every interval comparison in (4) still holds with \(o(n)\) error, and the same for B by symmetry.

There are linearly many adjacent pairs in C even after restricting them to \([\tau n,(1-\tau)n]\) for some fixed sufficiently small \(\tau>0\), since the two deleted strips have length \(2\tau n+o(n)\). Use a short dense bin of such pairs as in §3. Now \(z_1-c\) is bounded away from both 0 and \(2n\) in units of n. Take \(t=\lfloor\tau n/3\rfloor\) and apply the same final window test. The contradiction proves that **at least one of the two specified boundary targets is attained**. No adjacency of the unreduced menus A,B is needed.

## 5. A direct dyadic theorem

Take three genuinely independent positions on **one** simple cycle, or two fixed positions together with a set C of outside totals each permitting both of their entire menus. Let the first two lists have maxima \(p,q\) with \(q/p\to1\), \(p\to\infty\). Assume
\[
  |A|,|B|\gtrsim p,\qquad |A|+|B|\ge p-o(p).
\]
The third list C has extrema \(o(p),p+o(p)\), maximum gap \(o(p)\) and \(\Omega(p)\) adjacent-pair starts. Allow also a fixed outside translation \(w=o(p)\). Then
\[
                         (A+B+C+w)\cap\{4,8,16,\ldots\}\ne\varnothing
\]
eventually. Put \(n=\max(p,q)\). The first power at least n, divided by n, has a subsequential limit in \([1,2]\). For an interior limit use (6), subtracting w from that power. For either endpoint use the two successive powers with ratios tending to one and two and apply §4, subtracting w from both. This exhausts all contrary sequences. By compactness sufficiently small fixed error fractions in the height comparisons, combined count, mesh and exterior cost suffice given fixed positive cardinality and adjacency coefficients.

For a genuine third whole slot whose maximum is asymptotic to p, the adjacent count follows from [linear runs](../astra63/linear_consecutive.md). Its minimum must be checked separately for a series slot. A raw has minimum \(o(p)\), and the mesh condition follows from [vanishing gaps](../astra63/vanishing_gaps.md). A collection of smaller positions is equally valid if **their independent sum** has these properties. For example many terms of largest maximum \(o(p)\), sum of maxima \(p+o(p)\), summed minima \(o(p)\), unit changes and uniform linear excess cardinalities give the stated mesh and adjacent count by [uneven interpolation](../astra63/uneven_sumsets.md).

Thus two costs with a combined near-half **total** and a third adjustable passage suffice under the indicated comparisons. Two individual lower half estimates are unnecessary. Neither a generating approximation to a simple cycle nor two alternative votes of one repeated edge can replace the simultaneous price hypothesis.
