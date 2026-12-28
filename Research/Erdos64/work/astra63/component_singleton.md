# A singleton rail inside a component after removing the center

This supplements [the single-label argument](singleton_rail.md) for a component U of \(W-v\). The possible additional incidences of v require a separate check. We use the local hypotheses of [the internal bottleneck argument](internal_bottleneck.md). Shortestness is not used.

Assume W as a whole meets at least two labels of each rail, and the module supplies no signed success. If U has at most one label on some rail, then v has **at most two neighbors** in U.

If U has at most one label on both rails, every label that occurs has a different label of the same rail accessible through v outside U. Use the [rooted block test](rooted_track_test.md#rooted-block-test), with root v and body U. Its exit condition after a deletion follows by connectivity of the completion after that deletion, since U retains all incidences. Thus \(U+v\) is a tree, proving the claim in this case.

Otherwise say U has at least two labels on P and at most one label q on Q. Use B consisting of U and v with their internal edges. Count all P incidences of U, and q incidences of U if present, but no rail incidences of v. Suppose v has at least three neighbors in U for contradiction. Then every site is full for the purposes of the single-label argument, even at v.

Take a nonbridge block X through v in B. It exists since U is connected and v has at least two neighbors there. Project the P labels to X by their sites and by the unique attachments of components of \(B-X\). Each such component has a P label by deleting its attachment and q if present. It has no v in its interior.

Suppose all P labels project to one site y. Then \(y\ne v\), since \(B-v\) is connected and all counted P labels lie in U. All incidences of X away from v and y now stay inside X except possible edges to q. Deleting v and y in the completion shows q must exist and must have a neighbor in \(X-\{v,y\}\). Fix a route from v outside U to a different label \(q'\) on Q, which exists by the assumption on W. It meets the rails only at \(q'\).

If q has just one neighbor z in \(X-v\), apply [the fixed pair with two extra bivalents](fixed_two_spare_step.md) in X to v,z and append the edge \(zq\). Every site except v,z,y has degree at least three in X. Otherwise add q with its incidences to \(X-v\), and use v,q in the enlarged graph. It is 2-connected since q has at least two neighbors on the 2-connected block, and is simple and square-free. At most y is bivalent apart from the terminals. In either case append the fixed route from v to \(q'\), obtaining two permitted Q replacements giving a step or a unit change on a traversed nonbare slot. This is impossible.

Thus there are at least two projected sites of P labels. For every c in B, every component of \(B-c\) has a P label. For a component missing v this follows by deleting c and q in the completion. For the component containing v, if \(c\in X-v\) use connectivity of \(X-c\) and a projection at a site other than c. If \(c\notin X\) it is in a branch off a single site, so a projection at a different site still works.

We may now apply [the single-label proof](singleton_rail.md#change-the-root) with B as the body. Only the counted internal edges and contacts to P and q are used. All degrees in this restricted instance are at least three, the condition after every deletion was just checked, and a P excursion is available regardless of the other uncounted incidences of v. It forces B to be a tree, contradicting X. Consequently at most two neighbors of v lie in any such U.

In particular the possible exceptional components in [the reserved-path argument](rooted_track_test.md#two-applications) are controlled even when the singleton contact of the component is one of many contacts of W. No transfer of minimality to B is used.
