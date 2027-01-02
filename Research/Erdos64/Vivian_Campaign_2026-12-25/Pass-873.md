# Pass 873 — Leviathan: mixed closure forces simultaneous physical exact-price witnesses

## Scope and refresh

The latest Mabel II [be66131](https://github.com/EvanDashRust/Conjecture-Killers/commit/be66131ec7e23d3ff524c2bd4a234f8b9af773b8) extends bounded same-pair-ratio owner control to single centers, ordinary block chains, leaf trees and their cross-segment ears. In particular `shared_leviathan_ears.md` gives a small hitting set for cross-segment departures at retained sites of a minimum labelled leaf tree, but not for all proper excursions and not a bound on lost incidences. Archimedes [780a8f7](https://github.com/EvanDashRust/Conjecture-Killers/commit/780a8f715445b8be8958b5f22e436a8c36dfe0ac) `EntranceDetour.md` gives the guarded universally expensive entrance and genuine disjoint arrivals; `ConvergenceObstructions.md` gives numerical two-menu controls. Neither a small cross-segment separator nor many disjoint arrivals can be substituted for the proper-excursion packing hypothesis below. No BC-dependent input is used.

This pass couples Passes 871–872's different smaller closures **within a single actual smaller graph**, instead of assuming the witnesses of two independent comparisons coincide. It gives a concentration-versus-compatible-excursions alternative, a same-pair overlap bound when many true labels have degree at least two, and an exact general matching-cover test. The absolute BC ceiling is not yet obtained.

## 1. Physical mixed closure

Retain an actual full open test U, with its genuine used labels L, no label-label edges, strict order |U|+|L|<N, at most the original low ordinary site, and every ordinary star otherwise intact. Assume the least proper price is at least three. Thus distinct labels have no common ordinary neighbor; the open graph is conflict-free as in Pass 871. Proper excursions have different endpoints in L and nonempty ordinary interior. All paths and cycles in the unmodified test are actual parts of H.

Partition the labels arbitrarily into blocks of the following allowed kinds.

* A pair xy when **both actual retained label degrees are at least two**. Mode F identifies x and y. Mode C retains their distinct physical identities and adds the single edge xy.
* A block of odd size 3, 5 or 7, with arbitrary positive actual label degrees. Mode F folds the whole block to one vertex. Mode C retains its labels separately and adds one simple cycle on them in any fixed cyclic order.

Make the mode choice independently for each block. The resulting graph is strict smaller than H, is simple by the conflict-free hypothesis, retains the ordinary stars, and every folded or closure-repaired label has degree at least three. A pair-fold has degree at least four, a larger fold at least three. Artificial edges are disjoint odd cycles or isolated edges; alone they have no dyadic cycle. No new vertices are used. Minimality forces a dyadic cycle.

Split any such cycle at every quotient label visit and lift its excursions to true original endpoints. Every lifted ordinary interior is real, and all such interiors on the same cycle are disjoint. A cycle using no ordinary site would be a dyadic cycle of the artificial edges alone, which is impossible. An ordinary-only dyadic is old and impossible. When an excursion has the same true endpoint on both ends, the cycle must consist of that single excursion and is already an old cycle; hence a forced witness supplies excursions between distinct original labels. (A segment returning to the same quotient vertex cannot occur as part of a larger simple cycle.)

Define the **proper-excursion packing number** q: the maximum number of actual proper excursions having pairwise disjoint ordinary interiors; sharing an original exterior label is permitted. In particular if all proper excursions meet one fixed ordinary site then q=1. A known ordinary hitting set of size q0 implies q≤q0. No terminal packing count, path-choice count or distinct contact count is substituted for q.

## 2. Robust blocks, or simultaneous physical detours

For each allowed block B define two properties.

* A(B): there is a true proper path between two distinct labels in B with dyadic price.
* C(B): there is a true proper path between two distinct labels in B whose price plus a positive available connector length on the chosen closure of B is dyadic. The pair connector length is exactly one. In a cyclic block, the two available connector lengths are the two arc lengths along that actual new odd cycle. No ordinary part of the chosen path visits an intermediate label.

Call B robust when both A(B) and C(B) hold. For any partition without a robust block, choose mode F wherever A(B) is false, and otherwise choose mode C (then C(B) is false). This deliberately eliminates **every witness with just one proper excursion**. Indeed a single excursion which closes at a folded vertex would give A at that group; a single excursion closed through artificial edges must use one arc within its one closure block and would give C at that group. In a different group it cannot close without another ordinary excursion. Consequently:

> For **every** permitted partition with fixed cyclic orders, either a block is robust, or there exists a genuine comparison cycle with at least two mutually ordinary-interior-disjoint proper excursions.

The second conclusion is stronger than merely asserting two arbitrary price choices; the actual endpoints, connector modes and simple cycle all coexist. In the concentrated branch q=1 **every partition must contain a robust block**. This is a simultaneous price requirement at a group of at most seven true labels, not a claim that the two alternative witnesses have disjoint interiors or use the same absolute power.

## 3. Absolute pair-overlap requirement for a concentrated receiver

Suppose k=|L| is even and every true retained label degree is at least two. Define graphs A and C on L: edge xy means some actual proper price p of that pair is dyadic (A) or p+1 is dyadic (C). Put J=A∩C.

Apply §2 to every perfect matching of labels. If q=1 then **J intersects every perfect matching of the complete graph on the true labels**. This is an exact all-matchings obstruction; choosing a different closure mode for each pair was important.

Two necessary bounds are
$$\boxed{|E(J)|\ge k-1,\qquad \Delta(J)\ge k/2.}$$

The edge bound follows by counting uniformly random perfect matchings: each particular pair is used with probability 1/(k−1). The degree bound is elementary. If Δ(J)≤k/2−1, the complement has minimum degree at least k/2. Take its maximum matching. If u,v are unmatched, no edge joins unmatched vertices, and for any matched edge ab, u-a and v-b cannot both be edges, nor can u-b and v-a (augment by replacing ab with two edges). Thus at most two incidences from u,v reach each matched edge, giving deg(u)+deg(v)≤k−2, contrary to ≥k. Hence the complement has a perfect matching, contradicting §2.

In particular one actual boundary label must have at least k/2 actual partners for which **the same true pair** supports an exact powered path and a path one edge below a power. The powers can differ from each other, and different pairs' paths need not be compatible. This excludes concentrated high-only models in which exact-power and one-below-power witnesses occupy disjoint endpoint pairs, or their overlap graph is sufficiently sparse. Without q=1 the same sparse-overlap condition forces the compatible multi-excursion witness of §2 rather than a contradiction.

For arbitrary positive label degrees, if k is divisible by three, partition into triangles instead. Let A mark true powered pairs and C mark true pairs with some price one or two below a power. A triple is robust precisely when it contains an A edge and a C edge, possibly the same pair. With q=1 every triple partition contains a robust triple. A fixed triple occurs in a uniform triple partition with probability 1/binom(k−1,2), so the number T of robust triples satisfies
$$\boxed{\binom{k-1}{2}\le T\le(k-2)|E(A\cap C)|+\sum_{v\in L}\deg_A(v)\deg_C(v).}$$
Indeed a robust triple contains either a common edge or a distinct A/C wedge meeting at a true label. The right side is an upper count, deliberately allowing duplicates and overcounts. This supplies a weaker but still joint physical overlap test without assuming boundary degree two or adding any uncharged repair vertices. It also shows the joint witness burden grows quadratically with arity. In the non-divisible case §2 still works for a permitted partition (e.g. sizes 3,5,7), but this exact uniform-triple formula does not apply.

## 4. Exact general perfect-matching cover, with bounded congestion optional

Again assume even k and all actual label degrees at least two. Use only Mode C (the perfect matching of real label edges). A dyadic cycle uses r≥1 added matching edges; removing them leaves r mutually vertex-disjoint simple actual paths in the unclosed graph, connecting the 2r true endpoints in a cyclic alternating order. Such paths can visit other labels internally. Split each at actual label visits before asserting proper excursions. Each contains at least one proper excursion because no old label-label edges exist. Thus r≤q, and always r≤k/2.

Define a set R of r disjoint unordered *connector pairs* to be certified if there are such real compatible paths forming a simple alternating cycle with R, whose actual summed path price plus r is dyadic. Count distinct sets R only, not possible paths or certificates for the same R. Write W_r for the number of certified sets of size r.

A perfect matching contains a certified R if and only if its closure graph has some dyadic witness (where the existential R can vary). The forward implication retains the actual cycle in the larger matching; the reverse extracts exactly the added edges of one simple cycle. Therefore the certified sets must cover **all** perfect matchings. Counting completions of each R gives
$$\boxed{\sum_{r=1}^{\min(q,k/2)}
 \frac{W_r}{(k-1)(k-3)\cdots(k-2r+1)}\ge1.}$$
This is exact as a cover statement; the inequality is a union bound, not claimed sufficient for cover. In a fixed bounded-q regime there must be some r≤q with at least (k−1)(k−3)⋯(k−2r+1)/q different physical endpoint systems (order k^r as k→∞ with q fixed). For q=1 the exact pair-overlap argument is stronger. No history of the same path is charged multiple times and no independent count of alternative prices is treated as simultaneous compatibility.

## 5. A budgeted real-bank closure variant

The pair closure can also be a genuine two-terminal template T, copied with its open vertices fresh and its two ends identified with that pair's two true labels. Require T simple, dyadic-free, with all its internal ordinary sites of degree≥3 and each terminal having at least one incidence. If the terminal degrees in the retained U are at least two, the pair is repaired. More generally it suffices that the summed terminal degrees qualify. Keep no direct edge that duplicates an existing edge. Every copy must be paid for: if m_i is its open order, require |U|+k+Σ_i m_i<N for the relevant mode choice. A pair-fold never adds order. All templates are disjoint outside their designated endpoint pairs.

For a single-excursion witness in this variant, C_T(x,y) means there is a real proper path between x,y whose price plus some genuine x,y template price is a power. This follows because any simple cycle with exactly one U excursion enters and leaves the template along a single actual terminal passage; template-only cycles are dyadic-free. Thus §2 holds for these pair templates, subject to the full comparison order budget. If a particular perfect matching admits an independently copied full-star template at each pair such that **its entire actual menu is contained in an actual outside menu for that pair in H** (the latter support misses U and its non-designated labels), then no C_T witness is possible for any of those pairs: each would already yield an actual H dyadic cycle. Under the order budget the pure-template closure therefore forces two or more compatible U excursions, ruling out q=1. No simultaneous realization of the original outside menus is used; their pair-specific incompatibility is tested one at a time, while the copies form an actual disjoint simultaneous comparison.

This identifies a specific route to exclude the concentrated owner using a real ordinary bank: find a matching of actual high-band labels and affordable full-star template copies with prices in their true inherited external intervals. It is **not** enough to know abstract interval widths. The minimum-order slack may be too small for many copies, and a connector path with uncharged bivalent interiors is not such a template. No claim is made that arbitrary high-band children admit the required matching or template budget.

## Status and remaining branch

Unconditional finite-input comparison: §§1–4, once the physical strict conflict-free open test exists. The real-bank template test has explicit physical guards, not a signed-price assumption. The Mabel high-band transfer into such a test retains its earlier qualifications. In the remaining unbounded receiver regime either there are genuinely compatible multiple excursions forced by mixed closures, or concentrated systems must pay the same-pair (or small triple) joint exact-price overlap bill. This removes the previously permissible explanation in which independent single-witness modes draw on completely unrelated endpoints in a concentrated receiver. It does not yet prohibit arbitrary overlap across different dyadic scales, establish affordable template coverage, or bound q for all receivers. BC-WEAK and BC-STRONG remain open; strongest existing graph-independent conditional class ceiling remains Pass 850. Pass 870's guarded subpower estimate still depends on N.

[Finite controls](check_pass873.js), [receipt](check_pass873.txt): explicit path-arm fixtures for mixed closure, exact perfect-matching blocker graphs, robust-triple overlap and actual matching-cycle signatures. These are deterministic finite interface controls, not a census of true minima.
