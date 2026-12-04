# Replaying the two-defect detour equivalence

The full Erdős–Gyárfás conjecture is equivalent to the following assertion. In a finite simple graph, let distinct reachable vertices $s,t$ have degree two, with all other vertices of degree at least three. If the graph has no simple cycle of length $2^k$ for $k\ge2$, some simple $s$–$t$ path has more than twice their graph distance in edges. This equivalence was published on December 1, 2026. Both propositions remain open. [Journal article](https://isitsolved.com/journal/2612.00582/a-lean-formalization-of-iis-2611-00573-and-a-path-length) · [Published Lean receipt](https://isitsolved.com/lean/receipts/ef4ddc55622c)

The article already gives both constructions. Copies of a two-terminal graph with path lengths in $[m,M]$, where $1\le m\le M\le 2m$, can be joined in a ring to make a counterexample. Conversely, gluing a triangle to a vertex of any counterexample makes two adjacent degree-two terminals. Their shortest and longest simple paths have one and two edges. The shared triangle vertex is a cut vertex. Restricting the second proposition to graphs with a 2-connected cap requires an additional proof.

## What the adapter compares

`CompareTarget.lean` gives the type of the pinned desk declaration its own Lean name. The replay script checks the type text, including all its binders, against the upstream file after verifying its SHA-256. Under the journal's Lean 4.27.0 and Mathlib revision `a3a10db0e9d66acbebf76c5e6a135066525ac900`, `target_eq` proves by reflexivity that this proposition equals the journal's `erdos64Statement`. The adapter uses the published equivalence directly. It does not reference the upstream conjecture as a proof. The upstream project pins Lean 4.33.1 and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. The comparison recompiles the exact type text in the journal environment. [Pinned official declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/64.lean) · [Live desk brief](https://lefttosolve.com/p/Erdos64.erdos_64/agent.txt)

## Reproduction

With Python 3, Git, Elan, and network access, run the following from this folder. Choose a new directory outside the research checkout for the downloaded packages and build products.

```sh
python replay.py /path/to/temporary/project
```

The script verifies the archive hash, extracts the Lean sources and lockfiles, requests the relevant Mathlib cache, builds the four journal targets, and checks the transitive axioms for the fifteen published declarations and the adapter. Reusing the directory requires that the extracted project sources and manifests still match their original bytes.

## Local results on December 4, 2026

All sixteen project modules built from the downloaded source. All fifteen declarations in the journal audit and both adapter declarations report exactly `propext`, `Classical.choice`, and `Quot.sound`. The target comparison is a reflexivity proof. Lean's dependency report includes the constants in the propositions being compared. [Local verification transcript](verification.log)

Rerunning the archive's separate `check_gluing.py` reproduced 21,904 labeled graph joins on ordered pairs of small graphs and 125,750 integer windows through shortest length 500. The article's exhaustive graph census through order 17 was outside this replay.
