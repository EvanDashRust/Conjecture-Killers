# An expander with few low sites must lose its long paths cheaply

## Statement

Let R be a sufficiently large integer. Put \(L=\lceil\log_2(2n)\rceil\). Let J be a simple, undirected, dyadic-free n-vertex graph, with
\[
 R^{2000}\le n,\qquad L\le R,\qquad
 |N_J(S)\setminus S|\ge |S|/R^2\quad(1\le |S|\le n/2).
\]
Let d count its vertices below degree three. Assume every nonempty finite simple graph of order at most \(2000R^2\), minimum degree two and at most one bivalent has a simple dyadic. This last comparison is automatic below an actual one-defect minimum N when \(2000R^2<N\). It is not a verified table of small orders.

There exists \(Z_*\subseteq V(J)\) such that
\[
            |Z_*|\le d+R^{600},\qquad
       \text{every simple path in } J-Z_* \text{ has fewer than } R^5 \text{ edges}.
\]

There is a more useful version for comparison with small subsets. In **some** constructed frame \(E=J-Q\) with \(|Q|\le R^{500}\) and a simple 3-connected skeleton T as below, delete from T at most \(R^{550}\) **anchors** and at most \(d+O(R^{500})\) **links**. All remaining simple skeleton paths have fewer than \(100B\) edges, where \(B=10R^2+10\). Each explicitly deleted link, excluding links lost just by removal of anchors, has a separate nonempty expansion interior of order at most B containing a damaged site. The proof is written, with the finite collision calculation and dependencies of [fresh core closure](fresh_core_closure.md). No new Lean verification. It does not require J to be cubic, high-girth, an induced minimum or an inclusion-minimal core.

## 1. Expansion gives a real skeleton

We use the [routing proof](core_routing.md) with R in place of its logarithmic budget parameter. The following details specify why its estimates extend. Pruning after any deletion of size \(R^a\) with \(a\le 510\) loses at most another \(O(R^{a+2})\) sites, leaving half the initial expansion, also when starting with a constant multiple of \(1/R^2\). The union argument of [incidence cores](incidence_core.md) applies since \(R^{a+4}=o(n)\). Diameter is \(O(R^2 L)=O(R^3)\). Use \(R^{110}\) reserve trees of size \(R^{200}\) from \(R^{240}\) candidates. Conditional sampling as in core routing loses at most \(O(R^{112})\) candidates in a given position, so the union bound still works. Extra forbidden sites up to \(R^{130}\) cost \(O(R^{132})\) after pruning. From a specified reserve one can approach all but \(O(R^{312})\) sites at cost \(O(R^3)\) avoiding the other reserves and forbidden sites.

Delete all reserves and the previous supports and prune as there. The remaining E has vertex expansion at least \(1/(2R^2)\), and \(Q=V(J)-V(E)\) has order \(O(R^{312})\), well below \(R^{500}\). No degree restriction at Q. Any side of order at most half of E with at most two external neighbors in E has at most \(4R^2\) sites.

Use the block and SPQR centroids with vertex weights counted once as in the incidence note. Here there is a direct size bound. A cut-vertex centroid is impossible. Its branches individually have at most \(4R^2\) sites and one can accumulate them to just over a quarter of E, with boundary one. At a block centroid all branches at any one block vertex together have at most \(4R^2\) sites, since otherwise a union just exceeding this bound still fits below half. Thus the central block is large and 2-connected. At its SPQR centroid every off-skeleton interior with its attachments has at most \(4R^2\) sites, since it has at most half the weight of E and two outside neighbors. A parallel centroid fails by accumulating those interiors, and a polygon centroid by taking a consecutive stretch with order between a quarter and half of E. For the latter, both individual vertex masses and individual edge interiors are at most \(4R^2+1\), and we can stop at a gap just before an omitted vertex. A real edge alone cannot be central.

We obtain a simple 3-connected T. Its links expand to two-terminal slots, with disjoint interiors including attachments at their internal sites. A component attached just to a skeleton vertex is separate. Both a whole slot including its two roots, and all the extra components together at any one anchor, have size at most B. Every slot passage is physical and contains no other anchor. Even the crude \(|V(E)|\le B(|T|+|T|^2)\) gives \(|T|>R^{900}\). The enlargement argument of the incidence note gives T expansion \(\Omega(R^{-2})\) regardless of how many anchors there are. In particular fresh tails can reach distinct T anchors even after avoiding a polynomial number of supports within the stated budget.

## 2. When a path certificate is unavailable

Mark in E every site below degree three in J and every site with at least two neighbors in Q. The second set has order \(O(|Q|)\), by assigning such a site to a pair of its neighbors. Parallel pairs give squares and a simple logical dyadic gives a physical dyadic of double length. Use the [hereditary sparsity bound](many_hubs.md). Declare bad just the T links with a mark in their interior including attached components. There are at most \(d+O(R^{500})\), and no root condition on other links.

In T using only the remaining links, greedily pack vertex-disjoint paths of exactly \(100B\) links. If a maximal packing uses at most \(R^{550}\) anchors, its anchors and the bad links give the announced frame. To get \(Z_*\), also remove Q and one anchor per bad link. Any remaining simple J path visits the surviving anchors in a simple sequence, using one good slot between successive anchors. An interior of a broken link cannot offer a transition between two surviving anchors. At the two ends one can additionally traverse at most one private piece per end. With no anchor the path stays in one piece. The length is at most \((100B+3)B<R^5\) for sufficiently large R, and the size bound follows.

