# Pass 514 — Bounded port-omitted circumference and the off-packing congruent-core ceiling

30 December 2026 UTC. Follow [Pass 513](Pass-513.md). This pass converts the new port-avoiding-cycle information in two ways. First, an actual ordinary two-port body whose circumference is bounded **after deleting its two ports** has an explicit finite physical-order bound, with no assumption whatsoever about the sign of its raw interval excess. The proof uses the true block chain/tree of the port-deleted graph and the ordinary charged margin on the bounded blocks, not an assumption that the complete body is shallow. Second, at a genuine congruent return core, if its own circumference is bounded, arbitrary private restorers can only keep it large by containing many disjoint long cycles of their own. In particular the entire off-packing congruent-core branch closes at each fixed packing threshold, without any assumed bound on restorer order or maximum/minimum price ratio. The remaining obstacle is transferring this to the complete unrestricted minimum or to its large logical atoms.

## 1. Ordinary body with bounded circumference away from the ports

Use N for the actual minimum order of a one-defect witness, infinity if none. An ordinary body A is finite simple dyadic-free and 2-connected, with two distinct bivalent ports x,y, all other degrees at least three, and |A|<N. All lengths count edges. Suppose every actual simple cycle in

    G = A - {x,y}

has length less than a fixed integer L>=4. We will bound |A| in terms of L only. Cycles using either of the ports are initially *unrestricted*.

### 1.1 A block-cut forest with few terminal contacts

Let T be the set of neighbors of x or y that remain in G; |T|<=4. Regard each edge of a bridge block as a block, along with each nonbridge block. Isolated vertices, if present, can be counted separately; there are at most four because every component meets T. In the ordinary-body application an isolated interior vertex would moreover have degree at most two in A, impossible.

Every leaf block in the block-cut forest of a component of G contains a vertex of T other than its sole cut joint. Otherwise the exclusive part of that block would be cut off in A by deleting that one joint, contrary to 2-connectivity. For a component with a single block (no cut joint), connectivity of A supplies a T vertex. Distinct exclusive leaf interiors in the same or different components are disjoint. Thus there are at most four leaf blocks in the whole forest, counting isolated block nodes in this upper bound too. Every block node and every articulation-site node of the forest has degree at most four. There are at most four branching nodes (degree >=3) in total: for each nontrivial tree the sum of (degree-2) over branching sites is its number of leaves minus two. Cut-site nodes themselves have degree at least two.

Mark the following blocks as special:
* blocks whose node has degree other than two, at most eight;
* blocks incident with any member of T, at most sixteen (a cut-site member is shared by at most four blocks);
* blocks incident with a branching cut-site node, at most sixteen.

There are therefore at most 40 special blocks, independently of the order of A. Every nonspecial block has exactly two distinct cut contacts, no adjacency in its vertices to the old ports, and neither of its contact nodes branches in the block-cut forest.

Every nonbridge nonspecial block is a genuine ordinary body. Its noncontact sites have full degree in it. Its two contact sites each have degree at least two in it by 2-connectivity of the block. If either one had degree at least three, the block itself would have at most one bivalent site and would be a smaller one-defect witness, impossible. Both have degree exactly two. A nonspecial bridge is just one real unit edge. Two nonspecial bridge edges cannot be consecutive through a cut joint on a simple path in A: their shared joint belongs to exactly those two blocks (not a branch cut node), has no incidence to x or y, and would thus have degree exactly two in A, despite not being a port.

These arguments use the actual cutvertices of G. In particular a large ordinary A is not being assumed to have bounded circumference simply because the circumference of G is bounded.

### 1.2 Every block of the port-deleted graph has bounded order

