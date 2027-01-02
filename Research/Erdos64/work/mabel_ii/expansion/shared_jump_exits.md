# Third-label exits give a full jump cover

2 January 2027 UTC. The central interval missing from the projection proof for [many actual labels](jump_prices.md#3-one-open-interval-suffices) can be covered by short exits. Put **all** those exits at one end of the line in the bookkeeping. A strict comparison or a connected three-jump test can use at most one such entry. Its physical realization starts at the true third label in place of that original end.

## 1. Statement

Use the hypotheses, comparison guards and error scale \(t_0\) of [the many-label price test](jump_prices.md#1-results). In the simple 2-connected dyadic-free host X let U be connected and open with its actual exterior labels. A proper path has distinct label ends and nonempty open part wholly in U. Assume every proper price at every different pair is at most a or at least b, \(0\le a<b\), and some high price occurs. Assume the endpoints of a least high path can be joined outside U at price at most h. Then for some fixed \(\sigma>0\) and finite K at the fixed inputs,
\[
                         \boxed{b\le(3/2-\sigma)a+K(t_0+h).}    \tag{1}
\]
There is no upper bound on the number of exterior sites. The gap on the union of proper prices matters. Some of the new paths use a different true pair. We need no simultaneous use of external paths between different pairs.

Suppose this fails along a sequence with \(\sigma\downarrow0,\ K\to\infty\). Increase b to the actual least high price. Write P for a realizing path from label \(p_0\) to label \(p_b\), with successive sites \(p_i\). Put \(g=b-a\). Thus
\[
                      (t_0+h)/g\to0,\qquad b/g\to L\in[1,3]
\]
on a subsequence. Use [the ordinary jump sets](jump_prices.md#2-a-normalized-set-of-short-jumps), allowing only jumps whose non-P sites are in U and excluding a direct edge between labels. Their compact limit at price zero is S, possibly empty.

## 2. Exits and the full cover

An exit is a path from \(p_i\), \(0<i<b\), to a label different from both \(p_0,p_b\), whose open sites belong to U and miss P. Write q for its price. For the limit take the exits with \(q\le g\) and
\[
                            g+q\le i\le a-q.                  \tag{2}
\]
Take the compact limit of the sets of \((i/g,q/g)\), allowing the empty case as for the jump sets and using a common subsequence. Let D be the set of first coordinates at limiting price zero. Then
\[
                                  D\subseteq[1,L-1].
\]
Every exit with \(q=o(g)\) from positions limiting strictly between 0 and L eventually qualifies. Indeed its two continuations along P give true proper prices \(i+q,b-i+q\), strictly below b and therefore both at most a. This proves (2). In particular an exit from a position tending to a number in \((0,1)\) or \((L-1,L)\) at this cost is impossible.

The projections of S together with D cover \([0,L]\). Here is the clearance check at any internal open interval missed by these compact sets. Choose a closed subinterval of positive length there with margins on both sides. For a sufficiently small fixed \(\delta>0\) there can be no tips of jumps or starts of exits costing at most \(10\delta g\) in this subinterval. Otherwise take a further sequence of such prices with ratio to g tending to zero, contradicting the compact limits and the preceding exit check.

On a smaller interval take an arc of P of length \(\lfloor\delta g\rfloor\), decreasing \(\delta\) to leave more than \(10\delta\) normalized clearance from the boundary. For every walk of cost at most \(10\delta g\) from this arc, up to any first departure from U, consecutive P visits must pay their absolute coordinate differences. A first shortening gives a forbidden jump by erasing loops, and the previous visits could not yet have left the subinterval. Neither end of P is reachable at this scale. A first outside label other than those ends now gives an exit from the last P visit. This excludes the departure as well.

Thus the chosen arc is an X geodesic. Apply the protected interval at this distance, tolerance \(1/20\) and fixed upper multiple \(100/\delta\). The open sites of each replacement lie strictly inside both endpoint balls of radius the arc length. The witnesses of these distances stay in U by clearance. A replacement cannot revisit any other part of P since its distance to one pole would be at least the arc length by the same displacement check. Every choice closes with the retained P portions and the given exterior path at this one label pair. On this simple cycle the consecutive prices begin below \(5g\) and end above \(50g\) for all large tests, impossible. This proves the asserted cover including endpoints by closedness.

## 3. Use one virtual orientation at a time

Define two compact sets **separately** by
\[
       S_{\rm left}=S\cup\{(0,t):t\in D\},\qquad
       S_{\rm right}=S\cup\{(t,L):t\in D\}.                    \tag{3}
\]
Both have full tip projections and all spans at least one. The virtual edges in the left set mean that the path may **begin** at the actual third label and follow its exit back to the indicated P site. This has price \(o(g)\) and replaces the entire initial portion up to that site. It does not assert any physical edge from the old endpoint to that label. The other set is the reflected orientation.

We prove the reversal condition (2) and the matching condition (3) of [the equality argument](shared_jump_equality.md#2-the-additional-simultaneous-test) for \(S_{\rm left}\), with L as the line length. Each member of S can be treated as real, preferring that meaning in an overlap. All tips in these two tests are strictly different whenever the proposed saving is strictly below one. Thus at most one virtual member can be needed. With none the existing proofs apply. All approaches and jumps in a fixed test are available along the common subsequence at costs \(o(g)\).

**Two jumps.** A failure would consist of \((0,t)\) virtual and \((u,v)\) real with \(u>0,\ v>t,\ u+v-t<1\). Then \(0<u<t<v\). An open meeting of the exit and the ear would join the t and v tips at cost \(o(g)\) by their respective approaches and erasure of loops. Their separation is strictly between zero and one. The resulting shortcut on P is legitimate, since it has non-P sites only in U and at least the part of P before the t tip stays. It would save a strictly positive amount less than g. Alternatively the approaches from u and from the third label would produce an exit at u, forbidden by (2). The two open parts are therefore disjoint. Start at the third label, go to the t tip, reverse to the u tip, take the real jump to the v tip and resume to \(p_b\). The result is a simple proper path with normalized saving tending to \(u+v-t\in(0,1)\), again impossible.

**Three jumps.** Use the six positions and matching in [the three-jump test](shared_jump_equality.md#2-the-additional-simultaneous-test), with the three omitted gaps of total \(F<1\). The virtual entry starts at the first position, zero. The three jump edges between the three omitted-gap pairs must form a triangle since no jump has span less than one. The two real jumps have a pair of actual tips at separation in \((0,1)\), so their open parts miss one another by the single-shortening test. One real jump has a tip in the same omitted-gap pair as the **actual exit start**. An open meeting with that exit would again give a prohibited shortcut between those two P tips. The other real jump has its first tip at the second position of the six. This is strictly in \((0,1)\) because the first omitted gap is below one. If this jump met the open exit, take its approach from that second position up to a meeting, then the exit toward the third label, and erase loops. This gives a true exit of price \(o(g)\) with no internal P visit from a prohibited position. It does not require a physical connection to the fictitious tip at zero.

Consequently the selected physical open parts are disjoint. Start the connected matching traversal at the true third label. Every other part is as in the three-jump test, including the two positive retained intervals and the final tail to \(p_b\). Only the actual start and final labels are visited, and they differ. The simple proper path has normalized saving tending to \(F\in(0,1)\), impossible. These tests never try to join two exits at labels which could coincide.

Reflection proves the two conditions for \(S_{\rm right}\). Already the reversal condition and the [full-cover lemma](jump_projection.md#1-cover-lemma) give \(L\ge3\), so \(L=3\).

## 4. Actual lower paths at equality

Apply [the classification at three](shared_jump_equality.md#3-the-first-low-target-and-the-forced-constant) to each augmented set. Its argument through the explicit form in §7 uses just compactness, full coverage and the two verified shortening rules. Write
\[
  J=\{(x,3-x):0\le x\le1\},\quad
  A_0=\{(0,t):1\le t\le2\},\quad
  B_0=\{(t,3):1\le t\le2\}.
\]
Each set in (3) must be \(J\cup A_0\) or \(J\cup B_0\).

If D is empty, S is exactly one of the two arrangements already excluded by [the ladder test](jump_ladder.md#6-ruling-out-one-entire-limiting-arrangement). The only extra issue for U is avoiding new outside labels. The clearance check below also supplies this for that proof.

If D is nonempty the left augmentation must be \(J\cup A_0\) since even one of its virtual points is absent from \(J\cup B_0\). Similarly the right augmentation must be \(J\cup B_0\). Their intersection is J, and no virtual point lies in J. Thus necessarily
\[
                            S=J,\qquad D=[1,2].               \tag{4}
\]
In particular **none** of the rungs of the ladder needs an artificial endpoint.

Use two disjoint P rails A and B with limiting intervals \([.49,.51]\) and \([2.49,2.51]\) respectively. In (4) take the following two paths separately.

* Retain P from \(p_0\) to the start of an exit with coordinate tending to 2, then follow that exit to its own true label.
* Start at the third label of an exit with coordinate tending to 1, follow it backwards to P and retain the rest of P through \(p_b\).

Each path is simple, proper and has price \(2g+o(g)=a+o(g)\), so is actually at most a since \(b/g\to3\). They retain opposite rails and miss the other one. Their exterior labels can be the same since the two paths are never used together. In the case of empty D instead take the two actual lower routes of the cited ladder proof, reversing P first if needed.

## 5. Separation in the full host

We check that the short-walk argument for these two routes works in X even with arbitrary outside labels. Start a simple X path of price \(o(g)\) at P coordinates limiting to \(u\in(.495,.505)\). Look first at its prefix through the last rail visit preceding a first visit to a P site outside the rails or a first departure from U. If neither event occurs take the prefix through the final rail visit.

All rungs in this prefix avoid the two added open exits in (4). Indeed from a rail position one could otherwise proceed up a rung to a meeting and along an exit to its third label. Erasing loops yields an exit with ordinary open sites, of price \(o(g)\) from one of the two rails, impossible by (2). When D is empty the actual added jumps are missed by the same-rail separation of [the original ladder application](jump_ladder.md#6-ruling-out-one-entire-limiting-arrangement). In particular every rung has open part outside the fixed lower routes. Among the two rails each lower route uses only its prescribed rail. Within the prefix all open portions stay inside U. Substitution on one rail, reversal on P, and the disjoint changes on either fixed lower path are therefore actual permitted paths under the same gap hypothesis on **all** proper prices.

Apply [the range estimate and its limiting consequence](jump_ladder.md#4-consequence-at-a-paired-part-of-a-limit-set) to this prefix, with the fixed lower deficit \(o(g)\). All A visits have limiting position u. All B visits, if present, have limiting position \(3-u\), by the first rung, the genuine set S and the range estimate. At these interior positions of either rail **the only** possible limiting jump leads to the paired point of the other rail. A first P visit off the rails would consequently give a forbidden additional pair by taking the segment since the last rail visit. This also handles first arrivals at either endpoint of P. A first outside visit at any other label would itself give an exit in violation of (2). Thus neither stopping event can occur. Any short path to a fixed exit interior would extend to a label by the unused part of that exit and loop erasure, impossible by the same argument. In the empty-D case reaching an added jump interior similarly extends to a forbidden off-rail P visit.

The lower path retaining A now has the full clearance needed in [the separated-window proof](jump_ladder.md#5-a-separated-window-on-the-lower-path). Short X paths from its interior subinterval can return to that lower path only at positions converging to their starting coordinate, and cannot reach any label. The protected substitution there leaves nonempty ordinary portions and preserves its own two distinct ends. Its price lies strictly in \((a,b)\), a contradiction. This finishes (1).

[Finite checks](shared_jump_exits_check.py) and [receipt](shared_jump_exits_check.txt) test lifted paths with a third terminal, openings at each of the three kinds of meeting and the disjoint genuine rung changes. They do not substitute for the compact limiting argument.
