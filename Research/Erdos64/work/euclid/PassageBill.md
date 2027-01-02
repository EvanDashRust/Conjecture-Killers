# A linear price for all visits in pair-moderate owners

2 January 2027 UTC. **Conditional theorem.** This addresses the repeated visits left out of [Archimedes, SpineRetention §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/0468e13bf820c5933c33ea22a2af6df7c6ef1ced/Research/Erdos64/work/archimedes/SpineRetention.md#6-limits). The proof bounds the price of the original visits, even when the subgraph retaining the spine would delete them. Its main tools are [remote sites in a block](RemoteBlock.md), an incidence tree with just one chosen occurrence per actual label, and a comparison using only two or three terminals on a chain. The successive constants have not been numerically evaluated.

## 1. Result and precise imports

Take an actual shortest spine Q of length d in a receiver in the true one-defect minimum H. Write \(s=d+1\). Use any subfamily of the components Z of \(H-V(Q)\) meeting the following conditions. Their tests with all incident labels on Q have order strictly below N. Every proper price is at least the corresponding Q separation. Use labels \(L_Z\) and actual proper minimum and maximum \(d^Z_{xy},p^Z_{xy}\), between distinct labels, with nonempty interior wholly in Z. Fix \(R\ge1\). Assume, at **each** true pair in each selected owner,
\[
                         p^Z_{xy}\le R d^Z_{xy}.
\]
An owner with fewer than two names has no proper passages and can be ignored. There is no ratio cap between unrelated pairs. Let \(M_Z\) be the numerical minimum spanning tree cost on \(L_Z\) weighted by the proper minima. No tree in the ambient graph is assumed to realize these minima simultaneously.

**Claim.** With the written inputs below,
\[
                              \boxed{\sum_Z M_Z=O_R(s).}                 \tag{1}
\]
Consequently every family of proper passages in the selected owners with disjoint ordinary interiors and each label used at most twice per owner has total length \(O_R(s)\). In particular this holds on one actual longest terminal path, in either order on Q and with any number of visits to one owner. This conclusion follows from [Mabel, shared_leviathan_tree §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/shared_leviathan_tree.md). Split the endpoint multigraph into three matchings. On each matching extend the actual disjoint paths to an ordinary spanning tree with one pendant incidence per true label, then prune. Its total length is at most \(R M_Z\) by covering its edges with the paths for the numerical minimum tree. The steps for different matchings are separate. Also, writing \(\bar d^Z\) for distance with all labels restored and **without any Q edge**,
\[
                    \bar d^Z_{xy}\le d^Z_{xy}\le R\bar d^Z_{xy}.        \tag{2}
\]
Indeed take a single leaf tree as above and apply its ordinary distance triangle along consecutive label visits on a shortest restored route. The direct tree route is proper and each intermediate tree distance costs at most R times the corresponding proper price.

We use the following external statements, which remain **hypotheses of the implication**.

* The three price and separation inputs of [RemoteBlock](RemoteBlock.md), including its fixed-visit conventions.
* [A HubDescent §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/74bf048e2075acdb80d24ca30f89e5a8de326a15/Research/Erdos64/work/archimedes/HubDescent.md#7-a-reusable-count-of-branches). With common labels on Q there are \(O_R(s)\) disjoint full rooted regions having only their one gate loss, at least three label incidences and the pair bounds. Apply it only after setting aside the possible defect.
* [A LabelExpenditure](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8ef6a4f7d845eca7cb9eaf2dd68ff13415d1262/Research/Erdos64/work/archimedes/LabelExpenditure.md) and [A SpineRetention §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/0468e13bf820c5933c33ea22a2af6df7c6ef1ced/Research/Erdos64/work/archimedes/SpineRetention.md). These use the local one-apex chain, the guarded signed tests and the marked physical circuit argument. We spell out what is needed, before any sparse deletion.
  1. \(\sum_Z |L_Z|=O_R(s)\). Partitioning at **all** cuttable connector blocks of §4 gives \(O_R(s)\) connected pieces, counting the cuttable blocks with their light subtrees as pieces too. There are \(O_R(s)\) joint occurrences including multiplicities. Ordinary edges and label incidences are assigned once. The pieces are chains with boundedly many distinct names, single connector blocks with at most two label incidences per light branch, or sites with their light side blocks. In the last case each such block has the same light-child property. Every piece has bounded depth in the block or site splits of §3, using bounded-name leaves. An ordinary block belongs wholly to one piece.
  2. For a family of \(O_R(s)\) pieces of fixed such depth and fixed leaf name bound, with ordinary edges disjoint, all shared sites frozen, and total low plus marked count \(O_R(s)\), the sum of their greatest proper prices is \(O_R(s)\), assigning zero for fewer than two names. This uses §3 (4), including its damage allowance. The bounded-price pieces cost a constant per piece.
  3. The marked separated-class inequality §2 (2) charges \(\sum m_i D_i\ll s+\sum z_i\) at fixed within-test cap \(K D_i\), class separation \(D_i\), at least two classes, and \(O_K(D_i)\) true labels. Every shared ordinary site must be marked. These are tests at possibly unrelated scales, with no smallness condition on each separate damage ratio.

All restrictions below inherit the true-pair bound on surviving proper pairs, since a restriction only reduces the maximum and increases the minimum. Neither arbitrary-price interpolation at prescribed vertices nor Broken Chain is used.

## 2. A tree carrying the prices to be paid

In each ordinary block-site tree attach **one** pendant edge per different true label, choosing any one of its incident ordinary feet. Keep the minimal subtree spanning these leaves. Call the retained incidences and nodes active. Ordinary site nodes are distinct even inside a block. Include bridges as blocks and allow a one-site owner. Each active block B has \(b_B\ge2\) different active sites on it, its gates. Put \(c_B\) equal to its circumference, or two at a bridge. Let
\[
             M=\sum M_Z,\qquad
             W=\sum_Z |L_Z|+\sum_B b_B c_B .
\]
Deletion of the block node splits the chosen leaves into \(b_B\) nonempty directions. At least \(b_B-1\) different edges of the numerical minimum tree join different directions. On one such tree edge, every traversed nonbridge block can independently supply a path of length at least \(c_B/2\) between its different gates, by approaching a longest cycle disjointly. Bridges give one each. The resulting route is simple along the block chain. Therefore
\[
              \sum_B(b_B-1)c_B/2\le R M .
\]
Thus \(W\le(4R+1)M\), using \(|L_Z|\le M_Z\) since each proper length is at least two.

Give an active site-block edge length \(c_B\) and a pendant edge length one. Suppress degree-two nodes, adding lengths. This is a weighted tree with leaves the distinct chosen labels and total cost W over the owners. A tree route bounds an actual ordinary access price from above by using shortest links inside its blocks.

At each branching node, for each incident direction take the distance to the nearest leaf in that direction. Their sum over all branching nodes and directions is at most \(5W\). For completeness root at a leaf, and at nonroot internal nodes let H be the mean downward cost to a randomly chosen child plus its recursively defined H, with H zero at leaves. Summing H over all nonroot nodes costs at most W by the factor at most one half on each child. The total downward distances are at most \(2W\). A reverse direction can use a cheapest sibling after paying the parent edge. Summing the means over other siblings counts each downward cost once, giving \(3W\) for reverse directions, including the root edge. The two-leaf case needs no branching estimate. This is the direction count in [M shared_leviathan_ears §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/shared_leviathan_ears.md).

There are \(O_R(s)\) branching nodes and incident directions. We will connect all chosen terminal leaves **without Q edges** for a total cost bounded by \(o(W)+O(s)\), where the precise adjustable constants are given in §7. Walks in this connected network can visit other labels. This is why (2) is needed.

## 3. Networks at branching blocks

Take the active blocks with \(b_B\ge3\), all nonbridges. Denote the local parameters by b and c. Different such blocks have disjoint edges. For each gate g choose a real outward access of length \(a_g\) to a chosen leaf in that direction, off B apart from g, bounded by the direction cost of §2. The accesses of different gates of this block are disjoint, with distinct true terminal labels. They are used as individual price comparisons. They need not be private across different blocks. Fix \(A>1\), and call a gate near when \(a_g\le Ac\). Then
\[
              \sum_B c_B\,\#\{\text{non-near gates in B}\}\le5W/A .
\]
A non-near gate can be linked to one anchor at cost at most c. At a block with at most one near gate this pays the entire connection using at most one link per non-near gate. Henceforth take at least two near gates.

At each nongate site of B consider all off-B ordinary branches there with the joint restored, together with its direct true label incidences. They cannot contain an active chosen incidence, or the site would be a gate. If there are at least three actual label incidences, omit this whole side at cost one lost site on B. There are \(O_R(s)\) such sites in total by the rooted-region input, since all these sides, including their different nongate joints, are disjoint over the chosen blocks. Indeed a component of the block-site tree outside the active subtree has just one attachment. A possible occurrence of the original defect costs one additional side. Gates themselves are marked and no attached parts at a gate are used in this block test.

At each remaining nongate site v with a used label let h be the greatest of the individual minimum v-to-label approach prices inside its side, using no other label. A direct edge costs one. Take H large depending on A and R. We claim that the number of sites with \(h>Hc\) is \(O_{R,A}(s)\). For such a site choose a label x attaining h. One of the two near gates has chosen leaf different from x. Every indicated approach can be extended through a shortest B link to that leaf, independently of the particular approach. The resulting proper maximum bound gives
\[
                    p_{vx}\le R(h+c+Ac)\le 2Rh
\]
for \(H>A+1\). Drop the other label incidences on the side. There were at most two total. The test on v,x has bounded loss including both ends. The connected signed input gives an interval of excess at least \(\gamma h/2\) on taking H sufficiently large. These supports outside v and Q are private. On each B with two or more such offers, project to one formal center connected to their true labels. Every edge is cyclic on adjoining Q, even for equal labels. A circuit can join the two projections at cost at most c using a real path in B, paid out of half the excess for \(H>8/\gamma\). Thus even-set averaging charges \(\sum h=O(s)\) over these blocks. At most one further site per block is uncharged. This proves the count. Omit all such long sides at cost one low site per omission.

Write X for B with all remaining nongate sides and their actual label incidences, restoring each label as a single site. It is strict. Label-free ordinary attachments may be kept. Across B the low and marked count **off the labels** is \(O_{R,A}(s)\). Let k be the number of remaining names. Proper label-to-label prices are at most \(R(2H+1)c\), since the approaches of the two names join through B or can be simplified at a shared joint. The same bound up to a fixed factor holds for near-gate to near-gate paths in B by extending to the two corresponding leaves, and for any near-gate to label path without intermediate labels. In the last case extend to a chosen exterior leaf at this gate when its name differs from the target. If the names coincide, use a second near gate with a different leaf and the ordinary longest-path triangle via that gate. Take the graph on the ordinary part plus the one target label for this triangle. Paths between the two gates used in that triangle must avoid the target internally. To make this explicit, approach the tested path from the second gate through the connected ordinary graph to its first hit. The continuation toward the first gate avoids the target and the other continuation ends at the target. All proper caps follow in the original owner. By Q geodesicity the k names lie on an interval of length \(O_{R,A}(c)\).

Group names with the same singleton projection on B, giving any multiple-projection name its own class. Each class has size at most two by the light-site restriction. For two different classes use two different projections and real disjoint arms. A longest B traversal shows that their proper maximum is at least \(c/2\), hence the minimum is at least \(c/(2R)\). For \(k\ge3\) there are at least two classes. The marked separated-class input thus gives
\[
                            \sum_{B:k\ge3} kc=O_{R,A}(s).
\]
Bounded c costs a constant per block by the bound on k. This argument pays k even when b is larger than c.

Fix \(0<\epsilon<1\). Choose a maximal set Y of near gates pairwise at distance at least \(\epsilon c\) **in X including the restored labels**. All hypotheses of [RemoteBlock](RemoteBlock.md) hold with scale \(\epsilon c\) and a fixed K depending on \(R,A,\epsilon\), rooted at a near gate. Summing its conclusion gives
\[
                         \sum_B (|Y|-1)c=O_{R,A,\epsilon}(s).
\]
At bounded scales simply pay \(O_{R,A,\epsilon}(1)\) per gate. Connect Y by shortest B paths at cost at most \((|Y|-1)c\) and link remaining near gates to Y using distance in X. With the non-near links the total fixed network cost at all branching blocks is at most
\[
                   B_0\le (5/A+\epsilon)W+O_{R,A,\epsilon}(s).          \tag{3}
\]
The use of X is essential. It permits genuine visits to labels on private attachments. No edge of Q is purchased. These fixed networks touch later tests only at ordinary gates or true labels. All participating gates are marked for those tests.

## 4. Subdividing the remaining chains

In the active tree the ordinary blocks of active degree two occur on the segments between leaves and branching nodes. A segment may have no such block. The terminal incidences originally selected each cost one, and every branching site already connects all its directions at one real vertex. It remains to connect the two ordinary end gates of each nonempty block chain. End gates can be active branching sites, sites on branching blocks or feet of terminal choices. They are distinct along a nonempty block chain by the tree property.

Use the partition of §1, item 1. Along a chain take consecutive blocks in the same piece as one cell. Include all ordinary portions of this piece hanging at interior sites of the cell and its assigned true label incidences away from the two end gates. Omit all other incidences at these end gates. Here an interior site includes any nongate site of a traversed block. A cell contains every edge of each of its chain blocks. At an interior site any omission must be at a joint with another piece, since an off-chain component containing an active leaf would make a branching node. A contact edge assigned to another piece also has its foot at such a joint. This accounts for all ordinary directions. No site carrying an omitted direction needs more than one charge in that cell.

There are \(O_R(s)\) cells. A change of piece on a chain uses the intervening shared ordinary site. A site internal to one active chain cannot be internal to another one. The number of initial segments is \(O_R(s)\), and the available total of shared joint occurrences is \(O_R(s)\). End gates account for two more charges per cell. Thus the sum of ordinary low and shared-site counts over the cells is \(O_R(s)\). Different cells only share marked gates and true Q names. A cell has bounded split depth with bounded-name leaves. A subset of a bounded-name piece still has bounded names. In the single-block or distinguished-site case of §1 the cell keeps whole blocks, possibly omitting hanging directions and label incidences. The same central splits work, ignoring empty children or beginning inside a child when the center is absent.

Group consecutive cells into panels as follows. Take a shortest nonempty initial group seeing at least two different true labels, restart on the remainder and append any final group with at most one name to the preceding panel. If the whole chain sees at most one name keep it as one panel. Thus any chain with several panels has at least two different available names on **each** panel. For each panel take the union of its cells with precisely their assigned incidences. At most two bounded-name portions (a prefix and a suffix with at most one name each) flank a single bounded-depth cell. The panel has bounded split depth too. Split at the joining ordinary sites, treating direct incidences there as arms, and apply the preceding block/site descriptions to the resulting branches. Even at a high-degree joining site the branches of a bounded-name portion still have at most that many names. Count internal joint losses from the cell sum, and mark both panel gates. The sum of losses plus marks remains \(O_R(s)\).

Write \(P_i\) for the maximum proper price of panel i, zero when it sees at most one name. Its assigned edges are used only once, and the ordinary sets are disjoint apart from gate sites. Item 2 of §1 gives
\[
                              \sum_i(1+P_i)=O_R(s).                     \tag{4}
\]
The proof does not sum prices of all possible visits across a block. It uses that fixed-depth charge only for the **one greatest proper price in each panel**.

## 5. Reduce a panel to at most three portals

Let u and v denote the two ordinary gates of one panel. Keep the panel unchanged if it has at most one true name. Otherwise take the ordinary union F of all proper passages between its different names. By the [one-joint hull proof of V877](https://github.com/EvanDashRust/Conjecture-Killers/blob/51c46717a1fd13418078003947aadd233839cf0c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-877.md), F is connected, contains every label incidence foot, and each ordinary component outside F has exactly one joint in F. Use \(w_u=u\) if u belongs to F, or its component's joint otherwise, and similarly for v.

The ordinary distance in F between any two of its sites is at most \(3P_i\). Use two witnessing proper paths. If their open parts meet, use the corresponding subpaths. Otherwise a shortest connector between their ordinary parts extends at its ends toward distinct true labels. It therefore lies in F and costs at most \(P_i\). Each site of F can reach any prescribed used label by a path of length at most \(2P_i\) with no other label, as in [M shared_leviathan_depth §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/236cf814ed4d26b9329e5932d26582efacbd4e14/Research/Erdos64/work/mabel_ii/expansion/shared_leviathan_depth.md#3-exposing-one-stem-of-a-child).

Keep the gate-side ordinary components with their edges to the joints. In F keep one short ordinary link between these two joints and one short path from the first joint to a chosen true label, including just its last incidence to the label. Different links may meet. This costs at most \(5P_i+2\) possible losses. The retained ordinary part stays connected and includes both gates, also when both are in one gate-side component. Its only remaining label is the chosen one. This step uses the physical panel as a subgraph, never a new minimality hypothesis.

The resulting test \(X_i\) has two or three distinct portals \(T_i\), namely u, v and its one retained true label if present. Put \(\Delta_i\) equal to their largest pair distance **in \(X_i\)** and \(p_i\) equal to the largest simple price between its portals, allowing other portal visits. Write \(\Delta=\sum\Delta_i\). By (4) the total of all marked sites and actual low sites including the retained labels is \(O_R(s)\). Mark every portal. Inside the original panel, either gate can reach any chosen original name without another label at cost at most \(\Delta_i+2P_i\) when the panel had at least two names. Indeed take the part of a shortest path toward its one retained label up to the gate's joint, then an indicated short approach, simplifying if needed. A route to the label must reach that joint, since all label feet are in F.

**Cap on the sum of portal maxima.** At each gate of panel i specify an access to a true label on its outward side with its ordinary interior disjoint from the panel. At a neighboring panel use the preceding bound and choose a desired name there. At the end of the whole chain use a selected leaf in a different direction from the chain. A branching block supplies an actual connection inside that block to the chosen outward direction. If the chain ends at a chosen leaf, just use its one incidence. The costs \(a_i,b_i\) can be chosen with
\[
                     \sum_i(a_i+b_i)\le O_R(W+\Delta+s).              \tag{5}
\]
Indeed, a neighboring panel pays its \(\Delta_j+2P_j\) at most twice. At a branch in the suppressed tree use the least outward cost among directions other than the one just entered. The sum over incoming directions of those minima is at most the sum of all outward costs, by averaging over the other directions. At a block these costs already include a c allowance for crossing to the chosen direction. Apply §2. Pendant edges and the two-leaf case cost \(O_R(s)\).

The two access paths for **one** panel may be required to end at different names e and f. For a one-panel chain, the selected leaves in the original active tree on its two sides are different. Otherwise at least one neighboring panel offers two names, so the choices can be made distinct. Their ordinary portions on the two sides are disjoint. They avoid the panel except at their assigned gates. These access choices are made separately at each panel.

For a simple elementary segment in \(X_i\) between different portals with no portal internally, its length is at most
\[
                          2R^2(a_i+b_i+\Delta_i).                     \tag{6}
\]
For u,v extend at the two gates. The resulting proper route has distinct ends e,f. Its length is bounded by \(R^2\) times the corresponding restored distance by (2), in turn at most \(a_i+\Delta_i+b_i\). The shorter **walk** giving this upper bound can pass another label. It is used only to upper-bound a distance. For u and the retained label l, extend at u if \(e\ne l\). If \(e=l\), reach the segment from v through the connected ordinary part of \(X_i\) up to a first hit. The two continuations to u and l bound the original length by their sum. These paths can each be extended as above, since \(f\ne l\). The v case is identical after interchanging gates. Thus (6) holds, even when an exterior access uses precisely the terminal label exposed inside the panel. Splitting at all portal visits costs at most two elementary segments, so
\[
                          \sum_i p_i\ll_R W+\Delta+s .                 \tag{7}
\]

## 6. Use the two- and three-portal tests together

Combine the Q edges, the purchased fixed block links of §3, and the selected pendant incidences. For each panel place a new abstract star with a separate center and edges to its two or three actual portals. No panel edges themselves are used in this skeleton. The two gate vertices are distinct and lie on opposite sides of this segment of the original tree. **After removing any one star center, all its portals are linked to Q.** Each gate can continue outward in the active tree to a chosen leaf on that side, using fixed connections in branching blocks or the other stars. The optional third portal is already on Q. The two-leaf case also has both of these outward paths. Thus every star edge is cyclic.

Give the fixed edges cost minus one per occurrence. Any visit of a simple circuit to a panel center uses two different portals. By the frozen connected estimate choose a route inside \(X_i\) for those two, of value at least
\[
            \gamma\,\operatorname{dist}_{X_i}(u',v')-\eta p_i
                                           -C_\eta(1+z_i),
\]
where \(z_i\) counts all low or marked sites of this final test. Choose \(\eta>0\) fixed. Each circuit takes at most one route per panel. Its variable sections avoid the portals and all shared visits. The fixed networks and pendant edges outside the panels meet them only at such sites. As in RemoteBlock §3, a nonnegative total would yield a real dyadic. A visit passing internally through the third portal is harmless only because that visit is frozen. This reasoning is for each simple circuit separately.

Take a uniform binary even set of the skeleton and decompose it into simple circuits. The even degree at a star center is either zero or two, so the entire decomposition uses that center at most once. At each panel some portal has distance at least \(\Delta_i/2\) to every other portal, by the distance triangle on at most three points. Its spoke belongs to the even set with probability one half, since it is cyclic. The expected sum of used distances is therefore at least \(\Delta/4\). Fixed costs together are bounded by \(d+B_0+\sum|L_Z|\), even charging all of them. Hence
\[
                    \gamma\Delta/4 \le B_0+O_{R,\eta}(s)
                                                +\eta\sum_i p_i .      \tag{8}
\]
The sign test is linear in the circuit's own costs. No random choice of a physical passage jointly serving several different circuits is invoked.

## 7. Absorb the error and interpretation

For any fixed \(\tau>0\), choose first the constants in §3 so that \(B_0\le\tau W+O_{R,\tau}(s)\). Next take \(\eta\) sufficiently small in (7)–(8), giving
\[
                      \Delta\le C\tau W+O_{R,\tau}(s)
\]
with C independent of \(\tau\). In each owner use the fixed block networks, the original pendant incidences and a shortest \(u,v\) path in every \(X_i\). These connect all the chosen leaves in the graph with actual labels restored, **omitting Q edges**. Reusing an edge only reduces the cost of the resulting connected subgraph. Doubling a spanning tree of it and recording the true labels in tour order gives, by (2),
\[
                M\le 2R(B_0+\Delta+\textstyle\sum_Z|L_Z|).
\]
Take \(\tau\) small at the fixed R and use \(W\le(4R+1)M\). Absorbing the resulting term \(<M/2\) proves (1).

Let P now be a genuine simple path between the original two terminals in the receiver. All its edges outside Q lie on proper excursions, apart from possible chords between Q sites, excluded by geodesicity. Every Q site occurs at most once in P. For every fixed R, all but \(O_R(d+1)\) of the price on P lies in owners with a true pair of ratio exceeding R. In particular as \(|P|/d\to\infty\) the fraction so carried tends to one. This conclusion allows the long path to return repeatedly to a single owner. The high ratio need not be at the particular endpoints through which P visited that owner.

No large minimum, cheap exterior at a new minimum, or conclusion for a path whose off-spine bodies have additional omitted old contacts follows automatically. The theorem eliminates an arbitrary hierarchy **of pair-moderate owners** as an explanation of large detour in the stated two-ended setting. It leaves a hierarchy with its own high-ratio descendants. It depends on the listed signed, frozen, fixed-depth, cut and one-apex inputs. It supplies neither a uniform order bound nor an unconditional resolution.
