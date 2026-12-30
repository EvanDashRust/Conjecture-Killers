# Only constantly many individual prices escape on a circuit or enclosed path

30 December 2026 UTC. Written consequence of [linear ordinary counts](linear_terminal_unbounded.md), [minimum prices](cardinality_prices.md) and the [real terminal expansions](general_pole_geometry.md). No weak-interval test on any raw body, exterior price cap or relative gap hypothesis.

## 1. Scope

Use an ordinary derivation strictly below the one-defect minimum N, or a family of these with D, M, K, R measured over the family as in [minimum pricing](cardinality_prices.md). Thus D counts bare edges on the largest such circuit, M counts all slots, and \(D\le M\le K\le C D\), increasing each to at least three. A terminal route at an opening is **enclosed** if the body there has the real exterior in [enclosed prices](enclosed_prices.md#1-an-enclosed-route), with \(u-k\le C_0 K\) on the exterior. Fix \(C_0\) absolute. This includes every proper occurrence, and every block of a genuine bivalent ring at N including its root. We can alternatively require only the following numerical terminal exclusion at the body of that opening:
\[
             E=\max_{[l,h]\text{ in the terminal menu}}(h-2l)
                                                \le C_0 K .
\]
Here intervals contain every integer between their endpoints. A genuine exterior with one fixed return costing \(O(K)\) implies this exclusion. A long ring with many exterior blocks can instead use the full enclosure hypothesis directly.

For a logical circuit at any opening, or **any simple logical path** in an opening with either terminal qualification above:
\[
       \boxed{\displaystyle
              \#\text{slots}=O(K),\qquad
              \sum_{e\ \text{outside at most}\ C_1\ \text{slots}}p_e=O(K).}
                                                                  \tag{1}
\]
Here \(p_e\) is the true maximum including every join, and \(C_1\) is absolute. Thus even a single path using all prices up to cap K has total clipped cost \(O(K)\). Arbitrary terminal paths at a passing unenclosed root are outside the second assertion.

## 2. Simultaneous independent pieces

We use the following list test. Let there be a family of positive integer sets \(A_i\), maxima \(p_i\), minima \(d_i\), each having a unit step, \(|A_i|-1\ge\delta p_i\), and gaps at most K. Suppose
\[
                         p_i-2d_i\ge c_i+\gamma p_i
\]
for \(0<\gamma,\delta\le1\) fixed and \(0\le c_i\le2\). Suppose u actual units are added and
\[
        u-\sum c_i\le CK,\qquad
                    E\big(u+\sum A_i\big)\le CK .              \tag{2}
\]
Then there are only \(O_C(1)\) terms of maximum above K and all others have summed maxima \(O_C(K)\), also allowing dependence on the fixed \(\gamma,\delta\). We use \(C\ge1\).

To see this suppose there are r or more terms above K for a sufficiently large **even constant** r. Reserve the r of smallest such maxima, each at most H where H is the last reserved maximum. Pair the r terms. From one member per pair choose a K-integer window holding at least \(\delta K/2\) actual prices by averaging as in [the reserve proof](cardinality_prices.md#3-a-bounded-number-of-heavy-terms-alone). Use a unit step anywhere on the other. Each paired sum has diameter at most K, difference gcd one and excess cardinality at least \(\delta K/2\). Take \(r\ge256/\delta\). By the [uneven sumset test](uneven_sumsets.md#an-uneven-sumset-test) this gives an integer interval of width at least K, with lower endpoint at most \(rH\). All other menus add their whole hulls. Thus (2) implies
\[
                     \gamma\sum_{\rm others} p_i
                                      \le 2CK+2r+rH .           \tag{3}
\]
Each remaining term above K costs at least H, proving the count.

If the terms at or below K have summed maxima W, their diameter sum is at least \(W/2\). The same uneven test places every integer of their hull except for endpoint losses of at most \(12K/\delta+1\) apiece, since their summed excess cardinality is at least \(\delta W\) and their summed diameter is at most W. For \(W\ge100K/\delta\) the interval is wide enough to absorb the remaining terms, giving
\[
                             \gamma W\le 2CK+3(12K/\delta+1).
\]
This proves the list test even if there are too few terms for the reserve in (3).

For raw terms take \(c_i=2\) by the [two-unit margin](bare_count_prices.md#1-statement-and-charging-convention). The linear cardinality and gap bounds hold for **every raw**, including a root, since every raw has a unit pair and at most two low sites. On an actual circuit expose its raw children. Each nonbare slot accounts for at most two units per raw term. Only bare steps need the CK allowance. Thus (2) applies. A slot containing no term above K costs at most its bare unit or three times the sum of its raw maxima. This proves (1) on all actual circuits.

## 3. Terminal length without a logarithm

Take a simple logical terminal route. We first show it uses \(O(K)\) slots under either qualification. Let \(T=C_2K\) with a large absolute integer \(C_2\). Cut the route into consecutive T-edge intervals with a possible shorter remainder. Every chord or component off the route touching it has contact span at most M, since a path between extreme contacts closes with the intervening route in the logical opening. Keep those confined to one interval in it, assigning ties once. Restore fully every slot included in each complete interval and its assigned pieces. The remainder needs only its route slots. Adjacent pieces can share an endpoint.

Each complete interval piece has at most \(2M+6\) possible low sites, all at contacts in the two end strips or at the original marker ends. Other logical vertices retain their stars and all open slot interiors are full. Use its entire true terminal menu. Its maximum p is at least T via its original segment. For sufficiently large \(C_2\), uniformly on the pieces:

* \(|A|-1\ge\delta p\), by [linear counting](linear_terminal_unbounded.md).
* \(p-2\min A\ge\gamma p\), by [the connected damaged margin](damaged_margin.md), with positive constants decreased as needed. The total degree deficit is at most three per possible low site.
* The price set has a unit step by [the physical core test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), since the through core has at least \(p+1\) sites.
* Every gap is at most K, by the same switching at true minima as in [minimum pricing](cardinality_prices.md#2-uniform-data-including-at-a-turn). The internal logical circuits on which routes switch are circuits of the original opening. The edges within the pieces are genuine whole slots.

Apply (2) with one term per complete piece at \(c_i=0\). Use every raw term in the remainder at \(c_i=2\), paying at most T extra units there. In the case of a genuine enclosure use the full exterior family as well, with actual raw costs and an additional allowance \(C_0K\). The resulting independent price set consists of simple cycle lengths. In the E version without an exterior the sum is contained in the terminal menu, so still obeys (2). The comparisons are strict on individual pieces since the original ordinary body is below N. Passage choices in the pieces concatenate without additional visits to any of their endpoints. The list test now gives **only a bounded number** of complete pieces since each maximum is larger than K. This proves the length assertion.

Return to the original route without tiling and apply (2) again to its raw terms with all the actual unit costs. There are now at most \(O(K)\) bare steps, so this proves (1) for terminal paths. For any simple path apply [the ten-cycle cover](unrestricted_paths.md#2-arbitrary-paths) in the rigid skeleton with the marker restored. Each covering cycle either is an actual logical circuit or gives a simple terminal route after deleting the marker. Use the union of the exceptional sets and add the bounds on all covering choices. No price is assigned to the marker. A dipole is covered directly by the actual circuit argument.

## 4. Global physical consequences

On any path covered by (1), for \(H\ge1\) there are at most
\[
                            C_3(1+K/H)                          \tag{4}
\]
slots of maximum above H. As in [price cuts](nearly_linear_prices.md#4-removing-even-the-serial-bridges), for q disjoint base paths a cut of
\[
                          O\big(q(1+K/H)^2\big)
\]
sites makes the return core on the surviving sites of those paths use no such slot. Subdivide each such edge for the [return-cut lemma](weighted_return_cut.md#finite-statement) only, marking its midpoint. A path of the subdivided graph meets at most two more marks than (4) by ignoring its first and last edge if needed. Translate any deleted midpoint to deletion of one of its two ends. A surviving expensive core edge would lie on a path between two surviving starts by the two-disjoint-approaches property of a return core. Subdivision of this path contradicts the cut. At a fixed positive fraction of M the cost per base path is absolute. At \(H/\sqrt M\to\infty\) the cost per base path is \(o(M)\).

On a fixed logical circuit attaining the largest *physical* maximum R, all but a constant number of the original raw children together have summed maximum \(O(K)\), by (2). If \(R/K\to\infty\), some one of these children thus has price \(\Omega(R)\). All the omitted units on that circuit together cost at most the bare count plus twice the raw count and are \(O(K)\).

For the bivalent branch at a genuine minimum N, expose the ring blocks themselves as terms. They all satisfy the same bounds, with no density requirement at an imaginary exterior pole. There are at most a constant number with maximum above K and the other maxima sum to \(O(K)\). Each of the exceptional blocks has all terminal paths of maximum \(O(K+R)\) by (1), since each of its slots lies on an actual circuit and therefore costs at most R. The ring cycle lengths in total scale are bounded by
\[
                      \sum_i p_i+\#\text{joins}=O(R).
\]
Here \(p_i\) denotes the maximum of the entire i-th block. The true joins cost at most one more than the number of blocks. Together with the interior cycles and [the same order conversion](enclosed_prices.md#2-all-roots-together), this gives physical circumference \(O(R)\) and \(N\le3+O(R)3^R\). The first constant is unevaluated, and R itself has no absolute numerical upper bound here. The separate no-defect cubic case is outside this application.

The hypotheses on terminal paths allow actual terminal menus consisting only of sparse short intervals as well as both kinds of parallel step. The constant number of exceptional prices may still dominate a path, and they can vary from one path to another. See [arithmetic checks](check_clipped_routes.py) and [receipt](check_clipped_routes.txt). No graph proof is mechanically certified by these checks.
