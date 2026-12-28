# Explicit extraction with clean bivalents and two outside neighbors

Here the graph under extraction has maximum degree at most \(\Delta\). It can arise **after** deleting a vertex or a set of high-degree sites. We change the neighbor hypothesis in [weak region extraction](weak_region_cutoff.md#output). Assume the following instead.

1. Every nonempty set avoiding the damage with at least three sites outside has at least **two** different outside neighbors. Each undamaged vertex has degree at least two.
2. No two undamaged bivalents have a simple two-edge path between them.

The output still has the same bound \(K=2^{\max(2^{100},(1000S\Delta)^{100})}\) at \(S=2s,\ s\ge128\), initial damage at most \(n/S^3\), and output damage at most \(2m/s\) at order m. The new hypotheses are inherited, marking every retained site with any lost incidence. The graph uses the original independent weak intervals on its edges. No assumption on the lengths across an omitted part of the graph enters the proof.

## The bare extraction

First use these new conditions in place of the three-neighbor condition in [the bare extraction proof](closed_region_cutoff.md#finite-lemma), keeping that note's original parameters at s. We show that its conclusion still holds, with the modified inherited conditions. The proof of minimal-region expansion is unchanged. The [stable graph](stable_expander.md#statement) has anchor set of size \(a>R^{490}\), a 3-connected central skeleton of minimum degree at least three, and a modulus H with an odd factor by the [cycle exclusion](outside_residues.md#fixed-returns-and-the-cycle-spectrum). This stable input assumes no lower degree bound. Every path in the stable graph between two specified distinct anchors has the same length modulo H, and no such path has power length, even one or two.

Use the [private pieces](trunc_skeleton.md#two-rounds-of-maximal-small-sets) and the same exclusion of the deleted set and all pieces touching it. The excluded order e is below \(R^{330}\). For a remaining piece of order p with d damaged sites, including all losses from taking the minimal region, the inequality \(d+2>g(p)\) still holds. Examine the new case \(d=0\).

* An undamaged piece cannot hang from only one anchor. Nor can it have an undamaged one-joint attachment at an internal site. Either would violate condition 1 in the original graph, as all stars there are intact.
* Consequently a piece with \(d=0\) represents the through graph of a skeleton link, with two poles, 2-connected on edge completion. Every internal bivalent retains its exact two original incidences. All terminal prices agree modulo \(H>2\). By [the zero-exception part of clean strands](clean_strands.md#decomposition-and-clean-pieces) this graph is just a path of length at most three. That proof uses distance two only. No six-edge exclusion is used. Lengths one and two were ruled out by the odd factor, leaving length three. In particular \(p=2\).
* Such links form a matching, since two at an anchor would put two undamaged bivalents on a two-edge path.

Let b count these free pieces, so \(b\le a/2\). Write \(h=\log_2(40R^2)\) and \(\theta=s^{-3}\). All remaining pieces with positive damage still satisfy
\[
                d-\theta p\ge1/2+p/(s^2 h)
\]
by [the old charge](closed_region_cutoff.md#the-charge-with-no-cost-free-link), using \(d\ge1\) at small p. Their number j satisfies \(j\ge3a/2-e-b\ge a-e\). Every link has a nonempty interior, and discarding a touched piece costs at least one site. Summing over the positive-damage pieces and charging the b free ones separately gives
\[
         j/2+(n-a-e-2b)/(s^2h)
                \le n/(s\log_2(2n))+\theta(a+e+2b).
\]
As \(e<a/2\) and \(a+e+2b\le5a/2\), we have
\(j/2>(a+e+2b)(\theta+1/(s^2h))\).
This gives the very same contradiction \(n/(s^2h)<n/(s\log_2(2n))\), since \(2sh<L\) at the stated parameters. This proves bare extraction with the modified hypotheses.

## The arbitrary intervals

Use [the minimal-region and centroid proof](weak_region_cutoff.md#from-a-minimal-region-to-a-central-block) at S. Its charge for branches uses only that a branch cannot have full stars and a single exterior neighbor. Condition 1 supplies this. The witness paths, clique construction and arithmetic in the case of many selected edges do not use the lower degree assumption at all.

In the other case delete the few selected edges of the centroid block and mark their ends. Every remaining undamaged bivalent had the same incidences before, so condition 2 holds. Use the new bare extraction at s. This proves the assertion. Any additional requirement on sets of sites avoiding a larger marked class, such as three outside neighbors away from terminal sites, persists when all losses are marked.

This use of a matching of free length-three links is separate from a calculation for an arbitrary high-degree graph with a physical apex. The degree bound is required only in the graph passed to extraction.
