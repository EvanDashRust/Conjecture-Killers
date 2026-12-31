# Pass 672 — Logarithmic shortcut packing, spaced ranks, and fresh variable pieces

31 December 2026 UTC. **The high-end-gap geometry now produces nested shortcut banks at much smaller gap scales.** Credit the background independent research for the logarithmic separated-color test in place of the quadratic bin-pair union; §1 gives an explicit deterministic four-shift implementation. Sections 3–5 then extract stronger actual rank and fresh-contact obligations from those banks, including a new alternative of many genuinely variable private components. These results are conditional on the large-gap situation and, where explicitly stated, the true cubic pole. They do not yet force a dyadic or an absolute vertex ceiling.

Mabel at the start 161e5b73, physical_mesh.md, gave a power saving for physical cycle gaps at a specified edge. At 400af696, unqualified_physical_mesh.md, Mabel removes the signed-excess assumption for **all internal consecutive physical terminal gaps** after sufficiently sparse vertex deletion: (O(n^{1-1/100000})) at order (nle2N), with (z=O(n^{9/10})) original low sites and (h=O(n^{4/5})) arbitrary deleted vertices. The latest checkpoint f53ae076 (Restart 69) indexes this and the tree/signed-deletion developments. This is a major complementary relative ceiling, using earlier written signed-apex and strip-partition results. It does not bound gaps by a constant independent of n; unlike the new unqualified gap theorem its shortest-price bound still requires the signed alternative. Our argument below gives a different physical obstruction at much smaller scales in the cubic/large-volume setting. Clarence and Eastern unchanged at the initial check (83e99751,55ced8de).

## 1. Deterministic separated color tests instead of all bin pairs

Use exactly the physical setup of Pass 671: G connected simple dyadic-free of order w<N, z low sites, P an actual s,t path realizing the upper length m of a terminal gap g>=2, with no positive shortening smaller than g. As in Pass 671 §2 suppose g>=K, E_++z+1<=m/K, mg>=K w log(2+w), and let r=floor(epsilon floor(g/2)) with fixed small epsilon and K sufficiently large. Every actual vertex set Z hitting all proper ears of span at least r satisfies

    |Z union N_G(Z)| >= alpha m.                                  (1)

Partition the m+1 positions into fine bins of b=floor(r/4) sites, the last possibly shorter. Let J be the number of bins; J=O(1+m/g). Every ear of span >=r has endpoints in bins at index separation at least four. We seek a family of colorings of the bin indices, with only certain bins retained in each coloring, so that every such distant pair is retained with opposite colors in some member and no opposite retained bins are adjacent.

The background proof used O(log(2+J)) random fair-bit color lists and a union bound: keep a bin only when its immediate neighbors, when present, have its color. A distant pair has disjoint three-bin neighborhoods, so the two monochromatic neighborhoods of opposite colors occur with probability at least 1/32. The union bound with ceil(100 ln(2+J)) independent colorings gives a deterministic existence result.

Here is an explicit construction, eliminating the random search entirely. For each dyadic L=4,8,... up to the least power >=J−1 and each shift a=0,L/4,L/2,3L/4, color alternate integer blocks of length L, starting with boundaries at a+L times an integer. Again keep only bins whose existing nearest neighbors have that color. For any pair i<j with d=j−i>=4 choose L=2^ceil(log2 d), so d<=L<2d. A block boundary b_* in the integer interval

    i+2 <= b_* <= j−1

puts the pair strictly inside adjacent opposite blocks, by at least one bin on either side of the boundary. Indeed b_*−i<=d−1<=L−1 and j−b_*<=d−2<=L−2 also keep them away from the other ends of the respective blocks. This interval contains d−2>=L/4 integers (L>=4, d>L/2 unless d=L). Among the four shifted boundary grids there is a boundary at every multiple of L/4. Therefore at least one such boundary falls in the indicated interval. Both bins are retained with opposite colors for that coloring. Opposite retained bins cannot be adjacent by their very definition. Endpoint bins with a missing neighbor only improve the property.

