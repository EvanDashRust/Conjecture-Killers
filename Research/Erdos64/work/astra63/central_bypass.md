# The central part of a nearly exact bypass

30 December 2026 UTC. This strengthens [individual clearance](individual_clearance.md) to allow a growing score deficit. The bypass can meet the arms. We restrict the auxiliary return core of [the four-origin argument](bypass_core.md) to a short middle interval of the bypass. The interval length in this argument is controlled by the **deficit**, irrespective of the total score removed.

## 1. A product bound

Use a maximum-score circuit C with positive edge scores at least one. Take an interval I from u to v through y strictly inside and a proper bypass Q of its two ends. Write \(g=w(I)-w(Q)\). Suppose four arms from distinct starts outside the strict interior of I to y are private proper ears with scores at least D. They are disjoint except at y. Their starts have pairwise cyclic score distance at most r with \(r<D\). Then either
\[
                       g\ge2D-r
          \quad\text{or}\quad
                       D\le g/2+(g+1)r.                       \tag{1}
\]

If two arms avoid the open Q, replace I by Q and insert the two arms through y on the short gap of their starts. This gap cannot contain y by maximality and so its interior misses I. This gives the first bound. Otherwise at least three arms hit the open Q. From y let \(z_i\) be the first open hit on each such arm, with initial score \(p_i\). Write A for the score from u to y on I and \(t_i\) for the score to \(z_i\) on Q measured from u. From y the approach and either tail of Q are proper, so
\[
                 p_i+t_i\le A,\qquad p_i+w(Q)-t_i\le w(I)-A .
\]
In particular \(2p_i\le g\) and
\[
                      A-g\le t_i\le A.
\]
The subpath J from the least to the greatest of these hits lies in the open Q and has at most \(g+1\) vertices.

Form the union of J with the arm portions from the starts up to \(z_i\), using just those edges. Visits of these portions to Q **outside J** give no extra edges in this union. In particular the starts are leaves, and every simple path between two of them is a proper C-ear of score at most r. Take the return core K on these leaves. The one-attachment property from [the full-bypass test](bypass_core.md#2-the-return-core-of-the-bypass-with-the-arms) applies unchanged. The part of J in K is a nonempty interval, and at most two of the disjoint start portions can end outside K, since there are at most two tails of J off K, each with a unique attachment. Hence some entire start portion to \(z_i\) lies in K.

Along that portion, split at **every** J vertex visited. Each piece has score at most r. Its edges lie in K, and each of its internal sites has degree two in the union, since the arms are disjoint there and no J site intervenes. Thus a defining path of K using one edge must use the whole piece. There are at most \(g+1\) pieces, counting by their different last sites in J. Together with the score \(p_i\le g/2\) this proves (1). No assumption was made that the arm visits Q in its own order.

## 2. Uniform threshold at a mixed maximizing rim

Use the setting of [individual clearance §1](individual_clearance.md#1-setting-and-conclusion). Fix \(2\le H\le M\), \(\eta=10^{-10}\). For each arm of score at least H allow a separate witness Q enclosing its receiver strictly on I, with its own start outside the strict interior and deficit at most \(H^\eta\). The number with such a witness is at most
\[
                    6 |Y|+O(MH^{-5\eta}).                     \tag{2}
\]
No assumption about the sizes or intersections of the witnesses is made. In particular there is no requirement that the arm itself avoid its witness.

Indeed on the whole tail with scores at least \(D\ge H/2\), at most six of the indicated starts at a fixed y can lie in any arc of score
\[
                      r=D^{1-2\eta}/128 .
\]
For seven take the interval witnessing the median start. The short arc excludes y and the complement of the strict witness interval is contiguous in the order opened at y. It cannot be confined to the short arc, since Q has at most the score of that complement by maximality, \(w(C)\ge2D\), and \(g\le (2D)^\eta\). Therefore the median and at least three starts on one side of it are outside the strict witness interval. This is incompatible with (1) at large D, since \((2D)^\eta/2+(1+(2D)^\eta)r<D\) eventually.

Discard the exceptional arms using a slot of price above M at cost \(O(1)\) in labels, as in [the companion bound](individual_clearance.md#2-close-companions-at-arbitrary-logical-length). They have scores at least M, so there are \(O(M^{2\eta})\) of them by partitioning C at r for \(D=M\). Here and below a very large individual rim step can be skipped as usual in the greedy bin count. Among the nonexceptional arms set aside the six highest per label once. In a dyadic class \(D\le w_i<2D\) of the rest, the active labels are spread at level D in the sense of [the upper-tail estimate](occupied_tail_spacing.md#1-upper-tails-before-dyadic-grouping). Otherwise all seven starts from a survivor and its predecessors would fit an arc of length \(200D^{.01}<r\) at large D. Thus there are \(O(MD^{-.01})\) of these labels.

Repeat the heavy and light tests there as in [individual clearance §2](individual_clearance.md#2-close-companions-at-arbitrary-logical-length), using joint score and price bins of diameter r. There are \(O(MD^{-1+2\eta})\) bins. There are at most six arms per (bin, actual label). The heavy lists still cost the number of labels plus a constant times the bin count because their omission comparisons lose still less score. The light graph uses [repeated passive projection](repeated_passive_changes.md) at \(B=4D\). It gives
\[
                O(MD^{-1+2\eta}D^{1-10^{-9}})
                     =O(MD^{-8\eta}).
\]
Summing and absorbing the exceptional count proves (2). Constants are ineffective in the present application.

The threshold in the hypothesis is the **same** \(H^\eta\) on the entire tail, including prices much larger than H. If the minimum score on a positive-density bank goes to infinity this still demands a uniformly growing loss on every individual attempt to bypass its receiver while keeping its start, except for a negligible part of the bank. The proof does not assert the bound with each individual arm score replacing H on the right of the deficit condition.
