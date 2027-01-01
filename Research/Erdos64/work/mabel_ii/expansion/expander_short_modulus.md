# Short tests at less than the square root of inverse expansion

1 January 2027 UTC. This combines [the binary signature reduction](expander_binary_columns.md) with [the quotient estimate after deletion](robust_rank.md). The output concerns the actual least-price transits and all options up to a stated cutoff. The distinction from full stabilization of the link integer matters.

## 1. Rank on a trial and on its genuine skeleton

Assume a simple dyadic-free original host X of order \(u\le2N\) has \(d=O(u/t)\) low sites, \(u^{c_0}\le t\), \(u/t^2\to\infty\), where \(c_0>0\) is fixed. Take \(\tau=\delta/4\) from [the general signed theorem](signed_power.md#1-result). For a trial use the cumulative explicit list Q and additional pruning loss U of [the trial argument](expander_multiscale.md#4-the-stable-trial), requiring
\[
 |Q|\le C u/t,\qquad |N_X(U)\cap V(K)|\le C u/t.
\]
Here K is the remaining connected induced graph, of order at least \(0.99u\) and expansion at least \(1/(4t)\), with \(V(X)=V(K)\sqcup Q\sqcup U\).

Take the graph induced by \(V(K)\cup Q\) **before** deleting Q. Only \(O(u/t)\) of its K sites can be low, since among previously full K sites only the surviving neighbors of U are at risk. Thus the [arbitrary deletion estimate](robust_rank.md) with global logarithm gives
\[
   \tau_L(K)\ \ll_\tau\
     u\left(\frac{\ln(2u)}{L}\right)^{1/(1-\beta)}
          +u\,t^{-\beta}\frac{\ln(2u)}{L},
       \qquad \beta=1/2+\tau^2/10^5 .                            \tag{1}
\]
This use pays no degree factor on Q and does not charge the order of U to the rank. Alternatively [the earlier deletion proof](deleted_support.md#2-a-uniform-rank-test-with-the-labels-paid-once) gives (1) for any fixed \(\beta<1/2\) sufficiently close to \(1/2\), without a path moment.

Use the [central skeleton](expander_finite.md#2-geometry-and-the-integer) T of K. The binary span S of T cycles with a genuine lift of price at most L has codimension
\[
                            h\le \tau_L(K).                      \tag{2}
\]
Indeed project an even edge set to T by taking the incidence parity inside each link at one of its poles, the same at either pole. All hanging groups contribute zero at their one joint. Every even T set lifts by lifting its simple-circuit decomposition, or by selecting a transit on each used link. A simple K cycle either has zero image or visits at least three anchors and projects to a simple T cycle with its actual price. A cycle visiting just two anchors must traverse the same link twice and has zero parity there. Thus the map projects the short span into S, proving (2).

Set
\[
         0<\zeta<\beta-1/2,\qquad
                  L=\lceil t^{1-\beta+\zeta}\rceil .
\]
Then \(h=O(u/t^{1+\zeta/2})\) by (1)–(2). The choice can be made independently at every allowed working trial.

## 2. What follows for short choices

Let \(D=(2+\lceil\log_2(2|E(T)|)\rceil)L\). For large t there is a lifted T cycle of price below D. Indeed the T rank is at least half its order since T is 3-connected, thus \(\Omega(u/t)\), while \(h=o(u/t)\). Suppose g is an odd divisor of every lifted T cycle price at most D. Apply [the binary reduction §§4–5](expander_binary_columns.md#4-short-cycles-and-odd-divisibility). At additional explicit cost \(O(u/t^{1+\zeta/2})\) and subsequent pruning, all surviving anchors are in a single part where every T edge still in use on a projected cycle has a minimum price at most L divisible by g. All its other prices up to L also vanish modulo g. Here and in (2) the prices are attached to the **original T edges**, not to potentially longer composite edges of a later comparison graph.

In particular any such core with a surviving original direct link among original T edges used in a projected cycle forces \(g=1\). Where g is nontrivial every used link has at least two open stations on its shortest route. Taking the odd part of the gcd of switch offers gives the same divisor test when each short test was supplied with three distinct physical exits. Indeed the three signed arc changes sum to the whole price. The required exit and simultaneous-choice conditions are separate from the divisibility argument.

## 3. Remaining arithmetic

The cutoff D here is \(o(\sqrt t)\), in contrast to the larger cutoff obtained by using a bulk radius. Two restrictions remain.

* Agreement at prices through L does not give agreement of *all* through prices. For example a link may have a short private path of length three and a second private path of length \(3m+1\) for large m. All its options up to any intermediate threshold vanish modulo three. Longer choices need not. The two paths alone can be dyadic-free by choosing \(3m+4\) non-dyadic. They have bivalent internal sites and do not establish an obstruction with full stars.
* Equality modulo an odd number for the short signature test does not give the two-part of the required switching modulus. In particular taking parity at the whole edge set cannot license division by powers of two in the intersection calculation. A higher-order physically usable switch list, or a direct treatment of the true long options, would still be needed to upgrade [the expansion exponent](expander_endpoint.md) from this short basis alone.

The support cost of the protected trees also still enters that exponent. This use of binary rank is robust under ordinary trial losses, without asserting automatic persistence of every short circuit after deletions. There is also a [smaller arithmetic list](expander_multiscale_switches.md) which avoids the need for the short divisibility test but still needs protected access.
