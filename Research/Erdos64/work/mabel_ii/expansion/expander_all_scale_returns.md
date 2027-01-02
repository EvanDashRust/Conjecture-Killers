# A short physical return cover at every integer scale

2 January 2027 UTC. The [turn count](expander_hub_moment.md#5-an-arbitrary-list-of-separated-turns) recovers the full disjoint-path power for packing the cyclic metric, even though its separated cycles need not be vertex-disjoint. The radius need not grow with the order of the physical graph.

## 1. A uniform scale bound

Use X, \(n,N\), at most one original low site and the hypotheses of [the turn moment](expander_hub_moment.md#1-the-result). In particular \(p=1/(1-\delta)>1\) and \(q_*>2\). On the physical edges let \(c(e,f)\) be the shortest simple-cycle length through e and f when they differ and zero otherwise. We use [the edge metric](cycle_neighborhood.md#2-the-short-cycle-separating-the-two-sides). Two cycles sharing an edge have a 2-connected union, so the triangle inequality holds for this metric.

For every integer \(R\ge1\) the size of any list of edges at pairwise distances greater than R is at most
\[
                           \boxed{\displaystyle O(1+n/R^p).}     \tag{1}
\]
The coefficient is independent of R and n. In particular every such list of at least two edges satisfies \(O(n/R^p)\). The stronger conclusion for at least two is verified below. This power uses the guarded disjoint path estimate and the price and turn inputs; it is not numerically evaluated.

Take R sufficiently large and a list of at least two centers. Use \(t=\lfloor R/100\rfloor\) and partition all X edges into classes by chains of edge overlap on cycles of length at most t, including singleton edges. A class is called confined if it is wholly within distance \(R/8\) of one of its selected centers. At most one such center belongs to that class. There must be another class if a confined class occurs, by separation of the centers.

At each site incident with several classes the parity of its incidences to a particular class there is nonzero on the cycle space by 2-connectivity and zero on the t-short span. Every mixed incidence of class and site needs its own edge in a common representative of the quotient, counting an edge at most twice. Thus by [the free-scale calculation](expander_hub_moment.md#2-the-short-turn-classes) at t there are \(O(n/R^{q_*})\) such incidences. Every confined class has at least one, by connectedness. This pays all their centers.

For every other center e follow the chain of short cycles within its class, toward an edge at distance above \(R/8\) from e. Successive edge distances change by at most t. The first crossing supplies a simple cycle \(C_e\) through e with
\[
                           R/8<|C_e|\le R/8+t .
\]
Here take a shortest cycle to the crossing edge itself. No path to a second center is required.

Set \(Y=\{y:T(y)>R/3\}\) using the worst turn of [the moment estimate](expander_hub_moment.md#1-the-result). For each cycle \(C_e\) meeting Y, assign e to one such y and choose any edge \(yx_e\) of this cycle at y. Distinct centers assigned to the same y have
\[
              c(yx_e,yx_{e'})>R-2(R/8+t)>2R/3.
\]
Indeed each chosen edge is within \(|C_e|\) of its own center. In particular the chosen edges are distinct. Since a cycle through these two incidences opens at y, the corresponding neighbors have pairwise distance greater than \(R/2\) in \(X-y\). By [the separated-turn count](expander_hub_moment.md#5-an-arbitrary-list-of-separated-turns) and (1) there, the assigned centers cost
\[
                       O(n(\ln(2R)/R)^{q_*})=O(n/R^p).
\]
No incidence is charged merely by the degree of y.

The remaining cycles are vertex-disjoint. Otherwise the same inequality at a shared site would put that site in Y. Open each one at a single edge and apply [the uniform disjoint path estimate](radial_uniform_all.md#1-statement-and-order-convention) in X. Their count l, if nonzero, satisfies \(lR\ll n(l/n)^\delta\) since there is at most one original low site and \(n\le2N\). This gives \(l\ll n/R^p\) as asserted. Bounded R uses hereditary linear edge count. This proves (1), including the at-least-two case.

## 2. Genuine covers, including after adding marks

For every \(1\le R\le n^{1/p}\) there is a set of actual edges of size \(O(n/R^p)\) such that every other edge f lies on a genuine simple cycle of length at most R with one of the selected edges. Use an inclusion-maximal separated list from (1). If T is any vertex set containing both ends of every selected edge, then **every edge meeting \(X-T\)** is on a proper path between two distinct T sites of price at most R. Delete the selected edge from the witnessing cycle and split the complementary path at consecutive T visits. In particular each individual physical incidence from T into the remainder has such a return with that same first edge. Distinct passages need not be compatible with one another.

At all dyadic radii at once the edge lists can be nested by starting with the largest radius and extending a maximal list at each smaller one. Write \(p_R\) for these counts. We obtain
\[
                  \sum_{R\ {\rm dyadic},\,R\ge D}^{R\le n^{1/p}}
                                R p_R\ll n D^{1-p}.
\]
This is a sum in actual prices, with a fixed power saving at growing D. No factor for the number of levels is needed. One can also take parents at successive larger radii, assigning each smaller center to a covering larger one at cost at most the larger radius.

A final connected version follows on continuing up to the first scale with a single center. Such a scale is \(O(n^{1/p})\) by (1), using a sufficiently large coefficient. Starting from that center and adding the cycles witnessing the successive assignments down to scale D gives a 2-connected subgraph of total order \(O(n D^{1-p})\) containing all centers at that scale. Indeed the parent and child edges are both on the cycle used for that assignment, and each nontrivial addition shares its parent edge with the installed graph. At the first nontrivial link start with its cycle. If there is no link at all at scale D, use a shortest cycle through the sole edge, of price at most D by the covering property. Enlarging the implied constant at the top scale accounts for its bounded number of radii above \(n^{1/p}\). The true edge set affords the stated return cap after any further markings.

This connected conclusion alone does not bound the **exterior** price between two contacts of the same residual component. For that additional control use [the sparse enclosure](expander_sparse_enclosure.md).

The [finite checks](expander_hub_checks.py) enumerate the metric on 70 small 2-connected graphs, lift 569 net links and split 1,040 genuine proper returns. [Receipt](expander_hub_checks.txt).
