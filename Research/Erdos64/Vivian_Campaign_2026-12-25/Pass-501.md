# Pass 501 — Close the entire first surviving phase-zero price range

30 December 2026 UTC. Follow [Pass 500](Pass-500.md). A background audit suggested a lower bill on every ordered band and an exact-seam test in the price range below 3g. This pass sharpens the end-band bill, removes all multi-band roots from that range, and independently eliminates the remaining single-band roots with a small exhaustive weighted-skeleton census. The outcome is a new true maximum threshold: every nonshort internal-band link of maximum price strictly less than 3g has a genuine proper power arm at at least one of its poles. The obstruction at and above 3g remains, as do the literal two-edge exceptions and the global ceiling.

## 1. Scope and the actual ordered-band price budget

Use the real comparison of Passes 499–500: W is a nonshort actual internal rigid-band link below the one-defect minimum N, with full private restorations of its internal original bivalents to a common apex v. Its actual terminal paths agree modulo g>2, with residue in the order-two subgroup. A proper power arm starts at one real pole and reaches v avoiding the opposite real pole. We use all the previous no-arm conclusions, not any assertion about a formal marker path.

After Pass 500, if NEITHER pole has a proper power arm then g=2^k>=4, r=0, and the root of the actual cap-completed W is R. Its two real poles a,b have degree two in W, and each of their four real pole incidences occurs on an actual dyadic terminal path. Each of the two actual root terminal leads at a has the same literal length A in {1,2}; those at b have common length B in {1,2}. A two-edge lead in this residual has a critical both-leaf midpoint restoration with no actual power-minus-one ticket. No longer terminal child is possible in a no-arm root.

Put h=g/2. Let q be the number of ordered connected interior bands of this genuine root R skeleton. Between consecutive bands are exactly two physical seam slots with distinct feet on both shores. The terminal leads meet the first and last bands at distinct feet at each end. All actual traversals of an internal band link have positive price a multiple of h, hence at least h. The seams may have other residues; we do NOT assume they are internal links. Pass 500's quotient law states that the two true prices of each seam pair agree modulo h and, for every independent fixed seam choice with actual representative prices s_j, its external bill is

    E_ext = A+B+sum_j s_j,      E_ext = 0 mod h.

It is positive, so E_ext>=h. All statements below concern a complete actual simple a-b path in W, not cycles using the marker.

Write P for the true maximum actual terminal path length of W. The no-arm result of Pass 500 gives P>=2g and P=0 mod g. We now show P>=3g in every case. For q>=2 a substantially stronger bound in terms of q is available.

## 2. Every nontrivial end band can pay at least 2h to a fixed seam foot

Suppose q>=2. In the first actual band let x_1,x_2 be the distinct interior feet of the two equal-priced a-leads. Fix one of the outgoing seam links and call its real first-band foot y. The end band's connected interior contains a simple actual path from some x_i to y of physical price at least 2h.

If y=x_i for one i, the other x_j is distinct from y; a simple true internal path from it to y exists and has positive price. Compare two full terminal routes using the SAME fixed chosen seam and all the same downstream passages, with the equal-cost a-leads to x_i and x_j respectively. The first route needs zero internal passage (it starts at y); the second uses the chosen internal path. Both are real simple routes because the band interiors, seams and downstream pieces are private. Their terminal residue is identical mod g. The second's nonzero extra price is consequently a multiple of g=2h, as asserted.

Otherwise y is different from both x_i. Suppose EVERY true simple internal path from either x_i to y costs less than 2h. Each internal band link costs a positive multiple of h. Thus every such path has exactly one skeleton link and actual price h. In particular the internal links x_1y,x_2y must exist and each is a bridge of the connected band interior: an alternate skeleton path between its ends would use at least two actual internal links. Deleting y therefore leaves x_1 and x_2 in distinct components.

Let y' denote the distinct foot of the other outgoing seam link in this band. The local capped band skeleton consists of the original first terminal a with its two incidences at x_1,x_2, the contracted next shore with its two incidences at y,y', and the marker between these local terminals. Contracting the relevant 3-cut shores gives a simple 3-connected local skeleton, as in the band decomposition. There are no other outside contacts. Delete a and y from this LOCAL skeleton. At least one of the distinct components containing x_1,x_2 misses y', hence has no surviving edge to the contracted next shore; that vertex still survives outside the component. This contradicts 3-connectivity. Therefore there is a true internal path of price >=2h from one of the real a-feet to the fixed seam foot y.

