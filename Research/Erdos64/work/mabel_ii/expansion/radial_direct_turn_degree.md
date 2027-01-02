# A long turn costs linear degree at its own vertex

2 January 2027 UTC. The [portal transfer](radial_portal_joint.md) can be applied directly to the original punctured geodesic. This removes the volume condition from its **degree** consequence. The location in the hanging parts remains the separate [core calculation](radial_angular_mass.md#5-either-the-large-volume-or-linearly-many-true-hanging-parts).

## 1. Statement

Use the [single-turn setup](radial_angular_square.md#1-statement) in X at one actual vertex y, with a geodesic P of length \(D\ge n^a\) in \(X-y\) between two neighbors of y, fixed \(a>0\). Use the signed four-price inputs there and [bounded private networks](finite_private.md#1-local-lemma). Fix any integer k. Take \(g_0\) sufficiently large for these fixed inputs. Write \(r=\lceil C_k s\ln(2n)\rceil=D^{o(1)}\) large enough for the localized wave. The short-rank scale satisfies \(\tau_s(X)=0\).

On the macroscopic interval I of [the angular four-price calculation](radial_angular_square.md#2-a-gap-for-four-prices-over-nearly-the-full-turn-scale), consider all actual P-to-y paths otherwise off P, from clean starts, with k independent private unit changes in a bounded network open off P and y. Require that all the indicated options and the whole open support have price and order respectively at most r. Include the actual realizations with their initial stations.

Every vertex set meeting all these paths **off y** has order \(\Omega_k(D)\). In particular
\[
                         \boxed{\deg_X(y)\gtrsim D .}
\]
This holds regardless of the orders of components off P or the number of contacts they have. The degree conclusion uses \(k=1\).

## 2. Protecting the first exit

Drop B-collars of the four-price exceptions and the ends of I as in [the clean start test](radial_active_return.md#1-result), leaving \(\Omega_k(D)\) clean positions. An immediate bounded adjustment along P at a clean site is impossible if its network misses y and the original endpoints. Its open traversal on P is bounded in length and one of its unit changes would contradict the four-price test. A genuine active P ear through \(5r^2\) from a clean site missing y is likewise impossible by geodesicity in the deletion, which places both tips in a clean B-window.

Suppose a transversal S off y has \(o(D)\) sites. Block the P starts in S. For each v of S off P use the [two-fan rule](shared_anchor_portal.md#2-one-replacement-for-each-site-of-a-proposed-cut) for approaches of cost at most r from the original clean starts to v in \(X-y\), missing P after the start. Ignore empty requests. Block the sole possible start or put the common site \(c_v\) into Q as in that rule, with a fan to two different clean starts of total length at most \(r(r+1)\), otherwise off P and y. This costs \(o(D)\) sites. No k-adjustable arm through r from any remaining start can hit Q with open support off P and y. The fan transfer gives a k-adjustable P ear through \(5r^2\) between different clean sites, just excluded.

Run [the localized wave](shared_anchor_local.md#2-the-localized-wave) from the remaining starts, with additional stops \(Q\cup\{y\}\). In this use the boundary counts only other P sites hit by a P step or by an r-ear avoiding those stops internally. This follows directly because every witness stops on its first such label. This boundary costs \(o(D)\): sites within I but not in the start set cost \(o(D)\), and sites outside I are at P displacement at most r from I by geodesicity off y. The localized threshold is therefore met. Mark y, Q, the original endpoints and every ineligible P site used by the wave at the private extraction. If its open set meets P, the immediate operation above is available at a clean position. Otherwise the wave supplies a k-adjustable arm through r. A P or Q arrival has already been excluded. A y arrival starts outside S, and an earlier hit on S off P would have forced a blocked start or an internal Q visit. This contradicts transversality.

Taking all neighbors of y as the transversal proves the degree test. By Menger there are also linearly many approaches disjoint off y after dropping the price and activation restrictions. Retaining those restrictions, one can take at least \(\Omega_k(D/r)\) private supports by greedy selection. This last count does not license simultaneous use on the same simple cycle.

The [fan controls](radial_angular_labels_check.py), [receipt](radial_angular_labels_check.txt) and [original portal checks](shared_anchor_portal_check.py) exercise the first-hit and fan operations.
