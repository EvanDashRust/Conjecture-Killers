# Additive damage in the relative price mesh

2 January 2027 UTC. We use a worst limiting **relative** deficit at ordinary terminal pairs. A new local terminal problem is formed only in a genuine 2-connected block of strict comparison order, retaining the actual exterior on the original graph. When that block has no sufficiently high priced longitude, the bounded four-pair comparison applies. Separate positive-price passages account for components which would otherwise escape the block. A strict loss in the finite parity calculation closes the extremal argument.

## 1. Claim and inputs

Take X simple, dyadic-free, 2-connected of order \(n\le 2N\) under the strict numerical one-defect comparison below N. Let z count actual sites below degree three. Use [the metric estimate](metric_damage.md#4-application-to-damage) on either of its input branches at
\[
             T=z+n^c\quad(c>0\text{ fixed}),\qquad
             T=z+\exp(C\ln^{3/4}(3n))
\]
with the indicated sufficiently large fixed C on the quantitative branch. Use also the graph and signed-price inputs of [the local four-pair proof](expander_mesh_local.md), just at order strictly below N, and the [finite contact partition and physical assignment](../../astra63/strip_partition.md) with the changes below.

For each fixed \(\epsilon>0\) one has
\[
                      \boxed{b\le(1+\epsilon)a+O_\epsilon(T)}    \tag{1}
\]
at consecutive attained prices \(a<b\) for any one of the following.

1. Simple paths between fixed different vertices.
2. Cycles through a specified edge, also the list of all cycles.
3. Proper passages through a connected induced open region U across any cut of its actual exterior labels, provided the labels are in one connected component of \(X-U\). The open part is nonempty and lies entirely in U. Here a can also be zero and any gap may be used with a high price attained, including the union over all different label pairs. The cut separates true label names.

Constants may depend on c or the quantitative coefficient and all fixed comparison inputs. No bound on any vertex degree is used. This improves the product in [the one-scale mesh proof](metric_jump_mesh.md) when z grows. It does not supply an explicit threshold for the conjecture.

## 2. The ordinary extremum

Fix the branch of T and constants. Consider only ordinary fixed-pair prices for now. Put
\[
       \Delta=\sup\left\{\lim (b-a)/b:
                 a<b\text{ consecutive attained},\quad T=o(b)\right\},
\]
over sequences of admissible hosts, with zero included. If positive, there is a sequence attaining this limiting supremum, by taking a sufficiently late member of a sequence approaching it for each tolerance \(1/j\). One may require \(b\to\infty\). All numerical order and comparison conventions are uniform as in the hypotheses.

This choice provides exactly [the extremal input](expander_mesh_cells.md#1-required-ordinary-input), including in the smaller actual blocks. Indeed if a target m with \(T=o(m)\) is bracketed by a lower and an upper price, take the consecutive prices \(a'\le m\le b'\) if m itself is missed. A fixed violation of \((1-\Delta-o(1))m\) would give
\[
                   (b'-a')/b'\ \ge\ 1-a'/m\ >\Delta+\epsilon'
\]
for some \(\epsilon'>0\) along a subsequence with \(T=o(b')\). Compactness of these ratios contradicts the supremum. No induction is being assumed on smaller orders.

Suppose \(\Delta>0\). On the attaining sequence put \(g=b-a\), so \(T=o(g)\) and \(b/g\to1/\Delta\). Take the actual high path and [the collapsed interval](metric_jump_core.md#1-what-survives-inside-one-relative-gap). This step uses only the additive metric estimate. In particular the restricted interval has length at least three in g units, so \(\Delta\le 1/3\). Work inside the interval with both exterior flanks fixed up to their end joins. All jumps making the finite order tests are measured on the actual P. Any positive saving strictly below g would contradict the original gap.

Apply these steps in order.

* Use [finite strips](../../astra63/finite_strips.md) and [partitioning the paired intervals](../../astra63/strip_partition.md) on the restricted relation, with the choice of flat tolerance in [the strict slack proof](expander_mesh_parity.md#2-paying-only-the-charged-pieces). Obtain fixed pieces and the corresponding finite list of separated closed interior trims. Fix the ordinary endpoint offers and take the nonidentity formal assignment. The actual exterior links for that assignment can be selected before the longitudinal paths, with all possible extra switches for trim connections put on a finite list. Use the candidate selection of [the physical proof](metric_jump_mesh.md#4-one-simple-physical-path).
* Use [the two types of cells](expander_mesh_cells.md) to supply the weaker longitudinal hypothesis simultaneously on the needed trims. This is the only use of \(\Delta\) in the local prices. For large off-rail supports the proof uses [a proper detour with one freely landing end](expander_mesh_detours.md). Its price band proof uses only the additive metric argument, not (1). For small support regions the complementary argument retains local endpoint rungs and an actual crossing. Every resulting block test either uses [the four-pair cap](expander_mesh_local.md) or §2's extremal input. The exceptional order case is disposed of by the coordinate mass measure. This does not require counting boundary incidences by distinct sites in an arbitrary deletion.
* Apply [the charged-length calculation](expander_mesh_parity.md) and the actual joining conventions of the physical proof. At least one fixed positive piece is uncharged, and every nontrivial change saves strictly after the chosen margins and tolerances. The resulting simple path saves strictly between zero and g. This contradicts the gap.

Hence \(\Delta=0\), proving (1) for ordinary prices. In fact failure of (1) for a fixed \(\epsilon>0\) would give \(T=o(b)\) and limiting deficit at least \(\epsilon/(1+\epsilon)>0\).

## 3. Edges and label cuts

For a fixed-edge failure open the high cycle at that edge, forbidding it, decreasing both prices by one. With an unrestricted cycle gap prescribe any edge of a least high cycle. A denying sequence again has \(T=o(g)\) and bounded \(b/g\). Use the same collapsed interval, partition and controls as in §2, this time with zero ordinary extremum available for the local cells. Equivalently, use the actual positive limiting gap ratio in the weaker longitudinal target, since the ordinary input with zero implies that target. Restore the edge after receiving a simple path. This is impossible.

For the label cut suppose (1) fails, taking b the least high price. Use [the two virtual assignments](metric_jump_cut.md#2-the-two-assignments), [coverage, collapse and interior switches](metric_jump_cut.md#3-coverage-collapse-and-interior-switches) up to the existence of the short crossing, and [the endpoint check](metric_jump_cut.md#4-physical-endpoint-check). In these steps only the bisection and layer assertions at \(T=o(g)\) are required. In particular the preliminary projection cover uses a genuine return in the connected exterior, and the regular positive-height comparisons use real contacts. No product estimate for the number of switches times a local interval scale is needed.

Insert the joint cell argument in place of the earlier perturbation step. In its use of D retain the whole exterior H. The new positive-price detours, their protected crossings and every actual K lie in the permitted open part away from the original endpoint choices. The assignment at the start or finish can use the actual label of an exit only on that side's color as in the cited endpoint check. Thus we again get a simple legal passage with price in the forbidden gap. A gap in the union over all different label pairs is also a gap for any cut separating the two labels of a least high passage. This proves (1).

Consequently [the price graph and exterior receiver tests](metric_jump_cut.md#5-the-price-graph-of-all-labels) apply with T in place of the product error. This is a scale improvement for positive-price demands, not an exact-cardinality assertion.

[Finite controls](expander_mesh_checks.py) exercise the additional steps. [Receipt](expander_mesh_checks.txt). The comparisons, limiting arguments and antecedent mathematical inputs remain written proofs.
