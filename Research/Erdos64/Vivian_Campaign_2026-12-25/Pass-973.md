# Pass 973 — Leviathan: strict physical descent of the divergent star through a two-contact core piece

Pass 972's fixed-ratio connected-core argument has a necessary qualification: if *all* old labels have pair connectors of length o(D), in particular if a=o(D), and m/D,H*/D remain bounded, Mabel's original label_detour already excludes the whole owner. The connected-core result is nonredundant for a genuinely local short x,y exterior without a common short exterior at every pair. Here we target the **actual unbounded-ratio relative-gap branch**, not that already excluded all-owner regime. We show where its divergence must live, even if none of the original private arms has a diverging ratio.

## 1. A maximum-price triangle at actual labels

For a connected open owner with true distinct exterior labels x,y,z, let P_ab be actual longest proper price. Take a longest x,y proper path Q. From z reach its first ordinary site v on Q by a shortest actual approach through the connected ordinary body, avoiding all other labels and missing Q except at v. Joining that same approach separately to each of the two halves of Q gives genuine proper x,z and y,z paths. Consequently

    P_xy <= P_xz+P_zy.                                      (1)

In fact the sum on the right is at least |Q| plus twice the chosen approach cost. No simultaneous use of the two paths is claimed. This is a maximum-price version of the ordinary pair geometry, not a triangle assertion for the proper minima.

In the complete-star situation let L be all old labels other than x, B=max H_yz for y,z in L, and retain m,D=m-a. Suppose |L|>=2, B<=(D-6)/3, D grows, and a=o(D). The true old exterior pair connections cost at most 2a through the low hull, ordinary low count of the full owner is at most one, and all proper minima are at least D. Mabel's guarded [label_detour §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/0223c16d0f8f2c198509ddf2dc437da146c014e6/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) therefore excludes bounded all-pair maximum divided by D. But P_yz<=m+B for labels in L, and applying (1) with any other z in L gives P_xy<=P_xz+m+B. Thus, on any such denial sequence,

    min_(y in L) P_xy / D -> infinity.                      (2)

In particular divergence cannot be concentrated on just one exceptional star edge. This removes a scale-alignment assumption from the large-relative-gap branch.

## 2. Bounded-ratio original arms have bounded prices on the core scale

Assume the genuine multiple-arm case of Pass 963. Suppose all original private x-arms U_i at the actual distinct joints v_i have P_i/d_i<=R for fixed R along a sequence. The alternative is that some actual strict smaller two-contact arm itself has diverging ratio (with d_i>D/3).

Write P0=m+B. Each joint lies on a true proper other-label path in K of price at most P0. Choose its nearer old label on that path at cost at most P0/2. Two such nearer labels connect by a real proper path of price at most P0, or are equal. Erasing loops gives a real core connector of length at most 2P0 between any two true joints.

Use the fixed-ratio signed intervals of Pass 971, with E_i>=gamma d_i/2-3C_eta. Since all pairwise real connectors cost more than E_i+E_j, for any j!=i we have

    gamma(d_i+d_j)/2-6 C_eta < 2P0.

Thus d_i=O_R(P0+1), and P_i=O_R(P0+1) uniformly for every actual arm. This uses no assumed relative bound on H*. Every proper x,y route begins by running through one of these arms and then follows the actual K to y, with no other old label internally. By (2), when all arms have bounded ratios, the maximum length of these **core continuations** divided by P0 diverges, for every y. The monster can no longer pay for divergent star prices with bounded-ratio arm bodies alone.

## 3. A long core continuation must terminate inside an actual two-contact piece

Fix y in L. In the actual K keep y as s, fold all other labels in L to one formal t, and append the marker st. All original ordinary vertices remain; the original proper minimum D>2 forbids duplicate ordinary incidences at the formal t. The graph is simple and 2-connected with the marker. Indeed each ordinary edge of the original K lies on a true proper path between other labels. If this path does not use y, connect y to its first ordinary hit and take the side containing that edge. This gives a true y-to-another-label path containing it. Consequently every ordinary vertex and edge survives in the actual s,t through core after folding. Connectivity after one vertex loss follows by using either tail of these paths to a surviving marker endpoint. Every s,t path avoiding the marker opens into a real y,z proper path for some z in L-{y}, of maximum price at most P0.

