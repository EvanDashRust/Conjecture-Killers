# A signed count for the full two-track movement

29 December 2026 UTC. Written combination of [repeated target control](repeated_vines.md), [ordering of the power rungs](signed_cross_rungs.md), [monotone track bands](monotone_track_bands.md), [weighted open circumference](two_track_circumference.md) and [the single-path signed calculation](linear_signed_count.md).

## Statement

Take the [two-track comparison in narrow pricing](narrow_prices.md#1-the-local-parameter). The rigid skeleton R of an ordinary body below N has marker e and a second marked slot g. All its other nonbare slots are individually traversable on a logical cycle through e and g. Remove both marks and use the remaining true physical expansion F. With disjoint marks use both pairings of vertex-disjoint paths linking the e ends to the g ends. A shared end requires a trivial track there. Take all actual totals V of such linkages. Put
\[
          t=\max V,\quad q=|3V-V|-1,\quad L=\lceil\log_2(16t+16)\rceil .
\]
Then
\[
                             t=O((1+q)L^5).                     \tag{1}
\]
One can use q instead of \(1+q\) when variation is known. This estimate on a signed integer set does not assert that a signed sum itself is a linkage price.

For a common end of the two marks, delete that site. The single remaining terminal path is in a 2-connected expansion with at most three low sites, as in [the two-track reduction](polynomial_logical_prices.md#the-two-track-local-theorem). Explicitly the common end is an end of the marker of logical degree three, and its remaining slot must be bare by the compatibility hypothesis. Only the other two ports and the other end of that bare edge can lose degree. Apply the [linear signed theorem](linear_signed_count.md). Thus suppose the marks are disjoint.

## One physical power per connection

Fix a maximum linkage P,Q, oriented from the e ends toward the g ends, at total t. Use the actual physical unit paths. Their projections are logical paths using whole slots. A connection means a chord of the two rails (on one rail or between them) or one physical component of F off both rails with its incident edges to them.

Every off-rail vertex has its full degree of at least three in F. Thus each connection supplies a proper path of power price between **distinct** rail sites, allowing powers one and two. For a chord take the chord. Otherwise use an interior site seeing two distinct contacts when present, giving price two. In the remaining case identify all rail contacts in the connection. There must be at least two contacts, by the one-defect comparison on the interior and at most one restored contact, pruning a leaf if necessary. The merger is simple and the forced dyadic below N opens between distinct contacts, by original dyadic exclusion. Choose one such priced path per connection. All interiors are disjoint from the rails and from one another.

For same-rail choices the price is at most the span by maximality and in fact strictly smaller. Equality would give a physical dyadic or repeat an edge. For choices between the two rails the price is at most \(7t\), except possibly if there is only one such choice. Indeed close with a second choice on the two tracks, using trivial portions at any common sites. This is a simple cycle; different physical chords with the same ends cannot both exist. Apply [the physical open circumference bound](two_track_circumference.md#physical-consequence). Set aside a possible single choice above the bound. Thus there are only \(O(L)\) relevant powers.

## Counting connections

Work at one fixed power p. For same-rail choices retain one representative for each distinct left tip. The [three-positive-summand bound](linear_ear_signatures.md) gives \(O(q+1)\) such tips, and the same argument in reverse gives the right tips. Its longest-path requirement holds in the graph of just that rail and the choices: the other track stays entirely intact. Its savings are in \(t-V\), so the cardinality of their triple sum is at most \(|3V-V|\).

For choices between the rails, take one representative per distinct P contact. All these contacts and the Q contacts are **logical** rail sites, and the choices project to rungs in different logical resources. Indeed any unused portion of a slot of a selected rail can have contacts only on that same rail. A logical component off both rails corresponds to one physical component with those logical sites and their expansions. A slot incident to it at one end stays attached to that end after deletion of the rail end, by the actual series convention. Distinct physical components of one unused slot with both ends on the rails can only give crossings at the **same two** logical sites. They cannot both occur among the representatives because the P contacts are distinct; a direct edge inside that slot is treated the same way. Nothing here requires replacing an unused logical slot by a physical bare edge.

Apply [the ordering after deletion](signed_cross_rungs.md#4-ordering-after-deletion) at the common power p. An inversion with zero saving on crossing would give a simple dyadic of length \(4p\), so every required variation is present. Its bound is \(O(L^4 q)\) deletions since \(|2V-V|\le |3V-V|\). The remaining P contacts have nondecreasing Q tips and the same resource privacy. Thus [the repeated-target count](repeated_vines.md) bounds these by \(O(q+1)\), using \(|V-V|\le |3V-V|\). This pays the distinct P tips. Repeat with the two rails exchanged to pay the Q tips.

At this power the projected graph on the chosen physical tips, using all connections of the class, is simple. Two equal positive prices on different connections of one pair give either a doubled-power cycle or a duplicate physical edge. Any projected dyadic lifts to a physical dyadic by multiplying its length by p. Thus this graph is 2-degenerate by the order test below N on every nonempty subgraph. This gives \(O(L^4(1+q))\) connections of this price and
\[
                     \#\{\text{connections}\}=O(L^5(1+q)).       \tag{2}
\]
This projection does not orient crossing choices or count their tips with multiplicity.

## Charging all rail sites

Each internal physical rail vertex has a third incidence. Assign it to one connection. We count the assigned sites on P first. Chords and components with only one assignment on P cost \(O(1)\) per connection. For each remaining component use its assigned sites on P as pendant leaves of a private tree in the component with the indicated incidences. No Q site is used. Apply [the bisection charge](linear_signed_count.md#aggregating-the-cuts) on P. This calculation requires only longestness for the terminal pair in the graph of P and these trees. In particular one need not find a same-rail power price for this component.

Explicitly, assign each such component to the smallest bisection interval I containing all its assigned sites on P. At its cut between the two children it has leaves on both sides. The [single-cut estimate](linear_signed_count.md#a-single-cut-for-arbitrarily-many-feet-per-component) bounds its total with the other components there by \(4q_I+4b_I\), with \(b_I\) the number of those components and \(q_I=|3K_I-K_I|-1\) using savings on the restricted rail portion. At each depth these savings add across all the intervals inside \(t-V\), so \(\sum_I q_I\le q\) at that depth. Also every component is charged at just one depth on this rail. Summing through \(O(L)\) levels, then counting the other rail separately, gives
\[
              t=O(1+Lq+\#\{\text{connections}\}) .
\]
This and (2) prove (1).

## At a nonplain step

Let U be the full movement costs through one fixed continuing raw child in [the physical maximizing descent](general_pole_geometry.md#a-maximizing-descent), at a nonplain step with \(\Delta=\max U\). Then
\[
                      1+|3U-U|\ \gtrsim\
                          \Delta/\log^5(2+\Delta).
\]
Indeed when every other nonbare slot is compatible, U is V plus the independent flanks. The actual flank units number at most two plus the number of their other raw terms. Apply the single-path signed count to each such term. Its price is at most a constant times its signed excess cardinality times \(\log(2+\Delta)\), using the unit pair to absorb any additive constant. The signed sets add by independent substitution, and the cardinality minus one is superadditive. For a nonplain step with an incompatible nonbare direction one has only the other raw terms on the continuing slot and up to two one-spare shore turns, with at most the same count of units. The parallel case has no turns. Again apply the single-path bound termwise, with a unit pair on each nonsingleton turn. This also proves the estimate if a constant number of extra fixed units are present.

The conclusions are independent of a raw interval predicate. A difference of one or two is a separate input to any interpolation argument. [Finite controls for the new combinatorial step](check_repeated_vines.py) and the earlier linked results supply the nonformal checks and dependencies.
