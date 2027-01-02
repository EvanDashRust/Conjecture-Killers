# Adjustable boundary turns with one local cost per physical region

2 January 2027 UTC. We use [localized generator weights](trace_budget.md) in [the prescribed incidence cut construction](expander_colored_prices.md). The exponent for exceptions in the short initial rounds is now the full \(q>2\). The sets of lost or newly occupied names are not multiplied by their degrees.

## 1. Uniform cost for all colors

Use X,N,n,z and \(q=1+1/(1-\delta)\), \(b=1-1/q\) of [the trace estimate](trace_budget.md#1-a-simultaneous-inequality), and the [physical small-test alternative](expander_local_alternative.md). Fix \(k\ge1\). For a connected nonempty proper set W let
\[
         Y=\partial_X W,\quad M_W=1+|Y|+z_W,\qquad
           U_W=\{e:e\text{ has an end in }W\},
              \quad T_W=\Lambda({\bf1}_{U_W}),
\]
where \(z_W\) counts original low sites in W. Take \(|W|>A_k M_W\), with the same sufficiently large constant as in the incidence cut theorem. Use any nontrivial two-coloring of the actual boundary edges. Write d for the minimum length of a crossing, counting the two edges and permitting equal outside labels only. Then some crossing with fixed first and last edges, and with k disjoint full ordinary unit changes wholly inside W, has all its prices in
\[
              \boxed{[d,\ d+C_k(M_W+T_W)] .}                     \tag{1}
\]
The shortest d may come from a different pair of incidences. Equal outside labels give one actual cycle. For label colors the outside endpoints are necessarily different. All \(2^k\) variations use private interiors on the selected route.

For any family of disjoint W, even adjacent ones, with h members we have
\[
               \sum_W T_W\ll z+n^{1/q}
                                             (h\ln(2+n/h))^b.    \tag{2}
\]
Any edge occurs in at most two U lists. Apply [the rank sum (2)](trace_budget.md#2-the-entire-list-at-doubling-ranks) at half weights.
More precisely, the exceptional count at \(z\le1\) becomes
\[
         \boxed{\#\{W:T_W>R\}\ll n R^{-q}\ln^{q-1}(2R).}        \tag{3}
\]
This is a **single list for all colorings and k**, subject to their own size tests in (1). Indeed use (2) on just the counted regions and invert as in [the trace tail](trace_budget.md#3-tail-and-moments-on-physical-edge-sets). The same reasoning yields an \(O_s(n)\) moment of every fixed order \(0<s<q\). The support claim for adjacent regions is individual. For independent use choose pairwise nonadjacent sets, with their actual labels arranged to give a simple circuit.

## 2. Changing the price in the carrier proof

Use the [folded carrier](expander_colored_prices.md#2-a-physical-carrier-with-just-two-formal-endpoints). At a round of threshold D, take all **simple cycles in X costing at most D on \(U_W\)**, regardless of total length. Keep exactly the trace parts specified in that construction. Every such part retains at most D edges. In the auxiliary graph it is a cycle, including possibly a parallel pair, or a crossing closed with the marker. The marker move, or the direct reset on an already transverse part, therefore costs at most D additional ordinary edges. No part of the discarded exterior is used in the charged length. This is the only cost comparison in that move.

Write \(\lambda_j=\lambda_j({\bf1}_{U_W})\). In the small rounds take \(D=\lambda_1\). Every internal site with a used and an unused incidence has nonzero used-edge parity on the full cycle space, by 2-connectivity. The cycles through this threshold span that space. Any witness to that parity supplies a new edge on the same trace part, so progress is strict. Use the last carrier with at most \(B_k M_W\) edges as a fresh start, giving any designation there at cost at most \(d+B_k M_W\), if such a stage occurs. One small round at cost \(\lambda_1\) remains at most.

In a nonsuccessful large round at m real carrier edges, the [frontier calculation](expander_colored_prices.md#3-the-growth-bound) has rank at least \(a_k m/4\) on internal sites. It depends on the true carrier and ambient edges, not the weight of an unobserved exterior. Use \(j=\lfloor a_k m/16\rfloor\ge1\). The subspace generated through \(\lambda_j\) has codimension at most \(j-1\), giving a fixed growth factor as before. In particular \(\lambda_j>0\), since all zero-weight cycles miss W. The geometric sum over these stages costs \(O_k(T_W)\). On success the [bounded local realization](expander_colored_prices.md#4-from-the-local-alternative-to-the-colored-crossing) needs only the chosen designation and a bounded number of extra edges. That proof opens a single marker cycle back to its two real boundary incidences. Every variation required in (1) is genuine. No use of an exterior cost occurs in the local order test.

## 3. Averaged cost at the scale of the requested lower bound

At either 2-connected minimum write \(t=n/h\) for h disjoint qualifying W, and \(r=h^{-1}\sum_W M_W\). One can use one nonnegative error budget per W for **every** coloring with mean
\[
                         O_k\big(r+t^{1/q}\ln^b(2+t)\big).
\]
In particular the extra price can be \(o(\sqrt t)\) in all but a vanishing fraction of the pieces if \(t\to\infty,\ r=o(\sqrt t)\). This is independent of the order of the largest piece. The saving relative to the square-root power in the second term is
\[
                         \frac12-\frac1q
                                  =\frac{\delta}{2(2-\delta)}>0 .
\]
It concerns added path price, not the previously unmatched exponent gap in [selecting a large induced block](opposing_blocks.md#4-orders-and-the-remaining-exponent-gap). Neither an independently growing k nor coverage of a specific requested length follows.

## 4. When the initial distance is itself paid

For the same W, assume **some** two boundary edges of different colors lead into the same connected component of \(X-W\). In particular this holds for every coloring when the complement is connected. There is a simple cycle using these two edges and no other boundary edges. Join the feet inside W and the other ends inside that exterior component, with a trivial part allowed at a common site. These are disjoint sides. Parity on the first color is therefore nonzero on the full cycle space. It is nonzero on some simple generator of trace cost at most \(\lambda_1\). Since the boundary occurrences on that generator are paired by its successive W portions, at least one portion crosses the two colors. Hence
\[
                             d\le\lambda_1\le T_W.
\]
Consequently the bound in §3 is a bound for the **whole price** for these colorings.

Equivalently, form a graph on the actual boundary edges of W, joining two whenever a crossing at those edges has the k changes of (1) at total prices at most \(C'_k(M_W+T_W)\). The entire group leading to each connected component of \(X-W\) is in one connected component of this graph. Otherwise color by a failed component cut. Thus in the connected-complement case there exists a spanning tree on **all** incident edges at the stated price bound per turn, even with a single outside label of high degree. The turns within one tree are separate alternatives. There is no claim that all paths on a chosen chain of that tree can be used together.
