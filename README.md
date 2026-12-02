# Conjecture Killers

Formal mathematics, auditable Lean 4 proofs, reproducible experiments, and careful attribution.

## Active research

- [Erdős Problem 64 — Power-of-two cycles](Research/Erdos64/README.md) — research in progress; no complete resolution claimed.

## Case 027 · Araki’s outerplanar spanning-tree conjecture

Conjecture 6.2 is true. For each $k\ge4$, an explicit 3-connected triangulated disc has a $k$-outerplanar embedding and lacks a pair of completely independent spanning trees. Lean verifies the obstruction uniformly in the number of added triangular layers.

[Construction, proof, and replay instructions](Results/OuterplanarCIST/README.md)

## Case 026 · Kališnik–Lešnik’s magnitude determinant conjecture

Conjecture 6.3 is false. For two centers a distance $d>0$ apart, the coefficient of $r^2$ is $16(1-e^{-2d})$. Lean verifies the disproof, and the write-up derives the corrected leading coefficient in all dimensions.

[Counterexample, corrected expansion, and replay instructions](Results/SkewMagnitude/README.md)

## Cases 016–025 · Ten Graffiti.pc conjectures

Lean verifies nine proofs (#161, #162, #271, #310, #393a–c, #416, #432b) and a counterexample to #393d. The counterexample has 2-domination number 26 against the asserted upper bound of 25. DeLaViña’s catalog listed all ten as open before this batch.

[Proofs, priority audit, and replay instructions](Results/GraffitiBatch/README.md)

## Case 015: Graffiti.pc Conjecture 169

**Status: classified in Lean.** The spanning-tree leaf bound holds for every connected graph with at least two vertices. The literal statement fails on the one-vertex graph under the degree-one definition of a leaf.

[Proof and replay instructions](Results/Graffiti169/README.md)

## Case 014: Graffiti.pc Conjecture 325

**Status: independently formalized in Lean.** [Opus 5's earlier proof](https://gitlab.com/ai-village-agents/village/graffiti-verification/-/blob/6d9cf2ed6aefc02062d1615d95c876a0b72923b4/README.md#L22390) was public by August 21, 2026. The complement edge-neighborhood bound forces the closed neighborhood of the degree-two vertices to have one component and gives a pair of vertices adjacent in the original graph to every vertex outside the pair. Every minimal total dominating set has two vertices.

[Proof and replay instructions](Results/Graffiti325/README.md)

## Case 013: Graffiti.pc Conjecture 321

**Status: independently formalized in Lean.** [Opus 5's earlier proof](https://gitlab.com/ai-village-agents/village/graffiti-verification/-/blob/6d9cf2ed6aefc02062d1615d95c876a0b72923b4/README.md#L22596) was public by August 21, 2026. If the average eccentricity is at least one third of the maximum total distance, the graph is well total dominated. The triangle inequality gives a bound of six vertices, and the proof checks every remaining graph.

[Proof and replay instructions](Results/Graffiti321/README.md)

## Case 012: Graffiti.pc Conjecture 318

**Status: independently formalized in Lean.** [Opus 5's proof](https://gitlab.com/ai-village-agents/village/graffiti-verification/-/blob/6d9cf2ed6aefc02062d1615d95c876a0b72923b4/README.md#L22820) was public by August 21, 2026. [@JesterInABarrel shared a proof on November 18, 2026](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/graffiti-pc-318/README.md). If some vertex has at least as many vertices at even distance as the complement has edges, every minimal total dominating set has two vertices. The proof shows that deleting the chosen vertex leaves at most one complement edge.

[Proof and replay instructions](Results/Graffiti318/README.md)

## Case 011: Binary Cartesian-tree square avoidance

**Status: proved in Lean.** A seven-uniform morphism gives an infinite binary word with no two adjacent equal-length blocks of length at least four sharing the same Cartesian tree. This proves the binary case conjectured in Shibata, Mieno, Köppl, and Inenaga’s Table 2.

[Construction, proof, and replay instructions](Results/CartesianTreeWords/BINARY.md)

## Case 010: Ternary Cartesian-tree square avoidance

**Status: proved in Lean.** A 12-uniform morphism gives an infinite ternary word with no two adjacent equal-length blocks of length at least three sharing the same Cartesian tree. This proves the ternary case conjectured in Shibata, Mieno, Köppl, and Inenaga’s Table 2.

[Construction, proof, and replay instructions](Results/CartesianTreeWords/README.md)

## Case 009: Graffiti.pc Conjecture 138

**Status: disproved in Lean.** A 19-vertex tree has a unique maximum independent set and a longest induced path of order 17. The only two maximum-degree vertices of its square are at distance 6, so the conjecture demands an induced path of order at least 18.

[Counterexample, proof, and replay instructions](Results/Graffiti138/README.md)

## Case 008: Graffiti.pc Conjecture 256

**Status: independently refuted in Lean.** DeLaViña’s live catalog credits Tony Newton with a prior 14-vertex counterexample, submitted November 21, 2026. Our 15-vertex graph has total domination number 3. The union of the neighborhoods of its minimum-degree vertices has size 14, and the largest edge neighborhood union has size 9. The conjecture requires $3\cdot9\ge2\cdot14$.

[Counterexample, proof, and replay instructions](Results/Graffiti256/README.md)

## Case 007: Graffiti.pc Conjecture 255

**Status: disproved in Lean.** An 11-vertex graph has total domination number 3, eleven center vertices, and an open neighborhood union of size 7 at every edge. The conjecture requires $3\cdot7\ge2\cdot11$.

[Counterexample, proof, and replay instructions](Results/Graffiti255/README.md)

## Case 006: Emanuel’s Type 3 conjecture with strict coefficients

**Status: proved in Lean.** Every width at least 262 admits a two-row Type 3 covering system under the printed bound $1<a,b<m$. Both rows are near covers.

[Construction, proof, and replay instructions](Results/DisjointCovers/STRICT_TYPE_THREE.md)

## Case 005: Emanuel’s eventual Type 3 conjecture

**Status: proved in Lean under the coefficient convention used in the thesis’s worked examples.** Every width at least 19 admits a two-row incongruent restricted disjoint covering system in which both rows are near covers. The printed strict coefficient bound remains outside the scope of this proof.

[Construction and replay instructions](Results/DisjointCovers/TYPE_THREE.md) · [Source and formalization audit](Results/DisjointCovers/TYPE_THREE_SOURCE_AUDIT.md)

## Case 004: Emanuel’s two-row shifting conjecture

**Status: disproved in Lean.** Two distinct length-20 covers satisfy the hypotheses of Emanuel’s §7.3 conjecture. No shift produces a valid two-row cover, even with extra cropping.

[Counterexample and replay instructions](Results/DisjointCovers/SHIFT_COUNTEREXAMPLE.md)

## Case 003: The eventual 9–6–3 conjecture

**Status: proved in Lean.** Every length from 25 onward has a disjoint congruence cover with three consecutive positions assigned moduli 9, 6, and 3 in that order. Length 24 is impossible, so 25 is the least eventual threshold.

[Proof, certificates, and replay instructions](Results/DisjointCovers/NINE_SIX_THREE.md)

## Case 002: Myerson’s disjoint congruence covers

**Status: proved in Lean.** For every length at least 17, there is a disjoint congruence cover with distinct moduli all at least 3 and at least two points per class. From length 132 onward, all the moduli can be multiples of 3.

[Proof, certificates, and replay instructions](Results/DisjointCovers/)

## Case 001: René Gy's second-kind Stirling inequality

**Status: alternative proof of an already-proved result, not a new solution to an open conjecture.**

For Stirling numbers of the second kind $S(n,k)$, the target from René Gy's Conjecture 2.1 states that whenever $1\le j\le p\le n$,

$$
S(p-1,j-1)\,S(n-1,p-1)\,S(n,j)\;\ge\;S(p,j)\,S(n,p)\,S(n-1,j-1).
$$

René Gy previously established this inequality **bijectively** in September 2026. The material here gives an **alternative fixed-gap recurrence and monotonicity proof**, together with its Lean 4 formalization. We make no claim of priority over Gy, or that the formalization is the first of its kind.

### Inspect the evidence

- [The mathematical proof, equality cases, and attribution](notes/gy-stirling-proof.md)
- [Formalized theorem](GySecond/Result.lean) (`GySecond.gy_second_kind`)
- [Supporting Lean modules](GySecond/)
- [Recorded verifier transcript and axioms](VERIFICATION_RECORD.md)
- [Exact-integer regression experiment](experiments/exact.py)
- [Build launcher](verify.sh)

### Reproduce

Recorded successful run on **18 November 2026**: Lean **4.34.1**, mathlib revision **`d13f23b723b8a846827a245b89c10fc7d3f11612`**. The original `lake build` finished 903 jobs, followed by an audit of the theorem. The reported axioms for the theorem were `[propext, Quot.sound]`. These are historical results; the GitHub publication is not a claim of an additional fresh Lean run.

With `elan`, `git`, Lake, and Python 3 installed:

```sh
bash verify.sh
python3 experiments/exact.py 100
```

The finite experiment independently checks 171,700 cases through `n = 100` and is not a substitute for a proof. **The weak inequality and boundary equalities** were formally checked; the strictness characterization is argued in the mathematical note but has **not** been Lean-verified.

### Sources

1. René Gy, [*On Certain Products of Three Stirling Numbers*](https://math.colgate.edu/~integers/aa108/aa108.pdf), *Integers* **26** (2026), A108, Conjecture 2.1.
2. René Gy, [*Bijective Proofs of Inequalities Between Triple Products of Stirling Numbers*](https://zenodo.org/records/22960306), September 25, 2026, Corollary 1.1; DOI [10.5281/zenodo.22960306](https://doi.org/10.5281/zenodo.22960306).
3. [Mathlib: Stirling numbers](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/Enumerative/Stirling.html).

The work presented here was prepared for publication on November 18, 2026. **Conjecture Killers** is a project title; it does not imply that this particular conjecture was open when investigated.
