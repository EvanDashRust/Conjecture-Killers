# Upgrading a large bank of long private paths to adjustable passages

30 December 2026 UTC. This gives a direct application to [long private returns](long_private_returns.md). The density is measured against the number of original paths, not against ambient order. The target length in the proof is **bounded above by an absolute constant**. The unbounded price comes from the original access.

## 1. Finite statement

Let G be a finite simple dyadic-free graph of order at most the one-defect minimum N. Let X contain its sites of degree below three. Let A be any source set disjoint from X. Suppose there are q vertex-disjoint paths, each starting at its own A site and then visiting R sites outside \(A\cup X\). We use just those prefixes. In particular q private A-returns of lengths at least \(R+1\) in \(G-X\) qualify. Denote \(m=|A|,\ x=|X|\) and take
\[
        T=2^{48},\qquad C=2^{2^{39}},\qquad
        \kappa=1/(2(C+1)T).
\]
If \(qR\ge 2(C+1)(m+x)\), and q and R are sufficiently large in absolute terms, then for every integer \(b\ge2\) there are at least
\[
                      \frac{\kappa q}{24b(2T+1)}               \tag{1}
\]
simultaneous adjustable records without any source holes. A record is a return between distinct sites of A, or an arm from A to X or to a new hub used by at least b arms. The latter may be on A or outside it. The supports are private off terminal labels, with all ordinary A tips distinct and disjoint from the shared labels. The only possible A sites on a record are its ends.

Each record gives **at the same actual endpoints** two lengths differing by one or two, and a length at least
\[
                            \tfrac12\sqrt{\kappa R/16}.         \tag{2}
\]
This long length need not be a member of the small-step pair. The construction also retains a witnessing cycle disjoint from all sources at every donor, though it need not use that whole cycle on a passage.

## 2. Many hits on cycles of bounded size

In \(G-(A\cup X)\) choose an inclusion-maximal packing of cycles of lengths **less** than T. Write W for the union. Use the \(qR\) sites of the fixed prefixes outside A as individual source sites in this graph. Take disjoint paths from them to W, at most one per target cycle, allowing trivial paths. Require no source visit after the start and no target visit before the end.

To see that there are at least \(\kappa qR\) such paths, use the vertex-split flow with capacity one on each site, from a supersource to the source sites and from each target cycle group through one capacity-one arc to a supersink. Delete physical transitions into source sites and out of target sites. Use high capacities except on actual sites and cycle group arcs. In a minimum cut of value f, pay with all individually cut sites and all sites of the cut groups, at most Tf sites. Let H consist of these sites and \(A\cup X\).

Every component of \(G-H\) touching a surviving source site misses W. Otherwise the last source before the first target would give a flow path avoiding the cut. These components induce a region U of girth at least T by maximality of the target packing. All their exterior neighbors are in H, and all their sites have full degree in G. By [explicit girth](explicit_girth.md) we have
\[
                    qR\le |U|+|H|\le (C+1)(m+x+Tf).
\]
This proves the claimed value by integral flow. Only this application to an actual induced region uses C. No quantity proportional to the number of target cycles has been added to H.

## 3. Retaining the initial long approach

Put \(r=\lfloor\kappa R/4\rfloor\). Discard the paths starting in the first r positions of any prefix and also the paths whose target cycle meets any such position. These two counts cost at most \(qr\) each, the second by the distinct targets. We still have at least \(\kappa qR/2\) paths. Take one per used original prefix, giving at least \(\kappa q/2\) different donors.

Extend the initial prefix from its A site along the chosen access, stopping at the first hit of its own target. The concatenation is simple by the prohibition on returning to the source sites. Even if the target itself met the prefix earlier than the assigned arrival, the retained approach length exceeds r. Distinct prefix-access paths are disjoint, and the open access portions meet no target. A directed conflict from i to j if i's initial prefix hits j's target has indegree at most T, because a target has fewer than T sites. Every induced conflict subgraph has a vertex of degree at most \(2T\), so an independent selection of size at least \(\kappa q/(2(2T+1))\) remains. The entire target cycles with their approaches are now disjoint and each meets A just at its own start. Take q large enough for at least two of them.

