# Layouts and first visits across all levels

31 December 2026 UTC. A strengthening of [the aggregate opening estimates](all_opening_moments.md), using the same hypotheses, notation and exponents \(\tau,\theta,\xi\). It applies to more than one path at a node, including repeated endpoint sites, and permits counting the whole heavy child whenever its chosen through route is first used.

## 1. What is counted

At every occurrence v choose any family of nontrivial simple paths and circuits in its opened logical graph. Within this one family require distinct edges throughout and disjoint open interiors. Allow common path endpoints, even at an internal site of another path. Circuits count all sites as internal. Across different occurrences impose no disjointness or order condition. Let k be the total number of paths and circuits, called requests.

For a request Q at v put \(l_Q=\sum_{e\in Q} d_e\). Fix independently the **coherent** maximizing templates from [§4 there](all_opening_moments.md#4-the-cost-outside-the-largest-selected-child). Thus any use of a whole slot in any request has the same selected physical traversal up to reversal, including every inner occurrence it visits. Write \(P_w\) for the selected maximizing traversal in raw body w. Denote by \(w=h_v\) the same distinguished child as in that proof, if any. Define
\[
 u_Q=\sum_{e\in Q}p_e
       -p_w{\bf1}_{\{\text{Q uses w and a request at a strict ancestor of v uses w}\}}.
\]
No subtraction is made in the absence of w. Here use of w means actual traversal of w between its two ports, not merely using a slot having w somewhere underneath, or visiting one pole. The two sums measure separate choices, one at minima and one at maxima.


Then
\[
      \sum_Q l_Q^{1+\theta}\ll n,\qquad
      \sum_Q u_Q^{1+\xi}\ll n .                                   \tag{1}
\]
In particular the **physical union** of all selected full maximum lifts of these k requests has order
\[
                        O\big(n^{1/(1+\xi)}k^{\xi/(1+\xi)}\big), \tag{2}
\]
with the same bound for its number of edges. The bound on the union has no truncation. When no designated child is used by requests at two levels, the second estimate in (1) counts every price fully, even if other parts coincide. Neither estimate asserts that all requests occur together in a single simple graph walk.

## 2. The two powers

The number of requested edges over the opening trees, counting edges at their own levels, is \(O(n)\), since all actual slot minima are at least one and [the all-slot bound](raw_ground_prices.md#2-slots-and-parent-contributions) includes their count. Thus \(k=O(n)\).

Lift every Q at the minima coherently and drop the two ends if a path. Within a fixed family these lifted interiors are disjoint. In each such interior erase all its intersections with the fixed shortest passage \(D_v\) of [the minimum path proof](all_opening_moments.md#3-paying-for-intersections-with-the-shortest-route). Write \(q_Q\) for two plus the number of sites erased in that interior. By the disjointness just checked and the charge for \(d_v=|E(D_v)|\),
\[
                      \sum_Q q_Q^{1+\tau}
                          \ll k+\sum_v(1+d_v)^{1+\tau}\ll n.
\]
All residual fragments are vertex-disjoint over the whole tree, since any ancestor lift in this body uses only \(D_v\) and the two poles. Open a residual circuit when necessary. For each Q there are at most \(q_Q\) fragments and they retain at least \((l_Q-q_Q)_+\) sites.


Consequently \(\sum_Q (l_Q-q_Q)_+^{1+\tau}/q_Q^\tau\ll n\) by convexity and the physical path moment. The Hölder calculation of the minimum path proof gives the first part of (1).

Next use the starred prices \(p_e^*\), subtracting the distinguished term whenever present **regardless** of any earlier request. For \(s_Q=\sum_{e\in Q} p_e^*\) we have
\[
     \sum_Q s_Q^{1+\tau}/l_Q^\tau
        \le \sum_v\sum_{e\text{ at }v}(p_e^*)^{1+\tau}\ll n
\]
by convexity, edge disjointness in each opening, \(l_Q\ge |E(Q)|\) and [the starred slot payment](all_opening_moments.md#6-reading-the-exception). The same Hölder calculation now gives \(\sum_Q s_Q^{1+\xi}\ll n\).

It remains to pay the subtracted terms at first visits. Each such w occurs for only one request at its parent. These particular paths \(P_w\) have disjoint open interiors over the whole family. For incomparable w this is part of the slot geometry. If one is an ancestor of another, its chosen passage cannot enter the descendant internally or the request paying the former would have already used the latter, by coherence. Intersections only at poles cause no difficulty. Dropping the two ends leaves paths of order \(p_w-1\ge p_w/2\), so the first visits have summed \(1+\tau\) powers \(O(n)\). This proves the rest of (1).

To count the edges in the actual union add requests in any order respecting strict ancestry. The price subtracted in \(u_Q\) counts precisely that many edges of this request already present. Other coincidences need not be charged at all. Thus the union has at most \(\sum_Q u_Q\) edges, and at most k additional vertices. Hölder and \(k=O(n)\) give (2).


## 3. An arbitrary list of circuits in each opening

For edge-disjoint requests without the open-interior condition, put \(t_Q\) equal to one plus the number of internal sites of Q that are also internal on a different request of this opening. Split the paths at these sites, and open and split a circuit at those of its sites so counted, keeping simple circuits with at most one such site as follows. With no such site keep the circuit. With exactly one, split it at this site and at any other circuit vertex, obtaining two paths. In the parallel case both paths may have one edge. Discard empty paths.

The new list satisfies the disjoint-interior condition. In particular, an additional endpoint with just one old internal appearance costs none of the other requests an internal intersection. There are at most \(2t_Q\) parts of Q and its two prices add across its parts, because the edge visits and ancestor occupancies do not change. Convexity or Hölder gives
\[
    \sum_Q l_Q^{1+\theta}/t_Q^\theta+
    \sum_Q u_Q^{1+\xi}/t_Q^\xi\ll n .
\]
Consequently the physical union obeys (2) with \(\sum t_Q\) in place of k. For decompositions of even sets into circuits at each opening,
\[
 \sum t_Q\le k+
       2\sum_{v,x}\big(\deg_{\rm even}(x)/2-1\big)_+ ,
\]
where degrees are in the chosen even set at v and x ranges over its own vertices. Indeed a vertex used on r circuits has even degree \(2r\), and \(r\le2(r-1)\) when \(r\ge2\). This accounts for multiple uses without treating a repeated physical site as separate in a simple cycle.


The [finite control](check_opening_layout_budget.py) uses the generator of [the all-opening checks](check_all_opening_moments.py) for 5,052 synthetic requests. It verifies disjointness of the price fragments, the accounting of initial versus repeated visits and the resulting bound on physical union by paid prices. [Receipt](check_opening_layout_budget.txt). This is separate from the asymptotic inputs.
