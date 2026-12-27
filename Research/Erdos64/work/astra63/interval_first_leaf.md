# A bounded first leaf from independent intervals of access costs

**Finite theorem.** Let T be a finite rooted full binary tree with unit edges. At a leaf x make available all integers in \([a_x,b_x]\) where \(1\le a_x\le b_x\). For constants \(K\ge1\) and \(\eta>0\), assume
\[
        a_x>K\quad\Longrightarrow\quad b_x\ge(2+\eta)a_x .
\]
For any two different leaves x,y, require
\[
           d_T(x,y)+[a_x,b_x]+[a_y,b_y]
                   \quad\text{to contain no power of two}.           \tag{1}
\]
The least possible sum is four, so only powers starting at four matter. A cheap leaf may offer just one price. If the tree is not a single leaf, then
\[
             A:=\max_x a_x \le \max\{2K,2K/\eta\}.            \tag{2}
\]
In fact if \(A>2K\) then \(\eta A\le 2K\). The distance of the root to a leaf is at most \(\max\{2K,2K/\eta\}\), with no exception needed for a one-site tree.

This needs neither a separation inequality for the expensive leaves nor a distinguished power at any leaf. In the interval version of the question, use the singleton fixed cost at every site whose fixed cost is at most C and the alternative interval at every other site. Taking \(K=\max(1,C)\), \(\eta=1/C\) gives a bound depending only on C. The fixed cost need not belong to its alternative interval. All intervals below are integer intervals.

## A two-scale induction

For each vertex v let
\[
 f(v)=\min_{x\text{ below }v}\{d(v,x)+a_x\},\qquad
 M(v)=\max_{x\text{ below }v}\{d(v,x)+b_x\}.
\]
A leaf is below itself. Let Q be a power of two greater than K. On any subtree on which **all** \(a_x<2Q\), the following hold.

1. If \(f(v)\ge Q\), some leaf x below v has \(a_x\ge Q\) and \(d(v,x)+a_x<2Q\).
2. Every internal v has \(f(v)\le Q\).

Prove both statements by induction up from the leaves. The first is immediate at a leaf. At an internal v with \(f(v)\ge Q\), both children have f at least \(Q-1\). They cannot both have f exactly \(Q-1\), since their two minimizing leaves each offer access Q from v, contradicting (1) at \(2Q\).

If both children have f at least Q, apply the induction in both. From v the selected leaves each offer a price at most \(2Q\), while each interval reaches at least \(2Q\) because its own lower endpoint is at least Q. The two prices \(2Q\) give \(4Q\), again impossible.

There is therefore one child at \(Q-1\), giving \(f(v)=Q\), and one at least Q. In the latter child the guaranteed leaf x has \(d(v,x)+a_x\le2Q\). Equality is impossible. Indeed \(b_x-a_x\ge a_x\ge Q\), so x would also offer \(3Q\) from v. The opposite child supplies Q, giving \(4Q\). This proves both statements. Every pairing in this argument is between distinct children of the specified vertex, so the two downward distances sum to the true distance.

Write \(A_v=\max_{x\text{ below }v}a_x\). The induction yields the useful local inequalities
\[
         f(v)\le \max(2K,A_v),\qquad
         f(v)>2K \quad\Longrightarrow\quad M(v)\ge(2+\eta)f(v).
                                                                  \tag{3}
\]
For \(A_v\le2K\) use the smallest power Q strictly greater than K, which is at most \(2K\). For \(A_v>2K\) use the largest power at most \(A_v\). In this case \(Q>K\), \(A_v<2Q\) and \(Q\le A_v\). At a leaf the bound on f holds directly. For the second inequality take a leaf with \(a_x=A_v\), using \(A_v\ge f(v)>2K\).

## The maximum leaf excludes a whole band on its sibling side

Assume \(A>2K\), and let x be a leaf with \(a_x=A\). Write \(B=b_x\) and s for its sibling, which may itself be a leaf. Put \(m=f(s)\). The minimum of \(r_y=d_T(x,y)+a_y\) over leaves y below s is \(r=m+2\). Let D be the least power at least \(A+r\). By (1) at a minimizing y,
\[
                  B+r<D<2(A+r).                                  \tag{4}
\]
In particular \(A+r\) is not a power and the second inequality is strict.

For every y below s the value \(r_y\) is either below \(U=D-B\) or above \(V=D-A\), since all intermediate values would close D with some price of x. We have at least one low leaf by (4). We claim there is no high leaf.

Otherwise take a deepest vertex z below s with both kinds of descendants. One child v has only high descendants and the other has only low ones. The distance from x to either child is \(h=d_T(x,z)+1\). In particular \(h<U\) from a low descendant and positive costs. All high descendants of v give \(h+f(v)>V\). Consequently
\[
                    f(v)>V-U=B-A\ge(1+\eta)A>A .
\]
This contradicts (3), since \(A_v\le A\) and \(A>2K\).

Thus every y below s is low. For each such y the starting sum \(A+d_T(x,y)+a_y\) is strictly below D. The whole sum interval must stay below D by (1). Maximizing its upper endpoint gives, with (4),
\[
           B+2+M(s)<D<2(A+m+2),\qquad
                       M(s)\le 2m-(B-2A)\le 2m-\eta A.                         \tag{5}
\]
The second inequality uses integrality to gain two from the two strict inequalities. If \(m>2K\), (3) contradicts (5). Otherwise \(M(s)\ge m\) gives \(\eta A\le m\le 2K\). This proves the claimed estimate. The distance conclusion follows at the root from (3), since the minimizing leaf has positive cost.

The [finite replay](check_interval_first_leaf.py) and [receipt](check_interval_first_leaf.txt) test the inequalities on four small parameter ranges by merging compatible root price sets, including a test of the relaxation below. Repeated states and merges at different heights are counted. Run under Python 3 with assertions enabled. This is a bounded check separate from the induction.

## Relaxation at exact doubling

Even \(b_x\ge2a_x\) for \(a_x>K\) suffices if one keeps the isolation and a comparison to the fixed prices. Assume also
\[
             a_x\le J c_x,\qquad c_x\le C(1+d_T(x,y))
                    \qquad(x\ne y)
\]
for fixed positive constants J,C. Then \(A\le\max\{2K,JC(2K+2)\}\) on a nonsingleton tree. This variant also needs no restriction that the fixed prices are powers.

To check this, the two-scale argument works with \(\eta=0\). In the mixed split argument we still have \(f(v)>B-A\ge A\), a contradiction. Thus (5) gives \(M(s)\le2m\). If \(m>2K\), then \(A_s\ge m\). If s is internal, a leaf with price \(A_s\) gives \(M(s)\ge1+2A_s>2m\). Hence s is a leaf or \(m\le2K\). In either case there is a leaf y in its subtree with \(d_T(x,y)\le2K+1\), using a minimizer for m in the second case. The two comparisons give \(A\le JC(2K+2)\).

## Exact slot interface

At a split in [the first-bivalent argument](adaptive_slots.md), take the tree of unit prefix steps up to the first bivalents. Two different leaves have private tails from their least common ancestor. If their available costs are independently realizable arms to the same apex, disjoint from those tails and from the other arm except at the apex, (1) is exactly the physical cycle exclusion. Thus some route meets a first bivalent within the displayed distance bound. Under independent fair choices its prescribed prefix occurs with probability at least \(2^{-\lceil \max(2K,2K/\eta)\rceil}\). Reversal is valid when the same hypotheses apply at the other pole.

The interval hypothesis is essential to this proof at the two-scale pairing and in (4)–(5). No conclusion here supplies such an interval from a single fixed power alone.
