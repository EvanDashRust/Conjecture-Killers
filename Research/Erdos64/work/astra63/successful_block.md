# Passing a failed fold by choosing a block farther down

Work with [the weighted carrier cut](weighted_carrier_cut.md), at the same fixed circuit costs, large-slot interval data and comparisons below N. Start after any prescribed sparse initial cut as there. This note uses the preceding weighted extraction and written three-contact count. It replaces the alternative of original fold failures by a conclusion about **real smaller regions**, with no assertion that those original folds succeed.

## Statement

Along a subsequence there are linearly many private approaches from distinct sites a of the maximizing path to entries v of large **single logical blocks** B. The blocks have diverging logical circumference. The approaches miss P except at a, end at v and otherwise miss their own B. Trivial approaches are permitted. The open part \(B-v\) has all its original incidences, with only the following outside contacts.

* Its entry v has exactly two edges into it, also two actual incidences on that side after expansion.
* There are exactly two further edges, to different repeatedly used logical sites y,z on P. At y and z there is just one actual incidence each on this side after expansion. There are no other exterior neighbors.

The whole physical block side, including these two attachment slots and v, folds successfully on identifying the two labels. In particular it is simple, loses no incidences, and has no dyadic. The resulting connected pole with ports v and the folded site is strictly smaller than the physical body we started in. The cut sites y,z are the only possible overlap between records. They may be required to have diverging multiplicities. The common sparse bypass obstruction can still be imposed.

