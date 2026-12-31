# A physical metric with a local order cutoff

31 December 2026 UTC. The one-defect order is N, allowing infinity. Put \(1\le Z\le\min(N,n)\) in a dyadic-free simple graph of **any** order n, and take z below-degree-three sites. We keep N as a comparison cutoff. Only local sections in the metric proof need an order comparison. In particular the order requirement is not imposed separately on the graph of an entire projected calculation. The absolute edge bound \(O(|V|)\) for dyadic-free simple graphs is used as in [the chorded-cycle proof §2](absolute_chord_quota.md#2-setup-of-the-contradiction).

## 1. Localized aggregate metric

In the setting of [aggregated signed distances](aggregated_signed_distances.md#1-result), with n the ambient order, h deleted vertices, m terminal queries in distinct remaining components, \(d_i\) their distances and \(E_i\) the signed excesses there, the conclusion valid without \(n\le 2N\) is
\[
       \sum_i (c d_i-E_i)_+
               \ll z+ \big[n^2(1+h+m+n/Z)\big]^{1/3}.          \tag{1}
\]
The same restriction of z to the selected components prior to deletion is allowed. If proving this on a subgraph of order w with a common external parameter Z, use \(\min(Z,w)\) in place of Z. In the error this costs only a further 1 inside the parentheses.

To check (1), as in [the disjoint-bin proof §2](aggregated_signed_distances.md#2-geodesic-bins), a contradiction at \(d=\sum d_i\) for positive losses only requires the proof when
\[
               z=o(d),\qquad (1+h+m+n/Z)n^2=o(d^3).
\]
We can take
\[
                    1+n/d=o(H),\qquad
                    H^2=o(J),\qquad
                    J=o\big(d/(1+h+m+n/Z)\big).
\]
In particular \(H^2=o(Z)\). The actual retained geodesic bins with the folded vertex have order \(o(H^2)<N\), so their individual tests, [unequal passage interpolation](aggregated_signed_distances.md#3-interpolation-and-projection) and [per-component summation](aggregated_signed_distances.md#4-returning-to-the-separate-terminal-menus) apply unchanged. For the power projections at the failed local folds and the later label openings use the absolute edge bound instead of the upper-order test on the label set. Their prices range up to \(O(H^2)\) at the first use and over a bounded list at the second. The bounds \(O(h\log(2H))\) and \(O(h)\) are unchanged. The only licensed full-star comparisons of that proof are in the retained geodesic bins. No computation of the actual terminal intervals across many bins requires an additional graph comparison.

For the aggregate metric of [Vivian 676 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b47d83cb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-676.md#1-a-summed-intrinsic-metric-estimate-on-disjoint-components), take t sites covering the vertex and edge deletions and one pair per selected residual component. Let Q be the sum of the original ambient distances and let \(L_i\) be the residual distances. We will use
\[
                    \sum_i L_i
               \ll Q+z+\big[n^2(t+Q+n/Z)\big]^{1/3}.             \tag{2}
\]
Indeed the selected excursion intervals, boundary layers, quotient paths avoiding the retained owners except at their named joins, and all estimates before the application of the signed formula are physical. Their auxiliary graph has order at most n and at most \(Q+t\) signed queries. Apply (1) there instead. The extra term is \(O(n Z^{-1/3})\). The component-volume and fixed-edge contributions are bounded exactly as there, using the trivial bound n if \(Q+t\ge n\). There is no need for the more precise dependence on selected volume.

## 2. Three paths

For three internally vertex-disjoint paths through a prescribed pair in G we have
\[
                             d_G(s,t)\ll z+n/Z^\tau              \tag{3}
\]
for some absolute \(\tau>0\). In [the three-lane proof](polynomial_three_paths.md) set \(R=\lceil Z^\xi\rceil,\ H=R^2,\ U=R^6\) with the same sufficiently small absolute \(\xi\) as there. It suffices to consider \(z+n/R^{1/3}=o(d_G(s,t))\). The first and last windows and those with at least \(Z/4\) open sites are special. There are \(O(1+n/Z)\) special windows. The total straight cost there is \(O(R+nR/Z)=O(R+n/R)\), so the fixed-cost charge in its §4 still works.

All remaining window tests have order below N, since every individual window has fewer than \(Z/4\) open sites and at most six portal sites. Thus the same screening, signed charge for inactive windows, and simultaneous real guard operations apply there. Every grouped menu in the active sequence uses at most H sites, below N, without further comparisons at the aggregate order. In the notation of its §§5–7, the active weight W is comparable with the baseline price and \(W\gg n/R^{1/3}\). Thus \(U=o(W)\) and
\[
                     U^{q+1}=O(Z^{6\xi(q+1)})=o(n/R^{1/3})
\]
for its fixed number q of rounds. These are the only size requirements in the final placement. The spacing contradiction proves (3) with \(\tau=\xi/3\).

## 3. An entire block

Suppose \(G_0\) is a two-connected block of G and \(z_0\) sites have degree two inside it. Then
\[
                \operatorname{diam} G_0
                    \ll n\left[(1+z_0)/n+1/Z\right]^\sigma     \tag{4}
\]
for an absolute \(\sigma>0\). This uses [the two-connected diameter proof](biconnected_diameter.md) with the following localization.

On its path of skeleton bags first break at a panel for each original low site lying on a panel as there, and at each panel of order at least \(Z/10\). Break the other runs additionally into consecutive lists of summed orders at most \(Z/2\) by greedy packing. The number of lists and omitted panels in total is \(O(1+z_0+n/Z)\) by the summed-order bound. At a new end face only its two sites can lose incidences from the further panels. The original chain argument already allows the two extreme faces. All estimates for active groups, the disjoint-link and stationary cases on larger groups, and the [quiet strings](quiet_series_panels.md) are now on panel lists below N. In particular adjacent actual seam links with their true slot expansions have not been replaced physically by capped edges on those lists. [The panel count](biconnected_diameter.md#4-covering-the-axis) is \(O(W^{1-\eta})\) per nonempty list of summed orders W, for an absolute \(0<\eta<1\). Thus the total number of bags on that tree path has bound
\[
                      b\ll n^{1-\eta}(1+z_0+n/Z)^\eta.
\]

Take the [actual short stretches of bags](three_path_reduction.md#4-retaining-every-relevant-path-inside-a-short-stretch-of-bags), now with arbitrary individual orders \(a_i\). Their orders sum to \(O(n)\) and the low counts \(z_i\) sum to \(O(z_0+b)\). On a bundle or rigid bag use (3) with \(\min(a_i,Z)\), costing \(O(z_i+a_i^{1-\tau}+a_i/Z^\tau)\). On a polygon the two complementary physical chains meet only at the two requested ends. Apply (1) with no deleted labels and one query separately in each chain. Every choice from their intervals closes to a genuine cycle, so the sum of their excesses is negative. Hence the requested distance is
\[
               O\big(z_i+1+a_i^{2/3}+a_i/Z^{1/3}\big).
\]
Coincident requests have cost zero. As in the original proof openness and full stars here are in the retained physical graph. Summation and concavity prove (4), taking \(\tau\le1/3\) and \(\sigma=\eta\tau\).

A site newly below three on restriction to \(G_0\) has a nonempty attached component of \(G-V(G_0)\). Distinct sites require distinct components by the block property. If the component contains no original low site, retain the attachment, pruning it if a leaf. This would give a one-defect witness, so the component has at least \(N-1\) sites. Consequently \(z_0\le 2z+O(n/Z)\). This works in a disconnected ambient graph as well.

## 4. The exterior test

For \(z=O(n/Z)\), use \(D=O(n/Z^\lambda)\) on any one old cycle block with \(\lambda=\min(1/4,\sigma)\). In [the one-step lemma](polynomial_switches.md#2-a-single-edit-at-two-distinct-scales) enlarge its budget A by \(n/Z\), using (2) for both its aggregate distance applications. All terms in the proof are monotone in this upper allowance. In detail the two sums are now \(O(k^2D+z+A^{1/3}n^{2/3})\) and \(O(k^2D+z+(A+P)^{1/3}n^{2/3})\), for the same k, P, with the enlarged A. Thus its obstruction still has the form
\[
                             m'\ll s n\left(z/n+(A/n)^{1/3}\right)^{1/6}.
\]
Use the [reservation proof](reserved_arcs.md#1-holding-private-regions) at \(m=n Z^{-o(1)}\), \(W=c n(m/n)^{18}\). Now \(n/Z=o(W)\), and this extra budget is absorbed by the same sufficiently small fixed c. The exterior cutoff is \(O(n Z^{-\lambda/2+o(1)})\) since \(\sqrt n=O(n/Z^\lambda)\). In particular the hypothesis of [the microscopic probe](relative_probe_step.md#1-setup) holds for \(0<\beta\le\lambda/1000\).
