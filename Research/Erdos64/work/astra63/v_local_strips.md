# Local strips and vacated degree from a single raw excess unit

29 December 2026 UTC. This is a written finite argument. Every slot is a unit or has a genuine private interval \([a,2a-1]\) with \(a\ge2\). The latter condition follows from summing the raw intervals \([l,2l+1]\) in a nonbare series slot with its actual joins. In particular it does not assume \([a,2a+1]\) on the slot. Every actual simple circuit with independent choices avoids \(4,8,\ldots\).

Use the [vacated degree setting](vacated_degree.md) or the [indispensable strip setting](indispensable_strip.md). A success here means **a nonconstant finite set of layout prices of difference gcd one or two**, allowing arbitrary fixed common flanks. At a vacated site of degree at least 163 there is a success. In the four-boundary strip there is a success if \(m+n\ge15\) or an internal degree is at least nine. The smaller threshold on strip length is not needed for the application. These conclusions do not assert a two-role identity in every case.

Indeed suppose there is no success. All prices of the allowed layouts are then congruent modulo some one \(g>2\), including the constant case. Every slot used on any of these layouts is bare, by the independent unit change otherwise. Every integer sum of differences of layout prices is zero modulo \(g\).

## Restrictions at one omitted site

In a bare graph take sites with arms to one omitted site b. An arm is one real slot and we use its low \(p_i\), including \(p_i=1\) on units. For distinct armed sites joined by a simple bare path of length \(t\ge1\), missing b, the cycle interval
\[
            [p_i+p_j+t,\,2(p_i+p_j)-2+t]
\]
is available. There must be a power
\[
  D_{ij}=p_i+p_j+u_{ij},\qquad
                 \lfloor t/2\rfloor\le u_{ij}\le t-1.                 \tag{1}
\]
Use the power just below the left endpoint. For lower endpoint three use two. The next power exceeds the upper endpoint. For \(t\ge2\), \(D_{ij}\) is divisible by four.

Distances one and two respectively force equal and opposite parities of the two lows. Thus there are no three consecutive armed sites and no three armed neighbors of one site. In a bare hexagon two armed sites at separation two are impossible. The two arcs of lengths two and four require offsets one and three by parity, contradicting divisibility by four. The graph of course has no bare square or octagon.

We will also use the following restrictions on gaps between successive armed sites on one simple path. They require (1) along the indicated path segments only.

* Gaps \(1,2,1\) are impossible. Number the four sites in order. The offsets for \(14,23,13,24\) are respectively \(3,1,1,1\) by (1) and parity. The first two powers minus the last two give two, impossible modulo four.
* Gaps \(2,2,2\) are impossible. For \(13,24,12,34\) the offsets are \(2,2,1,1\), again impossible.
* Gaps \(1,2,2,1\) are impossible. The powers pairing the central site with each of the four other sites all have offset one. Thus the four other lows are equal modulo four. The offsets for \(24,15\) are two and four respectively, impossible.

In particular for paths between retained sites, suppressing armed bivalents gives link lengths one, two or three. Stretched links (length above one) have degree at most two at any junction. Consecutive lengths \(3,3\), \(2,2,2,2\) and \(3,2,3\) are forbidden whenever their interior arms give the displayed gaps along a simple path.

## Fixed root with a single omitted contact

