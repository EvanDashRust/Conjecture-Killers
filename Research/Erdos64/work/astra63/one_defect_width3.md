# Width three with two arbitrary exceptional vertices

29 December 2026 UTC. Use the independent price assumptions of [weak_width3.md](weak_width3.md). Each edge is bare or offers a positive integral interval \([l,2l+1]\). The following extends the width-three exclusion to **two defects in arbitrary positions**.

**Theorem.** Suppose a finite simple graph has at least four vertices and treewidth at most three. Let \(b,c\) be distinct vertices. Require all other degrees at least three, \(d(c)\ge2\), and no degree assumption at \(b\). Some simple cycle with at most **50 logical edges** admits a dyadic total price. In particular an opened graph with two bivalents cannot avoid all dyadics at this width, regardless of whether the bivalents lie in a common bag of any width-three decomposition.

**Local version.** In a patch with three boundary ports completed to a clique for the width test, ignore all edges between the ports. Suppose there is one interior bivalent and every other interior degree is at least three. If all cycles on at most 50 logical edges avoid dyadic prices, the patch has at most **30 interior vertices**. The finite list in the proof is an upper list. Some of its candidates may be infeasible.

To obtain the theorem, the case \(d(c)\ge3\) uses the ordinary two-port result, taking \(b\) and another site from the same tetrahedral bag in a 3-tree completion. Otherwise choose any such bag containing \(b\). From the four vertices choose a boundary triple containing \(b\) and excluding \(c\). Apply the one-bivalent patch argument, then restore any subset of the three boundary edges. Require two of the three boundary degrees at least three. All closures are excluded by the final test.

## One marked interior vertex

Use the same rooted 3-tree grammar as for the [ordinary patches](weak_width3.md). Call a patch marked if it contains the unique interior bivalent.

* A marked patch starts at the tetrahedral production in which the forgotten vertex has degree exactly two. All optional children are ordinary.
* Parallel extension joins an ordinary patch along the three current ports.
* At a later tetrahedral production put the marked child on one face and any ordinary children on the two other inward faces. The marked child can be on the first inward face by symmetry. Use all boundary permutations. Choose any subset of direct incidences of the vertex being forgotten and require its degree at least three. The extension without any new real edge is included, since an already full vertex can be forgotten.

A bivalent that is a port of an ordinary child has no imposed degree there. Every nonempty ordinary child must be a graph on the exact 19-type list. The ordinary two-child and direct-edge exclusions apply whenever only these ordinary pieces are being tested. There are 353 extension choices after these and the ordinary internal tests, including parallel extension and the empty tetrahedral extension.

Each extension increases the number of interior vertices, even the one forgetting a port without introducing any edge. Process possible marked outputs in increasing order of that count. At a fixed count keep every graph not excluded, up to boundary permutations and graph isomorphism using the same individualization test as before. The computation takes every listed graph through **every** extension and saves outputs at larger counts. The run visits 1,950 candidate types. All 7,412 degree-feasible root closures fail the single-path prefilter. After the last test the entire queue, including all outputs above 30, is empty.

## Pretesting attachments

Two pieces here share three ports and are otherwise disjoint. For each pair of ports list all simple connecting paths, and separately list those avoiding the remaining port. A path on one side can be combined with any on the other when at least one avoids the remaining port. Each test concerns a genuine simple cycle. Distinct cycles may use the vertices and edges in different ways.

For a quick rejection, evaluate one side's internal cycles through 32 and the cycles obtained by joining its eligible paths to a **single** path of length \(t\) from the opposite side, where \(1\le t\le12\). Retain crossings through 31. Use one new mask bit for the outside path. This relaxation is valid even if it has many active edges.
 When all its prices are bare, leave the bit clear. Otherwise let \(S\) sum the positive excesses \(l-1\) after replacing \([1,3]\) by bare. The path offers all prices in
\[
                      [t+S,\ t+2S+2].
\]
Treat this as one active edge of lower price \(1+S\) together with \(t-1\) bare edges. That common choice works as a subinterval on every tested crossing. This argument uses no route which passes the spare port twice.

For a surviving pair of pieces use disjoint edge-mask ranges and combine their internal tests with all appropriate crossing paths up to length 50. Apply the price test proved in the ordinary note. Its return codes describe only the cycles tested at that step. Code zero excludes the production. Code one means no bare dyadic among those cycles. Code two means that some active support passed the relaxation and the checker also applies direct DFS through 50 before retaining the graph. On root closures either pretesting, the joint test, or the additional DFS must exclude it. No survivor of the relaxation has been promoted to a physical realization.

## Verification

Run `python -B check_weak_width3.py` and then `python -B check_one_defect_width3.py` with Python 3.10+ and assertions enabled. The second [program](check_one_defect_width3.py) imports the ordinary calculation and explicitly tests the active-support engine on a bare 32-cycle mask. In the [receipt](check_one_defect_width3.txt), each five-column row records interior count, number of candidate graph types, then the numbers of extension tests with codes zero, one, two after the single-path prefilter. Repeated extension choices count separately. A direct check of the queue and of every admissible closure ends the program.

This is an executable finite verification. There is no proof-assistant certification or inference that an arbitrary opened graph must have width at most three.
