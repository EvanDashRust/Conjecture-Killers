# Arbitrary vertex separators in a strict two-defect graph

**Written theorem and sharp obstruction at five.** Let W be finite simple with minimum degree at least two, exactly two bivalent vertices, and
\[
             b(U)=\sum_{v\in U}(3-d_{W[U]}(v))_+\ge3
                     \quad(\varnothing\ne U\subsetneq V(W)).               \tag{1}
\]
For any set D of k vertices let p count the components of \(W-D\). For \(k\ge1\),
\[
                p\le\begin{cases}
                      k&k\le4,\\
                      2k-4&k\ge4 .
                     \end{cases}                                         \tag{2}
\]
If at most one member of D meets more than three components, then
\[
                 p\le \max\{k,\lfloor 3(k-1)/2\rfloor\}.                    \tag{3}
\]
This includes the case of at most one high-degree site in D, without a degree bound off D. For every \(k\ge5\), equality in (3) occurs in graphs of **arbitrarily large girth**, even with exactly one high vertex and every component cyclic. They can have a dyadic cycle above any chosen fixed cutoff. In particular the four-site conclusion \(p\le k\) breaks precisely at five under the structural hypotheses alone. There is no claim that these graphs minimize a dyadic-free class.

The argument extends [Vivian 272](https://github.com/EvanDashRust/Conjecture-Killers/blob/45fd87b01d8a83045397e5bf6bc9c687b5d33ebe/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-272.md). The new ingredient is to count the deficit after **omitting one whole component** as well as when retaining it.

## Two directions of the deficit test

For \(d\in D\) let \(t_d\) count different components it touches. A contact counts once here regardless of its multiplicity. For component C let \(b_C\) be the number of the two original bivalents in C. If \(p\ge2\), at least \(3-b_C\) distinct labels in D touch C. Indeed add to C every label with at least two neighbors there. A contact of multiplicity one costs at most one unit inside C, and any added label costs at most one. The other components were omitted, so (1) applies. This is the physical argument in Vivian 272.

For the reverse count write L for the labels with \(t_d\le3\) and H for all remaining labels, of size h. A site of H retains at least three neighbors when any one component C is deleted. For each \(d\in L\) meeting C charge
\[
   w_{dC}=\max\{1,\ (3-d_{W-C}(d))_+-(3-d_W(d))_+\}.
\]
Use zero for a noncontact. Each label spends at most **three** over all components. For a label meeting at most one component this is immediate. For three different components each remaining degree is at least two, so each charge is one. For two different components each charge is at most two. Both could be two only if d started with degree at least three but had just one remaining neighbor after either deletion. This forces exactly one incidence in each of the two components and none elsewhere, a contradiction.

On omitting C all sites in other components retain their degrees. Thus (1) gives
\[
   3\le 2-b_C+\sum_{d\in L}w_{dC}.
\]
Also the first count requires \(\sum_{d\in L}w_{dC}\ge3-b_C-h\). In particular
\[
              3(k-h)\ \ge\ \sum_C\max(1+b_C,3-b_C-h).                      \tag{4}
\]
For \(h=0\) the first count alone gives \(3p-2\le 3k\), hence \(p\le k\). For \(h=1\), the maximum in (4) is at least two for integer \(b_C\). This proves (3) when there is such a label. For \(p\le1\) (3) is automatic.

## Restoring a label

The bound at one or two deletions follows from [the cap proof](minimal_cap.md). In detail W is 2-connected, and after two deletions each remaining component in a disconnected remainder contains at least one original bivalent by the first count.

For k equal to three or four suppose \(p>k\). If some \(t_d\le2\), restore d. The number of components drops by at most one, contrary to the already established bound for \(k-1\). Thus all \(t_d\ge3\), so both original bivalents are in components and (4) gives \(3(k-h)\ge p+2\). Here \(h\ge2\) is necessary by (3). But \(3(k-2)<k+3\) in both cases, impossible. This recovers the two low-order bounds without a mask enumeration.

At \(k\ge5\) and \(p>2k-4\), (4) requires some label in L. Restore it. Adding one vertex that meets at most three components drops the count by at most two, contradicting induction at \(k-1\). This proves (2) at every order.

Here is also a restriction at equality \(p=2k-4,\ k\ge5\). Every label meets at least three components, or restoring it would exceed the preceding bound. Form the bipartite graph between L and the p components, retaining each contact once. There is no simple cycle using at most \(k-4\) labels. Restoring those labels one at a time would have to decrease the component count by exactly two at **each** step. Restore in cyclic order. The restored labels and their touched components form one connected group after the first step. Each further label already touches this group through a component on the cycle. Any edges to earlier restored labels therefore add no new group. The last label has two of its original contacts in that group, and hence can merge at most two components. This contradicts the necessary drop of two. In particular at equality for \(k\ge6\), two labels of L cannot share two components.

## Sharp one-high examples

Here is a uniform construction attaining the second term of (3) for **all** \(k\ge5\). Start with a simple cubic 3-edge-connected graph R on the largest even integer at most \(k-1\). Use the complete graph on four vertices or a prism on two cycles of the same length at least three. A cut splitting both prism cycles has at least four edges. Splitting only one costs two rim edges and at least one rung, and separating the whole cycles costs at least three rungs.

* If k is odd, subdivide every edge once. Choose two of the new sites as defects.
* If k is even, first subdivide one edge by a site y. Subdivide every edge of this new graph once. Choose y and one final subdivision site away from the special original edge as defects.

Call the subdivided graph Q. Add a single hub x adjacent to every **final** subdivision site except any designated defects. Take D to consist of x, the old vertices of R and y if present. The graph W has just the two indicated bivalents, one high hub, and all other degrees three. It is simple. Deleting D leaves precisely the final subdivision sites, numbering
\[
                             \lfloor 3(k-1)/2\rfloor .
\]
The smallest instance is the complete graph on four vertices with its six edges subdivided, and a hub adjacent to four subdividers. One can take the two omitted edges to be disjoint.

Here is a strictness check. Write \(\partial_Q Y\) for the **edge** boundary of Y in Q. Without x, a nonempty set Y has deficit equal to \(|\partial_Q Y|\) plus the number of degree-two sites of Q in Y. With x present, the deficit on \(Y\cup\{x\}\) is
\[
 |\partial_Q Y|+\#\{\text{designated defects in }Y\}+
                       (3-|N(x)\cap Y|)_+ .
\]
Every proper nonempty Y in Q has boundary at least two. A cut splitting original vertices costs at least three by the disjoint paths replacing original edges. Thus in a boundary-two cut one shore is a single interval of interior sites on one replacement path. In the odd case this interval is a singleton. In the even case it may also be contained in the three-site interior of the special path. Such an interval omits at least one designated defect. It contains no more than two hub neighbors. Its complement contains at least one degree-two site of Q and a designated defect. The two displayed counts now give at least three on both sides with or without x. The remaining cases \(Y=\varnothing\) with x present and \(Y=V(Q)\) with x absent are immediate. Thus (1) holds. This skeleton may have short dyadics.

## Preserving strictness when the components are large

Use a separate three-port piece A to replace any final subdivision site v. Take A by removing a vertex from a simple 3-edge-connected cubic graph. Its three ports have degree two and all its other vertices are cubic. Join distinct ports to the former neighbors of v bijectively, leaving one port unused if v was bivalent. The order grows. This operation serves only to test the scope of the separator conclusion.

To check (1) in the new graph, consider a subset with old part X and new part Y in A. The empty and full choices of Y reproduce the old deficit at X and at \(X\cup\{v\}\), respectively. For nonempty proper Y, let j be the number of neighbors of v in X and r the number of contacts actually retained between X and Y. The losses in X are nonnegative relative to the old set \(X\cup\{v\}\). The new part contributes \(b_A(Y)-r\ge3-r\) by 3-edge-connectivity of the cubic completion. This is at least the old contribution \(3-j\) of v. If X contains every old site except v, we need a **strict** improvement. In A every internal nontrivial cut has at least two edges. Otherwise its side with at most one port would have at most two edges out in the cubic completion. Thus the new contribution on Y is at least two, whereas the old contribution of v was at most one. This proves the needed strict increase, including a replaced bivalent. Iteration preserves the two defects and strictness. The set D remains unchanged.

For any desired girth lower bound g use [the odd-ring construction with three terminals](factor_barrier.md#sharp-excess-at-any-prescribed-cyclic-connectivity). Its pieces are cubic except at the three ports, and adding one apex gives a simple 3-edge-connected graph. Indeed the construction's expanded cubic graph is 3-edge-connected and any cut of a cap lifts by assigning the whole complementary part to the apex side. Choose the quotient girth above \(g+3\) and the odd rim length above g as there. Its internal cycles and all simple paths between distinct ports have length greater than g, since the exposed sites before pairing are on different rings whose old quotient distance is at least the quotient girth minus two. Any path using new pair seams also needs such an old passage. The wiring around a shortest quotient cycle away from the removed site can be chosen to give a simple dyadic cycle longer than g in each piece.

Now replace **all** final subdivision sites. The members of D are independent. A crossing simple cycle must use at least one genuine port-to-port passage, so the whole graph has girth above g. All components of the deletion are cyclic. The hub still has its original degree. In particular the graphs can avoid any given finite list of short dyadics but they contain longer ones.

## Relevance to descent

At the actual least order M with edges minimized second the hypotheses of (1) hold by [the strict cap argument](minimal_cap.md). Thus (2) and (3) are finite necessary conditions there. The examples show that neither strictness nor strictness with arbitrarily strong **fixed** girth tests gives \(p\le k\) beyond four. In a graph avoiding all dyadics, an excess of components must be tested with the real length sets or another minimizing comparison. For example, when all components are singletons of degree at least three, the [two-edge projection](linear_pocket.md) gives a different obstruction if the relevant order comparison holds. That proof cannot use the interior of an arbitrary connected three-port region as a unit middle.

[Finite controls](check_separator_growth.py) · [receipt](check_separator_growth.txt). These include direct checks of every nonempty proper induced subset in small examples. They do not enumerate the arbitrary-girth construction.
