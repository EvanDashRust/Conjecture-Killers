# An uncrossing forest for short marked returns

1 January 2027 UTC. This is a finite strengthening of the [shared-visit rule](flex.md#3-permitted-shared-visits-and-cancellation). It saves a logarithm in the order comparison and counts short new returns **without any charge per price scale**. The first two sections do not use connectivity, degree bounds, costs or dyadics.

## 1. Minimum routing

In a simple finite graph designate an arbitrary edge set F. Let T be a set of t required terminals and D a superset of the terminals. Use the path rules below, assuming feasibility.

1. Take edge-disjoint simple paths between different sites of D, each with at least one end in T and at least one F edge. Use each T site as an end exactly once. End uses in \(D-T\) are unrestricted.
2. A through visit to a vertex may be flagged if both used edges are in F. At every vertex permit at most **one** unflagged through visit in the entire family. Through visits at D must all be flagged. Flags can additionally be confined to any specified set, provided the initial family is feasible.

Minimize total length m, with unit lengths for now. Split every terminal **end occurrence** away from all other uses of its vertex, giving that incidence its own leaf. Do not split through occurrences, even at a site also used as an end. Call this graph W, omitting isolated vertices.

**W is a forest.** If there were a simple circuit, erase its edges. At a visited vertex, if the two erased incidences were paired, remove that transition. If they were from two different transitions, pair the two surviving partners. At least one of the cut transitions was flagged, so the new join uses an F edge. If both were flagged keep a flag. Otherwise the old unflagged transition was consumed, leaving room for the new one. This preserves the visit rule, including at D.

Follow the new transitions to get trails between the original leaves and possibly closed trails. Discard the closed trails and any trail not serving T. A changed terminal trail includes a new join and hence an F edge. A trail not using a new join was an unchanged full path. Every retained trail has distinct actual ends by the one-end rule on T. After restoring the original terminal identities erase any repeated-vertex section from a retained trail. At two internal occurrences one was flagged, so an F edge remains at the simplified join. Two flags leave a flag, otherwise use the released ordinary visit. A repeated terminal end meets a flag since it is in D, leaving an F incidence at that end. Continue until simple. The total length has strictly decreased, impossible.

This proves the forest assertion for **all** its edges. W has at most \(2t\) leaves, all other vertices have even degree and a shared through vertex has degree at least four. The number of such vertices and the sum of their degrees are \(O(t)\). Suppressing degree-two sites leaves \(O(t)\) segments. The assertion also holds at arbitrary positive edge costs. A terminal end lying at a degree-two through site under the original identities does not affect the forest count.

## 2. An exchange bound for short new paths

Delete the branch sites of W and any further q designated **sites** from its through segments, also omitting D sites where the later test requires them absent. This leaves disjoint internal rails R, numbering \(O(t+q)\) if all omitted D identities outside branch sites are counted among q or among \(O(t)\) old end identities. One may omit additional cuts by including their number in q. In applying the test one can equally take any sublist of vertex-disjoint degree-two rail pieces off D and use their actual number b.

Consider new paths whose open interiors miss W in the original graph and all D sites. Require no new edge on W and disjoint interiors. They may have either of these forms, separately.

* A matching of paths between **different rails** through F, each of at most a edges. A same-rail path of length at most a with span greater than a is already impossible by direct substitution.
* Arms from distinct rail sites to a set of h labels, with the arms private except at these labels. Each arm contains F and has length at most a. The labels must lie off W and D for the ordinary version, with the rules in the next paragraph for occupied labels. The rails used for the count contain no label.

If a label is on W or in D, require each arm arriving there to end in an F edge and allow a flagged visit there. Its arrival can be used even at an occupied vertex. When some labels are on the rails one can first cut at those labels, losing at most h possible starts and increasing b by at most h. For \(a\ge1\) the counts in the two cases are respectively
\[
                             O(ab),\qquad O(a(b+h)).              \tag{1}
\]
Here ordinary off-W labels may use an unflagged visit since no original path uses them.

For the matching case thin greedily until all different tips of different retained records on each rail are separated in rail distance by more than \(2a\), at loss \(O(a)\) per selection. For the arm case thin the starts only, at cost \(O(a)\) each. Project onto the rails or onto rails and labels, permitting parallel edges.

No projected circuit is possible. Otherwise remove on each visited rail the section between the two incident sites and put in the indicated paths, joining at the labels only in the arm case. The removed length is strictly greater than the inserted length in total, also for a parallel pair. This operation is a re-pairing of the **terminal paths**. It is not an assertion of a physical cycle through all the old endpoints. At each rail tip just one continuing old edge and one new path edge are paired. Every changed trail visits a new path in full, giving an F edge, or is discarded. At a label on W or D the extra visit uses a new flag. The same loop erasures and disposal of unneeded trails as in §1 give a shorter feasible family. This proves (1). Short same-rail paths of span at most a must be counted separately.

If new arms end in F and **all their labels allow flags**, the proof needs neither a distinction between occupied and unoccupied labels nor a cut through rail identities not used as actual labels.

## 3. A single logarithm instead of two

Under the full hypotheses (1) of [the quadratic comparison](flex.md#1-statement), necessarily
\[
                   \boxed{\displaystyle n\gtrsim
                             M H^2/\log(2+H).}                 \tag{2}
\]
We give a proof independent of the multiple-band step there. Take the cover Y of F in [unit toll](unit_toll.md) of size \(h=O(1+n/H)\). Use D just the rim C and T the original starts of [the first bank](two_pass.md#3-a-first-bank-returning-to-c). Minimize by §1, allowing all flags and continuing to forbid disregarded edges. As in [the short-path extraction](flex.md#4-why-too-many-short-paths-are-still-impossible), \(m\gtrsim MH\). That extraction needs no cap on the set of allowed flags. There are no off-C end labels in D here.

Suppose the ratio in (2) tends to zero. Thus \(h+M=o(m)\). Make the second access test of [flex §5](flex.md#5-reaching-the-cover-a-second-time), avoiding C, Y, exceptional sites and also the branch sites in W. These cost only \(O(M+h)\) marks in [the finite flow estimate](growth.md#2-a-finite-flow-estimate). There are at least \(m-O(M+h)\) distinct remaining starts before the flow. We obtain \(\Omega(m)\) private arms to Y with last step in F, of length \(a=O(\log(2n/m))\). Any arm using an edge of W must be a single edge at a Y site. There are \(O(h+M)\) such losses by the degree sum at branch sites. Apply the arm version of §2 to the surviving rails, cutting at the indicated sites. All labels can carry flags. This yields
\[
            m=O((M+h)\log(2n/m))
                =O\big((M+n/H)\log(2+H)\big),
\]
a contradiction. In fact the same proof gives the first big-O estimate whenever \(h+M=o(m)\), for any cover number h and the minimizing length m. All finite-tolerance and comparison qualifications of the cited result apply.

The only price input in this last step beyond the initial short-ear test is the **size** of a cover. No price is assumed on the flag transitions. In particular no large label is physically visited twice in a simple cycle by this argument.
