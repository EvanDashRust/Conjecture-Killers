# Distant matching cut on many ordered windows at arbitrary rung prices

29 December 2026 UTC. Written proof. This concerns a family of small windows on a single physical comparison cycle. Their rail intervals can appear in **any** cyclic order. Heavy true maxima are not needed. The constructions use [six ports](six_ports.md), [connected even selection](even_word.md), [the exterior projection](exterior_ladder.md) and [the strip changes](indispensable_strip.md).

Use any opened atom of a least [(W) failure](bounded_gap_singleton.md), global M the largest opened logical circumference, \(L=\lceil\log_2(2M)\rceil\). Use the following scales, rounding up.
\[
    \lambda=\log_2 L,\qquad V=2^{\lambda^{10}},\quad
    T=2^{\lambda^{36}},\qquad B=2^{\lambda^{100}}.
\]
Thus all fixed powers of V are negligible compared with T, \((\log V)^2=o(\log T)\) and \((\log T)^2=o(\log B)\). All three scales are \(M^{o(1)}\). Constants and statements are for sufficiently large M.

On a simple logical cycle C there are \(p=O(M/B)\) ladder windows. Each is given by two disjoint rail subpaths with actual direct rungs in matching order, after orienting the paths independently, and at least two rungs. All rail paths are mutually vertex-disjoint. Trim each to the two extreme rung contacts. For now require at most B rungs per window. Give the rungs consecutive integer coordinates and interpolate strictly along each path.

Take a vertex-disjoint matching of links, simple paths joining distinct C vertices and missing C internally, using no C edge. Each has a chosen source on a rail. Within one window the source coordinates have separation at least six and distance at least six from its ends. A link returning to the same window must have displacement at least five. Then the matching size is **less than \(M/V^2\)**. The links can have arbitrary length.

## Paying for simultaneous longitudinal layouts

