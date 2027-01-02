# Almost linear counting in a forest by using price differences

2 January 2027 UTC. This is a combinatorial strengthening of [the tree and forest arguments](shared_cheap_forest.md) at a different price test. We first count **differences of prices** on one passage. A fixed number of independent passages convert this to almost the same power in **ordinary** prices, with no assumption that a second copy of any single passage is present. The main new step for many owners of one cut is to divide just the straddling leaves into short local lists. The two sides of one tree need never be used simultaneously.

## 1. Statement

Use a simple path P and a family of a disjoint trees meeting P only in their designated leaves. There are N designated locations in all, at distinct path vertices. Allow singleton trees and prune excess branches. The letter N here is just a count. No dyadic hypothesis, size comparison or degree bound is used.

Write \(D_s\) for the set of lengths of all simple paths with the original ends using only P and at most \(2s\) tree turns. A turn is a path within one tree between distinct designated leaves, otherwise avoiding P. The same tree can be used more than once when the resulting path is simple. P itself is allowed, including at \(s=0\). Define
\[
              r=\max\{l\ge0:\ |D_s-D_s|\ge s+1
                                      \text{ for all }0\le s\le l\}.
\]
The maximum exists by finiteness, and \(|D_{r+1}-D_{r+1}|\le r+1\). For any fixed \(0<b<1\) we claim
\[
                     \boxed{N^b\le C_b(r+a).}                    \tag{1}
\]
In particular at a cap of \(2k\) turns, if all differences number at most k, then \(N=O_b((k+a)^{1/b})\). The bound includes any number of interlacing trees.

We will repeatedly use additivity of the budget. Given sublists supported in disjoint P intervals using disjoint sets of trees, with their own parameters \(r_i\), one has \(\sum r_i\le r\). For each \(s\le\sum r_i\) distribute s among \(s_i\le r_i\). All prices combine independently at the fixed intervening portions. Thus the difference set at s contains the sum of the individual difference sets, of cardinality at least \(1+\sum s_i\) by ordinary integer addition. Similarly \(\sum a_i\le a\). Monotonicity under a single restriction follows as well.

## 2. A single tree

A tree contributing N leaves by itself satisfies
\[
                        N\ll (r+1)\ln(2+N).                    \tag{2}
\]
Use the [leaf-centroid split](shared_cheap_tree.md#1-a-capped-count-for-a-tree). At \(N\ge3\) choose a vertex o with at most half the leaves in each branch. At any three leaves at least one tree distance differs from the P span by going via the middle leaf, so \(r\ge1\). For each leaf x use its path coordinate and write \(d_x\) for its distance to o.

For fixed leaves \(u<x<v\) with x in a different branch from each of u and v, the changes using first the u,x pair and separately the x,v pair are
\[
             d_u+u+d_x-x,\qquad d_x+x+d_v-v .
\]
The difference is \(2x\) plus a fixed constant up to sign. Consequently the number of such x at the indicated fixed extremes is at most \(r+1\), by the **difference** bound on \(D_1\). We do not multiply two ordinary cardinalities here.

Take the first and last leaves. If in the same branch they account by this test for all the other branches, at least half the leaves. Otherwise, they count the leaves off their two branches. The leaves in the first branch after the first leaf outside that branch are paid by this latter leaf and the last one. Count the analogous sites in the last branch from the other direction. In all there are at most \(3(r+1)\) counted leaves. Only an initial run of the first branch and a final run of the last branch remain. Each has at most half the leaves. Recurse in their minimal subtrees within their own disjoint intervals. These subtrees are disjoint even though they arise from the same tree, since neither meets o. Thus their r budgets add by the same direct concatenation.

At each depth the sum of r on nonterminal calls is at most the original r, and each such call has \(r\ge1\). Including the first same-branch case, the count at nonterminal calls is \(O(r)\) per depth. There are \(O(\ln(2+N))\) depths and at most twice as many terminal calls as nonterminal calls, plus one. Terminal calls of size at most two cost a constant. This proves (2).

## 3. Straddling a fixed cut

Cut between consecutive P sites. Keep only trees with designated leaves on both sides, and then list all their left leaves in path order. Write \(N_0\) for the length of this list. For each one tree, the entire interval in **list ranks** from its first left leaf b to its last left leaf c has at most
\[
                          M=O((r+1)\ln(2+N))                    \tag{3}
\]
members, with a common integral upper bound. This is immediate when \(b=c\). Otherwise the tree's own leaves cost that much by (2). For another tree's leaf \(b<x<c\) take one of its right leaves y. Use a turn between b and c of increment A and one from x to y of increment B.

As in [the reversal test](shared_cheap_forest.md#2-a-balanced-span), the two turns with P traversed backwards from c to x give a single simple replacement of increment \(A+B+2(c-x)\). Compare it to the replacement using the second turn alone. Thus \(D_1-D_1\) contains \(A+2(c-x)\), injectively in x. There are at most \(r+1\) such x **in all other trees combined**, proving (3).

Partition this list of \(N_0\) left leaves into consecutive blocks of \(2M\) ranks, allowing short end blocks and a uniform random shift. Drop every tree crossing a block boundary on this list. Each tree survives with probability at least \(1/2\) by (3). At some shift the surviving sublists have sizes \(n_j\) with
\[
                      n_j\le 2M,\qquad\sum n_j\ge N_0/2 .
\]
Within each sublist keep only its designated leaves and the minimal subtrees on them. The different sublists have disjoint owner sets and disjoint closed P intervals. In particular all of their **left-side** budgets can be added. We did not attempt to add any of the right-side budgets of the same trees. The reflected assertion on right leaves holds separately.

## 4. Induction on all leaves

Fix \(0<b<1\). If (1) has no finite constant, take constants \(C\to\infty\) and a counterexample of smallest N to \(N^b\le C(r+a)\) at each constant. Then \(N\to\infty\), \(r+a\le N^b\) eventually and
\[
                       M=O(N^b\ln(2+N))=o(N).
\]
Cut after the median designated leaf. For its left straddling list use §3. The resulting nonempty sublists are smaller and give
\[
      \tfrac12N_0(2M)^{b-1}\le\sum_j n_j^b
                             \le C(r+a)<N^b .
\]

Thus \(N_0\le 2N(2M/N)^{1-b}=o(N)\). The right straddling list also has \(o(N)\) leaves. Delete the straddling trees altogether. Each half now holds \(N/2-o(N)\) leaves and the two halves have independent budgets. By minimality,
\[
                (2^{1-b}-o(1)) N^b\le C(r+a)<N^b ,
\]
a contradiction. This proves (1).

## 5. Why one ordinary list is insufficient

Here is a control suggested by the shared-hub calculation. Fix an integer m. Let A have m decimal digits, each in \(\{0,1,3\}\), allowing leading zeroes. Then \(|A+A|=6^m\) and \(|A-A|=7^m\). Addition has no carries, and different signed digit strings here are distinct since their digit differences have size at most six.

For each distinct \(a-b\in A-A\) choose one representation. On a sufficiently long path mark positions \(x=C+3(a-b)\), with C fixed large, and attach a private arm of length \(3(a+b+1)\) from each position to the same exterior hub. Every cycle has length divisible by three, since it uses two arms and one intervening interval. From one end of the path to the other, a simple path can use only one turn. For two ordered positions \(x_i<x_j\) that turn increases its length by \(6(a_i+b_j+1)\). Hence the original path is geodesic and there are at most \(1+6^m\) ordinary prices for \(7^m\) leaves, even with no price cutoff. This is a bare tree test with many deficient sites. It shows why the distinction between differences and ordinary prices matters already at just one tree.
