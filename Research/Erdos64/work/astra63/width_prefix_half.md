# Half density down to every prefix above the width and logical scales

31 December 2026 UTC. Written application of [absolute half density](width_absolute_half.md), [the bounded rank test](width_rank_budget.md) and [simultaneous entropy](costly_row_reflection.md#1-whole-menus-in-a-common-frame). The prices used for the entropy test do **not** have to be in the tested prefix. This lets a single reflected row account for widely different upper powers.

## 1. Statement

Take a sequence of genuine ordinary bodies or nonbare serial slots of order strictly below N. Write A for the whole terminal menu, \(p=\max A\), w for the longest consecutive interval width in it, L for the largest opened logical circumference in its own derivation (increased to three), and \(B=L+w\). For any growing integer scale T satisfying
\[
                T\le p,\qquad B=o(T),\qquad
                      p\log(2p)=o(T^2),
\]
we have
\[
                     |A\cap[1,T]|\ge T/2-o(T).                \tag{1}
\]
No physical volume hypothesis, no price ceiling at T, and no given exterior are used. In the [lowest macroscopic opening](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure) of a width failure, every slot with maximum at least \(cM\) therefore meets (1) at \(\lfloor cM\rfloor\), for each fixed positive c. Indeed all true slot maxima there are \(O(M\log^C(2M))\) by [the circuit price bound](nearly_linear_prices.md), including a serial slot.

## 2. An observation on a single row

Suppose \(Y\subseteq[1,m]_{\mathbb Z}\), \(m\ge cT\) for some fixed c, satisfies
\[
              |Y|\ge m/2-o(T).
\]
Suppose R is a set of positive integer distances in \([1,2T]\) such that
\[
       \sum_{r\in R}\#\{x\in Y:\exists y\in Y,\ x+y+2r
                                      \text{ a dyadic}\}=o(T^2). \tag{2}
\]
Then the following density pattern is impossible. For every sufficiently small fixed \(a>0\), both \([aT,2aT]\) and \([32aT,64aT]\) each contain \(\Omega_a(T)\) members of R along the sequence. Here the positive constants and starting points for these bounds may depend on a.

