# Pass 189 — laminar rail-tree transfer and local forced menu supply on a packed rail

December 26, 2026 UTC. Unrestricted Erdős #64 remains open. This pass strengthens the exact nested-rail theorem of [Pass 188](Pass-188.md), gives a local one-/two-gcd menu supply bound on fully covered rail intervals, and records an exact integer-span finite experiment for the connected-excursion obstruction. All deductions are about the stated actual subgraphs; no Lean graph verification.

## 1. Disjoint sibling footprints can be weakened to noninterleaving

Use the physical rail-tree setup of Pass 188: vertex-disjoint rails, private ears between adjacent rails of a rooted tree, at least two ears in each group, the root rail ends as prescribed ports. A footprint on a rail is the closed rail interval containing all contacts of a particular neighbor group.

Retain the condition at every nonroot rail that each child-group footprint lies strictly inside a gap between consecutive contacts of its parent group. **Weaken sibling disjointness as follows:** any two child-group footprints are either disjoint, or one lies strictly inside a gap between consecutive contacts of the other. Equivalently, the contacts of different child groups do not alternate in a four-contact pattern. Endpoints are distinct. This permits arbitrary depth of nesting among siblings, not only among the tree levels.

Then the conclusion of Pass 188 still holds: the entire root-terminal path-difference gcd is exactly the gcd of the two-ear detour differences in the groups oriented child-to-parent (zero allowed), and any local menu at one child footprint lifts to the original root ports using fixed exterior stems without changing the menu diameter or gcd.

Proof. Recall the exact overlap formula (2) of Pass 188:

\[
2\sum_{\rm root\ edges}\ell\lfloor k/2\rfloor
+2\sum_{\rm nonroot\ edges}\ell\lfloor(k+1-j)/2\rfloor,
\]

where \(k\) counts child groups having odd used-contact parity at the rail edge, and \(j\) is the parent parity at a nonroot edge. Every used adjacency group has even cardinality from the underlying tree cut. It remains to show that every actual simple root-terminal path has \(k\le1\) and that \(k=1\) at a nonroot implies \(j=1\).

For a child group \(g\), take its whole footprint, all child footprints inside it, and all their corresponding tree subtrees (the subtree for \(g\) included). The only physical incidences to the exterior of this set are the two bounding rail edges. In fact other siblings are disjoint or enclosing with no contacts in this footprint; parent contacts are outside by the retained parent-gap condition. Other rail subtrees have no cross edges since the rail graph is a tree. The used-contact parity of every enclosing group is constant at both boundaries because it has no contact in this footprint. Let \(b\) be the parity of all these enclosing groups together with the parent group if present. All included groups have even total used contacts, and disjoint groups contribute zero parity to both boundaries. Thus both bounding rail edges have total parity \(b\). On the root actual path uses edges of even parity; on a nonroot it uses odd parity. Consequently **every active child group**, one having any used ear, has exterior parity \(b=0\) at the root or \(b=1\) at a nonroot. Otherwise both boundary edges are unused and the selected ear lies in a component disconnected from the root ports. A footprint touching an end of the root is allowed: the terminal itself supplies the corresponding attachment, so the same necessity holds; if \(b\) has the forbidden value the footprint cannot meet that end because no enclosing footprint covers that end strictly. At a nonroot the parent-gap condition already keeps both boundary edges present.

At any rail edge, the child footprints containing it form a nested chain. If two of them have odd parity, choose the first two odd ones along the outer-to-inner chain. All enclosing groups between them have parity zero there. The exterior parities for these two active groups differ by one, contradicting their common required value. Hence \(k\le1\). At a nonroot, for the outermost odd group all enclosing child groups have parity zero, so its required exterior parity forces \(j=1\). The overlap formula vanishes exactly. The matching-parity residual identities from Pass 187 give the claimed divisibility, including exact equality when all pair differences are zero.

Reverse divisibility and the lift are as before: for any local detour choose enclosing parent contacts on its own rail, ascend by choosing enclosing pairs for every ancestor footprint, and keep all other child ears unused. The nested sibling alternatives that are not used do not affect physical path simplicity. The two selected fixed entrance and exit stems avoid the local footprint interior; every local change translates by their fixed price. This proves the full gcd equality.

