# Count retained vertices after suppressing arbitrary one- and two-contact pieces

2 January 2027 UTC. The physical path lower bound can measure only the length in a reduced graph. The removed material need not have full stars when viewed without the deleted sites. We use [the three projections on whole sides](whole_pole_charge.md#3-at-most-three-rounds-of-projection) on an enlarged class of representations. In particular this will give a lower test from a prescribed root to arbitrary targets without private tails.

## 1. Setting

Let X be finite simple dyadic-free of order at most \(2N\) with the numerical one-defect test strictly below N. Fix a nonempty set S of s actual sites containing every X site below degree three. Use \(L\ge3\) bounding all path lengths off S in physical edges. Take any set Y of sites outside S such that every component of \(X-(S\cup Y)\) has at most two different neighbors **in Y**. It can have any number in S. Use the simple graph G on Y retaining actual edges and joining the two contacts of each such component with two contacts. This is the usual torso in \(X-S\). Let \(d\ge3\) bound every simple path length in G, in edges of G, taking \(d\le L\) as is possible by lifting.

On the finite graph and strict comparison inputs below, with an absolute constant C,
\[
       \boxed{\quad |Y|\le s\exp(C[\sqrt d+
                    \ln^6(3+\ln(2L))]).\quad}                    \tag{1}
\]
The sixth power is a convenient initial allowance for the physical price scale. In particular when \(\ln(2L)\) is polynomial in d the exponent is \(O(\sqrt d)\), allowing dependence on that polynomial. A large free path length through the removed parts cannot be used as if it counted many retained sites. This result counts the retained sites themselves.

Each anchor w of G has its own hanging material consisting of the one-contact components there. Each edge has all its original two-contact components and possible actual edge, with its two anchor poles. Keep **all original incidences to S**, including those from the anchors. Components seeing no Y site need not be represented. Off S these pieces are disjoint except at the indicated anchor contacts. Different incident edges at an anchor have distinct first physical incidences. Every simple G path lifts by independent choices, and every simple physical path off S projects at its visits to Y to a simple G path, possibly empty. In particular after further anchor deletions K, distinct components of \(G-K\) occupy different whole components of \(X-(S\cup K)\). Their number is \(O(s+|K|)\) by [the physical component count](radial_path_volume.md#2-counting-components-and-large-blocks).

## 2. Coarse estimate for rigid occurrences

Put \(W=\ln(3+d+\ln(2L))\), increasing by an absolute constant as necessary. We will keep the physical power-path allowance \(L+2\) unchanged throughout. The same estimates apply if we have already moved additional anchors into S. An induced graph left on the other anchors has the same representation. Indeed the unselected physical components now have a subset of their old contacts, with removed contacts added to the exterior names.

In any selection of f incomparable rigid skeletons of blocks of G, with incomparability required within each block only, let k through \(d+1\) bound their circumferences. Then
\[
                 \sum_T |V(T)|\le(s+f)
                            \exp(O(W+\sqrt{kW})).                \tag{2}
\]
This is the calculation of [incomparable skeletons](shared_shadow_volume.md), with the following checks of the representation and the two different scales.

1. In the block trees of G pay the at most f entrances I of blocks tested. Omit each entering link, marking its ends, and omit links with I in their open G side and mark their ends. Mark I on the tested skeletons and pad to three marks apiece. The total number of marks is \(O(f)\) by [the block-site incidence forest and open disjointness](shared_shadow_volume.md#2-restoring-the-full-physical-support-at-each-logical-test). This includes repeated pole occurrences. Call all these names, S and later logical cuts the paid set R.
2. For every open connected set U off the marks in one tested T, keep all expansions in G of the T links incident to U, even the ones leading to the logical boundary. Restore off-block material at the open G sites, stopping at I as in the cited proof. At each of these open sites now also restore the one-contact material, and on every included G edge its entire two-contact material. Keep all the exterior edges to S of this material and the open anchors. **Do not** add attachments at the boundary sites. The resulting open physical set is connected, has full stars into itself and its actual contacts and has exits only at its T neighbors, I and S. In particular every **logical** T neighbor still has a genuine incidence by lifting. The restored sets at nonadjacent disjoint U's are disjoint and nonadjacent, including across the selected occurrences. The omitted links have both ends marked. These facts also hold on adding more logical sites to R. The whole-component count is still \(O(|R|)\) in aggregate.
3. Root the remaining components. Call a descendant side of a block heavy when its restoration has at least three physical incidences into R, excluding its one entrance. There are \(O(|R| (1+d)\ln^2(2L))\) heavy blocks by [the two successive projections](shared_shadow_volume.md#3-count-heavy-sides-and-remove-the-light-ones). At the first test include its one untreated entrance only with the incidences of that side, as the sole allowed deficiency after identifying the paid names. For the second test add the distinct entrances to the paid set. The depth of the component block trees is \(O(1+d)\) in T edges by genuine lifting into G. Power prices in the projections are bounded by \(L+2\) since the paths' internal sites avoid S. Thus this count is \(|R|\exp(O(W))\).
4. A light side has exactly three contacts by 3-connectivity of T, since its two directions into R and its possible entrance must cover three different T neighbors. On the two paid directions all available incidences are exhausted by those logical contacts. No additional incidence to S or I is possible. There are at most four disjoint maximal light sides with physical open size at least \(N/2\), to be treated by their whole chains of at most \(O(1+d)\) blocks. Otherwise the restored light side with its contacts is strict, for large N. Any hanging part off a link's through core or attached only at an anchor with no exterior incidence would have a single joint and is impossible by strict comparison after pruning that joint if necessary. Thus the remaining T links there are ordinary private expansions at full stars. Every new open logical site is off the marks and retains all T incidences. The actual through price cap is \(L+2\). Indeed internal sites avoid S. Apply [the earlier four-side volume bound](expander_light_volume.md#1-statement) on this subgraph of T with three marks, at logical path cap \(5k/2\) by Locke's path cover, to give \(\exp(O(W+\sqrt{kW}))\) sites per such side.
5. The common cutoff argument of [the earlier proof §4](shared_shadow_volume.md#4-pay-long-extensions-in-the-skeleton) now uses \(h=\lceil\sqrt{kW}\rceil+2\). The earlier blocks through h have total order \(|R|\exp(O(W+h))\) by the same simultaneous component bound and treedepth elimination. Temporarily adding those sites and the entrances bounds the number of attached small light sides at the same cost. On continuation the paid set grows by \(\exp(O(W))\) only, using at most \(O(d)\) sites with each selected block. The path in T gains at least \(h/2\) per continuation. There are at most \(1+5k/h\) rounds. Hence the total logarithmic factor is \(O(W+h+\sqrt{kW}+kW/h)=O(W+\sqrt{kW})\).

Thus only the count of powers and the upper bound on genuine prices have used L, and both enter through its logarithm inside W. No tested cycle is obtained by closing a path at a suppressed site.

## 3. The whole-side estimate on the torso

For any b listed blocks of G through circumference \(a\le d+1\), bridges allowed, the proof of [the two-pass bound](whole_pole_charge.md) gives
\[
       \sum_B |V(B)|\le(s+b)
           \exp\left(O\left(\sqrt d+
                        \ln(2d)(W+\sqrt{aW})\right)\right).       \tag{3}
\]
Here we need to allow losses on edges as well as at vertices. We detail the changes.

* The aggregate cost of f skeletons and their children in the list is through \((s+b+f)\exp(O(W+\sqrt{aW}))\) by (2), the polygon cap and the [antichain argument](shared_pole_phases.md#2-unpriced-branching-overhead). A skeleton cycle lifts inside its block in G so the logical circumference cap applies. Every child open side consumes a separate component after paying the contact sites, except for the listed block-entrance and cross-block incidence charges there. Passing to arbitrary lists by tree depth costs \(O(d+1)\), covered in W.
* Fix the entrances I of these b blocks. For each B use the same hanging material as in §2, including all physical one-contact attachments. Mark a B vertex red if that material sends an edge to \(S\cup I\) or the vertex has a direct incidence to S. Mark a **B edge** red if its private interior sends an incidence to S. The marks are permanent within this block calculation. Neither kind includes edges from a boundary vertex through some other link not being restored. A rooted side counts its open red vertices and all red edges of its own side. These items can only disappear on descent and are disjoint between incomparable sides of B.
* As in [the three-round payment](whole_pole_charge.md#3-at-most-three-rounds-of-projection), take occurrences with at least three inward G edges at one pole. Pay occurrences with a block entrance openly and ones with at least \(N/4\) physical open sites separately. With zero red items a strict comparison is impossible. For **at least four** red items keep the whole side with both poles and restore the open hanging parts. The same test works for each partial payment of the poles. With both poles paid omit the possible direct G slot on the pole pair, thus losing at most **one** red edge item. All remaining red items still contribute different original physical incidences to the paid set. Each unmerged high pole has at least three incidences, and only the other pole can require leaf pruning. A duplicate after folding gives price two. Otherwise a forced dyadic yields the actual opening between different names. The path price is at most \(L+2\). The unpaid pole matching repeated three times costs \(O((s+b)\ln^3(2L))\) per depth. Open privacy still holds for red edges, since the represented components of different G edges have disjoint interiors outside S.
* The remaining exceptional occurrences have at most three red items. Under each first such occurrence every later exception has at least one of these items, so at most three occur at a given depth in its subtree. This is the only change to the second pass.
* The ordinary steps before a first exception use just G. Binary high choices preserving the forbidden-pole condition number \(O(\sqrt d)\) per descent by [the free path payment](whole_pole_charge.md#4-count-the-portions-with-no-exceptional-branching), which compares only G lengths. At the \(O(\ln(2d))\) band changes use the first bullet. Recording depths costs \(O(\ln^2(2d))\). Now [the two passes](whole_pole_charge.md#5-just-two-applications) give precisely (3).

In particular for
\[
          a\le \lceil C_0\sqrt d\, W\rceil+3
                \quad\Longrightarrow\quad
          \sum_B|V(B)|\le (s+b)\exp(O_{C_0}(\sqrt d+ W^4)).       \tag{4}
\]
Indeed \(\ln(2d)\le C W\) and \(d^{1/4} W^2\le(\sqrt d+W^4)/2\). If the chosen cutoff is above \(d+1\), simply use that smaller cap. These statements work with any larger W as well.

## 4. A better estimate at one rigid skeleton scale

We first need the four-side estimate on a **genuine** connected logical subgraph of a simple 3-connected graph, with at most four marked sites containing all its missing incidences, full private physical slots at strict order and path length through k. Give its slots a true upper cap J. With \(w=\ln(3+k+\ln(2+J))\), its logical order is at most
\[
                           \exp(O(\sqrt k+w^5)).                  \tag{5}
\]
This is the first step of [the earlier whole-graph transfer](whole_pole_charge.md#6-whole-graph-consequence-and-the-lower-gap) with J unrestricted. The verification of its parameter dependence is useful here. Use the recurrence of [the four-side argument](expander_light_volume.md#4-one-threshold-then-a-smaller-length-cap) at successive scales l decreasing by factor \(0.95\) from k, with J fixed. At \(l\le Cw^8\) that earlier estimate gives log cost \(O(w+\sqrt{l w})=O(w^5)\) directly. At larger l use cutoff \(\lceil\sqrt l\,w\rceil+2\). Every cut in this stage costs \(O(l^2+1)\) sites. Apply (4) at its earlier small blocks, taking the cut as physical labels and all surviving logical vertices as anchors. Edges between deleted sites can simply be ignored. This is a torso of exactly the required kind. A physical path off the cut has at most k complete slot traversals between visits to logical sites, plus at most two partial slot portions. The latter admit a cap of \(O(J^2)\) each, as checked below. The corresponding W is \(O(w)\).

For the partial-slot check, every vertex of a slot is on a pole passage apart from any hanging pieces, which strict comparison already forbids. Every cycle in it has length through \(2J\) by two approaches within its nonbridge block, since every edge of a slot in this application lies on a pole passage. Any partial path entirely inside the slot has ends at distance at most \(2J\), by connecting them via one pole using the through witnesses. Closing at successive visits to this short connector bounds the path by \(4J^2\). Thus one may always use \(L'=(k+2)J+8J^2\) in (4). For a small three-contact restart the same argument applies with the old J.

The light-side split in the four-side proof is purely at logical path lengths. At most \(\exp(O(w))\) choices per paid continuation are needed, since there are only polynomial factors in \(l+\ln(2+J)\); the exceptional four-side comparison uses the original three-neighbor property. By (4) the terminal and restart charges at this scale have log cost \(O(\sqrt l+w^4)=O(\sqrt l)\), and the \(O(1+\sqrt l/w)\) continued steps cost \(O(\sqrt l)\) altogether. Sum these logarithmic charges over the geometric decreases, paying the base case once. This proves (5).

Now improve (2) to
\[
            \sum_T |V(T)|\le(s+f)\exp(O(\sqrt k+W^5)).            \tag{6}
\]
Use its first three steps unchanged. In step 4, each small restored light side with its three contacts now costs \(\exp(O(\sqrt k+W^5))\) by (5) at logical path cap \(5k/2\) and price cap \(L+2\).

At any stage after paying R, **the remaining T graphs together are themselves a torso** of the type in §1, with R paid in X and Y now the surviving skeleton vertices. Here is the two-contact verification. A path in X off R joining two surviving skeleton vertices can be projected onto the old G at its successive anchor visits. It cannot pass between two selected blocks because their entrances were paid. Within a block an off-block excursion cannot join different sites, and an occurrence cannot be left through the paid poles of its entering link. Between successive visits to surviving skeleton sites a projected path therefore stays in one T link, and its two ends are adjacent in T. A used marked site on such a path is impossible since it is in R. Conversely a surviving T edge still has a lift missing R. Even a link whose interior met I was omitted with both ends paid in §2. For the component test, an off-skeleton component reaching surviving sites through two **different** links cannot combine them without passing an anchor of T. In detail, after removing all T sites in the selected occurrence, the different link interiors in the block are disconnected from one another. The material outside the block touches at most one block site per component, and the original components off Y meeting two anchors already belonged to one G edge. Thus any off-skeleton component that sees the new retained set meets at most two of its sites. This verifies the representation even for a triangle on surviving sites. Just proving that all possible contacts are pairwise adjacent would not suffice.

Take \(h=\lceil\sqrt k\,W\rceil+2\) in the last step of §2. Bound all earlier blocks through h **together** by (4) on this new torso. Their number is at most \(|R|\exp(O(W))\) by the heavy count and the at most four additional large-order chains. Its logical path cap can be taken as \(\max(3,\lceil5k/2\rceil)\), since each component lies within a selected skeleton. Use the smaller of that cap and L. The actual L remains valid since R contains S. The log cost for the orders above the factor \(|R|\) is \(O(\sqrt k+W^4)\). Pay all hanging light sides by their new bound, again only at the terminal step. On a continuation just the selected approaches and cycles are added, enlarging R by a factor of at most \(\exp(O(W))\) as before. The number of rounds is \(O(1+k/h)\). This proves (6), using (4), **which only used (2)**, at the smaller logical threshold.

## 5. All the blocks without a circumference restriction

For any b listed blocks of G we now have
\[
                  \sum_B |V(B)|\le (s+b)\exp(O(\sqrt d+W^6)).
                                                                  \tag{7}
\]
Use the proof of (3) with one change to its first and last bullets. Group current parent occurrences by their **actual logical through-price bands**, not just their position in the tree. In band \([t,2t)\) a rigid skeleton has circumference through \(4t\). A circuit through the entering edge opens directly. Otherwise lift it in the represented side, add the entering edge and take two disjoint approaches from the entering poles to distinct cycle sites. The path using the longer arc has length at least half the circuit size. These approaches are in the 2-connected completion and need not use the entering edge since its ends are the starts. A bundle has order two and the same argument bounds the length of a polygon. Hence (6) replaces the log factor \(O(W+\sqrt{aW})\) in the first bullet of (3) by \(O(\sqrt t+W^5)\) for these parents. When \(4t>d+1\), use just \(d+1\) as the circumference cap. The polynomial depth enlargement and the child count still cost only \(O(W)\) in the logarithm.

In (5) of [the two-pass argument](whole_pole_charge.md#4-count-the-portions-with-no-exceptional-branching), include the band indices and the numbers of bits consumed by each band. This still takes \(O(\ln^2(2d))\) extra bits. For every fixed record each band is entered at most once. The sum of its transition costs in the logarithm is at most
\[
                 O\left(\sum_{t=1,2,4,\ldots,\ t\le d}
                                     (\sqrt t+W^5)\right)
                              =O(\sqrt d+W^6).
\]
Use the worst single multiplier over all bands, adding the number of bands as a factor if needed, in the fixed number of final calls to count children and skeleton sites. The two applications and the red-site and red-edge payments of §3 stand without change. This proves (7).

Finally, at the original cut S take the rooted block trees of G, one entrance per component. The number of components is \(O(s)\). Heavy blocks in the restoration convention of §2 number at most \(s\exp(O(W))\), by the same two projections at minimal heavy sides and tree depth through \(d+1\). For this count no three-neighbor assumption is needed. Bound their total orders by (7). Temporarily adding their sites and all component roots to the cut pays the number of maximal light sides by the component estimate. Each such open side survives as a separate component.

There are at most six leaves in each such side. At most two can send an actual incidence to S. At each other leaf the whole open physical restoration is full except for the possible attaching joint. Thus it needs at least \(N-1\) open sites by strict comparison, allowing at most four disjoint such leaves. The argument counts any label incidence from a private edge interior in the appropriate leaf. The block depth is through \(d+1\), so at most \(6(d+1)\) blocks occur per light side. Now (7) applied to all these blocks bounds the total order by \(s\exp(O(\sqrt d+W^6))\). Singletons are paid by the component count. Since
\(W^6\ll \ln^6(2+d)+\ln^6(3+\ln(2L))\) and \(\ln^6(2+d)=O(\sqrt d)\), this proves (1).

All references to paid sets in this proof concern distinct actual vertices. A logical path is enough for the depth budgets. Every power projection and degree comparison uses the corresponding physical material in X. The proof never requires the prices of a virtual link of an intermediate tree to be bounded by the number of retained vertices.

[Controls](retained_sites_check.py) and [receipt](retained_sites_check.txt) include repeated suppression, contacts at previously marked edges, root passages and dyadic band sums.
