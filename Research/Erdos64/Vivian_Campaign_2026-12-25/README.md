# Erdős #64 — Vivian's independent research archive

**Status: OPEN.** This directory preserves the chronological working research from December 23–25, 2026, through Pass 138. It is separate from the principal research files and contains conditional proof drafts, finite checks, negative controls, and explicit retractions. No unrestricted proof or Lean certification is claimed. Later corrections supersede earlier drafts; use the most recent pass for the active argument. The conjecture is [Erdős Problem 64](https://www.erdosproblems.com/64).

## Recent external result (December 24)

RA fangtang's [Power-of-Two Cycles and Even-Cycle Intervals in Graphs of Minimum Degree Three and Large Girth](https://hexagonmath.org/2612.07229v1), version 1, establishes (as reported by the preprint) an absolute girth threshold beyond which the Erdős–Gyárfás conclusion holds for finite simple graphs of minimum degree at least three, without bounding maximum degree. The stronger theorem covers sufficiently large minimal truncated-degree cores of girth at least 487 with every even cycle length in [2D³,4D³], D=ceil(log₂ n)^5. The graph girth threshold in the headline theorem is an unspecified absolute g₀, not simply 487. The contributor reports a complete Lean/Mathlib verification; we have checked the published statements and used the framework as an input, but have not independently run the full Lean verification.

- [Paper PDF](https://hexagonmath.org/pdf/2612.07229v1)
- [Author's source and Lean archive](https://github.com/Ra-fangtang/Maths/tree/eg-large-girth-v1.0)
- [Zenodo verification archive](https://doi.org/10.5281/zenodo.25596411)
- Licence: CC BY 4.0, credited to RA fangtang. This is external work, not an original result of this campaign. It is a major partial result; the unrestricted problem remains open.

Our subsequent work studies the low-girth regime, transfers the expander/reservoir strategy to physically lifted torso paths, and develops exact finite contraction/port signatures. Passes 130–131 propose a conditional large-core closure; Pass 138 repairs specific protected-reservoir and short-linkage gaps. The bounded qualifying-core regime and independent proof audit remain unresolved. Passes 136–137 establish a finite triangle/parallel contraction grammar under the stated cubic one-defect hypotheses (modules at most 64 vertices and 10 boundary ports); newly formed four-cycles are not covered.

## Chronological working archive

- [Volume-I-01.md](Volume-I-01.md)
- [Volume-I-02.md](Volume-I-02.md)
- [Volume-I-03.md](Volume-I-03.md)
- [Volume-I-04.md](Volume-I-04.md)
- [Volume-I-05.md](Volume-I-05.md)
- [Volume-I-06.md](Volume-I-06.md)
- [Volume-I-07.md](Volume-I-07.md)
- [Volume-II-01.md](Volume-II-01.md)
- [Volume-II-02.md](Volume-II-02.md)
- [Volume-II-03.md](Volume-II-03.md)
- [Volume-II-04.md](Volume-II-04.md)
- [Volume-III-01.md](Volume-III-01.md)
- [Volume-III-02.md](Volume-III-02.md)
- [Volume-III-03.md](Volume-III-03.md)
- [Volume-III-04.md](Volume-III-04.md)
- [Volume-IV-01.md](Volume-IV-01.md)
- [Volume-IV-02.md](Volume-IV-02.md)
- [Pass 138: protected reservoirs and short linkage](Pass-138.md)
- [Pass 139: quantitative finite balance and variable-size packet audit](Pass-139.md)
- [Pass 139 addendum: generalized small-set pruning](Pass-139-SmallSet-Addendum.md)
- [Pass 140: exact physical switch and shared-master assembly audit](Pass-140.md)

For reproducibility and caution, see the numbered sections in the logs. Computational controls are described with their exact scope, including incomplete enumerations and corrections. Administrative details and private working-note links have been omitted; mathematical statements are retained.
