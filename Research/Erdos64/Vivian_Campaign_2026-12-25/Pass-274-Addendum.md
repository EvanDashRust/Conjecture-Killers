# Pass 274 addendum — new arbitrary-degree Hamiltonian order-32 row

**Status: closed in this one row; general M>=33 not established.**

Following the two independently reproduced rows of Clarence's [M32 certificate](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence/M32_cert), I extended the independently authored chord-only search to the next untested Hamiltonian row **b=31, max_n=32**. The result is:

    nodes=648580 leaves=360540 chords=648579 max_depth=12
    chord_tests=151876853 path_states=2436781650 result=CLOSED.

No surviving completion. This excludes a hypothetical order-32 arbitrary-degree least two-defect edge-minimum with an s,t Hamiltonian path (length 31). It does not exclude order-32 graphs with shorter longest terminal paths, so the full arbitrary-degree bound remains M>=32 until those other buckets close.

The [separate source](Lean274/Hamilton32Experimental.cpp) is the independent direct chord recursion from Pass 274, extended to n=32 and checking old simple paths of lengths 3,7,15,31 before adding each chord, which is equivalent to excluding all newly formed dyadic cycles at this order. All 32 vertices lie on the specified starting s,t path. The search enforces only the monotone edge-minimal-M conditions (two nonadjacent bivalent poles, pole neighbors cubic when completed, no adjacent high vertices) and rejects a branch when some deficient site has no available chord. A completed graph would have been reported. There is no arbitrary degree cap away from these monotone conditions.

For the length-31 path test, a safe additional pruning step applies if the number of remaining path edges equals the number of unvisited vertices: all must be visited. In the induced graph on the current endpoint and the unused vertices, an unused site of degree zero makes completion impossible; at most one unused site can have degree one, and if there is such a site it must be the terminal endpoint, hence must still be a candidate. This cannot remove a legitimate Hamiltonian path. No pruning based on approximate path lengths or a hidden graph-isomorphism hash is used. The path search is otherwise the same direct physical simple-path enumeration as in the two rows already matched to Clarence.

[Exact receipt](Lean274/Hamilton32Experimental.log), [checksums](Lean274/Hamilton32-SHA256SUMS). Build and run:

~~~sh
g++ -O3 -std=c++20 -DCAP_ORDER=32 Hamilton32Experimental.cpp -o chord32
./chord32
~~~

The 125-second deadline was not reached. This is a new finite row, not a rerun of collaborator code. The unrestricted conjecture remains open.
