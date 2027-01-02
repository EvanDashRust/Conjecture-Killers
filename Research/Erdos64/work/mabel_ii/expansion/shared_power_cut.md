# A power bound for cut prices and for paths on compressed graphs

2 January 2027 UTC. The metric hypothesis of [the power bound at an attained price](metric_price_power.md) survives some compressions of the ambient graph even when degree and minimality do not. A connected exterior can be represented by two terminal names and a single formal edge. In particular a proper cut test pays **no diameter charge** for the outside.

## 1. A projection lemma

Say X has the bisection estimate at \(T\ge1\) when every vertex on any geodesic is within distance T of every simple path with the same ends. The comparison path may be a walk because loop erasure only discards sites.

Let G be a second finite connected graph. Suppose a map \(f:V(X)\to V(G)\) sends adjacent vertices to sites at distance at most L in G. For each vertex of G choose a representative in X mapping to it. Suppose every simple path R in G has some **walk** in X between the representatives of its ends whose image lies at distance at most h from R throughout. Then G has the bisection estimate at
\[
                        \boxed{3(LT+h)+L .}                    \tag{1}
\]
Indeed take a G geodesic P and a comparison R at the same endpoints. In X take a geodesic Q between their representatives. By both lifts, the image of each Q vertex is within \(A=LT+h\) in G of both P and R. Project the successive images onto P within A, using its two exact ends for the two extremes. Consecutive projected positions differ by at most \(2A+L\) steps along P, by geodesicity. Hence every P position is within \(A+L\) of one of these projections along P, by taking the first projection reaching or passing that position. It is within \(3A+L\) of R in G.

For example contracting any partition into connected vertex sets to its simple quotient works at \(L=1,h=0\). Crossing edges lift individually and a joining walk in the vertex set connects any two landings. Another example is the torso on a set S, keeping the induced graph and filling every boundary of a component off S by a clique. Send each component to one of its boundary vertices and lift any added edge by a path inside that component with its two real incidences. This works at \(L=h=1\).

## 2. Proper passages with chosen endpoint colors

In X take a connected induced nonempty U with true exterior labels \(Y=N_X(U)\setminus U\) partitioned into nonempty \(Y_0,Y_1\). Require all labels of each class to be in one component of \(X-U\), allowing the two components to coincide. Write s for the least transverse price, meaning a path between the two colors with nonempty open part in U. If X has bisection at T, take any attained transverse price m and one realizing path P. For an absolute C set
\[
                            G_m=Cm^{4/5}T^{3/5}.
\]

* With both classes in one exterior component, every \(m>G_m\) admits a strictly shorter transverse path dropping at most \(G_m\) of the undirected edges of P.
* With the classes in separate exterior components, the same holds if \(m-s>G_m\).

In particular consecutive transverse prices \(a<m\) satisfy
\[
                              m-a\le G_m.                       \tag{2}
\]
With the connected exterior the test also permits \(a=0\) just below the first price. There is no limit on the number of labels, on their degrees or on the matching number at this cut.

Keep the induced U and add two terminal names \(e_0,e_1\). Each ordinary site with an incidence to a label of \(Y_i\) is joined to \(e_i\), collapsing duplicates. Add the marker \(e_0e_1\) just when the exterior connects both colors. Keep the result simple. Every component off U has a label, since X is connected. Send all label vertices to their own names. In the separated case send each remaining outside site to the name of its component. In the connected case assign all remaining outside sites to either name. Keep U fixed. The estimate (1) applies with \(L=1,h\le1\).

In fact choose a representative label of each color. Incidences lift with their own actual labels. Connect these to their representatives in the relevant exterior component, and lift the marker if used by a walk between representatives. These exterior parts may overlap in a metric comparison. Their images stay within one step of the names they serve, since either both names are adjacent or each exterior component has just one name.

