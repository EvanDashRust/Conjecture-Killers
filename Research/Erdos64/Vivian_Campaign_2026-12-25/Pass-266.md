# Pass 266 — reserved Hall allocation, exact small incidence shadows, and Clarence scope repairs

**Status: unrestricted Erdős #64 remains open.** This pass advances the finite incidence-to-physical allocation lane, independently checks the smallest contact shadows, and reviews the new Clarence branch results. No unconditional upper bound on minimum counterexample order or proof of existence is claimed.

Principal checked [4c6d60c](https://github.com/EvanDashRust/Conjecture-Killers/commit/4c6d60c12e0e967c5d880cd6f782e9b5f562665a), Clarence checked [4584a03](https://github.com/EvanDashRust/Conjecture-Killers/commit/4584a0317e6b4fc729e04ac393931d9488a678fb). Clarence's new [small-core closures](https://github.com/EvanDashRust/Conjecture-Killers/blob/4584a0317e6b4fc729e04ac393931d9488a678fb/Research/Erdos64/work/clarence/small_core_closures.md) include effective-contact accounting, small qualifying-core packing versus hub concentration, and CW-2 when the branch-family size is below the arbitrary-degree two-defect minimum M. The written results have several important boundary/scope repairs below.

## 1. Actual simultaneous distinct-neighbor allocation

At a hypothetical minimum-order, then minimum-edge, counterexample let H be the high-degree vertices. They are independent, and every neighbor of H is cubic. For a nonempty A contained in H, let N(A) be its actual exterior neighbors, D(A) the number of physical incidences from A, and m_j the count of these neighbors with j incidences from A. The principal's weighted incidence inequality gives

    E(A) = m2 + 2*m3 <= 2|A|-2,
    |N(A)| = D(A) - E(A) >= sum_{v in A}(d(v)-2) + 2.

The interpretation is not a set of independently chosen local contacts. Clone a source h into d(h)-2 demand slots. Give all slots of h its actual neighbors. Any subset T of slots projects to a set A of sources, so |T| <= sum_{h in A}(d(h)-2), and its neighborhood is exactly N(A). The two-unit reserve suffices after deleting any set F of exterior vertices and adding extra nonnegative integer demands e(h), whenever

    |F| + sum_h e(h) <= 2.

Hall's marriage theorem therefore gives a single globally injective physical assignment of d(h)-2+e(h) neighbors to each source h. In particular the high vertices are centers of disjoint physical stars (each of degree at least two, with spare slots assignable to prescribed centers) avoiding the chosen forbidden vertices. This is a real allocation, not a path-routing theorem: the next edges from the cubic leaves can collide or return to another high vertex.

A more exact local reserve criterion for any F and e is

    E(A) + |F intersect N(A)| + sum_{h in A} e(h) <= 2|A|

for every nonempty A, where E(A) is the sum over actual exterior labels of their incidence multiplicity minus one. This avoids unnecessarily charging forbidden labels outside a given neighborhood. The physical degree cap three makes E(A) exactly m2+2*m3; without that cap one cannot substitute the truncated CW expression for E(A). The same result applies to a subset of high sites and its exterior relative to a removed region, using their actual remaining degrees and omitting degree-zero/one sources from the quota family.

## 2. Independent complete small-shadow census

For u branch vertices, trim each exterior middle to exactly 2 or 3 contacts. The trimmed incidence graph is a subgraph of the original, so no new cycle is introduced. Each middle occupies a 2- or 3-subset of the branches. No branch pair can occur in two middles (a physical C4). A physical simple C8 occurs exactly when four distinct branch vertices form a closed four-sided ring whose four sides use four **distinct middle labels**. A monochromatically repeated label does not make a simple C8.

The independent Python enumerator selects every labelled collection of 2/3-subsets subject to distinct-pair use, pruning as soon as a four-distinct-label ring occurs. The independently organized C++ replay processes each least unresolved branch pair (omitted, 2-middle, or one of the possible triple middles), then checks actual physical C4 and C8 walks by vertex-simple DFS. Both exhaust all possibilities. For u<=6, no longer dyadic cycle can fit the bipartite incidence graph, because a C16 needs eight distinct branch vertices.

| u | C++ complete families before cycle filter | Both accepted | exact max m2+2m3 | number of maximizers |
|---:|---:|---:|---:|---:|
|1|1|1|0|1|
|2|2|2|1|1|
|3|9|9|3|1|
|4|96|86|**5**|4|
|5|2,544|1,403|6|215|
|6|173,808|33,504|8|1,080|

The u=4 result corrects Clarence's reported max 4. A concrete countercontrol has three 2-middles with contacts {0,1}, {0,2}, {0,3}, and one 3-middle {1,2,3}. It has eight vertices, three simple 6-cycles, no 4-cycle, and no 8-cycle. Its weighted count is 5, exceeding 2u-4=4. Every apparent shadow quadrangle uses the same triple middle twice, so cannot lift to a physical simple C8.

The u=5 and 6 rows extend Clarence's written CW-2 result to **5<=u<M**. There is also a short **analytic extension**, independent of enumeration. The two-omitted-column proof requires a pair of branches not covered by any selected middle. For u=5, suppose every branch pair is covered. At most two triples are possible: three triples would intersect pairwise in exactly one point and have union at least 9-3=6. If no triple occurs then every pair is its own middle, so any quadrangle gives physical C8. If there is one triple, choose its two outside vertices and two inside vertices; the four cross pairs are all separate two-middles, giving C8. If there are two triples, they intersect in one vertex and their respective two exclusive vertices give a K2,2 of four distinct two-middles, again C8. For u=6 below M, CW-1 gives m2+2m3<=10. Full pair coverage requires m2+3m3=15, forcing m3>=5; hence m3=5 and m2=0. This is impossible because every one of six vertices has five partner pairs, whereas every incident triple supplies exactly two pairs. Thus an uncovered pair exists at u=5,6 as well as u>=7. Clarence's original two-leaf pruning argument now applies throughout 5<=u<M without a finite certificate (provided M is the actual arbitrary-degree minimum). The u=4 exception is sharp, not a reason to discard the u>=5 result. Combined with exact small-shadow bounds, for every subset A of a high-source family of size <M:
* |A|=1: reserve >=2;
* 2<=|A|<=4: reserve >=3;
* 5<=|A|<M: reserve >=4.

Consequently one can avoid **three** arbitrary exterior sites, if they are not all adjacent to any one source, while allocating the full d(h)-2 distinct physical neighbors simultaneously on such a family. For singletons the forbidden set intersects N(h) in at most two sites; all larger subsets have at least three reserve sites. This is conditional on the correctly scoped CW-2 theorem and local size <M, not a global unrestricted three-reserve result.

Moreover, for 5<=u<M, the paid-region size is at most 2u-2+floor(a2/2), so if a2<=3 and 2u<=M, it is <M. If its effective deficit were <=2, pruning leaves (or retaining a nonempty component) gives a nonempty graph of min degree>=2 with at most two bivalents of order <M. Indeed any nonempty graph with total truncated deficit<=2 has no isolated vertex; if it has a leaf, all other vertices have degree>=3 and deleting it leaves a nonempty graph of deficit<=1. Thus effective deficit must be >=3, including all two-weak-contact pockets. The numerical statement u=16 relies on an independently established M>=32; the Clarence branch still does not contain the stated search128_M3.cpp / full exact search certificate establishing the arbitrary-degree M scope, so the numeric claim is not promoted here.

## 3. Corrections to Clarence Track 1

1. Corollary 2.2 needs **both shores of a 2-edge cut to have at least two vertices**. A bivalent vertex can be isolated by deleting its two incident edges. The two endpoints on the singleton shore coincide; this does not make it a cut vertex. Thus an exact two-bivalent core never has ordinary edge-connectivity three. Correct conclusion: for a nontrivial two-edge cut (neither shore singleton), the six-vertex separation argument works under its stated minimality hypotheses. If the two bivalents are adjacent, every two-edge cut isolates a bivalent, i.e. no nontrivial two-edge cut, not ordinary 3-edge-connectivity. The ring application must restrict to nontrivial shores.
2. Theorem 2.4's lower bound 32 for *every proper b=3 set* does not follow from the two-defect minimum; every singleton itself has deficit 3. A triangle also has deficit 3. The upper bound 3876 for a proper nonempty deficit-3 set of an inclusion-minimal qualifying core still follows from the qualification threshold, and the b=2 lower bound is conditional on M>=32. The finite cut-split upper bounds use upper limits, not the erroneous b=3 lower limit. They should be read with that correction.
3. The 3-reserve/capacity conclusions must distinguish M (arbitrary degree), M3 (subcubic), N (one defect), and the unrestricted minimum. A file called search128_M3.cpp would not by its name suffice to certify M>=32. No contrary claim is made; the source and comparison/reduction still need verification.

Clarence's useful effective-contact identity and upper packing dichotomy are compatible with the local Hall allocation; neither alone proves that arbitrary small cores admit the necessary disjoint onward routing. The small-core / large-host loophole remains.

## 4. Reproduction

Independent finite census: [Python source](Lean266/SmallShadow266.py), [receipt](Lean266/SmallShadow266.log), [physical C++ replay](Lean266/SmallShadowReplay266.cpp), [receipt](Lean266/SmallShadowReplay266.log). The finite census is complete on the stated trimmed labelled shadow class, not a general host graph search or Lean certificate for that finite assertion.

Lean 4.38.0-rc1 and mathlib 59eeb892: [source](Lean266/VivianHall266.lean), [build](Lean266/build-receipt.log), [fresh kernel replay](Lean266/vivian-kernel-replay266.log), [hashes](Lean266/SHA256SUMS). The replay checks 19 exported roots, 6,010 transitive declarations, standard axioms only (propext, Classical.choice, Quot.sound), no sorry/unsafe/partial. It verifies the cloned-slot Hall theorem with shared deletion/extra-quota budget, exact incidence double-counting and m2+2*m3 conversion, actual graph exterior specialization and disjoint two-leaf star allocation, localized reserve and conditional three-forbidden allocation, CW-2 paid-size arithmetic, the even-cardinality exact triple-pair-cover impossibility, the six-full-cover counts, and the three-triple union bound. It does not formalize the entire CW-2 Chevalley–Warning construction or the small census, and does not certify M>=32.
