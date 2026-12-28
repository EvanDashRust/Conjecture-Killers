# A positive mean of local detours forces a finite dyadic

Use [the maximum-score rims](score_selection.md), [their cut flags](rim_flags.md) and [the one-ended conclusion](score_line_closure.md). We isolate the precise inputs to the last step. Logical degree is bounded, and the weak intervals have \(u\ge2l\) on nonbare edges. The logical model has true private realizations with full internal stars of order below the [one-defect minimum](terminal_comparison.md), including the unit edges. All unmarked logical sites have full stars, with only \(o(m)\) original marks on the scale of the m sites of the chosen rim C. C is eligible, so if it is bare then m is even.

In the uniform oriented rim-site limit suppose almost surely that the limiting component is one-ended and 3-connected with a single visible line P, all components off P are finite, and every visible edge has a finite true maximum. Include the actual menus as marks. Every finite pattern of the limit on which we use true extrema transfers to an actual realization, by convergence on the countable finite patterns with finite marks. Indeed a finite maximum together with the membership bits up to it determines the entire price set. Fixed neighborhoods miss the original marks by bounded degree and the sparse assumption. All transfers below are for fixed finite patterns, even if the original expansions of the edges are larger than the displayed logical neighborhood.

## Full components on a finite line interval

At an interval of k logical line edges, retain the segment, all chords with both ends there, and all off-line components with all feet in the interval, with their incidences to those feet. This is a finite connected graph. Write d,b for its minimum and maximum terminal prices, allowing every true option on every used edge. Write z for the number of line sites of this segment losing any incidence. For fixed h, the two end strips cost at most \(2h+2\). A loss elsewhere requires a chord or component at that site of foot span above h. Each site touches finitely many finite objects. By stationarity and then \(h\to\infty\),
\[
                               \mathbb E z=o(k).
\]
There is no moment assumption on the volumes of those objects.

Transfer this graph and its stars. Expand its slots **in full** in a finite realization. Only the z counted line sites can lose full degree, paying at most three deficit units each, with the same bound for the two ends if necessary. The connected version of [the damaged detour margin](damaged_margin.md), with its [audit](damaged_review.md), now gives
\[
                  b\ge (2+\delta)d-Kz,\qquad b\ge k
\]
for uniform \(\delta>0,K<\infty\). The two extrema in this comparison are exactly the given logical extrema with real prices by privacy. Traversing just part of an open slot and leaving through the same anchor would repeat the anchor. The second inequality uses the old line itself. Consequently
\[
                        b-2d\ge\frac{\delta k-2Kz}{2+\delta}.   \tag{1}
\]
The finite realization is below N. There is no invocation of the margin on a graph of synthetic branches or on an infinite graph.

## Make a bounded local test before going back

Choose k sufficiently large for the expectation of the right side of (1) to be strictly positive. For a cutoff H, use only complete off-line components of order at most H meeting the foot rule and only routes with all prices on their edges bounded by H. Use the largest true maximum as the tested upper choice and the smallest true minimum as the tested lower choice over those routes. Thus the two choices can use different paths. In case almost surely the entire limiting graph is bare, require also that the k original edges and the chosen routes be bare. All tests at fixed k,H are local with a fixed price and logical radius cutoff. In the finite graph check the **whole** set of rim contacts using its orientation and membership, so a remote tip disqualifies a component.

Calculate the tested gain as the upper choice minus twice the lower choice. Use the larger of this and a fallback of \(-k\), taking the fallback on empty data. The fallback is legitimate at every original segment by adding its actual weak intervals and bare edges. It does not require an upper bound on their prices.

The bounded test gains converge at each fixed limiting interval to \(\max(-k,b-2d)\) as H increases. Fatou's lemma after adding k, or monotone convergence of the tested route sets, gives some fixed H for which the mean gain is at least \(\xi k>0\). Let R be a fixed upper bound on the two **tested** prices at these choices of k,H. Such a bound follows from the degree bound and the finite inspection radius. No price bound is imposed on a fallback.

