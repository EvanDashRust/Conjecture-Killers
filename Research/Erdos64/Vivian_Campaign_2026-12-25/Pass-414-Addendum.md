# Pass 414 addendum — the linear bound supplies uniform parents inside every maximum packing

29 December 2026 UTC. This closes part of the transfer distinction identified in [Pass 414 §6](Pass-414.md). It is an elementary consequence of [Mabel's linear short-cycle packing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/295c54b156bdc7f0c9ee859092254ea68cef45f2/Research/Erdos64/work/astra63/short_logical_packing.md), independently audited [here](Pass-414-Mabel-Audit.md). It does not assert that a particular maximal short packing extends to a maximum one.

## 1. No tie-break is lost

Let \(n\) be logical order and \(q\) unrestricted maximum vertex-disjoint cycle packing cardinality of an actual opened atom. The new bound supplies a fixed \(\delta=1/(2g(C_*+1))>0\) with \(q\ge\delta n\) for sufficiently large atoms.

**Every** maximum-cardinality packing \(\mathcal C\), with any fixed tie-break (e.g. minimum high usage or minimum phase, in their appropriate order), has total cycle length at most n. Fix
\[
                              L=\lceil 8/\delta\rceil .
\]
The number of parents of logical length greater than L is at most \(\lfloor n/(L+1)\rfloor\le\delta n/8\). In particular at least \(7\delta n/8\) of the parents are of length at most L. This follows regardless of whether the original maximal short packing overlaps the selected maximum packing.

Thus **the short-parent supply is available simultaneously with unrestricted maximum-cardinality augmentation**. The constants here have not become smaller; the distinction is the packing license. The earlier warning applies to the particular given short packing, not to the existence of a positive fraction of short parents in a maximum packing once linearity is established.

## 2. Uniform bounded stars in a growing sequence

Assume the additional hypotheses of [weak activation tightness](https://github.com/EvanDashRust/Conjecture-Killers/blob/295c54b156bdc7f0c9ee859092254ea68cef45f2/Research/Erdos64/work/astra63/weak_activation.md), including the three-neighbor unmarked-set condition and a fixed linear edge bound \(|E|\le A n\), and fix one qualifying physical interval per active slot before performing the count (bare slots have price one). This is the setting for the actual opened rigid graph discussed there. The argument uses only chosen intervals, not all menu options.

For a growing sequence of these atoms, use tightness by number to choose a fixed positive integer price cutoff J so that eventually fewer than \(\delta n/16\) slots have chosen lower endpoint exceeding J; bare prices are included by choosing \(J\ge1\). Discard each parent that touches **any endpoint** of one of these slots, including expensive spokes not part of its rim. At most twice the number of expensive slots are discarded, hence fewer than \(\delta n/8\). This stronger deletion is legitimate because parents are vertex-disjoint.

Set \(\Delta=\lceil16 A/\delta\rceil\). The number of vertices of degree exceeding \(\Delta\) is at most \(2A n/(\Delta+1)\le\delta n/8\). Discard every parent containing one. If a set of marked or pinned sites has size at most \(\delta n/8\), discard all parents containing them as well; in particular any fixed number of markers or named sites is allowed for sufficiently large n.

With the length cutoff above, the four discards cost at most \(\delta n/2\) parents in total. At least
\[
                              \boxed{\delta n/2}
\]
parents survive **within the originally chosen unrestricted maximum packing**. Every survivor has at most L logical vertices, maximum ambient degree at its own sites at most Delta, and every slot incident with those sites has chosen lower price at most J. The chosen rim admits an actual cycle by using these lows, of physical length at most LJ. Pigeonholing its length gives a subfamily of at least \(\delta n/(2LJ)\) parents with the same actual chosen length.

One can thin further to a uniform finite cyclic star profile. For every parent choose an ordering and record the bare/active and chosen lower endpoint of each rim slot. At each rim vertex record the finite list of its other incidences with their corresponding bare/active lower endpoint. Also record chords between rim sites, and equality relations among the bounded number of external neighbor labels *within that parent's incidence list*. No global external identities are equated. There are at most L Delta incidences and at most L Delta + L labels to record, with a finite menu alphabet. Therefore finitely many such profiles occur, independent of n, and one profile accounts for a fixed positive fraction of n. Each of its physical rim and incident slot intervals is bounded in the chosen weak menu, while global supports remain genuinely distinct except at specified shared exterior labels.

## 3. What this changes

The earlier concern was that obtaining many bounded-price short cycles by a maximal bounded-length packing did not allow the unrestricted replacement argument of [Pass 414](Pass-414.md). The new linear estimate eliminates that concern at the **supply** level: any unrestricted maximum packing already contains a linear uniform subbank with bounded own stars, under the stated tightness hypotheses. No change to the packing or tie-break is needed.

It does not guarantee bounded degree at the exterior neighbors, a bounded radius of ambient routes, independent reserved ears at every parent, or access to all potential menu prices. A parent may still have several links converging on an arbitrarily high exterior vertex, and the members of the uniform subbank might be connected only by long routes. No assumption of bounded marked-distance neighborhoods is made. The remaining task is to force simultaneous actual connections or divide the full graph into a bounded-rank exception, not to find short parents again.

[Independent arithmetic control](Pass414AddendumControl.js) checks 5,000 synthetic incidence-loss ledgers; [receipt](Pass414AddendumControl.json). The result is a counting argument with separate stated prerequisites, not a Lean replay or an absolute upper bound on q.
