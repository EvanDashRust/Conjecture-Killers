# Every long interval has at least half the terminal prices

31 December 2026 UTC. This upgrades [the prefix bound](width_prefix_half.md) by choosing a cut from the bottom of a tree of actual maximizing traversals. The cut depends on the **location** of the test interval. We pay the logical circumference plus the terminal width just once, even if the body's maximum is far above both scales.

## 1. Results

Use a true ordinary raw body or nonbare serial slot strictly below the one-defect minimum N. Let A be its actual price menu, \(p=\max A\) and w its greatest consecutive-integer interval width. Let L be the largest marker-free logical circumference in its own derivation, over all raw constituents for a serial slot. Take \(L\ge3,\ B=L+w\). There are no aperture, enclosure or physical volume requirements.

* Every terminal **suffix**, for integer \(0\le t\le p\), satisfies
\[
                        |A\cap[p-t,p]|\ge t/2-O(B).             \tag{1}
\]
* For every fixed positive integer r, each interval \(I\subseteq[0,p]\) of length at least \(C_r B\) contains r consecutive prices of A. The constant depends only on r and the previous absolute constants.
* Uniformly on all integer intervals \(I\subseteq[0,p]\) of length t with \(B=o(t)\),
\[
                         |A\cap I|\ge t/2-o(t).                 \tag{2}
\]
  This is local in t. The error need not be measured against p.
* For another such menu C of maximum q and parameter \(B'\), **every** interval \(I\subseteq[0,p+q]\) of length t with \(B+B'=o(t)\) and \(t=O(\min(p,q))\) has
\[
                         |I\setminus(A+C)|=o(t).               \tag{3}
\]
  The sum is numerical. It can be used for physical lengths only when both choices are independent on one traversal. In (3) the two prices need not be comparable to one another.

All intervals in counts contain integer points. Length is the difference of endpoints. In particular the result controls the region near the top of the **sum** as well as near its bottom.

## 2. A cut at any price

