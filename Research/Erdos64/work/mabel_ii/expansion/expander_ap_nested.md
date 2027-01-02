# Why the same-rail loss cannot be removed by path order alone

2 January 2027 UTC. This is a negative control for [the return sum](expander_ap_returns.md). Nested returns on the same rail can be long even in a simple 3-connected skeleton, and even with a power saving in every fixed linkage rank after power-smaller vertex deletions. This is **not** a realization by full dyadic-free slots.

## 1. A graph

Fix \(0<\gamma<1/2\), a signed price threshold g and a fixed integer M divisible by three and greater than g. Take d large and
\[
           k=1+\lceil d^{1/\gamma-1}\rceil,\qquad
           D=3Md(k-1),\qquad d=\Theta(D^\gamma).
\]
Use k different sites \(z_1,\ldots,z_k\), called the original sites. Give every pair a private path of M edges, as in the M-subdivision of a complete graph.

Between each \(z_i,z_{i+1}\) add a private ladder with these two outer tips, using the following actual unit-edge paths. From each tip run a side with ranks 0 through d, taking M edges between consecutive ranks and with rank zero at the tip. At each rank 1 through d join the two corresponding sites by a private rung of Md edges. Each attachment is at the displayed sites only. Write X for this graph.

Add a new vertex y adjacent to **all** sites of X, obtaining T. Designate one of these new edges as a marker if desired. Mark the rest of its incidences, with no mark on X. Work with unit weights on T. The order of T is polynomial in D.

X is 2-connected. Its initial complete subdivision is 2-connected, and the added sequence is one outer-tip ear using the deepest rung followed by the other rungs as ears. Thus T is 3-connected and has diameter two. Every simple T path has at most two marks. All cycles in X have price divisible by three, since the graph is an M-subdivision. In particular X is dyadic-free.

In fact on any one simple path of X, all proper changes between two **internal** sites, keeping both exterior flanks and not using y, have price difference divisible by M. Every site strictly inside one M-subdivision has degree two. Hence a changed path uses the same permitted half of any such chain at the ends of its window, until a branching site or the other end is met. Equivalently, split the two full paths at their sites of the graph before subdivision. Their initial and final partial chains are identical by the fixed first and last edges. If one has no such site then it admits no other realization with those initial directions. Everything in between costs a multiple of M. Thus every signed sum of differences in such a window misses \([1,g]\).

## 2. The original packing

Any simple path between the outer tips inside one ladder uses exactly one rung. Indeed, up to its deepest rank both longitudinal links across each level have to be used, since the path enters and leaves the region above that level. All earlier side sites already have both longitudinal incidences used. Only at the deepest rank is a crossing possible. Thus its price is at most \(3Md\), attained at rank d.

Take P through the k original sites in order, using the deepest rung each time. Its length is D. Each rung below rank d gives a distinct return to P with all interiors and all tips disjoint. There are \((d-1)(k-1)=\Theta_M(D)\) of them, each of length \(Md=\Theta_M(D^\gamma)\). The two tip orders are opposite along P in each ladder.

Conversely take any b disjoint paths in T. After removing y the remaining at most \(b+1\) paths split at visits to the k original sites. There are at most k passages between consecutive original sites, each through \(3Md\) edges by the preceding calculation or one complete-subdivision edge. At most \(2(b+1)\) other portions, including paths entirely off the original sites, have to be charged. Each belongs to a single ladder or to a single subdivided complete-graph edge, costing \(O(Md^2)\). Thus the total length is at most
\[
                       3Mdk+O((b+1)Md^2).
\]
Since \(d^2=o(D)\), two disjoint D-edge paths are impossible. The original rail attains the maximum packing number one. Its other rungs have summed price \(\Theta_M(D^{1+\gamma})\) and square sum \(\Theta_M(D^{1+2\gamma})\). The graph even satisfies the scale choice in [the strict square-root test](expander_ap_returns.md#3-a-power-below-the-square-root). At any fixed \(\lambda<\min(1/8,1-2\gamma)\) the same sum bound on a family at \(D^{1-\lambda}\) gives \(O(D^\lambda)\) paths.

## 3. Linkage checks with real deletions

Take up to \(D^{1-\eta}\) deleted vertices, \(0<\eta<1\) fixed, and \(D^{o(1)}\) suppressed edges. We claim every surviving component has diameter at most \(D^{1-\delta}\) for some fixed \(\delta>0\). If y survives, all but \(D^{o(1)}\) remaining sites are its neighbors. In its component a shortest approach meets one of these after at most \(D^{o(1)}\) steps. Other components have at most \(D^{o(1)}\) sites.

If y was deleted, record p surviving original sites. In the abstract complete graph on those p sites omit each edge whose M-step path is damaged. At most \(B=D^{1-\eta}+D^{o(1)}\) abstract edges are missing. If \(p>10\sqrt B+10\), all but at most \(8B/p\) sites have abstract degree at least \(3p/4\), by counting missing incidences. Any two of these good sites have a surviving connection of price through \(2M\), via a common neighbor. Otherwise designate all p sites bad. In both cases there are \(O(1+\sqrt B)\) bad sites.

On any surviving simple path shorten between the first and last good sites, if present. A walk suffices for the upper bound. All its other original visits are to bad sites. The same whole-ladder and end estimates as in §2 bound the resulting distance by
\[
             O\big(Md^2+Md(1+\sqrt B)\big)
                   =O_M\big(D^{2\gamma}+D^{\gamma+(1-\eta)/2}\big).
\]
Both exponents are below one. This proves the diameter claim. It implies a power saving also for every feasible fixed rank as in [the marginal induction](expander_ap_losses.md#5-fixed-higher-ranks), using the diameter claim anew at each smaller positive loss margin.

Actual physical realizations of the marked incidences are absent in this example. In particular adding a bare universal vertex would introduce dyadic cycles. The example therefore cannot be used against an argument charging actual full stars, true powers at that label, or signed witnesses passing through the marked links.

[Checks](expander_ap_returns_check.py) and [receipt](expander_ap_returns_check.txt) test the through traversals on small ladders and examples of the subdivisions. The [separate direction count](expander_ap_directions.md#4-a-nested-family-with-a-common-rung-length) needs genuine additional arms.
