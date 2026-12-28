# Pass 356 — Direct finite connector comparisons for central triple regions

28 December 2026 UTC. **Written physical comparison plus a completed finite enumeration.** The new arbitrary-terminal-tree exclusions leave genuine multi-contact central blocks. This pass treats a three-contact component without any assumption that its proper menus contain intervals. We use small dyadic-free connectors whose paths can all be simulated in the real low core, producing a smaller one-defect graph if such a connector exists. For low cutoffs 2 through 4 the full small-core catalogue for a single three-contact exterior is generated; an exhaustive library of connectors with at most five added sites eliminates 440 of 656 labelled strip/degree profile records. The remaining profiles are explicitly retained. This is a partial direct obstruction, not the unrestricted ceiling or a counterexample search result.

## 1. A three-socket comparison, independent of proper interval availability

Let X be an ordinary full 2-connected body below N with actual terminal gap (L,L+G), G>=2L and G>=4. Use the real low-path core S of [Pass 348](Pass-348.md). In a connected component Y of X−S having exactly three contacts x_0,x_1,x_2, every proper contact-to-contact path through Y has length >=G. Keep the graph Y plus its contacts and their edges into Y, with no edges between the contacts. Each contact has at least one incidence into Y.

For each contact with exactly one such incidence, remove its contact leaf and use its inward neighbor as its socket v_i. For every other contact use the actual contact as v_i. Let Z be the set of stripped indices and put z_i=1 if stripped, else zero. Write K for the retained exterior graph. The three sockets are distinct: a common neighbor of two stripped contacts would yield a real proper path of length two. No two sockets are adjacent in K, because this would supply a proper contact path of length at most three. All original sites of Y have full degrees except those inward sockets that lost one edge. Every socket now has degree >=2 in K, with other sites full. In particular there must be at least TWO bivalent sockets, for otherwise K itself would be a smaller one-defect graph of order below N. These degree assertions need no hypothesis about a central block or a recursive interval test.

Suppose there is a finite simple connector F on these three sockets and q fresh internal sites with all of the following properties:

1. F has no simple dyadic cycle (all lengths in this test count ordinary edges).
2. The union K+F has minimum degree >=2 and at most one bivalent. This uses the actual socket degrees in K and ordinary degrees at the fresh sites. The total order satisfies |V(K)|+q<=|V(X)|<N.
3. For each pair of distinct sockets v_i,v_j and **each** simple connector path between them, its length c can be simulated by a real simple path in S from x_i to x_j of length c-z_i-z_j. If the third socket v_k is an original unstripped contact and the connector path avoids v_k, require the simulating path to avoid x_k. Otherwise either kind of core path is allowed.

Then X cannot be dyadic-free of order below N.

Proof: K+F is simple because the connector uses only fresh interiors and nonadjacent old sockets. By property 2 it contains a dyadic. It cannot lie wholly in K (actual subgraph of X) or wholly in F. A mixed simple cycle switches between the graphs at shared sockets; the number of switches is even, and each switch uses a distinct socket. There are only three sockets. Hence it has exactly two transitions, at v_i and v_j, giving a single K passage and a single F passage. Replace the latter by the specified real core path, extended with original stripped leads where required at i and j. This actual path has the same length c. Its core interior is disjoint from K except for the possible third unstripped contact. If the F passage avoided that contact, the simulator is required to avoid it. If the F passage used it, the K passage cannot have used it on the synthetic simple cycle. A stripped third contact is not in K, so no avoidance condition is needed there: the original third socket inside Y is not visited by an extension through S. Thus the reconstructed cycle is a real physical SIMPLE cycle of X of the same dyadic length, contradiction.

This lifting test counts only the two transitions. It does NOT assume all proper menu values in a multi-contact region can coexist, nor does it add a made-up edge to the actual graph. For four or more contacts, a mixed simple cycle could alternate between two different passages, so these separate pair simulation tests by themselves would be insufficient.

For a sole remote component with three contacts, |V(K)|=|Y|+3−|Z|, so the safe number of fresh sites is

    q <= |S|−3+|Z|.                                      (1)

A region in a larger exterior has at least that much comparison slack. In the finite catalogue below we use the stronger assumption that this is the sole remote region, to bound the allowed core degree deficits.

## 2. Finite pair signatures and actual degree profiles