Reversing the construction gives the same >=2h bill in the last band for ANY fixed incoming seam foot and one of the b-leads. Neither assertion says every path or both entry choices are expensive. The existential choice works independently at each end for the fixed actual seam selection.

## 3. Multi-band lower bound, and exclusion of the odd-band equality

Start with either first seam link. At each intermediate band choose an outgoing seam whose foot differs from the chosen incoming foot, possible because its two outgoing feet are distinct. Join the distinct feet by a simple actual internal path (its price is at least h). At the first and last bands choose the complete real paths of price >=2h supplied by §2. This concatenation uses private slots within disjoint real bands, traverses each seam once, and is simple. For any fixed actual seam representatives the external bill is at least h. The resulting true a-b price is at least

    2h + (q-2)h + 2h + h = (q+3)h.

Since all terminal prices are multiples of g, this proves

    P >= g ceil((q+3)/2)     for q>=2.                       (1)

In particular even q=2 requires P>=3g. This sharpens the background all-band-turn count (which put only h at each end), and already excludes the first price range P=2g for every multi-band root, regardless of the sizes of its actual child supports.

### If q is odd and at least three, equality in (1) is impossible

For odd q>=3 the rounded bound in (1) is exactly (q+3)h. Suppose P equals this number. Call a seam selection all-turn if the two chosen seam feet in every intermediate band are distinct, as in the preceding construction. Every individual seam link can appear in such a selection: choose backward and forward from it, changing to a distinct foot in each intervening middle band. More generally every prescribed distinct entry/exit pair in any one middle band can be extended to an all-turn selection in both directions. Each neighboring seam has two distinct feet, so each backward or forward step has at least one legal choice. The end bands accommodate either chosen foot by §2. Every actual internal path between that prescribed distinct pair can be substituted while the exterior remains fixed.

In EVERY such all-turn route, choose the expensive end paths and arbitrary positive actual intermediate paths. The lower contributions in (1) already sum to P, so all must be tight: the external bill is exactly h, the maximum possible end paths to each selected seam foot are exactly 2h, and every internal path for a distinct entry/exit pair in a middle band has actual price h. Since any such pair can be included in an all-turn selection, this holds for every distinct pair of incoming and outgoing feet in each intermediate band. The end-path upper bounds follow as well: any more expensive end path would increase that same full route past P.

Thus in every middle band, for sets X,Y of two distinct incoming and two distinct outgoing feet respectively, any distinct x in X and y in Y are joined by a single internal skeleton edge of true price h, with no alternate internal path between those endpoints. If X,Y are disjoint, their four required cross-edges form a four-cycle, giving a longer alternate path. If they have exactly one common site, the three distinct cross-pairs form a triangle, again giving an alternate path. Therefore X=Y={x,y} and the actual edge xy has no alternate internal path. No additional interior anchor is possible in that middle band: all its outside contacts are to these two feet, and removing x,y in the local capped 3-connected skeleton would separate any extra interior site from the two surviving local terminals. Each middle band is exactly two anchors with one exact h-price rung.

Every chosen seam passage in an all-turn route can be varied independently while keeping the other seam choices and end paths fixed, so the external equality proves every seam menu is exact. The two actual prices across a given seam also both occur in all-turn choices, each less than h (the full external bill h includes the positive end leads). They agree modulo h, hence are literally equal. Consequently every complete seam selection, whether turning or not, has the same external bill h.

Now start with any first seam and propagate: at every middle band except one, turn across its h-rung; at that one, use the outgoing incidence on the SAME anchor as the incoming incidence, costing zero. The two feet sets there coincide, so both choices are legal; all other bands remain genuine independent substitutions. At each end choose its already certified maximum 2h path to the chosen seam foot. The resulting actual terminal path has price

    2h + (q-3)h + 2h + h = (q+2)h,

an odd multiple of h, contradicting its required phase-zero residue modulo g=2h. Hence equality fails. As P is a multiple of g, we have in addition

    P >= g (q+5)/2      for odd q>=3.                        (2)

For example a three-band no-arm slot now requires P>=4g (not merely 3g). This conclusion concerns the physical root with its actual nested seam slots; it is not a bound on the depth of the entire ordinary derivation.

## 4. A two-track check in the first price range