In a sufficiently late finite graph, the total of these bounded gains over all m starts is at least \(\xi km/2\) by local convergence. Cut the cyclic order at one position, omitting at most k wrapping starts, of bounded gain. One of the k offsets of a consecutive tiling therefore has total gain at least \(\xi m/3\), with fewer than \(2k\) edges left uncovered. Choices on distinct tiles are independent. They can meet just at their consecutive endpoints. A component that would qualify in two adjacent tiles could have contacts only at their common endpoint, and then no simple through route uses it.

## An interval to bridge the tested gaps

If the limiting graph has a nonbare edge with positive probability, there is a positive-probability finite test for a line interval with two available choices differing by one. Indeed use such an edge on the line itself, or use a proper ear through it by two-connectivity, taking the lower length and increasing it by one. In the latter case include the full foot span of its off-line component and extend along the unchanged flanks. Chords need no extra extension. The resulting alternatives stay inside the indicated finite segment with its complete components. Existence somewhere gives positive probability at a start by countability and stationarity, and then with some fixed bound on radius, support and cost by exhaustion.

If almost surely the limiting component is entirely bare, use the deterministic small switch of [universal turns](universal_turns.md#a-small-step-despite-finite-traps) in this one-ended 3-connected graph. The graph has three disjoint rays by finite Menger to successive outside spheres and compactness. The [finite collar argument](local_reservoir.md#the-line-event-cannot-have-marks) installs the two choices on the line between the first and last visits to a finite region, leaving the rest untouched. This uses only the deterministic small switch and its two disjoint escapes. Enlarge the line interval to contain every foot of the finitely many off-line components used by either option. Those components are finite, and identical flanks can be appended to the two options. As before a positive-probability finite test follows. Require the tested segment and alternatives to be bare. The change can be one or two. Choose one step size occurring with positive probability.

Back on the finite rims, linearly many such bounded supports are available by local convergence and disjoint thinning, using fixed ball radii and bounded degree. Choose a fixed even number of disjoint ones, large enough to give total varying width at least \(2R+2\). In the step-two case keep one parity of the difference of the lower option from its old line segment. This is possible by taking the more numerous parity. Replace the indicated segments independently. Drop any tiles meeting the closed reserved intervals, using the old edge intervals on remaining fragments. The loss of gain is bounded independently of m because the scores of those tiles, replacement costs and fragment lengths are all bounded, and each untouched edge gives excess at least minus one. The support disjointness follows from the complete foot tests. These changes preserve the cyclic order between successive supports.

## Exact closure

With a step of one the reserve supplies a full interval. Add the chosen original options on untouched edges. Each tested tile can now be added using just its two extrema. Their difference is at most R so no gap opens. If the step is two and there is a nonbare edge of C, it is necessarily untouched, since only bare segments qualified for a test or reservation in this case. Add its interval first. Its width of at least one fills the two-step spacing, and proceed as before.

The last possibility has a step of two and an entirely bare C. Its original length is even by eligibility. The reserve can be based at the same total parity as its original segments, since it used an even number of switches of the same parity type. Group the tested tiles by the parities of their two extreme lengths. Pair within each group and leave at most four tiles unchanged, losing only a bounded amount. Within each pair take the two minima together or the two maxima together. These totals are both even, as was the original length \(2k\). Their gap is at most \(2R\), so successive additions preserve a full step-two interval at the required parity. Adding the remaining original edges now gives an even progression.

In every case the upper endpoint minus twice the lower is positive for all sufficiently large m. Indeed the gains of independent sums add, and the lower bound on their total was linear in m before the bounded losses. At least three segments or original edges are traversed for large m by the bounded support lengths. Each realized value is the length of a simple physical cycle, since the consecutive replacements meet only at their indicated endpoints and true slots have private interiors. The first dyadic at least the lower endpoint is at most twice that endpoint and is even. The full interval or the even progression contains it, a contradiction.

This concludes the contradiction assuming the line and finite-off-line hypotheses. All order comparisons occurred on fully restored **finite** parts. The artificial score and the subdivision used for geometric counting have no such comparison licenses.