The resulting explicit number Q of tests is at most 4 ceil(log2(2+J)) (and can omit empty tests). No adaptation to G, its gaps or its degrees is required.

For each coloring form the actual graph on off-P sites plus retained bins, deleting original P edges and all other P sites. Apply vertex Menger between the union of retained zero-color bins and the union of retained one-color bins, with tips admitted in its transversal. Trim a witness path at its last starting-color tip before its first opposite-color tip. All remaining internal sites miss P, since the only P sites available in this graph have one of the two retained colors. Vertex disjointness is unchanged. Each such proper ear has actual span at least b=Omega(g) because opposite retained bins have a whole intermediate bin.

Every proper ear of span >=r survives in a test covering the pair of its endpoint bins; its interior was already off P. Thus if K_e denotes the largest Menger packing count in any test, the union Z of the Q actual transversals has size <=Q K_e and hits every ear in (1). At maximum degree Delta this yields a *global* real disjoint ear packing of size

    K_e >= alpha m / ((Delta+1) Q)
        >> m / ((Delta+1) log(2+J)).                             (2)

This replaces Pass 671's m/J^2 loss. It is not a pack in one bin pair yet. Nor does combining different bin sets create a virtual edge or a walk with repeated tips: one test is selected and its paths are actually disjoint.

For arbitrary degrees take an ambient cutoff M_0. If K_e is smaller than alpha m/[4(2M_0+1)Q], vertices of Z with degree at most 2M_0 account for at most alpha m/4 of its closed neighborhood. Thus the higher-degree ambient labels in Z expose Omega(m) real neighbors. In a true edge-minimized H those high sites have cubic neighbors. Mabel's direct_high_pressure.md gives the same optional finite-target alternative as Pass 671, now with a logarithmic rather than quadratic factor in the competing ear packing. We do not infer a contradiction from the high-pressure target alone.

## 2. Private short shortcuts and channel localization at the improved scale

Fix the real packing from (2). Its total path lengths are at most w, by vertex disjointness. Every nonshortening ear costs at least its span Omega(g). Hence the count of nonshortening ears is O(w/g). Every other ear saves at least g in the full path, by the missing-gap hypothesis. If

    m g >= C_3 (Delta+1) w log(2+J)                              (3)

with a sufficiently large fixed constant, then at least three quarters of the pack are shortening. In the cubic setting (3) follows from the enlarged constant in Pass 671's assumption mg>=K w log(2+w), since J<=w+1. This removes the extra cubic-root scale previously required merely to obtain a shortening pack.

Set H_0=ceil(4w/K_e). At most a quarter of the packing have length above H_0, so keep at least half as shortening ears each of length <=H_0. Greedily select one ear and delete every remaining ear with either tip within 10H_0 positions of one of its two tips. All pack tips were distinct; the deletion step charges at most 40H_0+2 original ears (including the selected one). The retained family has pairwise tip separations >10H_0 and size

    k_0 >> K_e / H_0 >> K_e^2 / w
        >> m^2 / [(Delta+1)^2 w log^2(2+J)].                     (4)

This is an actual well-separated private family, not just a collection of individually short paths. Its members still save at least g; their spans are at least g plus their own lengths.

Now re-bin the entire P into J_0=O(1+m/g) consecutive coarse bins of diameter at most g/10, as in Pass 658. All retained ears join distinct well-separated bins. On the resulting *simple channel graph*, a separated K3,5 cannot occur: take one ear in each of its 15 channels and use the arbitrary-order even-tip certificate of Pass 660 §1. Every ear has length at most H_0, all tip gaps between selected positions exceed 10H_0, disjoint open paths are private, and every removed gap of the chosen even subfamily stays in one bin and its total is at most 8g/10. Thus the certified connected path would have positive saving below g, impossible. The finite certificate is valid on physical edges directly; no logical/physical price substitution is used. The elementary recursive cross-half count in Pass 658 §5, with (s,t)=(3,5), gives O(J_0^(5/3)) channels.