The parent gap condition is still significant. If a child footprint encloses the parent contacts, a path may travel outward along the two sides to that child and return, changing the length by twice an outside distance even if the single excursion itself is neutral. Do not remove that condition from the proof. The theorem concerns the pure rail tree without any omitted actual host incidences restored.

The independent `LaminarRailTreeControl.js` checks 2,000 randomized tree layouts, including 2,579 strictly nested sibling pairs, 58,100 literal simple terminal paths, 709 systems with gcd>2. All overlap debts are zero and full path gcd equals local pair gcd. Each of 15,705 local detour differences occurs between actual root terminal paths.

## 2. Crossed child contacts force a common root phase

At a root rail take two distinct satellite groups \(A,B\) with pairs of private ears and disjoint other rails. Assume the root-terminal prices in the pure system are constant modulo \(h>2\); equivalently \(h\) divides every detour gain. Thus in particular any one excursion using two ends of either group has gain zero modulo \(h\).

For two interlaced excursions with ends \(a_1<b_1<a_2<b_2\), the actual route uses the first excursion \(a_1\to a_2\), returns backward along the root to \(b_1\), then the second excursion \(b_1\to b_2\), and resumes forward. The root sections are disjoint, as are the satellite supports. Its gain over the bare root is \(D_A+D_B+2(a_2-b_1)\), not a formal combination of incompatible paths. Consequently \(d=h/\gcd(h,2)\) divides the physical middle gap.

In particular define \(A|B\) as the contacts of \(A\) lying strictly inside the footprint of \(B\), and \(B|A\) similarly. If both are nonempty, **all contacts in \((A|B)\cup(B|A)\) have one common coordinate residue modulo \(d\)**. Indeed for any \(x\in A|B\), \(y\in B|A\), if \(x<y\) choose a \(B\) contact before \(x\) and an \(A\) contact after \(y\), giving the interlaced pattern \(B,A,B,A\); reverse for \(y<x\). Every cross-class pair is linked by the middle-gap test, so all those residues agree. This imposes a rigid actual phase at crossing-rich interfaces. When one class is empty, the pair is disjoint or noninterleaved, as in the allowed footprint nesting of Section 1. It does not alone control multiple simultaneous overlaps: the spanning-plus-chain example in Pass 188 shows a higher-order modular effect.

`CrossedContactPhaseControl.js` checks 600 star systems, 29,017 literal paths, 2,202 middle pairs for which the exact combined gain occurs as an actual complete path, and 567 phase checks in poor modulo cases. All pass.

## 3. A local menu-supply lemma from an inclusion-minimal packed chord

Consider a single physical rail with integer site coordinates and private chord excursions (each joining two distinct actual rail sites, interiors off the rail/each other, all chord endpoints distinct). A hole is a rail site not ending any of the selected chords; it may have other incidences in the original host. Span of a chord \([a,b]\) is \(b-a\), its actual price \(p\), and single path gain \(D=p-(b-a)\). A span-one chord has price at least two in a simple physical graph, since a direct edge of price one would duplicate the rail edge.

Take an inclusion-minimal chord \([a,b]\) (no other chord both endpoints strictly inside it), with span at least two. If its first interior site \(a+1\), and also \(a+2\) when strictly interior, are both covered, there is a good menu at the **original rail ends**, using at most three independent chord supports. In particular any integer \(h>2\) dividing all gains of the root-terminal paths is impossible for such a chord.

Here are the actual witnesses, with the crossed-pair identity of Section 2 applying equally to single private chord paths. Every chord at an interior contact has its other endpoint outside \([a,b]\), by minimality.

* If the chord at \(a+1\) extends left, it crosses the minimal chord with overlap length one. The difference between the crossed-pair gain and the sum of the two individual gains is two.
* If it extends right and \(b=a+2\), the overlap is again one, giving the same witness.
* Otherwise the chord at \(a+1\) extends right. If the chord at \(a+2\) extends left, those two cross with overlap one.
* If both extend right, each crosses the minimal chord. Their overlap lengths differ by one, so subtract the two crossed-pair identities to obtain two as an integer combination of the single and double detour gains.

