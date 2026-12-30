# Pass 541 addendum — Sparse exterior returns must have highly overlapping spans

30 December 2026 UTC. This is an aggregation of the actual common-return theorem in [Pass 541](Pass-541.md). The key change is to use each return resource's own contact span, rather than the span of the whole top rail.

Let the true midpoint axis of the regular switch-bank boundaries have length L=O(M). Its lower-price axis determines the phase used in the common-return proof. Take exterior tree resources T_i whose interiors and edges miss the entire bank, with regular boundary leaves assigned uniquely to the resource even if resources have other shared contacts. Let n_i be the number of assigned leaves, H_i>=1 their maximum tree return length, and I_i the closed interval in midpoint coordinates from their first to last assigned bank boundary. Write l_i=|I_i| for its length. Empty resources can be omitted. Singleton intervals have length zero and no pair tests. From Pass 541 §3 in each resource's local window we have

    n_i <= C_A (l_i+1)^(1-alpha) (H_i+1)^alpha,             (1)

including the trivial singleton/large-radius cases (enlarge C_A). The proof used only the pair's true tree path and independent switches between the endpoints, so the fixed exponent alpha>0 is uniform across all these local windows. Summing and applying Holder with conjugate exponents 1/(1-alpha), 1/alpha gives

    sum_i n_i <= C_A (sum_i(l_i+1))^(1-alpha)
                              (sum_i(H_i+1))^alpha.          (2)

In particular if the return resources serve at least delta M distinct regular leaves and their summed radius invoice Z=sum_i(H_i+1) is o(M), then

    sum_i(l_i+1) >= c_A,delta M (M/Z)^(alpha/(1-alpha)).      (3)

The number of resources is at most Z. Since L<=C M, there is a cut between actual bank positions crossed by Omega((M/Z)^(alpha/(1-alpha))) different *resource spans*. Indeed sum l_i is the integral of the number of overlapping open intervals over the reference axis. Discard singleton intervals; for integer positions the maximizing cut can be taken in one of the unit gaps. At most endpoints, not interiors, are lost by taking the cut in an open unit gap.

Equivalently if the span intervals have bounded overlap multiplicity, then a linear bank of served contacts must carry **linear total return radius**, not just a polynomial lower bound on the number of distinct hubs. This applies in particular to resources whose used intervals are nonoverlapping, and to any bounded union of nonoverlapping interval families. The same aggregation can be made after sparse breaks in the bank by restricting each resource to its assigned leaves in each surviving run and paying H_i for each run in which it is used. It is the sum of these *resource-run* radii which matters; one must not replace them by a single radius when the pairwise cycle construction would cross a deleted bank segment.

If the exterior trees have disjoint interiors (and the selected tips remain distinct), the cut in (3) supplies that many simultaneous private crossing paths of length at most their respective H_i, by choosing one assigned leaf on each side from each spanning resource. A single exterior resource with many tips is counted only once. Shared trees without interior disjointness give only individual return options, not a simultaneous crossing family. No claim that the resulting new crossing paths have a unit or power switch follows from this aggregation.

This closes a specific loss of information in the previous hub bound: forcing all the linear contacts into a few short-return resources cannot be hidden merely by redistributing their spans. Either their total radii are large, or their true bank intervals have high crossing depth at a common cut. The next issue is to exploit the latter using real private linkages, or to force such exterior resources from the arbitrary-degree logical minimum. It is not an elimination of the unrestricted counterexample.

[Finite synthetic Holder and interval-depth controls](Pass-541-addendum-controls.js) and [receipt](Pass-541-addendum-controls.txt).
