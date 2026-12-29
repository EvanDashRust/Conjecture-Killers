# One actual target and a sharp approach to a gap endpoint

29 December 2026 UTC. This resolves the equality geometry in [the contact threshold](gap_contact.md) using the [four-jump reversal](four_jump_interval.md) and a three-jump comparison. The conclusion is an actual common rim site for one interval, with a sharp test of paths to that site. A path used to test a different, more expensive offer must have its own disjointness check.

## Statement

Assume the hypotheses of [gap isolation](gap_isolation.md#statement). We use a sequence of gaps \(g=b-a=\Omega(p)\), with
\[
                             b/g\longrightarrow 3 .
\]
Number the chosen path P of length b from its first end and divide all P positions by g. Shortcuts are proper ears that cost strictly less than their P span. After passing to a subsequence and possibly reflecting P, there are a fixed \(d>0\), an interval with scaled coordinates \(t_*+u\), \(0<u<d\), and single sites H of P, one in each member of the sequence, outside that interval, with these properties.

1. For every closed positive-length subinterval of \(0<u<d\), there is some **fixed** \(\tau>0\) such that every shortcut with a tip in this subinterval and price at most \(\tau g\) ends at H, eventually. The site H is the same for all the subintervals, although the threshold on price may vary. Shortcuts of price \(o(g)\) have tips dense on this scale by gap isolation.
2. Either directly, or using one fixed additional shortcut of price \(o(g)\), an actual passage of length q from a tip there to H gives a terminal path of saving
\[
                          (1+u)g+o(g)-q                         \tag{1}
\]
relative to b. This applies to any proper ear between the stated sites whose open interior is disjoint from that of the additional shortcut when one is used. The error is uniform on each such closed subinterval. In particular the saving cannot lie strictly between zero and g.

There is no statement that separate paths using H coexist in a single simple path. When applying (1) to arms in different components off P the possible additional shortcut excludes at most one component. This is not automatic for arbitrarily placed disjoint supports inside one component.

## Contacts and disjointness

Use the compact relation F of [the contact proof](gap_contact.md#the-limiting-contact-relation), with \(B=3,\ S=2\). Thus \((x,w)\in F\) denotes a chord with ends \(x,3-w\) and \(x+w\le2\). In this note take the limit to include **every** sequence of vanishing relative price. More precisely, diagonalize over the compact limits for price cutoffs \(g/j\), \(j=1,2,\ldots\), and take their nested intersection. These limits exist on one subsequence and are nonempty by gap isolation. A point in the intersection is realizable at every sufficiently late index with errors and normalized price tending to zero, by taking j to infinity sufficiently slowly. Conversely, every limit of shortcuts with relative price tending to zero belongs to F, even along a further subsequence. Every point of \([0,3]\) is a tip. In particular, for
\[
                        x<x'<3-w<3-w'
\]
the crossing inequality gives
\[
                            x'-x+w-w'\ge1.                      \tag{2}
\]
We may use any finite number of these approximations at once. When two of them have tips with normalized separation strictly between zero and one in the limit, their open interiors are disjoint eventually. Otherwise their first connection gives a proper ear between those tips of cost \(o(g)\), saving strictly between zero and g. This observation applies to **any** pair of their tips, using the respective portions up to an interior meeting.

### Three jumps

Suppose three such shortcuts, with disjoint open interiors, run between the pairs of groups A,B, A,C, B,C respectively. The groups are disjoint and in this order on P. Within A the AB tip precedes the AC tip, and within B the BC tip precedes the AB tip. The two C tips may be in either order. If they are distinct, we can save the total of the three within-group separations minus the three shortcut costs. Indeed write the tips
\[
                    a<a'<b'<b<\min(c,c')\le\max(c,c'),
            \qquad ab,\quad a'c,\quad b'c'\quad\text{the jumps}.
\]
For \(c<c'\) follow the old prefix to a, jump to b, go forward to c, jump to \(a'\), go forward to \(b'\), and jump to \(c'\) for the old suffix. For \(c'<c\) follow the prefix to a, jump to b, go forward to \(c'\), jump to \(b'\), go backward to \(a'\), and jump to c for the suffix. Thus if the normalized sum of separations stays strictly between zero and one, the two C tips must actually **coincide**, even if their two limiting positions agree to begin with. The disjointness of the open interiors is required for this conclusion.

### Four jumps

Call two groups paired if there are two disjoint shortcuts with distinct tips in each and reversed orders between the groups. Two pairs of groups interlaced in P order allow the four-jump test. More explicitly, at groups \(X,Y,A,B\) in that order write the jump tips as \(x_1<x_2\) and likewise at the others. Use \(x_1a_2,x_2a_1,y_1b_2,y_2b_1\). The path from the old prefix to the old suffix visits
\[
                      x_1,a_2,b_1,y_2,a_1,x_2,y_1,b_2 .
\]
Its saving is the total of the four within-group separations minus the four jump prices. The same test applies if only two of the four separations are bounded below on the normalized scale, as long as all four are positive and the normalized sum stays strictly between zero and one.

## 1. When the central chord is absent

Use first a compact relation F not containing \((1,1)\). This also treats an **isolated** occurrence of \((1,1)\), by erasing it before this part. Every point stays covered, by taking limits from neighboring points. We use the resulting exclusions of other contacts only at tips bounded away from the two erased positions 1 and 2.

Define \(\alpha,\beta,\xi,\omega\) as in [the two intervals calculation](gap_contact.md#the-two-unit-intervals), so
\[
 \alpha=\max_{(x,w)\in F,\ w\ge1}x,\qquad
 \beta=\max_{(x,w)\in F,\ x\ge1}w,\qquad
 \xi=\max_{(x,\beta)\in F}x,\qquad
 \omega=\max_{(\alpha,w)\in F}w .
\]
We have \(\alpha,\beta<1\), since \(x+w\le2\). Use the monotonicity proof there with one adjustment. In the previous strict case the points \(x_0,w_0\) near one had \(x_0+w_0>S\). Here compactness and exclusion of \((1,1)\) give the required substitute. For x near one all w partners are bounded strictly below one, uniformly, since at \(x=1\) we have \(w\le\beta<1\). The converse holds for w near one. Hence we can still choose \(x_0,w_0\) arbitrarily close to one with \(w_{x_0}<w_0,\ x_{w_0}<x_0\) for all choices of partners. The same monotonicity and crossing argument gives
\[
 \alpha+\beta\ge1,\qquad \xi,\omega\ge1,\qquad
                     \xi+\omega\le4-\alpha-\beta\le3 .
\]
In particular \(\alpha,\beta>0\). For \(x\in(\alpha,1)\) and \(w\in(\beta,1)\) all partners satisfy \(w_x\le\beta\) and \(x_w\le\alpha\). Indeed one may choose the large comparison points in the earlier proof strictly above any specified interior pair. Applying (2) to \((x,w_x),(x_w,w)\) and sending \(w\downarrow\beta\) yields
\[
                           w_x\le x+\beta-1.                    \tag{3}
\]
Set \(V=3-\omega\) and \(T=3-\beta\). Use the two fixed contacts
\[
                          \alpha\to V,\qquad \xi\to T .
\]
Here \(V\ge1+\alpha,\ T>2\).

### The strict case \(\xi<V\)

As in [the remaining interval proof](gap_contact.md#the-remaining-interval), the crossing of the fixed contacts gives \(\xi+\omega\ge1+\alpha+\beta\), and covering every intermediate tip forces the reverse inequality when \(B=3\). Hence
\[
             t_*=\xi+1-\beta=V-1+\alpha,\qquad \xi<t_*<V .
\]
For \(t\in(t_*,V)\) the only possible contacts at t have left tip t and right tip \(3-w_t\) with \(0\le w_t\le t-t_*\). This follows from crossing the second fixed contact, since a right tip \(t>t_*\) was excluded by crossing the first.

Choose a small fixed \(\epsilon>0\) with
\[
                   4\epsilon<\min(1-\alpha,1-\beta,V-1).
\]
If necessary decrease it so \(4\epsilon<t_*-\alpha\). Use a fixed contact at \(x=\alpha+\epsilon\), whose other tip is \(3-w_x\) and satisfies (3). Take \(t=t_*+u\), \(0<u<\epsilon/2\). The three jumps have AB tips \(\alpha,V\), AC tips \(x,3-w_x\), and BC tips \(t,3-w_t\). This is exactly the group order of the three-jump test. Both C tips exceed V since \(w_x,w_t<1\) and \(V\le2\).

Their open interiors are pairwise disjoint eventually. The separations for the three comparisons are \(\epsilon,\ V-t=1-\alpha-u\), and \(t-x=2-\omega+u-\epsilon\), each strictly between zero and one. The sum of all three group separations is
\[
              \epsilon+1-\alpha-u+|w_x-w_t|
                      \le\beta+2\epsilon<1,
\]
using (3) or the bound \(w_t\le u\). It is positive. Therefore the C target of every such vanishing-price offer at t is the **actual target of the fixed AC shortcut**. This common site tends to position 3, by taking fixed u arbitrarily close to zero and using \(w_t\le u\). These statements hold uniformly on any closed positive-length subinterval of the indicated u range. Failure of uniformity would give a convergent sequence of starting positions and a vanishing-price countersequence in that closed interval.

The second fixed contact \(\xi\to T\) now crosses every offer to the common site. The saving with a replacement price q is
\[
                     \big((t-\xi)+\beta\big)g+o(g)-q ,
\]
which gives (1).

### The touching case \(\xi=V\)

Now \(\alpha+\beta=1,\ \xi=1+\alpha,\ \omega=1+\beta\). Put \(t_*=\alpha\). At every \(x=\alpha+u\) for small \(u>0\), all offers have right tip \(3-w_x\) with \(w_x\le u\) by (3).

Take a small fixed \(\epsilon>0\) with \(5\epsilon<\min(\alpha,\beta)\). At \(t=V-\epsilon\) there must be an offer with left tip t and right tip \(3-w_t\), where \(w_t\le\beta\). Indeed a right tip at t would have \(w=\omega+\epsilon\) and \(x<\alpha\) by the definition of \(\omega\). It would cross \((\alpha,\omega)\) with total displacement at most \(\alpha+\epsilon<1\). The left-tip offer exists by coverage, with the asserted bound by the definition of \(\beta\).

Use the three jumps as above with AB fixed at \(\alpha,V\), AC at \(x,3-w_x\) and BC fixed at \(t,3-w_t\), with \(0<u<\epsilon\). The three disjointness tests use \(u,\epsilon,1-u-\epsilon\). The total displacement is at most \(u+\epsilon+\max(u,\beta)<1\), and positive. Thus the AC target is exactly the fixed BC target, tending to 3 as before. As a comparison for (1), use the limiting contact \((0,\beta)\), available by (3) with coordinates interchanged and \(\alpha+\beta=1\). Crossing it saves \((x+\beta)g+o(g)-q\), as required.

## 2. A nonisolated central chord

Assume \((1,1)\in F\) is nonisolated. A tip \(t\in(1,2)\) can only connect to the left interval at a coordinate \(x\le\min(t-1,2-t)\), or to the right interval at \(3-w\) with \(w\le\min(t-1,2-t)\). The span gives one inequality and crossing the central chord gives the other. We refer to these as the left and right options at t.

### A direction must disappear

It cannot happen that both options occur arbitrarily close to 1 from above and both occur arbitrarily close to 2 from below. Indeed every contact with \(0<x,w<1\) must then have \(x=w\). Cross it with right options at \(t\downarrow1\) to see \(w\ge x\), and reflect for the reverse inequality.

Also for \(0<x<1\) no partner \(w\ge1\) is possible in this case. When \(w=1\), crossing a left option at \(t\uparrow2\) gives displacement tending to \(x<1\). If \(w>1\), crossing the central chord gives \(w-x\ge1\). Its right endpoint \(y=3-w\) satisfies \(1+x\le y\le2-x\). Now cross it with a left option at a fixed \(t\in(1,1+x)\) sufficiently close to 1, with left tip \(x'<x\). The displacement is
\[
                        x-x'+y-t\le2-x'-t<1 .
\]
Reflection rules out the same contacts on the opposite side.

Consequently for a fixed \(0<x<1/8\) we must have \((x,x)\). Otherwise coverage would force both \((x,0),(0,x)\), violating (2). Use this as the AC jump, with a left option near 1 as AB and a right option near 1 as BC at two distinct positions, both strictly closer to 1 than \(x/4\). The A and C groups have the first and last extremal tips respectively at the AB and BC contacts, with AC interior to those two extremal tips. For this double-end order the three-jump test works with **either** middle order. In addition to the first ordering in the earlier test, when \(a<a'<b<b'<c<c'\) use \(a,b,a',c,b',c'\) in that order. The pairwise disjointness checks use the three positive small within-group separations. Their sum is less than one, a contradiction.

Thus after reflection, if needed, on some fixed interval immediately to the right of 1 there is only one option. We will also use the corresponding observation at 2 from below.

### No two inward directions

We will need a second restriction. It is impossible that **only** left options occur near 1 and **only** right options occur near 2. In that case no contact with \(0<x<1<w\) exists by the same central and near-1 comparisons just used. Reflection rules out \(0<w<1<x\). Hence each position \(t\in(1,2)\) can only meet 0 or 3. There is a \(t_0\in(1,2)\) with both options approached at distinct positions arbitrarily close together. Indeed the two closed sets relative to the open interval cover it, and one may take the first point where the second option occurs after an interval of the first.

For \(0<x,w<1\), crossing these options at \(t_0\) gives
\[
                        t_0-2\le x-w\le t_0-1.                  \tag{4}
\]
The same inequalities hold when \(x=1\) or \(w=1\) and the other coordinate lies in \((0,1)\), by the same strict crossing orders. Moreover \(x+w\ge1\) for the interior contacts. If not, use the three-jump test at A near 0, B near \(t_0\), C near 3, with the interior contact as AC and the two different options as AB,BC. Choose the two positions sufficiently close but different, so the sum of separations is less than one. The jumps are private by the three positive separations, yielding a contradiction.

For x sufficiently small and positive every possible partner satisfies \(w\le1\) since \(w>1\) was excluded. If w is positive, \(w\ge1-x\) (including \(w=1\)), contrary to the lower bound in (4). Thus \((x,0)\in F\) for all such x, and by reflection so is \((0,x)\). This violates (2) again.

### A side ending at the central contact

Suppose \((x_0,1)\in F\) for some \(0<x_0<1\). The analogous case with coordinates interchanged follows by reflection. Near 2 only right options are possible, since a left one would contradict (2) with the given contact as \(t\uparrow2\). By the preceding restriction, there must be right options arbitrarily close to 1 from above.

Fix AB at \(x_0,2\), and fix AC as a right option at \(1+\epsilon\) for a sufficiently small \(\epsilon>0\), say \(6\epsilon<x_0\). Use any right offer at \(2-u\) as BC with \(0<u<\epsilon\) and u sufficiently small. The two C tips are within \(\epsilon\) of 3. The jumps are disjoint on their open interiors eventually, using \(1+\epsilon-x_0,\ u,\ 1-\epsilon-u\). The three group separations sum to at most \(1+\epsilon-x_0+u+\epsilon<1\), and have positive sum. Thus the actual target is the same as that of the fixed AC shortcut, tending to 3. Reflect P to use \(t_*=1\). The original span of the tested arm gives (1) directly.

### Two pairs with both tips varying

There remains the case with neither kind of side ending at the central contact. Since the central contact is nonisolated, there are nearby contacts with \(x,w<1\) tending to \((1,1)\). Indeed if one coordinate is above one, crossing the central contact forces the two coordinates to differ by at least one, and the equality cases with one coordinate exactly one were treated above. Choose two fixed contacts approaching the center with **both** coordinates strictly increasing from the first contact to the second, and both coordinates over \(9/10\). Their tips near 1 and near 2 occur in reversed orders.

By the first direction test, after reflection there is an interval immediately to the right of 1 where only one of the two options occurs. Use \(t_*=1\), and take \(d<1/10\) small enough to stay in it. For any two fixed distinct positions in it, or any sequences approaching those two positions, take vanishing-price offers there. Their targets are near the same end, within \(1/10\) on the normalized scale. These two offers and the fixed pair just chosen have disjoint open interiors, using positive separations less than one among their four tips near 1.

If their actual targets were distinct, those targets would have to run in reverse order relative to the two starting sites. Otherwise the usual crossing rerouting would have saving strictly between zero and g. This use of the crossing rule is valid even if the normalized target difference tends to zero, because the separation of the starting sites has positive limit. But reversed orders make precisely two interlaced pairs of groups for the four-jump test, whether the target group is near 0 or near 3. Their normalized within-group separations have positive sum less than one. This contradiction forces a single actual target.

Use two such fixed reference positions. Any other convergent sequence with normalized start in \(0<u<d\) is separated from at least one of them in the limit. This yields the asserted common site H. Its position tends to 0 for left options, to 3 for right options, by taking u arbitrarily small. The direct span for the left options yields (1). For the right options cross with one fixed representative of the central chord \(1\to2\). The saving is again (1).

## Uniform use of the conclusion

In all cases, if a closed positive-length subinterval admitted no fixed price threshold \(\tau\), we could choose a further sequence of discrepant offers with relative price tending to zero. Passing to a limit of the starting coordinates gives the contradiction already established for that case. This proves the first assertion with the **same** H. The additional comparison in (1) has both P tips outside every tested closed subinterval, at positive normalized distance. There are \(o(p)\) actual vertices in that comparison ear, which may be set aside when independently arranging other accesses.

For instance, for a through menu to H satisfying the support restriction, its prices q avoid the open interval between the actual base saving minus g and the actual base saving. Formula (1) places these thresholds at \(ug+o(g)\) and \((1+u)g+o(g)\). Any further bound on the largest q across this forbidden range needs a physical menu comparison for the arm itself. This note concerns the placement and the common target only.

[Checks](check_gap_shoulder.py) and [receipt](check_gap_shoulder.txt) verify the finite order surgeries and bounds on a rational grid. This is a written argument with separate finite controls.