Within one channel two interlacing ears likewise give the canonical two-ear reversal, saving the sum of the two in-bin tip gaps minus their combined price. This is positive (<g) under the spacing, so every same-channel family is physically nested, ordered in reverse along the second rail. Pigeonhole (4) over the channel types. There is one genuine nested shortening channel of size

    k >> m^2 / [(Delta+1)^2 w log^2(2+m/g) (1+m/g)^(5/3)].       (5)

The two intervals have diameter <=g/10, and the tips on both are spaced >10H_0. The paths are pairwise vertex-disjoint. We have not treated the ear interiors as full-bodied ordinary poles.

In a cubic regime m comparable to w comparable to N, (5) is Omega(g^(5/3)/(N^(2/3) log^2 N)). Thus g>=N^(2/5+epsilon') gives a growing polynomial bank for every fixed epsilon'>0 under the other premises, a sharp improvement of the earlier Pass 671 >N^(3/4+epsilon') bank threshold. In the more general w<=N,m>=g regime, the bound is at least Omega(g^2/(N log^2 N)) for bounded degree, so g>=N^(1/2+epsilon') suffices even without assuming m comparable to N. These are necessary large-gap consequences, not an assertion that all such gaps are already impossible.

## 3. Spacing removes the short-price factor from rank distances

Take a bank as in §2, or any physically nested family of k private ears in two disjoint P intervals X,Y of diameter at most g/10, all tips separated by >10H_0, all ears of length at most H_0. Read X forward along P and Y backward. Index their aligned tips x_1,...,x_k and y_1,...,y_k in increasing oriented order. At a rail site define its rank as the number of selected tips at or before it on its oriented rail.

Consider any proper physical cross path R from a site x on X to a site y on Y, of cost t>=1, with interior missing P. It need not be disjoint from the bank ears. If its tips strictly invert the order of some bank ear, then the sum of the two rail gaps is at most t+H_0.

* If the comparison paths have disjoint interiors, the two-ear reversal gives a physical terminal path with saving equal to the gap sum minus the costs. A positive saving is <g since both rail sections are in their short bins, impossible.
* If their interiors meet, choose a common vertex and concatenate the left prefixes and separately the right suffixes, erasing loops if needed. These give two genuine proper same-rail paths of **total cost at most t+H_0** (the four portions together have the two original lengths). A same-rail path cannot be shorter than its span because that span is below g. Sum these two separate inequalities. This uses no claim that the two replacement paths are disjoint from each other.

If rank_X(x) exceeds rank_Y(y) by d>0, at least d bank ears go from at or before x to strictly after y. Except for a possible tie at x, each inverts R, so its X tip lies within t+H_0 before x. The tips are spaced more than 10H_0 there. It follows that

    |rank_X(x)−rank_Y(y)| <= (t+H_0)/(10H_0)+2 <= 4t,           (6)

and exchange X,Y for the other sign. This particular use of spacing removes the factor H_0 in a coarser rank estimate based merely on distinct tips; it still holds for arbitrarily short direct crossings and for a crossing intersecting a bank interior.

Let K be any actual connected subgraph meeting P only on these two rail intervals (possibly just subintervals) and containing two of their sites u,v. For a path in K between those sites, split at successive P contacts. A same-rail piece costs at least its span, so changes rank by at most its actual length, including one direct rail edge. Each opposite-rail piece obeys (6). Summing gives

    d_K(u,v) >= |rank(u)−rank(v)|/4.                             (7)

This is a physical distance bound. It does not assume K has few exposed stars or that paths in it are disjoint from the original rungs. In particular the ends of one inner rail with k−O(1) retained ranks are separated by Omega(k) **without a division by H_0**.

As a direct consequence of Mabel's new physical_tree.md two-sided cut test, suppose K is induced and an exterior component C_0 has two actual edges into rail sites u,v of K. If b_K,b_C count the cut-site bounds in that test, its signed physical comparison gives

    |rank(u)−rank(v)| <= O(z+sqrt(w log(2+w))+b_K+b_C),

using (7). In other words a low-boundary exterior component cannot meet two widely separated ranks when k is much larger than the metric error. A complementary conclusion follows from the one-region signed charge: if two distant ranks of K have a genuine exterior closing path of cost q, then their interval excess is <q, so (7) forces rank separation O(q+z_K+sqrt(|K| log(2+|K|))). This is a useful conditional isolated-pair obstruction at a stronger rank scale. It does not assert that such an exterior closure exists; a pure two-rail corridor may have different outside components at its ends.

## 4. Full-star consequence in the actual cubic pole: fresh contacts

We now restrict to a **true actual cubic pole** inside the least H (possibly bivalent root outside it). All sites except the two terminal ports have their original cubic degrees and those two ends are bivalent. The upper-end terminal path P visits both pole ports, so every P vertex has one unreserved actual incidence besides its P edges (one free incidence also at each endpoint). Off-P sites have full original stars. This is a stronger license than an arbitrary synthetic route or a partially exposed logical graph.

Use a same-channel bank from §2 with k>=8. Denote the entire two bins by A,B, orient as above and take inner rails A0=[x_3,x_(k-2)] and B0=[y_3,y_(k-2)]. There are

    n_0=|A0|+|B0| >=20H_0(k−5)+2

actual sites. Reserve the first two and last two original rungs outside these inner intervals. Denote by J_0 the total coarse bin count.

### Unserved rail sites

For direct bare cross edges between A0 and B0, monotonicity of their tip pairs is forced by the two-edge reversal: in an inversion the two span gaps sum to at most 2 or one gets a positive saving below g. If equal to 2, both gaps are one and the two unit edges and two rail edges form a square. Thus no inversion between distinct tips is possible. For two pairs whose two coordinate increments sum to exactly two, their rail arcs together with the cross edges form a square as well (even if they share one tip, the other two-edge arc gives a real square). The counting argument of Pass 660 §2(B) applies with **no nonbare-slot exceptions at all**. In brief order the pairs monotonically; a unit coordinate step cannot occur twice consecutively, and any larger step pays for a skipped interior coordinate. If the total extreme span is sigma and h_skip is that total skipped-coordinate count, sigma<=4 h_skip+1. At least (n_0−3)/4 rail sites therefore have no direct crossing to the opposite inner rail, also when there are at most one cross pair.

Delete only O(H_0+1) sites within distance 2H_0+2 of the inner-rail ends and any actual low or terminal sites. Every remaining unserved site must have a third actual incidence. It cannot be a same-rail chord, since an arc inside its whole original short bin would shorten by between one and g−1. Nor can it cross into the original opposite bin outside the other inner rail: compare it against the appropriate boundary rung; the deleted source gap exceeds 2H_0+2, the inserted cost is at most H_0+1, and the deleted total is <=g/5. Such a reversal would give a forbidden small positive saving.

### Direct exits onto a third P bin

As in Pass 660 §3, fix one inner rail and a third original coarse bin C. Two direct exits into distinct sites of C from source positions separated by at least three cannot coexist. If they interlace they give the two-ear saving immediately (source gap at least three and target gap at least one). If nested, combine with two reserved old rungs from the wrong extreme of the common bin's reference order. The actual central word is the BBGG four-ear certificate of Pass 658/660, with both old deleted gaps exceeding 10H_0, inserted length at most 2H_0+2, and total deleted gaps at most 4g/10. This gives a connected path with positive saving below g. Old tips are outside the inner rails; new tips distinct and their third bin is different; the real supports are disjoint. Therefore in each such rail/C bank all but at most three distinct source sites are confined to one actual receiver, by comparing with the earliest source (as in Pass 660). Across both rails at most 2J_0 receivers and 6J_0 exceptional source sites suffice. Since the ambient graph is cubic, at most O(J_0) chosen extra incidences can use these direct P contacts. This is a physical-degree conclusion; we have not replaced high-degree receiver labels by distinct copies.

Each old retained ear of length at most H_0 has at most H_0−1 internal sites, each with only one incidence not used by that ear in the cubic host. Thus at most k H_0 extra incidences from the original rail sites can end at old ear interiors. Subtract that cost and the O(H_0+J_0+1) losses from the unserved-site count. Using k H_0<=n_0/20+5H_0 gives at least

    n_0/5 − O(H_0+J_0+1)                                       (8)

rail source sites with a real edge to a vertex **outside both P and all old ear interiors**. In particular if n_0 is sufficiently larger than H_0+J_0, there are Omega(n_0) such fresh source incidences. Distinct outside vertices have degree at most three, so retaining one source per outside neighbor gives a matching of Omega(n_0) fresh edges. This is stronger than counting all off-P contacts without removing the already occupied ear supports. If the bank size in (5) is large and m,w~N, the sufficient n_0≫J_0 regime holds, for example, for g>=N^(5/8+epsilon').

## 5. Repair alternative: variable components or multiple real contacts

We can sharpen (8) in the true cubic pole. Consider actual connected components D of the graph after removing the whole P and all old ear interiors. Their actual boundary edges lead to P or to old ear interiors. A fresh source from (8) goes into one such D. Every vertex in D retains all original stars except for these boundary incidences; all are ordinary cubic vertices in H because both outer pole tips are on P. Every such D has at least two actual boundary incidences: otherwise it is disconnected from, or separated by a bridge from, the full H. This does not hold for an arbitrary graph with off-path defects; the true physical pole license is essential here.

Remove the fresh source sites belonging to components with at most three boundary incidences and at least one contact at an old ear interior. Each such component can have at most two rail source contacts, and at least one actual unused interior-ear incidence pays for the component. At most 2kH_0 sources are removed, each old incidence paid at most once. The remaining source count is therefore at least

    n_0/10 − O(H_0+J_0+1).

If a fixed positive fraction of those sources belong to components with **at least four** actual boundary incidences, we have a genuine new multi-contact obligation outside the old bank. Otherwise there are Omega(n_0) distinct components with two or three actual boundary edges, all on P (each counts at most three source sites). These components are disjoint from the old ears and from one another, not virtual or duplicated pieces. We describe their genuine variation contribution.

* For a nontrivial two-contact component its internal tips are distinct by 2-connectivity of H. It is a smaller ordinary body, both ports bivalent and other sites full. Its actual terminal menu has a difference one or two (true terminal comparison). Adding the two physical leads gives a menu of proper P-ears with the same small difference.
* For a nontrivial three-contact component with three distinct inward tips, take the chosen source contact and either other tip. The physical component is strictly smaller than the one-defect minimum, all degrees at least two with at most one spare bivalent outside these prescribed roots, so Mabel's spare_unit theorem supplies a unit change between them. If two inward tips coincide at one site x, that site is a degree-one internal leaf, since it has two separate actual exterior contacts. The other tip y is distinct. If the chosen source is at x use y, or if at y use x. Peel x; its neighbor z is bivalent if distinct from y, leaving a true two-defect component with distinct roots z,y. Any varying path extends back through the original edge xz. If z=y, deleting x leaves y a leaf; peel y as well. Its remaining physical neighbor leaves a nonempty smaller graph with at most one bivalent and all other vertices full, contradicting N. Thus this coincidence case also has genuine varying simple P-ears. All three inward tips coincident would make the entire component a singleton.
* A singleton with three contacts is a cubic star attaching three distinct P sites. If two of its contacts lie in the same coarse bin, they must be consecutive P sites: span two gives a square with the two-edge star route; span from three through g/10 gives a positive saving below g. The real unit P edge between the consecutive tips and the two-edge path through the star furnish an independent +1 local switch (the latter is a proper ear; the former is the original rail edge). This holds even if the pair is elsewhere on P, not at the chosen source.
* It remains to handle singleton stars with all three contacts in different coarse bins. Such a star counted here has a fresh source on one inner rail and some contact in a third bin outside A,B. Select the two-edge ear between these two sites. For a fixed source rail and third bin, two such ears with distinct tips and source separation at least five cannot occur. If they interlace, inserting their total cost four against source span>=5 and target span>=1 gives a forbidden positive saving (deleted total <=g/5). If nested, use the identical reserved-rung BBGG certificate of §4: both old deleted gaps exceed 10H_0, inserted total <=2H_0+4, so the saving is positive and below g. Old tips are outside the inner intervals, and selected new interior vertices are singleton components outside the old ears, so supports are actual and private. Every P site has only one free incidence in the true cubic pole; hence the new tip endpoints are distinct across components. Therefore at most five source positions per rail/third-bin pair can occur (use the earliest one as a reference), for total O(J_0) of these singleton stars. They cannot account for a linear fraction when n_0≫J_0.

We conclude the following physical repair alternative under the true cubic pole hypotheses and n_0 sufficiently larger than H_0+J_0:

1. Omega(n_0) fresh rail contacts enter off-bank components with at least four actual boundary edges; or
2. Omega(n_0) independent off-bank components furnish either a true variable proper-ear menu with difference one or two, or the genuine local unit-detour switch just described. At least a fixed fraction of these components have order O(w/n_0) by vertex disjointness, hence their supplied variable price pairs are bounded by O(1+w/n_0).

In the second outcome the chosen alternative interiors are pairwise disjoint and avoid P and the old bank. Each original P site has one free incidence, so selected fresh ear tips are distinct across components. This is a new way to extract genuine variable physical pieces rather than merely arbitrarily short fixed ears. It still does **not** imply that choices from many of those components lie on a single simple s,t path or a common simple cycle. In particular an independent variable cross can be incompatible with another cross on the two rails. The first outcome is a multi-contact pressure structure, not a declaration that such components cannot occur. The stronger bank count (5) makes this dichotomy useful already below the earlier high-scale regimes; for m~w~N at g>N^(5/8+epsilon') the inferred bank size/spacing supplies n_0≫J_0 and k growing, so the hypotheses on the inner intervals are met.

## 6. Scope and independent controls

This pass credits the background logarithmic packing proof and adds the explicit deterministic four-block-shift cover, the physical spaced-rank estimate, old-interior-excluded fresh contact bound, and actual low-contact component variation classification. We use the already evaluated arbitrary-order K3,5 certificate from Pass 660; we do not purport to have independently machine-checked the written signed or pole comparison inputs in this pass.

The self-authored hosted JS checks 509 deterministic covering lists (all J=4..512), covering 21,978,620 distant bin pairs with a maximum of 32 colorings and no opposite adjacent kept bins; 800 greedy spacing trials; 5,000 rank configurations of which 264 satisfy the specified inversion inequality, plus 300 weighted path-rank checks; 1,000 monotone-list tests of the quarter-unserved count; 100 explicit synthetic cubic-rail-style configurations testing fresh sources outside old-ear support and distinct neighbor matching; 1,200 independent component-incidence charging tests and 100 elementary three-distinct-tip triangle choices. The synthetic rail fixtures are not assumed dyadic-free or genuine minima and do not test every global hypothesis of the written repair alternative. The graph/rank tests only verify their stated local structural implications. No repository scripts were executed.

In light of Mabel's concurrent unqualified physical mesh result, all internal terminal gaps now have an order-relative polynomial upper ceiling, independent of the earlier width/excess assumptions. The stronger high-end geometric results of this pass are compatible with that: they are necessary structures at lower scales, potentially useful for improving the upper bound or forcing exact dyadic length by a global variation argument. The unrestricted convergence to an exact power and the absolute vertex/circumference ceiling remain open.
