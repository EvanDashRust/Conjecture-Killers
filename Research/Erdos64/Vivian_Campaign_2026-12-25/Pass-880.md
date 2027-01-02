# Pass 880 — Leviathan: the induced low union cannot itself carry a high proper path

This removes the separated-classes hypothesis from the cheap-hull maximum-price migration of Pass 879. The key observation is a localization of Mabel's least-high midpoint argument: apply it **within the induced union of all actual low paths**. This is stronger than simply knowing that a globally least high path has a site outside the low union. It proves that every ordinary component of the low union is a genuine cheap full path hull, even when the original labels have mixed low and high proper prices at the same pair. The full original high-region order plays no role in that cap.

## 1. The induced low union is low-closed

Let U be a connected ordinary open graph with its true exterior labels L and no label-label edges. A proper path uses two distinct true labels and has nonempty ordinary interior wholly in U. Suppose every such price is either at most a or at least b, where b>6a+4. Let F° be the set of ordinary vertices lying on **some** actual proper path of price≤a. Form the graph F by taking the **induced** ordinary graph on F° and all its actual incidence edges to L, even those edges not selected in any low witness. Include all L as sites (possibly isolated).

**Claim. Every proper path wholly in F has price≤a.**

Use the finite midpoint reasoning of [Mabel leviathan_high_band §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/c033e14ede9fea2aa0d2e6a17917513bbd62cc09/Research/Erdos64/work/mabel_ii/expansion/leviathan_high_band.md#2-a-site-missed-by-every-low-passage), but suppose there exists a high proper path in *F* and choose P of least high price p **among paths contained in F**. We do not need it to be the least high path in the original U. Its ordinary midpoint at coordinate m=floor(p/2) is by construction on an original low witness contained in F. Follow one tail of that witness from the midpoint to its old label, of length at most a, without any other label internally.

At successive visits of this short approach to P, a segment with cost less than its absolute coordinate displacement could be substituted for its corresponding P portion. The substitute is simple: the intervening segment has no other P vertex and no intermediate label. It retains the two true P endpoints and stays within F. If its new price were high, we contradict the choice of p. Therefore it would have price≤a, which means its two P coordinates differ by at least p−a; its starting site must be within a of one end of P. But before the first such shortening segment all coordinate displacements are bounded by the respective approach segment lengths, so the starting point is within a of the midpoint, impossible at p>6a+4.

Thus every visit coordinate on P is within a of the midpoint. The tail ends at a label different from both P labels (their coordinates cannot be visited). At the last P hit, concatenate the initial P portion with the remaining approach to that other label. This is simple, contained entirely in F, and has price at least floor(p/2)−a>a and at most floor(p/2)+2a<p. By the common price gap it too is high, a contradiction. Importantly, both contradicting paths are in the **induced** low union; the argument never uses an ordinary vertex outside F°.

The claim holds also when no low path exists (F° empty). It neither needs minimum order nor any dyadic theorem.

## 2. Actual path cap for every ordinary component of the low union

Let C be any connected component of the ordinary induced F°. Every ordinary site lies on a complete low proper witness contained within that ordinary component and its used actual labels; hence there are at least two distinct labels at C. By §1 every proper path within C using its actual label incidences is low, including incidences or ordinary edges that were not in a chosen witness. Consequently C is literally the full proper-path hull of its used labels in this induced test.

Pass 879 §1 applies directly: every arbitrary ordinary simple path in C has length at most 14a². Thus any fragment inside that component with up to two end incidences has length at most
$$\boxed{J(a)=14a^2+2.}$$
This uses the same finite block circumference/path comparison as Pass 879, not an uncontrolled maximum-price estimate on the original owner. We have not asserted that each old pair has low maximum in U; high alternatives between the same old pair may run elsewhere.

In particular the low-minimum graph on the old labels is the union of complete graphs on the actual contact lists of the components of F°: any two contacts of one ordinary component have a true proper path there, and every low path is contained in exactly one component. These cliques can share old labels. No physical fusion of cliques is used and their actual ordinary supports stay disjoint.

## 3. High components and actual mass migration in the mixed regime

Every component Z of U−F° has actual exterior contacts in F°∪L. Keep all such true incidences. Under the actual full-star and 2-connected H assumption each component has at least two contacts (otherwise its sole exterior site disconnects it from the rest of H). If only one contact is present in a general open graph, that component cannot support a proper excursion and is not used.

For any two different true contacts c,d, choose their short approaches within the union of their low witnesses to **two different actual old labels**, ordinary interiors disjoint and with total actual length at most 2a. An original label contact uses a trivial approach. In the case of two ordinary contacts the two-fan within the union of two witnessing paths works because no single vertex deletion stops both starts from all old labels: every surviving start has one of its two witness tails. The two paths are stopped at first old labels and their total cost is at most the edge count of that union. This is precisely Mabel's finite approach argument in §3 of the cited note. Each true new proper path extends to a true old proper path with price increased by an actual fixed t≤2a. It cannot be low, since it contains an ordinary vertex outside F°. Thus every proper minimum in Z is at least b−2a. Its ordinary stars are preserved and its closed order is strict whenever the parent was strict and ordinary low union sites were lost; check the order separately in a vacuous deletion.

If for each original pair a real exterior interval of width≥W and debt≤F₀ was available, appending the two fixed independent approaches gives a genuine exterior interval at that new pair of width≥W and debt≤F₀+2a. Its path supports miss the chosen child. This general argument retains arity and exterior variations exactly and is not a claim of simultaneous use of several outside banks.

Now take any actual high proper old path of price P and split it into maximal pieces off F°. These are r≥1 true proper excursions in actual residual components; their actual ordinary interiors are disjoint **on this one parent path**, even for repeated visits to a component. The two contacts of each excursion are distinct by parent simplicity. Between them (and at the two ends) there are at most r+1 low-union fragments, each in one ordinary component of F° and possibly including an end incidence. A trivial fragment at a single retained site has cost zero. Count boundary incidences of residual pieces with those pieces, not again in the low fragments. By §2 each low fragment costs at most J(a); by the fixed approach lifting, each high excursion price is at least b−2a.

Write V for the sum of the actual high excursion prices. Then
$$\boxed{
V\ge r(b-2a),\qquad
0\le P-V\le(r+1)J(a),\qquad
V\ge\frac{P}{1+2J(a)/(b-2a)}.
}$$
At the square-small choice a²=o(b), nearly the entire high parent path is carried by literal high-only residual excursions **even in the mixed-price case** in which the same pair has both low and high choices. This is the analogue of Pass 879 §2 without the separated true-class premise. If the pure-frontier short-span saturation is its origin, Pass 879 §3 licenses the square-small a but only at the correspondingly reduced span threshold. Long-span owners are not dismissed.

This is a transfer of actual mass of one path, not of mutually usable alternative completions. If that path visits a high component twice, substituting two independently chosen new paths inside that component can be illegal. This limitation is deliberate.

## 4. The actual least-high price is carried in one region, with the original pair

Let p be the true least high price in the old test, and P an attaining proper path (with actual ends x,y). We may set b=p for the preceding minimum arguments, since no old price occurs between a and p. Thus its r actual high excursions each have price≥p−2a. If r≥2 then the sum alone is ≥2(p−2a)>p, impossible. The attaining path consequently has exactly one true residual component Z and one actual contact pair c,d at its entrance and exit. Its exterior prefix and suffix lie in F and already have the desired old-label ends x,y with mutually disjoint interiors.

In fact the total price s of those specific prefix/suffix parts is at most 2a, **not** merely 2J(a). To prove this, use the alternative two fixed low approaches from c,d of total cost t≤2a to perhaps different old labels. Join them to the same chosen interior traversal, whose price is p−s. The old result is a true high path, so p≤p−s+t, forcing s≤t≤2a. This comparison does not require the two alternative approaches to have the same old endpoints as the original P.

The actual interior traversal is a **shortest proper c,d passage in Z**: if a cheaper one existed, append the original two exterior parts from P (not the alternative low approaches). It would give a proper old path using an ordinary vertex outside F°, still high, and shorter than p; impossible. Therefore
$$\boxed{d^Z_{cd}=p-s,\quad 0\le s\le2a.}$$
Appending the actual original exterior bank for x,y to those two very prefix/suffix parts gives a true outside interval at c,d with unchanged W and debt increase at most 2a. This retains the actual nominated old pair and not merely some unspecified exterior pair at that scale. For other pairs in Z continue to use the individually selected low approaches of §3.

## 5. Price migration alternative and remaining target

Let M be the maximum true parent proper price, and choose an actual attaining path. If its number r of high residual passages is at most a fixed K, then at least one such actual passage has price at least
$$\frac{M}{K(1+2J(a)/(p-2a))}$$
by §3 with b=p. For the associated actual new pair its maximum is at least that large. Its proper minimum is at least p−2a. Hence whenever M/p diverges and a²=o(p), the selected new pair either has a minimum arbitrarily larger than p (a true high-minimum migration), or itself has unbounded detour ratio, if its minimum is at most any separately fixed multiple of p. This follows for the same selected pair and does not compare maxima and minima of unrelated pairs. The exterior bank debt at every pair increases by at most 2a. When r instead grows, one has an actual sequence of high residual passages on a single simple parent path, with disjoint ordinary interiors and all actual prices≥p−2a. It remains necessary to obtain simultaneously compatible **alternative changes** in that sequence or isolate a genuinely high-ratio visited component; one cannot just add independently attained maxima.

The two earlier cases, a literal one-gate high-arm descent and the separated low-maximum-class decomposition, therefore fit the same physical price-conservation scheme even if the original low-minimum graph is connected and individual old pairs have mixed low and high prices. We still have not excluded the many-visit regime, shown a positive signed interval at the comparable minimum of a high-ratio residual, or obtained an absolute series-class ceiling.

**BC-WEAK and BC-STRONG remain open.** These finite transfers use the complete low-union construction, localized midpoint proof, and Pass 879 block-path cap; no new guarded signed-price or rank input is required. The saturation origin of a particular gap retains its prior guarded hypotheses. The latest collaborator heads and their distinct guarded advances are recorded in Pass 879. The proof in §1 is a localization of Mabel's midpoint argument, not an assertion of independent priority over that argument.

[Finite controls](check_pass880.js), [receipt](check_pass880.txt) test actual low-path unions in gapped connected labelled fixtures with mixed old pair choices, high paths, literal residual visit prices, exact least-high single-carrier length and the price transfer. They are not a verification of hypothetical full-star minima.
