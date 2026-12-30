# Close origins at any fixed power and almost full double deficits

30 December 2026 UTC. Use the [projection with many choices of active contact](active_turn_gains.md). This yields a companion theorem at distances as short as a fixed power of the logarithm of an arm's score, and an individual witness test up to any fixed fraction below **twice** that score.

## 1. Close companions

Use [individual clearance §1](individual_clearance.md#1-setting-and-conclusion) throughout. In particular C is a maximum-score rim with steps \(b+\min(M,p_e)\), total score \(O(M)\), and total physical cost \(O(M)\) off boundedly many exceptional steps at their true maxima. Arms at distinct starts outside \(Y\subset V(C)\) end at actual sites of Y. Every arm offers a change of one or two at the same two tips. Write \(w_i\) for the largest logical score among its offered routes. All arms are private apart from the repeated receiving sites. No change is needed along the route realizing \(w_i\).

For fixed \(c>0\), \(0<\beta\le1/2\) and integer \(k\ge1\), count those arms in any subfamily having \(w_i\ge H\), \(2\le H\le M\), with fewer than k **other** arms in the subfamily at the same receiver, of score at least \(w_i\), whose starts have cyclic score distance at most \(R(w_i)\) from this one. Then the count is bounded as follows, with constants independent of k.

* For \(R(w)=c w^\beta\), the bound is
  \[
          k|Y|+ O_{\beta,c}\!\left(k M H^{-\gamma}\right),
          \qquad \gamma=\min(10^{-10},\beta/80).
                                                                    \tag{1}
  \]
* For \(R(w)=c\log^{401}(2+w)\), the bound is
  \[
                         k|Y|+O_c(kM/\log^4(2+H)).               \tag{2}
  \]

Thus on a positive-density bank of uniformly diverging scores at \(o(M)\) receivers, for any fixed k almost every arm has k companions at **its own actual receiver** in this small neighborhood. These estimates concern cyclic score distance and count arms irrespective of their logical step count.

## 2. Spacing and heavy bin pairs

Restrict to the counted arms. At a fixed label, on any arc of score diameter at most \(R(D)\) there are at most k counted starts of score at least D, by taking the one of least score among any proposed \(k+1\).

An arm using any slot with maximum above M in any of its offered routes has score at least M. The labels for these arms number \(O(1)\) by the expensive-slot test of [individual clearance §2](individual_clearance.md#2-close-companions-at-arbitrary-logical-length). Thus there are \(O(k(1+M/R(M)))\) such counted arms by partitioning C. Apart from these, each change price is at most the arm score. The designated logical route of maximum score has a high **physical** choice u by taking the true maximum in each of its whole slots, with
\[
                            w_i/(b+1)\le u\le w_i.
\]
This option stays on the private support.

Set aside the k largest counted scores per remaining label once, ties arbitrary. Consider one dyadic class \(D\le w_i<2D\) of the survivors. The labels used in the class form a set \(Y_D\) of size
\[
                O\!\left(MD^{-.01}+M/R(D)\right).                \tag{3}
\]
Indeed at a used label some one of the k set-aside starts lies farther than \(R(D)\) from the selected start, or that arm already had its k companions. Invoke [upper-tail spacing](occupied_tail_spacing.md#1-upper-tails-before-dyadic-grouping) at threshold \(\min(D,(R(D)/200)^{100})\), with the cutoff M as in the cited individual-clearance argument. Bounded D in either assertion is covered by distinctness of starts.

Partition C into \(t=O(1+M/D)=O(M/D)\) disjoint bins of score and physical diameter at most \(D/128\), realizing their slots at true maxima. Cut first at the boundedly many exceptions and skip steps causing overflow, as usual. An arm has its contacts in different bins by score maximality. Independently color the bins in two colors, retaining a choice with at least a quarter of the arms going from the first color to the second. Call their bins active and passive respectively.

For a fixed active and passive pair group the arms by actual receiver. Groups are ordered along the active bin, in reverse order of their receivers around C. Otherwise two distinct receivers and the corresponding starts allow the two-gap reversal, increasing score. Call pairs with at least five groups heavy.

Use the trimmed lists of [individual clearance §2](individual_clearance.md#2-close-companions-at-arbitrary-logical-length), trimming the first and last two groups of each heavy pair. There are \(O(t)\) heavy pairs, the retained receiver hulls are disjoint at each passive bin, and the retained **start hulls** are disjoint at each active bin. For the latter assertion, take partners V,W in that order after an active bin X. A retained V start preceding a retained W start in X would allow two strictly earlier starts with distinct V labels and two strictly later with distinct W labels by untrimming. The order in each pair is reversed, giving the eight-site pattern \(16,25,38,47\) around C. The four omitted gaps are all short and the score increases on one circuit. This is also [the two-hull argument](local_switch_arms.md#3-the-price-of-discarding-a-rank). Repeated occurrences of one retained receiver do not affect it, since the argument works at any chosen start of that group.

A group of score span l on the active side costs \(O(k(1+l/R(D)))\) starts by partitioning its hull. Summing over retained groups costs \(O(k(|Y_D|+M/R(D)))\) by the two disjointness statements. The at most four trimmed groups per heavy pair cost \(O(kt(1+D/R(D)))\). This settles the heavy pairs by (3).

## 3. Light bin pairs

Keep a largest group at each remaining pair, losing at most a factor four. Within that group greedily take starts from left to right in the bin, skipping the subsequent starts within score \(R(D)\) of a chosen one. At least a fraction \(1/k\) survives. In the realized bin the surviving contacts of this group are separated by more than \(R(D)/(b+1)\) in physical coordinate, since \(b+p_e\le(b+1)p_e\) on its internal steps.

There is now a simple bipartite graph with one edge per occupied bin pair and an occurrence per surviving start, all assumptions of [the active gain projection](active_turn_gains.md#1-statement) holding with fixed C there. Use \(s=\min(\sqrt D,R(D)/(b+1))\) for the power case, or \(s=(\log D)^{400}\) for the logarithmic case at large D. Restoring the preceding losses, that result gives
\[
                         O(kM(s^{-1/80}+D^{-10^{-10}}))
\]
arms from the light pairs. Together with (3) and the exceptional arm count, summation over \(D\ge H/2\) proves (1) and (2).

There is also a direct packing interpretation without any order by arm price at a receiver. For instance, take any subfamily in which at each y and each threshold D there are at most k starts of score at least D in any arc of score \(R(D)\). Each arm then has fewer than \(2k\) other starts of at least its score within its own radius, so (1) or (2) applies with \(2k\). This uses the two directions from the arm separately.

## 4. Deficit up to a fixed fraction below twice the arm score

In the same setting give each counted arm an individual witness as in [individual price clearance §1](individual_price_clearance.md#1-a-short-group-at-different-prices). It can be a different proper ear for every start. It replaces a C arc strictly containing the actual receiver and retaining the start outside its strict interior. Write \(g_i\) for the score deficit of that replacement. For \(0<\theta\le1\), consider all arms of score at least H with
\[
                           g_i\le (2-\theta)w_i .                 \tag{4}
\]
Then their number is at most
\[
            O\!\left(\log(2/\theta)
                   \left(|Y|+M H^{-10^{-10}}\right)\right)       \tag{5}
\]
uniformly for \(H^{-1/10}\le\theta\le1\). For any fixed positive \(\theta\) the lower cutoff on H is harmless. This also permits \(\theta\to0\) if the label count and threshold allow that logarithmic loss. There is no requirement that an arm avoid its witness, or that witnesses at different arms avoid one another.

We prove a local bound for a cluster on an arc J of score at most \(\delta=D^{.45}/64\) at any threshold \(D\ge H\). Assume \(w_i\ge D\) throughout the cluster at a single y. Put \(F_*=(2\delta+4)^2\). Then for D sufficiently large, \(\theta D\ge D^{.9}\), \(2F_*<\theta D/4\), and \(\delta<2F_*\). The arc J misses y by the one-ear comparison.

Assume the cluster has more than six starts. Set apart the six highest scores and write W for the sixth highest. The remaining scores are at most W. Make one group with \(w_i\le W/2\). For the rest put \(d_i=W-w_i\) and group by dyadic floor of
\[
                          d_i+\theta W/4.
\]
There are \(O(\log(2/\theta))\) groups.

Suppose that one group has at least five starts, and take i with two others of that group on each side along J. Write I and Q for its witness arc and bypass, g for its deficit. Every other arm j in this group and each of the top six arms satisfy
\[
                             w_j>g-W+2F_* .                      \tag{6}
\]
Indeed in the low group \(g\le W\) and \(w_j\ge D\). In a dyadic group,
\[
                 g-W+2F_*\le W-2d_i-\theta W/2+2F_*
                                < W-2d_i-\theta W/4 .
\]
Now \(d_j<2d_i+\theta W/4\) in that group. The top six scores satisfy (6) directly.

At least three of the top six starts lie in the strict interior of I. Otherwise the [four-origin test](bypass_core.md#1-four-origins) on four of them outside gives \(g\ge 2W-2F_*>(2-\theta)W\). The complementary arc costs at least \((w(C)-g)/2\ge\theta W/2>\delta\). As in the [individual boundary argument](individual_price_clearance.md#3-a-splice-across-the-boundary), exactly one boundary u of I lies on J, and there are at least two starts of the selected group in the complement away from u.

The C span in I from u to y has score \(A\ge W\), since it contains one of those starts and its span to y. At most one arm satisfying (6) and starting away from u can hit the open Q. For if there were two, [the return core with u as a leaf](individual_price_clearance.md#a-boundary-of-i-in-j) would put, for one of them, both the Q prefix from u to the first hit from y and the arm prefix from its own start to that hit inside the core. Both cost at most \(F_*\). The arm tail from that hit to y costs at most \(g-A+F_*\) by the comparison on the other end of Q. This bounds the whole arm score by \(g-W+2F_*\), contrary to (6).

Choose an inside arm among the top six and an outside arm of the group away from u, both missing the open Q. The same splice across u as in the cited boundary argument gains at least
\[
                            W+w_{\rm out}-g-\delta>0
\]
by (6). Thus the group had at most four members. We obtain \(O(\log(2/\theta))\) starts in J, including the six set apart. The packing interpretation of §3 at \(\beta=.45\) proves (5).

For example, if \(|Y|=o(M)\) and \(H\to\infty\), fix any sequence \(\theta\to0\) with \(\theta\ge H^{-1/10}\) and \(|Y|\log(2/\theta)=o(M)\). For a linear bank of arms with minimum score H, all but \(o(M)\) of them have the following property. **Every individual bypass** enclosing their receiver while retaining their start costs a deficit greater than \((2-\theta)w_i\). The result does not assert existence of these bypasses. In particular hypothetical graph data in which such replacements always cost at least twice the arm's own score are not excluded by this test.

The [finite controls](check_active_turn_gains.py) and [receipt](check_active_turn_gains.txt) include comparisons from the dyadic groups in (6). These arithmetic tests do not verify the graph proof.
