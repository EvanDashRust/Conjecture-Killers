# A second prescribed singleton and a finite obstruction to greedy iteration

Use [the all-length transfer](normal_transfer.md). These are statements about whether an odd number of complete normal partitions satisfy the prescriptions. An even answer does not imply that no compatible partition exists.

Let G be dyadic-free with nonisolated degrees one and three, and fix an edge \(e=st\) with both ends cubic. In \(W=G-e\) take a further cubic site x with three cubic neighbors. Thus x is not adjacent to the two roots s,t of W. Write \(h(a)\) for the indicator of
\[
                \mathcal H=\{2,3,4,7,8,15,16,\ldots\}.
\]
Write \(N(W)\) for the normal partition parity, with roots forced to be internal. This is also the parity of partitions of G containing e as a singleton.

## The exact compatibility equation

The parity of partitions having e as a singleton **and** a singleton at x is
\[
\begin{split}
 N(W) &+\sum_{P:x\leadsto\{s,t\}}h(|P|-1)\\
      &+\sum_{Q:s\leadsto t,\ x\in Q}
               \big(h(a_Q)h(b_Q-1)+h(a_Q-1)h(b_Q)\big),          \tag{1}
\end{split}
\]
over the binary field, where \((a_Q,b_Q)\) are the two segment lengths at x. Use all simple paths in W, and count the two possible targets separately in the first sum. Such a path is allowed to pass through the other target.

Indeed the desired parity is \(\sum_{u\sim x} N(W-xu)\). Each summand counts vertex-disjoint paths of lengths in \(\mathcal H\) pairing any subset of \(s,t,x,u\). There are no dyadic cycles. Group by usage of x,u as ends.

* If neither is used as an end, the chosen family on W has one or three available edges at x to delete, according as x is internal to a path or unused. This gives \(N(W)\).
* If just x is used as an end, exactly two deletions are available. There can be only one path. These terms cancel.
* If just u is used as an end, again there is one path. When x is absent one can prepend xu. This accounts for the first sum. If x is internal, closing the initial portion by xu gives a simple cycle with a tail starting at x. Exchange the first edge chosen at x with the other cycle edge there, keeping the tail. This is a second term of the same length in the same case, and the exchange is reversible.
* If x and u are paired with each other, close that path by xu. Either of the two cycle edges at x could have been deleted. This cancellation preserves a possible second path with ends s,t.
* If x and u connect separately to s and t, reinsert xu to obtain Q. The two choices of the edge of Q cut at x give exactly the last two terms.

These cases include an internal visit to an unused root. There is no implicit disjointness assumption on independently selected paths in the first sum.

In particular if \(N(W)=1\), failure of **every** incident choice at x to preserve oddness requires a path in W from x to one of the roots with length
\[
                   3,\ 4,\ 5,\ 8,\ 9,\ 16,\ 17,\ldots .
\]
The second line of (1) shows why the number of such paths by itself is not a sufficient criterion.

## Arbitrarily remote failure, even with near-power cycles

For each power \(D\ge4\), form a cycle of length \(2D+2\) on \(0,\ldots,2D+1\) in that order. Take
\[
                      s=0,\qquad t=2D+1,\qquad x=D
\]
and \(e=st\). Both x,t arcs of the cycle have length \(D+1\). Give x,t a further connection of length \(3D\) with **two** choices. Use a lead of length D, two internally disjoint paths of length \(D+1\) between the next two junctions, and a final lead of length \(D-1\). Use new interior sites. At every remaining bivalent in this graph attach a pendant edge, or a full binary tree of arbitrarily large depth by one edge. The resulting finite simple graph has degrees one and three. In particular arbitrarily large neighborhoods of e and x can be made entirely cubic.

All cycle lengths are \(2D+2,4D+1\). Indeed besides the two-branch local cycle and the first rim, both of length \(2D+2\), each cycle uses one x,t arc and one complete long alternative. No length is dyadic and the girth grows without bound. The separation of x from the closer end of e is D. The edge e and all three incidences f at x are nonbridges and are on actual cycles of length \(4D+1\). Each has **odd singleton count individually**. The first rim and local cycle are not one above a power and the long cycles at any tested edge occur in pairs, by changing the chosen branch. Formula (3) of [the transfer](normal_transfer.md#consequence-for-a-prescribed-singleton-in-a-cubic-graph) applies at these edges. The proof needs only that both ends be cubic and all nonisolates initially odd.

Nevertheless
\[
                    N(G-e-f)=0\qquad\text{for every } f\ni x.   \tag{2}
\]
To check it use the four-root transfer. The two length-\(D+1\) alternatives in the connection have no root between their common ends. Any root path using one must traverse it entirely. Switching it to the other preserves its length and avoids all other selected paths, since a second root path cannot use either junction. Thus these contributions cancel. The pendant trees have no roots. After discarding the long alternatives only the original rim path \(s\leadsto t\) and the terminal stubs of the connection matter.

* When f is the edge toward s on the rim, the roots on that side have separation \(D-1\in\mathcal H\), apart from the other side. Toggling their path cancels.
* When f is the edge toward t, the s-side roots have separation \(D\in\mathcal H\), with the same effect.
* When f is the first edge of the extra connection, its other end has no surviving route to another root avoiding the two alternatives. On the rim the three separations are \(D,D+1,2D+1\). Just the first belongs to \(\mathcal H\). The empty choice and one path cancel.

This controls the proposed greedy inference only. Leaves remain outside the core. There is no claim of a cubic counterexample or even impossibility of simultaneous singletons in the example. What fails is the continued odd count that would certify a new choice.

## Checks

The [checker](check_singleton_pair.py) and its [receipt](check_singleton_pair.txt) verify (1), including the terms from disjoint root paths, and (2) by enumerating the small cycle space and all feasible root path systems at several scales. Run with Python 3 and assertions enabled.
