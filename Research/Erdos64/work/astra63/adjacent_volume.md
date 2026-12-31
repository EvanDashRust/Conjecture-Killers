# A degree-free volume bound for adjacent prices at arbitrary terminals

31 December 2026 UTC. This removes the maximum degree in [damaged adjacent prices](damaged_adjacent.md) at the cost of physical volume. A key step is to locate **all** available unit slots in the last rigid body, rather than pricing a prescribed turn after a high site has been deleted.

## 1. Result

In a finite simple dyadic-free graph of order strictly below N, prescribe distinct connected sites. Let n be the order of their through core, p the maximum simple length between them, j the number of starts of consecutive integer pairs in their length set and z the number of sites of the original graph of degree below three. Then
\[
                         p^2\le C n(1+j+z) .                    \tag{1}
\]
The coefficient is absolute and unevaluated. When the through core has order \(O(p)\) and \(z=o(p)\), we obtain linear counts of both parities and of starting locations of actual unit changes. This statement does not require a maximum-degree hypothesis. It does not force a large consecutive interval.

Use the [decomposition and fixed descent](damaged_adjacent.md#2-decomposition-with-marked-stars) of the degree-dependent result. If there is no initial block with a unit pair the direct bound \(p=O(1+z)\) there suffices. In the rest work on the actual chosen chain, with the terminal block of §4 there called the last body. The h charges are the internal low sites outside a chosen open child, with internal stars inherited. The only D costs in that proof are at a common marker endpoint.

## 2. A single damaged common-end estimate

Take one rigid step with e and g meeting at u. Delete u and all its incident slots to form the 2-connected physical graph F of [the movement argument](damaged_adjacent.md#3-two-track-accounting-with-damaged-slots). Put \(t=t_0\), \(f=|V|-1\) as there. Count h internal marks outside the entire open g slot and let b count the physical sites of this parent outside that open slot, including its contacts. Then
\[
                        t^2=O(b(1+f+h)).                       \tag{2}
\]
We prove this directly with the physical version of [the active-foot count](one_deletion_fan.md#6-a-quantitative-bound-in-logical-order). In particular no missing degree at a neighbor of u is counted as an old mark.

Let P be a longest terminal path in F. Take chords and components off P with all their incidences to P as records. Every edge of F off P is on a proper return since it is on some terminal path by 2-connectivity. A record is active if one proper return has length shorter than its span. All other returns have length equal to their own spans, by longestness.

For any integer \(T\ge2\) there are \(O(T(f+1)+b/T)\) distinct active feet on P. Assign each to one record there. There are at most four times the number of used records plus \(O(f)\) such sites by [the tree estimate](tree_normalization.md#an-ordinary-terminal-count), with chords counted directly. Keep one per record. At most \(b/T\) records have at least T internal sites. Of the other records, when the extreme-foot span exceeds \(4T\), take a passage from the assigned site to the more distant extreme. Its length is at most T and gives a strict change. The [bounded-price estimate](short_path_changes.md#1-bounded-changes-at-distinct-positions), separating left and right assignments, charges \(O(T f)\) such records. For the remaining short spans choose a maximal disjoint list of closed spans. These have independent positive savings, so there are at most f of them. Each intersecting span of size at most \(4T\) contributes its distinct assignment within \(4T\) of a member of this list. The short-span charge follows.

Take \(T=\max(2,\lceil\sqrt{b/(f+1)}\rceil)\). If f is at least b, or h is a fixed positive fraction of t, (2) holds directly. Otherwise the active feet number \(O(\sqrt{b(f+1)})\). Retain P and the exact records. Every terminal price there equals t, since each portion between consecutive visits to P costs its absolute coordinate displacement. The triangle inequality gives a lower bound t and longestness gives the upper bound. Every retained edge is on such a path by single substitution.

Besides the terminals, mark active feet, original low sites and the bases of any omitted u slots containing an internal low site. This costs \(O(1+h+\sqrt{b(f+1)})\) sites. At every other interior bivalent there is a genuine private arm to u, possibly a unit. Indeed its original star was full and no other incidence was lost there. A slot to u except g has its whole original support disjoint from F off its one base and u, with all internal degrees full when used. The missing g contact on F and the marker contact there are the two terminals of P, not uncounted bivalents.

Thus either \(t=O(1+h+\sqrt{b(f+1)})\), sufficient for (2) since \(t\le b\), or [narrow service](narrow_decorations.md#1-the-statement) gives \(\Omega(t)\) different such arms of maximum \(\Omega(t)\). For large t the latter arms have \(\Omega(t)\) private internal sites each, also counted in b. Hence \(b=\Omega(t^2)\), proving (2). In this last case one can use the original large **maximum** conclusion without the stronger statement about long interior cycles.

## 3. The last body, with arbitrary terminal degrees

If a unit pair occurs on a held slot of the maximizing terminal route, or a slot with a unit pair is disjoint from the marker, [the last-body proof](damaged_adjacent.md#4-a-final-maximizing-traversal) gives the required bound with (2) in place of the common-end estimate when needed for the held slot. A disjoint mark has no D cost. Recall that a held slot has no individual child with a unit pair at this last step and costs \(O(h+1)\), with h the internal damage of the last body. Parallel nodes and the case of no unit slots are also already settled there.

Suppose now at least one slot offers a unit change, every such slot is incident to one of the marker endpoints s,t, and none is held by the maximizing terminal traversal P in the last body. For each unit slot g, its movement count is at most j since each realization translates a fixed unit pair inside the initial menu. Write L for the maximum of the outside maxima over **all** these g. By (2),
\[
                              L=O(\sqrt{n(1+j+h)}).
\]
Only the maximum is taken. One vertex could be incident to arbitrarily many of these slots.

Mark both terminal positions and all logical positions on the held P within physical distance L along P of either end. Also mark both ends of every nonbare slot without a unit pair. There are \(O(L+h+1)\) marked positions in the skeleton, since every such nonbare slot costs at least one internal mark. A held nonbare slot is among them and the sum of their maxima is \(O(h)\) by the through-core test and their disjoint interiors.

Consider any component of the logical graph off these marked sites that meets P. It contains no end of a unit slot. Indeed if \(g=sa\) and a belongs to this component, join a inside it to the **first** P hit w. This can be a trivial path. Follow P from w to t. The resulting a,t route misses s and is simple, using no marker. Upon physical expansion it is available in the outside movement of g. Its P portion alone has price greater than L, impossible. The case \(g=ta\) uses the other direction. This argument works regardless of the number of earlier hits on the physical reference by a different candidate route.

Retain all these components together with the marked sites, using just the bare edges. All stars of the unmarked retained sites are intact, since they are incident neither to a nonbare slot nor to the marker. Any nonempty subset off the marks with at least three other retained sites has three outside neighbors by 3-connectivity of the completed skeleton. Apply [bare embedded loss](embedded_loss.md) to the actual bare subgraph. It has \(O(1+L+h)\) sites, paying every logical position of P. Adding the \(O(h)\) actual nonbare bill proves the required bound for the last body.

## 4. Summing the costs without a depth loss

For the initial serial step and all steps with \(f_i+h_i>0\) as in [the descent](damaged_adjacent.md#5-the-nonconstant-steps-and-singleton-rigid-steps), only common-end rigid steps need a change. The other costs and all flanks sum to \(O(1+j+z)\). At a common-end step use (2) with b bounded by the number of sites lost in descending to the child, plus its two contacts. These sum to \(O(n)\), since the open children are nested and there are \(O(n)\) steps by strict edge decrease and 2-degeneracy of the original core below N. In applying (2), the outside movement count and damage are bounded by \(f_i+1\) and \(h_i\) respectively. Summing its square-root estimates by Cauchy–Schwarz and (4) of the descent proof gives
\[
            \sum t_i\le C\sqrt{n\sum(1+f_i+h_i)}
                          = O(\sqrt{n(1+j+z)}),
\]
where the sum uses only these paying steps. Each costs at least one in \(f_i+h_i\). In particular the number of such steps is \(O(1+j+z)\).

For the remaining common-end steps \(f_i=h_i=0\) the outside movement is constant. The disjoint-mark exclusion and parallel case in the earlier proof are unchanged. Here \(R-u\) is bare and exact, and every bivalent other than its prescribed ends has a true u arm. The [square argument](damaged_adjacent.md#5-the-nonconstant-steps-and-singleton-rigid-steps) guarantees at least one nonbare u arm. In fact we may take one of maximum \(a\gtrsim t_0\), since at large \(t_0\) the narrow-service argument of §2 applies with no interior marks, and at bounded \(t_0\) the square argument suffices. Reach its base from the other marker end at cost at most \(t_0\) by the 2-connected diameter test there. This gives \(\Omega(a)\) actual adjacent pair starts in an interval of length \(O(a)\) covering the whole advance \(\Delta_i\le t_0+2\), starting at the accumulated maximizing cost. Thus the [disjoint interval calculation](damaged_adjacent.md#6-completing-the-cost-by-disjoint-intervals) now pays **all** these positive advances and the corresponding nonunit parallel cases by \(O(j)\). The direct-only runs still cost a constant per intervening step as proved there. This finishes (1), using the trivial \(p\le n\) if \(z\ge n\).

## 5. A local consequence

If the count of either parity on the entire prescribed price menu is k then \(j\le2k\). Thus \(p^2=O(n(1+k+z))\) for either parity, even if it is absent. These statements hold for any induced or chosen physical region below N with its own low-site count. In particular consider a passage of length b with two fixed outside continuations of total d, and a through region of maximum price p at those ends. Require **every** one of its passages to extend simply along these continuations. If \(d=O(p)\) and the translated prices fit below a threshold of uniformly sparse parity at scale \(d+p\), then the region must have \(\Omega(p)\) low sites or order superlinear relative to p, in the subsequence sense of (1). In addition the first alternative or unbounded common marker degree is necessary by the earlier bound.

Neither (1) nor the parity consequence allows replacing p by a price threshold below the actual maximum in the tested region. The [finite controls](check_adjacent_volume.py) and [receipt](check_adjacent_volume.txt) exercise sparse terminal placement, the active count and telescoping exposure. The upstream terminal and narrow comparisons are still written inputs.
