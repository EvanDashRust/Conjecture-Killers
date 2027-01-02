# Local width and receiver concentration with only the actual low sites charged

2 January 2027 UTC. The [internal square bound](timed_square.md) can use a substantially smaller bill on a subgraph. A vertex retaining degree at least three need not be charged for omissions at all. We use two different hosts. The metric bag and the final price contradictions are in the original X. The activation waves use a block of the subgraph and pay its own remaining short-span codimension.

## 1. Statement

Use the hypotheses of [the two concentrations](timed_square.md#1-the-two-concentrations) and the [global logarithm version of the rank estimate](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) on physical blocks, at strict numerical comparison below N. In particular X is simple, 2-connected and dyadic-free of order \(n\le2N\) with at most one original low site. Take **any** physical subgraph G of X, induced or otherwise. Write
\[
         w=1+\operatorname{tw}(G),\qquad
               z=\#\{u\in V(G):\deg_G u<3\}.
\]
At \(w\ge n^\beta\), fixed \(\beta>0\), and \(z=O(w)\), let \(0<\tau<\lambda<1/2\) be fixed. In one 2-connected block K of G attaining its width, at least one of the following holds.

* An actual site has \(\gtrsim w/\ln^3(2w)\) short activated arms in K. Moreover
\[
                 \sum_{\deg_K u\ge c w/\ln^3(2w)}\deg_K u
                                 =\omega(w)
\]
on a sequence of this type, for sufficiently small fixed c.
* There are \(w^{1+\lambda-o(1)}\) or more short activated arms in K to sites of K-degree and linkage duration at least \(w^\tau\), receiving at least \(w^\tau\) arms each on the same minimum linkage.

The starts and open supports are disjoint and miss all receiving sites, as in that theorem. Each arm has a unit change in a bounded private network, here with its open stars full in **K**. No claim of retaining arbitrary additional X incidences is made. K degree and the stated distinctions among sites transfer to G by inclusion. Thus at every fixed \(0<\tau<1/2\),
\[
  w\le(1+\Delta(G))^2 n^{o(1)},\qquad
                  \sum_{\deg_G u\ge w^\tau}\deg_G u=\omega(w)   \tag{1}
\]
in this regime. At arbitrary z we also have
\[
                         \boxed{\quad
                w\le(1+z+(1+\Delta(G))^2)n^{o(1)} .\quad}       \tag{2}
\]
In particular a subgraph with \(\alpha(G)|G|\) polynomial in n and \(z=O(\alpha(G)|G|)\) meets (1) by the centroid comparison, regardless of the number of its missing original stars.

## 2. The charge on a width block

Take a width-attaining block K. At polynomial w it is 2-connected. Its actual low count \(z_K\) is at most \(z+4\) by [the one-joint argument](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound). Indeed each newly low site has a component off K attached only there. It contains a G-low site, or its order is at least \(N-1\) since restoring its joint, then pruning that site if a leaf, would give a forbidden smaller one-defect example. Different newly low sites use disjoint components and the ambient order is at most \(2N\).

Use \(h\asymp w\) terminals in K given by [the ambient metric bag](expander_bag_pairs.md#1-robust-terminals-in-one-metric-bag), and \(L=\lceil\log_2(2h)\rceil\). In K itself there is a scale \(s_K=n^{o(1)}\) with
\[
                  \tau_{s_K}(K)=o(h/L^8),                      \tag{3}
\]
where \(\tau\) here denotes binary cycle-space codimension.

For every fixed \(\eta>0\) take \(s=\lceil n^\eta\rceil\). If this exceeds \(|K|\), use all cycles. Otherwise apply the global rank estimate at \(Q>2/\eta\) to K, with its own order and actual low count. This bounds the codimension by
\[
             O_Q(z_K\ln(2n)/s+n s^{-Q}\ln^{O_Q(1)}(2n)).
\]
Since \(z_K=O(h)\), this is \(o(h/L^8)\). A diagonal choice at \(\eta\downarrow0\) proves (3). This calculation does not assume the ranks remain low after arbitrary further deletions.

For any wave inside K at this scale use [the frontier formula](expander_front_rank.md#1-lower-bound-for-any-edge-wave). With j components and t sites missing K stars the number of potential mixed sites is at least \(t/2-j-\tau_{s_K}(K)\), by its proof before passing from sites to edges. Thus at every step the lower bound for edge gain has **one additive error** \(O(\tau_{s_K}(K))\). The construction in K requires the [private lemma](finite_private.md#1-local-lemma) with K as its physical host. Mark every reached K-low site and all reached sites missing K incidences in the wave, together with the other designated stops. Both the strict guard and the \(2N\) allowance are inherited by K.
## 3. Large linkage cost

Run [the timed test](timed_prices.md#1-result-and-inputs) on minimum linkages in K between the balanced lists, measuring cross distances in X. In this section \(j\gtrsim h\) is the chosen marginal rank, H the marginal price and M the total linkage order, with \(M\ge jH n^{-o(1)}\). Thus \(z_K=O(j)\). Use \(r_0=\lceil C s_K\ln(2n)\rceil,\ r=\lceil10r_0^2\rceil\) and the same fixed small powers of n for the other time scales. In each short interval apply the entire local activation proof **in K**, with every K-low site marked when reached. Do not stop at a K site merely missing some edge of X.

The weighted bound (2) of that test now has \(z_K+\tau_{s_K}(K)\) in place of \(z+b_I\). Indeed the original low count in the wave argument is its physical host's low count, and the only modification is the frontier rank error of §2. All graph moves, including the fan terminal conversion at the hitting set, are within K. At the integrated length estimate the additional error over all intervals of length \(L_{\rm time}\) is at most
\[
       O\big((H/L_{\rm time})(z_K+\tau_{s_K}(K))\big)=o(M),
\]
since \(L_{\rm time}\) is a fixed positive power of n. The permutation, remembered site and ear alternatives use only genuine K paths. The final return at the ends of the selected trajectory and [the physical edits](edit_prices.md#2-one-path-with-a-cheap-return) still use X. A K-private replacement meeting additional X edges is harmless: its actual sites avoid the rest of the trajectory, and conflicts with the return and edits are tested on the actual sites as in the original comparison.

This proves the second branch of §1 whenever the balanced matching test fails at the short cap. More generally §6 gives a joint rank calculation when the true low count exceeds the width.
## 4. The paid fan

Suppose all balanced tests succeed in K. Let J be K, or K with incidences removed at a prescribed set of \(O(h)\) affected sites, retaining the fixed positive matching fraction. We need only the latter site bound, which also allows deleting many incidences at a single site. For use here count **both** affected endpoints where present. Define the paid list
\[
           B_*=\{v\in K:\deg_K v<3\}
                  \ \cup\ \{v\in J:\text{a K incidence at v is absent in J}\}.
\]
We keep the vertex set fixed, allowing isolated sites.

Apply [the local reuse proof](expander_local_reuse.md#1-input-and-statement) with working subgraph J and this list. All support selection, matching paths, pruned graphs and their contacts are in J, so also in K. Stabilization and the bounded-divisor exclusion use X, with its true original low count and short span. In particular the stabilized divisor still tends to infinity without a hypothesis \(z_K=o(h/L^3)\).

The only other ambient estimates in the stage proof are in [internal service](expander_local_reuse.md#3-internal-service-before-reaching-an-exposure). Use K for that wave, and the scale \(s_K\) for its generators. Define the additional stopping sites and the accessible \(D_i\) using the new \(B_*\), along with the current forbidden set. Now every K-low site is a paid stop. A reached one on a transit is a zero position or paid nonzero position. A reached one off the transit is in the current Z or among the accessible sites by the first-hit rule, exactly as for an exposed vertex. Thus **no term \(z_K\)** is needed in that one wave. The estimate with the rank error from §2 is
\[
            \sum_i\ell_i\le
               C'_k\left(1+|Z|+\tau_{s_K}(K)+\sum_i |D_i|\right) \tag{4}
\]
on any list failing the served fraction.

For (4) charge all reached paid sites plus the blocked starts, fan terminals, zero positions, previously served positions and the actual exclusion list Z as in that argument. Use the low-free interior provided by the private lemma on K. Every edge of the reached graph lies in J, since a first hit of a missing-K-incidence site ends a new extension. A bounded network meeting a transit gives the forbidden unit replacement by the same two contacts. Its full K stars suffice: every transit and the old central block are inside K. No exterior visit in X is used for the new choices. Otherwise the activated approach, the short splice at a fan terminal or the payment uses actual J paths, and the X congruence test applies to those paths by inclusion. The threshold \(R=O_k(s_K\ln(2n))\) remains subpower, including in the two-fan estimate \(O(R^2)\).

By (3) the extra rank term in (4) is \(o(h/L^2)\). Thus just as before it fits at every trial with its whole matching of order \(h/L^2\). It incurs no extra charge per exposed site in the release calculation. The repeated stages and the actual-site budget prove the internal fan, with the same constant independent of an upper bound on \(|B_*|/h\).

## 5. Degree sum

Use §4 first with J equal to K, then with the edge removals of [the upper-tail calculation](expander_receiver_mass.md#1-removing-the-whole-upper-tail) if the desired degree sum fails. At most \(O(L^3)\) centers are isolated and \(O(h)\) sites newly exposed. All balanced answers lose only \(o(h)\) paths. In this second application the rank error **still** uses K. No assumption of connectivity or small codimension on the graph after removing the edges has been made. The same calculation proves the first branch of §1.

Now (1) follows by [the polynomial-width transfer](timed_square.md#1-the-two-concentrations). For (2), any violation by a fixed power would imply polynomial w and \(z=o(w)\), where (1) already applies.
## 6. All time intervals can share one rank payment

Here we need only \(z_K=o(M)\) in a physical 2-connected K, with \(M\) as in the expensive linkage proof. Keep the linkage and ambient-endpoint hypotheses of [the price-list version](timed_prices.md#1-result-and-inputs). There is no missing-incidence condition. Choose \(s_K=n^{o(1)}\) with \(\tau_{s_K}(K)=o(M)\) by the same calculation as §2: the first rank term is \(o(M)\) and \(M\) grows polynomially. Take the corresponding \(r_0,r\). Then all the high-receiver and duration conclusions of that version follow inside K.

Indeed fix **simultaneously for every short interval I** any of the name sets \(J_I\) and corresponding covers \(C_I\) used in [its §2](timed_prices.md#2-which-arms-require-a-separate-payment). Let \(L_t\) be their common time length. Take the same maximal arm groups, individually selected before any of these covers, and use the identical hitting and conversion arguments at each I. With their notations the summed estimate is
\[
 \boxed{\displaystyle
       \sum_I\sum_{i\in J_I} l_{i,I}
          \ll 1+z_K+\tau_{s_K}(K)
              +r_0\sum_I\big(f_I+q(jr+L_t|C_I|)\big).}         \tag{5}
\]

To prove (5) take one wave starting with the **union** of all these seed subgraphs, keeping the individual witnessing paths and old rail edges with their intervals. The sum of seed component counts still upper bounds the joint count. There are as many different starting sites as the sum of their individual counts since each deep site belongs to only one I. Mark every reached rail site other than the surviving starts, and all fan terminals. Their numbers are bounded by the sum of the same interval errors. Straddlers need not be different.

Every reached nonterminal site has just one possible time interval. An off-rail site is reached along a path before the rail stop, starting deep, with every off-rail duration one. The same applies to every additional ordinary site in a bounded private arm support. Its positive duration is wholly contained in I. A surviving deep start itself cannot be a terminal of an extension in a different interval: a witnessed rail hit has to see the interior of that other interval. Fan terminals off the rails are on their short reference paths before the end, and also have this unique interval. Hence at a mixed site eligible for the wave, the old witnessing edge specifies its own interval, and the usual extension or truncation can be done there. It may end at a shared terminal. A generator with mixed turns in several intervals creates no cost multiplication, since the rank estimate is on the joint physical wave and the individual moves stop at first terminals.

More explicitly the number of new edges per round with t missing K stars is at least
\[
       t/4-O\left(\tau_{s_K}(K)
                  +r_0\sum_I(f_I+q(jr+L_t |C_I|))\right)
\]
by the frontier argument of §2. If (5) fails at a sufficiently large constant, the starting order already dominates all the indicated costs and the low count. Until the private test the joint wave grows geometrically, using its actual order and the hereditary linear edge bound. At a small enough missing fraction mark those missing sites, the K-low sites and the ineligible terminals as above, and use the bounded private test. The open set obtained is connected. Every one of its open sites belongs to one common I, since each is nonterminal and every edge was supplied by an individual wave. A private set meeting a surviving rail start gives the old active loop in that interval. Otherwise a witness using an edge at an open site is in I and traverses the network. All changes keep the actual terminal hits. Thus the same fan obstruction or arm contradiction as in the individual proof applies. This proves (5).

In [the squared-update argument](timed_prices.md#3-the-update-with-a-remembered-auxiliary-site), fix the resulting vectors and matching weights for all the intervals. Integrate (5) at one common threshold over \((0,1]\), forming \(J_I,C_I\) by that threshold in each interval. The left hand side integrates to the required total length with unserved mass, and every cover contribution has its original individual bound by the sum of its chosen edge weights. Thus the old integrated proof has just \(O(1+z_K+\tau_{s_K}(K))=o(M)\) additional charge, with no interval count. This yields the asserted extension.

In particular at \(z=O(w^{1+\lambda-\delta})\), \(0<\delta<\lambda<1/2\), the expensive branch at cap \(w^\lambda\) still gives the true K-degree charge. At a cheap answer on every tested pair, the [weighted exposure calculation](expander_divisor_exposure.md) likewise has an actual-low version. For that version the service proof (4) needs a small rank error relative to the number of selected transits. This does not follow directly from (3) when \(z_K\gg h\). Section 7 uses a different price scale in this case.
## 7. The compact alternative at larger z

Here take \(z_K=O(h^{1+\lambda-\delta})\) with the same strict parameter margins. Choose the balanced cap through \(w^\lambda\), the matching exponent \(\omega>\lambda\), the gate exponent \(e>\omega\) and the rest of the [two-ended scales](expander_double_renewal.md#1-the-short-support-and-the-changed-inequalities). Throughout this section the power inequalities are fixed. We obtain either

* a single site receiving \(\gtrsim h/L^3\) arms as in the fan of §1, with all their choices in K at prices at most \(R=(1+z_K/h)n^{o(1)}\), or
* a physically realized stabilization on an available support with growing divisor
\[
                            s\le(1+z_K/h)n^{o(1)} .              \tag{6}
\]

The rate in (6) need not be below any fixed constant when \(z_K/h\) is large. These claims in the compact case assume the balanced matching answers, without a statement about all possible supports.

Take \(s_K=(1+z_K/h)n^{o(1)}\) obtaining (3) by the same rank calculation: for a fixed small \(\eta>0\) start at \((1+z_K/h)n^\eta\), absorbing constants and the fixed logarithm powers, then diagonalize. The price \(R=\lceil C s_K\ln(2n)\rceil\) is \(o(r)\) but \(R^2\) could be too large for the old fan terminals. In each attempted stage stop with (6) immediately if \(g=s/\gcd(s,2)\le100 R\). Otherwise the service proof has the following simplification.
For a reached paid site off the selected transits and Z, there are at most two possible nonzero starting positions for its short first-hit paths through R. Different transits are impossible by confinement. Three starts on one transit would yield a tree of total length at most \(3R\) with the three starts as leaves and all other sites off the transit and Z. Take just one first incidence at each start, connect their neighbors via the given paths, and retain a minimal tree. Its three pair paths, used individually as replacements, have lengths congruent modulo s to the three intervening transit spans by [the tripod test](radial_terminal_fan.md#7-at-a-power-scale-modulus-the-multiplicity-is-at-the-stations). Indeed they cost through \(3R\), so no other B opening can be reached. Sum the first and second spans in order and subtract the third. The tree gives twice the strictly positive middle leg, at most \(6R<s\), impossible.

Thus for every paid site in the current \(D_i\) just block all its possible starts, at most two. This rules out an activated passage to a paid site outside Z **without** paying for a longer splice. The proof of (4) is otherwise unchanged. The accepted arms at Z and all occupancy checks use \(R=o(r)\), and never have to use \(R^2\) in this version. The trial and service proof therefore either yields the indicated fan or pays a record for [the weighted budget](expander_divisor_exposure.md#2-a-common-active-list-for-all-blockers). If no stage stopped at \(100R\), that budget yields \(s=O(1+z_K/h)\) on some record, which again gives (6).

This extension does not replace the small-divisor alternative by a fan when \(z_K\) is polynomially larger than h.
[Finite checks](expander_actual_lows_check.py) and [receipt](expander_actual_lows_check.txt) test the summed rank comparison, repeated barrier insertions and the three-contact arithmetic. The underlying separation and activation arguments are independent of these examples.