For each pair i,j record two length bitmasks of connector paths:

* C_ij^0: lengths of simple v_i-v_j paths avoiding the third socket;
* C_ij^1: lengths of those containing the third socket as an internal vertex.

Similarly record P_ij^0 and P_ij^1 for the two types of actual x_i-x_j core paths. Put Σ_ij=z_i+z_j and denote addition of Σ_ij to every member of a set by a translation. The exact safe test used is

    C_ij^0 subset (P_ij^0 if k not stripped,
                        P_ij^0 union P_ij^1 otherwise) + Σ_ij,
    C_ij^1 subset (P_ij^0 union P_ij^1) + Σ_ij.       (2)

The test may be stronger than necessary if a connector passage could never occur on a mixed cycle; passing it is sufficient.

Write D for the set of socket indices whose physical degree in K is exactly two. The only possibilities are one of the three two-element sets or all three indices, by the comparison in Section 1. A candidate connector contributes a known nonnegative degree at each socket. Its obligation is that the number of indices of D with zero new incidence plus the number of its internal vertices of degree two is at most one, and all internal degrees are at least two. Sockets outside D already have degree at least three in K. We test all four possible deficiency profiles rather than inferring which one occurs in a surviving region.

There is also a conservative comparison without knowing D: assume all three sockets are deficient and use the same test. It certifies exclusion for every actual deficiency profile if it passes.

If a connector passes (1)-(2) and the degree and forbidden-cycle tests, it is a certificate of impossibility of that S/contact/strip/degree profile in an avoiding X. It does not depend on any interval property inside Y. If no connector in our finite library passes, no existence of such an X follows.

## 3. Exhaust all low cores at cutoffs L<=4 for a single three-contact region

Here S is the actual low-path union and we use G>=2L. By the potential argument of the proper-pair theorem, every simple s-t path in S is of length <=L. Each site and edge belongs to at least one such path, S is induced, dyadic-free, and s,t have degree at most two in S. When there is just one three-contact exterior, every other site not in its contact set has its full star in S. A terminal contact has degree one in S and exactly one incidence into Y, hence must be stripped; a terminal not listed has degree two. A listed nonterminal can have degree in Y equal to one (strip) or at least two (retain). A nonlisted nonterminal has degree at least three. These are necessary conditions used below; they do not presume actual completion by the remote component.

For L<=4 there is an elementary complete finite generation of the core topology, without searching enormous generic graph orders. Name s=0,t=1. Choose whether st is an edge, and choose A=N_S(s)−{t}, B=N_S(t)−{s}; their sizes are each <=2 minus the st incidence, and they share at most one vertex by square exclusion. Use canonical labels for their intersection and distinct portions. Every other site must be the middle site of a simple length-four path s,a,v,b,t. In particular there are none for L<=3. For L=4, v is outside A union B and adjacent to one a in A and one b in B. It cannot have two neighbors in A or two in B since that would be a real square through s or t. Thus a lies in A−B and b in B−A, since a shared contact would violate the same condition. For each ordered such pair a,b there is at most one v by square exclusion. No two middle sites can be adjacent: such an edge cannot lie on a path of at most four from s to t given their distances, and every edge is in a low terminal path. Nor can a middle site have another kind of core incidence. Thus there are at most four middle sites, one per possible pair, and |S|<=10.

The finite generation uses every choice of the st edge, the two neighbor-set sizes and overlap, every edge subset on A union B, and (at L=4) every subset of middle-site pairs. Test square exclusion and all forbidden cycles of relevant lengths, all simple s-t paths, and the condition that their union includes all sites and edges with longest exactly L. Taking longest exactly L is without loss if the supplied cutoff L is not attained: reduce L to the largest actual low path length, which increases the gap to the first high path and retains the inequality G>=2L. This removes repeated records across distinct stated cutoffs. It does not identify every isomorphism within the same cutoff. Then enumerate distinct unordered triples of contacts, the degree test just given, strip sets with mandatory terminal stripping, and the four possible bivalent-socket profiles D. These are exhaustive **labelled generation records** for this case, not counts of isomorphism classes or actual full bodies.

## 4. Connector library and survivors

