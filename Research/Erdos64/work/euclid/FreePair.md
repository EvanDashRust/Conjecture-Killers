# Two large families at a freely chosen pair

2 January 2027 UTC. The positions of the contacts matter in the congestion problem. Here the contacts are chosen freely. We show that every 2-connected graph already has a quadratic product of compatible marker demands in this version. In particular, a proof of a general subquadratic upper bound has to exploit additional host restrictions or constrain the contacts or the prices.

## 1. Theorem

In a finite simple 2-connected graph G assign nonnegative vertex weights of total 1 with no weight greater than \(1/256\). There are distinct vertices p,q and disjoint sets of vertices A,B off them such that

* the vertices of A occurring **individually** on simple p,q paths with interiors in A have total weight at least \(1/512\),
* the analogous vertices in B have total weight at least \(1/512\).

Every choice on one side is compatible with every choice on the other. For unit weights on an arbitrary marker set of size \(n_0\ge256\), after normalization this gives a fixed pair serving at least \(n_0^2/512^2\) different ordered requests. There is no path-length restriction and no designated separator in this statement. The two lists are obtained from the same marker population.

We use an elementary fact about a component C off a connected set of sites. If its entire exterior label set has a nontrivial bipartition, every site of C lies on a proper C path across the split. In fact join each permitted color to a separate sink, using the labels only as final sites. From the given site of C two internally disjoint paths to the two sinks exist by vertex Menger. To check the cut condition, a single removed label leaves at least one other label reachable through C. A single removed ordinary site different from the source leaves every surviving component attached to a label by 2-connectivity of G. Deleting just one sink leaves the other reachable. This gives the required two-fan with different colors, including when one class is a single prescribed label.

## 2. A depth-first search

Use any depth-first spanning tree, so every edge has comparable ends in the rooted order. Starting at its root, at each step continue to a child of greatest total subtree weight, until a leaf. Denote the resulting physical path by \(P=(v_1,\ldots,v_r)\). Each component C off P is one other child subtree. Its labels are among the corresponding parent u and its ancestors, include u, and include at least one strict ancestor by 2-connectivity. The root has only one child.

Put \(\alpha=1/256\). If some off-path child at u has weight at least \(\alpha\), the continuing child also has weight at least \(\alpha\). For **both** child subtrees separately, each marker in it can be reached on a u-to-strict-ancestor path internally in that child. Apply the fact of §1, using u as one class. All exits from either child are ancestors or u by the depth-first property. Fix one such choice per marker. Take a weighted median of the ancestor targets in each list along the common root path. Order the two medians, interchanging children if necessary. Take p equal to u and q equal to the earlier median. Use the first child for all its choices ending at or before q, the second for all its choices ending at or after q. Extend to q on the common root path. Those portions lie on disjoint sides of q and neither reaches p. The through weights are both at least \(\alpha/2\).

We can therefore assume that every C off P has weight less than \(\alpha\). Write \([l_C,r_C]\) for the interval of its first and last neighbor on P, measured in indices. Endpoints differ. Put \(\beta=1/20\).

## 3. A cut with many crossing components

Suppose some edge gap after index i is covered by intervals \(l_C\le i<r_C\) of total C weight \(W\ge\beta\). For each marker in those components choose a passage through its site with one tip on each side, using §1. On the left-coordinate list take a weighted median p, and on the right a weighted median q, using the corresponding actual P vertices. Split each distribution into two halves, allowing weight at the median to be split as needed. A record then has four possible quadrants, with the first coordinate on either side of p, the second on either side of q. For a split atom distribute its weight in the proportions producing the two marginals. The row and column sums are \(W/2\), so two opposite quadrants each have weight at least \(W/4\).

Assign a whole component to red or blue independently and fairly. In the first of these quadrants retain red records, and in the other retain blue. If the respective quadrant masses are a and b and individual component contributions are \(a_C,b_C\), the expected product is
\[
                 \tfrac14\big(ab-\sum_C a_Cb_C\big)
                    \ \ge\ \tfrac14 ab\big(1-\alpha/\max(a,b)\big)
                    \ \ge\ 11ab/64 .
\]
Here \(\max(a,b)\ge W/4\ge1/80\). Thus some coloring retains at least \(11/64\) of each quadrant's mass, since each retention fraction is at most one. In particular each list retains at least \(11W/256>1/512\). An unsplit original record has at least the fractional mass counted. There is no use of a single component on both sides.

Extend each selected passage to p and q along P. The left and right extensions are on opposite sides of the original gap. Across the two families they use opposite sides of each median, allowing a common actual median only. The resulting supports are disjoint away from p and q. Neither endpoint is among the counted markers in the off-P components. This proves the assertion in this case.

## 4. Low loads and a long bypass

Assume every gap load is below \(\beta\). Project each off-P component's weight onto its leftmost neighbor and keep P weights where they are. The total projected weight at any index is at most \(\alpha+\beta\), since all components starting there cover its following gap. The case \(r\le2\) is therefore impossible.

Use as links every P chord and, for each C, one real path joining its two extreme neighbors through C. Such links are internally disjoint from P and use different off-P components. Associate the closed span to each link. **Every interior index is strictly spanned** by some link, since deleting that P vertex cannot separate the two P flanks. A path joining the flanks without the vertex has a chord or an off-path excursion across the index.

