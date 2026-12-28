# Counting the real exit directions after two refinements

Continue [the two refinements](two_level_gates.md). Use the constants
\[
 R=10^9,\quad n=12R+30,\quad F=6 C_n n,\qquad
                    A=10^9 R F^R ,
\]
with \(C_n\) of [priced light bridges](priced_light_bridges.md#statement). Fix any \(D\ge L\) with \(G>AD\), and write \(K=(2R+2)D\). Thus \(G>10^6 K\). This proof keeps the same threshold D through all three levels.

In the resulting construction let \(T_i\) count occurrences of real contacts at level i before deleting any blocks at that level. Let \(B_i\) count **all real exits**, with multiplicity by block, of those genuine central blocks at level i having a pair of real exits at intrinsic distance greater than D. Write \(B=B_0+B_1+B_2\). We prove
\[
             B>0,\qquad T_0+T_1+T_2\le 35000000\, B .           \tag{1}
\]
Thus the count concerns the given construction. There is no demand that the arities be comparable across levels or bounded above. Real exits are on the contact subtree spanned by actual contacts of a single region. The additional formal leaves described in the gate proof are **never** used in B.

## The depth cuts and their cost

Let \(p_i\) count formal leaves, \(p_0=0\). Every tree has at least two real contact leaves. Each additional boundary site in an open region is used once, regardless of how many incidences were lost at that site.

The sum of the degrees of block nodes in all the alternating trees at that level is at most \(20(T_i+p_i)\). Indeed with t leaves including the formal ones, all nodes of degree at least three have total degree at most \(3(t-2)\). A kept degree-two site is at a central-block incidence or carries a formal leaf, so there are at most \(3(t-2)+t\) such sites. Including leaves and branching sites gives at most \(6t\) site nodes, treating formal leaves separately. The incidence identity counting degree minus one over block nodes now bounds their total degree by twice the number of kept sites, since each block node has degree at least two. The attached formal leaves add no block nodes.

Root each tree at a real contact. Give block nodes levels by counting block nodes from the root through the node. Delete a common residue class modulo R minimizing total block degree. Also delete every genuine central block contributing to \(B_i\), and every augmented central block with just two real directions. Every block node is on the real subtree. Each nonreal direction hanging from that subtree needs at least one formal leaf, and these hanging directions are disjoint. Thus the added degrees of the latter two deletion types are at most \(B_i+3p_i\), since a central node having just two real directions consumes at least one formal leaf and the remaining incidences beyond the real counts are paid once. We use the relaxed bound on total degree deleted
\[
                          e_i\le 20(T_i+p_i)/R+4p_i+B_i .
\]
Each residual path uses at most \(2R+1\) block nodes by splitting at its least common ancestor. Removing the block nodes increases the number of components by at most \(e_i\), counting isolated site nodes. At levels zero and one trim each surviving piece to the subtree spanning its real leaves if at least two survive. Retain actual central blocks for the remaining block nodes. Keep the chamber base throughout.

The new marks needed at this level are at most \(5(e_i+p_i)\), including the inherited marks in its open regions. A deleted block costs at most one mark per surviving incident site. A discarded branch of a retained subtree attaches at a single node. Mark that site if a site node, or the corresponding real incidence vertex inside the retained central block if a block node. A discarded branch must contain a formal leaf or a site formerly adjacent to a deleted node, since it contains no real leaf. These charges can use distinct witnesses in different discarded branches. A discarded component with just one real leaf similarly pays for marking that leaf from a lost incidence or a formal leaf, since the original tree had at least two real leaves. Retain previous boundary marks at all surviving sites. These rules account also for an originally shared site of successive central blocks. For the next level, only marked sites retained inside an active central block off its low hull matter as new boundary labels. No such site is counted for two different active central blocks. If both kept, their common incidence lies in both hulls. Thus
\[
                         p_{i+1}\le5(e_i+p_i).
\]

At level two [the three-interval test](two_level_gates.md#why-there-cannot-be-a-third-shallow-passage) precludes two real leaves in a surviving piece. Hence
\[
                T_2\le T_2/2+e_2,\qquad T_2\le9p_2+3B_2 .
\]
Discard all level-two exterior regions, marking their real contacts at cost at most \(T_2\). Put \(T=T_0+T_1>0\) and \(U=T/R+B\). The displayed inequalities give
\[
 \begin{split}
           e_0&\le20U,\quad p_1\le100U,\quad
           e_1\le421U,\quad p_2\le2605U,\\
           T_2&\le23500U .
 \end{split}
\]

## The two-scale deletion and the light graph

Keep each nonbare chain on the trimmed trees of levels zero and one as an edge with its true interval \([\ell,2\ell+1]\). Put \(D_j=1000K F^j\) for \(0\le j\le R\). Choose one band \((D_j,D_{j+1}]\) of widths in which the count of chain ends is least. Delete those chains, and mark both ends, paying \(e_s\le20(T+p_1)/R\le21U\) by the block-incidence estimate. Keep the lower and upper endpoint prices on every smaller chain. Call the chains of width greater than \(D_{j+1}\) links, their total number m and the resulting graph H. Mark the original s,t as well. Thus
\[
                           z\le 2+5(e_0+p_0)+5(e_1+p_1)+T_2+e_s\le 2+27000U.
\]
Any extra marks besides s,t were paid by the displayed finite integer counts, including where the same site was charged twice. Retain each low hull and the entire original base. A chamber is attached to its parent along its base sites. All unit pieces are real, and all selected chain interiors are disjoint. All circuit tests therefore lift at the chosen prices.

Deleting all links for the light graph leaves, in each individual tree, pieces of tree path length at most \(2R+1\) block nodes. In this assertion a central block has been replaced by its connected low hull. Its retained incidence sites are accessible and all lie in that hull. A light passage through a hull has shortest cost at most \(2H_1\le D_j\). A small chain costs at most \(D_j\) at the lower price. A tree piece cannot contain two distinct real leaves. Otherwise the tree route using these choices, split if necessary at consecutive contacts, would give a proper passage of length at most \((2R+1)D_j<G/3\). This assertion applies first at level one, then at level zero, since each light attachment from level one meets its base at most once. It also holds if two different pieces reach the same physical contact. Within the piece the leaves stand for distinct contacts.

At each of the first two levels the number of retained links plus the number of chains deleted by the width cut is at least \(T_i/2-e_i\). Indeed after the depth cut the real leaves are still all present across at most \(T_i/2+e_i\) pieces. A piece with u real leaves requires at least \(u-1\) chain deletions to separate them. Trimming never removed any of the paths between them, and a chain deletion increases the number of pieces by at most one. Hence
\[
                         m\ge T/2-e_0-e_1-e_s\ge T/2-500U.
\]

Every small nonbare edge is a bridge of the light graph, since within each tree its opposite sides can have at most one total attachment to the base. Every light nonbridge block is a genuine unit subgraph. For the diameter take \(\Delta=n D_j\). From any site in a tree piece to its contact, or between any two sites there, charge at most \((2R+3)D_j\), allowing the first and last blocks to contain the given sites. Connect pieces via a base of diameter at most \(D_j\). There are at most two tree levels at each end, giving the asserted bound. This also bounds the small bridges' upper prices.

After contracting light components, a level-one tree with its base identified meets the rest only at the contracted base vertex (or is detached from it). Its simple paths have at most \(4R+8\) vertices, since before the base identification each contracted tree has paths of at most \(2R+1\) edges and a simple path can visit the base vertex only once. This uses the graph **within the original tree**, before identifying repeated contact names from different trees. The same applies at level zero. A simple projected path can use the level-zero portion and at most two attached level-one portions, one at each end. This gives the claimed bound n. All surviving link widths exceed \(6C_n\Delta\).


## Cuts after the refinements

For topology form P from X by collapsing precisely the private chain pieces represented as edges in H, leaving everything else physical. Their interiors are disjoint and meet the rest just at their ends. P is simple. An edge parallel to a nonbare chain or two such chains on the same pair would give a dyadic by the positive excess and the independent two-passage test. P is 2-connected by projection after a vertex deletion. Likewise a central block with child chains compressed stays 2-connected, since all of its distinct incidence sites are kept there, including inherited boundary sites by the formal-leaf rule. If S has only two vertices there could be only two-contact regions and the full one-chain passage would be parallel to st, already impossible.

Every unmarked vertex of H retains all incidences of P. Its degree is at least three. At an endpoint of a collapsed chain an ordinary branching site retains at least three directions and a site incident with a central block has two edges in that block alone. A nonterminal S site has two base edges. At a child base site, a leaf in that base must be an accessible parent exit by the witness property, so it has an outside direction as well as the base and chain edges. Formal-leaf sites carry marks. In particular a retained site in a child base with no incident chain has either all its original incidences or a mark. For the size-two case, any nontrivial collapsed chain has a true passage with an interior site. Thus any parallel-edge test with an ordinary edge has physical minimum at least three.

Take an inclusion-minimal unmarked shore J in a component of H of a cut of size at most two separating link ends, if such a shore exists. Its boundary is the same in P, hence of size two, with connected shores by bridgelessness.

* If S meets both sides, both crossing edges belong to S. A single crossing core edge would be a bridge separating s,t by the witness property. Hence each original region stays entirely on its own side with all its contacts.
* Otherwise J avoids S and lies within a single exterior region. If no top-level central block has internal crossing edges, J cannot contain a link end. Each top-level chain end off S has three edge-disjoint approaches to S, using three tree directions or a fan in an adjacent central block followed into two other directions as in [central diameter](central_diameter.md#why-the-two-edge-cuts-separate-the-marks). A child link end would bring the whole enclosing central block into J. Its three distinct exit directions reach S by edge-disjoint routes outside the block, also impossible.
* Therefore in this latter case both crossing edges lie in the same top-level central block B by its 2-connectivity. Every original exit of B reaches S outside B, so no such exit belongs to J. Hence J is contained in B. Its link end must be from a level-one tree off \(S_B\). If the crossing edges miss \(S_B\) internally, J avoids the connected \(S_B\), whose accessible exits are all outside J. A retained child chain end off \(S_B\) has three edge-disjoint routes to real contacts or inherited boundary sites, by the same tree and fan argument. At a formal leaf stop at its real site, which is outside J since it was an original exit of B. A site itself carrying a formal leaf is already excluded. There would be three crossings. Just one crossing edge in \(S_B\) is also impossible, as all witnesses there have both ends outside J. Thus both are in \(S_B\).

In all cases there is a base S or \(S_B\) containing both boundary edges. The shore contains whole attached regions. Its two inside attachments are distinct. A single attachment would be an articulation of P unless J were one bivalent site, impossible. Every inside site and edge of the base lies on a path between these attachments of length at most L or \(H_0\), by restricting its witness. Its restricted diameter is bounded by the same number, taking the cheaper of the combined costs via the two common ends.

The shore contains a link end, hence an entire region and a link on a circuit in J. Indeed extend a transit through this link to a path between two contacts in the region. For a child link in a top-level central block first use a transit through that link within the block by 2-connectivity. There are no discarded parts attached within J, since it is unmarked. If the base is \(S_B\), no inherited boundary site of B is in J. Thus the tree directions of a whole region lead to actual contacts. Use a consecutive-contact segment containing the link if required and close it through the connected restricted base.

The light and quotient bounds just proved hold within J by the same tree argument with that restricted base. This is important since an unrestricted shortest path could have used the other shore. The blocks of J form a chain between the attachments by 2-connectivity of P. Choose a nonbridge block containing a link, and mark its two chain ends. Every other site retains full degree. A cut separating link ends in this block and having a side missing both chain ends would, by adjoining the corresponding hanging branches of J to that side, give a smaller unmarked shore in H, impossible. The light and projected bounds transfer from J to the block since external branches attach singly. The two-mark part of [priced light bridges](priced_light_bridges.md) now contradicts this block. This proves the required cut condition on H.

## End of the count

Apply [the priced bound](priced_light_bridges.md#statement) in each connected component with links. Since \(F=6 C_n n\), the surviving link width bound is the required one. We obtain
\[
             T/2-500U\le m\le596(2+27000U),\qquad
          (1/2-16092500/R)T\le1192+16092500B .
\]
If \(B=0\) then \(T<2500\). All deletion counts and extra marks vanish by the preceding integer bounds. There are no level-two regions and no inherited boundary sites. Every leaf is real, so no branch was pruned. Thus \(H=P\) is 2-connected with \(m>0\) and just the original two marks. This is impossible by the two-mark part of the priced bound.

Consequently \(B\ge3\), which gives \(T\le34000000B\). Adding \(T_2\le23500(T/R+B)\) proves (1).

For \(G>AL\) take \(D=\lceil G/A\rceil-1\). Then \(D\ge L\) and \(G>AD\). The count gives a pair of exit sites in a single genuine central block at intrinsic distance at least \(G/A\). Both directions reach actual contacts at the level in question. This is a conclusion in at most three levels of the physical construction. It does not give the same distances in a compressed skeleton or in an ancestor containing other routes.

The elementary scale and cost constants are only used to keep the hypotheses uniform across this finite argument. The [entry conditions](two_level_gates.md) still require an actual wide gap and the stated smaller-body comparisons. There is no proof here that every least counterexample supplies them or that a far pair forces a dyadic.

## Review and receipts

The [independent audit](two_level_audit.md) checks the disjoint flanks, inherited stars, use of projected terminals and the cut transfer. Its [hull checker](check_low_hull_audit.py) with [receipt](check_low_hull_audit.txt) enumerates disjoint flanks on small actual graphs and separately tests synthetic incidence-tree cuts. The [count checker](check_refined_exits.py) with [receipt](check_refined_exits.txt) verifies the numerical allowances including the arity term B and exercises the successive pair and triple arithmetic. These are tests of specific deductions. They are not a formal proof or a realization of the hypothetical graph.
