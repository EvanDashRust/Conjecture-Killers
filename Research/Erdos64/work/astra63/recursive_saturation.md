# Saturation through a tree of physical three-contact passages

Work with all the inputs and the same class as [the threefold comparison](geodesic_threefold.md). In particular the host is finite simple 3-connected, the graph G in it is connected and dyadic-free of order at most N, and at most \(C d^{1-\delta}\) sites of G have lost a host incidence, for terminal distance d. The maximum simple terminal length is b. N denotes the one-defect minimum, possibly infinite. Include the earlier structural and finite-test hypotheses throughout.

**Claim.** For every fixed L, for all sufficiently large d in this class, \(b>Ld\). The argument is asymptotic. It neither proves that N is infinite nor decides a single case at an unspecified large finite order. No variation of a fixed finite N is assumed. The proof works with the corresponding hereditary comparison tests as in the preceding notes.

The heart is an implication under the assumption of a finite limiting infimum \(\lambda\) of b/d, defined as in [threefold](geodesic_threefold.md), with C enlarged to at least ten and \(\delta\) reduced to at most \(1/2\) if needed. By that comparison \(\lambda\ge3\).

> For **any** realizing sequence \(d\to\infty,\ b=(\lambda+o(1))d\), the terminal spectrum contains a consecutive interval of length \(\Omega(d)\).

Here length of an integer interval means last minus first. The conclusion does not designate the location of the interval.

## Why a tree, and what is affordable

Assume for contradiction that along a realizing sequence the longest consecutive interval is \(o(d)\). Set
\[
        M=d^{1/20},\qquad J=d^{2/5},\qquad
        0<\sigma<1/(100(\lambda+1)).
\]
The same thresholds are used on the entire tree. In particular \(M^3\log d=o(J)\).

Call a collection of passages available if a simple path between the original terminals is obtained for **every** choice of one internal path per passage, the rest fixed. We need the following test only for three-contact W's strictly smaller than N, with the specified pair among their three contacts. They have a unit by [the spare unit lemma](spare_unit.md). By [logarithmic amplification](logarithmic_amplification.md), in any available collection of such passages, the ones with maximum at most \(O(J)\) have **total width** \(o(d)\). Otherwise on them alone the loss \(O(J\log(2J))\) would give a linear interval, fixing all other passages. This test can use a completely different route from the one paying the maximum b.

A node consists of a graph, a terminal pair and a geodesic P in it. The root is G. Write n for the node distance and m for its maximum. All nodes below have \(n\ge J/2,\ m=O(n)\), with the same host conditions as the root, and all nonroots have at most three damaged sites. The nodes at any one depth are available together (with any branches terminating earlier fixed). Indeed each descent is inside a physical ear, including both its leads, with independent routes in the child. In particular at any depth \(\sum n\le\sum m\le b\).

### One step, stopping the splitting at M

