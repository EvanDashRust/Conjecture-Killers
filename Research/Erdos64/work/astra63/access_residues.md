# Using changes on the two actual accesses to a spare

Use [the embedded assumptions](long_private_returns.md), with G the bare return core at the initial sparse cut C. Take a fixed K. Consider disjoint connected patches B in \(G-T\) of order at most K, each with two private links in G from distinct T sites to distinct sites \(u,v\) of B. These links have no other visit to T or B, are disjoint from one another and, together with their patches, are vertex-disjoint across the entire family. At a site w of each B keep a successful hanging component W at the cut C. These components have the [three physical sockets](folded_spacers.md#physical-reading-for-private-records), with the possible lead of length one from w to the spare. The maximum internal path lengths in the components tend uniformly to infinity. No other contact condition on B is imposed.

Let E be the set of all simple u,v lengths in B. Require \(|E|\ge2\) and put
\[
                    g=\gcd\{a-a':a,a'\in E\}>0.
\]
For one of \(j=u,v\), let F be the set of j,w lengths in B, just zero for \(j=w\), and write \(R=(F-F_0)\bmod g\) for a chosen \(F_0\in F\). Use the following test in the additive residue group:
\[
                           R+R\ \supseteq\ 2(\mathbb Z/g\mathbb Z).       \tag{1}
\]
The choice of \(F_0\) does not matter, since changing it translates the sum by an even residue.

**Theorem.** The number of these records passing (1) is \(o(m)\). In particular \(g=1,2\) always works. For \(g=3,4\) it suffices that an access to w from *either* endpoint can change by a nonzero residue modulo g. No separate third exterior correction edge from the packing is required.

This is a written extension of [the fixed-difference proof](fixed_gate_restriction.md) and [neutral residue grids](neutral_subgroup.md). The new correction uses the **two end accesses themselves**, each with the same actual spare and the same unfolded pole price as before. The argument does not allow changing an exit label after using that label to group paths.

## The two prices that may be far apart

Suppose a positive density survives. Use x,y for the tips in T, the x side witnessing (1). Denote the entire main price set through the two links and B by \(E'\), a translate of E, and its maximum by p. Select one fixed positive difference f after thinning, available at all retained records. Let Q be the greater maximum from the spare to an actual label, including the final label edge. Both maxima tend to infinity by the [cycle and vine check](short_exterior_connections.md#proof), and the smaller one is at least a constant times \(\sqrt Q\) for large Q. Both labels can be required to lie on A, discarding only \(o(m)\) records. For either off-A label, a path from x to the spare via B followed by that arm gives private adjustable access with a unit change to a sparse off-A set, impossible in positive density by [the private arm estimate](ui_scales.md).

The links have lengths at most p. If p stays bounded on a positive density, the x access is bounded, and two different main prices give a bounded nonneutral ear. Use [the short-ear test](bounded_patterns.md#the-short-ear-test). Hence we may assume \(p\to\infty\) uniformly. Take the label z realizing Q. From w reach a longest offered traversal through the patch at a first hit, possibly at w. This costs at most K and the hit is internal to the ear. Following the two sides gives from both tips to z the **same inner spectrum** translated by nonnegative amounts at most \(p+K+1\). The maxima sum to at least p. Both sides have f consecutive prices by [the three-socket run theorem](consecutive.md). These assertions concern individual alternatives. The two accesses need not work together in a single record.

Here are the scale deductions, checking the changes from an oriented opening to already private x,y tips.

* Write \(P=2^{\lfloor\log_2 p\rfloor}\), \(L=\log_2(2P)\). For any fixed j, discard \(Q\le p^2\log_2^j(2p)\) at cost \(o(m)\). Apply [the two side-price tests](side_ladders.md#statement) with J equal to 10. If the dyadic floor of Q is at most \(P^2/L^{3b+10}\), in the notation of that lemma, the first test applies, enlarging its fixed constant. In the remaining transition range, the fixed approach from x costs \(O(P)\), hence is sublinear by a fixed power of Q. Apply [the partner calculation](physical_intervals.md#bringing-the-circumference-down-to-the-arm-scale) to the long arms, as in [the transition proof](fixed_gate_restriction.md#the-main-and-transition-scales). The partner discards sum to \(o(m)\). The retained inner spectra have all gaps including the first \(o(Q/\log_2^a Q)\) at every fixed a, with the same inner spectrum at the other end. There are \(O_j(L)\) possible dyadic scales in that range. The side proof uses [the corrected pricing](side_projection.md#prescribing-the-price).
* Thus at P the costs for z outside both main bins and for light bin pairs are \(O_j(m/L^9+mL P^{-1/1000})\), summable in the tail. For the inner-bin overlay keep the heavy pairs defined **before** splitting by the second price. A light pair before splitting stays light. Heavy pairs number \(O(m/P)\) by the four-ear order test. Since \(z\in C\cap A\), drop tips within a sufficiently slowly growing distance of this sparse set in formal order, at cost \(o(m)\). Use the [inner-bin estimate](r1.md#targets-in-one-of-the-small-rail-bins) with both main tips globally private, as in [the sparse third-tip check](r2.md#a-counting-consequence-of-r1). This part uses the long price, the sum inequality for the two sides and separation, without a gcd assumption once the light pairs have been counted.
* Consequently one may take \(Q>p^2\log_2^j(2p)\) for j tending sufficiently slowly to infinity. Both label maxima now dominate p times every fixed log power. For the x arm with fixed access let D be its full dyadic scale. Then \(D\asymp Q\) and \(p\le\sqrt D/\log_2^a(2D)\) eventually at every fixed a. If \(Q>p^3\) there is power slack, otherwise the logarithms are comparable. The price and exposure tests of [the high-price proof](fixed_gate_restriction.md#the-high-price) apply directly. Indeed the long arm has boundedly many losses, fixed access \(O(p+K)\), and the [three-socket bin count](physical_intervals.md#three-sockets) gives \(O(m\log(2D)/D)\) ordered pairs. The label z differs from y, and y is globally private. The end-of-run comparison discards y in the target bin apart from \(o(m)\) records summed over D. The very different scales \(\log_2(2Q)>\log_2^3(2p)\) are removed by the first variant there with subexponential loss parameter. The [fixed-difference window test](fixed_difference_windows.md) then removes different paths and any shortfall at least \(p/\log_2^{1001}(2D)\), with a summable cost. None of these steps requires orienting a new power opening or appending a reference to y. The original use of those operations supplied the matching or bounded multiplicities that are automatic here.

Thus any proposed positive family has a positive subfamily with both tips on one actual packing path at distance s and
\[
 P\le s\le 3P,\qquad 0\le s-\min E'\le 3P/L^{1000},
                 \qquad \log_2(2Q)=O(L^3).                         \tag{2}
\]

## Correcting the end accesses

At a given P the bound is less than \(m/L^7\) eventually. Otherwise follow [the preparation and local closure](neutral_subgroup.md#local-closure) with \(H_0=\lceil P^2/L^{90}\rceil\). Thin by a constant factor for g, the residues of \(E'\) modulo f, the lower price modulo f of the selected f-pair, R, and the tip coordinates modulo f, using consistent orientations with x earlier. The placement of x on one side or the other costs at most a factor two by reversing the orientation of all paths. Use the ladders on disjoint matched bin pairs, with opposite tip orders. By (2) each bin had only constantly many possible opposite bins. Each module label admits price at least P from each tip, so both are outside the module's own main bins by optimality. There are \(O(m/P)\) distinct module labels, charging the two extreme ranks per ladder separately and using [the six-terminal forest](r1.md#a-six-terminal-switch-for-repeated-physical-contacts-on-a) on representatives for each label choice in turn with the extremes available as spare rungs.

The [subgroup connector](neutral_subgroup.md#supplying-the-subgroup) between extreme x tips of a long group covers every price of straight rail residue modulo g in
\[
                     [2H_0,(C_*-1)H_0]
\]
for any fixed sufficiently large \(C_*\). In detail its actual modulus is the gcd of f, all main differences and twice one main price, which divides g. Thus the displayed weaker claim follows. The connector uses the interior ranks, not the end accesses.

By [the cap comparison](neutral_weave.md#giving-both-ends-the-same-power), using one fixed finite successful folded pole from the contrary sequence, the module at rank i supplies a spare-to-label price \(D_i-t_i\), for a dyadic \(D_i\) with logarithm \(O(L^3)\) and
\[
                           5H_0\le t_i\le C_0 H_0 .
\]
Take a common \(D_i\) at cost \(O(L^3)\). Color the bins to keep all chosen labels off all retained rails at constant fractional cost. Fix a baseline access \(e_i\) from x to the spare using \(F_0\) and the possible lead. Keep one bit of \(t_i-e_i+x_i\). At least \(m/L^{12}\) ranks remain eventually. Make groups of \(\lfloor P/L^{22}\rfloor\) successive ranks in each ladder. Incomplete remainders cost \(O(m/L^{22})\), leaving \(\gtrsim m L^{10}/P\) whole groups, with more than enough intervening ranks for the connector.

For extreme ranks i,j of a group, assume \(x_i<x_j\). Then
\[
                  t_i+t_j-e_i-e_j-(x_j-x_i)
\]
is even, by the common bit. By (1) choose one increment to each access whose sum is this residue modulo g. They can be signed and have absolute values at most K. Denote the resulting actual accesses by \(e'_i,e'_j\). The required connector length
\[
                           t_i+t_j-e'_i-e'_j
\]
has the straight residue and lies in the displayed interval for \(C_*>2C_0+10\), since \(P=o(H_0)\). Append the two accesses and the **unchanged** unfolded module arms. Total price is exactly \(2D_i\). This is simple off the two labels, as each access meets its own module just at the spare, uses only its end tip on the rails, and misses every other record. The connector uses neither end rung. Equal labels are impossible by dyadic exclusion. The openings have private interiors avoiding all chosen labels across groups. Fixed-price projection charges only \(O(m/P)\) of them, a contradiction.

Summing the \(m/L^7\) bound in the diverging tail proves the theorem. [Lean arithmetic](TwoCuts.lean) verifies the two-change choice and exact price equality for moduli three and four. The [pinned output](two_cuts_lean.txt) does not certify the existence of the graph paths. The test concerns two private links to a patch. A path routed through the patch twice need not give these links at the prescribed entries.
