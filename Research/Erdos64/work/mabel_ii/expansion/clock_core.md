# A positive fraction of the linkage in a small physical graph with signed price restrictions

2 January 2027 UTC. We extract a real graph of controlled volume from the expensive linkage, now with **linear** rail length in the linkage order. There are few vertices at which other parts can be reached, except for one-joint components with genuine contacts to the earlier deletion. These components can be arbitrarily large. This uses just the whole-interval part of [the signed clock](shared_full_clock.md). We give a direct version that does not need label sampling.

## 1. Setup and conclusion

Use the original 2-connected physical host X on \(n\le2N\) sites with \(z=n^{o(1)}\) actual lows, the strict numerical comparison below N, [fixed-power rank with global logarithms](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), [the return-volume test](return_volume.md) and [the bounded-gcd window test](shared_edit_reserve.md#3-a-private-window-of-any-bounded-gcd) with its rank, activation and metric inputs.

Use a minimum linkage in X as in [the time certificate](timed_linkage.md#2-time-intervals-rails-and-local-connections), between disjoint sets at pairwise cross distance \(n^{o(1)}\) in X. Take rank j, total order M, and marginal H with
\[
                       H\ge n^\epsilon,\quad
                       jH\le M n^{o(1)}
\]
at a fixed positive \(\epsilon\). Fix an integer \(g\ge2000\). Put \(L=\lceil H^{1/1000}\rceil\). We prove an alternative. Either
\[
                \sum_{\deg_X v\ge L^{1/20}}\deg_X v
                                       \ge M L^{1/10},            \tag{1}
\]
or there is a vertex set Y and an actual induced graph J in \(X-Y\) with the following properties.

* \(|Y|\le M L^{-1/10+o(1)}\), and \(|J|\ll M L^{1/10}\).
* Disjoint portions of the original linkage in J have **total length** \(\Omega(M)\) in at most \(M L^{-1/4+o(1)}\) paths. These portions lie in separate time intervals of duration L, with several paths allowed in an interval. Every component of J lies wholly in a single interval. Every remaining path here comes from a rail i with full-interval first and last sites \(a_i,b_i\) defined before the deletions. For every pair i,l selected in that interval, including equality, all distinct simple path prices from \(a_i\) to \(b_l\) through \(L^6\) in the original graph of **all** wholly contained vertices agree modulo an integer greater than g. The integer can depend on the pair. This also allows empty and singleton lists.
* Apart from neighbors in Y, every outside component meeting J has exactly one joint in J. More precisely the components here are those of \(X-(V(J)\cup Y)\). In particular every vertex of J of degree two either has an original deficiency, sees Y directly, or has such an attached part with an actual incidence to Y.
* The parts selected one per different joint can all be folded **individually**, apart from at most \(O(z+1+|Y|\ln(2n))\) of them. In a successful fold the joint and the identified site each have at most two incidences. This last assertion is about the graph retaining just the edges incident with the open part.

No bound is placed on other incidences of Y, and no bounded-degree or 3-connectivity hypothesis is used. In particular (1) tests a possible increase in high-vertex mass, not a contradiction on its own.

## 2. The unserved part has positive weight

Divide time into full intervals I of length L grouped in blocks of \(K=L^{20}\) intervals, leaving a final unaltered tail of length below KL. Let \(G_I\) be induced by all vertices whose durations are wholly contained in I and \(l_i\le L\) the number on rail i. On a rail with \(l_i>0\) write \(a_i,b_i\) for its first and last such sites. Use two records between names of rails represented in I.

* There is an ordinary record between different i,l when \(G_I\) contains a path of cost through \(L^6\) between the two rail portions. This allows any intermediate visits. Then joining the two corresponding portions along the indicated path and simplifying gives both a simple \(a_i,b_l\) traversal and a simple \(a_l,b_i\) traversal, each of cost through \(3L^6\).
* There is a directed active record from i to l, possibly equal, if the simple \(a_i,b_l\) prices in \(G_I\) through \(L^6\) include two different values and have difference gcd at most g. Use that whole family as forward options. For different names a reverse traversal is available as for an ordinary record.

Use one weight unit of trajectory prefixes per rail, resetting to unserved at the start of each block. At each step let \(x_i\) be the incoming unserved mass. Give an ordinary record weight \(|x_i-x_l|\), an active one \(\min(x_i,x_l)\). Use a greedy matching in decreasing weight order, ignoring direction for conflict.

At an ordinary pair exchange a quarter of its weight in unserved mass from the larger coordinate for the same amount of served mass from the smaller, using the two indicated traversals. At an active record of weight a exchange unserved masses a in each direction. Serve the forward mass only, using a longest forward option. For a loop simply update a and serve it. All other mass stays on its own rail. All these masses exist by the coordinate bounds. A used directed record never requires a simultaneous realization of its two directions.

Write \(E_I\) for the sum of squared chosen weights. An ordinary pair drops the squared norm of the coordinates by \(3(x_i-x_l)^2/8\). An active exchange reduces the unserved coordinate at its destination by a without increasing any other coordinate. Thus \(\sum_{\rm block} E_I\le 4j\). Total mass moved over a block is \(O(j\sqrt K)\), by Cauchy–Schwarz, and over all blocks the price of both omitted and new edges, with weights, is
\[
                   O(jH L^5/\sqrt K)=o(M).                     \tag{2}
\]
For each trajectory replace just the segment from first included site on the incoming rail to last included site on the outgoing one. The inter-interval edges and straddlers are unchanged on the current rail. This is individually simple because the changed portions and every alternate are confined to their own disjoint sets of vertices. No interval is used twice. No other trajectory's actual choices need be compatible with it.

Consequently total weighted length is \((1+o(1))M\). Charging unchanged rail edges by the head start time as in [the clock assembly](timed_completion.md#2-physical-paths-and-the-lost-lengths), unserved length at block ends including the tail is at most
\[
                       \sum_{I,i} l_i x_i+o(M).
\]
Indeed an unchanged visit uses at most \(l_i+1\) heads in I. The sum of the extra ones costs \(O(jH/L)\), changed visits are covered by (2), and tail length costs at most \(j(KL+1)\).

We claim
\[
                          \sum_{I,i} l_i x_i\gtrsim M.          \tag{3}
\]
Otherwise on a subsequence take one trajectory with length above \(H^{0.99}\) and vanishing unserved fraction. Shorter ones have total weight in edges at most \(jH^{0.99}=o(M)\). The served blocks are private windows of length at most \(5K L^6\). Use just the serving move of that block with all its forward choices, leaving all later moves fixed. This gives a positive difference gcd through g, and the path already uses a maximum. The closure procedure in [the price-window proof](edit_prices.md#2-one-path-with-a-cheap-return) gives one simple cycle of order \(m\ge H^{0.98}\) with vanishing uncovered fraction. Indeed the split return has subpower total length, all outside sites of choices are private between blocks, and the cost of short intervals and lost windows in the minimal cover is \(o(H^{0.99})\).

Apply [bounded-gcd survival](shared_edit_reserve.md#3-a-private-window-of-any-bounded-gcd) at \(\chi=1/20\), using H as the exponent scale. The proof works at this scale since \(H\le m^{1/0.98}\), \(\ln n=O(\ln H)\) and in fact \(m\le H^{O(1)}\). To avoid any normalization issue use the cycle order m itself as the scale in the numerical proof. The host inputs are subpower in m, and
\[
         5K L^6=O(H^{0.026})< m^{1/20}.
\]
Thus even excess one in each retained window suffices, with a fixed power margin in both the maximum length and price density. Coverage \(1-o(1)\) contradicts that test, proving (3).

## 3. One level and actual vertices

For each \(0<u\le1\) use the names with \(x_i\ge u\) at each I as the high side. Take as a cover both ends of every greedy record responsible for an ordinary crossing or an active record internal to the high side. As in [the cover integration](shared_full_clock.md#4-cost-and-the-integrated-cover), use the record itself if selected, otherwise an earlier incident greedy record. For weight w of a chosen record, it can be responsible only at levels within w of one of its two coordinates, or at levels at most w. Its contribution is at most \(10w\) after integration. Hence the integral over the **same u** for all intervals of L times the total number of covered names is \(O(jH/\sqrt K)=o(M L^{-9})\).

Since \(\sum_{I,i}l_i\le M\), (3) permits choosing a level at which L times the total cover size is at most \(M L^{-8}\) and at least \(c M\) rail sites belong to high uncovered names, for some fixed \(c>0\). Indeed the levels failing the cost bound have vanishing measure, and the integral of high-side length is the left side of (3). Between two such uncovered names no active record exists, giving the asserted price congruence, and no ordinary record goes from a high uncovered name to a low uncovered one.

Set \(R=\lfloor L^{9/10}\rfloor,\ D=\lfloor L^{9/20}\rfloor\). Put in E the rail sites straddling the boundaries of the full short intervals, all fully included sites on covered names, and, on **every** rail, the fully included sites not lying wholly in the interval shortened by \(2R\) at both ends. The last deletion costs \(O(R+1)\) per rail per interval since durations are positive and tile time. Include endpoints of the tested time range in the straddler convention but not the whole untested tail. We have
\[
                              |E|\le M L^{-1/10+o(1)}.
\]
Take T to be all the high uncovered sites remaining inside the full intervals. These form at most \(jH/L\) consecutive rail portions in total and have order \(\gtrsim M\).

## 4. No proper unit and the core cut

Use \(G=X-E\). Any proper T-to-T path of length through R stays inside the \(G_I\) of its initial station and misses **all** rails internally. Indeed until the first new rail visit, unit durations off the rails and the starting clearance keep every site wholly inside I. The next rail vertex meets the interior of I, so lies wholly inside I or was deleted as a straddler. In G it cannot be a covered or a collar site. Arrival on a low uncovered rail would give a prohibited ordinary record. Thus it is a T site and the path stops. This also handles an immediate edge between rail vertices.

Two consecutive prices through R at fixed T tips would produce a forbidden active record. For tips on the same rail, in rail order, insert the two proper choices between the tips, retaining the initial and final flanks from \(a_i\) to \(b_i\). For different rails take the initial flank of the first and final flank of the second. Both traversals stay in \(G_I\) at cost at most \(2L+R<L^6\). Thus the hypothesis of [the return-volume test](return_volume.md#2-the-entrance-set-and-its-return-core) holds exactly.

Suppose (1) fails. The actual low count in G is at most
\[
                z+\sum_{v\in E}\deg_X v
                    \le z+|E|L^{1/20}+M L^{1/10}
                    \ll M L^{1/10}.
\]
By the return-volume test take a union \(J_t\) on \(O(M L^{1/10})\) sites containing the whole of T, with at most
\[
           O_\epsilon(jH/L+M L^{1/10}\ln(2n)/D+
                                    M L^{1/10} D/R)
                             \le M L^{-7/20+o(1)}
\]
sites missing a return-core incidence. Put those sites with E into Y. Keep the graph J induced on the remaining \(J_t\) sites. No edge inside J can have been absent in \(J_t\), by the boundary test and inducedness of the return core. Thus each component belongs to one full time interval by the first-visit argument. The boundary deletions cut the rail portions into at most \(M L^{-7/20+o(1)}\) pieces and lose only \(o(M)\) rail edges. In particular the weaker count of §1 holds.

Any outside component off Y adjacent to J lies outside the full return core and has one joint there. Otherwise an edge leaving J in that core was missed. The original 2-connectivity ensures an incidence to Y. For any list of such parts at distinct joints use [the individual fold](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests). Discard parts carrying an original low or of order at least \(N-2\). At each power, including two, failures on the others give a simple dyadic-free projection on Y with at most \(2|Y|\) edges by strict comparison. The chosen parts and joints are disjoint and no Y site is internal on any projected path. Successful folds obey the degree bound by pruning a leaf at the other pole if necessary. This completes §1.

This gives a volume and boundary condition directly on the linkage obstruction. It does not say that the graph J has few actual low sites, because the exit sites are measured outside J. The price test remains on the **original** interval ends, even if one or both are absent from J.

[Checks](clock_core_check.py) and [receipt](clock_core_check.txt) cover the time selection, additive budget and directed transfers.