Apply the [metric power theorem](metric_price_power.md#1-statement) with this bisection estimate. In the connected case prescribe paths avoiding the marker. In the separated case use the ordinary test, whose distance between the two names is exactly s. The graph of the test need not be dyadic-free. Every resulting path uses one incidence at each of its two endpoint names and no other exterior incidence. Choose a real original edge on each such incidence, retaining the old one if the old abstract edge survives. Its interior in U is already simple, and its endpoint labels are distinct. Thus every shortening preserves all the counted edges physically. If \(m-s\le G_m\) in the separated case, the price assertion follows from \(a\ge s\). This proves (2).

In the ambient setting of [metric damage](metric_damage.md#4-application-to-damage), use its estimate for T before touching the exterior. In particular at bounded original damage and polynomial m we get \(m-a\le m^{4/5+o(1)}\) for every prescribed cut with the indicated connectedness. Under the additional [short-approach hypothesis](shared_anchor_cut.md#1-statement), fixed k changes are available within every fixed relative band. We do not infer from (2) that all these changes can be found within the much smaller window \(G_m\).

## 3. Choosing actual prices at a compression

Suppose X is a simple expansion of a graph on anchor sites. Each edge e corresponds to an actual network with just its two distinct anchors as contacts. The open sites of the networks are pairwise disjoint, there are no extra edges other than those of the expansion, and each network has a simple proper passage. Allow a bare edge, with no open site, as a network. Choose one actual passage for each edge. Let G be their union with only the selected edges. Assume G simple, including at parallel alternatives. A choice of one true path inside each network is made throughout the graph. No assertion on an abstract network without a lifting is needed.

Write \(t_e\) for the chosen price and \(d_e\) for the least price inside network e. Put \(A=1+\max_e(t_e-d_e)\). Then G has bisection at \((3T+1)A\). Moreover if all chosen prices are least, G is isometric on its sites and has bisection at T itself.

To see this, number the retained sites of the chosen passage in its own network from 0 to \(t_e\). An internal network distance between i and j is at least \(|i-j|-(t_e-d_e)\), by following the chosen path except on this portion and erasing loops. Thus the numbering is A-Lipschitz on those sites in the network distance \(d^e\), since different sites have distance at least one. Map any other network site v to the retained site at position
\[
                   \min\big(t_e,\ \min_i(i+A d^e(v,i))\big).
\]
The formula agrees with the numbering and is integer and A-Lipschitz on each network. All definitions coincide at the anchors. In particular this gives a retraction onto G at edge bound A. Use (1) with \(h=0\) by taking the genuine retained paths themselves. When \(A=1\), retracting any X path shows that distances of retained sites agree. A G geodesic is then an X geodesic and bisection holds with no extra factor.

For example if one network between x and y is an exterior marker, consider terminal passages in G avoiding that whole network. A passage of price \(m\ge2\) uses a single component of \(G-\{x,y\}\) for its interior. The two labels are connected outside this component by the retained marker. Apply §2 at that component, with the terminal labels individually fixed. A shorter result there again avoids the marker. The marker can be represented at its least price for the metric test regardless of the price used to close later. Thus at any polynomial price the exponent \(4/5+o(1)\) holds for this fixed choice of slot prices whenever T and A are subpower. Only the undirected edges used by the original path are counted toward the loss. In a cycle test through a protected marker one may restore its whole true passage afterward.

## 4. The graph on actual labels

Assume all labels are in one exterior component. With C from §2, take a real target \(t\ge(2C)^5 T^3\), increasing C to at least one. For every cut whose transverse maximum reaches t, some transverse price belongs to
\[
                    [t-2Ct^{4/5}T^{3/5},t].                    \tag{3}
\]
Indeed take the least transverse price b at least t. If it is strictly above t, the preceding price a, allowing zero, satisfies \(b-a\le C b^{4/5}T^{3/5}\le b/2\). Thus \(b\le2t\), giving (3) at a. The case \(b=t\) is immediate.

Consequently if t is at most half of the all-pair proper maximum, the graph of actual pairs admitting a proper price in (3) is connected. Every cut reaches t by [the two-sided approach to a maximum](metric_jump_cut.md#5-the-price-graph-of-all-labels). For a single cut, suppose in addition each pair across it admits true exterior prices on \(X-U\) containing one common interval \([l,u]\). If X is dyadic-free, there can be no power \(\Pi\) for which \(t=\Pi-l\) satisfies the displayed threshold, reaches at most the transverse maximum, and
\[
                                u-l\ge2Ct^{4/5}T^{3/5}.
\]
Indeed (3) selects a true pair at which one can pay the exact complement. The two simple paths meet only at that pair and the proper path has a nonempty interior.

[Finite checks](shared_power_cut_check.py) and [receipt](shared_power_cut_check.txt) test the distance estimate after contraction, exact transverse price sets, and the retractions with varying chosen lengths.