All these are alternative **actual** root-terminal paths; only one candidate need be selected at a time. The menu includes the bare path, single detours, and up to two crossed-pair detours. Its difference gcd divides two and is positive; no all-zero collection gives the integer combination two. It need not have a pair of prices differing directly by two.

A weighted-coordinate version replaces \(a+1,a+2\) by the first two interior chord contacts if every intervening site of a compressed rail interval is not necessarily a unit edge. If these are the first one or two sites in the ordered compressed rail, the same cases give a positive difference gcd dividing twice one of the first two **physical gaps** (or the final gap if there is only one interior site and its chord extends right). The local proof uses actual span subtraction on physical rail coordinates; it does not give gcd≤2 merely from contact rank.

### Coverage and localization consequences

1. **Pure congruent rails must have holes or adjacent contacts.** If \(h>2\) divides all terminal gains, any inclusion-minimal nonadjacent chord contains a hole among its first two interior sites. Every chord interval contains either a hole or a span-one chord: descend by strict interval containment to a minimal chord. A span-one chord has \(p-1\equiv0\bmod h\), so \(p\ge h+1\). Perfectly constant terminal prices correspond to all moduli simultaneously, which precludes even span-one chords since \(p\ge2\).
2. If all chord spans are at most \(P\), there are \(m\) chords, \(u\) holes and \(s\) span-one chords, then a root price family congruent mod \(h>2\) satisfies
\[
                       m\le P(u+s).
\]
Assign each chord to a hole or a span-one chord contained in it by the preceding descent. Every hole, and every span-one chord, can be contained in at most \(P\) chords, because their left endpoints are distinct and lie in an integer interval of that size (a hole charged from a minimal chord is strictly interior of the containing chord). In the constant-price case \(s=0\). If the number of chords is substantial compared with \(Pu\), large-gcd configurations must have a quantified supply of adjacent contact shortcuts of price at least \(h+1\).
3. If every site of a finite rail is covered and the nonempty chord system has prices at most three, the complete terminal-price gcd is one or two. Either a minimal chord is adjacent (its single difference is one or two), or the local crossing witness gives a good menu. No dyadic-free assumption is used. The good menu uses the original root ends, not freely chosen antipodal ports. In particular unit-price full matching chords force it.
4. More generally suppose all chord spans are at most \(P\) and all prices at most \(Q\). For every *seed chord* whose entire closed interval is covered, descend to a minimal chord therein. If nonadjacent, the local witness consists of at most three chords within a root support interval of length at most \(3P\), contained in \([a-P,b+P]\) for the original seed \([a,b]\). The gain set (bare, one or two excursions) lies in \([-2P,2Q+2P]\), so diameter at most \(4P+2Q\). If the descended chord is adjacent, its single positive gain \(p-1\) is at most \(Q-1\) (good at \(Q\le3\)). Thus when \(Q\le3\) every such seed supplies a good local menu with these span and price bounds. For \(N\) clean seeds greedily choose disjoint witness-root intervals: each chosen interval conflicts with at most \(6P+1\) seed starts, since the starts must lie from two span caps before its left end to one span cap after its right end and the support has length ≤\(3P\). Obtain at least \(N/(6P+1)\) pairwise disjoint local physical menus. Offrail supports are disjoint by ear privacy. Each family of alternatives can be substituted into the original rail with the other selected intervals and their supports fixed. This is a true localized menu supply subject to the explicitly stronger clean-seed/coverage hypothesis.

These statements are about the vertex-disjoint chord system. Pass 186's general cross-ear packing has many holes in this sense and may have all its ears joining different rails, so a source-density/coverage lemma remains necessary before applying the new supply as a bound on the actual minimum host. Geodesic main passages do bound the span of a same-rail ear by its price; the span bound is not assumed for arbitrary shortcuts.

Independent controls: `LocalChordSupplyControl.js` checks 1,200 random weighted/unit rail systems, 2,834 inclusion-minimal intervals, 467 unit-gap good witnesses, 478 weighted-gap witnesses and their actual crossed pair price identities; 335 poor systems, all geometric coverage checks pass. On all 11,464 perfect matchings through twelve sites, 4,026 with no adjacent matched sites allow unit prices and all have gcd≤2; all 11,464 with permissible chord prices up to three have gcd≤2. `CleanSeedMenuPacking.js` checks 1,000 random unit-coordinate systems, 8,480 fully covered seeds; every literal witness has gcd one or two, and the greedy interval pack gives 1,693 physically disjoint local menus consistent with the bound.