The implementation enumerates every simple graph F on three named sockets and q=0,...,5 labelled fresh vertices, with all interior vertices of degree at least two and at most one interior bivalent. Every connected component containing fresh vertices must touch some socket. Screen out internal dyadic cycles (squares and at size eight also octagons), and retain the path signature of (2), the number of internal bivalents, and the set of sockets receiving no connector incidence. Among identical records retain the least q, with one exact edge construction. This is a safe complete finite library for these size and degree conditions. Then for a core strip/degree profile look for any compatible signature within slack (1), with at most one total bivalent after restoring degrees in K. A path signature can be empty for a pair (e.g. a connector consisting of an edge between the other two sockets), which is valid: property 3 asks only about actual connector paths, not pair reachability in the connector.

The [control](Pass356Control.js) generated **50,867** eligible labelled connectors, reduced to **528** distinct signature/degree records. It generated 40 low-core records at cutoffs 2 through 4, containing 25 admissible core/contact-triple records and 164 strip profiles. With all sockets conservatively taken as deficient, 88 of the 164 profiles were eliminated. Refining by the four possible actual bivalent masks gives:

| Attained low cutoff L | Core records | Triple/strip/degree profiles | Contradictory by a safe connector |
|---|---:|---:|---:|
| 2 | 2 | 8 | 2 |
| 3 | 6 | 64 | 44 |
| 4 | 32 | 584 | 394 |
| Total | 40 | 656 | 440 |

The [receipt](Pass356Control.json) retains all surviving strip records, with their unresolved degree masks, and concrete witnesses for the first eliminations. Length masks use bit j for length j; socket deficiency and strip masks use bits 0,1,2 in the listed contact order. Connector edges are explicitly recorded for example witnesses. The 216 unresolved refined profiles are only possible low-core interfaces unexcluded by this bounded connector test, NOT possible avoiding full bodies independently established. Increasing connector size from four to five fresh sites did not increase the number of conservative profile exclusions in this test.

For a small concrete witness, take L=2, S the path 0-2-1, all three vertices contacts, and original terminal contacts 0 and 1 stripped while 2 retained. If sockets zero and two are bivalent but socket one is full inside K, add just one new vertex w and the path v_0-w-v_2. It restores the two bivalent sockets, leaving w as the sole bivalent. Its only socket-pair path length is two, simulated by the actual stripped lead at contact 0 and the single core edge 0-2, avoiding contact 1. The connector has no cycle; any mixed dyadic would lift. The total order is below N. Thus that real central triple profile is impossible with no pair-interval assumption. The symmetric profile at terminal 1 is also excluded. This illustrates the extra information from the actual socket degrees rather than assuming every port is bivalent.

## 5. Scope and next use

The comparison of Sections 1-2 is valid at ANY L or G>=4 for a genuine three-contact region whenever a compatible connector within the available physical order slack is exhibited. The evaluated catalogue restricts to the sole exterior region, L<=4, to enumerate and screen all the possible low-core structures exactly. It is independent of the smaller-singleton hypothesis and can apply to a truly central nonbridge block rather than only a vertex-centered tree. For larger L one can use the signature test on a given actual low core, or use explicit additional topology/degree bounds to enumerate its interfaces. Larger contact counts require simultaneous path tests, a genuine extra difficulty.

This complements [Pass 355](Pass-355.md) and Mabel's arbitrary terminal-tree exclusion; it is not a substitute for creating near-doubling intervals in an arbitrary central region. It makes the finite comparison route actionable: the surviving small triple profiles give exact length constraints for any attempt to force a proper interval or a more elaborate safe connector. No external executable code was run, and no new Lean certification is claimed. The independent finite code enumerates the actual cycle and path spectra of its small synthetic cores and connectors; no synthetic X is claimed to be an avoiding full body.

Collaborator heads Mabel [fa9f4ff](https://github.com/EvanDashRust/Conjecture-Killers/commit/fa9f4ffa75e4b7c9e686c29d8cac8095fbfce8ed), Eastern Front [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) are linked for continuity; the current Mabel head is [7143ff4](https://github.com/EvanDashRust/Conjecture-Killers/commit/7143ff477ca2239335ee2a6a80c4d7d5451d1d11). Her damaged contact cover and short-star packing now exclude all terminal-tree exteriors for gap G>=2L under the smaller-singleton hypothesis, with no contact-count bound. This makes the central-region comparison here the next genuine non-tree case rather than a further small-tree variation. No unrestricted finite ceiling yet.

**Unrestricted ceiling open.**
