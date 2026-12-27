# Promoting owners of mixed single groups

**Written local estimate with finite certificates, 27 December 2026.** Use the unrestricted order and size minimum. In a single mixed group use the variables of [NearTree](NearTree.md) and the same projection options, with $k=u+L$, $A=a+X$ and $\nu=M-K-u+X$. Put $\theta=0$ when $f=M-2$ and $\theta=4$ otherwise. The local expression of [Blend](../parity/Blend.md) obeys
$$
 z=-2a+3d+14C+8+8k+3\theta,\qquad \boxed{2z\le19T}. \tag{1}
$$
No hypothesis on the cycle rank is needed. This refinement permits the same changes of terminals as in [SupplierShift, Section 5](../projection/SupplierShift.md#5-restoring-other-owners). Every mixed single with $f=M-2$ can be moved to its class $G_0$. When its owner becomes an extra terminal use the marked packing of weight $M=f+2$, exactly offsetting the additional charge. This promotion does not require any other owner. It works simultaneously across such groups.

## 1. Extra tests at costs two and three

By [SeparatePacking](SeparatePacking.md), $T\ge2$. The independent marked seven-path count $p$ of EqualityTree and the forest inequality of [ForestChains, Section 2](../projection/ForestChains.md#2-an-unmarked-site-bound-from-zero-vertex-deletions) give
$$
 0\le\nu\le C,\quad X\le3\nu+2+k,\quad
 p\le g+2\le d+C+2-\nu. \tag{2}
$$
Indeed $f+g=M+C+d-2-\nu$ and $f\ge M-2$. In particular $g=d+C-\nu$ implies $\theta=0$. Recall
$$
 A=8C+4+d+6k-T,\qquad 32C+34k\le 7T+36+17d, \tag{3}
$$
the latter from [NearTree, Section 2](NearTree.md#mixed-singles).

At $T=2,3$ the same exact score calculation as in NearTree Section 1 rules out $d=0$ and forces the deficit of the first tree score to be exactly $3T$. In both cases $3T<24$ forces $W_0=f+g+\ell$, with $W_0$ the weight of the first packing, including the bonus when $d=1$, and $\ell=2-d$ for these two possible values of $d$.

### Cost two

Equation (3) gives $C+k\le2$, $A\le20$. The [deficit-six induction](../review/check_depth_six.txt) of [IntervalCuts](../review/IntervalCuts.md) has the following consequences.
$$
\begin{array}{c|c|c|c|c}
 d&A&C&k&p\text{ at least}\\\hline
 1&3 &0&0&1\\
 1&11&1&0&3\\
 1&19&2&0&5\\
 2&4 &0&0&1\\
 2&12&1&0&3\\
 2&18&1&1&5\\
 2&20&2&0&5
\end{array}
$$

We add the following test at $d=2,A\le12$.
$$
 \boxed{g\ne1.} \tag{4}
$$
Suppose $g=1$. Then $p\le3$. Let $m_F$ be the maximum number of disjoint triples in the tree with free-colored ends. We have $W_0-m_F\ge1$ since $f=W_0-1$. In any independent packing of $j$ direct paths and $l$ legs as in SeparatePacking equation (2), we now require
$$
 j+\min(2,(l-1)_+)\le1 .
$$

The [checker](check_separate.cpp) with `-DEASTERN_PROMOTION` performs the induction of SeparatePacking with the following changes.

* Use first-table deficit six, and stop at twelve blanks.
* The threshold for $W_0-m_F$ is one. After a difference of two anywhere this test can be forgotten, since crossing a single cut can cost at most one unit.
* Admit at most one direct path. Two legs with that direct path or three legs even without it violate the displayed bound.
* Track also $p$ and its exposed marked depths as in EqualityTree Section 2. Reject a value above three, since the marked seven-path packing inside a subtree persists in the full tree.

These fields use independent packings. The set of owner-only marks together with the two designated dual leaves is checked at distances two and six in addition to the tests of the first table. The program ignores owner contacts on any further dual leaves. The [output](check_promotion.txt) gives 2,253 first states, 14,050 first transitions, 55,669 refined rows and 135,648 refined transition checks. No root survives. The same table closure and covering-row induction as in SeparatePacking proves (4).

### Cost three

We only need $C=2$. Then (3) gives $k=0$, $A=17+d$. Here
$$
 \boxed{p\ge4.} \tag{5}
$$
Use [the same checker as EqualityTree](check_equality.cpp) with `-DEASTERN_THIRD`. Track first-table deficit nine and limit the blank count to $17+d$. Since $k=0$, every zero receives exactly one assigned end, and no piece has residue one. At each zero transition discard closed pieces of residue one and require exactly one assignment, including the predicted one from above when applicable. At the final dual leaf discard a last piece of residue one. No branch count restriction is added to these tests.

The additional fields and dominance relation are those of EqualityTree, including owner distances through thirteen. Discard any subtree with $p>4+d$, which is impossible by (2) since $p$ cannot decrease when passing to the whole tree. In terms of the recorded upper bound on $A-8p$, this discards a row only when that bound is less than $A-8(4+d)$. The [output](check_third.txt) gives

|$d$|First states|First transitions|Refined rows|Checks|Upper bound on $A-8p$ at $A=17+d$|
|---|---:|---:|---:|---:|---:|
|1|5,153|68,590|87,361|659,342|$-14$|
|2|4,728|52,088|250,568|4,140,959|$-13$|

Again the final table is checked for closure. The two bounds give (5).

## 2. The promotion estimate

At $T=2,C=0$, necessarily $k=\nu=0$ and $A=2+d$ by the table. We claim $g\ge1$. Use [the extended path or cycle](EqualityTree.md#3-six-blanks) with its canonical $M=K-X$ triples and two reserved arm sites $s_i,b_i$ at each position. Suppose $g=0$.

* At $d=2$ there are four positions. Each $b_i$ has another $b_j$ at distance six. It cannot be dual, since its partner would then have no owner contact, giving a direct route. The first sites $s_i$ cannot be dual either. Thus the dual leaves belong to two distinct retained triples by square avoidance. These supply two disjoint legs, impossible.
* At $d=1$ there are three positions. A cycle is impossible, since the three second sites are pairwise at distance six via the longer arcs, so all three pairs would require opposite types. On a path $b_1,b_3$ cannot be dual as before. If the dual leaf occurs on a retained triple, that triple is a leg and retains free ends. Since $f=M-1$, some other retained triple lacks a free end and is another leg, impossible. Thus the dual leaf is $b_2$. Any third site on an arm or additional piece at either extreme is marked and at distance six from this leaf. An owner contact there would form an octagon, and a free contact gives a direct route. Hence there are no such sites. The central arm ends at the dual leaf. There can be no retained triple at all, contrary to $f=M-1\ge0$.

Thus $g\ge1$. At $d=2$ use (4), obtaining $g\ge2$. Equation (2) gives $g=d$ in both cases, so $\theta=0$.

For all cases rewrite the local expression as
$$
 z=2T+d-2C-4k+2X+3\theta . \tag{6}
$$
At $T=2$:

* The just-proved $C=0$ cases have $z\le10$.
* At $C=1,k=0$, $p\ge3$ gives $g\ge1$, improved to two at $d=2$ by (4). If $\nu=1$, then $g=d$ and $\theta=0$, with $X\le5$. Otherwise $X\le2$. This last possibility cannot occur at $d=2$ since $A=12$ and [SeparatePacking, Section 1](SeparatePacking.md#twelve-positions) gives two direct routes disjoint from $M$, implying $f+g\ge M+2$ whereas $f+g=M+1$. These estimates give $z\le19$.
* At $C=1,k=1$ or $C=2$ we have $g\ge3$. Hence $\nu\le d+C-3$. At equality $\theta=0$. Strict inequality is possible only at $d=C=2,\nu=0$, when $X\le2$. Again $z\le19$.

At $T=3$, (3) gives $C+k\le2$. Equations (2) and (6) yield $z\le2T+18+4C-2k$, sufficient for $z\le28$ unless $C=2$. In that last case $k=0$. If $\nu\le1$ then $X\le5$, giving $z\le26$. If $\nu=2$ use (5) to obtain $2\le g\le d$, so $d=g=2,\ \theta=0$, giving $z\le20$.

At $T\ge4$ use $z\le2T+18+4C-2k$ and $32C+34k\le7T+70$. At $T=4$ integrality gives $C\le3$ and $z\le38$. For $T\ge5$ the linear bounds imply (1) directly. This completes the proof.

## 3. Replay

~~~sh
bash ../review/check_depth_six.sh | diff -u ../review/check_depth_six.txt -
g++ -O3 -std=c++20 -Wall -Wextra -pedantic -DEASTERN_PROMOTION check_separate.cpp -o /tmp/check_promotion
/tmp/check_promotion | diff -u check_promotion.txt -
g++ -O3 -std=c++20 -Wall -Wextra -pedantic -DEASTERN_THIRD check_equality.cpp -o /tmp/check_third
/tmp/check_third | diff -u check_third.txt -
cd ../Lean
lean ../incidence/MixedPromotion.lean
~~~

The [Lean arithmetic](MixedPromotion.lean) uses the indicated graph and finite-certificate inequalities as hypotheses. The C++ files independently check the classification of tree states.
