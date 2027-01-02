# Vanishing partition cost at the exact critical terminal scale

2 January 2027 UTC. This improves the leading coefficient of [the terminal partition](terminal_partition.md) to little-o at a physical minimum. It uses additional inputs. The point is to leave **all edges between marked sites out** of a width test, so that any large expanding core it detects has a positive proportion of genuine private sites. The sum counts repeated separator occurrences across an entire hierarchy.

## 1. Statement

Let X be a simple 2-connected dyadic-free graph of order \(n\le2N\) with at most one original vertex below degree three. Use the numerical order test strictly below N. Assume the [terminal-majority inputs](expander_terminal_majority.md#1-the-concentration-alternative) and [common expanding-core estimate](expander_common_front.md#8-removing-the-polynomial-scale-requirement), including the uniform path and powered signed proofs, local modulus test and the strictly superquadratic bag input there. Write
\[
                  \beta=1/(2+\eta),\qquad Q=1/(1-\beta_0)>2
\]
where \(\eta=(\delta/4)^2/(8\cdot10^5)\) and \(\beta_0=1/2+(\delta/4)^2/10^5\). In particular
\[
                             \beta Q>1+\eta .                   \tag{1}
\]
Indeed at \(e=(\delta/4)^2/10^5\), \(Q=2/(1-2e)>2+4e\) and \((2+\eta)(1+\eta)=2+3e/8+e^2/64<2+4e\).

Take any d marked sites covering the original low vertex, if present, and any M unmarked terminals. Use \(k\to\infty,\ k\le M\) and \(0<\epsilon<1-\beta\) fixed. There is a partition as in [the terminal estimate](terminal_partition.md#1-the-estimate) with cost
\[
  \boxed{\quad |Y|+\sum_i|\partial_X I_i|
       \le O_\epsilon\big(d(M/k)^\epsilon\big)
                   +o\big(n^\beta (M/k)^{1-\beta}\big) .\quad}   \tag{2}
\]
The little-o is uniform in the terminal placement, physical order and mark count. It is an asymptotic bound, with no evaluation of constants. The original low count in X is separate from the **arbitrarily many chosen marks**.

Consequently for every simple minor J of X on M vertices, at \(t=n/M\),
\[
                       f_k(J)=o\big(M(t/k^{1+\eta})^\beta\big)  \tag{3}
\]
for growing k through M, with \(f_k\) as in [the simultaneous minor test](minor_lower.md#4-a-simultaneous-opposition-test-with-reuse-across-scales). Use the same projection retaining one home site per branch set. At \(k\asymp t^{1/(1+\eta)}\) the cost is now \(o(M)\), including at a fixed multiple below one. No bounded cell order or contact count is required. We use either 2-connected minimum or one true lobe here.

## 2. Binary splits, measuring a graph with some edges omitted

Process a node of unmarked terminal count m, marked count b, private order l and total order \(v=b+l\). At \(m\le k\) stop. In the current induced region form F by erasing edges with both ends marked, keeping all sites. Its low count is at most b. Every private vertex has its complete X star in F. Put \(w=1+\operatorname{tw}(F)\).

Take a tree-decomposition bag of size at most w balancing the m terminals, by assigning a unit mass for each terminal to one bag containing it and choosing a centroid. Components off this bag have at most \(m/2\) terminals. Group them into at most two sides of terminal count at most \(3m/4\) each, by first reaching \(m/4\) if needed. Include the bag on both sides and mark its sites, retaining all earlier marks. A remaining side may be empty. A child entirely marked can be retained as a leaf for accounting. Restoring edges between marks in taking the induced graph of a child is harmless. The only property needed is that no private vertex has lost an edge and none appears in both children. If a cut vertex appeared privately before, it is marked at every later occurrence. The total new marked count across both children is at most \(b+2w\). No charge depends on the number of connected components or the degrees of bag sites.

Take the weight \(W(m)=100(m/k)^\epsilon\) at \(m>k\) and 1 otherwise. Write \(\lambda=(3/4)^\epsilon\), so a child weight is at most \(\lambda W(m)\). Choose \(\mu>0\) arbitrarily small with \(\lambda(1+4\mu)\le1\). Call a processed node expensive if
\[
                             w>\mu(b+v^\beta).                  \tag{4}
\]
At every other node, \(w\le\mu(2b+l^\beta)\), so the increase in weighted mark count is at most \(2\mu W(m) l^\beta\). At expensive nodes use just \(2W(m)w\). The low count used in (4) is covered by b irrespective of how many marked sites and incident edges were suppressed earlier.

## 3. The cost of all expensive nodes

In the range \(2^j k<m\le2^{j+1}k\), write \(s=2^j k\). Nodes split into a bounded number of subfamilies of incomparable nodes by the \(3/4\) decrease. Indeed order the occurrences of this range on each root path. A fixed occurrence number gives one incomparable family. Their private sites are disjoint, and a private site of one is absent even as a mark from the others. In the range there are \(O(M/s)\) nodes and their total l is \(O(n)\).

At an expensive node \(w\ge \mu s^\beta\), \(v\le(w/\mu)^{2+\eta}\) and F has at most \(w/\mu\) low sites. The [width-to-compact test](expander_cubic_arms.md#6-consequence-for-a-physical-width-witness) therefore supplies a subgraph of F of order \(\Omega_\mu(w)\) and internal expansion at least a fixed \(c_\mu>0\). To recall its scope, in a 2-connected block carrying the width there are at most \(b+4\) low sites by the one-joint test, even after the mark-to-mark edges have been omitted. Select \(\lfloor w/3\rfloor\) robust terminals by the width lemma, apply terminal majority at that block's actual order, then extract at constant rate in the resulting order \(O_\mu(w)\) component. All choices lie in F and therefore have **no edges between marks**. Their expansion in the test is measured using just those edges.

Apply [the common block estimate](expander_common_front.md#7-consequences-with-shared-labels) at \(h=c'_\mu s^\beta\) in X to all such subgraphs of one incomparable family. The [arbitrary-scale version](expander_common_front.md#8-removing-the-polynomial-scale-requirement) is needed. Each resulting central block uses a positive proportion of private sites since the marked vertices are independent within it. Indeed take half the sites within the marked set if they are a majority and use expansion there, or take the private majority directly. This uses the [fixed return block](expander_universal_return.md#1-the-return-statement) **in the chosen subgraph**, before any ambient extra edges are added. There is no need for the entire list of marked sites in an individual test to be adjacent to that test's private sites. Thus the union lower bound on the block orders, counting only private sites, gives
\[
                   \sum_{\text{expensive at scale }s} w
                      \ll_\mu n\,s^{-\beta Q}\ln^{200Q}(2s).     \tag{5}
\]
A common boundary vertex can belong to many such nodes, without any extra cost factor. It is precisely the omission of edges between marks that makes this estimate on the entire list possible.

## 4. Closing the estimate

For the other nodes in this range, Hölder gives \(\sum l^\beta\ll n^\beta(M/s)^{1-\beta}\). Sum the weighted costs in §2 and use (5), geometrically since \(\epsilon<1-\beta<\beta Q\). As before pay all deleted sites and all exterior occurrences by at most twice the final marked occurrences. With
\[
                 B=n^\beta(M/k)^{1-\beta}
\]
this gives the bound
\[
   O_\epsilon\big(d(M/k)^\epsilon\big)
                     +O_\epsilon(\mu B)
                     +O_{\epsilon,\mu}\big(n k^{-\beta Q}\ln^{200Q}(2k)\big).
\]
The first two coefficients do not depend on the compact threshold. Independently one may simply mark all M terminals at cost \(O(M+d)\), retaining all unmarked sites as a single group with no terminals. On any sequence with \(n/M\gg k^{1+\eta}\) in the sense of a diverging ratio, \(M=o(B)\). Otherwise pass to \(n/M=O(k^{1+\eta})\). The last term then costs \(o(B)\) at fixed \(\mu\), since
\[
                  n/B=(nk/M)^{1-\beta}=O(k^{1+\eta})
\]
and (1) is strict. Let \(\mu\) decrease after taking the limit. This proves (2). A comparable terminal and volume ratio is not assumed in advance.

A resulting sufficient lower-side criterion is a minor system of unbounded average cost t for which every grouping with \(k=\lceil c t^{1/(1+\eta)}\rceil\) has \(f_k(J)\ge c'M\) for fixed \(c,c'>0\), or equivalently a sequence violating this consequence of (3). This includes a fixed small-set expansion condition in the minor at this order. Obtaining that property from order minimality remains open. At \(t\asymp k^{1+\eta}\) even a cost \(o(M)\) in J can remain much too large to force a dyadic in a physical realization of an arbitrary minor.
