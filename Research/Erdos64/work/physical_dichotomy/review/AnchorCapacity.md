# Matching capacity with a fixed monochromatic edge

Let a cut of a finite graph have crossing graph T and monochromatic edges forming a matching M. Call their endpoints marked. For a vertex set B, let d be the number of marked vertices in B and b the number of crossing edges leaving B. The argument requires only that flipping B cannot improve the cut, as holds for every global maximum cut.

Fix e in M. Form a graph F on the marked sites of B after removing both endpoints of e wherever present. Its edges must include every pair that could actually be matched without producing the targeted simple circle with e. One may exclude forbidden pairs, sites already paired outside B, and pairs with an explicit witness using exactly e and the proposed pair together with crossing edges. If the target must lie inside a prescribed region U, those witnesses must lie in U.

If the target is absent, then

$$
2\mathbf 1_{e\subseteq B}+2\nu(F)\ \ge\ d-b .
$$

Indeed the number of monochromatic edges leaving B is at most b by the flip. Every marked site in B belongs to exactly one matching edge. Thus the internal matching covers at least d−b sites. Apart from the single contribution if e lies entirely inside B, all its edges form a matching in F. This argument includes the cases when exactly one or neither endpoint of e is in B.

## The recorded band

Use B and U from adversary_verification.json, with the private crossing paths from the genuine graph in completion_results.json. The theorem applies in any triangle-free host containing this literal labeled configuration with the stated marked sites and band boundary. It requires that e={20,23} belongs to M and that site 26 is paired outside B.

The marked sites in B are 20, 21, 22, 23, 24, 25, 26, 38 and 39. The four crossing edges leaving B are {13,14}, {26,27}, {38,9} and {39,19}. At least three monochromatic pairs must therefore lie entirely in B, including e. The remaining two pairs use sites among 21, 22, 24, 25, 38 and 39. Their color classes are {21,22,24,38} and {25,39}. The pair {21,22} would make a triangle with crossing neighbor 11. After excluding the three pairs in the table, every possible pair has both ends in {22,24,38}, which supports at most one edge of a matching. Thus some pair in the table occurs.

| Additional matching edge | Simple C16 in cyclic order, with final edge {20,23} |
|---|---|
| {21,24} | 23, 12, 25, 13, 3, 24, 21, 11, 1, 0, 38, 9, 19, 39, 10, 20 |
| {21,38} | 23, 12, 25, 13, 3, 24, 2, 1, 0, 10, 39, 19, 9, 38, 21, 20 |
| {25,39} | 23, 12, 2, 24, 3, 13, 25, 39, 19, 9, 38, 0, 1, 11, 21, 20 |

Each row has sixteen distinct vertices in U. For each row, direct adjacency checks against the stored crossing edges leave exactly the two indicated matching edges. Consequently the actual host contains a simple C16 in U with exactly two monochromatic edges, for every exterior satisfying the band and matching hypotheses.
