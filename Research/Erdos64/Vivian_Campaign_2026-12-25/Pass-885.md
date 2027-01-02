# Pass 885 — Broken Chain: localized dirty-loop switches and a uniform reserve paid by a deleted bank batch

Pass 884 gave virtual price credit at literal two-site layers, with a precise but potentially dirty terminal projection. Here the dirty walks are no longer a general loop-erasure black box. Every repeated gate is an actual local old cycle, and the intervals of these repetitions have an ordered, path-like compatibility structure. Switching a maximal disjoint set of them produces a clean physical path with its exact saved length. Independently, delete a *batch* of bounded-price ordinary pieces rather than one. The matching layer count can be chosen at an attained batch price while leaving a universal bank price margin. Thus the dirty witness must pay a real, uniformly large cycle bill; it cannot escape into an unspecified upper endpoint of the bank.

## 1. Literal layers: every dirty repetition is localized

Use exactly the band and actual two-site split geometry of Pass 884. Select q layers, in order between the true terminal s and t. Every new simple proper s,t path P crosses exactly one of the two split links of each chosen layer, and the crossings occur in their linear order: a cut separates the earlier from the later portion of the receiver. Write a split vertex y as y_L,y_R. Call that vertex dirty on P if both copies occur but its own link is unused. At its layer the other site's link is the actual crossed link. There is at most one dirty vertex at any layer.

Let [i_y,j_y] be the closed P-coordinate interval from the visit to y_L to the visit to y_R (they occur in that order). This interval contains precisely the one crossed link of its own layer. It cannot contain a preceding selected layer crossing, since it starts on that crossing's later side; it cannot contain a following selected layer crossing, since it ends on its earlier side. Its physical subpath therefore projects to an actual **simple original cycle** C_y: the two endpoints coalesce to y, the traversed link of the other site collapses, and no different selected interface can contribute a repeated unlinked vertex inside this interval. Indeed visiting both copies of a vertex at a different layer requires that layer's crossing between those visits, which is absent here. Original retained edges project injectively to old physical edges. The old cycle is simple and has price
$$\boxed{c_y=|C_y|=j_y-i_y-1.}$$
Moreover J(C_y), its old crossed-layer interval from Pass 884, meets the **selected** layer set at exactly the one layer of y. It may cross further unselected layers, which are not inferred to be absent.

In the split graph replacing this very interval by the still unused actual edge y_L y_R is a legitimate simple-path shortcut. Its endpoints are distinct physical sites; its interior disappears; it cannot touch another path interior. The new terminal price decreases by exactly c_y, not by the price of an arbitrarily chosen alternate path. The replacement uses the opposite link at this layer, and the count of crossed layers still equals q.

## 2. Exactly which dirty shortcuts can coexist

List dirty vertices by their chosen layer order. The starts of their P intervals are strictly increasing, as are their ends. If the layers are not consecutive among the chosen layers, their closed intervals are disjoint. Two overlapping dirty intervals from successive chosen layers necessarily have the strict interleaving pattern
$$i_1<i_2<j_1<j_2.$$
They cannot nest, since each contains its own unique crossed link in order and no other crossed link. The endpoints are distinct actual P sites.

Make the overlap graph of these intervals. It is a subgraph of a path: its components are paths of consecutive overlapping dirty intervals, including isolated vertices. Any independent set of this graph specifies mutually disjoint physical shortcut intervals, so the corresponding simultaneous substitutions in the split graph are legal. They preserve the actual endpoints and simplicity, and each selected link is genuinely unused before the changes.

Take an **independent dominating set** I of the overlap graph, equivalently a maximal independent set. Every chosen dirty vertex has its two visits joined by its own new link (and so projects to one visit after contraction). Every unchosen dirty vertex overlaps at least one chosen interval. By strict interleaving, exactly one of its two copies lies in the open removed part of that chosen interval; if both neighboring intervals are chosen both visits may disappear. Thus it no longer creates a dirty projection. A vertex with no original repeated unlinked copies cannot become dirty by these deletions: no new vertex is visited. The resulting actual split path is therefore **clean**.

