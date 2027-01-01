# One adjustable passage serving all boundary incidences

1 January 2027 UTC. This exploits [the linear failed-volume bound](shared_label_connectivity.md) at a larger fixed score. It supplies an incidence version of the label assertion. Three fixed lists of repeated adjustable sections suffice to serve every physical edge individually in a large 2-connected near-full graph. Different edge requests need not work together.

## 1. Order the actual contacts on one path

Let Y consist of at least two vertices of a finite simple 2-connected dyadic-free graph X of order n, with d low sites and the numerical one-defect cutoff N. At any fixed \(b\ge1\), except in components W of \(X-Y\) of total order at most
\[
                              C_b(|Y|+d+n/N),                       \tag{1}
\]
there is a simple path P between distinct real Y sites through W carrying b copies of one ordinary body as in [the label theorem](shared_label_connectivity.md#1-the-statement). Take any edge of the resulting connected graph of rich pairs. Fix P, all copies in order and their orientations. No assumption on the number of boundary incidences is needed.

Build a forest on W rooted at **every** internal vertex of P by simultaneous breadth-first growth. Each actual incidence \(e=av,\ a\in Y,\ v\in W\), now has an approach along that edge and its tree branch to the corresponding root. Different roots give disjoint approaches off Y. In particular the two terminal incidences of P have roots at the first and last open sites.

For two incidences with different roots concatenate their approaches by the P segment between the roots. With distinct labels this is a simple path. With a common label this is a simple cycle, since the two edges and their roots are distinct and the approaches are disjoint off Y. All copies traversed by the segment can vary independently. Indeed each incidence from Y avoids the open interiors of the copies, whose stars are full in W. Reaching one of these interiors from outside its copy first requires visiting a port, already a root of the forest. Thus the incoming branches miss every open copy. They also avoid every other port before their own root.

Any requests with disjoint closed intervals of roots along P can be realized simultaneously, with disjoint supports off Y. At a repeated Y site the passages must still be joined in a way that preserves simplicity for any further application to cycles.

## 2. Two fixed partners for all boundary incidences

Take \(b=2r\). Each root has a segment to either the first or the last open site of P containing one of the two fixed lists of r consecutive copies. A root strictly inside a selected copy would use the opposite list, although this cannot occur for the boundary incidences by §1. Thus every prescribed incidence into W pairs with one of the two original terminal incidences of P with r predetermined independent changes. The chosen partner is different from the requested incidence since at least one complete copy is traversed.

On the set of **all actual incidences** into W, allowing the shared-label cycle convention, the graph of adjustable pairs therefore has a spanning double star. Its centers are joined by P. This remains true for arbitrarily many incidences from one vertex. The corresponding cycles may share long portions of P.

## 3. An individual edge inside W

Take \(b=3r\), keeping three consecutive lists of r copies each. Every edge e with an end in W belongs to a simple cycle inside W or with one Y site, or to a path through W between distinct Y sites, retaining e and the complete options on **one** of the three fixed lists.

Use §2 for boundary edges. If e is on P or in one selected copy, keep P and if necessary change the traversal of that copy to visit e. Every edge of the 2-connected copy is on a simple path between its ports by disjoint approaches. Leave another list adjustable.

For every other edge take a simple ear through e with ends in \(A=Y\cup V(P)\) and open interior outside A. With neither end in A link its two ends to distinct A sites by vertex Menger and 2-connectivity, stopping at first contacts. Neither approach uses e since its opposite end is another start. With one end in A reach a different A site from the other end avoiding the first, and with both ends in A take e itself. The open part stays in W. Such an ear through this e misses all open copy interiors since their ports are on P, they have no other exits, and e is outside every copy.

If both contacts are internal P sites, close the ear by the intervening arc or substitute it for that arc on P. Two contacts can split at most two lists, so one complete list survives in one of the two options. If exactly one contact is an internal P site, take the ear and the P portion to a terminal incidence with a complete surviving list. Coincidence of the Y ends gives a cycle. If both contacts are in Y, connect the interior of the ear to the interior of P within W, using a shortest connecting path between these sets. It meets each only at its end and cannot enter an open copy before first reaching P. Keep the side of the ear from a Y end to this connection containing e. This gives the preceding one-contact case with e still present.

When \(X[Y]\) is connected every two-label path above can be closed by a simple path there, missing all requested changes. These cycles each require only one chosen edge e.

## 4. Every edge of X from one fixed cycle

In particular suppose \(n-2>C_{3r}(2+d+n/N)\). Choose **any** edge \(xy\) and take \(Y=\{x,y\}\). At least one component supplies P, which closes by \(xy\) to a simple cycle C. The same three lists on C serve every edge of X. An edge of C or of a chosen copy uses C with that copy adjusted once if necessary, retaining another list. For any other edge take a C-ear through it by 2-connectivity. The two contacts cut C into two arcs and split at most two lists. Close with the arc containing a whole list. The ear cannot use an open site of a copy because e was exterior to the copies and the ports are on C. This gives the required genuine cycle and all simultaneous choices on that list.

Thus at either sufficiently large 2-connected order minimum the three lists and supports can be fixed **before** the edge requests. At an ordinary minimum with a cutvertex use the same argument separately in the two 2-connected lobes of order N, each with at most one low site. The resulting cycle for a new e need not contain the original \(xy\). No estimate on its fixed exterior length is deduced.
