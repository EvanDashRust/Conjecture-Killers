# Trimming at bounded distance from selected incidences

Use the hypotheses and prices (1) of [the weighted turn charge](weighted_turn_charge.md). Suppose in addition that every vertex of the marked graph is within $t$ logical steps of a mark or a current link end, where $t\ge1$ is an integer. No upper bound on degrees is imposed. Then
\[
                                  m\le2100\,t z.                                \tag{1}
\]

Indeed use the notation of that proof inside a nonbridge block $U$ with links. Its marks $Z_U$ include every articulation. A path of at most $t$ steps from a site in $U$ to a mark or a link end can be stopped at the first articulation if it leaves $U$, also if the incident link at the last site belongs to another block. Thus the distance condition transfers into $U$.

Let $K$ be a nonbridge light block with just two exits $x,y$, and $g_K$ the number of $Z_U$ sites off the exits in $K$. By the weighted proof $g_K\ge1$. Every site in $K$ lies within $t$ steps **inside $K$** of one of the exits or one of these marks. Indeed nonexit sites have no incidences in $U$ outside $K$, so stop at the first exit. Choose a path from $x$ to $y$ minimizing the ordinary number of logical edges in $K$. Every subpath is shortest, so each radius-$t$ ball in $K$ covers at most $2t+1$ sites of this path, even when the degree of its center is unbounded. Hence for the minimum bare count,
\[
                 t_K\le (2t+1)(g_K+2)\le 3(2t+1)g_K .
\]
The charged interior marks are disjoint across the two-exit blocks of $U$. In place of (5) of the weighted proof we get $\sum_K t_K\le3(2t+1)z_U$, needing no short active witness. Thus
\[
                 m_U\le103z_U+63\sum_K t_K\le(378t+292) z_U .
\]
Summing with $\sum_U z_U\le3z$ and at most $2z$ further bridge links gives $m\le(1134t+878)z\le2100\,tz$.

## Local test with bounded logical turns

Suppose the links offer positive integer intervals of excess at least one, with minimum width $W$. Nonlinks offer either the single price one or two actual positive integers $d_e,b_e$ with $b_e\ge2d_e$, each at most $J$. Suppose all simple circuit choices avoid powers of two of size at least four. Assume every simple **nonlink path between link incidences** has at most $b$ logical edges, with only the trivial turn at coincident sites. For fixed $t,b,J$ and sufficiently large $W$ the conclusion is
\[
                                  m\le4200\,t z .                                \tag{2}
\]
No actual maximum outside these options is needed.

Price the nonlinks at $d_e$ (one for bare) by subdividing them into paths of those lengths. Every circuit test in this subdivision is legitimate, and each light turn is at most $bJ$ units. The [shallow-minor bound](wide_exterior.md#simple-shallow-minors-in-the-link-projection) uses only those prices and the turn bound. Apply [weighted shallow deletion](shallow_deletion.md) on the simple projection with multiplicity weights and loss $1/(10000t)$. This gives a bound on simple quotient path orders after deleting $j\le m/(10000t)$ links. All thresholds are fixed in terms of $t,b,J$, independently of the input orders. The hypothesis that $W$ is sufficiently large covers the finite required shallow depth, the [short quotient bound](short_quotient.md), and $W\ge J$. If all turn lengths are zero, no link lies on a circuit by the interval test. The bridge count then suffices directly.

Return to logical sites, marking surviving ends of deleted links. The neighborhood property transfers since every omitted incidence is marked, and any path to a deleted incidence stops at a mark. The [price step of the weighted proof](weighted_turn_charge.md#how-to-obtain-the-prices) gives the two additive tests in the remaining graph. For clarity, the lower test uses the subdivisions at $d_e$ for all circuits, including repeated visits. For the upper test take the intended logical turn paths maximizing the $b_e$ costs, starting with these very paths priced at $d_e$. On the lift of a simple quotient circuit change one nonlink at a time to its $b_e$. Each jump is at most $J<W+2$, below the distance between distinct bands for that link set. Thus even just the two choices suffice. The argument makes no mark or degree assumption on artificial subdivision vertices.

Now apply (1) with the additional marked sites. This gives
\[
                     m-j\le2100t(z+2j),\qquad
                     m\le2100tz+(4200t+1)j ,
\]
proving (2).

## A cheap initial neighborhood

In an $n$-site logical graph with chosen link set $F$, fix $\beta>0$. For some integer $1\le t\le T(\beta)$ the set $Y_t$ of sites at ordinary distance **exactly** $t$ from the ends of $F$ satisfies
\[
                                t|Y_t|\le\beta n .
\]
Indeed choose $T$ with $\sum_{i=1}^T 1/i>1/\beta$. The opposite strict inequalities would exceed the total number of sites. Components having no link can be omitted. Keep the induced graph through level $t$ and mark $Y_t$. It contains every link, and every lost incidence on the retained side occurs at a mark. The count here is of boundary **sites**, independent of the number of edges across that boundary.

In any further restriction that marks every surviving site losing an incidence, each site is still within $t$ steps of a surviving mark or surviving link end. Follow an initial shortest path to the link ends, stopping if a required edge or its final link has been omitted. This argument works through all edge deletions, all subgraphs used in local tests and all block projections above. No growth estimate for a radius-$t$ ball about the high sites is involved.
