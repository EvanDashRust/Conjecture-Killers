# Two endpoint choices at an arbitrary switch modulus

This resolves the pure-power modulus issue for a variable slot. It also gives a shorter argument with no collision recurrence when the slot prices are nonconstant. It does not remove the separate constant-slot issue in a proof using one extra physical label.

Use one slot as in [long folded paths](long_folded_path.md), including the simple dyadic-free fold at z and the indicated smaller-order tests. The through graph consists of a single edge or becomes 2-connected on inserting its root edge. There may be components attached at internal sites. Every nonroot has degree at least three counting its true edges to the labels, which are folded into z. Assume the through prices take **at least two distinct values** and are all congruent modulo \(h>2\).

**Lemma.** There is a simple through path P and two, possibly identical, internal positions s,t with respective simple spokes to z, of power prices a,b allowing 1 and 2. Each spoke misses the rest of P. With coordinates in the direction of P,
\[
                        (t+b)-(s-a)\pmod h
\]
is a residue assumed by arbitrarily large powers of two. The positions are not required in order. They are used **in different slots** in the chain application. No simultaneous routing of these two spokes in one slot is asserted.

## A sufficiently long pair of runs

Use the rooted decomposition, pole bound and [supply of power spokes](nested_power_spokes.md#supplying-every-position). Congruence passes to every opened subpiece and the pole proof works for all \(h>2\). Descend to a deepest node with nonconstant prices. Its children are constant. No constant subtree contains a rigid node, since on any internal link of a rigid band the [band theorem](clean_strands.md#decomposition-and-clean-pieces) over the integers would give twice its positive price zero. Every internal position along a through path of a constant child thus has a power spoke, using the branch or the unused parallel arm there. Equal-price parallel arms have price at least three by simplicity and square exclusion. Two spokes can intersect beyond the permitted endpoints only for a matching of pairs assigned the same unused arm. Spokes from distinct children have private interiors. These facts concern positions strictly inside the chosen children, not the joints between them. All passages below extend to full simple passages of the slot.

The deepest varying node is not series. At a parallel node the larger price is at least \(h+1\), so we can traverse a constant child with at least h edges.

At a rigid node consider the **first band**. Each internal link has price w with \(h\mid 2w\). If h is odd, any such link gives at least h edges, and there is a terminal path using it. This follows from 2-connectivity with the parent edge present, and the path extends through the other nodes. Write \(h=2g\) in the even case. Every band link internal to this band costs at least g. If a path in the band from an entrance site to an exit site has at least two links, take two consecutive ones on this path. Use an incoming link at the chosen entrance and extend out from the exit to the final pole. The two sides of the band are disjoint. This gives consecutive constant children of length at least g each.

Here is the small exception in full. The capped local skeleton has two poles joined by the parent edge. Both poles have two other links, by the bare pole bound at the first one and either contraction of the remaining shore or the same pole bound at the last one. Both entrance and exit sets therefore have two different sites each. If there is any vertex outside the union of those sets in the band, use a three-fan to three distinct members of the union, stopping at its first hits. The fan exists by local 3-connectivity if the union has size at least three. Its trimmed paths cannot enter a pole before hitting the union and give a band path of length at least two between an entrance and a different exit. If the union has size two, deleting it would separate such a vertex from the poles. When the union is the entire band and has size three, every distinct pair can be oriented from an entrance to an exit and connectedness gives a two-link path. If its size is four, the sets are disjoint and each site has at least two neighbors in the band. A connected simple graph on four sites of minimum degree two has no bridge, since each side of a bridge would need at least three vertices. Bypass any edge between the two sets.

We are left with just two sites u,v and their single link. A price of at least h suffices by itself. Otherwise the price is \(g=h/2\). Write A and B for the physical prices of the two incoming links at the original first pole. Comparing arrival at v directly with arrival via u and the band link, followed by the same exit, gives
\[
                               B\equiv A+g\pmod h.
\]
Thus the larger incoming price is at least \(g+1\). Take that link followed by the band link. This again gives **two adjacent** constant children each of price at least g. Using the first band is important. At the near pole these are actual individual links with constant child prices.

## Residues

We have at least one spoke. Put \(k=v_2(h)\). If any available power spoke a has \(2a\ge 2^k\), take it at both positions. The residue \(2a\) occurs at arbitrarily high powers by periodicity modulo the odd part. Otherwise \(k\ge2\) and all chosen prices are at most \(M=2^{k-2}\), so \(4M\le h\).

In the single long child take h consecutive edges, and in the two-child case take the last \(h/2\) edges of the first and the first \(h/2\) of the second. In either case use coordinates from 0 to h, omitting the endpoints and also the middle joint. Translation back to P cancels from the result. For these \(h-2\) positions form
\[
                R=\{i+a_i\},\qquad L=\{i-a_i\}.
\]
For h equal to four both spokes cost one. The two sets modulo four meet, giving zero, the required residue. Otherwise count both sets separately over the integers. A repetition in either list gives a physical passage between the two spokes of cost twice the larger power, impossible at z except for a matched pair of overlapping spokes. The same pair cannot cause equality in both lists. Hence
\[
                  |R|+|L|\ \ge\ 2(h-2)-(h-2)/2 .
\]
Reduction modulo h costs at most \(\max(0,M-2)\) further elements in **each** list, since the intervals \([2,h-1+M]\) and \([1-M,h-2]\) have \(h+M-2\) integers each. For \(M\ge2\) the resulting lower bound is \(3h/2+1-2M\ge h+1\). For \(M=1,\ h>4\), h is at least 12 and the bound \(3(h-2)/2\) also exceeds h.

Thus the difference \(R-L\) modulo h is the entire group. In particular choose any residue occurring at arbitrarily large powers. This conclusion did not require a numerical search. It only uses the pole bound, the physical spoke construction and the band inputs of the earlier proof, not its shifted matching recurrence. The disjointness needed to lift two **different** choices will be provided by taking them in different blocks of a single chain.