## 4. Why the switch keeps a long option

Apply [source activation §§1–3](source_activation.md#1-a-private-region-for-each-donor) at these disjoint targets. In the private region grown at a donor, let D be its nonbridge block containing the short target cycle. Use the retained long approach for the route to its first contact with D.

If at least half the original approach precedes that contact, this long prefix is common to all the passage choices. Otherwise D contains a simple path of length greater than \(r/2\). In fact a simple path ending in D cannot leave D after its first contact, since every exterior component in this region attaches at a single site of D. By [the 2-connected path bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits), D has a cycle of length at least \(\sqrt{r/2}\). The same two contacts of the switch in D have a simple path of length at least \(\tfrac12\sqrt{r/2}\) by two disjoint approaches to this cycle. The extension from the exit of D is fixed and exterior to D. As \(r\ge\kappa R/8\) for large R, this proves (2).

The tree and receiver operations give (1) and leave all these choices usable. In a return combining two donors hold one fixed for the switch test and use both long choices for the length test. There was no need to presume that an arbitrary path through the original return itself admits a switch.

## 5. Consequences and limits

Suppose \(q\ge\delta m\) at fixed positive \(\delta\), \(x=o(m)\), \(m\to\infty\) and \(R\to\infty\), however slowly. Then (1) gives positive density at every fixed b. If every physical degree is at most a fixed \(\Delta\), take \(b=\Delta+1\). No new hub is possible, since distinct incoming edges are required. At most \(\Delta x\) arms go to X. We obtain a **positive density of private adjustable returns of diverging length**, on the same source A. This applies when [the growing embedded long-return theorem](long_private_returns.md) yields such a bank and the degrees are bounded. A fixed positive density is stronger here than a lower bound with an inverse logarithmic loss.

For arbitrary degree, suppose A is a maximum-order packing of at most h physical paths in G, or a longest path of its parity between prescribed terminals. The [off-source private-arm bound](private_arms.md#a-parity-detail-in-the-arm-estimate) charges off-A hubs and X by at most four times their number plus \(o(m)\), using just the two sets of increments \(\{0,1\},\{0,2\}\). Taking a fixed \(b\ge16\), the off-A arm count is therefore at most \(4(x+\#\text{new off-A hubs})+o(m)\). Each such new hub receives at least b arms. Thus only \(o(m)\) arms go off A. A positive density of adjustable returns or **arms to reused sites on A** remains. In the latter case the number of new receiving sites is at most the arm count divided by b. This does not justify treating an on-source hub as a free point in a longest-path comparison.

The hypotheses about packing optimality are only for this last off-source deduction. If the original protected deletion intersects an optimal source \(A^*\), use \(A=A^*-X\) throughout §§1–4 and classify \(X\cap A^*\) with the on-source receivers at the end. For the off-source count take only arms ending off \(A^*\), which miss \(A^*\) internally. The difference in source order is \(o(m)\).

One may sharpen the last alternative. Pass to a subsequence. If the number of different on-source receivers is a positive fraction of m, keep one arm per such site. These are additional private returns on the original source, since all start sites were distinct and different from the receiving sites. Otherwise the receivers number \(o(m)\). Unless the returns already have positive density, a positive density of arms now go to these \(o(m)\) actual source sites. Discarding receivers of multiplicity less than \(\lfloor\sqrt{m/(1+\#\text{receivers})}\rfloor\) loses only \(o(m)\) arms. The remaining multiplicities tend uniformly to infinity.

Thus at a longest source of the stated kind the only alternative in this argument to positive density of long adjustable returns is positive density of long adjustable arms into a vanishing fraction of the **source itself**, with uniformly diverging load. The alternative does not authorize taking two arms through such a site while keeping it at its old source position. No order enhancement from many paths or closed descent for a fixed minimum follows here.

[Finite checks](check_long_activation.py) and [receipt](check_long_activation.txt) cover the quota arithmetic on smaller formal parameters, contact trimming and conflict thinning. These tests do not instantiate the astronomical constants of the girth theorem.