Here is a general observation used for local changes. In these windows suppose there are disjoint sections, each on the two rails over its own longitudinal subinterval. Keep an unused direct rung in every intervening gap and at both ends of a sequence. Each section supplies a varying layout between its two left and two right ports. Require independent witnesses of [the strip type](indispensable_strip.md#combining-many-disjoint-modules), namely two price differences summing to two, or variation in a bare substrip with gcd one or two and common flanks. The interiors off the rails of **all** new choices miss the entire C, and different sections use disjoint supports, except for the intervening fixed rail connectors. Then for every fixed c the number of sections is
\[
                             o(M/T^c).                            \tag{1}
\]

For each section choose the layout of maximum witness price using the indicated lows or unit changes, or take the largest of the actual bare layout prices with chosen flanks. If a window has an odd number of layouts exchanging the two tracks, revert one such section to straight and discard it from the count. This costs at most p. Now the net pairing in each window is straight. Thus replacing the original rails of **all** windows simultaneously gives one actual simple circuit, even if some rails appear in the opposite orientation on C. No permutation of the exterior visits is needed. By [price trimming](route_trim.md) remove from the count any sections containing the \(O(L^2)\) exceptional slots on this circuit. All remaining maximum witness prices have total \(O(M)\). All the simultaneous changes so far were used only for this estimate.

Independently trim C at its own \(O(L^2)\) price exceptions. Omit any section touching such a step and split the lists there. There are \(O(M/B+L^2)\) lists of at most B sections. Between retained sections use the original straight rails through all omissions. The sum over the lists of their straight rail bills and the retained maxima is \(O(M)\). If a physical witness price differs by one from its low this is already allowed for in the maximum charge.

If (1) fails, dropping lists of bill above \(BT^{c+2}\) costs \(O(M/T^{c+2})\) sections. Some remaining list has at least \(B/T^{c+1}\) sections. On these two rails the closing rungs are cheap at all but \(o(B/T^{c+1})\) of the reserved positions after allowing a cost of \(4H^2\), \(H=T^{3c+10}\). Indeed take cumulative combined rail lows and apply [the four-position test](signed_arm_access.md#four-positions-in-a-window) in windows of \(H^2\) with sub-bins H. The bound is \(O(BT^{c+2}/H+H)\), since every pair of these rungs gives a genuine physical cycle with the intervening rails. Delete adjacent sections at an expensive closing position. We may retain one varying section per gap between successive cheap closing positions and use the unchanged rails in deleted parts.

Apply [the local serial argument](local_ladder.md#the-smaller-serial-test) on this list. Explicitly, if at least half the varying sections have the gcd alternative, discard from variation those with diameter above \(T^{2c+6}\) at a loss \(O(B/T^{c+4})\) and use the bounded-width sumset grouping of [the strip argument](indispensable_strip.md#combining-many-disjoint-modules). This takes \(T^{O_c(1)}\) terms per actual change of two. For the two-difference alternative use [the first collision rule](dense_vacated_band.md#a-finite-witness-extractor) with \(O(\log(BT^{c+2}))\) terms. Fix all other layouts inside each group. Use the cheap end sections to close any consecutive sequence of groups, regardless of the pairing within a chosen layout. Every choice gives two disjoint tracks closed at the ends by actual rungs.

The total baseline is at most \(O(BT^{c+2})\), using the straight bills and maxima already retained. We have \(B/T^{O_c(1)}\) or more groups. Thus the reciprocal endpoint density and closing prices of [Vivian 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md) are \(T^{O_c(1)}\) and the log coordinate bound is \(\Theta(\log B)\). At least order \(\log B/\log T\) refinement levels are available, dominating the \(O_c(\log T)\) cost required for the contradiction. This proves (1). No bound on the sum of independently optimized four-port layouts meeting other windows was used.

## Nearby links

The links returning to their own windows at displacement at most T number \(o(M/V^2)\). Otherwise the [bypass formula](indispensable_strip.md#bypasses-of-intermediate-span) supplies disjoint sections as above. There are at least three intermediate rungs, even at nonintegral positions. Discard links with a contact too close to a window end to reserve closing rungs, costing \(O(pT)\) by source spacing. Greedy selection with fixed extra end margins loses only \(O(T)\) per retained link. Indeed every interfering source lies within \(2T+O(1)\) of the retained range. In a same-rail bypass one may detour on the complementary track on the vacated interval. In an opposite-rail bypass use the order of one or three switches. Every layout uses genuinely disjoint paths, and the link interiors miss all C sites. The resulting \(\Omega(M/(TV^2))\) sections contradict (1).

## Long external links

Partition the rungs of each window into consecutive chunks of at most \(\lfloor T/4\rfloor\) rungs, trimming each pair of rails between its first and last tips. Omit chunks of size one. The number of chunks is \(p'=O(M/T)\), since all rail sites are disjoint. Omitting the sources in boundary gaps, within six coordinates of new ends, or in omitted chunks costs \(O(M/T)\). All remaining links under consideration run outside their own chunk.

Let k of them have logical length at least \(V^5\). The [ordered-pair selection](even_word.md#back-to-the-ladder-windows) on the chunks pays for actual **links** in addition to rungs. There is no same-window term at this stage. Keep at least \(k/4\) from active chunks to passive stretches. Pair consecutive passive ends within stretches, leaving at least \(k/8-p'\) optional pairs. The connected even selection uses at least
\[
                       (k/8-(s+1)p')/4,\qquad s=O(L)
\]
pairs if this bound is positive. Both links of each selected pair are on the **same final circuit** by the six-port construction. Its logical length is at most M, whence \(k=O(M/V^5+LM/T)=o(M/V^2)\). This use does not require a true price bound on the rungs.

## Short external links

If the theorem fails, there remain \(\Omega(M/V^2)\) links of logical length below \(V^5\). Activate chunks independently with probability one half as before. A fixed positive fraction go from an active chunk to a passive stretch. Retain a common source-rail designation in each active chunk. The interstitial convention assigns the next strictly later direct rung to each source, with spacing left over. Every such link supplies an actual interval of signed cost at most \(V^5\), possibly a singleton, by summing genuine weak intervals and bare units.

We detail the use of [exterior projection](exterior_ladder.md#small-turns-between-prescribed-pairs-of-contacts) over multiple source lists. Put
\[
                      a=10,\qquad R=V^{10a},\qquad
                      u=R^{100},\quad q=R^{99}.
\]
There are \(O(M/T+L^2)\) source pieces after cuts at the exceptions in C, splitting the ordered lists on both rails and dropping assignments crossing a cut. The target paths are the passive stretches, disjoint from all active rails. They have \(O(M/T+L^2)\) pieces too. Total remaining rail and target cost is \(O(M)\). Every lost partial u-list or cut assignment together costs \(O(u(M/T+L^2))=o(M/V^2)\) records.

There are \(\Omega(M/(uV^2))\) disjoint source blocks with u records and combined rail bill at most \(uR\) after dropping the more expensive blocks. They include the assigned rung positions. In these blocks the exterior calculation gives the actual step-two passage of width \(\Omega(u/\log R)\) and baseline \(O(uR^4)\) between any two specified ends in the two choice zones. The interior rail triples are strictly between even when sources are not at tips. Indeed the four-position bound on the assigned rungs in the block costs only \(O(u/R+R^2)\) bad positions, using cumulative lows on the two rails. At most \(u/R\) combined gaps cost more than \(R^2\). Thus the same first-collision calculation works.

Split the target pieces into bins of low diameter at most q, giving \(O(M/q)\) bins, with at most \(q+1\) actual contacts per bin. Call a block repeated if one of its two choice zones contains two targets in the same bin at source ordinals differing by at least four. For all other blocks there are at least \(u/40\) different target bins available at each side. If at least half the blocks are not repeated, the [sampling and projection proof](exterior_ladder.md#many-distinct-target-choices-give-a-dense-simple-projection) applies unchanged. Indeed sampling at \(R^{-20}\) gives a simple projection by Hall since \(\Omega((uR^{-20})^2)\gg q+1\) and a pair is offered by at most \(q+1\) blocks. The degree ratio is at least order
\[
                          R^{20}q/(uV^2)\gg R^{18}.
\]
All supports off target bins are private *across* the source lists, since active and passive portions were separated in advance. The expensive-spoke argument uses \(2V^5+uR\le 10uR^4\), the other classes lose \(O(R^4\log R)\), and the target turn is at most \(q=o(u/\log R)\). These are exactly the price and parity tests of the cited projection. It contradicts dyadic exclusion.

In the repeated case take one repeated pair per block and retain blocks with distinct designated bins, at loss \(O(q)\). Their number is at least \(M/V^c\) for a fixed c. The [two-track changes](exterior_ladder.md#repeated-target-bins-give-actual-two-track-modules) are available in every such block. For clarity their bypasses use actual **passive** target gaps, so one cannot put them into the original C by the simultaneous layout observation above. Use just one active list as follows.

Every intact list has at most T records and the total rail bill over all lists is \(O(M)\). Drop lists of bill above \(TV^{c+2}\), losing only \(O(M/V^{c+2})\) retained blocks. There is one list with at least \(T/V^{c+1}\) retained blocks, by the list count. On this list the inter-block connectors cost at most \(TV^{c+2}\) in total. Each bypass uses two spokes of signed cost at most \(V^5\) and a turn costing at most q. There are at most T blocks. The cheap closing rungs cost at most \(4R^4\). Thus the bound on positive signed charges in the cited proof is \(TV^{O_c(1)}\). Its three-consecutive-group argument omits at most two blocks and gives a stretch with \(T/V^{O_c(1)}\) blocks and maximum witness bill \(TV^{O_c(1)}\). It uses only consecutive closures within this list. No other portion of the original C is required. The resulting changes and end prices meet the finite refinement criterion since \((\log V)^2=o(\log T)\). This contradiction proves the matching bound.

## From matches to one cut

Take any set of sources within the original windows mutually spaced by 128 in longitudinal coordinate, and at least 128 from window ends. A distant destination is outside that source window or differs by at least five in the same window. A link remains an extra path missing C internally. There is a set Z of at most \(M/V\) original logical vertices, including both marker ends, meeting **all** links from these sources to distant destinations.

Indeed choose a random half of the sources independently, allowing destinations outside the open longitudinal radius five at all chosen sources in their own windows. Any specified source and a prescribed distant destination are included with probability at least \(1/4\). The spacing permits at most one interfering source. Use \(O(L)\) such tests to cover all ordered pairs by the union bound. In each test direct the paths out of the chosen sources and into permitted destinations, with the other C sites unavailable, omitting all C edges. The preceding matching bound and integral vertex Menger, allowing deletion of endpoints, give a cut smaller than \(M/V^2\) in each test. Union them and the two marker ends. The resulting bound \(O(LM/V^2)+2\le M/V\) is for a vertex set. No degree sum at Z is assumed.

The conclusion remains valid using fewer than B rungs on individual windows. If cutting larger windows to enforce the upper bound, charge the newly created ends and the gaps between consecutive chunks separately when counting positions. The proof concerns simultaneous supports of direct rungs. Extra fixed-price paths through shared internal sites cannot be used as such rungs.

## Controls

The [parity replay](check_window_matching.py) and [receipt](check_window_matching.txt) test a fixed random list of swaps at each relative orientation for all double-occurrence words through four names. It checks connectivity before and after the one-reversion rule. The earlier [connected even choices](check_even_word.txt) and [exterior tests](check_exterior_ladder.txt) were rerun separately. These are finite controls only.