## 4. Exact finite integer-span experiment on connected chord interactions

Recall the unbounded counterfamily from Pass 188. For a fixed chord matching, each connected subfamily's overlap half-price is an integer linear form \(F\) on endpoint coordinates (coefficients 0,±1). Build an ordinary equivalence graph on endpoints from every connected subfamily whose \(F\) has exactly one +1 and one −1. Such a form is a single difference of two actual endpoints. **The integral span** of these single-difference forms is exactly the vectors whose coefficient sum on each equivalence component is zero: necessity is immediate, and sufficiency follows by transporting each integer coefficient along a spanning tree of its component to the root. This is not merely a rank test over several finite fields.

For every connected full matching through fourteen endpoints, we enumerated all connected proper subfamilies and used their single-difference forms as equality edges. If the full form is itself a single difference, test whether its endpoints are already in the same class; then include that edge too. Every full overlap vector has zero coefficient sum on every resulting component, hence is an **integer** sum of single-difference connected forms of possibly signed coefficients. The only single-difference forms not generated by the proper ones were a crossing pair at k=2, and at each k=3,…,7 exactly the two spanning-plus-chain patterns of Pass 188 (reflection pair). The table is:

| Chords k | Matchings | Connected | New single differences | Full forms outside integer span |
|---|---:|---:|---:|---:|
|2|3|2|1|0|
|3|15|8|2|0|
|4|105|48|2|0|
|5|945|384|2|0|
|6|10,395|3,840|2|0|
|7|135,135|46,080|2|0|

A separate bounded-rank-span scan tested the exact integer-component condition using only connected single-difference subfamilies of size at most floor(B/2)+1. Across 402,073 matching systems (107,092 connected), with 3,409,759 local single-form checks, no full form fell outside that integer span. Completed k≤8, rank caps B=3,…,7 wherever B≤2k−1; also k=9 caps 3–6, then time cap (no B=7 result at k=9). Archive the deterministic completed prefix, not a claim of an unbounded proof. 

This does not claim that each individual decreasing run of the physical path is so generated: that stronger assertion already fails with four chords. Only the sum of all backward movement (the overlap form) is observed in the integral span. For comparison a separate finite span calculation over GF(2), GF(3), GF(5), GF(7) confirmed only the two spanning-plus-chain patterns were full forms not in the proper-subfamily span for k=3,…,7. The integer sum method above is stronger in the tested sizes, since it is valid for every modulus.

These are finite observations, not a classification proof. They suggest a precise next theorem: every full connected overlap form is generated over the integers by single-difference subfamilies, with the only minimal single differences coming from a crossing pair or the spanning-plus-chain patterns (including reflection). If both hold generally, under rank-span bound \(B\) all full gains are generated by interactions of at most \(\lfloor B/2\rfloor+1\) chords, since the irreducible chain on k chords has an outer span \(2k-2\). Rank span of a selected submatching never exceeds original rank span. This would provide a bounded-span theorem rather than the false bounded-price-only theorem. An argument proving the claimed integer generation and irreducible classification is still missing.

## 5. Cubic width-six continuing frontier

With 4,973 verified contextual retirements, continued 25,416 → 25,627, cursor 3,974→4,127, 211 new, 71,584 batch audit comparisons. Rebuilt contextual retirement index at 25,627; 5,058 direct maps verified, 403 not implied by unsaturated raw cover, cut3..6 counts 1/10/208/4,839. Every composed replacement chain to a surviving root verified, max chain five, no cycles; 20,569 live physical profiles. Continuing with this pruning gave 25,627 → 25,733, cursor 4,127→4,285, 106 new and 86,247 literal count audits. Both stages time-capped, no empty state and no complete closure. General width-six bank 53,221 unchanged. Reconstruct from previous deltas through25,416 then append 25,627 and25,733 deltas and retain CubicSixRetire25627.json. Unrestricted problem remains open.