For the proof set \(G(u)=|Y\cap[1,u]|-u/2\). After subselection there is a \(u\ge c'T\) such that every suffix of \([1,u]\) contains at least half its length minus \(o(T)\) elements of Y. If \(\max G=o(T)\), using also \(G(0)=0\), take \(u=m\). Otherwise take u at a maximum bounded below by a fixed positive multiple of T, so the suffix inequalities even hold without loss.

Fix a sufficiently small a for the two intervals above and with \(64aT<u/8\). Let D be the least power at least u, \(h=D-u\). When \(h\ge8aT\), take the first interval and set \(Q=D\). Otherwise take the second and set \(Q=2D\). For every distance r in the selected interval the reflection \(x\mapsto Q-2r-x\) takes
\[
                         [Q-2r-u,u]_{\mathbb Z}
\]
to itself. This is a suffix of length at least \(aT\). In the first case \(h\ge4r\) and \(D\le2u\); in the second \(r>2h\) and \(r<u/8\), giving the endpoints and lengths directly.

By (2), all but \(o(T)\) of its R distances have \(o(T)\) doubly occupied sites in this suffix, uniformly. By the suffix count there are also \(o(T)\) doubly empty sites. Thus at \(\Omega_a(T)\) distinct integer centers \(Q/2-r\) membership in Y reverses apart from \(o(T)\) distances throughout radius \(aT/3\). Restrict to a subinterval of length at most \(aT/10\) still containing \(\Omega_a(T)\) centers. For three distinct centers i,j,k the three numbers
\[
                        i+j-k,\quad j+k-i,\quad k+i-j
\]
have those pairwise midpoints. At least one pair has equal membership, at a distance which is the difference of the other two centers. This counts at most \(O(T)\cdot o(T)\cdot O(T)=o(T^3)\) triples, impossible. This proves the observation.

## 3. A prefix process on the actual choices

For a menu X at target \(t\in[0,\max X]\) write
\[
            f(X,t)=|X\cap[1,t]|-1,\qquad
            e(X,t)=t/2-f(X,t).
\]
We use the following finite process on the input at target T. Ordinary raw nodes receive integer targets; small terminal calls with no prices at or below the target are allowed and simply stop. We always stop at a raw of maximum at most w. At any other raw, stop too if its target is less than the raw minimum.

At a rigid opening take one maximizing logical terminal route. At a parallel opening consider each of its two alternatives at its own true maximum. If exactly one alternative has maximum at least t use that one. If both do, choose either one, with probability one half each, and call the position a fork. Use fresh fair choices separately at every occurrence. For an initial serial list take it as a single prescribed traversal. These prescriptions always give a list of raw children on one path, with u actual units, whose maximum is at least t. The list can be empty, as for a bare traversal.

If \(u+\sum d_i>t\) for the minima of this list, end the call. Otherwise choose deterministic targets \(d_i\le t_i\le p_i\) on its terms with
\[
                            u+\sum t_i=t.
\]
This is possible by filling integer capacities. The \(t_i\) need not be prices. Recurse on **all** the terms at those targets. They can be traversed simultaneously on this template with every set of actual choices. In particular,
\[
                           f(X,t)\ge\sum f(X_i,t_i)             \tag{3}
\]
at each continued call, by ordinary sumset addition, also for the empty list when its price is taken.

At a plain step, the chosen parallel alternative has one raw and the two real unit leads. If it is **not** a fork, the other alternative has maximum less than t. It adds a further price at or below t, disjoint from the chosen alternative's whole menu. Indeed take its direct unit or a true power, as in [the absolute half count](width_absolute_half.md#3-counting-the-plain-gains). Therefore (3) gains at least one at such a continued step, exactly paying its two units at rate one half.

## 4. Costs of a realized forest

For any realization keep just the raw nodes of maximum above w, and include the initial formal serial root when needed. The following estimates hold on **every** realization:

1. The number of leaves, branching vertices and maximal unary stretches is absolutely bounded, with an initial empty tree allowed.
2. The total cost in (3) away from plain steps, including all losses at leaves and small terms, is \(O(B)\).
3. If b counts **continued** forks at which the choice was a plain step, then
\[
                              e(A,T)\le b+O(B).               \tag{4}
\]

Here are the details of the accounting. Whole menus of the large leaves add to translation in A on one compatible template, hence they have bounded count by [the width list test](width_rank_budget.md#1-bounded-rank-along-a-descent). All small raw terms directly called in the process are likewise independent and have summed maxima \(O(w)\). This proves item 1 and pays their total losses, since \(f\ge-1\). If desired one can also include the children of a stopped large leaf in a separate count by expanding its chosen traversal once.

Any single chosen logical route costs \(O(B)\) at its minima. Its number of slots is \(O(B)\) by [width rank (5)](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). The nonbare slots at maxima up to w cost \(O(w)\) together at full price, and there are only constantly many slots of maximum above w. Each such individual slot has minimum \(O(L)\) by [linear minimum pricing](cardinality_prices.md), since it lies on a genuine logical circuit. The same applies at a parallel node. Thus any stopped large raw costs at most \(O(B)\) in e when it stops below the minimum of the raw or of the chosen alternative. A stopped initial serial list also costs \(O(B)\): there are only boundedly many large terms by the list test, each has its own minimum \(O(B)\) by the preceding argument, and the small terms and joins cost \(O(w+1)\).

At a continued nonplain step along a unary stretch, use the maximum of the entire movement to its unique large child. The cost u is at most that maximum, and the movement is counted even if the chosen alternative did not maximize the parent. By [width rank (1)](width_rank_budget.md#1-bounded-rank-along-a-descent), summed movement maxima up to w cost \(O(w)\) and only constantly many steps on the stretch have larger maxima. As in the proof of [absolute half density §2](width_absolute_half.md#2-expansion-at-the-actual-width), at the latter steps and at the bounded number of branchings and leaves the whole unit count costs \(O(B)\) in total. The logical lengths there are \(O(B)\), each nonbare slot contributes at most one unit plus its number of terms, and the number of immediate large children over these special steps is bounded by the tree count. At an initial serial root the units are bounded by its number of terms plus one. This also covers continued large leaves with only small children or a bare traversal. Thus the continued nonplain steps cost \(O(B)\) in total, proving item 2. At the other continued steps the preceding plain gain or the one unit of e charged to a fork gives (4) by summation.

## 5. Entropy allowing boundedly many actual branches

For the entropy coordinates at every continued call going to one selected child, take as reference the actual outside minimum on the selected template, including all other terms at minima. Denote the accumulated cost to any raw v by \(F_v\). Along each ray the translated **whole** menus \(F_v+A_v\) are nested and contained in \([1,p]\). At a fork where the realized step is plain this advance is two. At every other step the advance is nonnegative and for each edge to a child i
\[
                         F_i-F_v\le t_v-t_i .
\]
Use the analogous inequality at the initial list. Thus \(0\le F_v\le T\).

There is a realization in which for every v, every \(x\in F_v+A_v\), and along the ray to v, at most \(O(\log(2p))\) ancestor forks u satisfy
\[
             x+y-2F_u\text{ is dyadic for some }y\in F_v+A_v. \tag{5}
\]
Indeed at such a fork the chosen alternative retains x after translation by \(F_u\), while the other alternative cannot. Otherwise use x on that other branch and y on the chosen one, obtaining a genuine simple dyadic. The outside minimum references used between u and v are actual choices on the chosen branch, and are not part of the opposite branch. No condition on the location of x relative to the current target enters this test.

For rigor about simultaneous rays, use a deterministic script specifying, on encountering each actual branching into multiple large children on the chosen list, the rank of the large child to follow in the order of that list. At steps with just one large child continue on it. Stop if there is no such child or the requested rank does not exist. There are only a bounded number of possible scripts needed by item 1, including all ranks that could occur. On a fixed script and for any fixed integer x, a fork where only one alternative can retain x is recognizable from the preceding history at that node, before the fair choice. At successive such forks the probability of retaining x through l of them is at most \(2^{-l}\), by conditioning successively on reaching the next such test. Any loss of x is permanent on the script by nestedness. Union over the scripts and the p possible integers gives a realization with the asserted simultaneous bound. This argument permits either fork alternative to have multiple actual children, and the script at such a branching is applied only **after** the fair choice.

## 6. Forcing the forbidden dense row

Suppose (1) fails by a fixed positive fraction of T. In the realization of §5, (4) and \(B=o(T)\) give \(\Omega(T)\) plain forks. By item 1 some unary stretch has \(\Omega(T)\) such positions. The harmless last step into small terms may be omitted. The coordinates \(F_u\) at these forks are strictly increasing with successive gaps at least two, since a counted step itself advances two. They lie in \([0,T]\).

Take a weak subsequential limit of \(T^{-1}\sum_u\delta_{F_u/T}\) on this stretch. It has positive mass and a density bounded by one by integer spacing. Fix an interior Lebesgue point z of positive density with positive remaining mass to its right. Take nodes v at counted forks with \(F_v/T\to z\). For clarity, every fixed neighborhood of z has positive limiting mass, so the nearest available such coordinate converges to z. The remaining forks on the stretch give \(t_v\gtrsim T\), since each consumes two of the remaining target. Hence
\[
             m=p_v\ge t_v\gtrsim T,\qquad
                      |A_v|\ge m/2-O(B)=m/2-o(T)
\]
by [absolute half density](width_absolute_half.md). The local width and circumference at v are bounded by w and L, respectively, by physical inclusion up to a fixed translation and restriction of the derivation.

Use \(Y=A_v\) in §2, and
\[
              R=\{F_v-F_u:\ u\text{ an earlier counted fork
                                      on the stretch}\}.
\]
The condition on both small distance intervals in that section follows from differentiation at z, since \(F_v/T\to z\) and the limit measure has no atoms. Applying (5) to \(F_v+x\) for \(x\in Y\) gives
\[
       \sum_{r\in R}\#\{x\in Y:\exists y\in Y,\ x+y+2r
                                      \text{ a dyadic}\}
                    \le C p\log(2p)=o(T^2).
\]
This contradicts §2 and proves (1).

In particular this proof needs neither a price-density estimate already holding on a small prefix of a descendant nor a rate for the mesh of a terminal spectrum. It does not assert a similar bound at a scale comparable to \(L+w\).

## 7. Application to individual slot arms at repeated labels

Fix the [lowest macroscopic rigid opening in a width failure](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure), with the common M. The following sharpenings hold there.

* On **any** simple logical path P of the opening, among distinct starts with private arms to actual labels there are only \(o(M)\) having an arm slot of maximum at least \(cM\), for each fixed \(c>0\), provided the labels off P number \(o(M)\). There is no bound on the number of on-path labels other than path size. Here the starts and labels are disjoint, the arms are logical paths outside the edges of P meeting P only at their designated contacts, and are disjoint from one another except for their common labels. Allow arms of \(o(M)\) logical steps uniformly, including single edges, with true prices on all slots.
* Consequently the **unclipped** conclusion (2) of [the sparse label budget](sparse_label_budget.md#1-setting) for direct stations is automatic in this opening after deleting \(o(M)\) stations, since their remaining individual maxima may be required to be uniformly \(o(M)\). The same removal makes every actual price at a retained receiver available within its indicated budget in [receiver power scales](receiver_power_scales.md).
* These assertions do not count a single off-path arm to each of linearly many distinct off-path ends, or prescribe a short continuation of such an edge avoiding its initial site of potentially large degree.

Here is the proof. Every individual slot in this opening has minimum \(o(M)\), uniformly. In fact §4 gives an \(O(L'+w+1)\) bound on a raw minimum, where \(L'\) is the largest circumference below the current opening and w can be the original cap. A serial slot has only a bounded number of raw terms above w, by the same independent list test inside the original menu. The smaller terms, all their units and the bounded extra units cost \(O(w+1)\) altogether by that test. On any simple logical path the slot maxima up to w cost \(O(w)\) and the count above w is bounded, by [width rank (2)](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root) on nonbare slots. Thus a path of \(o(M)\) steps costs \(o(M)\) at minima. Any P has length \(O(M)\) at the minima by the same argument, adding the bare steps from [width rank (5)](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw).

Use just the large arms in question. The off-path labels receiving only one such arm cost \(o(M)\) starts. From each other off-path label take a pair of its large arms, yielding a P-ear. From each on-path label take one large arm. All these P-ears are disjoint including tips. There are only boundedly many of them: every arbitrary simple path uses at most C entire such ears by its clipped nonbare budget, for \(cM>w\). Disjoint closed P spans can all be installed on P at once. Thus the interval stabbing number is at most C, and at each stabbing position a monotone sublist of the two orders of tips zigzags into one simple path. Endpoints at the stabbing position cost at most one ear there. Erdős–Szekeres proves the claim. This argument uses no comparison of the ear's full maximum with its total number of bare steps.

It remains to treat one label. Use one side of it if it is on P. Put physical coordinates on P by taking slot minima. For \(T=\lfloor cM\rfloor\), vary one large slot of each arm among its prices up through T, fixing the rest of the arm at minima of total cost \(o(M)\). These are genuine menus \(W_i\) with
\[
                  \max W_i\le T+o(M),\qquad
                         |W_i|\ge T/2-o(M)
\]
by (1). In particular the maxima are also at least \(T/2-o(M)\). At two distinct sites their price sum plus the coordinate gap is a real simple cycle, by all the privacy assumptions and the one-sided restriction when needed. Use [the one-scale reflection bound](no_raw_prices.md#4-local-quantitative-three-reflections) in its [qualitative form](half_prefix_exclusion.md#2-preparations-and-a-single-scale). Only boundedly many dyadic maximum bins of order M and position intervals of comparable length are needed. The errors from half density are \(o(M)\) uniformly, so each such interval contains \(o(M)\) positions. This proves the assertions.

## 8. A related two-menu calculation

For menus U,V with \((U+V+d)\) missing an integer D, take two prefix cutoffs r,s satisfying \(\max(r,s)+d<D\le r+s+d\). Put
\[
              r'=D-1-d-s,\qquad s'=D-1-d-r .
\]
The two cutoffs have decreased by the same positive amount. Writing \(\Delta_X(t)=t/2-|X\cap[1,t]|\), one has
\[
                 \Delta_U(r')+\Delta_V(s')
                       \le\Delta_U(r)+\Delta_V(s).
\]
Indeed the two removed integer intervals are reflected bijectively by \(a\mapsto D-d-a\), so the number of removed prices in total is at most the common interval length. This estimate is simultaneous for the two cuts. It is not a bound on the loss at either one independently. It is not needed for the entropy argument above.

[Finite checks](check_width_prefix_half.py) and [receipt](check_width_prefix_half.txt) test suffix placements, suffix deficiencies, prefix sumset additions, retention on adaptive fair choices and the two-menu identity. These are arithmetic controls only, not verification of the limiting arguments or the cited graph results.
