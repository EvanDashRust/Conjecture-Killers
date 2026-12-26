# Pass 156 fifth addendum — thin exterior paths in a cubic host

The routing-coverage lemma gives an additional structural condition in the triangle-free **cubic** case (not asserted for arbitrary maximum degree).

Assume a true minimum counterexample is triangle-free and cubic, and contains disjoint modules from the verified L=3 or L=4 family, with all residual stubs saturated. Let X be the outside vertices with exactly one edge to a module root (thin vertices). Since their total degree is three, the graph induced on X has maximum degree two: each component is a path or a cycle, including isolated vertices. Other outside vertices with two or three module-root contacts are usable singleton blocks. Direct inter-module edges are also usable blocks.

## L=3 (verified 100-state family)

Choose a maximum matching in each thin component. For every selected edge vw, take the two-vertex routing block consisting of v,w and their two actual module-root contacts. The two roots are distinct: if both thin vertices met the same root, the edge vw and the two contacts would form a triangle, impossible in the stipulated triangle-free host. If they are distinct roots of the same module, the exact L=3 local menu condition would yield a forbidden dyadic cycle by the cost-three route. Thus in a hypothetical target-free host every selected thin block joins different modules.

The blocks are pairwise vertex-disjoint, and are disjoint from all usable singleton exterior vertices. They have virtual link length three. Cover all roots with direct edges, usable singleton blocks, or matched thin-vertex contacts. A root not covered by any block must have at least one contact to an unmatched thin vertex; each thin vertex has exactly one such contact. A maximum matching in a path or cycle leaves at most one unmatched vertex, and exactly one iff the component has odd order. Let o count the odd-order thin components. Then covered roots r'≥r−o, where r is the total number of distinct residual roots over the m modules.

For m≥2, if r−o≥6m−8 the coverage theorem yields a dyadic cycle. Hence a true minimum host of this type must satisfy

    o ≥ r−6m+9.

In particular all-even thin components, or fewer than nine odd components when r≥6m, cannot obstruct this routing.

## L=4 (verified four-state family)

For every nontrivial path or cycle component in the thin graph, partition its vertices into consecutive blocks of size two or three (every integer at least two is a sum of twos and threes). Each routing block has attachment distances at most two, so virtual costs at most four. Two different thin vertices within one block cannot share the same root: at distance one that makes a triangle, and at distance two it makes C4. Thus every block has two or three distinct roots. A route inside a block between different roots in the same module is prohibited by the L=4 menu condition. Different blocks are physically disjoint; the unused edges between them do not affect the lift.

This covers all thin vertices except isolated ones. Let i count isolated thin vertices. In the same way r'≥r−i and a true minimum host requires

    i ≥ r−6m+9.

These are explicit structural necessary conditions on the unresolved thin attachment network, conditional on the cubic triangle-free host and actual module supply. They do not establish that the thin components in a general minimum counterexample satisfy such a bound, nor solve Erdős #64.