Consequently the [median result](median_reflection.md#application-to-the-hanging-components) leaves long access or a smaller route violation. In the long-access case both the actual access lengths and the numbers of logical steps on the approaches can be required to diverge. This statement places the terminals on the actual P even if there is linear linkage to other high sites. It does not bound the order of an arbitrary host.

## Maximize a sum of circumferences

Take the hanging records from the weighted carrier argument, with sparse cut C. Keep the original private approach from a to the joint x. Root the logical block decomposition of \(W+x\) at x. Include bridges as blocks of cost one, and give a nonbridge block its **logical circumference** as cost. The root enters a single block since W is connected. Every subsequent block has a specified entry, the articulation toward the root. All attachments toward C below an entry exclude edges based at the entry itself.

Use the [eligibility test](weighted_carrier_cut.md#the-test-on-a-block) with allowance f chosen sufficiently slowly throughout, including for the counts below. Each record begins with some eligible subgraph of circumference at least \(s_i\to\infty\) uniformly, where i indexes the growing systems. The containing maximal block is eligible as well. Reduce the lower threshold to \(R_i\to\infty\) sufficiently slowly that
\[
               R_i\le s_i,\qquad n_{R_i}\le s_i,\qquad
                              \epsilon_{R_i}s_i\to\infty
\]
in the uniform extraction there. This is a second, slower choice of threshold, made after obtaining the records.

In each record choose an eligible block B of circumference at least \(R_i\) maximizing
\[
       E=\ell+\sum_{L\preceq B} c(L),
\]
where \(\ell\) counts logical edges of the given a,x approach, and the sum includes B and every ancestor. Thus \(E\ge s_i\). Write v for its entry. Take the entire side below v through B, with v restored. Every proper child branch of B has open logical order at most E, except at \(o(m)\) records. Indeed otherwise choose one offending branch per such record. If there are linearly many, their disjoint union has order \(\Omega(ms_i)\). Its outside neighbors are among C and the chosen parent joints. Include those neighbors as damaged and forbidden, at total cost \(O(m)\). The uniform extraction at \(R_i\) supplies an eligible patch inside one open branch. Its block is a strict descendant with larger sum, impossible. This uses the maximum of the **individual** branch sizes, not a bound on their total.

The remainder of the proof uses only the chosen side, its entry v and its extended access from a. The logical open side is connected. Its only other exits are to C, and there are at least two different such sites by original 3-connectivity. Include all corresponding slots. Everything here is private between records except at C.

## Controlled physical choices

Each exit label y is accessible by a simple route from a, going through B from v to a site of B different from v. Direct contacts at v were excluded. To reach v, use the original \(\ell\)-edge approach and for each ancestor a passage on a longest cycle with disjoint links, of logical length at least \(c(L)/2\) and at most \(3c(L)\). At a bridge just use it. Inside B the [weighted turn construction](weighted_carrier_cut.md#the-cost-of-a-single-turn) gives both a long choice with at least \(c(B)/2\) logical edges and the translated menu of width at most \(f(c(B))\), with routes in a union of \(O(c(B))\) logical edges. Continue to y through at most one child branch of order at most E and a last edge. Thus the a,y support provides a price at least \(E/2\) and an adjustable menu. Fix the same route before B for these choices. All logical routes used have \(O(E)\) steps.

If any exit is off P, choose one such label per record. These private arms to \(C-A\) cost \(o(m)\) records by [the slow-width estimate](on_path_labels.md#long-adjustable-approaches-to-a-cut), with the larger of the long choice and the top of the menu. Hence we can suppose **every exit of the side is on P**.

We use the following consequence of [positive-part charge (7)](high_route_access.md#prices-when-terminal-labels-repeat). Choose one logical path per record with ends on A, all internal sites off A, no edge on the base path and distinct ends. The paths are private off A, with no shared edges. Either or both endpoints may repeat. If their logical lengths are \(O(E^j)\) for fixed \(j\ge1\), their maximum physical prices are \(O(E^j)\) outside \(o(m)\) records. Indeed the proof with a uniform even edge set applies without private starts, since each added path lies on a circuit with the base and a circuit must consume an entire added path. The sum of positive excesses is at most m, so at most \(m/s_i\) paths have excess above \(s_i\). A bounded number of these selections can be made separately. For a whole list of options on one arm select the worst price in that record, rather than summing the estimates over menu entries.

In particular every chosen a,y support above can be used with main price b satisfying \(E/2\le b\le K_1 E\), dominating its menu, except at \(o(m)\) records. When needed choose the worst exit label per record to obtain the uniform upper bound. The constants here and below use only fixed data.

For any two selected labels y,z supply the a,y main choice and the other two passages as follows. From z reach the a,y route on its part **strictly after v** in the logical open side and stop at first hit. This can be done in \(O(E)\) logical steps. Through child branches use their order bound. Inside B join two nonentry sites on an arc avoiding v of a common cycle, or use their common site. If the contacts enter the same branch one may instead join them there. Start toward the inward neighbor of y and stop at the first hit even when it occurs earlier in a child. Lift the joining path and use the two sides of the selected a,y route. They give simple a,z and y,z passages with sum at least b and neither uses the unused P tip. Their physical prices are \(O(E)\) by the preceding charge, once more choosing a worst pair if needed. Independently both a-to-label spans are at least \(E/2\) by the long choices. This construction only uses disjointness between records and one turn at a time inside a record.

## Why the chosen side folds

Test the fold to one terminal of all its C ends, retaining v. A failure gives a path of power price Q between **distinct** actual labels y,z, allowing price two for a duplicate. A cycle avoiding the folded vertex is impossible. One using edges from the same original site would already have been a physical dyadic. Choose one opening per failure. Its interior misses C.

The opening has \(O(E^2)\) logical steps. Inside the chosen B a simple path has length at most \(c(B)^2\) by the [vine bound](vine_triples.md). It can use at most two open child branches, or lie wholly in one of them, because each attaches at a single joint. A physical path between different logical sites through complete slots projects simply by privacy of slot interiors. If v is on A and used by the opening, split there before applying the positive-part charge. The two portions have distinct ends and interiors off A. In every case the charged paths use no base edge since the label incidences start at sites of the open side. Thus outside \(o(m)\) exceptions
\[
                        Q\le K_2 E^2.
\]
The opening itself need not serve as the third-tip passage in a lengthening.

At each Q the unordered pairs form a simple dyadic-free graph on C. Two copies close a \(2Q\)-cycle, and a simple dyadic in the projection lifts with multiplier Q. The interiors of the selected openings are disjoint even if some use their own entry. The graph on C has order below N, so is 2-degenerate. Orient with outdegree at most two, and name the tail y. Use its a,y arm as the main pair. At dyadic floor D of b the tail multiplicity is \(O(\log(2D))\), because \(Q\le 4K_2D^2\).

Here is the count for these orientations. Globally color the labels to separate y from z, retaining a constant fraction in expectation. At each D partition into \(O(\log(2D))\) classes with private y in a class. The a tips are private **over all classes and scales**. Use bins of \(D/J\) consecutive sites with a fixed sufficiently large dyadic J so that z cannot be in the bin of a, by the span lower bound. For z outside the two main bins use the [fixed-end short-arm count](two_path_targets.md#a-fixed-end-version-of-the-private-pair-count) at lower scale \(128D/J\), with logarithmic exponent six in its outside-bin estimate. For z in the y bin use the summable light-pair count. These bounds remain summable after multiplying by the class count, by choosing f slowly enough. More explicitly for width j choose a scale beyond which the normalized tail including the logarithmic factor is less than \(2^{-j}\), and start width j at four times that scale since \(c(B)\le E\le 2b<4D\).

For the remaining heavy pairs at a given D the label count is \(O(m\log(2D)/D)\) over the classes. Union these labels and apply the [individual-site overlay](r1.md#targets-in-one-of-the-small-rail-bins) from y to a **once** over all classes and scales. The source sites y can repeat, the opposite tips a cannot. The z,a option alone pays both gaps in its own bins, since the z,y price is at most \(D/J\) and their sum is at least b. Thus two occurrences at one y in a reassigned label must have z on opposite sides. The charge is the summable label count plus \(O(|C|)\) once. Disjoint supports off P are available throughout. This proves \(o(m)\) failures.

## A single block and its actual entry cost

By [the physical fold comparison](median_reflection.md#application-to-the-hanging-components), success implies exactly two C edges, to distinct labels, and at most two physical incidences at v. Since B is 2-connected, it already needs at least two distinct logical edges at v, each using at least one incidence. Thus v has degree two on this side and there is no pruned lead.

There is no proper child branch. Such a branch needs at least two different C sites besides its joint by original 3-connectivity. This uses both C edges. The sites of B other than v and this joint would then be separated from the rest by those two sites in the original skeleton. The circumference is large and there are many outside sites, a contradiction. Thus the side is the single B with its exit slots. The proof applies to the entire slot expansions. It has not passed 3-connectivity to the physical graph.

Use the common entries and labels for the repeated-multiplicity pruning and [bypass argument](bypass_labels.md#one-deletion-for-all-surviving-labels), using the long adjustable arms just obtained. Choose the access to v on its prescribed logical route, allowing all physical slot choices there. Here M is the maximum v-to-folded-terminal price, growing at least as \(c(B)/2\). If the folded menu has no interval of excess \(\delta M\) for the fixed \(\delta\) of [median reflection](median_reflection.md#application-to-the-hanging-components), we get the strictly smaller route violation there. Assume now that there is such an interval.

### Paying for the access separately

Let t count the logical steps before v and F be the maximum price on that access. For every slot above the fixed threshold take its true-slot interval. At smaller prices take the maximum as a singleton. These choices are independent and give an access interval with excess at least
\[
                           \delta_0 F-K_3t
\]
for fixed positive \(\delta_0,K_3\). If \(t\le\theta(F+M)\) for sufficiently small fixed \(\theta>0\), the combined a-to-either-label menu therefore has a full interval of excess \(\Omega(F+M)\).

Here is the required extension of [median reflection](median_reflection.md). Use scale \(F+M\) in place of M to choose R and the terminal window (2), directly from this combined interval. Access is now variable. Every active label has arm maximum \(b=F+b_0+1\) in \([R/2,O(R)]\), where \(b_0\) is its internal maximum. The unit change is available by varying the three-socket part with a fixed access. The other two passages of total cost at least b are constructed using the maximum access, as in the fixed-access proof. The projection on pairs of actual labels never needs the access.

For the source-to-label bin count (3), use the access interval and the **whole** internal menu. Write \(d_0\) for its internal minimum. The total excess on this arm before adding turns is at least
\[
      \delta_0 F-K_3t+b_0-2d_0-1
          \ \ge\ \delta_0 F+\eta' b_0-K_3t-O(1)
\]
by the same damaged margin with fixed \(\eta'>0\). First choose a common positive lower bound on the combined excess divided by \(F+M\) by taking \(\theta\le \min(\delta,\delta_0)/(2K_3)\). This fixes a lower bound on \(R/(F+M)\). Decrease \(\theta\) again so the last display is \(\Omega(R)\) on every active label. Use logarithmic amplification on just the internal menus of a simple bin cycle, adding the independent access intervals exactly. This gives the same endpoint loss and a positive excess per arm before that loss, choosing the bins sufficiently small. No assumption that the access interval reaches F was made. All other steps use unchanged real arm choices and the true window.

Thus the family with \(t\le\theta(F+M)\) has size \(o(m)\). In the remaining long-access case the actual logical edge count satisfies \(t>\theta(F+M)\), hence tends to infinity. The proof does not bound the volume of the return core carrying the approaches. It provides no uniform upper estimate on their lengths.

## Verification

[The finite tests](check_successful_block.py) use Python 3.10 or later with assertions enabled. Run `python -B check_successful_block.py` and compare [the receipt](check_successful_block.txt). They test the rooted-block and access accounting independently of the asymptotic estimates. The proof is written, conditional on the cited inputs. The fixed-parameter growth issue and the finite least counterexample remain unresolved.
