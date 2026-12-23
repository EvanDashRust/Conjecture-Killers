# Logarithmic loss even for multiple incidences

This strengthens [the weighted exit estimate](weighted_exit.md).
Retain the notation and all its hypotheses, including the physical
detour comparisons. Let z now count only sites off s,t of degree
below three **not adjacent to t**, and r those off s,t of degree
below three adjacent to t. Then
\[
            b\ge2d-8-6z-12\log_2(1+z+r+\nu).                \tag{5}
\]
Likewise for (3) there. No degree bound is assumed anywhere.

## Proof

The composition estimate (2) holds with \(z_0\) excluding
t-neighbors. Here the deletion of the two terminals from the block
is connected and their edge is absent. During pruning, every
t-neighbor remains either the site of a t-arm or inside a t-arm.
In detail, each starts with its own t-edge. If discarded it takes
its represented edge into a t-arm at the new attachment. An a-arm
cannot take an interior vertex with a t-edge. At termination no
interior of a physical private contact, rail or cell that the proof
charges contains a t-neighbor. All the t-arm ports are explicitly
allowed as boundary sites regardless of degree. In the first-step
calculations the trimmed unported branches have no such vertex.
The quantity \(C_t\) in that estimate (the debit for the two
arms) already allows the full cost of their interiors. In particular
these changes do not ask for extra incidences or interpret a doubled
terminal edge as two different neighbors.

Repeat the induction with \(m=1+z+r+\nu\). At m=1 the base
is unchanged. In trimming to the terminal block chain, a removed
component charged to a surviving internal attachment has no
t-neighbor, since its unique attachment is different from t.
A newly low site therefore uses an ordinary z unit, whether it
is now counted in z or in r. Existing internal neighbors of t
keep that edge. Thus both the ordinary total and the combined
total are controlled. Every internal prefix site has no t-edge
since such an edge ends the block chain at or before that site
or puts it inside the last block. For the disconnected deletion
branches the two totals still add over interiors. In the recursive
arm call each t-neighbor counted as r in its interior retains the
t-edge. The arm start has no degree requirement. Consequently all
the same summations work, including \(m_j+m_k\le m+1\) with the
new m and the linear charges involving ordinary losses only.
This proves (5).

## Proper exits

In the physical notation of (4) of the weighted exit estimate,
keep z as the **original** low-site count in W, off its root.
After merging the exterior and choosing one incidence per site,
any additional low site retains its chosen edge to t. There are
\(O(|Y|)\) such additional sites by the two-edge projection.
Using the same bound on \(\nu\), some specified final incidence
satisfies
\[
             B_e\ge2d_e-O(1+z+\log_2(1+|Y|)
                                      +\log_2\log_2(2L)).     \tag{6}
\]
In fact if \(|Y|<N\), the implied edge-count constants in both
projections can be taken as 2. The graph on Y at a fixed price
is dyadic-free and has fewer than N sites, so every nonempty
subgraph has a site of degree at most two. All other constants
in (5) are explicit. Neither (5) nor (6) prescribes the exit.

For example let P be a geodesic or any simple path in a
dyadic-free graph G with \(|G|\le N\) and z deficient sites.
Let W be a component outside P and take all its feet as Y.
Assume \(|P|\ge2\) and Y nonempty. The comparison for W plus
one new site has order below N. If b is the longest simple path
length between the ends of P in G, every proper passage between
different feet has length at most b, by using the prefix and
suffix of P. Therefore for **every** \(s\in W\) some particular
last incidence into P has maximum first-hit length at least twice
its minimum minus \(O(1+z+\log(2b))\). This allows an arbitrary
number of triangular contacts even on a geodesic. For this
application \(|Y|<N\) if N is finite, since W is nonempty.