We have proved for every such I:
$$\boxed{\text{actual clean old terminal price}
=|P|-q-\sum_{y\in I}c_y.}$$
The subtraction of q accounts for one crossed split link at every selected layer, including the new link at a switched layer. The sum of c_y is the saving in the actual split path. This gives a concrete family of different simple old path prices, not just one edge-simple old walk decomposition. The projected old cycles of different chosen intervals may share originally split sites after projection; that does not invalidate the simultaneous substitutions, which were made on disjoint *actual split-path intervals*. We claim no simultaneous traversal of those old cycles themselves.

Let I₀ denote the isolated dirty vertices and I₁ the nonisolated vertices. On every nontrivial path component either alternating parity is maximal independent; choose the cheaper parity in actual c_y costs. Therefore some legal clean projection has total saving B_clean satisfying
$$\boxed{B_{clean}\le
            \sum_{y\in I_0}c_y+
                    \tfrac12\sum_{y\in I_1}c_y.}$$
For any bound C on individual localized old cycle lengths, this is at most C/2 times (number of dirty vertices + number of isolated dirty vertices). In particular neighboring overlapping repetitions do not have to be paid twice. This is a real price saving, not a degree-loss or abstract graph-matching estimate.

The interval claims also show why it would be wrong to say an arbitrary list of all dirty loops is simultaneously removable, or that choosing cheaper loops greedily without ensuring dominance necessarily yields a clean projection.

## 3. Delete an actual batch, with exact split count in its menu

Take a genuine maximal series ring of the true minimum, an unaffected actual receiver containing possible literal two-site layers, and a real ordinary bank B of bounded-price **physical ordinary components** (or nonbridge blocks first made individual real-joined components by legal reassembly). Use *charged* values X_j=1+L_j (one real joining edge), a_j=min X_j, b_j=max X_j, with all b_j≤K for fixed K. All these ordinary poles have a genuine consecutive price pair by the prior strict unit comparison. Use the ordinary full-third input b_j≥2a_j+2, whence their physical order w_j≥b_j≥2a_j+2. These are the named finite inputs of Pass 816; alternatively assume those actual inequalities for the tested bank. Retain at least three nonsingleton components after any deletion and preserve the actual receiver and optional genuine defect outside the deleted batch.

By the seed construction of Pass 816, whenever there are at least K pieces, the real bank charged sum contains an interval [l,u] with
$$ A_B=\sum_{j\in B}a_j,\quad B_B=\sum_{j\in B}b_j,
\quad 0\le l-A_B,\ B_B-u\le K^2.$$
Indeed use K genuine unit pairs and add the remaining full bounded menus. This uses no guarded large-n signed estimate. Choose a deleted subfamily J⊂B of h>K² pieces, also with genuine independent unit pairs. Set
$$ a_J=\sum_{j\in J}a_j,\ b_J=\sum_{j\in J}b_j,\qquad
             q=a_J+K^2.$$
The same seed argument on J shows that q is an exactly attainable **charged price of the entire deleted batch**: it lies within the certified interval [a_J+K²,b_J−K²], which is nonempty since b_J−a_J≥a_J+2h>2K². Fix these actual terminal choices in the original deleted pieces for every comparison. The whole deleted order exceeds the cost of splitting q two-site layers:
$$\sum_{j\in J}w_j-2q\ge2h-2K^2>0.$$
This is why the extra K² reserve is affordable, independently of the unknown receiver order.

Rejoin the retained series components using real links, omitting the deleted ordinary batch, and split any q of the candidate literal two-site layers in the retained receiver, as in Pass 884. The old ring-bank crossing cycle contribution of the deleted batch, when fixed as above, is exactly q in charged price units. Every clean shifted receiver path has the same q additive credit. Thus a new bank-crossing dyadic with a clean projection is an actual old crossing dyadic, impossible. The order is strictly smaller and all degrees qualify as in Pass 884, so some dyadic witness must occur.

