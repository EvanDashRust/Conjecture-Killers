# Changing the quotient circuit forces overlap of actual cycle intervals

2 January 2027 UTC. The residual class of [the weighted port separator](port_depth.md#3-consequences-for-the-lower-selection) can itself be charged. Many genuine turns with small maxima may have poor signed margins. They supply a unit of variation each at a low cost. We use a **sequence of different simple circuits** of a contraction. Their physical price intervals overlap even though the new circuit can introduce expensive turns. This removes the exceptional-cell term from the separator, at a subpower loss.

## 1. Result

Use X simple, 2-connected, dyadic-free, with \(n=|X|\le2N\), at most one low site, strict numerical comparison below N and independent sites of degree at least four. Require [the short span and bisection estimates](metric_damage.md#4-application-to-damage) at subpower cost, the [cell price inputs](port_depth.md#2-a-circuit-estimate-across-all-price-scales), the [metric editing proof](port_asymmetric.md) and [the width bound](width_wave.md#1-the-comparison-to-be-proved) at every fixed polynomial scale. These are all on the original X or under the indicated separate order guards. The projection step has no minimality hypothesis on the contracted graph.

Take an arbitrary list of pairwise vertex-disjoint induced 2-connected cells \(K_i\) of order strictly below N. Let \(v_i,w_i,z_i,b_i\) denote their orders, bag sizes, actual internal low counts and numbers of **inside** sites seeing the exterior in X. Assume
\[
                 b_i+z_i+1\le C_1 w_i,\qquad
                              v_i\ge C_2(1+z_i)                 \tag{1}
\]
for a fixed \(C_1\) and a sufficiently large absolute \(C_2\) from the unit test. In particular (1) holds on disjoint cells as in [the nested lower selection](nested_lower.md#1-physical-statement-and-the-returned-alternative) at growing scales. There is no lower bound on any of the cell price exponents, their relative sizes or the width of the largest cell. The cells need not cover nearly all of X.

Write V for their union and S for the **different** neighbors of V in \(X-V\). Put
\[
                R=\max(1,\max_i b_i),\qquad A=R+|S| .
\]
Compress the cells and each component of the exterior \(X-V\) separately to obtain a multigraph, omitting loops. Then
\[
       \boxed{\begin{split}
          &\text{every simple circuit has length at most } A n^{o(1)},\\
          &\text{the maximum circuit bill of [port depth §1] on cells alone}
                                            \ \le\ A n^{o(1)}.
       \end{split}}                                               \tag{2}
\]
Here the second bill is [the sum of the actual port counts at different-site turns and one per coincidence](port_depth.md#1-a-finite-graph-fact). Consequently a separator on at most \(A n^{o(1)}\) real sites balances any weights on V, apart from components lying in one cell. If V covers at least three quarters of an induced parent F of order m containing V and every cell has order at most \(m/2\), then
\[
                       \boxed{\alpha(F)m\le (R+|S|) n^{o(1)}.} \tag{3}
\]
All exterior labels in S here are counted in X. Section 6 gives a version with just the neighboring sites in the parent and the inherited boundary. The conclusion costs neither the sum of all \(b_i\) nor a factor for the number of cells. The need for disjoint physical cells remains.

## 2. One physical lower price at every turn

Fix one representative interpart edge per adjacency. We may require any specified circuit of length at least three by using its chosen edges. Circuits of length two already have cost at most \(2R\) on cells. The simple graph F' of adjacencies has bisection at \(n^{o(1)}\) by [projection](shared_power_cut.md#1-a-projection-lemma), since we have **also** contracted all exterior components. The subpower factors will be uniform in the choice of representative edges.

For any simple circuit C of F' let l be its length. Use the induced pair of inside sites at each part as its two contacts. A coincidence has only price zero in this test. At exterior names use the shortest internal route. By [the port-distance lemma](cell_turns.md#1-the-interior-distance-at-actual-ports), each such route costs at most s times the number of inside contacts of that exterior component, where \(s=n^{o(1)}\) is the short generator length in X. These numbers sum to at most \(|S|\). There are at most \(|S|\) exterior names. An empty collection of cells can simply be omitted.

At distinct inside sites of a cell use the entire terminal menu with extrema \(d_i,p_i\). Constants c and \(\gamma>0\) are chosen as in [the slope test](port_depth.md#2-a-circuit-estimate-across-all-price-scales). Classify by this pair alone, not by the other visits of the circuit.

* If \(p_i\ge C_*(1+z_i)\), call the turn large. Then
\[
      p_i-2d_i\ge\gamma p_i,\quad
      |\mathcal L_i|-1\ge c p_i,\quad 1\in\mathcal L_i-\mathcal L_i .
\]
Its baseline price is \(d_i\le sR\).
* Otherwise call it small. There is a pair of prices differing by one, by [the fixed label test](shared_label_connectivity.md#1-the-statement), because the whole cell is the through core and \(v_i\ge C_2(1+z_i)\). Take as baseline the lesser of one such pair, chosen once per fixed unordered turn. Both prices are at most \(n^{o(1)}\). Indeed the circumference of \(K_i\) is at most \(2p_i\) by disjoint approaches and hence below \(2C_* C_1 w_i\) by (1). The [host width result](width_wave.md) gives \(w_i\le n^{o(1)}\) and so also \(p_i,b_i\le n^{o(1)}\). If this last subpower price and port bound is assumed outright for small turns, no width result is needed.

Write \(B(C)\) for the sum of all these baseline prices including zero turns and the chosen exterior prices, **plus l for the joining edges**. It is a genuine simple cycle length. It is at least l. At least \(l/2-|S|\) visits are distinct-site cell turns because two coincident cell turns cannot be consecutive by independence of high sites. Every choice in the product of the stated menus produces one simple physical cycle. There is no matching of exterior labels left to select.

## 3. The baseline bill and a long interval near it

Uniformly on **all** C, including short ones, we have
\[
                            B(C)\le (l+A)n^{o(1)}.               \tag{4}
\]
To see this group the large turns into the bands of ratio \(1+c/2\) from [the all-scale bill](port_depth.md#2-a-circuit-estimate-across-all-price-scales). In each band the largest gap is no larger than the smallest maximum. Use [the overlap lemma](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus) with trimming fraction \(\theta<\gamma/6\). Set aside bands having fewer than \(C_3/\theta\) members at a sufficiently large fixed \(C_3=C_3(c,\gamma)\), and let P denote the sum of the other large maxima. For those retained, adding the per-band intervals gives every integer between
\[
                   \sum d_i+\theta P+O(\ln(2n))
               \quad\text{and}\quad (1-\theta)P-O(\ln(2n)).
\]
The sum is over retained visits. The rounding terms are at most one per end per band. Each retained band has a nonempty interval by the slope and size threshold. For no retained band use the singleton zero. Set aside at most \(O(\theta^{-1}\ln(2n))\) large visits, charging just their minima. Hold small and exterior turns at their baselines. By dyadic exclusion,
\[
               (\gamma-3\theta)P
                   \le l\, n^{o(1)} + O\big(s|S|+
                                  s R\theta^{-1}\ln(2n)\big).   \tag{5}
\]
The factor on l includes all small prices. This gives (4) by first using a **constant** \(\theta\).

Now fix \(0<\epsilon<1\), and take \(l\ge n^\epsilon A\). Use instead \(\theta=n^{-\epsilon/3}\). The finite overlap lemma has threshold \(O(1/\theta)\) at fixed c, so (5) applies verbatim and yields \(P\le l n^{o(1)}\). The lower end of the new interval is at most \(\theta P+O(\ln(2n))=o(l)\) above \(B(C)\), and at least the baseline. Include the unit pair at every small turn, independently extending just the upper endpoint. All but \(o(l)\) of the at least \(l/2-|S|\) indicated turns are small or retained. Each retained maximum contributes at least \(p_i/3\) width before rounding, by the slope. We have an actual interval \(I(C)\) with
\[
                  B(C)\le\min I(C)\le B(C)+o(l),
                    \qquad \max I(C)\ge B(C)+l/10 .             \tag{6}
\]
Every appearance of \(o(l)\) is uniform in this range. The baseline itself need not be in \(I(C)\).

## 4. Charging discarded turns by the new edges

Take a shorter simple circuit \(C'\) in F' and put
\[
                       u=|E(C)-E(C')|,\quad v=|E(C')-E(C)|.
\]
The weighted estimate needed is
\[
               |B(C)-B(C')|\ \le\ (u+v A)n^{o(1)} .             \tag{7}
\]
It would be costly to charge every old edge at the maximum port count. Instead decompose the symmetric difference into edge-disjoint simple circuits. There are at most \(v+1\) such circuits. Each one consumes a new edge except possibly the entire old C if the two cycles share no edge. In particular \(v\ge1\) since a proper subset of C has no cycle, so this cost is at most \(2v\). The sum of their lengths is \(u+v\).

Whenever both incident old edges at an old vertex belong to the difference, and it is not an endpoint of a new edge, the degree there in the difference is two. The **same unordered turn** therefore occurs in one of the resulting circuits at the same baseline price, regardless of how the other incidences were paired. Such old prices sum to at most \((u+v+v A)n^{o(1)}\) by (4) applied separately to each circuit. Every other changed old turn is at an endpoint of a new edge. Indeed with exactly one old edge lost the remaining edge belongs to \(C'\), which must continue through a new edge there. All changed or introduced turns of \(C'\) likewise meet new edges. At most \(2v\) sites have to be counted on either side in this last step, each at price at most \(A n^{o(1)}\) by §2. Unchanged turns cancel, and the difference of joining-edge counts costs at most u. This proves (7). Decomposing the even subgraph was used only to **pay a sum**. A dyadic from (5) or (6) would be on a single lift from one circuit.

## 5. A continuous range of true cycle prices

If \(l\ge n^\epsilon A\), perform [one asymmetric shortening](port_asymmetric.md#1-statement) in F' with \(\delta=\epsilon/20\). It gives
\[
            u\le l n^{-\delta},\qquad v\le n^{5\delta}.
\]
In particular \(|C'|=(1-o(1))l\) and (7) gives
\[
             |B(C)-B(C')|\le
                  l\big(n^{-\delta}+n^{5\delta-\epsilon}\big)
                                n^{o(1)}=o(l).
\]
If both circuits are above threshold their two intervals in (6) intersect. The physical baselines need not decrease, and neither lift need contain any particular chosen path of the other.

Starting at any circuit above threshold, continue until the first step below it, which must occur since the number of logical edges strictly decreases. The **last circuit still above** threshold has at most \(2 n^\epsilon A\) edges by the edit bound. Its interval begins at most at \(n^{\epsilon+o(1)} A\) by (4) and (6). The union of all intervals down to this one contains every integer from there through at least the original circuit length if that length was larger. A length above \(n^{2\epsilon} A\) would therefore give a power of two on one simple physical cycle. The first bound of (2) follows since \(\epsilon\) was arbitrary.

## 6. Real separators and changing the parent

For a circuit on cells alone the sum of the small port counts is at most its length times \(n^{o(1)}\). Every large-turn count \(b_i\) is \(O_{C_1}(p_i)\) by the centroid and circumference comparison in [the weighted test](port_depth.md#3-consequences-for-the-lower-selection). Use (5) with constant \(\theta\) on the retained bands and \(O(R\ln(2n))\) on the others. The sum at all different-site turns is \(A n^{o(1)}\), and at coincidences use just the circuit length. This proves the second part of (2), since each particular circuit retains its actual edges in some representative choice.

Use [the ordered depth-first decomposition](port_depth.md#1-a-finite-graph-fact) on the names of the cells alone. Its centroid separator has size \(A n^{o(1)}\). Add S, charging those sites only once. This proves the physical separator statement and (3) by the same union test as (8) of [that calculation](port_depth.md#3-consequences-for-the-lower-selection). In particular a polynomial parent expansion bill cannot coexist with both a power saving on the largest inside boundary and a power saving on the number of different outside neighbors. No fixed price band was required.

If an induced 2-connected parent F has \(n^{o(1)}\) internal low sites, the S in (3) may just count **neighbors in F**. Apply the quotient construction starting on F. High vertices are still independent. The bisection and full short span at subpower prices follow on F from [metric damage](metric_damage.md#4-application-to-damage) and [the global rank estimate](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), with powers measured in the original n. For example use \(s=n^\delta\) with any fixed \(\delta>0\) and take Q in that estimate larger than \(2/\delta\), yielding integer codimension zero eventually. If s exceeds the order just use all cycles. The width implication on the small turns is applied in X as before. The new b counts can also be measured inside F, provided (1) is retained. A subpower number of its inherited marks covering all previous losses suffices. With a polynomial number of inherited losses this last change of host is not justified here.

See [the finite controls](port_transition_check.py) and [receipt](port_transition_check.txt) for baseline changes, degree-two retention in the symmetric difference, the two trimming scales and the asymmetric bounds. The metric input is a written deduction.