A nonbridge block B of G has circumference less than L and at most eight possible degree-below-three sites inside it: its at most four cut sites, and at most four T sites. All other vertices retain their full degree from A. Choose two adjacent vertices a,b in B. Its longest genuine a-b path has length at most L-2, since any such path other than the edge ab closes with ab to an actual simple cycle. We use the prescribed-pole treedepth form of [Pass 510 §1](Pass-510.md#1-use-the-prescribed-terminal-treedepth-lemma), directly from the proof of Briański et al., Lemma 4. It supplies a vertex elimination forest of height at most L for B-{a,b}; deleting further sites does not increase that height.

For completeness use the same actual component-count argument here. Let S contain the possible deficit sites and a,b, so it has at most ten vertices at the start. Any nonempty subgraph of B has a vertex of degree at most two, since a minimum-degree-three subgraph below N would itself be a witness. In the graph of all components of B-S together with their edges to S (omit edges within S), every retained outside site has its full B-degree. A degree-at-most-two site therefore lies in S. Remove it and its incident components, at most two. The other components retain all old outside stars because any component meeting the removed site is removed with it. Repeat; original connectivity excludes an outside component lacking an S contact. This proves #components(B-S)<=2|S| for every such S. An elimination forest layer has at most one root per remaining connected component: edges only join comparable vertices of the forest. Adding a layer therefore at most triples |S|. The same argument applies after adding all earlier layers to S.

Use the conservative bound

    J_L = 10 * 3^L.

Every block of G (including a bridge) has at most J_L sites, and every raw ordinary block just identified has every true maximum terminal price at most J_L. This proof uses no high-degree cutoff or hypothetical bound on the order of A.

### 1.3 Bound the originally unbounded cycles that use the ports

Take any actual simple cycle C of A not contained in a single block of G. Such a cycle uses x or y. Any nonspecial nonbridge block that it visits by an edge must be traversed all the way between its two distinct cut contacts, exactly once. It has no other external incidences. A partial excursion returning to the same contact would repeat that vertex, unless C were internal to that block, which this case excludes. Distinct traversed nonspecial blocks have private interiors and the original cycle uses their contacts only once. **Every combination of their genuine through choices therefore lifts to one actual simple cycle**, holding the rest fixed. No artificial cycles from a block tree are being used.

Let k be the number of these ordinary blocks traversed, b_i and a_i their true maxima and minima. Put S_C=sum_i b_i. Temporarily fix the portions in all special blocks, together with the nonspecial bridges and the port incidences, at their original real edge costs; let u be this fixed total price.

On a simple cycle the edges used inside any one special block number at most the order of that block, even if the cycle enters it in more than one separate segment. This holds because the selected edges form a degree-at-most-two subgraph on its physical vertices. Thus the total edges in special blocks plus the port-incident edges on C number at most

    D_L = 40 J_L + 4 .

No two nonspecial bridge edges are consecutive as shown in §1.1. In the cyclic traversal, regarding an entire nonspecial nonbridge passage as one item, charge each nonspecial bridge to the next item (a nonbridge passage or another fixed edge). Different bridges charge different items. Consequently their number is at most k+D_L and

    u <= k+2D_L.                                           (1)

This includes k=0. The same unit-edge bound works if some special blocks are visited twice through disjoint subpaths: they are charged by their real edges, not multiplied copies.

Use the charged ordinary margin b_i-2a_i>=1+gamma b_i for a fixed gamma>0 from [Mabel's raw margin and bounded-ratio surplus proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/bounded_ratio_surplus.md#3-absorbing-every-remaining-jump). The actual independent raw interval loss of [route_trim.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/route_trim.md#an-explicit-interval-loss) applies at J_L, with

    H(J)=2^38 J (1+ceil(log_2(J+1))).

It gives a full interval of genuine independent transit sums; after restoring all fixed edges its excess is at least

    sum_i (b_i-2a_i) - 2H(J_L) - u
                   >= gamma S_C - 2H(J_L) - 2D_L.

The empty sum is also allowed. The cycle interval starts above two and must avoid every dyadic length. Hence its excess is negative, in fact at most -3. We get

    S_C <= (2H(J_L)+2D_L)/gamma,                           (2)

and the actual length of C is at most S_C+u<=2S_C+2D_L. In particular every cycle of A, including all those that use x or y, has length at most the fixed integer

    C_L = ceil(max(L, 4(H(J_L)+D_L)/gamma+2D_L)).             (3)

No raw V or W predicate is required for this argument. The full endpoint-loss lemma is used only on the bounded-price actual ordinary blocks; all portions of the special blocks are held fixed.

### 1.4 Convert to an explicit bound on actual order

We can avoid even the generic squared-longest-path conversion by exploiting the four port incidences. **Every edge of G is on some actual simple cycle through x**: in the 2-connected A take a common cycle with any edge incident to x (the standard two-edge cycle characterization of a nonbridge block). Classify all actual cycles of A that use x and/or y by their incidences at those ports.

* If xy is absent, a cycle through x alone uses both edges at x, so after deleting x it has a path between the two fixed x-neighbors in G. Its block-tree route is uniquely determined. A cycle through y alone gives the analogous second pattern.
* A cycle through both x,y uses both incidences at each. Removing the two vertices leaves two disjoint paths in G, each between one x-neighbor and one y-neighbor. There are exactly two candidate pairings of the two **incidences** at x and the two at y. Each pairing, if realizable, determines the two block-tree routes. A shared neighbor can give a trivial path and may make one pairing impossible; this does not increase the number of patterns.
* If xy is present, every cycle using x or y uses that edge and the other incidence at both ports. On omitting x,y it has a single path between their other two neighbors. This is one pattern.

There are therefore at most four realizable route patterns. For each choose one actual simple cycle giving that pattern. The paths between fixed contact vertices in a component of G always traverse exactly the blocks along the unique block-cut route between them. A simple path cannot leave that route into an off-route block and return at the same articulation. This statement allows paths starting or ending at cut vertices; coincident endpoints cannot require any positive-length simple path. Thus every block traversed by any cycle in a pattern occurs on the representative's route. Each block of G with an edge is on at least one such route because its edge lies on an actual x-cycle by 2-connectivity. The representatives need not be jointly disjoint, since we are counting the union of their block lists.

By (3) each representative actual cycle has at most C_L edges, hence visits at most C_L blocks of G with positive edge lengths. Their union therefore contains at most 4 C_L distinct blocks. Summing block orders (overcounting articulation contacts) and allowing up to four isolated sites gives the following explicit finite consequence:

    |A| <= U(L) := 6 + 4 J_L C_L.                          (4)

Here gamma is an unevaluated absolute constant from the written raw margin. For fixed gamma the displayed bound grows as O_gamma(9^L L). This sharper estimate uses the four physical port incidences and fixed block-cut routes, not a degree bound on every vertex, a presumed short terminal menu, or a generic circumference-to-longest-path square loss.

In particular every ordinary body of order >U(L) contains an actual cycle of length at least L **missing both of its named ports**, irrespective of the sign of its raw interval surplus. The previous Pass 513 obtained a much larger cycle length for a raw V failure at a given maximum price; (4) complements that with a bound for *all* ordinary bodies. It also prevents unbounded individual raw bodies in the interior of an ordinary restorer whose port-deleted graph lacks long cycles: each raw open interior is a genuine subset of that port-deleted graph. Long serial chains of bounded bodies can still occur in a two-ended restorer which itself is not 2-connected. We do not apply (4) to that whole chain.

## 2. Closure of a bounded-circumference congruent physical return core

We now use the actual full private-restoration comparison of [Pass 494](Pass-494.md). The complete core F is a connected simple physical two-terminal network, with distinct poles s,t, becoming 2-connected on adjoining the marker (a single unit edge is allowed). Its actual full terminal lengths all agree modulo some g>2, or are all exactly equal. All cycles are dyadic-free. The real comparison U+ is below N, with a common actual apex v, and each normal internal bivalent site w of F has one selected exception-free full private restoration A_w between w and v, or the actual direct edge wv. The interiors miss F and each other. All originally unresolved or nonstandard missing-degree sites are counted among Z, |Z|=z (the outer poles do not require restoration). If an actual bivalent site lacks a selected legitimate full ordinary restoration, count it in Z at the outset.

Assume every actual simple cycle inside F has length less than the same fixed L. No bound is assumed on its order, its overall maximum terminal path, or the complete sizes and prices of the selected restorers.

Call a normal mark **long-cycle** if its own restoration interior, obtained by deleting w and v, contains a genuine simple cycle of length at least L. Let q be their number. Choosing one actual cycle from each of these q private open interiors already gives q mutually disjoint physical cycles, all missing F and the common apex. All other normally restored marks will be called clean. By [Mabel's terminal-omission theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/terminal_omission.md), at every clean mark i the whole true restorer maximum p_i and signed excess E_i satisfy

    E_i >= c p_i - B_L,       B_L = O(L log(2L)),            (5)

with absolute c>0 and an unevaluated fixed constant in B_L. The direct unit edge is included by increasing B_L. This theorem needs only the actual port-deleted circumference bound, all interior degrees full, and the comparison below N, which are exactly the clean-mark hypotheses. In particular (5) permits either large positive surplus or a bounded negative surplus; it asserts nothing about the prices of long-cycle marks. It does not require any raw V test.

We will show that F has a finite relative size ceiling independent of all hanging-support orders:

    |F| <= A_L (z+q+1),                                    (6)

for a fixed finite A_L. The bounded-restoration theorem of Pass 494 remains a written dependency with unevaluated constants; it will only be used after bounding actual whole support orders at all but O(z+q+1) joints. This bypasses the cutoff circularity noted in Pass 495.

### 2.1 A uniformly spaced list of the true bivalent sites

The cap condition makes F a single block chain between s and t; every block is a bridge or a real nonbridge 2-connected block. Every nonbridge block inherits the original terminal congruence between its chain contacts by independent substitution. In its own interior, except for its two chain ends, degrees equal the real degrees of F. By the [fixed two-spare step theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/fixed_two_spare_step.md) it has at least **three true interior bivalents**; otherwise two actual passage lengths would differ by one or two, contrary to the congruence or equality. This test uses square-freeness of the real block. It does not assume the restorations at those three sites are clean, or attempt to use their terminal menus.

Make one list of all original internal F-bivalent sites, as follows. Walk the block chain in order, listing the interior bivalents of each nonbridge block in any order, and also every cut joint between consecutive bridges. A joint incident to a nonbridge block has degree at least three (at least two edges from that block and at least one from the next) and is not a bivalent. Thus the list includes each real original bivalent exactly once; outer poles are omitted.

Every nonbridge block has actual circumference less than L. Its longest simple path is at most L^2 by the earlier physical circumference/path bound, so every two sites in it are at distance at most L^2 within the block. Between successive nonbridge blocks there is either a shared articulation or a series of bridges. Every internal joint of consecutive bridges is itself a listed bivalent. If there are no such joints between two blocks, there is at most one bridge. Consequently the real F-distance between successive marks of the full list is at most

    d_L = 2L^2+2.                                         (7)

The two possibilities at the ends (an initial or final bare run) obey the same bound, and an entire path core has successive bivalents at real distance one. If the list has zero or one entry, the subsequent bad-site accounting simply exempts its possible one clean entry; no nonexistent neighbor is required.

### 2.2 A pair of nearby clean marks has bounded *whole* restoration size

For any two distinct clean marks i,j with consecutive positions in the full list, the original physical pair-cycle test of Pass 495 gives

    dist_F(i,j) >= E_i+E_j+3 .

Each has E>=-B_L by (5). Therefore E_i,E_j<=d_L+B_L, and applying (5) again bounds both their complete actual prices by

    p_i,p_j <= (d_L+2B_L)/c .

No comparison is made with a synthetic path obtained by adding the terminal marker. The actual F-distance from (7) is what enters the cycle. Thus set P_L=max(1,ceil((d_L+2B_L)/c)). Each such selected restorer has order bounded by

    K_L = 2 * 3^P_L .

This is the prescribed-terminal treedepth and component peeling bound of [Pass 510](Pass-510.md): the real private restorer is a terminal block chain (no off-chain branch, by the smaller one-defect comparison), and its capped graph becomes 2-connected. Every other site has its full star. The component bound after deleting S containing both terminals is at most 2|S|; the terminal-path maximum p<=P_L bounds the pole-deleted elimination height. The direct edge also lies below K_L. We count the full selected restoration, not a single selected cheap power arm. The possibility of a port being a boundary leaf is already allowed in the two-terminal cap construction and does not alter the component proof.

### 2.3 Charge the remaining isolated clean marks to old defects or genuine long cycles

In the list of §2.1, call it an unresolved entry if its original joint is in Z or its selected restorer is long-cycle. There are at most z+q such entries. Every clean mark with a clean immediate neighbor on either side has full restoration order <=K_L from §2.2. A clean mark with no clean neighbor is isolated among the non-unresolved entries. In a list of at least two entries each isolated clean mark touches some unresolved entry, and each unresolved entry has at most two immediate neighbors. A singleton list with a clean mark costs one extra. Thus there are at most

    2(z+q)+1

isolated clean marks. All original exceptions, the q long-cycle marks and these isolated clean marks at most 3(z+q)+1 distinct sites can be charged as the unresolved sites of Pass 494. Every other required selected restoration has its **full actual support** of order <=K_L. Crucially this cutoff was obtained from fixed block circumference and the distance to a second clean mark; it was not chosen as a function of the unknown Q_K from Pass 494.

Apply the bounded-restoration theorem at the single fixed cutoff K_L. In the notation of that theorem,

    |F| <= Q_(K_L) [ 3(z+q)+2 ] <= 3 Q_(K_L) (z+q+1).

This proves (6), with A_L=3Q_(K_L) (increase harmlessly for the one-edge core). This result needs neither the sign of the individual high-price arms nor a growth assumption about the original comparison. If the original global witness order happens to lie below an inherited fixed threshold, that order is already bounded. In the large-minimum regime all the cited smaller comparisons retain their actual scope.

In particular, if q=0 and z is fixed, an entire such congruent return core has a finite bound **even allowing arbitrarily long serial restorers and entirely arbitrary raw terminal menus**. If z=o(|F|) in a growing family, the conclusion forces a linear bank (constant depending on L) of truly disjoint long cycles outside its core. This is stronger than merely finding one large raw ordinary body or charging a large maximum path price.

## 3. Localize the statement to short runs of an arbitrary real block chain

There is no need to impose a circumference cap on all of F at once. In its actual block chain designate a nonbridge block long if its real circumference is at least L, and let m count such blocks. Remove their open interiors and their block edges, preserving only their actual chain-contact vertices for adjacent short runs. Every maximal nonempty run of the remaining short blocks is itself a real two-terminal core with the cap property. Its outer poles are exempted. All its through paths inherit the common congruence by independent continuation through the other blocks; all selected restorations at its interior original bivalents are unchanged. A cut joint between this run and a removed nonbridge block was not an original bivalent in any case. No new internal deficit is thereby introduced.

Apply (6) independently to each of at most m+1 short runs. The original interior bivalents of different runs are distinct and their private restorers remain distinct. Write q_short for the number of long-cycle restorers whose marks occur inside short runs, and z_short<=z for original exceptions inside them. Then

    sum_(short runs W) |W| <= A_L (z_short+q_short+m+1).    (8)

Nonspecial long-block interiors are not counted in this inequality. If m>0, choose alternate long blocks in their order along the original actual chain. Nonadjacent chosen long blocks have disjoint physical vertex sets (their separating middle block has distinct chain-contact sites). A longest cycle in each gives at least ceil(m/2) mutually disjoint cycles of length at least L. These cycles in F are also disjoint from all q_short cycles lying in the genuinely private restoration interiors. Hence the entire short-block contribution is bounded linearly by original exceptions plus the count of a single family of genuinely disjoint long cycles, up to a fixed additive constant.

Long blocks can themselves have unbounded order; (8) does not count their interiors or assert that their restoration geometry shares the short-run bound. For instance if F is one nonbridge long block, the only new information from this particular argument is that it contains a long cycle.

## 4. Exact application to an extremal physical cycle packing

Use a packing of disjoint actual physical cycles maximal under addition of one disjoint cycle of length at least L. Maximum total-order packing among cycles of length at least L is one such choice. The [all-scale perimeter optimizer](https://github.com/EvanDashRust/Conjecture-Killers/blob/f5d9828dd2ca1604a60175228278c0c4392c3213/Research/Erdos64/work/astra63/all_scale_perimeter_links.md) with its zero score at L has this property for the strict threshold L+1; use that threshold when applying this result. No rearrangement or new cost function is postulated.

Suppose our actual core F lies outside the packed rims, and the genuine private open restoration interiors can be mapped into the original ambient graph with their old edges. A fold at the common exterior-label apex does not affect any of their internal cycles, since these miss the apex and the individual joints. We require this actual embedding: a comparison with fresh internal surgery edges is not silently regarded as part of the original physical packing.

The packing's maximality implies F has no cycle of length at least L. Every long-cycle restorer must meet the packed set inside its open interior. Their chosen internal cycles and their supports are pairwise private. Thus, writing b_pack for the number of distinct packed physical vertices belonging to any of the selected open restoration interiors, q<=b_pack and (6) gives

    |F| <= A_L (z+b_pack+1).                                (9)

When all these interiors are outside the existing rims too, b_pack=0. This closes the entire off-packing congruent-core case at fixed threshold, regardless of the complete physical length/size of a restored path or its raw menu. More generally (8) charges only the short-block part of a core that meets old rims to the disjoint genuinely long cycles, using actual contacts to the packing. No bound on the mass of those long blocks is claimed.

There is a separate direct consequence of (4) in any actual ordinary decomposition: if a raw body's open interior lies outside the packed set, then it has order <=U(L), no matter how adjustable its terminal spectrum is. Every larger raw body consumes a distinct packed contact if the bodies' open interiors are private. In an actual slot consisting wholly of such off-packing raw terms, all individual true maxima are bounded at J=U(L), so the raw interval-loss calculation gives an actual independent full interval of excess at least gamma sum b_i-1-2H(J) with the usual unit allowance. This rules out a growing bank of arbitrarily large failing *individual* raw terms entirely in the unoccupied interior, or a long chain of bounded terms that still fails to develop positive signed excess. It does not rule out long adjustable chains themselves.

The remaining main issues are precise: ensure a suitably large actual congruent core really sits outside an extremal **physical** packing (rather than just a longest *logical* rim), or use (8),(9) to pay the old packed contacts and the interiors of the long core blocks. The logical maximality of a rim does not by itself impose a physical circumference cap on unused raw child bodies. That distinction is necessary. An unrestricted vertex ceiling, a completed proof and a counterexample are still open.

## Reproducibility

[Controls](Pass-514-controls.js) · [Receipt](Pass-514-controls.txt). The controls use independently generated block-cut trees, concrete synthetic two-terminal graphs with real bridge and identification layouts, and real finite series chains to check special-block accounting, simple-cycle edge budgets, consecutive-mark distances and isolated-mark/short-run charges. The additional concrete 2-connected two-port graph census independently enumerates port cycles and checks that each incidence pattern has a fixed block list and that the at most four patterns cover every port-deleted block. These synthetic graph fixtures are not asserted to be dyadic-free. The proof relies on the cited finite physical decomposition, charged raw menu margin, endpoint-loss theorem, prescribed-terminal treedepth lemma, terminal-omission theorem, and bounded-restoration theorem with their actual order licenses. No inherited compactness theorem has been re-certified in Lean here.
