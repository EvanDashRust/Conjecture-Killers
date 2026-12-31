# The interior away from a macroscopic receiver is bare and bipartite

31 December 2026 UTC. Written extension of [dense receiver concentration](dense_receiver_concentration.md), in particular its last parity test, and [the whole-component bill](whole_component_bill.md). The other contacts of one private component can have unbounded degrees and their number need not be bounded. The parity statement is for **each chosen receiver and fixed orientation**. It uses the two true terminal faces of the linkage.

## 1. Data

Use the changed terminal path \(L=P+g+Q\) of [private stems](private_stem_cut.md). Orient both flanks from the absent marker e toward the real reserve g. Denote their initial sites by s on P and t on Q. Use H for the original cutoff in X, so the ordinary linkage count through \(H/2\) is \(o(H)\). The two flanks together have true reference cost at most \(H/128+o(H)\). Any new s,t terminal path in the opening lifts at a fixed exterior translation \(d\le H/8\), and only \(o(H)\) different X lengths of one prescribed parity \(\sigma\) are available through H. We always use these two tests separately: a linkage can have either pairing and an s,t passage can omit g.

Take a sparse set S of \(o(H)\) real logical vertices, with the marker and reserve ends included. In different components \(W_i\) off \(L\cup S\), take proper rungs through \(W_i\) from distinct \(x_i\in P-S\) to a fixed \(y\in Q\), numbering the components in increasing P order. All interior incidences of \(W_i\) go to \(W_i\) or to its contact set \(C_i\subseteq L\cup S\). The opening without e has the actual full stars at these interiors. Use \(\pi\) for physical prefix length on P or Q from its own initial site. The tips of e and g are disjoint. Assume there are \(\Omega(H)\) rungs.

