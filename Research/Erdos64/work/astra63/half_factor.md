# A fractional 2-factor after deleting any one vertex

**Finite theorem at an unrestricted order minimum.** Let G be any least-order counterexample to Erdős–Gyárfás, if one exists. Give each vertex an integer request \(0\le q(v)\le2\), with
\[
                         \sum_v(2-q(v))\le2 .
\]
There is a set of ordered adjacencies of G with exactly q incoming and q outgoing at every vertex. The two directions on an edge may both be used, each at most once. Consequently each edge can be given weight 0, one half or one, with incident weights summing to q at every vertex. This allows **any one vertex deletion** by requesting zero there and two elsewhere. It also allows one unit at each of any two vertices. No degree cap, connectivity, asymptotic argument or second minimization is required.

The graph existence theorem is checked in Lean. The [combined receipt](factor_kernel.txt) covers the directed allocation, symmetric weights and vertex deletion, with [reproduction instructions](IncidenceReplay.md#fractional-factor-replay). The obstruction to an integral conclusion has a [separate written analysis and countermodels](factor_barrier.md). No perfect cycle packing is claimed for every minimum.

## Stronger input with deficient vertices

It suffices that G be finite simple dyadic-free, of order m with no smaller unrestricted counterexample. Write \(b=\sum_v(3-d(v))_+\). We allow
\[
       q(v)\le \min(2,d(v)),\qquad b+\sum_v(2-q(v))\le2.            \tag{1}
\]
These hypotheses hold for any actual subgraph of an unrestricted order minimum with minimum degree at least two and at most two bivalents, taking every request equal to two. In particular one may delete *any one edge* of the order minimum and then solve with all requests two. A smaller region with two bivalents also has a solution, even when the rest of the host is much larger. The two bivalents necessarily use both their edges fully.

## Cut proof

Write \(e(X,Y)\) for the number of ordered adjacencies from X to Y, allowing overlap. We prove
\[
             q(X)\le q(Y)+e(X,V\setminus Y),\qquad
             q(X)=\sum_{v\in X}q(v).                              \tag{2}
\]
Take disjoint S,T first. For \(v\in T\), write \(r=d_S(v)\), and set \(p(v)=\min(2,(r-1)_+)\). Then
\[
                 2\le d_{G-S}(v)+(3-d(v))_++p(v).
\]
Apply [weighted capacity](linear_pocket.md) with S as branches to all middles in T seeing S. For nonempty S the sum of the p is at most \(2|S|-2\), giving
\[
         q(T)\le 2|T|\le e(T,V\setminus S)+b+2|S|-2
                 \le e(T,V\setminus S)+q(S).
\]
For empty S this follows from \(q(v)\le d(v)\). In the full minimum-degree-three case with all requests two, there is slack at least two whenever S is nonempty.

For general X,Y put \(T=X\setminus Y,\ S=Y\setminus X,\ I=X\cap Y\). Then \(q(X)-q(Y)=q(T)-q(S)\). Moreover
\[
        e(X,V\setminus Y)=e(T,V\setminus S)+e(I,V\setminus(X\cup Y)).
\]
The term from T to I in the first summand equals the term from I to T on the left by symmetry. This proves (2). See [AstraFactorCuts](AstraFactorCuts.lean).

## A single Hall assignment realizes all requests

Put every directed edge into one pool as a distinct object. At each vertex v set up q(v) slots to claim outgoing edges and \(d(v)-q(v)\) slots to **reject** incoming edges. For any group with outgoing origins X and rejection targets Y, the number of slots is at most
\[
             q(X)+\sum_{y\in Y}d(y)-q(Y).
\]
Its possible objects are all edges entering Y together with the edges from X to the complement of Y. This gives precisely the Hall inequality (2). Thus there is a single injective assignment using all objects. Declare only the outgoing claims selected. Each vertex sends its request, and receives exactly its request since all other incoming objects have been rejected.

This application of the [slot construction of Vivian 266](https://github.com/EvanDashRust/Conjecture-Killers/blob/4bb6c96dbdddaffabb68f992bd802900b4f7fb4b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-266.md) applies on the entire graph. [AstraFactorHall](AstraFactorHall.lean) proves the Hall condition for the two kinds of slots. [AstraDirectedQuota](AstraDirectedQuota.lean) checks the selection and exact incoming count by comparing a pointwise upper bound with the total.

For any unordered edge take half the number of selected directions. [AstraHalfFactor](AstraHalfFactor.lean) represents twice each weight by a natural number at most two, with symmetric support on G and incident sum \(2q(v)\). It also checks every edge at a zero-request site has weight zero.

## A written strengthening for a prescribed pair of directions

In the original unrestricted minimum with all requests two, **any two prescribed distinct ordered adjacencies can both be selected**. This includes both directions of one edge, giving weight one on that edge, or two specific edges out of the same vertex, giving positive weights on both. More generally in (1) a set P of prescribed arcs is allowed if its outgoing and incoming counts at each vertex are at most the request, and
\[
                    |P|+b+\sum_v(2-q(v))\le2 .
\]
Reserve the arcs first. Apply the same slot proof to the remaining directed edges with the remaining outgoing and incoming requests, which now need not agree at each vertex. They do have equal totals. At Y the rejection quota is the remaining incoming degree minus the remaining incoming request, still nonnegative. Cancelling the terms used on both sides of the Hall test, (2) now needs extra slack equal to
\[
                         |P\cap ((V\setminus X)\times Y)|.
\]
If \(S=Y\setminus X\ne\varnothing\), the disjoint proof has at least that much reserve. Otherwise the displayed arcs all go from outside X to \(I=Y\), covered by the extra term in the overlap identity. This proves the claim. Only the unprescribed result above is in the current kernel replay.

For instance an average of solutions individually including and excluding each edge gives a fractional 2-factor with **every weight strictly between zero and one**. Averaging may lose half-integrality. At a high vertex, requiring two outgoing edges does not prohibit incoming use of other edges.

## What obstructs exact rounding

A solution with as few half-edges as possible can be taken to have the edges of weight one half forming vertex-disjoint odd cycles. Here a half-edge means an ordinary edge assigned weight one half. Their degrees are even by integral requests. If a connected component of them has an even number of edges, alternate plus and minus one half around an Euler tour of that component. This makes those edges integral. In an odd component with a vertex repeated on an Euler tour, split the tour at a repetition into two positive closed trails. One is even and the same operation on it suffices. Thus each surviving component is one odd simple cycle. The operation preserves all incident sums, including at vertices visited twice.

The [Tutte barrier](factor_barrier.md#normalize-any-failed-tutte-test) shows why the remaining odd cycles matter. If every integral choice fails at a secondary edge minimum, a single disjoint pair S,T leaves at least four cyclic components, each meeting T an odd number of times. At total degree excess three every one of them is a cubic three-port graph. If such a component contains a proper subset of deficit at most two, a smallest such subset on the smaller side of the order test has the [two-terminal completion](minimal_cap.md). Otherwise the component itself passes the strict subset test for the three-port apex in that proof. All three-ports here are nonbipartite, since the two incidence inequalities on the two sides of any nonempty bipartite graph with an edge force total deficit at least four.

Even when a spanning 2-factor exists, one still needs a cycle of the required length. Separate [pentagon](pentagon_factor.md) and [hexagon](chorded_hexagons.md) arguments apply to those particular full factors of cubic graphs. Neither length restriction follows from the degree equations.
