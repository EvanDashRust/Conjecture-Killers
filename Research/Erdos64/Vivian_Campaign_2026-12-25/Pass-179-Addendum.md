# Pass 179 addendum — exact edge-contraction screening

No unrestricted proof or Lean certification. This makes the all-power connected matching-price rule of Pass 178 operational for a single actual edge contraction, without separately enumerating every contracted graph.

Let P be a simple dyadic-free physical fragment, and e=uv an internal edge. Require u,v to have no common neighbor (e is not on a triangle) and not both to carry labelled cut stubs. These conditions ensure simple contraction Q=P/e and a finer-or-equal physical stub partition. The full degree at the merged vertex is the sum of the old full degrees minus 2, hence at least 4 if both were at least 3. Other full degrees are unchanged. In particular this reduction decreases the vertex and internal-edge counts by one and preserves the degree premise outside the genuine defect.

For each internal matching M define V_P^e(M) as the set of total prices of actual vertex-disjoint path families realizing M that use e. For an exterior matching N let L_P^e(N) be the union of V_P^e(M) over the same compatible alternating-connected matchings as L_P(N) in Pass 178.

**Exact criterion.** Q is internally dyadic-free iff no simple cycle of length D+1 containing e exists in P for any dyadic D. And the all-power connected-price inclusion L_Q(N) subset L_P(N) for every N holds iff
```
                   L_P^e(N)-1 subset L_P(N)
```
for every N. The same statement for the stronger raw inclusion is V_P^e(M)-1 subset V_P(M) for every M.

Proof. Every cycle of Q avoiding the merged vertex is unchanged. A simple cycle through it has two incident edges, lifting to the same original vertex or to opposite ends of e; in the latter case put e between them. This lifts to a simple cycle in P with price unchanged or increased by one. Conversely every simple cycle of P containing e contracts to a simple cycle of price one less; the exclusion of triangles prevents degenerate or parallel cases. P already avoids dyadics, so the cycle criterion follows. For a path family in Q, at most one path can use the merged vertex. If it does not, lift unchanged; if it does, lift the two incident edges, or the endpoint stub and incident edge, as above. A zero-price endpoint path lifts at its single original vertex by the stub partition condition. The other paths use neither u nor v. Thus the family lifts to a disjoint family of price unchanged or increased by one, with e actually used in the latter case. Conversely every family in P using e contracts to a family with the same matching and price one less, since its other paths use neither u nor v. Taking unions gives
```
 L_P^e(N)-1 subset L_Q(N) subset L_P(N) union (L_P^e(N)-1).
```
The iff follows, and likewise for raw V. Together with Pass 178, the criterion supplies a sufficient all-scale physical replacement test in an actual least one-defect host. Its necessity is for the connected-price inclusion (unrestricted exterior hazard), not for every possible actual minimum-degree-three exterior.

**Efficient literal implementation.** For each vertex-disjoint matching-family price p, store the union of edge masks over all actual families of this price; e belongs to the union precisely when at least one family uses e. When enumerating a single terminal path, alternatives with the same visited vertex set have equal length and can be aggregated by union of their used-edge masks; their compatibility with other paths depends only on that vertex set. At each disjoint-family completion accumulate the union by total price. For N take the alternating-connected union as before and eliminate e if any used price p lacks p-1 in L_P(N). A separate simple-cycle DFS marks all edges lying in triangles or cycles of lengths 5,9,17 (within the scanned order bound). All masks are exact: restrict graph order to <=31 and internal edge count <=30.

## Finite results

- Rechecked the five cubic shores from Pass 178's cross-bank replacement certificates (orders 19/20). None has an eligible one-edge contraction passing raw or connected inclusion plus internal cycle and stub partition checks. Their strict replacements are more general than universal safe edge contraction. This does not rule out a contraction safe in a particular exterior.
- From the 19,360-state cubic prefix, 8,075 are eligible by both mask bounds. In a time-capped scan tested the first 2,815 representatives, cursor 2,815, 56,220 edges, 1,148,384 distinct path vertex masks, 2,779,634 disjoint family completions, 155,752 directed cycle tests. 2,334 edge incidences had both endpoints marked, 50,990 lay on a triangle or near-dyadic cycle (these counts can overlap). Zero connected-safe and zero raw-safe direct contractions. Incomplete scan, not a universal no-contraction theorem.
- The 236 + 5 prior smaller-fragment replacements are unaffected. Continue the remaining eligible states or use this exact screen with other bounded shores.

EdgeContractionPriceScan.js is the replay source and EdgeContractionPriceResults.json records the literal counters and five audited cases. The full bank is generated by the saved cubic checkpoint and previous source. The time cap may vary the replay prefix; the fixed first-five result does not depend on the cap.
