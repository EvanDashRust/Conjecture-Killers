# Pass 434 — Exact dyadic descent by mixed triangle and matching contractions

29 December 2026 UTC. **Written structural descent for the subcubic branch, with exact lifting controls.** This addresses the obstruction in ordinary matching contraction (see [ContractionCube](https://github.com/EvanDashRust/Conjecture-Killers/blob/79892f682a55d75ecc3a6d7e9727a1f8c24a599c/Research/Erdos64/work/shore_push/ContractionCube.md)): a quotient dyadic cycle need not lift to a dyadic if it traverses only some of the contracted matching edges. Switched triangle routes supply the exact missing increments. The theorem is different from the earlier [uniform triangle lift](https://github.com/EvanDashRust/Conjecture-Killers/blob/79892f682a55d75ecc3a6d7e9727a1f8c24a599c/Research/Erdos64/work/physical_followon/UniformTriangleLiftAudit.md), which concerns triangle rings in a maximum-cut kernel. Here the triangles, matched edges and connectors are all actual edges of the original graph.

This does not prove an unrestricted upper vertex bound. It gives a search for genuine smaller comparison graphs as opposed to a density-only reduction, and eliminates several classes of large subcubic candidate configurations at **every** order.

## 1. Exact dilation of a quotient circuit

Let \(H\) be a dyadic-free graph with minimum degree at least two and at most one bivalent vertex, all other degrees at least three. In the general certificate below choose vertex-disjoint bags of the following three types, with selected actual connectors between bags:
* T: a real triangle, with at most one selected connector at each of its three vertices;
* E: two vertices joined by a real edge;
* U: a singleton.

The chosen bags need not cover all vertices and selected connectors need not exhaust all original cross edges. Each selected connector is an actual single edge. Demand that the resulting quotient \(Q\) is simple and that it has minimum degree at least two and at most one bivalent site, with every other site of degree at least three. Require \(|Q|<|H|\). In the specific subcubic constructions below the triangle-port condition is automatic. For the general certificate it is essential.

On any simple quotient cycle C, write \(k=|C|\), \(t\) for its number of T bags. At each of its nontriangle bags take \(d_i=1\) when the bag is a matched edge and the two selected connectors meet different physical endpoints, and \(d_i=0\) otherwise. This is the exact internal path length in such a bag. If the connectors meet the same endpoint, follow a trivial path there. Define the deficit
\[
                  b(C)=\sum_{\text{nontriangle visits}}(1-d_i).
\]
Each T bag is visited at two distinct ports and supplies exactly the two internal lengths 1 and 2. All bags are disjoint and visited only once. Concatenating the selected connectors with these independent internal choices gives every integer in the interval
\[
       [\,k+t+\sum d_i,\ k+2t+\sum d_i\,]
                             =[\,2k-b(C),\ 2k-b(C)+t\,].
\tag{1}
\]
In particular **if \(b(C)\le t\), then \(2k\) is the length of an actual simple cycle in \(H\)**. When \(k\) is dyadic this is a contradiction.

It follows that a smallest one-defect counterexample \(H\) cannot have a strict quotient of this kind for which every dyadic quotient cycle satisfies \(b(C)\le t(C)\). A stronger, readily certifiable condition is this inequality on every simple quotient cycle. No additional cycle in the quotient has to correspond to a length-preserving lift; the factor of two preserves precisely the property under investigation.

A polynomial sufficient certificate for the stronger condition uses the directed nonbacktracking edge-transition graph of Q. Give transition \((u,v)\to(v,w)\), \(u\ne w\), the weight \(+1\) at a triangle and \(-(1-d_i)\) at a nontriangle bag. If there is no negative directed cycle, every simple quotient circuit has nonnegative sum and (1) applies. Equivalently exhibit vertex potentials \(p\) on directed-edge states with transition weight at least the difference of the endpoint potentials. This condition is sufficient, not necessary, because a closed nonbacktracking walk need not be a simple circuit.

## 2. Simplicity after actual subcubic contractions

Suppose now \(H\) is subcubic with precisely the above degree condition, has no dyadic cycle, and contains a triangle. Its triangles are disjoint: overlapping triangles sharing an edge give a square; triangles sharing only a vertex would require four incident edges. Take all triangles, write \(T\) for their collapsed bag sites, and \(U_0\) for the original vertices in none of the triangles. Choose any matching of actual edges in \(H[U_0]\) and contract the matched edges as E bags, leaving other \(U_0\) sites singleton. Retain all cross edges for now.

T-T parallel connections give a square using the connecting edges and one triangle edge in each bag. A T-E or T-U parallel pair similarly creates a square: if the two other endpoints coincide, use the length-two triangle arc; if they are distinct on a matched edge, use that edge and the length-one triangle arc. The T endpoints are distinct by subcubicity. For two nontriangle bags, parallel connectors with disjoint physical endpoints would give a square using their two matched edges. Parallel connectors sharing an endpoint would give a triangle containing a matched edge of \(H[U_0]\), impossible by definition of \(U_0\). Singleton cases satisfy the same check (one matched edge and two connectors give a triangle). A loop would be an extra internal edge of a triangle or a matched pair, impossible in a simple graph.

Thus the quotient is automatically simple. A triangle bag has degree three, except degree two if the sole original bivalent belongs to it. A matched pair has degree four, or three if the original defect belongs to it. A singleton retains its physical degree. Hence the undeleted quotient has the exact one-defect degree property, and is strictly smaller because there is at least one triangle. These checks do not require 3-connectivity or a degree-three hypothesis on the *quotient*.

## 3. First broad descent: path components and spaced triangle exits

Assume the original residual graph \(H[U_0]\) has maximum degree at most two, so its components are paths and cycles (including isolated vertices). For a path match consecutively from one end, leaving at most one unmatched endpoint. For an even cycle take a perfect matching. For an odd cycle of length \(r\), take a matching leaving one unmatched vertex, unless the resulting quotient cycle length \((r+1)/2\) is dyadic; in that case remove one edge from this matching, leaving exactly three unmatched vertices and quotient cycle length \((r+3)/2\), not dyadic. The residual odd cycles have length at least five since no residual vertex lies in a triangle.

Consider any simple quotient cycle containing both triangle and nontriangle bags. Decompose it into maximal T runs and maximal nontriangle runs. Each run is an actual simple path of its own induced subgraph. At any **internal** matched bag in a nontriangle run, the two used residual cross edges use opposite original endpoints: the original residual degree of each endpoint is at most two, one of these its matched edge. Thus that visit has deficit zero. Each run endpoint has deficit at most one. Each unmatched internal singleton adds deficit one.

For path components (including isolated vertices), the unmatched vertex, if any, is an endpoint of the entire residual component; it cannot occur internally on a nontriangle run. Even cycle components have no unmatched vertex. These two cases give deficit at most two on every nontriangle run. In a near-perfect odd cycle component the deficit is at most three. In an odd cycle where a matching edge was removed it is at most five. A one-bag run is certainly covered as well.

Call a triangle bag a boundary site if it has some connector to a nontriangle bag. Suppose each T site has at most one such connector. A maximal T run in a mixed circuit then has two distinct boundary endpoints, hence at least two triangle bags. If the distance between every two distinct boundary sites **in the induced T graph** is at least \(a-1\) (infinite for different components), every T run has at least \(a\) triangle bags.

Take \(a=2\) when no residual odd cycles exist, \(a=3\) if some near-perfect odd cycle exists but no matching edge had to be removed, and \(a=5\) otherwise. Then the number of triangle bags in a mixed circuit is at least the sum of all nontriangle deficits. By (1), every dyadic such circuit lifts. Pure T circuits lift immediately. A pure nontriangle circuit must follow a residual cycle; on even components its deficit is zero, and on odd components its quotient length was chosen not to be dyadic.

Consequently **none of these configurations occurs in a least subcubic one-defect counterexample**. In particular:

* If the residual vertices induce only paths and even cycles, and every triangle has at most one outside connector to that residual graph, simultaneous contraction excludes the entire graph, without bounding residual path length or number of triangles.
* If the residual components include odd cycles but boundary triangles are adequately separated (distance at least two or four as above), the same descent works.

This uses the subcubic actual minimum for simplicity; the general certificate in Section 1 is independent of it.

## 4. Second descent: residual P4 islands, even at densely attached triangles

Suppose \(H\) is cubic and every residual component is a path of order 1, 2 or 4. Contract the triangles, match the path of order two, and match the two end edges of each path of order four. Delete the remaining middle connector of each path of order four in the quotient. This is a legitimate smaller comparison, not a subsequent deletion of physical edges from a lifted cycle. The two edge bags of each path of order four had degree four and now each loses one incident edge, leaving degree three. Other bags retain their previous full degree. Nontriangle bags are now independent in the quotient; triangle bags may have any number of nontriangle neighbors. On any quotient simple circuit the number of triangle visits is at least the number of nontriangle visits, hence it is at least the nontriangle deficit. All dyadic cycles lift by (1). The contradiction does not require the boundary spacing of Section 3.

For subcubic \(H\) with an original single defect the same statement applies whenever that defect is in an isolated residual singleton, a triangle, or a matched pair in a path of order two or four. In the last case the pair starts at degree three and loses at most one edge, so the quotient has at most one bivalent. Thus the degree test remains valid.

## 5. A tighter certificate using actual boundary incidence demands

The uniform separation in Section 3 is deliberately crude. The following finite linear feasibility test can exploit arbitrary patterns of short triangle-to-triangle connections and residual paths.

For a selected triangle/matching contraction, let \(\mathcal B\) be the **actual connector labels** with one T endpoint and one nontriangle endpoint. Multiple labels at a T site are allowed. For each distinct pair \(e,f\in\mathcal B\), define \(D(e,f)\) as the largest exact deficit of a simple nontriangle path between their nontriangle bags, using \(e,f\) as its prescribed outer connectors. A one-bag path is permitted. Omit the constraint if no such path exists. In Section 3 there are at most two relevant simple paths for each pair; compute deficits by testing the actual endpoints of consecutive connectors in each matched bag. Other choices of contractions admit the same definition with exact simple-path enumeration.

Let
\[
              L(e,f)=1+\operatorname{dist}_{Q[T]}(T(e),T(f)).
\]
Allow the value one for equal T endpoints, and omit a constraint if the sites are disconnected. Consider nonnegative real weights \(x_e\) with
\[
             x_e+x_f\ge D(e,f),\qquad
             x_e+x_f\le L(e,f)
\tag{2}
\]
for the respective defined pairs. If (2) is feasible, then every mixed simple quotient circuit has triangle capacity at least its deficit: sum the first inequalities over its nontriangle runs and the second over its T runs. Every actual boundary connector occurs once on each side of this comparison. The true number of triangle visits on a T run is at least its \(L\) value. The conclusion follows even if the quotient has arbitrary boundary attachment multiplicities and a T run is a single triangle.

For pure nontriangle circuits still explicitly test dyadic lengths and deficit zero (or every pure circuit if the stronger certificate is desired). Feasibility of (2) uses only two-variable unit-coefficient rational inequalities. It can be checked by difference constraints on the doubled signed variables \(y_{e,+},y_{e,-}\). For \(x_e+x_f\le L\), insert \(y_{e,+}-y_{f,-}\le L\) and \(y_{f,+}-y_{e,-}\le L\); for the lower constraint insert the reversed sign analogues of upper bound \(-D\). Require \(y_{e,-}-y_{e,+}\le0\). This finite system is feasible if and only if there is no negative cycle in its difference-constraint graph. From a solution use \(x_e=(y_{e,+}-y_{e,-})/2\): averaging the two signed inequalities proves each original inequality. Conversely \(y_{e,\pm}=\pm x_e\) realizes every original solution. Thus the certificate is exact as a test of (2). A failed test does **not** imply the contraction fails to lift a dyadic; it only means this sufficient certificate is unavailable.

This makes the descent a checkable optimization target for actual minimum-counterexample searches, or a certificate excluding structural classes before vertex-count enumeration. The stronger unrestricted goal is to show that some such strict liftable quotient always exists, possibly using more general bounded pieces. No such universal partition or finite vertex ceiling follows from this pass.

## 6. Controls

`Pass434MixedDilationControl.js` independently verifies the length interval against explicit physical path choices on generated disjoint-bag graphs, checks the doubled inequality certificate against actual mixed-circuit deficits, and verifies the odd-cycle matching convention. These are finite topology/arithmetic controls, not an enumeration of all dyadic-free graphs and not a Lean verification.
