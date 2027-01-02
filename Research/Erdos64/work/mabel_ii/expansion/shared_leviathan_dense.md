# A whole charge for arbitrarily long chains of ordinary mixed blocks

2 January 2027 UTC. This completes [the sparse-label chain calculation](shared_leviathan_chain.md) at a **positive** proportion of different true labels. The chain can have arbitrarily many blocks of arbitrary size and arbitrarily many off-chain components at each site, provided each such component sees at most one true label. The cost comparison at a single chain and at fixed mixed depth were obtained separately. The new ingredient is [a local arithmetic test](shared_ladder_offers.md) for bounded changes in series, even when successive actual exterior contacts change direction or repeat.

## 1. Result and the scales being denied

Use the [chain setting](shared_leviathan_chain.md#1-setting-and-result) at fixed R and fixed open low bound \(z_0\). Thus Q is an actual shortest path of length d in a simple dyadic-free receiver. The connected open owners Z off Q are disjoint. Each strict test consists of Z with all of its specified incidences to its k different actual labels on Q, \(k\ge2\), of order below the numerical one-defect threshold N. It has at most \(z_0\) sites in Z of degree below three. Every proper pair, requiring a nonempty interior wholly in Z, satisfies \(p_{xy}\le R d_{xy}\) on its true maximum and minimum. Write P for the greatest of these maxima in the owner.

Between two different labels with specified incidence edges choose the ordinary block chain in Z between their feet. Require that **each component left after deleting the vertices of this chain sees at most one different actual label**. Keep the [fixed-depth inputs](shared_leviathan_depth.md#1-the-parameter-and-result) and the physical local tests specified below. Require also that a simple dyadic-free projection on Q sites has \(O(d)\) edges, with an absolute constant. The [partition argument](radial_cut_power.md#2-a-family-induction) gives this whenever Q has at most \(2N\) vertices.

For some sufficiently large **fixed** \(K_0\) we have
\[
             \boxed{\quad \sum_{Z:\ P_Z\ge K_0}P_Z=O_{R,z_0}(d).\quad}   \tag{1}
\]
Consequently the sum of **all** the proper excursion lengths in these owners on one genuine simple path, one simple cycle, or a family of vertex-disjoint paths is \(O_{R,z_0}(d)\). Indeed the [individual-owner estimate](shared_leviathan_chain.md#1-setting-and-result) gives \(O_{R,z_0}(P_Z)\) for the whole list in a large owner. At smaller P charge at most \(K_0\) per occurring endpoint on Q, with at most two occurrences per Q site. The estimates allow repetitions of labels among different owners.

To deny (1) take a sequence with all \(P_Z\to\infty\) uniformly and \(W=\sum_Z P_Z\) satisfying \(d=o(W)\). There are \(o(W)\) owners. Omit coincident defining feet by [the center result](shared_leviathan_centers.md#1-result), and those with \(k\le\delta P_Z\) at sufficiently small fixed \(\delta>0\) by [the sparse-label charge](shared_leviathan_chain.md#4-actual-exterior-overlap), at total cost \(O(d)\). Recalculate W on the remainder. We still have \(d=o(W)\), and now \(\sum k\ge\delta W\). In the sequel constants can depend on these fixed inputs, never on d or W.

## 2. Locating many inexpensive contacts

Write the blocks of each chain as \(B_j\), with maximum gate-to-gate prices \(b_j\ge1\) including bridges. The sum of these through prices in one chain is at most its P. Its block circumferences \(c_j\) satisfy \(c_j\le2b_j\), allowing \(c_j=2\) at bridges. In each block choose one maximum through passage. They concatenate to an actual reference rail for this owner. Write \(M=\sum b_j\) for the total edge count on all these rails.

Use [the assignment of arms](shared_leviathan_chain.md#2-the-price-budget-along-the-chain). A direct incidence to Q is one arm. Each component off the chain with a label is one whole arm to that label from its unique projection. Assign arms once to blocks containing their projection, including an arbitrary fixed choice at common gates. Each block test uses the block with all its assigned arms. The marked depth-one result applies simultaneously to those tests with at least two labels. In fact the child at each site is a vertex center, the two gates can be marked, and the loss count is bounded. An omitted label-free component needs a low site off its sole joint by the strict comparison after pruning that joint if a leaf. All proper paths in a block test are proper paths of its parent, so the pair condition persists by restriction.

By [the first bound at fixed depth](shared_leviathan_depth.md#1-the-parameter-and-result), the sum of large block-test maxima is \(O(d)\). Their label counts are at most their respective maxima plus one by geodesicity. They thus account together for \(o(W)\) label occurrences. All remaining block tests see a bounded number of labels each, including the single-label case. In each owner keep one witness arm per true label still present among these latter blocks, then one of those per occupied block. This leaves \(\Omega(W)\) choices in total, **different labels within each owner** and different blocks.

The sum of the arm maxima on this list is \(O(W)\), by [the ordered charge](shared_leviathan_chain.md#3-a-single-list-of-end-parts). To specify this use, that argument bounds the minima \(a_i\) for any ordered list with distinct blocks and labels, without first requiring given end passages. Each arm extends to a proper passage with any other label, so even a last or solitary term is bounded by P. Consecutive arms have maxima at most \(R(a_i+a_{i+1}+g_i)\) with \(\sum g_i\le5P\), and the same proof gives \(\sum a_i=O(P)\). This pays the maxima.

In particular \(M\asymp W\). Choose a sufficiently large fixed \(M_0\). For \(\Omega(M)\) of these choices both the arm maximum and \(b_j\) are at most \(M_0\), by the two sum bounds. Mark the first rail edge of each such block. Retain the actual chosen arm there, based anywhere in its block. Distinct marks on one rail have different true labels.

## 3. Retaining strips densely covered by bounded cells

Distances between rail edges here mean differences of their indices. Write \(F_h\) for the rail edges within h of any mark on their own rail. Pass to a subsequence on which the fractions \(|F_h|/M\) converge for every fixed integer h. Their supremal limit \(\rho\) is positive. Fix \(0<\eta<10^{-4}\rho\), then fix h with \(|F_h|>(\rho-\eta)M\) eventually. Choose an integer \(r\to\infty\) sufficiently slowly that \(|F_r|<(\rho+\eta)M\) eventually and \(r\ge h\). Use the maximal runs of \(F_r\) as strips. The strip count is at most \(M/r\) plus the number of rails, hence \(o(M)\). Denote their total length by S.

Call a point of \(F_h\) good if two different marks on the same rail are within a fixed distance H of it. If a point fails this test its nearest mark has no second mark within \(H-h\). These isolated marks number at most \(M/(H-h)\) plus the number of rails. Each affects at most \(2h+1\) positions. Take H sufficiently large after h and \(\eta\). Thus all but \(3\eta M\) strip positions are good.

Choose a fixed integer \(L\ge1000\) large enough for the distance exception in [the bounded-modulus service](../../astra63/damaged_gcd_service.md#bounded-modulus) with zero missing decorations. Partition each original rail into cells of L successive **whole blocks**, omitting a possible incomplete last cell. Measure cell length along the reference rail. A cell, complete or partial, contains at most
\[
                             C_h=L(2h+1)+2h+2
\]
positions of \(F_h\). Indeed it has at most L marks inside and any marks outside affect only its ends. Drop the partial cells and the cells crossing strip boundaries, losing only \(o(M)\) good positions. Drop cells longer than a fixed B so large that \(C_h/B<\eta\), losing at most \(\eta M\) more. Work only on cells within the strips and containing a good position. Even very long blocks which were dropped have been charged only for their **good positions**. This is sufficient since the strips were already almost entirely good.

## 4. Supplying bounded full decorations

The bare graph of a retained cell is the chain of its L blocks between its two gates. It is 2-connected upon adding the gate edge. Its minimum and maximum through costs are between L and B. At each internal bivalent of this bare graph choose one arm to Q, regardless of the earlier block assignment, with all open sites full. Absence of such an arm costs a distinct original open loss. In fact the bivalent itself is low or some component attached there contains a loss, either through an arm with a low site or in a label-free component. An internal bivalent cannot have an incident chain block outside this cell. Drop cells having such an absence. This loses \(O(B z_0)\) positions per owner, hence \(o(M)\) altogether.

There is a fixed \(C=C(B,H,M_0)\) such that every chosen arm of minimum a and maximum p satisfies
\[
                                p\le R(a+C).                         \tag{2}
\]
At the good position two different marked labels are available within H. Use one different from this arm's true label. The chain link to that projection can be taken of length at most \(2(B+H+2M_0+2)\), since the sum of the through maxima of intervening and end blocks is bounded by \(B+H+2M_0+2\), and \(c_j\le2b_j\) bounds the shortest intra-block link. The marked arm costs at most \(M_0\). The two arms can be joined this way, even at coincident projections, since their labels are different and off-chain components have just one label each. The minimum gives the comparison distance. The maximum extends along the same link to a proper passage. This proves (2).

Drop any cell with a chosen arm of maximum \(p>A\) for a sufficiently large fixed A. The total length dropped can be made less than \(\eta M\). To see this, choose one such offending arm per cell. By (2), \(p\le2Ra\) for A sufficiently large. The [connected signed estimate](label_detour.md#1-statement-and-price-input) at tolerance \(\gamma/(8R)\) gives an actual interval of value at least \(\gamma a/2\), hence at least \(\gamma p/(4R)\), increasing A once for its fixed additive cost.

Connect the projections within each owner on the original reference rail with a shortest intra-block link from each projection to one gate of its own block. There is at most one chosen projection per cell, so the union of the fixed graphs costs at most \(3M\). Add Q, assigning these fixed edges weight minus one. Add each selected arm as one edge of its positive interval value. These have private open supports off the fixed graphs, even at repeated true labels. At an owner with at least two such arms each added edge is cyclic. Every simple circuit has negative weight since otherwise its actual choices give a forbidden simple cycle. Uniform binary even-set averaging therefore pays all these positive weights by \(3M+d\), using simple circuits separately. In an owner with just one offending arm pay p by its P. This proves \(\sum p=O(M)\) with constant independent of A for every sufficiently large A. The dropped length is at most \(B\sum p/A\), as claimed.

## 5. Which cells permit the identification of their arm ends?

Within each cell fold the actual ends of its chosen decorations on Q to one vertex z, using only the bare cell and those decorations. If there are no decorations, omit the apex. Order is strict by the original owner test. All arm interiors miss one another and the bare cell. A duplicate at the identification would open a real two-edge path between distinct labels. A forbidden cycle after identification must contain z and opens a true power passage between **different** actual labels. The two outside portions use one chosen arm each. Between their bases there is only a simple path in the bare cell. Every such path has length at most
\[
                             \sum_j 4 b_j^2 \le 4 B^2
\]
with indices restricted to this cell. Indeed it meets each block in a single path, of length at most \(c_j^2\) by [the elementary vine argument](../../astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits), or one at a bridge. Thus all failed identifications give power prices bounded by \(4B^2+2A\).

Discard them at cost \(o(M)\). For each bounded power, take the cells of each parity along the original chain separately, so even a common gate cannot repeat between the tests. The price witnesses have private interiors off Q. Two different such paths between the same labels would give a forbidden cycle at double the price. Any simple dyadic cycle in their simple projection onto actual labels would similarly lift at that one price. Hence the number of failures per parity per price is \(O(d)\) by the projection guard in §1. The total dropped cost is \(O_{B,A}(d)=o(M)\). Every successful fold is simple, dyadic-free and strict, with all the private internal bivalent decorations required by the service lemmas. Upon unfolding a final edge gives one actual Q endpoint, and an arm chosen by service costs at most \(4B^2+A\), by the same bare path bound.

## 6. Bounded nontrivial through gcd occurs only rarely

Consider the cells whose through-price differences have gcd \(1\le g<2000\), excluding the singleton menus. Their total length is \(o(M)\).

First assume the cell has an internal bivalent. By [the bounded-modulus theorem](../../astra63/damaged_gcd_service.md#bounded-modulus) and the choice of L there is a through route and an arm from a station on it to z, of power price p satisfying \(2^{\nu_2(g)}\mid2p\). The arm misses the through route after its base. Unfold its last incidence to its true label. Use this route as the reference in [the bounded packet test](shared_ladder_offers.md#1-arithmetic-and-its-physical-meaning), taking the full through menu for the entire cell.

With no internal bivalent, \(g=1\). Indeed consecutive bridges would make an internal bivalent, so there is a nonbridge block. All its sites except possibly its two gates have block degree at least three. The [unit test](../../astra63/spare_unit.md) supplies a through change by one, which extends to the whole cell. Here enlarge the packet to include any one marked block within H of a good position, and all intervening blocks. Its length in original through maxima is at most \(B+H+2M_0+2\). Take a reference through the projection of the marked arm, possible by disjoint links to the two gates within the marked block, allowing a gate itself as projection. Take an actual price p on that arm. It misses the entire chain except its base. Freeze any added blocks at this reference choice, and use all prices of the original cell as the variable menu, with the added fixed translation. The reference price belongs to it. Here p need not be dyadic.

If these cells occupied a positive fraction of M on a subsequence, there would be \(\Omega(M)\) such packets since B is fixed. Greedy spacing on the original rail coordinates retains \(\Omega(M)\) with disjoint whole-block supports separated by at least one intervening block, since the enlargement has bounded length. On some rails of growing length m the retained count is at least \(\epsilon m\) at fixed \(\epsilon>0\), because the total edge count is M and there are only \(o(M)\) rails. Pass on each such rail to a common bounded packet type including its exact translated menu, reference price, arm price and through distance to the station. Use the minimum of that menu throughout these packets as the new longitudinal coordinates, leaving all other prices fixed. Pass again to common entrance and true-label residues modulo g, freezing the skipped packets at their minima. This retains positive density, and the coordinates are strictly increasing in \([0,m]\).

The two end packets in a test use their arms only on their respective reference traversals. Their open arm supports are private, since different cells and any enlarged packets are separated in whole blocks. A bivalent decoration used by either packet is in a component off the chain, and its incidence at the chosen base is private to that base. Interior packet choices use only their own through blocks. Consequently the [bounded packet test](shared_ladder_offers.md) gives a forbidden physical cycle. This proves the claimed \(o(M)\) bound.

## 7. Two images on each strip

There remain cells of exact length or difference gcd at least 2000, occupying at least
\[
                            S-5\eta M-o(M)
\]
positions. On their **maximum** through passages [large-modulus service](../../astra63/large_gcd_service.md#data-and-conclusion) gives power arms except at most \(100/2000\) times the passage length in internal positions. The use of exact cells permits an arbitrarily large modulus there. Losing also one site per cell in comparing the number of internal positions with the edge count costs at most a \(1/L\) fraction. Thus there are arms at more than \(0.90S\) strip positions for sufficiently large M. Each has power price \(w\le J=4B^2+A\), misses the rail after its station, and misses Q before its actual endpoint. Different arms are disjoint off their endpoints except for a matching of possible conflicts in unused parallel alternatives. This holds across adjacent cells as well because service arms from internal positions miss both cell gates.

Let D be the least power strictly above \(2J\). In one strip with coordinates i put two images
\[
                              i+w,\qquad i-w+D
\]
at every such station. Within a conflicting pair at most one image value can coincide since the two images of a station sum to \(2i+D\). If necessary remove one entry per conflicting pair to prevent those collisions. There remain more than \(1.35 S\) entries across the strips. The total number of available image values, with strips counted separately, is at most \(S+O_D(\#\text{strips})=S+o(M)\).

Pair entries in each equal-value bucket arbitrarily. This gives \(\Omega(M)\) pairs. Their stations are different and the two arms in a pair are compatible. A like-image coincidence gives a path of price twice the larger arm price by adding the intervening rail length. A mixed one gives price D, since the first-image position must then be to the right of the second-image position. In either case the price is a power at least four. The same true endpoint would give a forbidden actual cycle. Thus we have real power paths between different true labels.

Retain \(\Omega_D(M)\) of the pairs with common price, disjoint closed rail intervals and no conflicts among any of their arms. Indeed a positive fraction has one price, each interval has length at most D, each position is used at most twice, and each arm conflicts with at most one other arm. Greedy deletion thus costs only a bounded number of pairs per choice. The open paths are now disjoint off Q. The projection argument of §5 permits only \(O(d)\) paths at that common price, contradicting \(d=o(M)\). This proves (1).

## 8. Scope

There is no bound here on the number of blocks with a mixed label set in both directions along the chain. Even at a fixed price ratio a general owner can still have further mixed branches outside every chosen chain. The sum of label counts at growing cutoff is \(O(d)\) by (1). Its ratio to d need not tend to zero by this argument alone. It bounds the **total price spent on actual excursions**, which allows a maximum-price comparison when the remaining owners on a receiver have a similar charge. The argument uses only fixed constants after passing to a denial sequence and does not furnish optimized numerical thresholds.

[Finite checks](shared_dense_check.py) and [receipt](shared_dense_check.txt) test the packet arithmetic, disjoint lifts and the conflict and strip charges independently of the local service inputs.
