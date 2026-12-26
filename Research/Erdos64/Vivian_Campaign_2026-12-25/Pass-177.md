# Pass 177 — finite, order-reducing physical replacements independent of target cutoff

December 26, 2026 UTC. **A finite reduction library that does not send the one-defect minimum to infinity.** This responds to the exact remaining finite issue in Mabel's [latest return-gap handoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/2e2a51c8950e2081dc7f2da8351a042739b52501/Research/Erdos64/work/astra63/ReturnGapHandoff.md). It does not resolve the unrestricted conjecture. The earlier bounded-width campaign remains separate.

## Universal raw-profile replacement

Let P be a physical simple fragment with labelled cut stubs, all internal degrees counting stubs at least three, and no dyadic cycle. For every matching M of some of its stubs let V_P(M) be the **exact unrestricted** total edge-length set of pairwise vertex-disjoint simple paths with those end pairs, allowing a zero-length path at one physical root. A replacement Q is a simple internally dyadic-free fragment with the same stub labels, full degree counting stubs at least three, such that after relabelling:

- The endpoint partition of Q is no coarser than P (no distinct old roots merged).
- V_Q(M) is contained in V_P(M) for **every** matching M, not merely target-complement or saturated masks.
- Q has strictly fewer vertices than P, or the same vertex count and strictly fewer internal edges.

If P occurs in a dyadic-free simple completed graph, replacing it by Q keeps the graph simple (no newly merged roots, same crossing incidences) and cannot introduce any dyadic cycle. A new crossing cycle determines a disjoint internal path family of matching M and total price in V_Q(M); choose the original P family at the **same** price, with the actual exterior portions and crossing edges fixed. The alternating matching is still a single simple cycle, since all the path families are vertex-disjoint on each side. A cycle wholly inside Q is excluded, and one wholly outside was already present. Outside degrees are unchanged, Q has full minimum degree, so a minimum-order, then minimum-edge, one-defect counterexample cannot contain P with this boundary incidence. The strict lexicographic comparison uses no asymptotic assumptions or effective comparison threshold. Unlike the prior context dominance, exact price containment protects **all** powers, including powers larger than the fragment itself and arbitrarily large exterior returns. It is a local reduction condition, not an assertion that such a fragment occurs in every hypothetical counterexample.

## Finite discovery and literal verification

Scanned all 53,221 existing general width-six physical representatives, now ordered by (physical vertex count, internal edge count), and used **raw V instead of target-complement signatures** in the packed exact relabelling index. The maximum physical order in this bank is 20, so the existing 32-bit raw masks cover all possible internal path-family lengths (the components are disjoint, total path edges at most n−1). All candidates at the same cost were queried before insertion, enforcing strict improvement. Found 87 explicit six-stub replacements: 26 strictly reduce vertex count, 61 preserve order and reduce internal edge count. All 87 original fragments have no internal high-high edge, so none is excluded merely by the elementary edge-minimality test; none of the original fragments is entirely cubic. This bank was collected with target-aware saturation, so it is not an exhaustive universe of raw profiles or all small physical fragments.

Reconstructed actual edge sets and boundary roots from parent trees for every involved fragment (160 distinct physical graphs, maximum order 19). An independent literal DFS recomputed every simple boundary-to-boundary path (138,836 distinct vertex-support/path records), all disjoint matching families (338,902 complete family tests), and all target-cycle exclusions (17,286 closed simple cycle traversals). Every raw mask matched; every physical degree and root partition matched; every exact raw inclusion and strict cost improvement was verified. A second standalone verifier works from just the physical witness graphs, without the port grammar or indexed dominance, and reproduces these counts and all 87 comparisons.

### Smallest explicit reduction (old ID 631, replacement ID 1355)

Old ten-vertex fragment, internal edges:

    0–2, 1–2, 3–4, 0–3, 2–3, 5–7, 6–7,
    8–9, 5–8, 5–9, 4–8, 0–9, 3–7

Stub roots in label order: **[8,4,1,1,6,6]**. Full degrees: [3,3,3,4,3,3,3,3,4,3]. Replace by a nine-vertex fragment:

    0–2, 0–3, 1–2, 0–4, 2–4, 5–7,
    5–8, 6–7, 1–6, 4–5, 4–7

Stub roots: **[1,6,8,8,3,3]**, matching the old label order, full degrees [3,3,3,3,4,3,3,3,3]. The partitions agree; all raw matching-length masks in the replacement are contained in the original. One vertex and two internal edges are saved, while retaining every boundary incidence. This is a finite forbidden configuration in any least one-defect counterexample, with no bound on outside cycle lengths. The supplied graph library includes this and all other examples, with exact maps.

## Replay

- [RawFiniteReplacementCertificates.json](RawFiniteReplacementCertificates.json): 160 physical fragments with labelled roots, full edge lists, raw masks and 87 explicit strict maps.
- [RawFiniteReplacementVerifier.js](RawFiniteReplacementVerifier.js): self-contained independent literal verifier, default reads the certificate file; no external dependencies.
- [RawFiniteReplacementScan.js](RawFiniteReplacementScan.js): full reconstruction and order-sorted raw scan of the archived 53,221-state bank; uses the prior delta chain and writes independent physical certificates.
- [RawFiniteReplacementResults.json](RawFiniteReplacementResults.json): exact scan and literal verification counts.

Next: determine whether some six-port reducible pattern must occur in an actual least genuine-defect (possibly high-degree) graph, or whether new exact reductions capture cubic configurations. The 87 explicit reductions are a finite useful obstruction catalogue, not a proof of unavoidable occurrence. No unrestricted or Lean-certified result.