An independent observation of the background audit remains useful for auditing the low-price case. In a phase-zero slot of true maximum 2g, all terminal prices are in {g,2g}. Two actual internally disjoint terminal paths cannot have the same price: their union would be a simple cycle of length 2g or 4g. Hence every genuine disjoint terminal pair has total price exactly 3g, one g and one 2g.

In a rigid root, deleting the marker from the 3-connected skeleton leaves a 2-connected graph, so two internally disjoint actual terminal tracks can be selected by Menger in the open skeleton and then expanded through the genuine child supports. In a multi-band root they use BOTH actual links across every two-edge seam cut. Every child link covered by a pair must itself be exact: independently substitute any other true passage for its chosen traversal, keep all other portions and the opposite track fixed. The physical pair remains internally disjoint and its total must still be 3g. In particular both seam menus would be exact. This is a direct check of the earlier suggested exact-seam stage; (1) now eliminates every such multi-band first-range root outright.

We still have to exclude single-band roots, rather than resting on that observation.

## 5. Single-band roots: reduce to two finite price geometries

In a no-arm single-band root, the quotient debt of Pass 500 gives h | A+B, with A,B in {1,2}. The only possibilities for a pure-power g>=4 are

    h=2, A=B=1 (bill h);
    h=2, A=B=2 (bill 2h);
    h=4, A=B=2 (bill h).

Fix the first price range P=2g=4h, where the actual terminal menu is a subset of {g,2g}. We eliminate both bill types.

Let J be the connected interior skeleton of the single band, and let X,Y be the two actual feet of a and of b respectively. Select one arbitrary true representative price for every internal child link; all are positive multiples of h. These choices need not be maximizing and no raw interval predicate is needed. Every root skeleton edge is on a common cycle with the parent marker because the capped skeleton is 2-connected (subdivide the two edges and apply the two-vertex cycle theorem). Therefore every such internal representative can occur on some real a-b route. Every vertex likewise is on one such route. The chosen unit-path expansions are private on distinct links. Hence any projected simple x-y path (x in X,y in Y) together with its two terminal leads is an actual terminal route with price g or 2g, and any simple cycle in the open weighted skeleton at a dyadic total would lift to an actual forbidden physical cycle. These are necessary conditions for every simultaneous representative choice.

### Bill 2h (only g=4,A=B=2)

Here every distinct cross-foot internal path has price exactly 2h; a coincident foot allows an internal price zero. There exist two disjoint actual terminal paths in the open root, as above. One has price g=2h. Its entire price is already the two leads, so some common anchor z belongs to X and Y. If both feet were shared, two disjoint zero-turn terminal routes would give a dyadic cycle of length 2g. Thus X={z,x}, Y={z,y} with x,y,z three distinct interior anchors. Every simple path between any two distinct members of this triple has price 2h.

All internal link prices are >=h. Each nonfoot vertex is on a cross-foot path of at most two internal links, so it is adjacent to at least two distinct feet of the triple. Two nonfoot vertices cannot be adjacent: from their two port-neighbor sets (each size>=2) one can choose an X-foot at one and a distinct Y-foot at the other, in one of the two orientations. To verify the small set case, if the directed selection fails, both relevant nonempty sets must be {z}; if the reverse also fails then both vertices have only z among the three, a contradiction. The chosen port-to-nonfoot-to-nonfoot-to-port path would cost at least 3h, impossible. Thus the nonfoot vertices are independent.

Every nonfoot has logical degree at least three in the simple R skeleton, and no edges to the real terminals a,b, whose leads go only to the feet. It must therefore be adjacent to all three feet. The paths through one such vertex between each pair of feet have actual price 2h, forcing all three incident link prices exactly h. Two such nonfeet would give a simple four-link cycle of total 4h, dyadic. There is at most one.

With no nonfoot, x and y require at least two internal neighbors each since they have only one real terminal incidence; therefore xz,zy and xy must all exist. All three direct representatives have price 2h, so x-z-y costs 4h, impossible. With one nonfoot, x and y each need at least one further port-edge neighbor to attain degree three. Any port-edge has representative price 2h, and the two-link passage via the nonfoot has price 2h; these close a true cycle of length 4h. This contradiction closes the bill-2h case by ordinary reasoning alone.

## 6. Bill h: a finite necessary-condition census

