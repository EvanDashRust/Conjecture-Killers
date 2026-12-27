# Restart · 27 December 2026

Use branch `research/erdos64-eastern-front`, based on main a9e8ad0. Keep changes under this directory. Inspect local changes and refresh the three research heads before continuing. The [summary](README.md) and [verification record](Verification.md) distinguish proof from testing.

First checkpoint establishes Alice's estimate. To improve it, set $t=h+w-J$, the number of highs that were assigned no component. The identity forces $2t\le9q-n$ and small $a,x,y$ near equality. On the other hand, a high assigned one whole component has at most two contacts elsewhere. A four-edge projection on unassigned highs can also use two length-two legs via an assigned center, if their private interiors are free. Two disjoint four-edge legs through a single assigned center can give a length-eight route. Count these on separate projections and verify disjointness in each. A mixed cycle with no length calculation is inadmissible.

Next work is to quantify the simultaneous restrictions, challenge the resulting constants, and expand the graph-level Lean proof. Neither the cubic case nor the unrestricted conjecture is closed.

The marked-triple argument gives $285/151$. Alternative approaches can also reuse the free $L_2$ vertices left after an interior packing of a path of order two modulo three. Check that no new star at a removed high consumes a vertex already used in the retained projection.

Next refinement uses the flexible-label theorem. Assign witnesses to all components after deleting the high vertices, including components meeting the zero layer. The two components of a double witness must be counted in the same group when the owner is internal to a route. Use cycle rank of the entire cubic subgraph to relate the group count to $b-a$.

The [whole-component proof](WholeComponents.md) gives the $15/8$ bound plus twice the cubic cycle rank. Two independent checks found no defect. The next refinement can change the coefficient of $g_i$ from 3/2 to 1 with extra eight-edge choices on a fully marked path. Keep the base count on all terminals distinct from the marks on free terminals.
