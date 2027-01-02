# Pass 884 — Broken Chain: virtual price credit at two-site layers, with exact dirty-path accountability

Pass 883 spends an existing identified joint to add exactly one edge of terminal price at the cost of one vertex. That eliminates all but a bounded number of physical articulations. The next possible source of **exact price credit** in a bridge-dominated receiver is a genuine two-vertex separator whose two sites can both be safely split. Splitting such a layer costs two vertices and adds exactly one edge to every terminal traversal that projects simply. The ordinary-bank deleted block is large enough to pay even this two-for-one operation. We give the exact additional witness alternatives, including a dirty projection that must not be silently treated as a simple original path.

This is a finite comparison; it does not assume a global expansion, a protected interval slope, or a bound on the unknown order. Its goal is to make the possible internal two-cut structure of the giant receiver pay for a physical deletion rather than merely bounding its size.

## 1. Literal nested layers and the degree-preserving split

Consider one actual full two-terminal receiver G in the true maximal series ring of H with distinct actual ports s,t. Suppose it has a sequence of disjoint literal ordinary separators S_i={x_i,y_i} lying between s and t. For clarity impose the following exact band model (it is sufficient, not claimed automatic).

* The ordinary sites other than the S_i and the two terminals are assigned to consecutive actual bands; include s in the first band and t in the last. Each separator separates the earlier side from the later side in this receiver. There are no edges in the original receiver inside a separator or between separator sets; each edge touching S_i goes to its adjacent side-band. There are no cross-band edges other than through the specified interfaces.
* Each x_i and y_i has at least two genuine incidences to its earlier side and at least two to its later side. They are original ordinary sites and not the original bivalent. Every other degree retains its actual full star, except the possible original defect.

One may use a more general literal nested separation whenever the same cut and incidence conditions below are verified; the band model avoids ambiguity when ordering the splits. For any selected set A of these layers, split both sites v∈S_i into v_L,v_R, putting their actual earlier/later incidences on the corresponding copies, and connect the copies by one new real edge. This adds exactly two vertices per selected layer, retains all other incidences, and gives each new ordinary site degree at least three. The resulting graph is simple and connected. Each selected layer now has a true two-edge cut in the receiver, consisting of its two split links. There may be other connecting routes in the whole H through the complementary series bank, which is kept separate for the price calculation.

## 2. Terminal parity determines the exact shift

Let q=|A|. Every simple proper s,t passage in the split receiver crosses exactly one of the two split links at every selected layer: the side change parity is odd and each of the two real links can be used at most once. Conversely an original proper s,t path can be lifted to the split receiver, inserting the split link when its incidence turn changes sides. In the original simple path there is exactly one such turn per selected layer: at most two separator sites can occur and the number of true side changes is odd. The lift is simple; its price increases by q.

For a new simple s,t path, contract the split links in its description, identifying both copies of each original separator site, and remove the zero-length repetitions along the used split links. Its projection is an actual s,t **walk** whose physical edge count is its new price minus q. Every old physical edge is used at most once, because it came from one unique retained edge of the split graph. The projection need not be a simple path.

A projection is **clean** if it never repeats an original separator vertex after that contraction. The only possible repeated sites are the untraversed split sites of selected layers: the path may enter both copies of y_i separately while crossing through the link at x_i. Every other original site is unsplit or is traversed once via its own split edge. Thus a clean projection is a true old proper s,t path and price translation by q is exact.

If the projection is dirty, erase closed subwalks at repeated vertices. Because the projected old edges are all distinct, this yields a true simple old s,t path P and a collection of simple original internal cycles with positive lengths c_1,...,c_j. They are edge-disjoint on this projection. There are at most q such cycles (each erasure removes a repetition of some originally split but unlinked site). The exact price is
$$\boxed{\ell_{new}=|P|+q+\sum_{l=1}^j c_l.}$$
No one of the internal cycles is a dyadic because all are genuine old H cycles. But their sums are not forbidden automatically. In particular the above parity observation is not enough to equate the two *sets* of terminal prices in the presence of dirty paths. The finite controls include explicit dirty examples.