In this case A=B=h/2, at h=2 or4. The two foot sets X,Y are disjoint: a common foot would give an h-edge terminal route, contrary to phase zero. Label the four distinct original anchors X={0,1},Y={2,3}. Every simple internal x-y path has price h or 3h for x in X,y in Y, hence at most three internal logical links.

Use the two-phase law within this actual interior band. Normalize each internal representative price by h, giving a positive integer. All cross-foot paths have odd normalized price. Therefore both X anchors have phase 0 (choose origin), both Y anchors phase 1, and every internal link's normalized price is congruent to its endpoint phase difference mod two. Every internal link is on an actual terminal path so its normalized maximum is at most three for this selected representative. A link incident with a NONFOOT anchor cannot be the only link on a cross-foot path, so its price is at most two. Such a link's normalized representative is uniquely 1 for opposite phases and 2 for equal phases. Direct foot-to-foot links may have values 1 or 3 across the phases, or 2 on the same phase, or be absent.

We give a finite reduction that accounts for EVERY possible nonfoot, with no assumed bound on original physical decoration order.

### Component structure off the four feet

Every nonfoot lies on a simple cross-foot path of at most three internal logical links. Hence it is adjacent to some foot: any interior point of a path of one, two or three edges has distance one from at least one endpoint. Let S be a connected component of J minus the four feet. It must have at least three distinct foot neighbors; otherwise deleting at most two actual foot vertices in the capped R skeleton isolates S while the real terminals survive elsewhere, violating 3-connectivity. In particular S touches both X and Y.

Write U for its vertices seeing X, V for those seeing Y. Every vertex belongs to U or V. For any distinct u in U,v in V, a simple u-v path in S can be extended by real foot edges to a cross-foot path through S; the foot endpoints are distinct. The two end edges each cost at least h, so every such u-v path has at most one internal edge, of price exactly h. Thus uv is an actual bridge in S. There are no other simple u-v paths because an alternate would use at least two links.

If U intersect V has at least two sites, any third site of either type would have to be adjacent to both, giving a triangle of bridges. Therefore S has at most two vertices in this case. If U intersect V has exactly one site z, every other site in either type is connected to z by a bridge; if both pure types exist, their required edges form a triangle with z. Hence all other vertices are the same pure type and there are no edges among them except their bridge connections to z. If U and V are disjoint, having at least two of each would make a four-cycle of bridges; one type is singleton, and again S is a star with leaves of the other pure type (edges among the leaves are impossible by the bridge property).

Every pure leaf has just one neighbor in S and logical degree at least three in the capped R skeleton. It must therefore be adjacent to both feet of its one side. The cross-foot path through such a leaf, the star center and an opposite foot has three internal links, each of true representative price h. If there were two such leaves, their four edges to the same two feet close a true simple cycle of total 4h, dyadic. Consequently S has at most one leaf. In every case:

    Each nonfoot component consists of one or two vertices.   (3)

This is the critical completeness bound; the ensuing census is not a tentative cutoff on an unbounded graph.

Each singleton component has at least three port neighbors, by degree and 3-connectivity. Each paired component is joined by its one internal logical edge; both its vertices have at least two port neighbors and their union of contacts has at least three. Both vertices of such a pair cannot be mixed (see both X,Y), because then cross-foot paths through their joining edge in both directions force all participating link weights to be h. A two-link path directly through a mixed vertex would then have price 2h, which is forbidden by the odd cross-foot parity. A paired component therefore has a pure-side vertex adjacent to both feet of that side.

Each component thus contains a vertex joined to both feet of at least one side. These two edge prices are equal (via its common phase) and either h or 2h. Call the side and that common price its resource, one of four possibilities. Two distinct vertices, whether in the same component or different components, cannot use the identical resource: their four private link edges would give a real simple cycle of total 4h or 8h, dyadic. Assign to each component one or more of its actual resources, and no two components can share one. Consequently there are at most four nonfoot components, at most eight nonfeet, and at most twelve original interior anchors altogether. In particular our census permits all possible component multiplicities and does not truncate the true original physical order of their expanded child links.

### Exhaustive necessary-condition enumeration

The checked standalone JS census enumerates the graph directly from this classification. It uses normalized internal representative prices in units h, then multiplies all weights by two to handle the real terminal leads of price h/2. The unit of calculation is h/2 (itself a power of two). Thus full terminal routes must have scaled price 4 or 8, and any simple cycle of scaled price a power >=4 would lift to a dyadic physical cycle. The marker is omitted for all physical path/cycle tests; it is added only for the final skeleton degree and (if needed) 3-connectivity test.