At a node run [the moving split](geodesic_weak.md#Splitting-with-a-moving-threshold) to its last scale in \([M,kM)\), with k fixed sufficiently large that \(\log_k3<\min(.01,\delta/2)\). Use the active sections through that scale, **without** assuming their total mass is close to n. Leave the other surviving sections in place. For these survivors drop those with terminal maximum exceeding \(D^{1.005}\) at the last scale D. Use [the threefold assignments](geodesic_threefold.md#The-necessary-straddling-record) and the [free orientations](extremal_mesh.md#Free-orientations-and-the-accounting-identity) on the active sections. Thus a straddler with neither price at least \((\lambda+\sigma)\) times its span is free. The assigned span of every retained on-P record is greater than \(D^{1.01}\) at its own scale D. Take the same minimum subcover on V and off-P hub returns of total selected radius T as in those proofs. Drop the V components meeting the selected returns. Write F for the union of **kept** components, R for the sum of the spans of their selected free records, A for the sum of their selected nonfree spans, and O for their total consecutive overlap. Then
\[
                       R+A=|F|+O .
\]
Use Lebesgue length on the spine. Write U for the total length of final surviving sections lying wholly outside V and the chosen returns, **at distance greater than \(M^3\) from every end of a recursed span** defined below. Do not yet count a section meeting a boundary just in part.

The two estimates we need are
\[
\begin{split}
 n-|F|&\le (2+6\eta)T+U+e,                                      \tag{1}\\
 \text{price available on F}
 &\ge \sum_{\rm free}\text{chosen price}
             +(\lambda+\xi)A+\xi O,                              \tag{2}
\end{split}
\]
where \(\eta=1/(1000(1+\lambda)^2)\), \(\xi>0\) is uniform, and the nonnegative e's sum to \(o(d)\) on the tree. On the returns, with their total span at most \(\eta T\), the available price is at least \((2\lambda-3\lambda\eta)T\). Keep P elsewhere.

Here is the accounting, in particular what is uniform before descending.

* Equation (2) keeps the actual free prices. The ordinary partner replacements of [the interval chain](geodesic_weak.md#Augmenting-an-arbitrary-interval-chain) change only ordinary ears and at most their two adjacent reverse connectors. These charge at most \(2\eta\) times the ordinary span in the small-overlap case, out of the fixed bonus of at least \(1/6\) of that span in the threefold calculation. In the large-overlap case retain half the connector length for O, charging the rest at most twice per overlap. Rich ears have a fixed bonus \(\sigma\). This gives (2), reducing \(\xi\) if needed, since the remaining \(o(1)\) errors here are uniform on **nonfree** spans of growing size. There is no lower-envelope error on the free prices in (2). The hub estimate absorbs its own uniform error in \(\lambda\eta\).
* For (1) the active sections meeting a V component of length at least \(D^{1.01}\) protrude beyond V by a total \(O(nM^{-.01})\) at the two ends of components. The uncovered active sections with surviving hub partners cost at most \((2+4\eta+o(1))T\). The parts of dropped components inside returns and the surviving sections wholly inside returns outside V cost at most \(\eta T\) **together**, by disjointness and the total return span. Dropped components protrude by only \(O(M^{-.01}T)\), since each endpoint section is uncovered and \(D^{1.01}/R_i=O(M^{-.01})\) at its own radius. These are the [whole-section bounds](geodesic_threefold.md#The-necessary-straddling-record). Their vanishing factors come from the scale separation and can be absorbed into (1).
* All other losses here are bounded by \(O(n M^{-\tau})\) for some fixed \(\tau>0\), apart from the \(M^3\) margins. Indeed ordinary split losses down to M cost \(O(nM^{-.005})\) by summing the geometric bills, and the initial mark term at the last level is \(O(n^{1-\delta+\log_k3})\), also polynomially small relative to n. The disjoint short-section test pays \(O(mM^{-.01})\) since \(D^{1.01}/D^{1.02}\le M^{-.01}\). The exceptional partner and singleton bills sum \(O(\sum_{D\ge M}n D^{-.05}\log(2D))\). At scale \(D\in[M,kM)\) a remaining section has length \(O_k(M)\). There are \(O(n/M^{1.01})\) components of V and \(O(m/M^{1.02})\) hub returns by their price and disjoint installation. Thus final sections straddling these boundaries cost \(O_k(nM^{-.01})\). Integer endpoints and interval rounding incur at most the same type of cost. Each recursed span adds \(O_k(M^3)\) for the extra margins.

### Which children, and telescoping

Recurse on every free span \(r\ge J\) in the retained subcover, using the W pair between u and the assigned host. Call it a large span. Its child has
\[
           n'\ge r-O(M^{-.005}r),\qquad
           m'\le(\lambda+\sigma)r .
\]
Indeed geodesicity gives the first after removing the leads of cost \(O(D^{1.005})\). In a free record the *other* span is at least \(r/(2(\lambda+1))\). To see this take the larger span, and a cycle in W through u and the far host. Its arcs cost at least that span minus the leads. The circumference bound for the near price gives the assertion. Thus \(r\le n/(1+1/(2(\lambda+1)))\). Since \(m'\ge(\lambda-o(1))n'\), the choice of \(\sigma\) gives \(n'\le(1-c_\lambda)n\) for some fixed \(c_\lambda>0\). This proves the node bounds, availability and \(O(\log d)\) depth. At each node the sum of large spans is at most \(2n\). In particular the extra margins in (1) cost \(O(d\log d\, M^3/J)=o(d)\) globally, as do the other polynomial errors.

At each node write \(R_s\) for the sum of its selected free spans smaller than J. Those W pairs, over all nodes, are available simultaneously by the chain construction. Each has maximum at most \((\lambda+\sigma)J\), distance at least \((1-o(1))r\) and width at least \(r\) eventually, by the defining comparison. Thus \(\sum R_s=o(d)\) by the interval test.

For clarity, put \(g=n-|F|\) in each node. On replacing the large spans by children,
\[
     \sum_{\text{nodes}}(g+A+R_s)
       =d+\sum_{\text{nonroot}}(n'-r)+\sum_{\text{nodes}} O
       \ \ge\ d-o(d)+\sum_{\text{nodes}} O.                    \tag{3}
\]
The lower estimate uses \(M^{-.005}\log d=o(1)\). At each node all of g except the replaced hub intervals is traversable, and we can ignore the costs of the leads to children. So summing actual prices gives
\[
 b\ge\sum_{\text{nodes}}\left(g+(2\lambda-3\lambda\eta-\eta)T
                         +(\lambda+\xi)A+\xi O\right).         \tag{4}
\]
All four quantities g,T,A,O have sums \(O(d)\) by this estimate. The same holds for U because \(U\le g\). These identities charge the lower-envelope loss on terminal choices only. An uncontrolled \(o(n)\) at every internal node could not have been summed.

If \(\sum U=o(d)\), equations (1), (3), (4) are contradictory. In fact \((2\lambda-3\lambda\eta-\eta)-(\lambda-1)(2+6\eta)>1\), so (4) gives
\[
                       b\ge\lambda d+\sum(T+\xi A+\xi O)-o(d).
\]
Then \(\sum(T+A+O)=o(d)\), hence \(\sum g=o(d)\), violating (3). It remains to rule out linear U.

## Pool the remaining sections once

Take the U-sections at scale in \([M,kM)\) at **all** the nodes. Work now on a different assembly. Within each node retain only the large spans with their ears, using the child paths recursively, and traverse all the gaps on P. This is still simple. A subsequence of the selected intervals still has strictly increasing ends with no nonconsecutive meeting. Use reversed P at overlaps and forward P in gaps. No P section inside a gap has been used by any other part. The U-sections are in these gaps, and even an extension by \(o(M^3)\) along P at either end stays in the gap (clip to P). They are separate from the off-P supports being used. All the original choices of terminal paths in the U-sections can therefore be made simultaneously, so their maxima sum to at most b.

We give details of continuing the moving split in this pool. They avoid assuming any convergence rate in a local limit. Use the P and outside labels of the **owning node** for each section. Count labels once per owner at a level, allowing them to be shared between sections there. Within an owner everything is the original split, restricted to surviving branches. In different owners the portions that can be used are physically disjoint except for the specified joins of the assembly. In particular off-P labels used in these new tests do not lie inside a recursed body or lead. Earlier off-P labels are outside the active sections, and a later off-P label is removed within a surviving section, never taken from an earlier active one. A P label used along a short extension remains in the corresponding gap. In the two-lead case where a child can include its own parent's start x on the parent P, that site is an end of the parent's large span. The parent's retained pool and its extensions stay away from that end.

### Uniform bills

Continue to any sufficiently large fixed lower cutoff. Scales for different owners can differ by a factor k at each generation. Index them together by bins \([D,kD)\) with successive ratio k, each owner's level occurring once per bin. All estimates absorb fixed k factors. At the initial level:
\[
 \#\text{off-P labels}=O(d\log d\, M^{-.52}),\qquad
 \#\text{P labels}=O(d\log d\, M^{-.08}).
\]
The mark count is \(O(d\log d\, M^{-.03})\) plus the total inherited initial marks multiplied by their respective \(O((n/M)^{\log_k3})\). For nonroots use three initial marks per node and \(n\ge J/2\), and for the root use \(O(d^{1-\delta})\). Even after subsequent levels down to any fixed cutoff this inherited term is \(o(d)\). The count of initial sections is \(O(d/M)\) by (4) and the lower bound on section sizes.

At a lower level the number of sections is \(O(d/D)\) by the same length bound and nesting. As in [the split calculation](geodesic_three_cuts.md#Discarding-sections-with-high-passage-costs), the terminal maxima sum to at most b. For sections passing the terminal threshold the sum of the extended cycle bounds is \(O(bD^{.02})\). In fact all the test extensions use at most \(O_k(D^{1.02})\) positions beyond the sections, so stay inside the permitted gaps. Within each owner color enlarged spine intervals as in that proof. At most \(O_k(D^{.02})\) colors suffice and a single color allows simultaneous replacement, using the longer arc between extreme P hits in each test cycle. This works in all owners together by the preceding assembly. Distinct owners need no extra colors. Thus ordinary section losses per level are \(O(dD^{-.005})\).

Summing the off-P and P bills of [the moving split](geodesic_weak.md#Splitting-with-a-moving-threshold) gives label counts \(O(dD^{-.51})\) and \(O(dD^{-.07})\), respectively. Indeed the losses of .01 in the exponents absorb the initial logarithm. A label sees only \(O_k(D^{.02})\) sections passing the terminal threshold by isometry in its owner, so \(\sum a=O(dD^{-.49})\) and \(\sum p=O(dD^{-.05})\) in the split notation. The P bill follows from \(D^{.92}+(1+a)D^{.24}\) per section, and the projection bill including its logarithm is \(O(dD^{-.04})\). Thus marks satisfy the same recurrence with coefficient 3 and additive \(O(dD^{-.03})\). At any large fixed scale D the total is \(O(dD^{-.03})+o(d)\), since \(\log_k3<.01\). This calculation uses \(O(d)\), not \(O(d\log d)\), for the length sum of remaining sections.

### Localized mass is impossible

Form an auxiliary disjoint union with one copy per original U-section, retaining the section itself and a separate copy of its adjacent exterior labels with their incident edges into the section. There are \(o(d)\) added sites in total, by the initial label bounds and the \(O_k(M^{.02})\) incidence multiplicity. Apart from them and \(o(d)\) marks the vertices retain all incidences of their host. Each component is a subgraph of the corresponding original node. Its designated path is the original section interval, still geodesic. Each weighted comparison path in what follows is chosen **inside the section**, before adjoining the labels.

Use [separation of escaping scales](geodesic_weak.md#Separating-the-scales-that-escape) in the pooled split. For precision one can use the bins \([k^j M_0,k^{j+1}M_0)\) from a fixed large \(M_0\) upward, with the initial levels in at most two adjacent bins. Sum active fractions with denominator d. The sums are bounded by (4), so diagonal convergence through a slowly increasing bin index splits off escaping active sections with scales tending uniformly to infinity. The remaining spine sites, apart from ordinary losses \(o(d)\), are in \(o(d)\) intervals with the relative localization property in the auxiliary disjoint union. Indeed continuing down to a fixed large bin loses only the tail of the limiting fractions and \(O(dD^{-.005})+o(d)\) ordinary sites. The labels and marks pay the outside boundary and [bounded radius](radius_N.md) pays the order bound, just as in [the original totals](geodesic_three_cuts.md#Totals-and-localization). Added labels may always be left on the boundary.

If these localized intervals total at least \(\epsilon d\), [no localization](no_geodesic_localization.md) applies with the following direct changes to its proof. Include all copied labels, initial marks and section endpoints in the exceptional set Y there. The disjoint union is dyadic-free. Each component has its own 3-connected host for the full-star test, with growing order, and the fixed one-defect comparisons hold in the unbounded sequence. The tightness and flag inputs are stated for a system of paths. A bounded ball in the visible component sees only its own geodesic, within a bounded index difference. Thus the root sees a unique line. Choose a weighted optimum Q per original U-section inside that section, rewarding its designated path edges. Their total unweighted length is at most b. The total lost designated edges is at most \(b/R_0\) with reward \(R_0\), so a sufficiently large fixed reward gives positive probability of a shared edge. The intensity bound is \(b/(\epsilon d)\). Any finite improvement in the limiting graph transfers inside a single section, since the added label sites were deleted into Y. The comparison-line argument, including finite off-line components and [stationary prices](stationary_price_rates.md), is then unchanged. This rules out the localized mass.

### Escaping mass supplies a linear integer interval

If \(\sum U\) is of linear order, the pool consequently has escaping active sections of total length \(\Omega(d)\). For an arm from a start to a label let p be its longest price. Uniformly at the escaping scales D below the initial level,
\[
           c_1D^{1.02}\le p\le C_kD^{2.04}=O_k(M^{2.04}).
\]
These are the circumference and parent path bounds. The W spectrum in the arm has width at least \(p/3\) eventually. Indeed the leads cost \(O(D^{1.005})\), and either the W distance is below \(p/3\) or its maximum is at least \((\lambda-o(1))\) times the distance.

In every section with an on-P label take one such arm as a candidate on its true span. In the remaining sections assign each start one off-P label. Within each owner and level discard singleton labels. Over the pool at a scale bin the discarded starts number \(O(dD^{-.07})\). A section with no start left costs at most \(O(D^{.03})\) per discarded start, so total lost length is \(o(d)\). For each other section choose one start and pair it with a distinct start at the same label, giving a candidate return. Its two arms have different private supports and meet at that label alone.

Use as price P' the sum of the longest arm prices in a candidate. Its span is at most P' by isometry. Select by decreasing P', forbidding closed span overlap and repeated off-P labels in the same owner. Every blocked section is within \(O(P')\) of its selector on its owner's line. For an overlap this uses the two span bounds, and for a repeated label use distance from the owner's initial terminal to that label, within the arm price of either start. Section lengths are themselves \(O(P')\). Summing lengths of disjoint sections therefore gives \(\sum P'=\Omega(d)\) over the selectors.

All these operations work simultaneously on the large-span-only assembly. Their P sites stay in the gaps by the margins. Within an owner the private supports avoid every hub except at its prescribed end, and no start can be used twice by disjointness of spans. Across owners the previous separation applies. Each selected W pair can make **every** choice independently. The sum of the widths is \(\Omega(d)\) while the maxima are \(O_k(M^{2.04})=o(J)\), contradicting the interval test. This proves \(\sum U=o(d)\), completing the proof of the displayed implication.

## Closing the asymptotic comparison

If \(\lambda\) were finite, use the extremizing v,w pair with its additional dyadic-free two-edge return from [threefold](geodesic_threefold.md). Use the simultaneous passages of [the extremal mesh](extremal_mesh.md) for this pair. Their maximum span is \(o(d)\), their total span \(d-o(d)\), and each inner pair realizes \(\lambda+o(1)\) uniformly at distances tending uniformly to infinity. By the implication just proved, each gives a consecutive interval of length at least a fixed positive fraction of its span, uniformly by subselection. Reserve passages of total span \(\epsilon d+o(d)\) for a small fixed \(\epsilon>0\), using these intervals. Their sum has consecutive length \(\Omega_\epsilon(d)\). Every other passage has width \(o(d)\), so its two extremes extend this interval by its entire width. Including all fixed lengths and the two-edge return gives consecutive cycle lengths from at most \(d+(\lambda-1)\epsilon d+o(d)\) to at least \(\lambda d-(\lambda-1)\epsilon d-o(d)\). The upper end exceeds twice the lower for small enough \(\epsilon\). This forces a dyadic in the **augmented folded graph**, contradicting its defining test. The simultaneous path and the fresh return make one simple cycle. No lifting of an arbitrary folded cycle to the host is needed.

This is a written argument under the cited inputs, not a kernel replay. It eliminates a bounded detour ratio in the growing-distance regime. Arbitrary ratios, bounded distances, and an effective finite-order comparison remain distinct questions.