One sufficient purely geometric clean guard at a layer is the following: in the original earlier-side graph with its two separator sites restored, removing the true starting terminal s separates x_i from y_i. Indeed the earlier part of a new s,t path, prior to its unique crossing, cannot visit both left copies. If it did, projecting its subwalk between those two visits would yield an original x_i,y_i connection avoiding s, even if some earlier split sites repeat. Such a connection is impossible by the stated separator condition. Therefore the untraversed vertex cannot occur on both sides. The analogous later-side guard uses t. Requiring either at each selected layer suffices for clean projection of every new terminal path. This is a strong guard (for example, genuine two independent rails separated after deleting their common start), not asserted for a general receiver.

## 3. Internal cycles project simply, even when terminal paths do not

An actual simple cycle contained in the split receiver crosses, at any selected layer, either zero of its two links or both (even side-change parity). If it uses none it stays on one side of that cut and cannot visit both copies of a split vertex there. If it uses both, the two copies of each involved vertex are consecutive along their traversed link and collapse to a single occurrence. Thus **every** such internal cycle projects to a simple original physical cycle. If it crosses r selected layers its actual price increases by exactly 2r, with 0≤r≤q. An original cycle can also be lifted, inserting each appropriate link at its actual incidence turns. The cycle is simple and each layer with a genuine crossing uses both newly created links.

Define J(C) for an actual simple old receiver cycle C as the collection of possible selected layers at which it crosses from one side to the other at both separator sites (rather than merely touching a site with both incident edges on the same side). For any split selection A its lift increases length by
$$\boxed{2|A\cap J(C)|.}$$
No special case of a shared hub invalidates this formula under the literal band assumptions: the split sites are disjoint actual vertices, and layer crossings are recorded by the true incidence turns. Along a linear band order the crossing layer set of an actual cycle is a contiguous interval of layers, perhaps empty. To see this, a cycle with sites strictly on both sides must use both actual gates on opposite turns, and intermediate separating layers between its two extrema must be crossed. A cycle whose extreme merely touches an interface without using its opposite side does not cross that interface.

Thus the potentially dangerous new internal dyadics are exactly old cycles with price
$$ |C|=2^j-2r,\qquad r=|A\cap J(C)|\ge1. $$
In particular any old odd cycle remains odd. This is a **different** near-power witness condition from the dirty terminal-walk alternative.

## 4. Spend two-site credit to delete an actual ordinary series component

Return to the actual cyclic ring of Pass 816. Choose a distinct ordinary physical component B with two ordinary bivalent internal ports and full interiors, and let a=d_B+1 be its charged shortest price. Suppose the retained ring still contains at least three nonsingleton components. Delete B and rejoin its predecessor and successor by one real join, retaining the actual defect elsewhere if present. Crossing-class cycle prices on the retained ring have lost exactly the removed component's selected charged price a when we compare with old cycles fixing B at its shortest option.

Assume the actual physical order of B satisfies
$$ w_B>2a .$$
This holds for ordinary nonbridge poles under the earlier strict finite full-third comparison used in Pass 816: p_B−2d_B≥3, w_B≥p_B+1≥2a+2. Alternatively require w_B>2a directly from the actual pole data; the following finite comparison needs no signed-price theorem.

Select **exactly a** of the literal split layers inside one other retained receiver G and perform the operations of §1. The resulting whole graph has order
$$ N'=N-w_B+2a<N,$$
and all completed ring degrees are full except the original optional defect. The new joins are between actual distinct ports as in Passes 816 and 819. The receiver remains connected and its true ports have unchanged exterior incidences.

By actual vertex minimality a dyadic cycle is forced. There are only the following alternatives.

* If it crosses the cyclic class and its new receiver passage is clean, then projection decreases that passage's price by a. Restoring the deleted ordinary component at its actual shortest price and its missing joining link adds exactly a. The projected old full ring cycle is simple (different component interiors are disjoint) and has exactly the same dyadic price. This is impossible.
* If it is internal to the split receiver, §3 gives an actual old cycle of length (2^j-2r), with (r=|A\cap J(C)|\in[1,a]). All other internal cycles are unchanged and dyadic-free.
* If it crosses the class and the projected receiver passage is dirty, §2 gives an actual old proper shortcut path and one or more genuine old receiver cycles. On restoring the deleted B at minimum the sum of their prices equals the new dyadic price. This does not reproduce a simple old dyadic and is a real remaining obstruction, not a licensed smaller comparison.

