# Most prescribed physical edges have a short adjustable return

2 January 2027 UTC. This is a different use of [the frontier rank inequality](expander_front_rank.md#1-lower-bound-for-any-edge-wave). It requires no compact-expansion assumption at any input edge. The two parts of the result have different exponents. Starting from a medium cycle costs the high exponent; finding that initial return can lose one power.

## 1. Statement

Take G simple, 2-connected, dyadic-free on \(n\le2N\) sites, with at most one below degree three. Use strict one-defect comparison, the [finite local alternative](expander_local_alternative.md) with its stated dependencies, and the [localized cycle-rank estimate](expander_basis_moment.md#1-statements) with the [guarded quotient and path inputs](radial_uniform_turn.md#1-parameters-and-statement). Use \(p=1/(1-\delta),\ q=1+p>2\) there. Fix an integer \(k\ge1\). Call an edge paid at R if a simple cycle through it contains k vertex-disjoint full ordinary two-port bodies with independent unit changes. The edge must survive every assignment, and the **whole list of cycles** must have lengths at most R. The orders of the chosen bodies can be bounded in terms of k only.

There are constants depending only on k and the indicated inputs such that, for n sufficiently large and \(R\ge3\),
\[
 \begin{aligned}
      \#\{\text{unpaid edges}\}
                 &\ll_k n R^{-p}\ln^{2p}(2R),\\
      \#\{\text{unpaid edges on a cycle of length in }
                       [B_k,R/10]\}
                 &\ll_k n R^{-q}\ln^{2q-1}(2R) .                 \tag{1}
 \end{aligned}
\]
No prescribed power is asserted for the far end of the interval supplied by the k changes. Different prescribed edges need not be paid on distinct cycles. The first line gives a uniform positive power tail past one for the least such **physical cycle length per edge**. The second gives a tail past two once a return in that range is known.

## 2. Retaining a specified edge

Suppose a genuine cycle C carries \(2k+4\) disjoint bounded bodies with independent changes and with all nonport stars full in G. Suppose another genuine cycle D contains the prescribed edge e and has a common edge with C. If e is in C retain C, omitting any choice containing its edge. Otherwise take the D segment containing e between consecutive contacts of D with C. Its two ends are different since the cycles share an edge. The segment's interior misses C. Either complementary arc of C together with the segment is a simple cycle.

The two ends of this segment can meet at most two of the designated bodies, counting their full vertex sets. Every other designated body has both ports on one of the two C arcs and its selected traversal there. The new segment cannot touch its other possible interior choices: it would have to enter via a port, which is on C, or start inside the body. This is exactly where full nonport stars are needed. One of the two cycles retains at least k of the changes. All are independent and away from e. The price of any resulting cycle is at most \(|D|+|C|+O_k(1)\), using the bounded total order of the selected bodies. The argument works also when D meets C at many other sites.

## 3. Starting with a return of intermediate price

Use the [local alternative](expander_local_alternative.md#1-the-local-alternative) at \(2k+4\) with order cap K and frontier fraction c. Choose \(B_k>K+2\) and sufficiently large that \(1/B_k<c/16\). Take all unpaid edges having a witnessing cycle between \(B_k\) and \(R/10\), and let \(J_0\) be the union of one such cycle per edge. For any new designation reached by a chain of cycles overlapping on edges, keep the original unpaid edge as a marker as in [the edge move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices). The price increases by at most the total length of the chain. In particular every designated edge obtained using additional cost at most \(R/10\) shares one simple cycle D of length at most \(R/5\) with an initial unpaid edge e.

Grow by all overlapping simple cycles through price \(D_j=\lfloor R/(50(j+1)^2)\rfloor\) at round j starting at zero, for at most \(C_0\lceil\log_2(2R)\rceil\) rounds, with fixed \(C_0\). Assume R sufficiently large from now on. The sum of these prices is below \(R/10\), and the individual cutoffs exceed two. At each round mark all sites of the current J missing any G incidence, and the possible one low site of G. If fewer than a fraction c of J are marked, apply the local alternative.

* For a bounded adjustable cycle C, designate one of its edges, so the preceding construction gives D with an unpaid marker. Section 2 yields the prohibited payment at price at most \(R/5+O_k(1)\).
* For a bounded adjustable two-contact set U, designate an edge incident with U and obtain D. If D also has a site or edge off this opening with its contacts, it traverses U once between its two contacts. The same conclusion holds when it closes such a traversal by just a direct contact edge. If instead all D edges are incident with U, the marker e is one of them, so use the original cycle of e chosen in \(J_0\). It is too long to be contained in the bounded set and contacts. As all U stars are true, it traverses U properly. Thus in every case we have a simple crossing cycle through e of length at most \(R/5\). Replace just its U portion by the indicated adjustable traversal. The resulting C shares the exterior edge or edges with the crossing cycle, even if it no longer contains e. Section 2 applies to these two cycles. Its price bound is at most \(2R/5+O_k(1)\), within R.

Both outcomes are impossible. Thus at order w the number b of physical frontier sites is at least \(cw-1\). Each component of J has at least \(B_k\) sites. Applying [the rank inequality](expander_front_rank.md#1-lower-bound-for-any-edge-wave) gives an increase of at least a fixed factor in the edge count as long as \(\tau_{D_j}\le c w/8\), by the hereditary linear edge bound. The [geometric growth comparison](expander_front_rank.md#2-the-compact-union-at-arbitrary-scales) now gives
\[
                         |V(J_0)|\ll_k nR^{-q}\ln^{2q-1}(2R).
\]
Indeed on a contrary sequence \(\tau_{D_j}\ll n R^{-q}(j+1)^{2q}\ln^{2q-1}(2R)\) is negligible compared with the initial order times the accumulated geometric factor. Taking \(C_0\) sufficiently large contradicts the linear edge bound since \(n/|V(J_0)|\le R^q\) there. This proves the second estimate of (1).

## 4. Accounting for all other edges

Partition the edges into classes by overlap on cycles of price at most \(S=\lfloor R/1000\rfloor\), including singleton edges. Each nonsingleton class is 2-connected. In a class of circumference at least \(10S\), [the prescribed-edge threshold](expander_rich_class.md#1-crossing-a-price-threshold-while-keeping-one-edge) at \(100S\) gives a cycle of length from S to \(100S\) through any of its edges. If the circumference is between \(2B_k\) and \(10S\), a cycle through any specified edge can retain at least half a longest cycle by two disjoint approaches. For sufficiently large R these classes all supply a qualifying initial cycle to every edge. We need only pay for the remaining classes, of circumference below \(2B_k\) or singleton.

Consider the map on the binary cycle space of G recording, for each incidence of a class and a site shared with another class, parity on that class's edges at that site. Every coordinate is nonzero on the whole space by 2-connectivity, using one edge of that class and one of another. Every S-short cycle maps to zero. Hence the image has rank \(d\le\tau_S\). Let u count all these incidence coordinates. By [the connected representative](expander_quotient_support.md#1-the-support-bound) on the image, when \(d>0\),
\[
           u\ll 1+n\big((d/n)\ln(2+n/d)\big)^{p/q}
                        \ll n S^{-p}\ln^{2p}(2S).                 \tag{2}
\]
Indeed each nonzero coordinate requires an actual cyclic edge of the representative at its site in its own class. Each such edge can cover at most two incidences, even if it lies on many different witnessing cycles. For the second bound use monotonicity and \(d\le C n S^{-q}\ln^{2q-1}(2S)\). If the rank exceeds n one may just use the linear edge bound, applicable at bounded S; at large S the indicated rank cap already puts it below n.

For each small nonsingleton class mark its shared sites and any old low sites. Bound its order by a fixed constant times one plus its marked count. Indeed use [the actual label-pair theorem](shared_label_connectivity.md#1-the-statement) at two adjacent labels and more than \(2B_k\) copies. Each component off the two labels sees both. A successful pair would give a longer cycle by closing with their edge. Thus the order bound in that theorem applies, counting the class's low sites and its order divided by N, the latter at most two. This use requires no global star restoration from a local cycle. Each singleton has a bounded contribution anyway. Every such class sees a shared site unless it is the entire graph, in which case n itself is bounded by the same argument. Thus (2) controls the total number of edges in the small classes by sparsity. The rank-zero case has no shared sites by the nonzero-coordinate assertion and the same reasoning applies. This proves the first line of (1), increasing the constant for the bounded range of R.

## 5. Checks

Run `python -B expander_edge_tail_checks.py` with NetworkX. The [code](expander_edge_tail_checks.py) checks 65,543 actual simple cycle choices with a prescribed edge retained, including replacements on either side of a return. It checks 1,651 nonzero incidence coordinates and 1,840 two-arc selections for [the protected cycle test](expander_anchored_cycle.md). [Receipt](expander_edge_tail_checks.txt). The switch fixtures test the combinatorial choice and disjointness only; the simultaneous increases use private artificial alternatives, not claimed examples satisfying all the physical full-star axioms.
