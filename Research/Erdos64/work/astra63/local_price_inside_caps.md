# Linear prices relative to the bare circuits inside each surviving menu

31 December 2026 UTC. A local consequence of [variable-scale half-prefix exclusion](half_prefix_exclusion.md). In the conclusion the comparison size is measured **inside the selected physical terms**. A high opening elsewhere in the surrounding graph is not charged. We use the original comparison N throughout.

## 1. A threshold valid for arbitrary ordinary roots

Take any nonempty list of genuine raw bodies, each of order strictly below N, with all their own ordinary derivations. The roots need no qualifications. Write \(D_0\) for the maximum number of bare edges on a marker-free logical circuit **in those derivations**, increased to three. Write B for the set of integer sums
\[
                      B=u+A_1+\cdots+A_k,\quad
                      u\ge0,\quad T=\max B.
\]
Here \(A_j\) are the uncharged terminal menus and u is an integer. The sum alone need not be physical for the next assertion. Use \(E(B)=\max_{[a,b]\subseteq B}(b-2a)\), counting integer intervals and permitting a singleton. Set
\[
                      Q=D_0+(u-2k)_++E(B)_+ .
\]
Then
\[
               Q=o(T)\quad\Longrightarrow\quad
                            |B|\ge T/2-o(T).                    \tag{1}
\]
In particular a numerical bound on E small compared to T is enough. There is no need to invoke the proper-body estimate on an unenclosed root.

Take K, the maximum true-minimum circuit sum over these same derivations. We have \(K=O(D_0)\) by [linear minimum prices](cardinality_prices.md). The individual roots have \(d_j=\min A_j\le K/2\) and gaps at most K by [switching at the minima](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima), which there needs no V condition. Use \(K'=K+(u-2k)_++E(B)_+\), of order \(O(Q)\).

First apply [the independent list test](clipped_routes.md#2-simultaneous-independent-pieces) at cap \(K'\), with charge two per raw body. This leaves a bounded number of terms with maximum above \(K'\) and summed remaining maxima \(O(K')\). The number k of terms and hence u are \(O(K')\), since every raw maximum is positive. Thus the sum of all true minima is \(O(K')\) too. For an individual exception j, fixing all the other prices at minimum gives
\[
                      E(A_j)\le E(B)+u+\sum_{i\ne j}d_i
                                          \le O(K').
\]
The last upper estimate uses only the positive part of E.

On each exception expand **one maximizing traversal** of its immediate opening. It uses \(O(K')\) logical steps by [the interval partition for bounded excess](clipped_routes.md#3-terminal-length-without-a-logarithm). In detail use tiles of length \(C K'\). Their damage is at most \(2M+6\), with \(M\le K'\), and all internal switches have gaps at most K. The same list of true tile menus has excess at most \(O(K')\), so the list test at \(K'\) bounds the number of tiles. The calculation also covers the small final remainder. This use of an enlarged bound requires no artificial occurrence attaining it.

Every new term is a **proper** child. Keep the original small terms and the newly exposed list. The maximum is still T and the whole sum lies in B. The new unit bill minus twice the new term count is \(O(K')\) from above, since a chosen logical edge with l raw constituents contributes at most \(l+1\) units and there were only boundedly many expanded exceptions. Thus the list test at \(K'\) applies again. There remain only a bounded number of terms above \(K'\), now all proper, the smaller terms have total maximum \(O(K')\), and the total unit bill is \(O(K')\).

If \(Q=o(T)\), on passing to subsequences there are boundedly many newly exposed proper terms with maxima a positive fraction of T, having summed maximum \(T-o(T)\). Each satisfies [half density](half_linear_prices.md#1-results) on its own original derivation since its maximum divided by K tends to infinity. Ordinary integer sumset addition on these independent terms proves (1). This argument also treats a list consisting of just one raw body.

## 2. All templates in a given cap at once

Take the same proposed residual plain segments with n tending to infinity as in [half-prefix exclusion](half_prefix_exclusion.md). Fix an arbitrarily small fraction \(\delta>0\). Except at fewer than \(\delta n\) plain sites for all sufficiently large n, the following holds with \(C_\delta\) fixed. For **every** actual template inside the opposing branch offering a menu B as in §1,
\[
                    \boxed{T\le C_\delta(D_0+(u-2k)_+).}         \tag{2}
\]
A template is a single physical traversal with independent substitution of the k indicated whole raw terms, all remaining edges counted in u. In particular, \(B\subseteq A_i\) at the true price, not modulo an omitted lead. The maximum in (2) is the maximum on this template. It may be much smaller than the cap maximum.

Indeed omit all previously unserved sites (a vanishing fraction). By the prefix theorem outside the allowed losses there are fixed \(\epsilon>0,J\) such that every prefix of \(A_i\) through any \(b\ge J\) has density below \(1/2-\epsilon\). This bounds \(E(B)_+\le J\), since an interval ending at b of nonnegative excess fills more than half that prefix. For \(T\ge J\) also \(|B|<(1/2-\epsilon)T\). Thus (1) gives the uniform estimate by negation on sequences, absorbing J using \(D_0\ge3\). It is immaterial how the template is chosen at each station.

The following consequences have no new rate losses.

* For the entire nonunit cap of maximum p we have \(u\le k+1\). Hence some rigid descendant contains a single logical circuit with \(\Omega_\delta(p)\) **bare edges** when p is large. This conclusion has no polylogarithm. The earlier [sparse odd prefix](plain_parity_images.md) or just the rarity of the bounded \(Q_i\)'s there shows that p tends uniformly to infinity after further vanishing losses.
* For a single raw A of maximum q visited with any fixed exterior length s inside a cap, \(q\le C_\delta(D_A+s)\). Here \(D_A\) is measured in that raw's own derivation. The identical conclusion holds for an entire chain of maximum q reached by an approach of total cost s, since its other unit bill is at most \(k+1\). In particular a maximum growing much faster than the approach forces that same linear internal cost somewhere **inside the chosen body**.
* In the first assertion the terminal maximum of the rigid occurrence containing the indicated circuit is between a constant times p and p. The lower bound follows by lifting the circuit and using two disjoint approaches from the poles. The upper bound follows by fixing the exterior in the cap around any of that occurrence's terminal choices. Its own maximum logical circumference is at most \(2p\) by the same two-approach test on all descendants, so its root is qualified by \(E\le p=O_\delta(K_{\rm own})\). Consequently the restrictions on a [qualified large opening](bounded_degree_ceiling.md) apply inside each selected cap with uniform constants. These include the [exclusion of expanding minors](all_expansion_minors.md) under its written inputs. The orders of the internal witnesses can be billed separately across sites because opposing branches at different plain steps use disjoint open interiors. The witnesses need not occur on one physical cycle.

This is a written reduction under the cited inputs. It constrains the residual plain segments of an attempted superlinear maximum price. It does not bound M, force a lower density of one half on every ordinary menu, or give an infinite descent at fixed finite order.
