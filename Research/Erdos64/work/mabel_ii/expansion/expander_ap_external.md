# A long return through a pole on the same carrier, outside its own interval

2 January 2027 UTC. This removes the on-carrier exception of [the service bound](radial_ap_service.md#3-actual-labels-and-the-on-carrier-exception). A transverse path through the owner cannot be expensive too often. That also controls an ordinary prefix which visits the opposite pole. A large price then has to come from the final piece, where the **same label** can be tested for a marked route.

## 1. Quadratic control of a free prefix

Take an ordinary through network C at different sites x,b, consisting of its simple through paths. Put M for its largest through price. Paths here are genuine unweighted paths. The single edge is allowed. Every simple path in C has length through
\[
                                   4M^2 .                       \tag{1}
\]
Indeed the completion by the terminal edge is 2-connected in the nonsingleton case, since each edge on a through path lies in the cycle supplied by the completion, apart from a direct edge which is available as the common edge. Its circumference is at most \(2M\). A cycle using the terminal edge opens directly, and a cycle avoiding it admits disjoint approaches from the two terminals to different first hits. The approaches cannot use the terminal edge and the longer intervening arc can be used. Now on a given path take a shortest path connecting its ends in the completion. This costs at most the circumference by 2-connectivity. Cut the given path at successive visits to the shortest one. Every resulting portion is either a common edge or closes with the corresponding shortest-path portion to a simple cycle, regardless of the visit order. There are at most \(2M\) portions and each has at most \(2M\) edges. This proves (1), with no through requirement on the path being bounded.

## 2. Cost at a different unbroken interval

Use the hypotheses, notation, assignment and omissions of [the service proof](radial_ap_service.md). In particular there are q original carriers of length \(\ell=D^{1-o(1)}\), maximal in number in T, and \(qD^{o(1)}\) unbroken intervals I on the surviving bare portions of total order \(m=qD^{1+o(1)}\). Take the retained ordinary jobs at x with opposite pole b on its original carrier but outside the I of x. After the [multiplicity test](radial_ap_exchange.md#4-the-same-carrying-path-can-contain-a-destination), b receives at most four such jobs. Every job is a genuine owner of [the price calculation](radial_ap_owner.md). Write \(M_x\) for its ordinary through maximum.

We have
\[
                           \sum_x M_x\le q D^{1+o(1)} .         \tag{2}
\]
Choose a maximizing passage per job. It uses bare T links, with all open sites off the entire original family. Different owners have disjoint open interiors and no other pole internally. Allowing the same owner at two opposite starts and any repeated b, we can split into a constant number of lists with fully disjoint passages, including their tips. Indeed each tip is one start and the destination of at most four jobs. Both tips lie on the original carriers and neither is paid to B. In particular b belongs to a different I. Treat any further cut positions not already in I as singleton pieces, if necessary, provided their number is \(qD^{o(1)}\). Apply [the cross-rail return sum](expander_ap_returns.md#1-path-budgets) to these I as separate rails and with q the original maximum. This proves (2).

Thus at every fixed \(\tau>0\) only \(o(m)\) such jobs have \(M_x>D^\tau\). The conclusion also applies to jobs whose second pole lies on a different original carrier, with the same multiplicity and privacy. Nothing here bounds the sum by a **constant** times m. We have not used the crossing estimate as the weight budget in the rise lemma.

## 3. Return to the true label on the source line

Keep the final lines J of §3 of the service proof and let \(|B|\le q D^{1-\epsilon}\) with \(\epsilon>0\) fixed. Consider a bare offered arm at x, through an external b as in §2 and ending at a site \(y\in B\) on its own J. Use \(\tau=\min(\epsilon,1)/10\) and omit the exceptional jobs of (2). Up to its final decoration this arm is a simple path in the ordinary through core, even if it has already passed b. A one-joint hanging part cannot occur along that prefix. Therefore its price through the final base is at most \(4D^{2\tau}\) by (1).

By [the actual last names](radial_ap_owner.md#5-actual-last-names-and-the-pole-prices) the final arm is a direct edge, an individual slot, or a connected open three-contact component W at the base v and two labels y,z. The slot costs one when used by a bare arm. For W apply [the marked-route argument](ap_half_exits.md#5-some-of-the-labels-can-be-on-q) at the same label y. Either every such v,y transit costs at most a fixed K when bare, or there is a marked v,y route at price at minima through \(D^{1-\eta}\) for a fixed \(\eta>0\). Indeed every W edge other than the slots to z can occur on a v,y route by 2-connectivity upon deleting z. If all are bare the embedded loss test with the three contact losses bounds the order, and otherwise the fixed-rank test with z absent pays for one marked link.

In the second case keep the original prefix and follow the new marked route. The prefix cannot meet the open hanging piece, which has only its own joint away from the labels. In particular this remains one proper path from x to the same y at price \(o(J_0)\), with a fixed power saving, where \(J_0\) denotes the logical edge allowance called J in [the terminal extraction](ap_terminal.md#1-data-and-selection). Keep one per different label on each line, splitting into the constant private lists in §2. These paths are disjoint, since their ordinary owners are, and their starts avoid B. A possible hit of b is outside the whole line. Thus the [marked-return count](puncture_rigid.md#4-every-short-marked-return) on that line gives \(O(k^3)\) such names there. Indeed any \(6k\) of the price-bounded marked paths in the ordered construction there have total length \(o(J_0)\) and the line itself has length through \(J_0/4\). The original power arm, not its auxiliary marked certificate, is used for the price count at each of the \(qD^{o(1)}\) retained names.

In the bounded final case the entire original price is through \(4D^{2\tau}+K\). If it exceeds its tip span then the start lies within \(4D^{2\tau}+K\) of the label along its own line. Over all lines this costs \(O(|B|(1+D^{2\tau}))=o(m)\), as every label occurs at most once on these disjoint lines. Prices at most their span were already charged in [the shortening test](radial_ap_service.md#3-actual-labels-and-the-on-carrier-exception).

This removes case 4's exception from that service bound, retaining its coefficient and the stated hypotheses. No substitution uses the same off-interval b twice on an original carrier.

[Controls](expander_ap_external_check.py) and [receipt](expander_ap_external_check.txt) test the free-prefix estimate on the graph atlas. The [cross-rail controls](expander_ap_returns_check.txt) apply to (2).
