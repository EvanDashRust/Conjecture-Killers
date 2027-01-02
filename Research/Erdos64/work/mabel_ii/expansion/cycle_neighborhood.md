# Expansion of the relation of lying on a short simple cycle

2 January 2027 UTC. Here is a lower exponent below one half, on an explicitly defined relation on the original vertices. Its edges are **not in general physical edges**. The proof gives a necessary concentration of actual simple cycles through weak physical cuts, and an exact remaining congestion test. It does not transfer expansion to the physical graph without that test.

## 1. The scale

Take X as in [growth through a specified edge](cycle_reach.md#1-result), including its uniform path and generator assumptions. For R a positive integer let \(J_R\) be the simple graph on the **same n vertices** with xy an edge exactly when some simple X cycle of length at most R contains both different sites x and y. Use the symbols \(q,L,\rho\) of that proof, in particular
\[
     0<\delta\le1/4,\qquad q=1+1/(1-\delta),\qquad
            L=2-1/q,\qquad \rho=\delta q/(q+1-\delta).
\]
For \(R\le n\) larger than a sufficiently large constant times \(n^{1/q}\ln^{1-1/q}(2+n)\), put
\[
                 H_R=R\left(1+
                   \frac{R^{1+1/q}}{n^{1/q}\ln^L(2+n/R)}
                                     \right)^\rho .
\]
Then
\[
           \boxed{\kappa(J_R)\gtrsim\min(n,H_R),\qquad
               \alpha(J_R)\gtrsim\min(1,H_R/n).}                \tag{1}
\]
Here \(\kappa\) is vertex connectivity, equal to \(n-1\) on the complete graph. The expansion is by outside vertices of \(J_R\), including vertices joined only by the cycle relation.

The proof does not use the additional section packing assumption for (1). At the two true minima apply the claim in each 2-connected host, hence in one large induced lobe in the exceptional cutvertex case. There is no positive lower constant for connectivity across that cutvertex beyond the joint itself.

## 2. The short cycle separating the two sides

On **physical edges** define \(c(e,f)\) as the smallest length of a simple cycle containing both, setting \(c(e,e)=0\). These distances are finite by 2-connectivity, symmetric and subadditive. Indeed the two cycles witnessing \(c(e,f),c(f,g)\) share f. Their union is 2-connected so admits a simple cycle through e,g, of cost at most the sum. The triangle inequality at repeated edges is immediate. No vertex analogue of this gluing is being assumed.

Use a simple-cycle basis of maximum length \(\lambda\ll n^{1/q}\ln^{1-1/q}(2+n)\) by [sparse prices](expander_sparse_prices.md#1-statements), including the at most one original low site. We may assume \(\lambda\le R/10000\). Its cycles cover all edges and are connected by edge overlap, by [the mixed-cycle proof](two_shores.md#4-the-initial-mixed-cycle), which in this step is elementary. In particular \(X\subseteq J_R\).

Suppose \(A,S,B\) is a partition with A and B nonempty and no \(J_R\) adjacency from A to B. Color the physical edges meeting A red, those meeting B blue. These are disjoint nonempty families and
\[
                              c(f,g)>R
                       \quad(f\text{ red},\ g\text{ blue}).
\]
Let \(d(e)\) be minimum distance from e to a red edge. Move between the two colors by a sequence of edges with consecutive members on a common basis cycle. The values of d change by at most \(\lambda\), so some edge e satisfies
\[
               R/2\le d(e)\le R/2+\lambda,\qquad
                      c(e,g)>R/2-\lambda\quad(g\text{ blue}).
\]
Every simple cycle of length at most \(R/3\) containing e is **entirely inside S**. At the same time e is on a cycle of length at least \(R/2\), by its distance to a red edge.

Read the same chain in reverse from e toward a red edge. The distances **from e** now go from zero to at least \(R/2\) in steps of absolute size at most \(\lambda\). At the first crossing of \(R/10\) use the realizing simple cycle. It contains e and has length in \([R/10,R/10+\lambda]\). Apply (1) of [the growth theorem](cycle_reach.md#1-result) with this one seed, \(d=D=\lfloor R/10\rfloor\). Every resulting cycle still has length below \(R/3\). Therefore \(|S|\gtrsim H_R\), proving the first claim. For a nonempty set of size at most \(n/2\), its \(J_R\) boundary either leaves a nonempty opposite side, and is such an S, or already has size at least \(n/2\). This proves (1).

## 3. Fixed powers

At \(R=\lceil n^r\rceil\), \(1/q<r<1\), write
\[
                        g(r)=r+\rho((1+1/q)r-1/q).
\]
When \(g(r)<1\), the connectivity bound is \(\Omega(n^{g(r)}/\ln^{L\rho}(2n))\). In particular take
\[
                 r=\tfrac12-\delta/16 .
\]
This is strictly above \(1/q\) because \(1/2-1/q=\delta/(2(2-\delta))\). The improvement satisfies
\[
               g(r)-\tfrac12 =
       \frac{\delta(q-1)}{2(q+1-\delta)}
       -\frac{\delta}{16}\left(1+\frac{\delta(q+1)}{q+1-\delta}\right)
                             >\delta/16 .
\]
Indeed \((q-1)/(q+1-\delta)\ge1/3\), and \(\delta(q+1)/(q+1-\delta)\le 1/3\). Thus at all sufficiently large orders
\[
       \boxed{\kappa(J_R)\ge n^{1/2+\delta/16},\qquad
              \alpha(J_R)\ge n^{-1/2+\delta/16}.}               \tag{2}
\]

## 4. What a physical separator now has to support

For any true physical separation \(A,S,B\) with both sides of linear order, take a maximum matching of the \(J_R\) edges across A,B. Its cardinality is at least
\[
                     \min\{|A|,|B|,\kappa(J_R)-|S|\}.
\]
Indeed by the bipartite matching and cover equality, a smaller matching would permit a deletion of its size meeting every such edge. Together with S it would disconnect \(J_R\) while leaving both sides nonempty. At (2), with \(|S|=o(\sqrt n)\), this gives at least \(\tfrac12 n^{1/2+\delta/16}\) **different sites per side**, paired by short physical cycles. The same cycle may be chosen for different pairs. There are at least \(n^{\delta/8}/3\) different cycles for large n since each has length at most R.

For each matched pair choose any realizing cycle and take both arcs between its ends. Their first S contacts are distinct real vertices. Thus in every choice at least one actual separator vertex must receive at least \(n^{1/2+\delta/16}/|S|\) of the arc assignments. This is a load count, not a degree bound. With the [endpoint partition](terminal_endpoint.md#1-statement) at \(\beta=1/(2+\eta)\) there is a balanced separation with \(|S|=o(n^\beta)\), so this unavoidable multiplicity divided by \(n^{1/2+\delta/16-\beta}\) tends to infinity. The cut and the cycle bound are on the same host with the additional endpoint assumptions. A selected path for one pair need not be disjoint from any other selected path.

There is also a sufficient **local transfer test** on this host. For every nonempty A of size at most half, assign each vertex of \(\partial_{J_R} A\) to one vertex of \(\partial_X A\) occurring at the first exit on a realizing cycle from some A site. Suppose some fixed \(\theta<\delta/16\) permits the assignments at load at most \(C n^\theta\), with absolute C. Then
\[
                  \alpha(X)\ge C^{-1} n^{-1/2+\delta/16-\theta}.
\]
At low count at most one this contradicts [the local sub-half theorem](expander_half.md) using any strictly intermediate exponent. Thus the assertion of a uniform assignment at that cost would supply an order ceiling, without the endpoint theorem or a 2-connected large block test in the final step. In fact it suffices to cover \(c_0 |A|n^{-1/2+\delta/16}\) distinct outside sites per A at that load, with fixed \(c_0>0\). Alternatively a purely quantitative certificate of failure follows by capacitated Hall matching. With load integer K, failure of the full assignment gives a list of outside sites W for which **all** possible first exits are confined to fewer than \(|W|/K\) physical vertices. This test is still a missing premise. The [double-tree obstruction](double_tree.md) shows why a lower bound on the cycle relation alone cannot give it.

## 5. Weak expansion in distance neighborhoods

The theorem also localizes where a failure can take place. Every \(J_R\) edge joins sites at true graph distance at most \(\lfloor R/2\rfloor\). Hence for every set A the external part of its physical neighborhood at radius \(\lfloor R/2\rfloor\) has order at least \(\min\{n-|A|,c\min(n,H_R)\}\). This is a lower bound on the accumulated growth over those radii, independent of the number of incidences at the first layer. For \(|A|\le n/2\), a vertex separator smaller than \(c\min(n,H_R)\) cannot keep A at cyclic distance above R from a nonempty other side. No one-layer assertion is made.

In the 2-connected minimum at the scale in (2) even a separator of order \(o(\sqrt n)\) between two linear sides therefore has at least \(\tfrac12 n^{1/2+\delta/16}\) sites in **each** side at distance at most \(R/2\) from that separator. The two-sided cycle construction of [the weak separator theorem](two_shores.md) separately yields one mixed cycle with many adjustable sections. Its length bound includes \(|S|\), and its switches have not been assigned simultaneously to the matched cycles here.

## 6. Controls

[The script](cycle_relation_check.py) and [receipt](cycle_relation_check.txt) check 29,240 edge-distance triangle tests, 11,150 threshold crossings, the mixed generator argument and 2,000 rational exponent rows. The obstruction families instantiate the substitution with Petersen modules (girth five), checking 5,208 common-lead witnesses through 5,792 sites across five orders. They are controls of the geometry and the need for additional hypotheses.
