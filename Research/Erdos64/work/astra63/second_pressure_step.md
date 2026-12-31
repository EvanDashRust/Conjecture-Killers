# A second pressure step inside every surviving no-power family

31 December 2026 UTC. This is a further obstruction on the [wide unpowered family](wide_unpowered.md), without a safe assumption about the first hub fold. The bounded packing of y-to-P powers in each W is essential.

## 1. Alternative

Use a linear family of components W as in [the previous conclusion](wide_unpowered.md#1-scope) with assigned x. For each choose another P contact z so that the longest proper x-to-z passage Q has length \(b\ge b_W/2\). Then \(b\le 2b_W,\ b\to\infty\), and the number k of proper x-to-z prices is uniformly \(o(b)\). In this note the parameters b,k refer **only** to the individual W. Let L be the logical projection of Q, and let H consist of y and the other old P contacts of W, excluding x,z.

On restriction to a linear subfamily, one of the following holds with a uniform positive constant.

* For every W at least \(cb\) different logical slots incident to y from W each have a cycle of at least \(cb\) vertices in their own open interior.
* For every W there is a set \(S_W\) of \(O(k)\) logical sites of Q. There are \(cb\) **different** open logical components inside W off Q, with different assigned contacts on Q. Each contains at least \(cb/k\) different sites adjacent to \(S_W\cup H\). In particular these components together require at least \(cb^2/k\) logical sites of W. As before one may ignore a fixed number of labels of \(S_W\) separately per component, changing the constants.

The first alternative requires \(\Omega(\sum_W b_W)\) different y slots and \(\Omega(\sum_W b_W^2)\) physical vertices. The second requires \(\omega(\sum_W b_W)\) **logical** vertices. In the long measured case, for example, using the first-stage K gives either \(\Omega(M^3/K^2)\) physical sites in the first alternative or \(\omega(M^2/K)\) logical sites in the second. If \(b_W=\Omega(M)\) uniformly the first alternative is impossible by the original [slot access theorem](arm_access_consequences.md#1-uniformly-small-nonbare-bills), so in that case n must be \(\omega(M^2)\).

## 2. The active records on Q

In each W take the actual y-free graph between x and z, keeping only their own contacts to W and all internal logical edges with their slots. Every simple x,z path there is proper. No turn through H is allowed. In particular Q is longest. Classify its off-L records, namely the chord slots and the connected logical components in W off L together with their incidences back to L. A record with at least two L contacts is active if any passage between two such sites saves a positive amount. Unlike the original P, here a component can have only one L contact. Such parts are left available for the later decoration test. Every positive-return passage is compared to its own Q span.

Suppose the active feet have positive relative size on a subfamily. Apply the proof of [common receiver pressure §4](common_receiver_pressure.md#4-the-incidence-charge) on this path. It uses longestness, the active comparison and proper entrance counting, with two modifications.

1. For a component with many L contacts one can still choose a funded x' at one of them and extend to another by first hitting the interior of any maximizing passage, keeping at least half its bare or nonbare count as needed. This uses the connected open component and the rail incidences at its feet, not any degree condition on H. The two contact ends are distinct: if x' is itself one of those contacts, use the whole passage. The estimate on active records having bounded bare count uses the actual strictly saving witness in a short hull even when it starts at a different foot. Components with just one contact were never called active.
2. Retain the at most four feet outside the five-foot selection, the assigned foot and both tips witnessing the maximal bare count, as in the previous proof. The logical sites losing degree in the restored interior have an incidence to \(S_W\) or H, now **including every omitted exterior label**. The number of such sites, not the number of H labels, is what [proper counting](proper_terminal_count.md) subtracts. The marked original marker ends were already absent inside W. Only actual edges in this component or its whole incidences to the chosen contacts are counted.

This gives the second conclusion on this subfamily, taking \(T=\lfloor\eta b/k\rfloor\) in that proof for a sufficiently small fixed \(\eta\). The count of sites assigned to active components and the count of components are both linear by the tree bound. There is no need for a common proper price test after reconnecting different W.

## 3. The exact through core

Otherwise on a linear subfamily the active feet count is \(o(b)\). Keep Q and all exact records of at least two L contacts. For precision keep only the edges and sites of a record that occur on some such return; reserve any remaining attachments at single joints. This restriction is needed if a component has internal parts reaching H. Every retained step is bare except possibly the original slots of Q, since an alternative on a nonbare return step would violate exactness. On Q fix each used slot passage and mark its sites if nonbare. Their total price is at most \(a_W=o(b)\) from the first-stage choice. Mark also active feet and both ends. The resulting physical through graph F is exact between x and z: successive return sections along any passage have their coordinate lengths, and Q was longest. This uses no fake marker. The marked count is \(o(b)\).

At unmarked internal bivalents take a direct H incidence or a whole component at that single joint with its H incidences. More explicitly in the graph before adding H, a lost off-rail record with several L contacts was charged at all its L feet if active. Within each exact record keep the return core on its L feet. An omitted piece therefore has just one joint on it. The same rule applies to single-contact records at Q. The internal sites off F of such a piece keep all their original incidences, either to their joint, inside the piece or to H. Without an H incidence a one-joint piece would contradict the one-defect comparison at its joint. On nonbare edges use actual private physical interiors. A direct logical slot to a label also supplies such a decoration, with its entire price list, or just a direct edge if bare.

All decorations can be chosen disjointly off their labels. In particular, unused interiors of a fixed nonbare Q traversal need not be reassigned elsewhere. They meet only marked Q sites. This construction is the single-joint argument on the return core of a set of contacts, rather than a claim that the original W has exactly three boundary vertices.

## 4. Checking the conflicts at the two retained P terminals

Use the proof of [bounded fold conflicts](bounded_fold_conflicts.md) for F with exterior labels H. The available packing bound for proper y-to-P powers in the original W is a fixed q. The only changes concern x and z, which are on F and are also old P contacts.

* A conflict that does not visit x or z is a proper power either from y to P or between two P feet. The latter is impossible. In a packing at most two paths visit x or z. Thus the packing number for the splitting and image tests is at most \(q+2\), even if the conflict goes between two exterior P feet.
* In the repeated-pole test at v discard the at most two witnesses in which x or z occurs off v. For all others, equal powers from v to different exterior P feet would give a forbidden P-to-P power via v if v is not at x or z. At \(v=x\) or \(v=z\) even one such power is impossible. At the same actual label the ordinary doubled-power test applies. Consequently the same bound of two uses per power holds after these exceptions, and every step of the proof with the two classes \(H-\{y\},\{y\}\) remains valid. The final repeated tests need only the packing bound, which has already been checked.
* The individual powers and mergers used by that proof have the same comparison license since we keep only actual parts of the original expansion and may merge label ends on the test subgraph. The selected components avoided the marker ends at the first stage.

The two-terminal restriction just proved is essential: the reappearance of an old P site internally on an activated passage need not be an original proper power.

## 5. The price needed at y

In the treatments of [§§3–5 of narrow hub pressure](narrow_hub_pressure.md#3-no-large-decorating-turn-back-to-p), the condition on the last decoration at any exterior P label now follows directly. Indeed its base c lies on an actual x,z passage through F of length b. Append a price from c to the exterior P label p to the prefix of that passage up to c. This is a proper x,p passage in the original W, and distinct c-to-p prices give distinct x,p prices. If the decorating maximum at that exit were at least \(\epsilon b\), the safe individual fold and ordinary count at that fixed exit give \(\Omega_\epsilon(b)\) such prices. The contacted x,p are distinct since p is outside the two retained P terminals. This contradicts the sparse count at x. Thus after excluding the bounded number of failing individual decorations all P-label decorating maxima are \(o(b)\). This argument applies uniformly to every decoration in the splitting test, even if the chosen through path to c changes.

For the last real y turn the same geometry as in [the y excess estimate](narrow_hub_pressure.md#4-the-terminal-to-y-in-a-single-decoration) gives
\[
                     E\ge c_0P_y-O(G+1)-o(b),
\]
with G the open interior circumference of the final y slot. Indeed a mixed decoration has one last y and one last P label incidence, all inner stars full, and after removal of its whole y slot every remaining logical edge is on a c-to-p passage by 3-connectivity. The pure case supplies a single logical y slot. The core used here has only real positions on a proper x,z passage, exactly the condition needed to see the base of a y decoration as a logical vertex. The omitted internal parts at Q or a subblock have not been used to create any extra incidence.

If the first alternative of §1 fails, retain a sequence with only \(o(b)\) exceptional y slots having \(G\ge\epsilon b\) at every fixed \(\epsilon>0\). The [last calculation](narrow_hub_pressure.md#5-forcing-the-internal-cycles) now applies with scale b. At a repeated bad pole a linear number of different powers in its unused sides would give many actual last y prices above \(b^3\) after paying polynomially bounded bare prefixes. Their positive excess closes a dyadic at that pole and y. On the ordinary service path, a linear number of high powers remains. Outside the exceptional slots their actual last prices satisfy \(p\le C D+o(b)\), with D the supplying free maximum, by the same short-approach and two-station closure. The nested gains on \(q+3\) disjoint sublists contradict the packing bound of §4. This proves that the first alternative is compulsory in the sparse-active case.

This descent pays the second scale with respect to the individual count k. It supplies no uniform power saving for k divided by b. The smaller pieces are not automatically in the same two-class problem after adding the new labels \(S_W\).
