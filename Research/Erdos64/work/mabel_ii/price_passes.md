# Successive price cuts with an intact exterior for real cycles

1 January 2027 UTC. This removes the comparability assumption between any **fixed finite number of groups**. Within each group the ratio of true prices is bounded. The proof uses the [long-ear support](common_window.md) and a separator at the actual ends of the new damage. The remaining slots after a cut need not form a 3-connected graph.

## 1. Statement

Use the ordinary hypotheses of [the common-window theorem](common_window.md#1-theorem), including \(cM\) sites on a real cycle C of the opening, fixed cheap or positive-excess alternatives, and \(o(M)\) initially exceptional sites. M is unbounded in the proposed denial. Suppose every other unpaid slot in F has its **own** true price \(p_e\ge h\to\infty\) and
\[
        |A_e\cap I|\ge |I|/2-o(p_e)
                         \quad\text{for all } I\subseteq[1,p_e] .             \tag{1}
\]
All errors are uniform. For fixed \(q,A<\infty\), assume the prices of F lie in at most q intervals \([s_i,A s_i]\). The \(s_i\) are arbitrary and may depend on the example. Then **M is bounded**, in the same sequence and fixed-tolerance senses as in the common-window theorem. Neither an order restriction nor a terminal qualification is needed.

An additional group with arbitrary prices \(p_e/M\to\infty\) uniformly is harmless even without (1) there. Its treatment below uses only genuine-price estimates at the common logical scale. The assumption on q controls the number of groups, with no bound whatever on their separations. For instance two groups centered at \(\log M\) and \(M^{2/3}\) are covered. The proof is not uniform in an unbounded q.

## 2. Keeping only a part with no specified edge

Here and below L is a connected real support containing C, with \(m=|E(L)|,\ |B|=\Theta(m)\) for \(B=V(L)\). Inside the opening keep a possibly smaller graph U with all but \(o(m)\) sites of B present. Allow \(o(m)\) marks in U, including every available marker end, and require the whole original star of every other site. All prices and all previous L edges remain available **in the original graph** for physical tests, even outside U. Write T for a chosen edge set of U.

Suppose \(o(m)\) of the edges of L in U belong to T and both of the following are sparse.

* Vertex-disjoint proper L-ears through T in U have cardinality \(o(m)\).
* So do private paths through T from distinct B sites to \(o(m)\) labels, which may include B sites. Require interiors off L and all labels, no L edges and separate start and destination roles.

Then one may restrict U further, deleting T, with all but \(o(m)\) B sites retained and \(o(m)\) marks, still with complete unmarked stars.

Indeed apply the [two-pass extraction §2](two_pass.md#2-a-supply-of-paths-through-f-from-any-large-set) until the marked-loss step, now for T. Hit the paths between distinct available B sites through T by \(o(m)\) sites by the marked-path transversal, counting any used L edge as a single-edge path. Include the current marks in the hitting set S and pad to three. Form the return core on surviving B sites in \(U-S\). It has no T edge. Active joints have direct T edges to S or a hanging component with T in it or its incidences. The maximum linkage in the core from surviving B sites to distinct active joints is \(o(m)\), since otherwise trimming at last B visits and extending through the chosen arm gives the forbidden second list. A passage to a real S label exists by the same two-terminal connectivity argument as in that extraction. Its interior sites have original full stars. One does not require 3-connectivity of U. If the extension uses an L edge it is that single T edge, which costs only \(o(m)\) starts.

Cut this linkage by \(o(m)\) vertices, with endpoint deletion allowed. Restore every component of the cut core meeting a remaining base site, all its real incidences to the cuts and all its hanging pieces with their incidences. Mark just the retained cut sites. No active joint survives in any such component. No T edge is required and all unmarked stars are full. Missing B sites may be omitted from the next domain without removing any part of the actual support L used for testing cycles. This proves the assertion.

## 3. Prices above the logical scale

After passing to a subsequence assume all groups above every constant times M have been combined into one T. Work first with \(L=C\) in the original opening, U omitting the exceptional edges with their ends marked, and the marker ends marked throughout. No real circuit has three T edges by [unclipped windows §8](../astra63/unclipped_windows.md#8-qualified-roots-and-a-physical-consequence), using only the real-cycle assertion. In particular C itself uses at most two.

The two lists of §2 are sparse. Use [common-window §§4–5](common_window.md#4-the-two-bin-estimate) on C with \(W=M\). No logical length bound on a path is needed here. At a pair of different bins, or one bin and a single external label, two paths close simply. Their physical minima and turn prices are \(O(M)\) by [minimum pricing](../astra63/cardinality_prices.md#1-statement) on the real circuit. Each has exactly one T edge. The order proof uses four paths on one simple cycle, forbidden outright. On the ordered list [the translation theorem](translation.md#3-a-star-much-more-expensive-than-its-rail) gives \(o(M)\) positions. All projected simple cycles with at least three T edges are forbidden, so the same projection counts hold. Inside a bin three disjoint changes are impossible by installing them on C. At an outside label form the paired ears through its fixed mate as in the earlier proof. These arguments are independent of every lower price. Apply §2 to remove this top group. All remaining unpaid prices are \(O(M)\) on the chosen subsequence.

## 4. Two bounds for lower prices

Suppose the highest remaining group has prices in \([s,As]\), with \(h/A\le s=O(M)\). If ranges overlap, take the group with largest lower end and all remaining designations in its range. Remove empty groups. We can take each lower end at least \(h/A\) for every nonempty group. In U all F edges have price at most As. On any real simple circuit D of the **original** opening we have
\[
 \begin{split}
   k=|T\cap D|\ge3&\quad\Longrightarrow\quad |E(D)|\ge\beta k s,\\
   \sum_{e\in D\cap F\cap U}p_e&\le C_1(|E(D)|+s),                \tag{2}
 \end{split}
\]
where T is this group in U. In the first line [the three-term proof](unit_toll.md#1-a-single-exact-interval-on-all-the-used-positions) applies with the range ratio A in place of 2. Equivalently take three nominal full ranges with the smallest third. The two main prices reach their summed maxima up to \(o(s)\), and the bottom of the third contains both parities at \(o(s)\) by [cheap consecutive prices](../astra63/cheap_consecutive_prices.md#1-statements) and (1). Further prices add by overlap. The lower endpoint is \(o(ks)\) and the upper at least \((2/3-o(1))ks\). The donor charges only actual logical steps, including those outside U.

For the second line let V be the displayed sum. The minima total \(o(V)\) and the menus have unit differences and linear excess cardinality. If \(V\gg |E(D)|+s\) with divergent ratio, uneven interpolation gives an interval from \(o(V)+O_A(s)\) to \(V-O_A(s)\), and [the whole-exterior comparison](unit_toll.md#2-keeping-the-entire-exterior) gives a contradiction. In particular the total minimum cost on all F edges of U on D is \(o(|E(D)|+s)\), uniformly. No loss is multiplied by the number of smaller bands. For edges of D outside U use their actual minima. Summing excesses on D as in [common-window §2](common_window.md#2-a-short-circuit-cannot-use-four-designations) gives
\[
       \sum_{D}d_e\le C_2\left(|E(D)|+
                            \sum_{e\in D-U}d_e\right)+o(s).       \tag{3}
\]
The constants absorb the fixed alternatives, including the guarded exact interval variant. The hypotheses on U are used only inside the displayed sums.

## 5. Enlarge the support and make the cut

Before a pass let L be 2-connected, containing C, with total minimum cost \(O(m)\) and cycle rank \(O(m/s)\). This holds initially since \(s=O(M)\). In U adjoin proper L-ears of at least \(r=\lfloor\eta s\rfloor\) logical steps until none exists, updating L after each. Take \(\eta>0\) fixed sufficiently small for the first line of (2) and for the local estimate below. Denote the new edge count again by m. The old cuts and marks still cost \(o(m)\), and the cycle rank is \(O(m/s)\), since each ear costs at least r edges. No new site has disappeared from U.

The minimum cost of L is still \(O(m)\). Take a uniform even set and decompose into simple cycles. There are at most the cycle rank many parts, by independence. Sum (3), paying any old L edges outside U just at their earlier minimum bill. Average, using inclusion probability one half. This verifies the assertion. In particular there are \(O(m/s)\) available bins of diameter at most r in the length that counts one on U edges and \(d_e\) on old L edges outside U. Use the degree-two partition of [common-window §3](common_window.md#3-a-support-built-out-of-long-ears). There are only \(O(m/s)\) T edges of L by the first line of (2) and the even-subset payment on these bins.

Verify the hypotheses for the cut of §2 by the same bin proof. Each proper L-ear in U is shorter than r. At an external label with at least two arrivals this holds for each arrival since it can be joined to a mate. Every pair across disjoint bins, or at a fixed external label, closes with at most two T edges by (2). Each constituent therefore has exactly one T edge and (3) gives physical coordinates and extra costs at most \(4C_2 r+o(s)\). Other F edges, including all smaller groups, have already been paid by (3). Use [the order and reflection test](common_window.md#4-the-two-bin-estimate) with the common power in the interior of \([1,s]\) at every designation. Its conclusion is \(o(s)\) per bin pair, for fixed sufficiently small \(\eta\). The simple projection bound, subbin refinement, common mates and disjoint-span replacements of [§5 there](common_window.md#5-all-private-returns-are-sparse) use only the first line of (2), even for changes in L touching old unavailable edges. Thus the two lists are sparse. Apply §2, leaving L in the original graph. Its price and rank bounds suffice for the next, smaller s.

There are only a fixed number of passes. At the end U contains \(\Theta(m)\) sites of B, \(o(m)\) marks and only the fixed price alternatives. The original completion gives the required three-neighbor condition outside the marks, and the physical subgraph has complete unmarked stars and order below N. [Marked slot loss](../astra63/marked_slot_loss.md), with the guarded comparison where applicable, contradicts these counts. This proves §1.

The proof permits very large jumps, but paying a separate \(o(m)\) at unboundedly many cuts would not be justified. [The estimate on rail systems](rail_system.md) treats several scales at once when the arms are short relative to their own prices. That condition does not follow merely from being short relative to the highest remaining price.