For each component size 1 or 2 enumerate the phase of each vertex, every allowed subset of the four foot neighbors, and the pair edge if size two. The chosen phase uniquely fixes each incident representative to normalized 1 or 2. Discard component-local cross-foot paths of normalized price other than 1 or 3, and duplicate pair resources. Within a two-vertex component one can order the two masks (breaking a tie by phase), merely renaming the internal vertices. The resulting complete catalogue contains 10 singleton types and 19 paired types. The coverage check in the script confirms every retained component edge can be used in a cross-foot path through that component; it is an assertion, not a filter that could discard needed types. Indeed any component touches both sides and each vertex has its required foot neighbors, so the sole pair edge and each port incidence have such an opposite-side continuation.

Starting with the four actual terminal leads, take every unordered combination of at most four component types with disjoint resources, assigning fresh distinct anchor vertices. Repeating a type would repeat its nonempty resource and is impossible. Then enumerate each possible direct foot edge, with the three alternatives absent, cost 1 or cost 3 for opposite phases, and absent or cost 2 for equal phases. There are six possible unordered foot pairs. All edges are actual simple skeleton edges within this necessary-condition test.

During insertion, reject any newly formed simple dyadic cycle by enumerating all simple paths between the endpoints of the new weighted edge in the prior graph (the old path plus the new edge is exactly a new simple cycle). Reject any actual a-b path of scaled price other than 4 or 8 by full traversal in the partial graph. Both rejections are monotone: adding other real child edges cannot remove an already forbidden path or cycle. Hence pruning discards no completion satisfying the necessary conditions. At the final graph check its minimum logical degree >=3 after adding the parent marker conceptually, and its 3-vertex-connectivity if the degree test survives.

The receipt is exact:

    catalogue: 29 types (10 singleton, 19 pair)
    component recursion nodes: 12
    direct-edge recursion nodes: 228
    final path/cycle-surviving graphs: 63
    final graphs failing capped minimum degree three: 63
    survivors: 0

The 63 remaining graph cases all fail even the degree check. Thus no graph in this exhaustive necessary-condition class is a valid simple R root. Because every genuine single-band first-range no-arm slot must produce one of these necessary-condition graphs for an arbitrary simultaneous choice of its actual child path representatives, the enumeration excludes that full physical slot class. It is not an enumeration of the much larger decorated physical graph or a claim that a logical cycle using the cap is forbidden.

## 7. Outcome and scope

Combining (1) with the single-band count closes P=2g everywhere in the genuine phase-zero nonshort no-arm residual from Pass 500. The nonzero-phase cases were already closed at all moduli, and odd-factor moduli could not have the terminal dyadic escape. Thus:

    Every nonshort actual internal rigid-band link with true maximum P<3g
    has a genuine proper power arm at at least one of its real poles.

Equivalently every remaining nonshort no-arm link is phase-preserving at a pure-power modulus, has P>=3g, and roots at an R skeleton with short real terminal arms. In an actual multi-band root it additionally obeys (1) and (2). The new threshold doubles neither g nor the physical graph artificially. It is a price cap on real terminal lengths in one specifically classified residual. In particular the first surviving pure-power phase-zero range P=2g has now been eliminated, including g=4 and g=8 where the single-band case could have survived the earlier quotient debt.

The background audit's all-band bill and exact-seam condition were verified and strengthened above; the final single-band count uses no assumption that either seam or child menus are exact. Further closure for P>=3g, and especially the g=4 literal-two-edge both-leaf type, requires new comparisons. For bounded true prices in the newly covered range the Pass 499 polynomial proper-arm price and Pass 498's actual chord/scaffold tests now have a larger genuine input class. We still do not assert a supply theorem for the necessary chord matching, a global cutoff on the range parameter g/P, an unrestricted minimal vertex ceiling, or a complete proof of Erdős #64.

[Standalone controls and finite census](Pass-501-controls.js) and [exact receipt](Pass-501-controls.txt). Besides the complete single-band necessary-condition count, the controls exhaust small local end-band topologies and test many genuine ordered weighted 3-connected-local band fixtures for the two rounded price inequalities. The fixtures are arithmetic and geometric controls, not dyadic-free counterexample graphs. The root comparison and band decomposition are inherited written results; the census is independently executed but has not been formalized in Lean.
