# A constant-load test for every binary observable on even cycles

Let G be a finite simple graph with a Hamilton path P. Assign arbitrary bits to its edges. A balanced cycle has bit sum zero. All cycles are simple. The bits can in particular be physical price parities. All the experiments below run regardless of f. The successive detection clauses concern only the proof.

**Claim.** There are nonnegative weights on balanced cycles with both properties below. They are the same weights for **all** the tests.

1. The load of every edge (sum of weights of cycles containing it) is at most 32.
2. For every binary linear functional f on the cycle space that is nonzero on some balanced simple cycle, the weight of balanced cycles on which f is one is at least one.

For example one can test whether the cycle uses exactly one of two given edges. The assertion is much more specific than the existence of a single nonzero even vector. A disconnected vector of total bit zero need not be a sum of balanced circuits.

## Coordinates and the pivot calculation

For each chord i let \(I_i\) be the interval of **edge indices** on P between its ends. Use the fundamental cycle \(C_i\) of that chord as one basis element. Call the chord even or odd by the bit of \(C_i\), denoted \(s_i\). Write \(v_i=f(C_i)\).

For any tree and a sublist of its fundamental cycles all having bit zero, take a uniform binary combination of these cycles. Every simple cycle in the tree plus those chords is balanced by the basis property. Decompose the combination into edge-disjoint simple cycles, using a fixed rule for choices. Take expected occurrence counts as weights. Edge loads are at most \(1/2\). If a listed cycle tests one under f, the combination does too with probability \(1/2\), so the expected number of cycles testing one is at least \(1/2\). This holds conditionally on a random choice of tree and list independent of f.

A pivot list consists of chords j with pairwise edge-disjoint \(I_j\), each with one cut position \(p_j\in I_j\). Switch any subset of the list by replacing those P edges with the corresponding chords. This gives a spanning tree. Indeed the uncut parts of each switched interval plus its chord reconnect its two banks, and there are still \(|V|-1\) edges. For any chord i outside the pivot list, its new fundamental cycle has old coordinates
\[
                   C_i+\sum_{j\ {\rm switched},\ p_j\in I_i} C_j.       \tag{1}
\]
The right side uses just the tree and i because all cut positions cancel. The formula also holds for any unswitched chord i.

First use the original tree and all even chords with weight multiplier 2. Henceforth if f has not already been detected with weight one, every even chord tests zero.

## Odd intervals

In the family of odd intervals pick one of least right end, mark that rightmost edge as its cut, and remove all intervals containing the cut. Repeat. The picked intervals are pairwise edge-disjoint and **every** odd interval contains a picked cut. Use these pivots, switched independently with probability \(1/2\), and the zero-bit fundamental list of the resulting tree, with weight multiplier 8.

If an odd i contains a cut of an odd j with \(v_i\ne v_j\), then i is not itself a pivot. In (1) the two conditions bit zero and f one are consistent affine equations in the fair switch bits, since switching just j works. Their joint probability is at least \(1/4\). Thus f has been detected. Otherwise at every picked cut all covering odd intervals have the same value.

Group the odd intervals by connected components of their edge-intersection graph. In each component choose an interval covering its first index and reaching farthest right. Continue from the last index reached by choosing an interval containing that index and reaching farthest right, until the last index of the component is reached. This gives a covering chain with consecutive overlaps and no nonconsecutive edge overlap. Indeed any later extension meeting an earlier interval in an edge would have been an option for the intervening step. Two consecutive fundamental cycles have symmetric difference a simple balanced cycle, since the two P arcs share a nonempty path, and the two chords are distinct. Give all these cycles unit weight. Their total loads per edge are at most four, since any one P edge lies in at most two covering intervals and each is used at most twice.

If still undetected, f agrees across each covering chain. Every odd interval contains a picked cut, and a member of the chain covers that cut. Hence \(v_i\) is constant on each odd component. Denote this value by its component bit. Different odd components have disjoint index intervals even though their underlying vertex sets may touch.

## Reaching across even intervals

For each odd component choose its first or last index by an independent fair bit. At that index choose an odd interval of the component containing it, by a fixed rule. These are new disjoint pivots with the chosen cut positions. Repeat the independent switches and zero-bit fundamental construction with multiplier 32.

If an even chord i meets two odd components having different bits, its interval contains a boundary index of each of them. Both chosen cuts lie inside with probability at least \(1/4\). Conditional on this, the two equations for i in (1) are consistent, since switching just those two pivots works. This gives detection at weight at least \(32/(4\cdot4\cdot2)=1\). Therefore every even chord touching more than one odd component sees only one component bit unless f is detected.

It remains to compare consecutive odd components L,R in the same connected component of the intersection graph of **all** intervals, if no one even interval meets both. Call this a gap. Take a shortest chain of overlapping intervals from an odd interval of L to an odd interval of R, with only even intervals internal. Such a chain exists. For example cover the indices from the last edge of L to the first edge of R by following intervals across the gap, always extending as far right as possible. The extensions across those boundaries have to be even. Any shortest chain has no nonconsecutive edge overlap.

Add the symmetric difference of all its fundamental cycles with weight one. This is a single balanced cycle. Along the chain the right ends strictly advance except possibly at the last step, and the left ends strictly advance except possibly at the first step. Indeed consecutive intervals overlap, nonconsecutive ones do not, and the chain leads from left to right. Equivalently use the farthest-extension chain just described with the two odd ends chosen at the boundary indices. When adjoining a new interval its intersection with the union so far is a nonempty P segment of the last interval still retained on the current cycle. Replace that segment by the rest of the new fundamental cycle. Beyond the old right end all new vertices are fresh. A left extension at the first step is fresh as well. If the last interval ends earlier, the replaced segment is simply the whole last interval and its replacement is its chord. Endpoint equality with an older interval causes no repetition. This proves simplicity by induction. The two odd end bits give balance. This cycle detects any discrepancy of the two component values.

The simultaneous load of these last cycles is at most three. For any gap, its chosen interval union cannot reach the last index of the left component of the **previous gap**, since any internal interval doing so and reaching the current left component would already span the previous gap. Every internal interval meets or lies to the right of the current left component's last index, in the sense that its right end is at least that index. The analogous restriction holds on the right, using the next gap's right component's first index. These bounds follow directly on the farthest-extension choice. Thus unions for two gaps with at least two other gaps strictly between are disjoint in edge indices. This also controls chords, since a chord used contributes its nonempty interval to that union. Use the gaps in each overall connected interval component separately.

## Completeness of the tests

If not detected, f vanishes on even chords and is constant on odd chords within each overall connected interval component. Indeed adjacent odd components there were compared in one of the preceding steps. A simple cycle uses chords in only one overall component. Otherwise its fundamental expansion splits into nonempty even edge sets with disjoint edge supports indexed by these components. A simple cycle has no such split. Hence any balanced cycle tests zero, proving completeness. The loads are bounded by \(1+4+4+16+3=28\), within the stated bound. All experiments in the proof may be interpreted as finite averages.

The [mixed-gap check](signed_gap_check.py) and [receipt](signed_gap_check.txt) test the farthest-extension construction. Run `python -B signed_gap_check.py` with assertions. The check covers all 59,049 absent/even/odd inputs on six sites and 10,000 larger samples at seed 613. It does not test the pivot experiments. The [general proof](signed_graph_cover.md) gives a different argument on arbitrary graphs.

This proof needs an actual spanning path in the graph being tested. It makes no assumption of a Hamilton path in a counterexample. Applications may take an actual path and privately routed chords, suppressing their interiors only when the cycles and their price parities lift exactly.