Otherwise take such disjoint paths using more than \(R^{550}\) anchors. Fold the label ends at Q to a single vertex separately on **each path**, using the slots, internal attachments and label edges from all slot interiors, no other edges. These folds are simple. A failed fold produces a power path between distinct Q vertices because J is dyadic-free. The witnesses are disjoint outside Q, including at the anchors. At each power price the [projection test](folded_spacers.md) bounds their count by \(O(|Q|)\), and there are at most L prices. Thus \(O(R^{501})\) paths fail. The remaining paths still use at least \(R^{550}/2\) anchors. In particular a matching of their links of order at least \(R^{550}/6\) is available, with each slot individually foldable. This step needs simultaneous folding within a path, never between paths.

## 3. The modulus and the physical correction

Suppose the frame conclusion never occurs in the construction. Offer every nonzero absolute turn change on a lifted cycle of physical length at most \(R^8\), exactly as in [fresh core closure](fresh_core_closure.md). All estimates there on short flows and linkages carry over. In particular, an unused expander after removing \(O(R^b)\) flow and exception sites misses \(O(R^{b+2})\) sites, so one can shortcut a residual path to \(O(R^{b+2}+R^3)\) as in [core routing](core_routing.md). Three augmentations starting at \(R^8\) cost \(O(R^{14})\) sites. A short theta uses \(O(R^5)\) skeleton links and \(O(R^7)\) actual edges. No rank assumption is made on three prespecified contacts in a slot. On a lifted cycle the three distinct contacts are supplied by the disjoint stem linkage itself.

If H divides all current offers, it divides all these cycle lengths by the sum of signed turns. The theta argument gives \(H\mid 2s\) for every through price s on each link and equality of the residues on that link. The breadth-first tree potential gives \(s\equiv \phi(u)+\phi(v)\pmod H\) with \(2\phi=0\), using physical fundamental cycles of length \(O(R^5)\). There is always at least one positive offer. Now apply [long folded paths](long_folded_path.md) on a surviving path of section 2. It gives
\[
                   H/\gcd(H,2)<100,\qquad H<200 .
\]
The slot test \(100B+100\le2000R^2\) holds. A bound of order B here would not suffice for the later padding estimate.

If H has an odd factor bigger than one, apply [nested power spokes](nested_power_spokes.md) **individually** to the matching slots on the surviving paths. We do not classify the slot graphs. Orient each and choose its passage and spoke, recording only
\[
         (\phi(x),\phi(y),\ |P|,\ i,\ a,\ q),
\]
where i is the position on the passage, a the power price of the spoke with \(2a\ge2^{v_2(H)}\), and q its actual final label in Q. There are \(O(B^3|Q|)=O(R^{506})\) possibilities. Thus there are more than \(R^{40}\) matched occurrences of one record. The matching makes the physical slots disjoint, including both root pairs. Using the prefix in one and suffix in another, joined by the two spokes through q, gives the same length \(|P|+2a\) as in the identical-copy proof. No graph isomorphism is required.

Choose the first occurrence e and protect \(R^4\) fans to disjoint target pairs in T minus e as in fresh core closure. Each fan costs \(O(R^5)\) anchors by the two augmentations. The second occurrence f can avoid them all. The small pieces of \(T-e-f\) separated by one site have order \(O(R^2)\), so the protected pole belongs to the large block. The ordinary anchor route there uses \(O(R^5)\) physical edges, the stem linkage \(O(R^{14})\). The disjointness argument in section 2 of fresh core closure applies with the matching occurrences and the recorded prefixes. It gives one actual correction with signed increase congruent to \(2a\) modulo H, using the extra site q only in the special option.

## 4. Forcing the frame

For clarity the budgets in [the assembly](fresh_core_closure.md) can now be used unchanged with R in place of its logarithm. At each step first check for the frame in section 2. Otherwise take an available offer with historical count below \(R^{52}\), if any, costing at most \(R^{60}\) selections in total. If none, use H the gcd of the frequent changes and make the correction of section 3 unless H is a power of two. End on that case or at \(R^2\) corrections. The final gcd divides all earlier ready gcds and remains below 200. All records cost \(O(R^{14})\) each outside the reserves, and each uses a bounded number of fresh reserves. Each exceptional q can conflict with at most one ordinary support. Drop affected ordinary offers, thin the correction conflict graph and keep one residue as in section 3 of the assembly. There are still enough corrections for all terminal pairs in the non-power case. Only one of them is activated.

At least \(R^{40}\) independent groups giving exactly \(+H\) are available by the short signed sum there. Use \(20H\) terminal trees and \(h=6H\) selected by the [zero-sum turn lemma](turn_zero_sum.md), or the bounded Ramsey version. With \(D=R^{28}\), choose a power of two in the required residue between \(2D^3\) and \(C D^3\) with C absolute since \(H<200\). Give each pair route \(100hD\) groups, with signed bases fixed and a correction in its ordinary setting if needed. The initial cost \(O(DR^{22})\) is \(o(D^3)\). Pad each to between \(p/h-30D\) and \(p/h-28D\). The connection and turn cost is \(O(R^3)\) per step. This needs \(O(D^3)\) reserves and \(O(D^3 R^3)\) extra nonreserve sites overall, within \(R^{110}\) and \(R^{130}\). Choose the cyclic order with zero residue. The single correction if required leaves a positive multiple of H below \(31hD\) to be filled by the groups. Exactly as in the assembly, the actual cycle is simple because only its consecutive route ends meet inside distinct terminal trees and all used supports outside are private. This contradicts the hypothesis on J.

Consequently a frame of section 2 must have occurred. The special vertex uses, the folded tests and the hypothetical cycles in comparison graphs serve only to force that alternative. Neither \(Z_*\) nor the link deletions in the conclusion are asserted to preserve minimum degree.
