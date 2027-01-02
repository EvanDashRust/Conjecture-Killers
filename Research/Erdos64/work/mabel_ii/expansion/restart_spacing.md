# Keeping active sites apart when the restart scale changes

2 January 2027 UTC. This extends [the first restart geometry](ear_restart.md) to an arbitrary **fixed** number of steps, with no monotonicity assumption on the lengths of the ears. Only a specified initial length of an ear is followed through the ancestry. The unused tails of different branches may intersect. No length-counting or comparison assumption is used in this note.

## 1. A tree of choices

Fix depth h. Start with a simple path P. A node has as its base B the initial path with the ancestors' chosen ears adjoined, including its own entering ear, if present. Each child adjoins just **one** B ear E from a specified start x to a different base site, with open vertices off B. Its length l satisfies \(t\le l\le 4r\). At any one node the selected children have distinct starts and their first ordinary neighbors are pairwise at distance greater than \(40(h+1)t\) in \(X-V(B)\). At each start require that E minimize l over all such ears from x of length at least t, before making the separated selection. This last condition is only needed when the child is large. Throughout take \(t\to\infty,\ S/t\to\infty\), with \(S\le r\).

At every depth use **one** of the following kinds for all entering ears at that depth.

* A short step has \(l<S\). The available interval I for the next starts is the first \(t-1\) open sites of this ear.
* A long step has \(M\le l<2M\) with one \(M\ge S\) at that depth. Use one integer displacement H, with
\[
                         c_h M\le H\le M/100 ,
\]
for a sufficiently small fixed \(c_h>0\). The next interval I consists of \(t-1\) successive sites whose coordinates from x are in \([H,2H]\). Its precise position in this range can vary among the entering ears.

Choose the displacements online so that the larger of any two at different long depths is at least \(J=10^7(h+1)\) times the smaller. For example take candidates \(\lfloor M/(200J^{4j})\rfloor\) for \(0\le j\le h\). Each earlier displacement forbids at most one of them at sufficiently large S. Take \(c_h=1/(400 J^{4h})\). In particular \(H/t\to\infty\) uniformly over these choices.

**Conclusion.** For any two different nodes at one positive depth, write \(B_0\) for their last common base. The two current intervals, inside \(X-V(B_0)\), have distance greater than \(10t\). This holds even when the lengths of the long ears increase after a period of decreases.

## 2. Initial displacements on a long ear

On any long E, measure coordinates from its start. For a site at coordinate \(j\in[H/4,3H]\), every X path of length at most \(H/10\) avoids the preceding base B and each of its visits to E has coordinate differing from j by at most the price already paid. Indeed before a first visit to B, a shortcut reducing a coordinate span would have to span more than \(l-t\) by minimality. This includes a shortcut ending at an E end. Before the first shortcut neither tip capable of starting it is reachable since every so-far reached coordinate is in \([H/8,4H]\). Arrival at a different B site would allow following the ear to the last E visit and the remainder of the path, giving a price in \([t,l)\). This proves the assertion, exactly as in [the fixed-scale proof](ear_restart.md#1-a-protected-geodesic-inside-the-ear). In fact from \(j\in[H,2H]\) the same proof works through cost \(H/2\), keeping reached coordinates between \(H/2\) and \(3H\).

We record the needed two-ear form. Take two long choices at the same displacement H with bases \(B_i\), starts \(x_i\), for \(i=1,2\). In a first case both bases equal \(B_0\), and the two starts and first ordinary neighbors satisfy the sibling conditions in §1. In a second case \(B_i\) contain \(B_0\) and there is a path \(A_i\) inside \(B_i\) from \(x_i\) back to \(B_0\), meeting the latter only at its last site, with cost less than \(H/1000\). Require in this case that each \(x_i\) be at distance above \(10t\) from the other \(A_j\) minus its last site in \(X-V(B_0)\). Then every site of the first ear in \([H,2H]\) is at distance above \(H/100\) in X from the entire prefix through coordinate \(2H\) of the second ear. The symmetric assertion holds.

Suppose otherwise. The second contact has coordinate at least \(H/4\). Indeed the first is farther than \(H/2\) from \(B_0\) by the previous paragraph, and a second earlier contact could go back along its own prefix to \(B_0\), using \(A_2\) if needed. Take both prefixes up to the indicated contacts. If they intersect, join \(x_1,x_2\) by a first meeting along the first prefix and return on the second. This is a simple route, allowing a trivial prefix at one end. At least one retained prefix has length at least t since otherwise the first-neighbor or opposite-access separation fails. If they are disjoint use the indicated connector of cost at most \(H/100\), cut between its first arrival on the second prefix and last visit to the first before that arrival. It misses the two preceding bases, and it cannot hit either prefix in the first t steps by the displacement assertion. This route also has a retained prefix of length at least t.

Orient the simple route from such a retained prefix, say from \(x_1\). It costs at most \(4H+H/100\). In the second case append \(A_2\) and erase loops. The first t steps stay intact, since in \(X-V(B_0)\) these steps lie within t of \(x_1\), hence miss \(A_2\). In the first case no appendage is needed. On first return to \(B_1\) this gives a genuine new ear of length at least t and at most \(5H<l_1\). Its ends are different by simplicity. This proves the two-ear assertion. Notice that in the second case we needed separation from the earlier **access path**, not just the earlier endpoint.

## 3. The largest intervening displacement

We prove the stronger assertion by induction on current depth: pick any sites of the two current intervals. From each, follow the successive ear prefixes backwards, always starting the preceding one at the position that gave the next ear. Stop at the last common base \(B_0\). These are simple paths since each ear interior was new relative to its own base. Each chosen site has distance above \(10t\) in \(X-V(B_0)\) from the entire other access path with its final \(B_0\) site omitted.

If all steps since divergence were short, both truncated paths remain within ht of the respective first neighbors of the two divergent choices, giving the assertion. Otherwise let H be the **largest** displacement at any long step since divergence, including the divergent step if long. Every other such displacement is at most \(H/J\). Therefore the portions of either access before that step in construction order have total length at most
\[
                           2hH/J+ht < H/1000 .
\]
The same holds for the portions after that step. If the largest step is the divergent one, its two choices are siblings. Otherwise, the preceding paths from the starts at that step satisfy the second case in §2 by the induction hypothesis at the smaller depth.

At the largest step the chosen coordinate on each ear is in \([H,2H]\). It has X-distance greater than \(H/100\) from the other prefix at that step. It is farther than \(H/2\) from \(B_0\), hence also farther than \(H/100\) from the other earlier path. The two later paths can decrease these separations by at most \(2H/1000\). This leaves more than \(10t\), proving the stronger assertion. The induction includes the initial depth by the all-short and sibling cases.

In particular at a fixed positive depth, each rank test using just I, the two adjoining ear edges and selected low components of ordinary radius \(2t\) has no extra incidence at a tested site from any other node. All its tested sites and the ordinary feet of all included edges are off the last common base and within \(2t+2\) of their own I there. A meeting between a tested site and another graph's edge would contradict the separation just proved, including if the other end of that edge is an old label. Old labels may be repeated on the two graphs without being tested as open sites. No assertion of disjointness for the two full subgraphs B is needed.
