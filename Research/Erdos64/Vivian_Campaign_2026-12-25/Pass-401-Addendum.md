# Pass 401 addendum — adaptive ear tips and sharper tripod thinning

28 December 2026. An independent background review improves two support constants in [Pass 401](Pass-401.md), sections 3–4. These are finite geometric improvements, not a new interval closure.

## Adaptive ear tips

After the first distinct-owner thinning, let n be the count of original disjoint A-ears, each with one selected assigned leaf and a distinct owner on A. For each ear choose a tip not owned by any of these n ears if possible; otherwise both tips are owners and we can choose one differing from its own owner. Point to the ear owning that chosen tip, if any. The resulting directed graph has outdegree at most one and indegree at most one, by uniqueness of original tips; there are no loops.

If there is a directed cycle, redirect the choice at one of its vertices to the other original tip. That other owner is not in the cycle, since each cycle owner's site already occurs as its predecessor's original tip. In particular it cannot be the source itself. It has indegree zero because the alternate tip is unused and original tip sites are distinct. Its directed path cannot enter the old cycle (every cycle vertex has its one incoming arrow). The redirection creates no new cycle and breaks the chosen cycle. Repeat. The undirected underlying graph now consists of paths and isolated sites. Choose a larger bipartition class, retaining at least ceil(n/2) ears.

For every retained ear its chosen tip is either free or an owner of a discarded ear, distinct from its own owner. Truncate at its selected leaf toward that tip and prepend the true owner-leaf slot. The discarded tip need not avoid the other owners: it is absent from the actual adjusted path. Original open interiors are mutually disjoint and disjoint from A, and all retained endpoints are distinct. Actual slot expansions maintain this support disjointness.

Thus from e packed ears and at most k selected leaves per owner, the extraction now guarantees at least e/(2k) high-centered ears, with the usual integer ceilings, instead of e/(4k). The factor one-half may be sharp for a fixed assignment of owners (e.g., one ear with its own owner and the other ear's owner as its two tips cannot coexist with the other adjusted ear).

## Tripod supports

For n' mutually disjoint adjusted ears in Pass 401 §4, avoid adjacent tips and the bounded endpoint exclusions there. Extending each by two actual base-neighbor slots introduces at most 2n' added site incidences. Every site has at most one original endpoint occupancy and at most two added-neighbor occupancies. Thus the conflict graph has at most 2n' original-added conflict pairs and at most n' added-added conflict pairs; the total number of distinct conflict edges is at most 3n'. Its average degree is <=6. The elementary random-order independent-set bound sum 1/(degree+1) >= n'/7 gives a disjoint tripod family of size at least n'/7 (equivalently, use the greedy minimum-degree algorithm and the same bound by induction). This replaces the earlier maximum-degree bound n'/9.

The resulting selected middle arm is still one actual slot, not necessarily bare. The original punctured-base routing obstacle remains: pair passages cannot be extended by reusing their removed center.

## Controls

Run Pass401AddendumControl.js with Node and compare its JSON output to Pass401AddendumControl.json. Random distinct-owner tip assignments, explicit directed cycles with alternate destinations and disjoint final chosen endpoints are checked, as is greedily finding independent tripod supports at the edge-count bound. These are synthetic finite support controls, not Lean verification of the global graph comparison. The two improvements feed directly into the next assembly attempt; there is no claimed unrestricted ceiling.
