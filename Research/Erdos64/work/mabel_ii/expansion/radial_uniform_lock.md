# A one-sided physical lock supplies a whole boundary separation

1 January 2027 UTC. This is a finite extension of [Vivian 818 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/74b17643/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-818.md). The cut is useful when the locking prefix is shorter than the price gap, even if the lower terminal price is arbitrarily far above that gap.

Take actual consecutive terminal prices \(a<b\), \(g=b-a\), on a connected graph G. Fix a simple upper witness \(P=v_0,\ldots,v_b\). Let r be the least prefix length such that no path of price at most a has that prescribed prefix. Then \(1\le r\le a\). Delete \(Y=\{v_0,\ldots,v_{r-1}\}\) and take X the component containing \(x=v_r\) and \(y=v_b\). For every real incidence \(v_i u\) from Y to X, the integer
\[
                       i+1+d_X(u,y)
\]
is an actual price. Use the prescribed prefix through \(v_i\), this incidence and a shortest path in X. Thus each such incidence is low at price at most a or high at price at least b. Both occur already at \(v_{r-1}\) by the releasing-one-edge argument of Vivian 818. Indeed the x incidence is high by the lock, and the first different step of a path agreeing through \(v_{r-1}\) starts a continuation lying wholly in X.

If u is a high foot at index i and v a low foot at index j, the triangle inequality gives
\[
          \boxed{\quad d_X(u,v)\ge g+j-i\ge g-r+1.\quad}       \tag{1}
\]
This categorizes **all** incoming incidences, including at vertices of arbitrary degree. In particular for \(r<g\) the two sets of feet are disjoint. Short contacts at earlier prefix labels cannot merge their classes by many successive small steps.

Use the binary parity of all high incidences. It is nonzero on G by joining the high and low feet at \(v_{r-1}\) inside X. Every simple cycle of nonzero parity has a passage through X between opposite types. Indeed each X visit with two contacts of one type contributes even parity. No other edge leaves X except to Y, by construction. Thus each witness contains at least \(g-r+1\) physical edges in X alone. Equivalently the least threshold for generating the cycle space of G by short cycles is at least \(g-r+3\). This proof does not assert that every cycle using both types at one prefix vertex must itself avoid the other prefix vertices.

Let now G be dyadic-free of order \(w\le2N\), with z low sites, and use \(p,q,b_*,F\) from [the merger bound](radial_uniform_mergers.md#1-first-connections-at-a-boundary), with \(b_*=p/q,\ F(L)=L^q/\ln^p(2L)\). On the connected test consisting of X and Y with all actual edges between them and the prefix edges, there are at most \(z+r\) low sites. Consequently
\[
              g-r+1\ll z+r+(|X|+r)^{1/q}\ln^{b_*}(2+|X|+r).
\]
If \(z+r\le c g\) at a sufficiently small fixed c, this gives the **local** order bill \(|X|\gg F(g)\). Using the entire G instead gives \(w\gg F(g-r+1)\) when just \(z\le c(g-r+1)\), without paying the r cut labels. These follow directly from the [blockwise representative](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host). If \(G\) is 2-connected, the [support-neighborhood bill](radial_uniform_support.md#3-annular-consequences-and-all-centers-at-once) is available in G for a shortest nonzero cycle.

One can localize by first depth as well. In X measure distance from Y, allowing just the final edge into Y. Let T be the first depth with a reached component containing both a low and a high foot. Then \(2T+1\ge g-r+1\), since up to depth T every site can approach a foot at cost at most \(T-1\) and a connected passage between the types yields an edge or site with different approach types. In the test on the prefix and all X sites of depth at most j for any \(j\ge T\), the parity is nonzero. Every witness reaches depth at least T. If \(z+r\le cT\), for each such j either the reached X volume is \(\Omega(F(T))\) or the actual X layer j has \(\Omega(T)\) sites. Restore the prefix path which connects the relevant labels, then apply the rank-one comparison at actual order, with new low sites only on Y and the last layer.

When \(r\ge g\), (1) by itself does not separate the two lists. In particular a short X passage between a low and a high incidence may then pay for that switch by a jump backwards among the old prefix indices. It would be unjustified to claim the full gap for this passage merely from the two feet at the last vertex freed.

For a geometric check take the six-cycle \(0,1,2,3,4,5,0\) with chord \(03\), and subdivide **every** edge into three steps. All cycle lengths are multiples of three. Use the expanded path \(1,2,3,0,5,4\), of length 15 between 1 and 4. The lower price is 9, the gap 6 and the one-sided lock length 7. From the old labels 1 and 3 the first new sites towards 0 are respectively a low and high foot, at residual distance four via 0. This graph has extra bivalent sites. It disproves the unrestricted geometric assertion that all opposite foot distances reach the full gap. Run `python -B radial_uniform_lock_check.py` for [the atlas checks](radial_uniform_lock_check.py) and [receipt](radial_uniform_lock_check.txt).
