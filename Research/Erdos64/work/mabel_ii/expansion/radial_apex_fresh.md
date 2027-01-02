# Every fresh component at a long turn has a short approach to the actual hub

2 January 2027 UTC. The [large divisor at a punctured geodesic](radial_apex_modulus.md) is a statement about short through moves. We now apply it to an **entire connected component** meeting that path, even if the component extends to a remote part of the graph. The number and degrees of its other contacts are unrestricted.

## 1. Local assertion

Let X be simple, 2-connected and dyadic-free on \(n\le2N\) sites, with at most one site below degree three and the strict numerical comparison. Fix y and a geodesic P in \(X-y\). Let \(\tau_s(X)=0\) for some integer \(s\ge3\), meaning the simple cycles of price at most s generate the binary cycle space of **X**. Require [the local alternative](expander_local_alternative.md#1-the-local-alternative) at fixed k with its stated inputs, marking extra sites also, and take n sufficiently large.

Fix any desired number \(k\ge1\) of independent unit changes. There are constants \(C_k\) and \(g_0>2\) with the following property. Put
\[
           R=\lceil C_k s\ln(2n)\rceil,\qquad B\ge 10R.
\]
Call a P site x fresh if every P position within \(2R\) of it is internal and is subject to this rule for the **same** integer \(g\ge g_0\). For every P ear at that position of price at most B avoiding y, the price minus the P span is a multiple of g. Equivalently one can impose the rule for all simple replacements meeting no other exterior P position. The latter is the available rule in the application. Here the proof needs only ears including possible chords.

For a component W of \(X-(V(P)\cup\{y\})\), use all its actual incidences to P and y. Take **any** fresh P site x incident to W. Then, apart from at most \(O_k(1)\) such pairs in the whole graph,

1. W sees y. There is a simple proper x-to-y passage of price at most R through W.
2. For some P site \(x'\) within R of x there is either a power-price passage to y through W of price at most \(g_0/2\) or a proper passage through W giving k independent unit changes, with all these prices at most R. The last label is y throughout.

No choice of the particular first edge at x is prescribed. The second conclusion does not assert that a **power** below R always occurs. In particular the unit choices may live beyond a joint in an expensive private arm.

## 2. Each locally connected open test has few P contacts

Take any connected open subgraph F of W near x, with some actual incidence edges to P and to y. Here 'near' requires each of its used P contacts to lie within \(2R\) coordinates of x. If v is the number of its open vertices and k' the number of distinct used P contacts, then for every fixed integer \(l\ge2\) with \(4l+4<g_0\) and \(B>4l+4\),
\[
                           k'\le 2+2v/l .                        \tag{1}
\]
We use no degree condition on F.

Choose one ordinary foot of each different contact, including its incidence. In a ball of radius \(2l\) inside the open graph F there cannot be feet of three contacts. Otherwise take a shortest-path tree in that ball with its three contacts appended as leaves on the selected incidences. Prune to a tripod. The prices between the three P contacts are at most \(4l+2\). They pay at least their corresponding P spans by geodesicity off y and equal their spans modulo g. Thus they equal those spans exactly. But the sum of the two through the middle contact exceeds the extreme-to-extreme price by twice its positive leg. Each of these three prices uses just one proper passage between different P sites. None passes internally through a label.

Select a maximal set of chosen feet at mutual F distances greater than \(2l\), identifying a repeated foot first. Their \(2l\)-balls cover the chosen feet. For two or more selected centers each disjoint l-ball contains at least l vertices by following a shortest path to another center. This proves (1) including the one-center case.

## 3. Grow the open part, ending each passage at its own labels

Use as labels the actual P sites and y. The parity of incidences from x into W is nonzero on the X cycle space, since x has another edge on P and \(X-x\) is connected. Some s-short simple X cycle has odd parity there. Follow it through the W incidence at x to its next label. It cannot return to x first, by oddness. This gives a true proper passage of cost at most s. Start the test with just this passage, retaining its ordinary vertices as the connected open graph.

At each step let v be an ordinary vertex of the test with a missing X incidence. The parity of all currently tested incidences at v is nonzero on the X cycle space by 2-connectivity, and so a short generator makes a mixed turn there. Take one such generator per v. If it meets at least two different labels, add just the portion between consecutive label hits containing this turn. This is a proper path in W with both incident edges of the turn, and one of those edges was in the test already. If the generator meets at most one label, adjoin the entire cycle. Its ordinary vertices are in W and are connected to the old open part through v. Use all these additions simultaneously for the next **edge set**. The open part stays connected.

We check two invariants after j rounds, including j equal to zero.

* Every ordinary site reached and every P label used can be reached from x through W, or by the trivial path for x, at cost at most \((j+1)s\). For the induction reach v along the existing graph, then follow the new portion or cycle in the appropriate direction without passing any other label. On a cycle with one label the remaining ordinary path is connected. Erasing loops gives the cost bound. Each new P label is therefore within \((j+1)s\) of x in P coordinates.
* Every test edge occurs on a proper passage between different labels inside the test of price at most \((j+1)s\). An added proper path already has this property. For an added cycle with at most one label, use the old witness of its shared edge. Replace a portion of that witness by the arc of the new cycle containing the desired new edge between consecutive hits on the witness. The ends are different since an edge was shared. The resulting path is simple. If it uses a new label internally, split it at that one label and take the side containing the desired edge. The label was outside the old witness, so the new two endpoints are different. This verifies the assertion even when a generator visits y. There is no independent-traversal assertion for the many edges added in a round.

In particular every missing ordinary star can be used, and the number of newly added edges is at least half the number of ordinary vertices with missing stars. No rank charge for the number of incident edges at a label is required.

## 4. Eventual alternatives inside W

Use the fixed local alternative with at least \(4k+12\) changes. Let its marked fraction threshold be \(\alpha>0\), reduced to at most \(1/10\). Choose l so \(2/l<\alpha/10\), then a fixed \(v_0\) so \(10/v_0<\alpha/10\) and larger than the order cutoff of the bounded alternative, then \(g_0>10(v_0+l+1)\). Increase \(C_k\) and the lower bound on n as needed.

At v ordinary vertices with \(v\ge v_0\), mark every label used, all missing ordinary stars, and the one possible original low site if present. Equation (1) makes the label count at most \(3+2v/l\). Unless the local alternative applies, at least \(\alpha v/2\) ordinary sites therefore have missing stars. The edges in the test number \(O(v)\) by hereditary linear sparsity at order \(n\le2N\). Thus the edge count grows by a fixed factor \(1+\xi>1\) at the next step. At \(v<v_0\), until every ordinary star is present the edge count grows at least by one and stays below \(O(v_0)\) in that range. Consequently within \(C_k'\ln(2n)\) steps one of the following occurs, since X has \(O(n)\) edges. Choose \(C_k'\) and then \(C_k\) so \((j+1)s\le R/2\) throughout these steps. This verifies the location premise of (1).

**Bounded adjustment.** For the small adjustable two-contact set, its open part avoids all marks. Take a witness of a test edge meeting it. The witness is a proper passage by §3 and its ends are labels, so it traverses that set once, and can be changed between its two contacts. For a small adjustable cycle consider the following two possibilities.

* If at least two actual labels occur on that cycle, split at the successive label visits. Every retained adjustable body has unmarked open part by [the marked version of the local alternative](expander_local_alternative.md#2-a-bounded-actual-test-with-its-own-marks). Thus every adjustable transit lies on a single such arc, including a possible label at a port. On any arc between two P labels, even one unit change contradicts the common divisibility, since all the options remain proper and cost at most B. Therefore y is on the cycle and all the changes are on the two arcs incident to y. One arc supplies at least k.
* If there is at most one label on the cycle, choose an edge and its §3 witness. In the witness adjoin the formal edge between its different label ends. On the resulting circuit retain the portion containing that edge between successive hits of the adjustable cycle. They are different since the two cycles share an actual edge. Complete this portion by the better complementary arc of the adjustable cycle. At most two bodies are affected at the contacts. The retained bodies have full open stars, so the fixed portion cannot enter an unused alternative inside one of them. Remove the formal edge. This gives one simple path between the two original labels, with at least \(2k+4\) independent unit adjustments. There can be at most one new label internally and it cannot occur inside a variable body except at a fixed port. Split at it if present, retaining at least k choices on one proper passage.

All new prices are at most \((j+1)s+O_k(1)\le R\), including every combination used here. A proper passage with both ends on P is impossible by the common divisor at its tips. Hence the actual passage is between some \(x'\) on P and y. The coordinate bound on \(x'\) follows from §3. These choices need not start at x.

**Small saturation.** If all ordinary stars are present at \(v<v_0\), we have the entire W and its original incidences by connectedness. Omit a component containing an original low site, which costs at most \(2v_0\) starts in all. Indeed there is at most one such component, and any ordinary vertex has at most two contacts with P by angular geodesicity and square exclusion. Merge all the labels together, keeping every incidence. There are at least two into different label sites by §3. A duplicate gives price two. Otherwise the new graph is of order \(v+1<N\), the merged degree is at least two and all other sites are full, so strict comparison gives a dyadic. This yields a proper price at most \(v+1<g_0/2\) between distinct actual labels. If both are P sites its price equals its span by the congruence and short cost. This would give a cycle of twice the power, since the open part misses P. Thus one end is y, proving the second alternative in §1.

In both cases a y incidence has occurred in the actual edge wave. The path invariant from x to the ordinary endpoint of that edge, followed by the edge, proves the first claim as well. This proof never assumes connectivity of X after several anchor deletions.

## 5. Application at polynomial turns

At an actual 2-connected minimum or lobe use the [short rank theorem](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), choosing \(s\le n^b\) for any fixed \(b>0\) at large order. It gives \(\tau_s=0\) since the original low count is at most one. On the [quantitative inputs](restart_rate.md#6-the-single-test-scale) one may use \(s=\lceil\Psi(n)\rceil\). In particular in this latter case \(R\) is still bounded by a possibly enlarged \(\Psi(n)\).

For any fixed \(a>0\), assume \(D\ge n^a\) on the chosen angular geodesic. Fix \(0<\rho<1/4\), take \(B=\lfloor D^\rho\rfloor\), and choose \(b\) and the analogous power c in [the punctured modulus proof](radial_apex_modulus.md#1-the-local-obstruction) sufficiently small relative to \(a,\rho\). Use that proof at initial correction count at least \(g_0\). It supplies a macroscopic interval and an exceptional set E with
\[
                    |E|\ll B^2(r+B^2),\qquad
                    R(|E|+1)=o(D),\qquad R=o(B).
\]
The last two inequalities follow using \(r,R\le D^\nu\) at any prescribed small fixed \(\nu>0\), in particular \(\nu<\min(\rho/2,(1-4\rho)/4)\). Removing the \(2R\) collars of those positions and of the interval ends leaves all but \(o(D)\) sites of the interval fresh. Thus at almost every such site, **every** incident ordinary component is also incident to y and offers a short individual passage to y. At no cost did a single incidence at one fresh name require its actual degree to be counted. The same statement holds inside the middle portion of any sufficiently long subarc, with its own choice of orientation and divisor. This still permits many expensive least powers at a shared vertex.

See [the large-component alternative](radial_apex_arms.md) and the [joint finite checks](radial_apex_arms_check.txt). The calculations check the tripod and connector geometry separately from the fixed local alternatives and the asymptotic extraction.
