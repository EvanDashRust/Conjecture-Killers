# A deficit proportional to the expansion rate

31 December 2026 UTC. A supplement to [the robust divisor argument](residue_backbone.md) and [its joining proof](residue_joining.md), under their same one-defect order comparison. In case 1 there the loss bound \(n^{.98}\) may be relaxed to
\[
                        |E|\le 10^{-5}\alpha n
\]
when \(n^{-1/1000}\le\alpha\le1\). Here E contains all sites of degree below three in G itself. It follows that every sufficiently large expander at that rate and order has more than this many low sites if dyadic-free. The coefficient is deliberately conservative. We give the changes, including why a small-side volume estimate at this larger damage is unnecessary.

Write \(T=n^{1/1000}\), \(s=\lceil4/\alpha\rceil\), \(L=\log_2 n\), and use J,K as in the extraction, so \(|K|\le n^{.97}\) and J has expansion at least \(\alpha/2\).

## 1. Opening room

No set in J of size at most \(\alpha n/10\) can leave only components of size at most s. Otherwise add components until their order reaches \(\lceil n/4\rceil\). Enough sites remain, and the final size is still below half of J. Their outside neighbors must all have been deleted, whereas expansion requires at least \(\alpha n/8\) such neighbors. In particular the original robust set R has size greater than \(\alpha n/10\). This replaces (1) of the extraction. At most \(2|E|\) endpoints are incident with dirty links. Omitting those links and \(O(n^{.9})\) others still leaves the matching of size \(n^{.98}\) in Section 2. Indeed after deleting the endpoints of a putative smaller maximal matching, \(\Omega(\alpha n)\) robust sites would lie in small components, whereas the total order of all those components is \(O(n^{.98}/\alpha)=o(\alpha n)\).

In the divisor bound in Section 3, the total marks after including both poles of the hit sets are at most
\[
         3|E|+O(T|K|+(s+1)n^{.55})\le 3\cdot10^{-5}\alpha n+o(\alpha n).
\]
The depth-first stack bound \(T^4\) is again negligible relative to the required \(\alpha n/8\) external neighbors when a quarter is finished (or \((1-o(1))\alpha n/8\) if using a quarter of J). Thus the proof of \(d<400\) and the nine-transition calculation are unchanged.

## 2. Retaining old entrances

In Section 5 the maximal one-neighbor sets V of \(J'\) called bad there can have significant volume. Use only their **number**. There are at most
\[
                   |E|+O(|K'|\log^2(2s))
\]
of them by disjointness for the sets meeting E and the unchanged two successive merger tests for the others. Retain the same definition of a good old robust site as in that section. We claim that the number of good sites exceeds \(\alpha n/20\).

Otherwise delete in J all of the following.

* \(K'-K\).
* Every exterior joint in \(J'\) of a bad V.
* All old poles of two-neighbor sides in J meeting E or the new omissions internally.
* The good robust sites themselves.

This costs at most \(\alpha n/20+3|E|+o(\alpha n)\), less than \(\alpha n/10\). Every remaining robust site must belong to a bad V. Every surviving component touching any such V is inside it since all the joints have gone. Components without robust sites are contained in old maximal sides. Thus all components have size at most s, contrary to Section 1.

With this many good sites the matching argument of extraction Section 5 is unchanged. Indeed a smaller cover together with \(K'-K\) has order \(O(n^{.98})\) and hence puts only \(o(\alpha n)\) vertices outside the giant apart from the deletions themselves. The old entrance tests only use the goodness of individual sites. No volume bound on all bad V is needed after the matching has been obtained. The later pruning, loss and joining calculations use the order guards, degrees after the initial cut, current expansion rates and sizes of the retained lists, independently of the old E count. This proves the claimed extension as a written consequence of the cited inputs.
