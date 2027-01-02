# Keeping the actual terminals across an arbitrary physical cut

2 January 2027 UTC. The [two-sphere theorem](two_sphere_interval.md) can be used even if the price of a competing path outside a region destroys the original geodesic in the whole host. Small intervals on the actual chosen path are enough. We keep both terminal edges fixed and handle any number of boundary sites. There is no hypothesis on the upper price of a passage in this statement.

## 1. Tiling sections whose small balls stay inside

Take a host X under the [two-sphere hypotheses](two_sphere_interval.md#1-the-theorem). For fixed \(\epsilon\) put
\[
                L=\left\lceil B_\epsilon(z+T(n)+H)\right\rceil.
\]
Use a shortest path P of length d in a genuine induced subgraph J of X. Select any edge-disjoint intervals of its coordinates of lengths \(l_i\ge L\), permitting a common end. Assume the two ends of each interval are at distance **at least** \(l_i\) from \(V(X)-V(J)\) in X. Write \(a=\sum_i l_i\) and k for the number of intervals.

Every chosen section is itself a geodesic in X. Any shorter path would remain in J, contradicting shortestness in J. Thus the two-sphere theorem at the indicated endpoints applies. Each path obtained inside both open balls has its entire open part in J. For a replacement between positions x and y a site v in its open part satisfies
\[
       d_J(P_x,v)<y-x,\qquad d_J(P_y,v)<y-x .
\]
Indeed the two short distance witnesses in X also stay in J by the same ball restriction. This excludes any P site outside the open section, including its ends. If two ordered replacements had a common internal site, the distance in J from the first left endpoint to the second right endpoint would be strictly less than the sum of the replaced lengths, again impossible.

Keep every intervening piece of P, and add the k genuine integer intervals. The resulting endpoint prices include
\[
              \boxed{\big[d+\epsilon a+k,\
                           d+(\lambda-1-\epsilon)a-k\big]_{\mathbb Z}.} \tag{1}
\]
Indeed each sum of the individual integer intervals is an integer interval, with at most one unit lost per end of each term from rounding. This proof uses no unrestricted simplicity of a projection to J.

## 2. A prescribed boundary cut with arbitrary multiplicities

In X take any connected open region W with its actual incidences to outside sites. Partition the **edges** leaving W into two nonempty classes. A crossing uses two different boundary edges of opposite class and has its nonempty open part wholly in W. Its two exterior sites are allowed to agree, in which case the crossing is an actual simple cycle. Let d be the least length and take **any** attaining pair of boundary edges. In the equal-end case use only the two chosen incidences to the common end on this physical closure.

With any fixed \(\xi>0\) small enough, for
\[
                        d\ge C_\xi (z+T(n)+H)                   \tag{2}
\]
there is a consecutive interval
\[
             \boxed{[(1+\xi)d,(\lambda-\xi)d]_{\mathbb Z}}      \tag{3}
\]
of actual prices keeping both indicated boundary edges.

Indeed parameterize a shortest crossing from 0 to d. Its ordinary part is a geodesic in \(J=X[W]\). For each internal position t the distance in X to the outside is at least \(\min(t,d-t)\). A shorter path to a first outside site would use some colored incidence. Combine it with the original route to the opposite color and erase loops **in W**. Even with coincident ends this gives a genuine shorter crossing, a contradiction. The two exterior edges are different by their colors, so a repeated exterior endpoint and a one-site interior cannot coincide in a simple graph.

Use (1) at \(\epsilon=\xi/10\). For \(h=\lfloor\xi d/100\rfloor\) take consecutive h-step windows starting at coordinate h with right endpoints at most \(d-h\), stopping before the first that would exceed this limit. For sufficiently large coefficient in (2) these give \(h\ge L,\ a\ge d-3h,\ k\le 200/\xi\). Restoring both exterior edges leaves the increments unchanged, proving (3). In particular \(\lambda>2\) allows taking \(\xi<(\lambda-2)/4\), when an exterior path between the chosen labels of length at most \((\lambda-2-3\xi)d\) disjoint from W would close at a dyadic. At equal exterior ends no additional cost is needed. The interval is used only after fixing the actual attaining edges.

This differs from the [signed crossing criterion](radial_cut_linear.md). Here the lower endpoint is pinned near the true minimum and there is no price cap on the competing routes. A lower bound on d at the indicated **ambient** scale is needed.

## 3. Any number of holes on a long cycle

Let C be a genuine simple cycle of length m in X. Suppose a collection of edge-disjoint arc intervals of length at least L can each be put in a separate induced test as in §1, with each shortest arc measured in its own J. For simultaneous choices, require each replacement to avoid the outside of its own arc on C, and all open replacement sets to be mutually disjoint. One sufficient condition is pairwise disjoint open intersections of the two endpoint balls for the arcs, each missing the portion of C off its open arc. One can also start with the full crossings of §2 as arcs when their W are pairwise disjoint, each W misses the rest of C and the specified crossing is shortest. For that version tile only the protected central portions, keeping their entrance and exit edges fixed, as in §2. In the ambient X the latter case is limited by the [active cut bound](radial_rank_cover.md#2-cut-packing-inside-the-genuine-regions). When the chosen two boundary edges already close off W, their separation test is nonzero on the cycle space, so \(d\ll z+n^{1/q}\ln^{1-1/q}(2n)\). A more useful application then takes X locally and the closing edges in a larger host. There is no requirement that arcs from different unrelated cycles be traversable together.

With common interval endpoints as in (3) at tolerance \(\xi\), summed baseline a, k arcs and \(\lambda>2\), we must have
\[
                   \boxed{(\lambda-1-3\xi)a < m+3k} .          \tag{4}
\]
All changes operate on one cycle, and their full price interval has lower endpoint at most \(m+\xi a+k\), upper endpoint at least \(m+(\lambda-1-\xi)a-k\). If (4) fails, the upper endpoint is at least twice the lower one, so the interval contains a forbidden power of two. If m is sufficiently large compared with k, a fixed positive uncovered fraction is compulsory. No equal-length requirement on the intervals was used.