If one link with ends \(v_a,v_b\) spans projected mass at least \(2/5\), take an index j of median mass on that closed interval. The strict subintervals \((a,j),(j,b)\) each contain projected weight at least \(1/5-2(\alpha+\beta)\). Retain only physical P vertices strictly there and components with whole interval in the respective strict subinterval. The additional loss is at most \(\beta\) per side by the load at its last gap. The spanning link uses no retained component, since its own component, if present, has leftmost index a.

Take \(p=v_a,\ q=v_j\). Use P up to q on one side, and the chosen link followed by P from \(v_b\) back to q on the other. Either side can include a particular retained marker in a component by replacing just the P arc between two of its contacts with a passage through that marker, by §1. All contacts are on the indicated arc. The two sides have disjoint interiors.

## 5. A chain of short bypasses

It remains to treat links of projected span mass below \(2/5\). Keep an inclusion-minimal subcollection strictly spanning every internal index. List the spans by increasing left end, writing \([a_j,b_j]\). No span contains another. Thus both end lists strictly increase, the first left end is 1, the last right end is r, and
\[
                  a_{j+1}<b_j,\qquad b_{j-1}\le a_{j+1}
\]
where the indices exist. The first condition is needed to cover the index \(b_j\). If the second failed the two neighbors alone would cover the open interval of j, contradicting minimality.

Take a global median index z. It is internal. Take a span \([a_i,b_i]\) strictly spanning z. Its projected mass is below \(2/5\), so it is neither the first nor the last. Let
\[
                          P_0=a_{i+1},\qquad Q_0=b_i,\qquad
                          p=v_{P_0},\quad q=v_{Q_0}.
\]
In particular \(a_i<P_0<Q_0<b_{i+1}\). The prefix through p and the suffix from q each contain projected mass at least \(1/10\). On each take the actual P portion, all chords there, and all components with whole interval there, with all their actual incident edges. The weight in each resulting graph is at least \(1/10-\beta\), by the gap load at the cut. Neither the ith nor the \((i+1)\)st link has its open support in these two graphs.

Add a formal edge \(v_{a_i}p\) to the prefix, using the existing one if present. The result is 2-connected. For deletion of an internal P site strictly after \(a_i\) the formal edge bypasses it. For any earlier one including \(a_i\), an earlier link strictly covers the site, and every earlier right endpoint lies at or before \(b_{i-1}\le P_0\). Each surviving whole component still attaches to the path after deletion of a P site, since it had two different labels. If a component loses an internal site, all surviving pieces attach to P by 2-connectivity of the original graph. These checks include deletion of a prefix end. There are at least three vertices, by the weight bound. In the same way adding \(qv_{b_{i+1}}\) to the suffix gives a 2-connected graph, using \(a_{i+2}\ge Q_0\) and all later links.

Consequently each prefix marker other than the two formal ends is on some \(p,v_{a_i}\) passage there. Such a path cannot use the formal edge since it has a third site. Append link i to q. Each suffix marker other than its two formal ends is on a \(q,v_{b_{i+1}}\) passage, to which we append link \(i+1\) back to p. The appended interiors are mutually disjoint and miss both graphs. Both lists have weight at least \(1/10-\beta-2\alpha\). This proves the theorem.

## 6. Whole private networks

Take distinct marker sites, one internal to each of N pairwise disjoint open networks, each connected with exactly two different outside contacts. For \(N\ge 2048\) the theorem gives a Cartesian product with at least \(N/512-2\) markers on each side. Discard both networks, if any, containing p or q internally. Every path through one remaining marker traverses its whole network between its contacts. For a given pair of requests the path on the other side cannot visit that network internally. If it did, it too would have to use both contacts. This contradicts disjoint interiors unless both contacts are p and q. In that event the second path would lie wholly in the first network apart from p,q, contrary to its different internal marker.

It follows that arbitrary single traversals of the two requested networks can be substituted simultaneously, still giving a simple cycle. If the network interiors are also nonadjacent, each side's complete family of alternative supports is disjoint off the common terminals from the other side. In fact the two requested sets of contacts occur on the original two paths and the open networks are disjoint. If each carries k independent unit changes, every request gives an interval of width \(2k\) on an actual cycle. Locations of the intervals can vary.

In a one-defect minimum with the **additional** fixed local private-network input, a linear list can be obtained by selecting successively with earlier open sites and contacts marked. At sufficiently large order and fixed k each choice costs a bounded number of marks. The later open sets are disjoint from earlier ones and have no edges to them, since all earlier exterior neighbors were marked. Thus a fixed pair of physical sites carries a quadratic compatible product for the whole population, even with unbounded degrees. The graph-theoretic theorem itself uses no local comparison, short marked returns, or hypothesis concerning Broken Chain.

## 7. What this does and does not pay

The two groups are selected after the graph is known. A chosen p or q can be deep inside a component of a prescribed balanced cut. Even with p and q specified afterward, an interior support set in this proof may omit incident edges going across to the other side. It need not be an entire chamber with only p and q as exits. No preservation of the ambient loss count on those sets follows. The selected markers on each side are individually accessible. They need not occur together on one path through that side.

Thus a uniform bound below quadratic on the product for **every** free pair with arbitrary disjoint open supports and unrestricted prices would already imply a ceiling. This is a different requirement from the [separator-specific ceiling ledger](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/CeilingImplication.md). No lower bound on the size of a particular separator follows here. A count of accessible markers does not give the same count of different lengths.