Use the genuine maximal two-contact pieces of [Mabel expander_cut_torso §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/0223c16d0f8f2c198509ddf2dc437da146c014e6/Research/Erdos64/work/mabel_ii/expansion/expander_cut_torso.md#3-an-actual-price-cap-inside-one-block): inclusion-maximal nonempty connected open regions U avoiding s,t, with exactly two exterior neighbors and **no t incidence**. They are disjoint and nonadjacent. Since no such U touches the folded t, its two boundary sites are the exact same two actual physical contacts in the original K; it contains no real old label. Every U is a genuine through piece. Choose one actual s,t path that visits it. This path crosses U once, through its two different contacts b,c. All genuine b,c passages within U can replace that part at the same fixed flanks. Thus for its proper extrema

    P_U <= P0,     P_U-d_U <= B.                            (3)

For the width, the chosen original y,z pair has adjusted extrema differing by at most H_yz<=B. The marker is never used in these paths.

We record the following endpoint version of the actual price cap in Mabel's §3. A simple s-to-v path in the marker-deleted ordinary block graph (delete t entirely), ending at a **retained** site v after the two-contact suppressions, has physical length at most 7P0. In its last nonbridge block the part from its first to its last retained site costs at most 5P0 by that cited price-cap theorem. The earlier full blocks, through the entering articulation c_0 of this last block, are a prefix extendible to t: the far side of the block chain after deleting c_0 must have an actual t neighbor by 2-connectivity of the augmented graph, and the prefix misses it. Hence that prefix costs at most P0. If c_0 itself is in a compressed piece, the segment from c_0 to the first retained point lies in a *complete* physical traversal of that piece from the preceding entry contact. The original path starts at the retained s and ends at the retained v, so it cannot make a second traversal of the same piece. Charge this extra segment by P0 from (3). If the last block is a bridge instead, its contribution is one edge, and the same conclusion follows. Empty prefix or empty projected segment is allowed. This is a physical path cap, via Locke's path-cover theorem in the cited torso proof; no formal edge contributes price or supplies a forbidden cycle.

Now take a simple actual continuation from y to an original joint v_i, missing all other old labels. If its price exceeds 7P0, then v_i lies in one of the genuine maximal U. Stop the path at its last retained vertex b preceding its terminal open tail. That prefix costs at most 7P0 by the retained-end result; the remaining tail stays in the actual U and ends at v_i, with b one of its two genuine contacts. A path may have traversed U once and then turned back into U at its other contact immediately before this terminal tail; we use the **last retained vertex**, not the first U visit. In particular an unbounded continuation divided by P0 has a terminal tail in one strict physical U of length much greater than P0, whereas every genuine full two-contact passage in that U has maximum at most P0 by (3).

## 4. Restore the degrees and transfer the unbounded same-pair ratio

For the U carrying such a terminal tail, restore all the original private x-arms whose distinct joint v_i lies inside U, retaining only the actual exterior contacts x,b,c. No invented link is included. This is a connected **actual full-star three-contact component** strictly smaller than the old owner: ordinary stars of U are all restored because its only missing ordinary stars in K were at those joints; all restored arm stars are full; the lone original q may remain. The original labels other than x are not in its ordinary interior. The b,c proper menu of the restored module (with x forbidden internally) is exactly its U menu: an excursion into one restored arm could not return to its same joint without repetition and cannot use the external x. Hence (3) is retained.

An actual proper x,b route uses one real U_i traversal and the reverse of the long b-to-v_i tail. They are disjoint except v_i and give maximum >>P0. The same joint v_i also lies on a real through b,c passage in U: take a genuine y,z through path visiting it and trim the U traversal. Either tail of that b,c path has price at most P0, giving actual x-to-b and x-to-c minima at most d_i+P0=O_R(P0+1). By the maximum-price triangle (1) in the new three-contact component, its x,c maximum is also >>P0, because the b,c maximum is at most P0. Thus both actual x-incident pairs in this **strict smaller full-star receiver** have diverging individual detour ratios. The low-through menu remains narrow and has the same fixed real exterior continuation to an original pair.

This is a strict physical migration of the unbounded star ratio: either an original x-arm already has unbounded ratio or the divergence lies in a new three-contact module with two controlled through poles and an actual arbitrarily long internal tail. It is not an unrestricted infinite-descent proof: the new contacts b,c are ordinary old-core sites and the original joint-access/positive signed bank guards have not automatically transferred to all three new pairs. Those must be verified before iterating. The result does not bound series-class length, and BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass973.js) and [receipt](check_pass973.txt) independently test the actual maximal piece partition, fixed-flank passage extension, terminal-tail convention (including multiple visits), and the maximum triangle on genuine small connected owners. The 7P0 cap uses the cited physical torso theorem; it is not a conclusion about the sampled finite fixtures.