Choose one maximizing traversal recursively, as in [the width count](width_absolute_half.md#2-expansion-at-the-actual-width), keeping only the selected raw occurrences in the resulting tree. View a serial list as children of a formal node, with the top joins retained at that node. These choices witness p. Every antichain of raw occurrences supplies a sum of independent full menus, translatable into A by fixing all outside choices at the original maximizing positions. In particular **the maximum of this sum translates to p**. This includes the choices on a passage whose orientation is reversed by a higher substitution. No second use of an open interior is involved.

Call a selected raw occurrence large here if its maximum exceeds w. Only nodes on the tree of large occurrences will be processed. A node with a large descendant is large itself (apart from the possible formal top). At any antichain of these nodes there are just \(O(1)\) members, by [the width list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent). Any independent collection of selected raw terms of maxima at most w likewise has summed maxima \(O(w)\).

For any one large occurrence, its maximum minus the sum of the maxima of its immediate large children is in \([0,C B]\) for an absolute C. Indeed the difference is exactly the sum of the small selected maxima and the number of actual unit steps here. The former cost \(O(w)\). The number of logical steps is \(O(L+w)\) by [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). Each step with k raw terms costs at most \(k+1\) units in addition to the raw prices. The total raw count here is \(O(w+1)\) by the same independent test. The formal top satisfies the identical bound on its remaining cost by its join rule. If the tree has no large raw, this already gives \(p=O(B)\).

Start with the empty antichain. Process all large occurrences in an order with children before parents. At each processing remove the current large children and insert their parent. This preserves an antichain. Its sum of maxima increases by at most \(C B\). For the formal top the final raw antichain already reaches at least \(p-C B\). Thus for **any** integer \(z\in[0,p]\) there is a list of at most a fixed number h of pairwise independent actual raw occurrences, with menus \(U_i\) of maxima \(p_i\), such that
\[
          z-C B\le R=\sum p_i\le z,\qquad
                          p-R+\sum U_i\subseteq A .             \tag{4}
\]
An empty list has value and sum of maxima zero. One can take the last list not exceeding z. Every selected raw has logical scale at most L and width at most w by the same translations.

## 3. The three single-menu assertions

For (1) use \(z=t\). All prices in (4) after translation are between \(p-t\) and p. Each \(U_i\) has cardinality at least \(1+p_i/2-O(B)\) by [absolute half density](width_absolute_half.md). Ordinary integer sumset addition gives (1).

For an interval \([a,a+t]\) use \(z=p-a\). The translation in (4) is between a and \(a+C B\). The sum of minima of its terms is \(O(B)\), by [linear minimum pricing](cardinality_prices.md) and the [unqualified raw minimum bound](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). If t is a sufficiently large multiple of B then \(R\ge t-C B\) and one term exceeds the fixed r-run threshold. Use r consecutive prices of that term at cost \(O_r(B)\) by [the individual root check](half_addition.md#3-all-prefixes-above-an-ordinary-bodys-logical-scale-and-width). Minimize the other terms. This gives the second assertion of §1.

For (2) take \(B=o(t)\). On the terms of the same antichain choose integer targets
\[
                \min U_i\le t_i\le p_i,\qquad
                     \sum t_i = a+t-(p-R).
\]
The total is at most R and at least \(t-CB\), so this is possible by ordinary integer filling. No target has to be an actual price. Restrict each menu to the values at most its target. Along any contrary sequence pass to limits of \(t_i/t\), keeping the number of terms fixed. On each term with a positive limit, use [prefix half density with the redundant price hypothesis removed](half_addition.md#3-all-prefixes-above-an-ordinary-bodys-logical-scale-and-width). It supplies at least \(t_i/2-o(t)\) actual prices. The remaining targets sum to \(o(t)\), and each still has a price. All sums translate into the prescribed interval in (4). Thus their cardinality is at least \(t/2-o(t)\), proving (2).

## 4. Two menus through their whole range

Use [the missing-price argument](half_addition.md#2-almost-full-sums-and-a-third-arbitrary-menu) on arbitrary translated subintervals. For clarity consider first \(I=[z,z+t]\) with \(t\le\min(p,q)/2\). When \(z\le p+q-2t\) choose \(x\in[0,p-t]\), \(y\in[0,q-t]\) with \(x+y=z\). Use
\[
          A'=(A\cap[x,x+t])-x,\qquad C'=(C\cap[y,y+t])-y.
\]
By (2) their prefixes at every fixed positive fraction of t have at least half the length minus \(o(t)\) prices. Each fixed modulus is covered at cost \(o(t)\) in each translated menu by the second assertion of §1. Thus the cited argument gives all but \(o(t)\) integers in \([0,t]\) in \(A'+C'\). For \(z>p+q-2t\) reflect the two menus about their ranges, using \(p-A,q-C\). The reflected target interval starts below t and so meets the first inequality. The single-menu properties used here are invariant under this reflection because they hold on every interval. Restoring the coordinates proves (3).

For the remaining fixed ratios \(t=O(\min(p,q))\), divide I into a bounded number of subintervals, of lengths comparable to t and at most half the smaller maximum. Integer rounding is immaterial, and one can use shared endpoints. Apply the result on each of them. This also proves the version for arbitrary longer intervals when the smaller maximum itself dominates \(B+B'\), by uniformity on the pieces and summation.

## 5. A placement consequence

In a terminal template \(A+C+V\) where the two menus vary independently of each other and of a third term on the same physical traversal, the test of the other term applies throughout the new longer range. For example if every tested traversal closes to a cycle, then every dyadic Q must satisfy
\[
       |V\cap[Q-p-q,Q]|=o(p+q)
\]
when \(\min(p,q)\gg B+B'\) in the sense of a diverging ratio. At a local price scale t of (3), the bound is \(o(t)\) on every subinterval of that range of length t, even if \(p+q\) is much larger.

The [finite tests](check_uniform_windows.py) and [receipt](check_uniform_windows.txt) cover antichain cuts in actual finite choices, reflecting endpoint intervals and the target allocation. The asymptotic graph conclusions use the cited estimates and their earlier dependencies. Neither (2) nor (3) gives an interval proportional to its own starting point inside a **single** raw menu.
