# The physical union of all expanding cores has a supercubic charge per graph

2 January 2027 UTC. This is a separate simplification of [the simultaneous compact comparison](expander_joint_compact.md). It allows the cores to share arbitrarily many vertices and edges. The charged quantity is their **actual union**, counted once. The proof does not require a common choice of endpoint orientations in all the cores or geometry between distant cores.

**Shorter proof.** [The exact rank calculation](expander_front_rank.md) replaces §§4–6 and §8 below, improves the logarithmic factor, and needs no polynomial scale condition or strict intersection moment. The proofs here of §§1–3 and the shared-label interpretation in §7 are still used.

## 1. Statement

Take a simple 2-connected dyadic-free G on \(n\le2N\) vertices with at most one site below degree three. Use the strict numerical one-defect cutoff N. Fix positive constants \(\epsilon_0,c\). Take \(h\to\infty\), \(h\ge n^c\). Let \(\{X_i\}\) be any family of physical subgraphs of G, each of order \(h_i\ge h\) and expansion at least \(\epsilon_0\) internally. No bound on their internal damage is required. The core can be taken in the tested subgraph itself, without inserting further edges among its sites.

Take in each \(X_i\) the fixed central block \(B_i\) of [the universal prescribed returns](expander_universal_return.md#1-the-return-statement). Each has order at least a fixed positive multiple of \(h_i\), fixed positive expansion and an associated bounded modulus \(H_i\). Put
\[
       M=\left|\bigcup_i V(B_i)\right|,\quad
       L=\lceil\log_2(2h)\rceil,\quad
       r=\lfloor h/L^{200}\rfloor,\quad p=1/(1-\delta),\quad q=1+p>2 .
\]
Use the [connected quotient estimate](expander_quotient_support.md#1-the-support-bound) with [the guarded path and displacement inputs](radial_uniform_turn.md#1-parameters-and-statement) at \(0<\delta\le1/4\), the [fixed-modulus local test](block_ratio.md#1-result), and the [sub-half partition](expander_half.md#1-result). There is no need for the stronger signed estimate after deletion of labels. Then
\[
                   \boxed{\qquad M r^q\ll_{\epsilon_0,c} n L^p .\qquad}       \tag{1}
\]
The same bound holds if every \(B_i\) is replaced by the smaller set of its anchors. In particular t vertex-disjoint such graphs require \(n\gtrsim t h^{1+q}/L^{200q+p}\). Even for overlapping tests, one need only guarantee at least \(\Omega(t h)\) different physical sites among the retained blocks. A sufficient condition for disjoint open sets with label overlap is given in §7.

## 2. Cheap returns prohibit a bounded substitution

Put \(J_0=\bigcup_i B_i\), taking the actual union of the block edges. These blocks are not required to be induced in G. For \(j\ge0\), obtain \(J_{j+1}\) by adjoining **all** simple G cycles of length at most \(D=\lceil r L^4\rceil\) having a common edge with \(J_j\). All previously present edges and their sites are kept. Each component of every \(J_j\) has at least \(c_0 h\) sites for fixed positive \(c_0\). Every edge of \(J_j\) can be reached from an edge of some \(B_i\) by at most j of the short cycles, overlapping successively in edges. The proofs below use \(j\le C_0 L\) for any fixed \(C_0\), and the constants in intermediate assertions may depend on it.

Use a fixed integer s divisible by all possible \(H_i\), possible since they are bounded in terms of \(\epsilon_0\). We claim that no \(J_j\) in this range contains a connected open set U of bounded order with these properties.

* U is full, meaning every site of U has degree at least three with all its G incidences in \(J_j\).
* Its exterior consists of just two physical sites x,y. Between x,y with nonempty open part entirely in U, the actual prices in \(J_j\) give all residues modulo s.

The order bound on U can be any fixed constant, chosen before h grows. Consequently there is no assumption of favorable dependence on s. There are two cases.

**An original block meets U internally.** Suppose \(V(B_i)\cap U\ne\varnothing\). No anchor of its skeleton lies in U. Indeed deleting x,y leaves every surviving anchor connected to the giant in its working graph, and a site in U could not reach outside this bounded set after that deletion. Each site of \(B_i\) lies either at an anchor or on a genuine transit of an opening. Choose such a transit visiting U. Its anchors are outside U, so it uses both contacts x,y and crosses U once. All \(B_i\) sites in U belong to this same opening: any other such transit must also contain both x,y, and different openings with their poles share at most one site. Thus replacing the passage through U gives a bounded family of true paths between the two anchors, with all residues modulo \(H_i\). Their open parts meet \(B_i\) only in this opening. The single suppression and [the return statement](expander_universal_return.md#1-the-return-statement) contradict dyadic exclusion.

**U misses all original blocks.** Choose an edge incident with U and its chain back to a block edge f of some \(B_i\). Start on a simple cycle through f in \(B_i\) of length \(O(\log h_i)\). This exists since deleting one edge preserves connectivity of the block, with expansion still bounded below by a fixed constant using the one-neighbor bound on small sets and the old expansion minus one on larger sets. Move the designation along the chain always retaining f, by [the short marker substitution](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices). Each step adds at most D to the price. This yields **one simple cycle** through f visiting U. Its price is at most
\[
                   O(\log h_i)+jD
                       =o\left(h_i/\log^{130}(2h_i)\right).
\]
The cycle has at least two distinct \(B_i\) sites by f. The arc between consecutive \(B_i\) visits containing the traversal of U has distinct ends. All substitutions between x,y keep the other sites fixed and preserve its simplicity, since the rest of the cycle misses U. This gives all residues on an arc with open part off \(B_i\).

We recall how to extend its two different ends to **usable anchors**. Two anchors themselves need no work. Two sites internal to one opening admit disjoint approaches from its two poles by Menger in the through graph completed by its pole edge; the two approaches use neither the artificial edge nor any other opening. For one internal site and an anchor take the appropriate leg of a through passage, avoiding the named anchor if it is one pole. For two different openings take an admissible pair by [the two-link theorem](../two_links.md#1-a-finite-four-choice-theorem). Such approaches are private off the poles, and distinct starts are required. Each case has bounded additional price and the claimed giant property. The open part of the extended arc inside \(B_i\) lies in at most the two suppressed openings. Use the same two approaches for all variants. The universal return again gives a forbidden dyadic. This proof works even if the true altered arc uses sites of the working graph off its central block.

## 3. Many sites with an unused incidence

Write \(J=J_j,\ w=|V(J)|\). A frontier site here is one of J incident with a G edge missing from J, including a possible chord with both ends in J. There are at least \(c_1 w\) frontier sites for a fixed \(c_1>0\), uniformly for the stated rounds.

Indeed, mark these sites and the one possible G-low site. For strict order \(w<N\), apply the [fixed-modulus local test](block_ratio.md#1-result) at s to J. The open set supplied by that test can be taken of bounded order by the [one further mark argument](expander_cheap_residues.md#2-a-bounded-private-substitution). Namely choose a smallest such open U, restore just its two contacts and all its incident edges, and mark the two contacts and one site of U. If this small graph exceeded \(4A_s\) at the fixed coefficient of the test, a qualifying strictly smaller set inside U would keep its own exterior and passages, a contradiction. All stars in U were full. Hence by §2 the test can only give \(w\le A_s(2+\#\text{frontier})\). We have \(w\ge c_0 h\to\infty\).

When \(w\ge N\), \(w\ge n/2\). Use the [physical full-star partition](expander_half.md#1-result) on the original G at cap \(\lfloor n/8\rfloor\). It leaves a set Z of \(o(n)\) sites with all other components of order at most \(n/8\). Group these components by order into a bounded number of batches of order at most \(n/4\), for instance by greedy addition. For each batch use the restriction of J to it and all sites of \(Z\cap V(J)\). This has order at most \(n/4+o(n)<N\). Mark the same frontier and low sites and all the restored sites. Every unmarked occurrence has all its original stars and appears only in this batch. Any qualifying bounded substitution there is one in J. Summing the fixed bound gives the assertion since the extra marked occurrences cost \(o(w)\). The partition used here is independent of the compact-core result.

## 4. Distant returns at distinct sites

Suppose (1) fails, so \(n=o(M r^q/L^p)\) along a sequence. This implies \(n=o(w r^q/L^p)\) throughout. A proper J-ear uses an edge missing from J between two different J sites, or has its two different ends in J and its nonempty open part off \(V(J)\). Call a frontier site distant if **none** of its omitted incidences begins a proper J-ear of length at most r. There are \(o(w)\) distant sites.

At each such site v take the binary functional on the actual cycle space of G counting the **whole list** of omitted incidences there. This functional is nonzero: join a neighbor on a retained J edge to a neighbor on a missing edge in \(G-v\) and restore the two edges. Moreover every witnessing simple cycle uses one edge of each kind at v. Follow it from v along its missing edge until the next J site. Such a site occurs before closing, since the other cycle edge at v is a retained J edge with a different neighbor in J. Thus a proper J-ear is obtained and it must cost more than r. The first \(\lfloor r/3\rfloor\) steps of the resulting paths are disjoint for different distant sites, even if the complete witnesses overlap elsewhere. A common site would give a proper J-ear of length at most \(2\lfloor r/3\rfloor\), by joining the two prefixes and erasing loops off J.

Project onto the image of all the k functionals. The dimension may be smaller than k. The [connected representative bound](expander_quotient_support.md#1-the-support-bound) with [the uniform convention](radial_uniform_turn.md#1-parameters-and-statement) provides a representative with cyclic edge count at most
\[
                   C\{1+n^{1/q}(k\ln(2+n/k))^{p/q}\},
\]
by monotonicity in the rank, when \(k>0\). Each functional has some witnessing simple cycle inside this representative by surjectivity and decomposition into cycles. The disjoint initial portions therefore imply
\[
                   kr\ll 1+n^{1/q}(k\ln(2+n/k))^{p/q}.
\]
If \(k=\Omega(w)\) then \(n/k=O(r^q)\) on the contrary sequence, so \(\ln(2+n/k)=O(L)\) and \(n\gtrsim w r^q/L^p\), impossible.

This step requires testing **every** missing incidence before classifying v. A single remote edge at v could have a short return to the very same site through a different missing incidence, which would not pay the desired physical distance. The parity above counts both and cannot be witnessed by such a return. No edge of G was removed in the rank or volume comparison.

## 5. Short unserved contacts

Partition J into disjoint connected sets of intrinsic diameter at most \(2r\), with the number b of sets satisfying \(b=O(w/r)\). Use a maximal family of centers at mutual J distance above r within each component. Their radius-\(\lfloor r/2\rfloor\) balls are disjoint and each has at least \(\lfloor r/2\rfloor\) sites by the component-order bound. The nearest-center cells have the stated diameter with a consistent shortest-path forest. No cut bill or omission of contacts between cells is required.

At each remaining frontier site take a short proper ear as in §4. If its first edge does not belong to \(J_{j+1}\), call this start unserved. We claim there are only \(O(b)\) such starts. Indeed the two ends of a witness cannot be in the same cell, since then its closure through a shortest cell path would be a simple cycle costing at most \(3r<D\), with an old edge and the selected first edge. A chord is never an old edge. The following argument keeps a constant fraction of starts and pays them by the cells.

Use the [disjoint ball selection](expander_growing_cycle.md#4-few-nonlocal-contacts) outside J on the nonempty interiors of the chosen witnesses. Take one root per witness with multiplicity. In the remaining graph around an occupied root find \(1\le i\le4\lceil\log_2(2n)\rceil\) where the root count at radius \((i+1)r\) is at most twice that at radius \((i-1)r\), by doubling. Keep the paths rooted in the smaller ball, remove all meeting the middle ball of radius \(ir\) and set that connected middle ball aside. The removed roots are counted in the larger ball, and all retained interiors lie inside the middle one. Repeat. Chords are their own private groups, keeping one orientation if repeated. Within each group any two retained starts at different J sites can be joined through the group with both prescribed first edges and at cost \(O(r\log(2n))\). Indeed connect their two inward neighbors by a simple path in the group. Two starts in one cell in this group would already give a cycle as above, so at most one is present per cell.

For groups assigned at least two retained starts consider the simple bipartite graph of cells and such groups, with an edge for each start. An incidence cycle on at most \(40\lceil\log_2(2n)\rceil\) vertices would join the two chosen starts in each cell along an old path in that cell, and the two indicated contacts of each group privately. All cell turns have positive length by distinct starts. Thus it gives a simple cycle with an old edge and the selected first edges, of price
\[
                         O(r\log^2(2n))<D.
\]
This contradicts the selection of unserved sites. Thus there are \(O(b)\) such starts by the [entropy girth estimate](basis_moment.md#3-localizing-the-girth-estimate), since group nodes have degree at least two. More explicitly, the number of nodes with incidences is below \(2n\), and after pruning vertices of degree below two the average degree is below 2.4 at this girth, so even initially edges are at most 1.2 times nodes. This absorbs the number of group nodes.

For the remaining single-start groups take the original indicated outside target. Keep a two-color sublist of at least a quarter of the directed edges going from cells of the first color to cells of the other. A cycle through at most \(20\lceil\log_2(2n)\rceil\) cells in this multigraph is again impossible. At a second-color turn equal targets mean a trivial passage; at every first-color turn the two selected starts are different. A parallel pair therefore also gives a genuine simple cycle with an old edge. The ordinary girth estimate gives \(O(b)\) such starts, as required.

## 6. Finishing the growth comparison

By §§3–5 at least \(c_1 w/2\) sites of J receive a chosen new edge in the next round, for large h on the contrary sequence. The implied constants of the frontier estimate are fixed by the bounded local tests and are independent of the proposed number of rounds \(C_0 L\). Only the threshold on h in the price comparison needs to increase with \(C_0\). A new edge pays at most twice. Also any subgraph on w sites has at most \(O(w)\) edges, by [the hereditary bound](robust_rank.md#2-long-basis-members-after-deletion). Thus
\[
                     |E(J_{j+1})|\ge(1+c_2)|E(J_j)|
\]
for a fixed positive \(c_2\). The initial edge count is at least M since every site of \(J_0\) lies in a 2-connected block. The final bound is \(O(n)\). Taking \(C_0\) sufficiently large, the ratio \(n/M\le r^q\) contradicts this growth. This proves (1). All the cycles used to advance the arithmetic marker have actually been short. No price estimate is imposed on the closed paths of a quotient graph.

## 7. Consequences with shared labels

For each i let \(U_i\) be an actual open set with the \(U_i\) pairwise disjoint, and suppose \(X_i\) lies in \(U_i\cup A_i\), \(A_i=\partial_G U_i\). It need not contain all those sites. No order or boundary comparison among the \(U_i\) is imposed. If the \(X_i\) use no edges with both ends in \(A_i\), then
\[
           \boxed{\qquad \sum_i h_i\ll_{\epsilon_0,c}
                                n L^{200q+p}/h^q .\qquad}         \tag{2}
\]
Indeed each \(B_i\) has order \(\Omega(h_i)\) and a fixed expansion lower bound. Since its sites in \(A_i\) are independent within that graph, at least \(\Omega(h_i)\) of its sites belong to \(U_i\). To see this if the independent set contains at least half, apply expansion to a subset of size \(\lfloor|B_i|/2\rfloor\). These private sites are disjoint, giving the bound by (1).

The same conclusion holds for **arbitrary** induced choices on these closures when G is also edge-minimal at its minimum order (with its required degrees). In fact all vertices of degree above three are independent, since an edge between them could be deleted. Thus \(\Omega(h_i)\) sites in \(B_i\) belong to \(U_i\) or have degree at most three in G. A vertex of degree at most three can occur on at most three of the actual exterior lists, because its different appearances require different neighbors in disjoint open sets. It occurs privately at most once. These sites therefore also give the required union bound. Alternatively use the first proof on an edge-minimal subgraph when the internal expansions are known there.

The [width-carrier extraction](expander_width_carrier.md#6-a-constant-expansion-region-in-the-concentrated-case) immediately extends (2), at its additional inputs, to tests inside such closures with bag size at least h, order \(O(h^{2+\eta})\) and \(O(h)\) internal low sites. Select a block of maximum treewidth, paying at most four extra low sites in the [single-joint accounting](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound), and a robust list of \(\lfloor h/3\rfloor\) terminals there. Each resulting expanding graph has order \(\Theta(h)\). In the version omitting exterior-exterior edges use the actual subgraph from which this extraction was obtained. Its expansion is measured with those edges absent. No multiplicity factor at the shared exterior labels enters (2).

For arbitrary families of expanding subgraphs the argument gives more than a hitting set. One can choose all their blocks in advance; the union has order \(O(n L^{200q+p}/h^q)\) by (1). Each graph is represented on this set by a whole 2-connected block of order a fixed positive fraction of the graph, with the prescribed returns of the first lemma. No conclusion on the number of families using exactly the same underlying sites is intended.

## 8. Removing the polynomial-scale requirement

The same conclusions hold with **no** hypothesis \(h\ge n^c\), under the additional [intersection moment](expander_edge_local.md#2-dense-graphs-in-a-large-ambient-host) at a moment exponent strictly greater than two and \(K=O(n)\). That input follows from the separate [strict expansion transfer and full-star partition](expander_subquadratic_partition.md). We detail both places needing localization on a contrary sequence. Use the same prices \(r,D\) and \(L=\lceil\log_2(2h)\rceil\).

The marker propagation in §2 starts in a particular \(B_i\) at cost \(O(\ln(2h_i))\), where \(h_i\ge h\). The test budget there is at that **individual** order. The bound \(jD=O(h/L^{195})=o(h_i/\log^{130}(2h_i))\) is uniform because \(x/\log^{130}(2x)\) increases eventually. The number of rounds required in §6 uses only \(n/M\le r^q\) on the contrary sequence, so remains \(O(L)\).

In §5 we must now handle both the initial grouping of the short witnesses and the girth estimate. At a round with graph J of order w we have \(n/w\le r^q\). Use the [sub-half full-star partition](expander_half.md#1-result) on G at scale \(h^A\) with A fixed sufficiently large compared to q, for example \(A>10(q+1)\) and exponent \(1/3\) for the main term. This gives a set Z of \(o(w)\) sites whose removal leaves components of order at most \(\lceil h^A\rceil\), uniformly in the rounds. If the cap is at least n use the empty Z. For the one-mark term of that partition take exponent at most \(1/6\); then \((n/h^A)^{1/6}\le n h^{-A}\) when the partition is used.

Consider the unserved nondirect starts separately by the following cases.

* If the first off-J neighbor has distance at most r in \(G-V(J)\) to \(Z-V(J)\), use a multi-source shortest forest rooted at these Z sites, through distance r. Group such starts by the root of their first neighbor. There are at most \(|Z|\) groups and any pair in one group has a private connector of price at most \(2r+2\) using both prescribed incidence edges. A group with just one start costs one root. For the others use the multiple-start argument below.
* For every other start the interior of its short witness misses Z. It lies in one component of \(G-Z\) and has no J site. Use the ball selection of §5 separately in each such component off J; with polynomially many sites **per component** its radius is \(O_A(rL)\). The resulting disjoint groups can be used in the multiple-start and single-start tests. Direct chords can still be counted as private groups. These counts are separate from the first case, so intersection between the two systems of groups costs nothing.

In either case the multiple-start incidence graph is a minor of G. Contract the cells and the connected groups just used, keeping the indicated incidence edges. They are actual disjoint branch sets. There is at most one start per cell in any group, or the same-cell contradiction already applies. In the single-start argument the bipartite directed sublist also gives a minor, by contracting each private open path toward its starting cell and retaining the last edge. A direct chord requires no contraction. A parallel pair gives the previous immediate contradiction.

If a number of unserved starts in one of these counts were \(\Omega(w)\), the relevant minor would have \(e=\Omega(w)\) edges and at most \(O(w/r)+e/2\) nonisolated vertices for multiple-start groups, or \(O(w/r)\) for single-start groups. Thus [the local edge test](expander_edge_local.md#2-dense-graphs-in-a-large-ambient-host) gives a cycle of length \(O(\log(2+n/e))=O(L)\). In its physical realization use the original indicated paths and cell turns in §5, **not** arbitrary routes through the contracted vertices. The price is \(O_A(rL^2)<D\). This proves there are \(o(w)\) unserved starts, sufficient for precisely the same growth contradiction. It also verifies the uniform count when h tends to infinity arbitrarily slowly.

In particular one may use the set of **all** fixed-rate expanding subgraphs of G of order at least h, even for \(h=o(\ln n)\) tending to infinity. The union of the specified cores has order \(O(n L^{200q+p}/h^q)\). The proof permits arbitrary repetitions of one physical vertex, counting it once in that union.

## 9. Controls

Run `python -B expander_front_checks.py` with NetworkX. The [script](expander_front_checks.py) tests 19 entrance networks, including the case where **one** preliminary target pair can be stranded, 12,428 extensions to anchor choices, 1,119 growth rounds and 200 trees with edge ownership and both Hölder charges. [Receipt](expander_front_checks.txt). The full asymptotic claims are separate from these controls.

A finite caution from the extension tests: a bare wheel on nine sites has no majority after suppressing opposite rim edges (12,56) on the eight-site rim and deleting the hub. Its components have orders four and four. Thus the four-choice test here must include the actual giant hypothesis at scale. It is not an assertion about all abstract 3-connected graphs at an arbitrary size. The script keeps this failure and tests the positive contact constructions in graphs with the required additional connections.