Use a price \(p_i\le H/128\) on each rung such that
\[
                     \pi(x_i)+p_i,\quad \pi(x_i)-p_i             \tag{1}
\]
are separately injective. One can first pass to a linear list with these choices in the power or dense families of [the ordered selection](dense_receiver_concentration.md#2-choosing-the-ordered-records-at-the-cutoff), and for common bounded prices. Here the power bound is the same \(1/64\) of the **linkage** cutoff. Distinctness is within the chosen y group. By [the single-receiver parity test](dense_receiver_concentration.md#5-the-surviving-prices-at-one-receiver) we can discard \(o(H)\) indices and require
\[
             \pi(x_i)+p_i+\pi(y)+d\ \equiv\ 1-\sigma\pmod 2.    \tag{2}
\]
Indeed the actual s,t passage via the rung uses exactly the two prefixes and that rung, never g. Any prescribed-parity successes have different lengths by (1). Nothing here permits two rungs at y on one linkage.

In the application to [case 3](whole_component_bill.md#3-a-trichotomy-at-all-exterior-labels) the maximum \(b_i\) of **all** proper passages in \(W_i\) between different contacts is \(o(H)\) uniformly, and \(b_i\to\infty\). For the basic conclusion it is enough to impose \(b_i\le H/128\). No assertion about high-cost witnesses is needed.

## 2. An odd bypass would change many individual parities

Let n be the remaining list size. Use the central half of it, with at least \(n/4-O(1)\) earlier and later reference starts available. For clarity, all estimates below can use any fixed positive fractional buffers in the ranks. They apply simultaneously to every eligible passage, since a single violation already gives a linear contradiction through these buffers.

**Crossing to Q.** No central \(W_i\) sees any Q site z other than y. Otherwise take a fixed proper \(x_i,z\) passage of length at most \(H/128\). If z precedes y, then for any earlier \(x_j\) the actual linkage uses the P prefix to \(x_j\), its y rung and the Q suffix, together with the Q prefix to z, the chosen passage and the P suffix from \(x_i\). The unused gaps between these intervals include no point required twice. It has price a fixed constant plus \(\pi(x_j)+p_j\). If z follows y, use the later \(x_j\) instead, with the fixed passage from \(x_i\) to z and the y rung in the opposite direction. The price is a constant plus \(p_j-\pi(x_j)\). Both costs are below \(H/2\) and vary injectively by (1), impossible.

**Bypassing a P interval.** More generally, suppose a path R joins \(a<b\) on P, has no internal L site, costs at most \(H/16\), and avoids all but \(o(H)\) of the designated open rungs. Here order comparisons like \(a<b\) are along P. Suppose there are linearly many \(x_j>a\). Then
\[
                            |R|\equiv \pi(b)-\pi(a)\pmod2.      \tag{3}
\]
Use the P prefix to a, R, and the P interval from b to \(x_j\), **backwards** when \(a<x_j<b\), followed by that rung and the Q prefix back to t. Omit the at most one equality at b if desired. The two P parts have disjoint vertices because both b and \(x_j\) are strictly later than a. The cost in X is at most
\[
                      d+|P|+|Q|+H/16+H/128 < H.
\]
It has the opposite parity to (2) if (3) fails. On at least one of the two sides of b there are linearly many usable \(x_j\); their prices differ by (1), contradicting sparsity. An ordinary P edge with an independent odd change admits the same test with its other realization. In particular every proper \(x_i,z\) path with \(z\in P-\{x_i\}\) through a central \(W_i\) has this parity.

The interference condition in this test holds for **any one** simple logical passage internally missing L. Splitting it at S leaves at most \(1+|S|\) open pieces, each meeting interiors of at most one of the different \(W_i\). Each used whole slot can meet an open designated rung only in the corresponding component or at one of its logical contacts. A slot with both contacts in L cannot be a slot used by such a rung through its own open component. This proves the condition also for its chosen physical realization, counting coincident L tips separately. A general walk that repeatedly visits L is not covered.

**Off-L contacts.** For any off-L label z reached from different central components \(W_i,W_j\), choose arbitrary proper \(x_i,z\) and \(x_j,z\) passages in these two components, of lengths u and w. Together they give a P bypass at price at most \(H/64\) with one visit to the actual z. Equation (3) forces
\[
                       \pi(x_i)+u\equiv\pi(x_j)+w\pmod2 .       \tag{4}
\]
In particular all these passages have a parity prescribed by one bit at z. Delete every central component touching any off-L label which appears only in that component of the central list, at cost at most \(|S|=o(H)\). No iterative peeling is needed: (4) was established using the original central list, and its bit remains valid even if another witnessing component has just been discarded.

Consequently on a linear list of actual components, for each \(i\) and **every** \(z\in C_i-\{x_i,y\}\), all proper \(x_i,z\) passages have the same parity, namely
\[
                            \pi(x_i)+\psi(z)\pmod2,             \tag{5}
\]
where \(\psi(z)=\pi(z)\bmod2\) at a P contact and (4) supplies the bit at every other contact. There is only one Q contact, namely y. All versions use the actual labels. There is no passage through two copies of a common receiving vertex.

## 3. Every edge except the slots to y

In the logical graph keep \(W_i\) and \(x_i\) with all their internal edges and the edges between them. Add a new point q adjacent to \(x_i\) and to each site of \(W_i\) with a contact other than \(x_i,y\). For each latter edge remember every eligible actual contact at its base. This simple graph is 2-connected.

Indeed there is at least one such further contact by 3-connectivity of the completion. Removing q or \(x_i\) leaves a connected graph by connectivity of \(W_i\). After removing an interior site w, every remaining component of \(W_i-w\) reaches a contact other than y. Otherwise the original completion would disconnect on removal of w and y. The surviving components therefore reach \(x_i\) or q and the edge joining those two stays present. This argument never uses an actual edge at the new q.

Every real edge of this graph lies on a simple cycle with \(x_iq\), by the common-cycle property of 2-connected graphs. Opening the cycle and interpreting its last incidence into q at an actual contact z gives a proper \(x_i,z\) passage with \(z\ne y\). A designated contact edge itself can be included by using its q edge and the corresponding actual label in the same way. This covers **all** edges inside \(W_i\) and from it to any contact other than y. The passage admits the full prices of every slot used in it. A nonbare slot would give a unit change by [ordinary unit changes](spare_unit.md) and the genuine chain calculation, contrary to (5). Hence all these edges are bare.

Moreover \(W_i+x_i\) is bipartite. From \(x_i,q\) take disjoint links to different sites of any cycle in \(W_i+x_i\), allowing a trivial link at \(x_i\). Use the two arcs in turn and the same actual last incidence in place of q. This gives two proper passages in (5), so the cycle is even. The links stop at first hits, and neither uses the artificial edge \(x_iq\). The bipartite coloring of \(W_i+x_i\) starting with \(\pi(x_i)\bmod2\) extends to all the contacts except y with exactly the bits in (5), because the final incident edge can be appended to a simple path from \(x_i\) to its base. Thus this is a common coloring even at contacts shared by components.

After the fixed exterior translation, the parity restriction within the y slots at the true site y is explicit. Set
\[
                         \chi=\sigma-d-\pi(y)\pmod2.
\]
A slot at a base w of color \(\psi_i(w)\) used after an arbitrary \(x_i,w\) approach in the bare component produces the prescribed parity in X precisely at its prices of parity \(\chi-\psi_i(w)\). This does not impose a uniform parity on the entire y slot.
