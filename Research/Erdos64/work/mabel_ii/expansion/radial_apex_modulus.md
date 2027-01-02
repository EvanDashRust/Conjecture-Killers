# A long punctured geodesic has a large common divisor on almost all short changes

2 January 2027 UTC. Let y be one actual vertex of a 2-connected graph X with no simple cycle of power-of-two length. We examine the metric in \(X-y\) between arbitrary neighbors of y. A single exterior contact to y is enough to select a working direction, even when that contact is usable only at one end of a changed route. No fold or comparison after deleting y is used.

## 1. The local obstruction

Take X simple of order \(n\le2N\) under strict one-defect comparison below N with z actual sites of degree below three. Require the rank, protected interval and local unit inputs of [the restart proof](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start). The [alternative crossing](restart_unweighted.md) is also sufficient. Let
\[
  P=P_0,\ldots,P_D
\]
be a geodesic in \(X-y\) between different neighbors of y. For example D can equal the worst turn price \(T(y)\) in [the turn calculation](expander_hub_moment.md#1-the-result), with the closing edges excluded.

Fix an integer \(k\ge1\). Use a sufficiently large scale
\[
                   r=\lceil C_{k,c}(1+z+n^c)\rceil
\]
for any fixed \(c>0\), or \(r=\lceil C_k(1+z+\Psi(n))\rceil\) with the [uniform rate inputs](restart_rate.md#1-result-and-input-choice), enlarging the coefficient inside \(\Psi\) as needed. Let \(B\ge1\) be an integer, and require
\[
                                D\ge C_k'(r+B^2).                 \tag{1}
\]
There is a consecutive interval I of at least \(D/200\) P positions, wholly between \(D/3\) and \(2D/3\), with the following property.

At site i of I test positive increments of replacements between \(P_i\) and some \(P_j\) in \(X-y\), in either direction on P. The replacement has price at most B and never visits P outside the closed interval between its ends. A nonexact simple P ear of length at most B **off y** is among these tests at both tips whenever in I. Then on I, except for at most
\[
                          O_k(B^2(r+B^2))                         \tag{2}
\]
starting positions, all the tested increments are multiples of a **single integer \(g>k\)**. An empty list of positive increments is permitted. In particular when \(B\le k\) the only tested replacements off the exceptional sites have length exactly their span. The result also holds separately on the middle of any subarc of P meeting (1), since §2 below supplies the exterior approaches from anywhere on P.

For \(z=O(1)\) and \(D\ge n^a\) at any fixed \(a>0\), one can take \(B=\lfloor D^\rho\rfloor\) at any fixed \(0<\rho<1/4\), with a power saving in (2). Take c small enough. The threshold for k is not claimed uniform as k increases. A bounded actual greatest common divisor among many frequently repeatable short changes on every macroscopic subinterval would therefore rule out such D. No proof of that extra premise in full generality is known here.

## 2. Access to y at every position

For every index i there is an index j at distance at most \(W=\lceil C_0 r\rceil\) in P coordinates and a simple path from \(P_j\) to y of price at most \(3r\) otherwise off P. Here \(C_0\ge100\) is a sufficiently large fixed number depending on the protected slope. Every point of that path apart from y can be reached from its tip in \(X-y\) at cost at most \(3r\).

Call a P time near if the site has X-distance at most \(3r\) from y. Both ends are near. If consecutive near times have gap l greater than a sufficiently large multiple of r, choose at each a shortest route to y and trim from y to the first P hit. Displacement of the hit from the near time is at most \(3r\), by geodesicity in the deletion. The two trimmed routes miss one another off y, as otherwise they give a path off y of cost at most \(6r\) joining P sites at distance at least \(l-6r\). Thus they close the intervening P segment to a genuine simple cycle.

Inside the gap farther than \(20r\) from its two ends use consecutive r-step windows, with less than r leftover. They are geodesic even in X, because they avoid the \(3r\)-neighborhood of y. Every replacement and every strict open-ball witness avoids y too. By geodesicity in \(X-y\), all replacements are independent of one another and of the unchanged pieces of P. They miss the two trimmed routes, since the distance off y to either trimmed tip would otherwise be at most \(4r\). The variable total length is at least \(l-42r\) and the fixed cost at most \(60r\). Each successful integer interval supplies upper price minus twice lower price at least \(\mu r/2\) by the restart conclusion, using lower tolerance below \(\mu/10\). All windows succeed for the chosen r. At sufficiently large \(l/r\) these intervals would therefore give a dyadic on one simple cycle. This bounds every gap, proving the assertion after enlarging \(C_0\) to account for the first-hit trim.

## 3. A choice of direction with all unit corrections

Take the midpoint coordinate w rounded down in the tested arc. There is a choice of orientation of P for which we can proceed **from y up to \(P_{w+3r}\)** by paths of all lengths
\[
                              b_0+[0,k]_{\mathbb Z},
                              \qquad 1\le b_0\le30W,             \tag{3}
\]
each missing all later P sites and all supported off y at \(X-y\) distance at most \(30W\) from \(P_w\). After reversing orientation, w denotes the same physical site. The following argument gives this even if every local unit test uses y internally.

Use \([w-3r,w+3r]\) as a terminal window, and start an edge wave on its middle \(2r\) steps. At each round adjoin every simple X cycle of length at most \(s=\lfloor r/(C_1\ln(2n))\rfloor\) sharing an edge with the current wave. Use at most \(C_2\lceil\ln(2n)\rceil\) rounds and choose \(C_1\) large compared with the fixed \(C_2\) so the total added length along any chain of generators is at most \(r/10\).

Every site reached, except for y, stays within distance \(r/10\) **in the deletion** of the initial middle section. Indeed a generator overlapping an edge has an ordinary point on that edge. Its vertices off y are still joined to this point along that generator with y removed, even if the common edge itself touches y. This also holds for every possible bounded local adjustment within the wave. The supports other than the original window therefore miss both window ends and the remaining P sites outside it by geodesicity in the deletion. In the estimate on adjustment supports one can add a fixed extra radius to \(r/10\), still less than \(r/5\) for large r.

Mark y if present, all original low sites present, and all sites missing an X incidence. By [the whole frontier inequality](expander_front_rank.md#1-lower-bound-for-any-edge-wave) some round has small enough marked fraction for [the local alternative](expander_local_alternative.md#1-the-local-alternative) with \(4k+16\) unit choices. Indeed the wave remains connected and has at least \(2r\) edges. The global rank at s is \(O(1+z)\) by taking a sufficiently high fixed power in [the rank estimate](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), as \(s\gg n^{c/2}\) and \(s\gg\ln n\). For the quantitative version use [the global rate](restart_rate.md#6-the-single-test-scale) taking the threshold in \(\Psi\) sufficiently large for the loss of the logarithm in s. In either case increasing the coefficient in r handles z. If the fraction always remained too high, the frontier inequality and hereditary linear edge bound would therefore give a fixed multiplicative increase at every round. Choose \(C_2\) sufficiently large and then \(C_1\) as above. This growth exceeds the total number of X edges.

Add a formal edge between the ends of the full window. As in [the unit-window argument](expander_geodesic_windows.md#2-why-a-seed-stays-useful), every designated edge of the wave can be retained on one simple cycle with this formal edge by [moving the marker](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices). The extra price is at most \(r/10\). At the bounded adjustable cycle supplied by the local alternative, join the marker portion to the better of the two arcs. At most two of the independent adjustments are lost at the contacts. At an open two-contact adjustment the cycle containing its incident edge runs properly between its contacts, since the marker ends are outside the whole bounded adjustment. The full nonport stars in these transfers ensure genuine simultaneous substitutions. Thus on removing the marker there is a terminal path with at least \(2k+2\) independent unit adjustments. The cost of every resulting path is at most \(7r\), using the fixed size of the adjustments.

Freeze any adjustment touching y, at most one. If y occurs on the resulting path there are two sides. At least k of the other adjustments occur on one side. Orient P so this is the side to the right window end. Use only that simple side, giving the prices and support in (3). All later P sites are missed by the angular clearance already proved. No extension through the other side is made.

If the path misses y, use it from left to right. Start at y using the §2 connector near \(w-10W\), follow P from that tip to \(P_{w-3r}\), then take the entire window path. The first connector misses the window since all its open sites are within \(3r\) of its own P tip off y, whereas the changes in the window off y are within \(2r\) of \(P_w\). It meets the initial P approach only at its tip. The window has no interior visits to the earlier P portion. Thus all the prices (3) occur on simple paths with the required clearance. The size condition (1) leaves room for this construction even when using a subarc.

## 4. All sufficiently frequent gains have a common divisor above k

Use the orientation from §3 and \(u=w+3r\). Take I from \(w+\lceil100(W+B)\rceil\) to \(w+\lfloor D/100\rfloor\) inclusive. Under (1) at sufficiently large coefficient this has at least \(D/200\) sites in the stated middle third.

Put
\[
                  J=4B^2+100W+k,\qquad M=J+2W+1 .
\]
For each increment \(a\in[1,B]_{\mathbb Z}\) list all its possible starts in I. Call a frequent if there are more than \((12B+3)M\) starts. Any list of at most M frequent values, allowing repetitions of one value, can be realized simultaneously on P after u. Indeed choose a different witnessed start for each demanded value at distance greater than \(5B\) in coordinates from the earlier choices. At each selection fewer than \((12B+3)M\) sites were excluded. Its old endpoint interval lies within B steps of the new start, and every vertex used by its replacement is at distance at most B from the same start in \(X-y\). Thus all chosen variations and their original spans are disjoint, and the tested paths avoid every other retained P site. They also avoid the §3 access and all its changes by the separation of I from w.

Suppose some values are frequent and their gcd g is at most k. Every multiple of g between \(B^2\) and \(M\) is a sum of at most M such values. To verify this, divide the values by g and use any one normalized value b as a modulus. All residues are obtained by nonnegative sums because these generators generate the whole cyclic group. Each can be reached with at most \(b-1\) terms by shortestness. In original units the price is at most \(B(b-1)\le B^2\). Complete by copies of the modulus value. Every term has positive integer cost, proving the count.

Take a power of two \(\Pi\in[D/8,D/4)\) and target the P position
\[
                              j_0=u+\Pi-J-b_0 .
\]
It lies between \(w+D/12\) and \(w+D/3\) by (1). From §2 there is a position j with \(|j-j_0|\le W\) and a closing arm from \(P_j\) to y of cost \(l\le3r\) otherwise off P. It misses every possible support of the changes just described, including the entrance in (3) off y, by the distance from its tip in the deletion. The original price with no increment is \(b_0+j-u+l\). Its shortfall to \(\Pi\) is an integer in \([J-2W,J+W]\). Use between zero and k units in (3) to reduce the shortfall to a multiple of g, still between \(B^2\) and M. The preceding selection pays the remainder. These are independent choices along the P segment after u and on the **one** actual entrance before u, with the true fixed final arm. They give one simple cycle of price \(\Pi\), a contradiction.

Thus either the frequent list is empty or its gcd exceeds k. In the empty case take \(g=k+1\). Pay for all starts of infrequent values by
\[
                               B(12B+3)M=O_k(B^2(r+B^2)).
\]
This proves §1.

## 5. Consequences for growth of the worst turn

At \(z=O(1),\ D\ge n^a\) as in §1 and \(B=D^{\rho}\) rounded down, this excludes a positive density of bounded nonzero changes in each macroscopic interval of P. In fact exceptions can be restricted to \(O_k(B^2(r+B^2))\) positions on the selected interval even if the list of possible through gains is unbounded outside the B test. All gains from a fixed collection of real, independently usable short excursions or chords are subject to the same divisor.

There is a direct obstruction to a common assumption on a possible proof of small \(T(y)\). Even when all the unit choices in the wave occur on genuine y approaches, it is not permissible to use them on a through traversal avoiding y. This proof uses one variable approach at the beginning and a different fixed one at the end. The remaining alternative of exact or large-modulus changes at all the surviving ordinary sites is not ruled out here.

Run `python -B radial_apex_modulus_check.py` with NetworkX. [The script](radial_apex_modulus_check.py) and [receipt](radial_apex_modulus_check.txt) include 2,939 angular edge-wave transfers, 2,047 positive-generator families, 4,421 price payments and 230 actual cycles with an entrance change and independent later changes. They use synthetic geometry without assuming high degree at the unmarked sites of the fixtures.