Thus for every size-a selection of split layers the minimum forces **either an actual even near-power internal cycle with the exact crossed-layer count or a dirty bank witness**. In particular if every possible internal crossing cycle has odd length (or more generally no old internal cycle of a relevant price (2^j-2r) crosses exactly r selected layers), and the selected layers have the clean terminal guard, then there cannot be a such layers. This is an absolute conditional bound on their number, paying only the bounded actual ordinary-bank block, even if the receiver itself has enormous order and degrees.

This expands the exact articulation credit of Pass 883: a one-site articulation split is already a universal clean one-price credit (one added vertex, no crossing internal cycle). A verified two-site layer uses two vertices per credit, affordable because a genuine ordinary deleted block has w_B>2a. Neither type is automatically licensed at a cut vertex with degree one on one side.

## 5. Every-subset coverage and a genuine dirty fringe

Fix m_s candidate layers and p=a with m_s≥p. In a regime where the clean path guard holds for every possible size-p selection (or it is otherwise certified), let the old internal cycles C of the untouched receiver be known, with their true interval J(C). For each such cycle let the allowed counts r be the integers 1≤r≤p with |C|+2r a dyadic. The selected sets A with |A∩J(C)|=r have exact count
$$\binom{|J(C)|}{r}\binom{m_s-|J(C)|}{p-r}.$$
Since every selection must have a forced internal near-power witness, their union must cover all \(\binom{m_s}{p}\) selections. In particular the sum of these counts over actual cycles and counts r is at least that binomial. This is a true interval coverage requirement on original physical near-power cycles, not a random independence inference. If layers can be chosen spaced so that no such near-power interval crosses a forbidden number of selected layers, the minimum is refuted. The number and span of those intervals remain uncontrolled.

In the dirty branch one can nevertheless charge an exact bank fringe. Let t_old be the attained old bank price after restoring the discarded ordinary component at its fixed shortest option and the missing link. Suppose the old bank has a genuine complete interval [l,u] containing t_old. In the dirty projection write C_old for the old simple ring cycle consisting of the projected simple receiver path and this restored bank, and S_loop=Σc_l>0 for its removed receiver cycles. The forced price equals C_old+S_loop. If t_old+S_loop≤u then use that actual exterior price from the same complete interval with the projected simple receiver path. It gives an old simple dyadic, impossible. Hence
$$\boxed{t_{old}>u-S_{loop}}$$
whenever t_old belongs to that certified interval. If it lies outside the certified interval, do not silently charge a fringe. The loop cycles are real and edge-disjoint along the dirty projection, but alternate paths achieving all their lengths on another simple receiver route are not asserted.

## Remaining target

Pass 883 proves bounded genuine identification credit; this pass gives a rigorous possible **virtual** price credit in 2-connected large receivers, at the exact cost the deleted bank can afford. The obstacle is now specific: force enough clean two-site layers and eliminate their even near-power crossing cycles, or bound the dirty-projection family with the actual exterior bank. We do not know that an arbitrary huge receiver has sufficiently many literal nested cuts of this kind, or that splitting a general pair of separating vertices preserves all prices. The latter would be false without the stated clean/dirty distinction. The finite split bookkeeping and exact minimum-order comparison are new, while the earlier full-third ordinary-pole estimate is a named prior finite input when used to verify w_B>2a. **BC-WEAK, BC-STRONG and the full problem remain open.**

[Finite controls](check_pass884.js), [receipt](check_pass884.txt) exhaustively classify simple terminal paths and internal cycles in literal band fixtures: parity of link crossings, clean projections, edge-simple dirty old walks, decomposition into genuine cycles, and exact even internal-cycle shifts. They include deliberately dirty configurations; the fixtures test the geometry and not dyadic-free minima.