## 4. The restored bank price is uniformly inside the interval, with genuine slack

Take any actual price t of the **surviving bounded bank pieces B−J** in a forced new crossing cycle. Restoring J at its fixed charged price q gives the old bank contribution t+q. It satisfies
$$\begin{aligned}
t+q&\ge A_B+K^2\ge l,\\
t+q&\le B_B-b_J+a_J+K^2.
\end{aligned}$$
Hence **every** such restored bank price, not just some favorable witness, is within the old certified interval [l,u], and has upper headroom at least
$$\boxed{\Delta_J=b_J-a_J-2K^2>0.}$$
This removes the "perhaps the dirty witness used an uncertified lower or upper fringe" escape of Pass 884. It is a uniform physical slack paid by deleting actual rich-menu pieces, not by assuming a larger bank or changing any remaining path choices. All pieces outside B and the split receiver are held at their actual witness choices throughout.

Now suppose a new crossing dyadic has a dirty receiver path P. Clean it by **any** independent dominating set of localized dirty-loop intervals from §2, leaving actual old receiver price |P|−q−B_clean. Restore the old bank at t+q+B_clean instead of t+q (charged convention unchanged). If B_clean≤Δ_J, this is within [l,u] by the uniform slack, and every such bank value is truly attainable independently of the receiver. The resulting old ring cycle is simple and has exactly the new dyadic price, impossible. Thus every available clean shortcut selection must have saving greater than Δ_J. In particular:
$$\boxed{
\sum_{y\in I_0}c_y+
             \tfrac12\sum_{y\in I_1}c_y>\Delta_J .
}$$
The cycles c_y are the actual localized old cycles from §1; no one is assumed dyadic or simultaneously traversed in the original graph.

This is stronger than merely saying there is an arbitrarily expensive dirty projection. The deleted real bank pays a fixed margin for **every** possible retained-bank witness, and the actual dirty geometry has an exact quantitative burden. If, for example, the relevant dirty cycles have a known common cap C, then a witness must have C/2·(number of dirty layers + number of isolated dirty layers)>Δ_J. A configuration in which even the maximum possible such bill is ≤Δ_J is refuted.

## 5. Combined sufficient contradiction in a literal two-site chain

With the above batch deletion, for **each** size-q selection of literal layers, minimality forces one of two concrete original phenomena:

1. A receiver-only internal cycle C with |C|+2|A∩J(C)| dyadic, where J(C) is its actual contiguous crossed-layer interval and A is the chosen subset. Price shift is positive and even. Internal cycles in any other component are unchanged.
2. A dirty bank-crossing path with actual localized cycles whose independent-cleaning bill satisfies the strict boxed inequality of §4.

If one can choose q layers avoiding all the internal near-power intervals of (1) and for which the potential localized cycles/overlap graph cannot pay (2), the new comparison is dyadic-free and strictly smaller, a contradiction. The conditions are explicit and finite and do not require exterior bank sign assumptions, arbitrary path simplification estimates, or a new unknown-order exponent. They also do not require that every selected layer satisfy the very strong clean-terminal-path guard of Pass 884.

This turns virtual price credit into a real budgeted **deletion test** for a long ordinary bank, not a bound on how large the receiver must become. The remaining hard part is showing a surviving giant receiver has sufficiently many literal two-site layers with the required exclusions or that another actual splitting/repair construction produces equivalent credit. We have not bounded the dirty-cycle prices universally or excluded old near-dyadic internal cycles across a long interval of layers. **BC-WEAK, BC-STRONG and the absolute class-length ceiling remain open.**

[Finite controls](check_pass885.js), [receipt](check_pass885.txt) verify localized dirty-loop price/simplicity, overlapping intervals and genuine simultaneous shortcut selections, their exact clean projections, and the uniform bank reserve in bounded gapped menu fixtures. The geometric fixtures may have forbidden cycles and low ordinary sites; they test the finite switching argument, not the existence of minima. The named ordinary-pole margin and unit-pair inputs are the only additional dependencies for the batch reserve.