Use [the fixed-root hypotheses](singleton_rail.md#classification-with-a-fixed-root). W is connected, A is the tested rail with at least two labels, b is the sole other possible contact, and all stars in W are full counting the two kinds of contacts. Every component of \(W-c\) has an A contact for each \(c\in W\). All proper excursions on A through W are permitted. A missing b just means that no such arms are present.

Fix any A label p. Put \(H=W+p\), with all incidences from p. Root any nonbridge block J of H at its site c toward p (at p itself if present). An exit site is a site in \(J-c\) with a path to a label different from p by a direct edge or via a branch hanging there. There is at least one. Fix an approach to c and one exit from each exit site. For each such site t, every simple \(c,t\) path in J now gives a proper excursion. Its gain over the unchanged layout is its length plus a constant \(\beta_t\), including the approach and the removed rail cost. The paths and choices here are separate tests. In particular all edges in J are bare, by 2-connectivity. Every bivalent of J except c and the exits has an arm to b since any hanging piece there gives an exit. Hence (1) holds on J at these bivalents.

### Bands with one unrestricted end

We record the rigid-node check including the case with arbitrary weights at the last terminal. Use the [band decomposition](clean_strands.md#decomposition-and-clean-pieces) with terminals ordered from the actual first terminal to the last, the latter possibly artificial. All links except those incident to an artificial last terminal are bare paths of lengths one to three with armed bivalent interiors. All terminal path weights agree modulo \(g>2\). In every band each internal link of length w has \(g\mid2w\) by [the interior-link argument](interior_weights.md). The band interior is connected with at least two sites. Thus all internal links across all bands are of length two, or all of length three. Only actual paths are used in (1).

For length two, \(g=4\). The first band interior has maximum degree two. A cycle is impossible since three links give a forbidden hexagon and four or more give four consecutive length-two links. Thus it is a path of one, two or three links. Both endpoints must meet both local terminals by simplicity and minimum degree. Let \(a,b'\) be their two entrance-arm lengths from the actual first terminal. Comparing the direct entry at one end with entry at the other and traversal of the whole path, followed by the same continuation, gives
\[
                     a-b'\equiv 2k\pmod4
\]
for k internal links. If k is odd the arms have lengths one and three. For \(k=1\) this gives a hexagon with two armed sites at separation two. For \(k=3\) one may take a terminal-free subpath of the two entrance arms and internal path, with gaps \(1,2,2,2\) between its arms to the omitted site. If \(k=2\) then \(a=b'\). At one this gives the same forbidden hexagon. At two it gives four consecutive length-two links and at three it gives lengths \(3,2,2,3\), with gaps \(1,2,2,2,1\). In each closed circuit just used, the path between the first and last indicated armed interior sites avoids the common first terminal.

For length three every band is one rung, since two such links cannot meet. Its two ends meet both local terminals. At the first terminal both arm lengths are at most two. Comparing the two ways to enter with a fixed continuation forces \(g=3\) and equal entrance lengths. Both lengths two are impossible. Their two armed interiors have opposite parities since they meet at the terminal, but must have the same parity since each is opposite to an adjacent rung arm and the rung's two armed interiors have equal parity. Thus the arms have length one.

A second band is impossible. Either joining seam of length two would give lengths \(3,2,3\), and length three would meet a length-three rung. Two unit seams give an octagon. With just the first band, a real second terminal also has two unit arms by reversal, giving a square. With an artificial second terminal there is just a pentagon after its deletion, with the two rung ends as exit sites and c as their common neighbor.

### The cap and rerooting

First, in any completely bare two-terminal piece, 2-connected when completed by a terminal edge, with all internal bivalents armed to b and all terminal lengths agreeing modulo g, there is only a path of at most three edges. Indeed take a deepest nonseries node as in [clean strands](clean_strands.md#decomposition-and-clean-pieces). Its links are paths of lengths one to three. Parallel paths must have equal lengths, impossible by simplicity, the bare square or the prohibition on adjacent length-three links. The rigid case was just excluded for two real terminals. Without such a node only a path remains, with at most two consecutive internal bivalents.

One exit site in J is therefore impossible. With at least two exits add z with marker \(cz\) and edges \(tz\) of weights \(\beta_t\) at all exits. Suppress the bivalents in J other than c and the exits. As in [the fixed-root proof](singleton_rail.md#classification-with-a-fixed-root), the graph left by deleting z is 2-connected. Parallel links are impossible by the preceding parallel check, since either can be used on an actual c-to-exit path with a common extension. A separating pair would miss z. The expanded component on the side away from z, with the two separating sites, is 2-connected on completion and has no internal c or exit. All its bivalents other than the two ports are armed. Its paths extend with common flanks by a circuit through the marker and an edge into that component. The preceding path-only assertion is impossible because this component has a retained internal site of degree at least three. Thus the cap is simple and 3-connected. Applying the band check gives exactly the pentagon
\[
                             c,i,d,e,j,c
\]
with i and j the exits.

If W contains a cycle, this pentagon must be the cycle itself, as the block contains the cycle. Take an approach from each of i and j to its other A label. Distinct labels give two proper excursions on A using the two pentagon arcs of lengths two and three, impossible. Equal labels \(p'\) give a path joining i to j via \(p'\) with interior outside the pentagon. In fact the two approaches off J are disjoint until their common last label by the block property. Reroot at \(p'\). The pentagon and the new path lie in one nonbridge block, contradicting the classification. This replaces any need to deduce a unique root from apparent missing arms. We have proved W is a tree.

### Counting neighbors in the singleton case

Let v be the vacated site in such a W. Each component of \(W-v\) is a tree branch with a single root edge \(vu\) and reaches an A label. Every label h occurs in at most two branches. Three would give three internally disjoint v-to-h paths and hence a theta in a block of \(W+h\), impossible by the classification. Also at most two branch roots u have a direct edge to b, as the two-edge paths via v are bare. To justify bareness, every branch edge separating a branch label from a different outside label lies on a proper excursion. With at least four branches every branch has such a different outside label by the multiplicity bound. For at most three branches the branch count is already sufficient, so assume at least four.

A branch with no direct \(ub\) has at least two directions at u other than \(uv\), each reaching an A label, by fullness and the component condition. They cannot all reach just the same label h. If so, two internally disjoint u-to-h paths through the branch give a nonbridge block in \(W+h\). If there is any outside reach to h via v there is a third such path, impossible. Otherwise the block is confined to the branch and h and its only possible exit away from root h is u, again impossible.

Choose one label in each branch. Retain two branches attaining least and greatest chosen labels, with disjoint paths to them from v. If there are at least four branches the two labels are distinct. At most four branches have chosen either of these two labels. For a further branch with no direct \(ub\), let a be its strictly interior chosen label. There are disjoint routes from u, except at u, to a and another label d. Indeed if all directions other than one carrying a have only a, use one of those for a and the first for d.

Use the [three-spoke calculation](no_shortest_tracks.md#two-possible-exceptions) twice. At v the chosen extreme labels and a give \(g\mid2(1+r)\), where r is the length from u to a and the unit is \(vu\). At u use a and d, with the appropriate extreme via v on the other side of a from d. This gives \(g\mid2r\), a contradiction. Thus there are at most six branches. With at most two direct A contacts of v by the same spoke calculation, and one possible b, this bounds \(\deg v\) by nine.

## Vacated degree when both rails have many labels

When both rails have at least two contacts of W, all square exclusions used in [vacated degree](vacated_degree.md) remain valid for the following reasons.

* Every contact edge occurs on a same-rail excursion to a different label by connectedness. Every cycle within W consists of bare edges. Indeed three disjoint tails to the outside circuit by 3-connectivity, trimmed at the circuit and at the cycle, have two ends on the same rail. Both arcs of the cycle are usable on excursions. This also gives the internal triangle exclusion.
* Every cycle in W with a single label p adjoined consists of bare edges. For an internal W bridge on that cycle the two sides each reach p. A different label on the same rail as p is reached on one side, giving an excursion through the bridge to p on the other side. Nonbridges are handled by the previous item.
* In particular no pair of vertices can share both direct rail labels, and no repeated direct label can be at two-step separation in W. These cover the other square tests involving rail incidences. All uses of a nonbridge block enlarged by one label in [the singleton component argument](component_singleton.md) and [the bottleneck proof](internal_bottleneck.md) are covered as well.

Now the [tree count without shortestness](no_shortest_tracks.md) works with its original 34. The direct contact tests at an extreme, at a tree root, at a shared leaf pair and at the end of a pendant chain use only the square tests just proved. In its subfamily with one repeated P label, the single-label fixed-root classification above applies, since the subfamily has full stars with that omitted contact and the required exits after deletion. This gives the same at-most-two test per Q label. The crossed comparisons and all [rooted tests](rooted_track_test.md) use signed identities on actual paths, incompatible with the congruence irrespective of role count.

In [the mixed-tree proof](mixed_vacated_tree.md) there is no other square exclusion. Thus its bound remains 162. In [the singleton component proof](component_singleton.md), the final rerooting applies to the restricted body there with exactly the counted incidences. In the bottleneck case the square checks above cover the entire repeated-label test, or one may use the alternative [single-exception argument](vacated_degree.md#independent-check-on-the-projected-block-in-the-internal-bottleneck-proof). The original [coverage count](vacated_degree.md#proof-by-coverage) now gives the asserted threshold 163.

## Four-boundary strips

Use the [ordered cuts](indispensable_strip.md#the-ordered-cuts) without change. In a nontrivial piece with disjoint marks, every edge on a cycle after deleting the marks is usable on some layout by the port and three-edge tests there. Thus all cycles there are bare and the two-mark step still applies. In a nontrivial piece with a stationary site b, the 2-connected graph after deleting b is bare, and its bivalents other than the terminals have arms to b. The two-terminal assertion above applies, contradicting 2-connectivity. No active edge at a stationary site has been assumed usable on a layout.

If all pieces are trivial, mark states with actual transverse edges. The original tracks are bare. Between marked states (1) holds with t their separation in steps, since their two transversal edges and the two track portions give a real simple circuit, including for a stationary portion. Between consecutive marks neither track advances more than once, so the successive gaps are ones or twos. The same applies before the first and after the last mark, allowing zero. Without any mark there are at most two steps.

The gap word avoids \(11,121,222,1221\) by (1) and its consequences above. Thus there cannot be two occurrences of one, since the run of twos between consecutive ones has length at most two. There are at most five gaps and six marks. This bounds total steps by \(2+10+2=14\) and internal degree by \(2+6=8\), as claimed.

## Many independent windows with quasipolynomial prices

Here is a short way to pay simultaneously for the menus in the [serial modules](indispensable_strip.md#combining-many-disjoint-modules). Take the same real modules and reserved direct closers there, in a genuine derivation satisfying [the V price bound](v_only_prices.md). Write \(L=\lceil\log_2(2M)\rceil\). Suppose the number of successful modules is at least \(M/U\), where \(U\ge L\) and \(\log^2 U=o(\log M)\). Include every connector between modules, and reserve a closing cross-section before, after and between successive modules. Variable prices on a module are taken from one layout with its unit increment when possible, and otherwise from the bare menu. Fixed flanks use lows.

Select simultaneously a layout of maximum **sum of lows** from each indicated menu. On the full actual cycle closed by the two extreme closers, [price trimming](route_trim.md#price-sums-charged-to-an-actual-interval-test) permits omission of \(O(L^4)\) logical slots for total remaining true maximum \(O(M)\). Indeed (2) there uses only excess at least minus one on all terms outside I, including here the active terms. The logarithm of the price cap in (3) is \(O(L^2)\). Delete module spans containing any of the omitted positions, putting connecting flanks into their spans. Choose the longest remaining consecutive subchain, ignoring any omission at an outer closing edge. It has \(n\ge M/U^{O(1)}\) modules. The sum on this subchain of maximum witness prices, including increments by one, is \(O(M)\). In particular the same total bound applies to all simultaneous baseline choices used below.

On at least half the modules the individual maximum is at most \(H=O(M/n)=U^{O(1)}\), enlarged to an integer. Obtain a positive fraction of these of one type, either pairs with distance one or two, or sets of at least three with common difference gcd one or two. In the first case use at most two consecutive selected modules of one type for a step of two. In the second use groups of \(2H+3\) of one type and the [normalized interval argument](indispensable_strip.md#combining-many-disjoint-modules). Thus there remain at least \(M/U^{O(1)}\) successive groups offering exact steps of two, keeping intervening modules at fixed choices, with an unused actual closer at each boundary.

Let k be the number of these groups. On the cumulative lower group prices \(F_i\), the closing cost lows \(a_i\) have signed cost at most one each. For every i before j their intervals with the fixed intervening lower price \(F_j-F_i\) give real simple cycle tests, regardless of the pairing. By the [four-position calculation](signed_arm_access.md#four-positions-in-a-window), each window of \(t^2\) positions contains \(O(t)\) boundary marks with \(a_i\ge4t^2\), using the bound t on signed cost. Hence \(O(M/t+t)\) such marks in all. Take \(t=\lceil(2LM/k)^2\rceil=U^{O(1)}\) and discard these \(o(k)\) marks. Retain a common parity of \(a_i+F_i\).

Between retained i and j every even price within \(j-i\) of
\[
                         F_j-F_i+j-i+a_i+a_j
\]
is realized, using original group indices. Apply [the metric estimate](GeodesicContacts.md#a-metric-estimate) with \(y_i=F_i+i\), zero other coordinate, error \(8t^2+1\), and dyadic containing length \(\Theta(M)\) large enough. The radius dominates the required radius in retained rank. This gives \(\log M=O(\log^2 U)\), a contradiction. No iteration count depending on the physical price exponent is needed.

The geometric selection of [clean windows](indispensable_strip.md#local-windows-in-a-nested-direct-ladder) uses the high central degree 163 when both outer vacancies fail. The length threshold plays no role. Thus the exclusion for \(M/L^b\) clean indices applies at every fixed b and at the scales of that argument. This proof tests each circuit at true simultaneous prices. It does not infer square exclusion for arbitrary slot choices in the whole logical graph.
