# A physical cutoff bound independent of both end degrees

31 December 2026 UTC. This removes the high-incidence terms in [Vivian 670 §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/7644be3e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-670.md). It uses the central-tip observation of [the logical cutoff argument](first_over.md#2-interior-contacts-and-two-extra-cuts), now solely on the true physical graph. We do not estimate the number of neighbors of either end strip. Instead we cut one level a little farther in.

## 1. The theorem

Let G be any connected finite simple dyadic-free graph of order \(w\le 2N\), with N the least order allowing at most one bivalent and no other low vertex, infinity permitted. Write z for the number of vertices below degree three in G. Fix distinct sites s,t, and let A consist of **physical edge lengths** of all simple s,t paths. For positive integer \(k\le\max A\) set
\[
 m=\min(A\cap[k,\infty)),\qquad
 E(A)=\max_{[a,b]_{\mathbb Z}\subseteq A}(b-2a).
\]
Then for absolute \(c,C>0\), simultaneously for every k,
\[
                  E(A)\ge c m-C\big(k+z+\sqrt{w\log(2+w)}\big).     \tag{1}
\]
More precisely one may use \(\sqrt{w\log(2+u/m)}\) in place of the last error, where u is the greatest consecutive interval width of A. There is no degree condition. The physical order license includes the range of a true unrestricted minimum because its order is at most \(2N-1\). This is an order-relative estimate, with unevaluated coefficients.

## 2. How close the path can come to its ends

Fix any realizing path \(P=v_0,\ldots,v_m\). Call an index central if \(k\le i\le m-k\). If \(i<j\) and at least one index is central, every simple \(v_i,v_j\) path internally missing P has length at least \(j-i\). Indeed the portion outside the replaced interval retains \(i+m-j\ge k\) edges, so shortening would contradict the definition of m. This concerns paths that avoid all *other* P visits. Consecutive edges of P itself also meet the bound.

Let \(R=\lceil\sqrt w\rceil\). We may suppose \(m\ge 8(k+R)\), since otherwise the singleton m already proves the assertion after increasing C. Use as a source set
\[
                          I=\{v_i:k+2R\le i\le m-k-2R\}.
\]
Every P site at graph distance at most R from I has central index. To prove this, along a shortest such approach record its successive P visits, including the starting visit in I. Up to and including the first noncentral visit, the length between each two visits is at least the absolute index difference by the preceding observation. The total to that first noncentral visit would exceed \(2R\). This is impossible. In particular this argument works even if the two end strips have edges between them or external neighbors of arbitrary degree.

Among the distance levels \(1,\ldots,R\) from I choose one with at most \(w/R\) sites. Let B be the graph induced by the closed neighborhood up to **and including** the chosen level. It is connected since I is a path interval. All vertices strictly inside this level retain all original stars. Thus B has at most \(z+w/R\) low sites, irrespective of the degrees on the chosen level.

## 3. The retained terminal test

Let a and b be the smallest and largest indices on P in B. In fact if the chosen level is r, our splitting argument also gives
\[
                    a=k+2R-r,\qquad b=m-k-2R+r.
\]
No more distant site is present, and all intervening P sites are reached along P. Every \(v_a,v_b\) path in B has length at least \(b-a\) by splitting it at its P visits, all of them central. Therefore its terminal distance \(d_B=b-a\) is at least \(m-2k-4R\ge m/2\).

The entire terminal menu \(A_B\) has a fixed translation into A by the unchanged P prefix and suffix of **total** length \(q=a+m-b\le2k+4R\). Their interiors are outside B because the endpoints were selected at the two extreme contacts. In particular each translated price is attained on one simple path regardless of any intermediate contacts with P inside B. Thus \(E(A)\ge E(A_B)-q\), and the interval width in B is at most u.

Apply [the extended physical distance charge](true_nested.md#1-a-local-distance-charge-beyond-the-comparison) in B. We obtain
\[
  E(A)\ge c(m-q)-q
      -C_0\big(z+w/R+\sqrt{w\log(2+2u/m)}\big).
\]
Since \(R+w/R=O(\sqrt w)\), this proves (1) in the sharper form.

## 4. Actual cycle consequences

Fix a physical edge e of a connected dyadic-free graph H of order \(w\le2N\), with z low sites. Suppose it lies on some cycle of length at least \(k+1\), with \(k\ge1\). Let l be the least such cycle length **through e**. Delete e, giving a connected graph with at most \(z+2\) low sites. Its terminal interval excess is less than one, since the closing edge shifts every price up by one to a simple cycle. Its first price at or above k is exactly \(l-1\). We obtain
\[
            l=O\left(k+z+\sqrt{w\log(2+w/l)}\right).
\]
The same estimate holds for the least cycle at least \(k+2\) using two specified incident edges at a vertex of degree at most three, by deleting the vertex, taking the relevant connected component, and spending two lead edges. An even support or a walk with repeated vertices is not used here.

In particular the high-degree alternative at both ends of [Pass 670](https://github.com/EvanDashRust/Conjecture-Killers/blob/7644be3e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-670.md) cannot permit a sequence with \(m/(k+z+E_++\sqrt{w\log(2+w)})\to\infty\), even at unbounded degrees. The proportional loss in k still allows missing specific high prices, including every dyadic if no further information is used. [Finite controls](check_physical_cutoff.txt) check level choice, distances, degree counts and containment for cutoff paths, separately from the written price input.
