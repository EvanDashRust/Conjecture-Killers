# Pass 982 — Leviathan: every complementary ordinary pole ends at the common defect block

Pass 981 gives a true ordinary pole O_i after removing one expensive spoke V_i of the actual high hub x, with bivalent ports w_i and the genuine original defect q. We now use the original 2-connectivity of H and the disjoint actual spokes to locate x and every other spoke in that pole. Any earlier chain becomes a canonical private extension of the selected extreme receiver, with its real gate at a separating pair anchored at x.

## 1. Common terminal block despite different deleted spokes

Retain the exact hypotheses of Pass 981. Every complementary O_i has its true connected block chain from w_i to q. An off-chain attached component would have no low site except possibly its joint, since the only ordinary bivalents of O_i are its two terminals. Retaining that component and joint, pruning a possible true leaf, would give a strictly smaller admissible graph; hence there are no such components. Each nonbridge block has bivalent chain ends by the same strict-order comparison. This is the standard finite ordinary block-chain argument, not a new minimum assumption on O_i.

The actual x is not an articulation of O_i: deleting x from H leaves a connected graph, and the omitted V_i attaches after that deletion only at w_i, so it cannot connect two different components of O_i-x. Thus x lies in one genuine nonbridge block of O_i (it has residual degree at least three). Now take an articulation r on the w_i,q chain. The two sides toward w_i and q in O_i-r are different components. The true H-r is connected, and the only restored ordinary set V_i has its actual exits at x,w_i. Therefore x must lie on the **q side of every such articulation**. If it were r itself, H-r would also remain disconnected. It follows that the block containing x is exactly the final block at q. Write it B_i. This final block is nonbridge, since x is full and not an articulation. It is a genuine strict ordinary 2-connected body with two bivalent chain ports, including q.

Every different genuine spoke V_j is contained in this very block (including its actual w_j). To verify it, take the actual exterior x,w_j path supplied by Pass 980 along the old low hull and a true x-avoiding old core flank. This path misses the open interiors of **all** x-spokes at this rigid opening: an encounter with another slot's open interior would require visiting x or repeating its sole other exit. Hence it is in O_i and is also off V_j. Every true proper x,w_j traversal in V_j closes with it into a simple cycle in O_i through x. Every ordinary site of V_j lies on some such through traversal by its physical through completion. Since x is not an articulation, all these cycles, hence the entire V_j and w_j, belong to B_i.

In particular the pole obtained by deleting one high-ratio slot cannot store the other expensive spokes in its ordinary series chain away from q. They necessarily lie in one true defect-terminal block containing the actual common x.

## 2. Canonical exclusive branch at the first gate of that block

If w_i already lies in B_i there is no earlier chain. Otherwise let r_i be the actual first chain port of B_i toward w_i. In O_i-r_i the w_i-side component comprises exactly the preceding block chain with r_i omitted. It contains no q, no x and no other w_j or open V_j. Restoring V_i joins this component to x through the actual x incidence. Remove x and r_i in H; the component A_i containing w_i is precisely that preceding open chain plus V_i's open body, and w_i itself. Its two distinct genuine actual exterior contacts are x,r_i. Both are used; all its open sites retain their full original H stars and the original q is outside. The assertion follows directly from the component boundary in O_i-r_i: every restored edge not in O_i belongs to V_i and has exits exactly x,w_i. It is not a symbolic two-edge cut.

There is no further x incidence into A_i from its preceding chain: it would give an O_i edge between the two sides of the articulation. Consequently every actual proper x,r_i path in A_i traverses V_i from x to w_i and then the complete true chain to r_i. The two parts have private interiors and meet just at w_i. Write d_i,P_i for the original slot extrema and d'_i,P'_i for the actual preceding chain extrema, using its two true endpoint sites. Then

    min L(A_i)=d_i+d'_i,     max L(A_i)=P_i+P'_i.

The same equality holds for their whole actual menu sumsets. The cheap real exterior x,w_i path of price h_i from Pass 980 lies in O_i, so it must meet r_i. Its prefix gives a genuine exterior x,r_i path avoiding A_i, and its remaining tail costs at least d'_i. Thus

    exterior minimum of A_i <= h_i,     d'_i<=h_i=O(D).

In particular if the original high slot satisfies P_i/(d_i+D) tending to infinity, its canonical extension A_i retains an unbounded actual detour ratio. It is a genuine full two-contact receiver with a specified true gate, and not an abstract reassembly of independent menus. This extension can be larger than the original slot; it is used to localize the obstruction, **not** claimed to be a strictly decreasing step.

## 3. Different nontrivial canonical branches really are private

Work in the single actual connected graph H-x, rooted at the genuine q. Each nonempty A_i from §2 is a connected component of (H-x)-r_i away from q. Such rooted cut components are laminar or disjoint by the block-incidence tree (for equal gates use distinct components). If A_i contained A_j, it would contain w_j, which is impossible by §1. The reverse containment is also impossible. Thus all these actual open A_i are pairwise disjoint. Their gates cannot be ordinary sites in another A_j: the rooted component away from a gate inside A_j would itself be nested in A_j, contradicting the preceding conclusion. Gates may coincide, or one may equal another original slot endpoint that lies in the common defect block; no gate is promoted to a new ordinary arm site without checking this.

It follows that all the nontrivial extended branches have independent physical ordinary supports off the same hub x and their true gates. Any short connector between two different gates that avoids these open branches can close their two actual interval options through x, with exactly the same signed-price accounting as the private-arm separation. Distinct old endpoints need not give distinct gates. In the bounded-ratio extension case a repeated gate with two positive-excess intervals would immediately yield a forbidden cycle; the unbounded extension case remains the central obstruction.

## 4. Scope

This is an exact structural and exterior-cost localization using true minimum and actual host 2-connectivity, not the disputed quantitative path exponent. It shows that the giant hub's complementary ordinary poles are coupled by one common defect-terminal block requirement, and every intervening chain is literally tied to its own spoke and a separating pair {x,r_i}. No identification of different q blocks, equality of their menus or order comparison between two complements has been inferred. The next target is to use the common defect blocks rather than treating all outside slots as unrelated ordinary poles. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass982.js) and [receipt](check_pass982.txt) check actual articulation sides and the exclusive preceding-chain configuration in artificial hub-and-tail fixtures. They are finite layout controls, not a proof of true-minimum assumptions.
