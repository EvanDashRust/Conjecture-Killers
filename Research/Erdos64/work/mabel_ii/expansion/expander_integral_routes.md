# Integral separators across metric gaps, with no route-length cap

2 January 2027 UTC. The bounded physical support of [the binary interval proof](expander_binary_intervals.md) also controls **all** detours, including ones with arbitrarily large stretch. This strengthens the fixed-cost statement of [the projected route proof](expander_route_support.md). The main new point is to take a shortest path after deleting the entire fixed support. In any long portion without nearby contacts the detour itself supplies protected intervals independent of the original route.

## 1. Statement

Take the X, \(n,z,N,Q,L_r\) and strict slope hypotheses in [the path support proof](expander_route_support.md#1-a-projection-on-all-real-vertices), with \(2<Q<3\) fixed. In particular X is simple, 2-connected, dyadic-free of order \(n\le2N\), and z counts its vertices below degree three. Let
\[
          B(r)=(1+z)\ln(2r)+n r^{1-Q} L_r^E,
                         \qquad h=\lceil\log_2(2n)\rceil ,
\]
with E sufficiently large and \(L_r=\ln(2n)\) in general. The local log choice uses the additional hypotheses there.

For any geodesic \(P=P_0,\ldots,P_d\), use its branch coordinate
\[
           g(x)=\max\{j:x\sim P_d\text{ in }X[f\ge j]\},\qquad
                          f(x)=d_X(P_0,x).
\]
Here the relation means connected by a path in the displayed induced graph. The coordinate g is 1-Lipschitz and \(g(P_j)=j\). On every step increasing g the actual f-levels agree with g at both ends, by [the projection check](expander_route_support.md#1-a-projection-on-all-real-vertices).

For every sufficiently large integer r, fix the bounded-path support S along P constructed in [§2 there](expander_route_support.md#2-one-fixed-set-of-ordinary-paths-and-regular-positions). Its whole order is \(O(d+1)\), and every g-interval of length s meets at most \(O(s+r)\) of its vertices. The following constants are uniform in P and X at the fixed inputs.

* Every component of \(X-V(S)\) has g-range at most
\[
                        O\big((r+B(r))h\big).                   \tag{1}
\]
* More precisely consider any family of disjoint intervals of integer g-levels \([a_i,b_i]\) with lengths \(l_i=b_i-a_i\ge C_0rh\), where \(C_0\) is sufficiently large. Call an interval bad if
\[
              S_i=\{x\in S:a_i<g(x)<b_i\}
\]
fails to separate \(\{g\le a_i\}\) from \(\{g\ge b_i\}\) in X. Then
\[
                \boxed{\displaystyle
                   \sum_{i\ {\rm bad}} l_i\ll h B(r).}          \tag{2}
\]
These are **actual vertex deletions** in X with no restriction on the prices of the paths being cut. The sets in (2) exclude the two boundary levels. A good interval gives a separator of order \(O(l_i)\), supported within distance r of P. The family of separators is pairwise disjoint.

## 2. Choosing the shortest avoided path

Use the supporting lists on each r-window of P at fixed tolerance
\(\epsilon<\min(1/20,\mu/10)\) and upper slope \(2+\mu\), where \(\mu>0\). Let M be a fixed integer greater than the supporting path length coefficient on each window plus 20. Every site of S is on P or on such an r-window path within S. The failed windows of P retain the original path. Their combined length is \(O(B(r))\) by [the compressed estimate](expander_binary_intervals.md#2-linear-support-for-the-protected-test) in alternating colors. By the [all-root width profile](radial_thin_packing.md#5-width-over-many-levels-and-many-roots) at \(\lfloor r/3\rfloor\), there are also only \(O(B(r))\) levels t where some site with \(f=g=t\) has X distance greater than r from \(P_t\). Call these levels exceptional.

For a bad interval \([a,b]\) write l for its length, p for the total length of failed P windows wholly inside it, and e for the number of exceptional levels in it. If \(e\ge l/10\), immediately pay \(l\le10e\) and omit this interval from the construction.

A path witnessing badness has a portion crossing from g-level \(a+1\) to \(b-1\) entirely off S, by taking the first b and last a before it. Its ends lie in one component of \(X-V(S)\). Take a **shortest** path in that deletion between these ends. Restrict from the last visit to level \(a+100Mr\) before the first visit to \(b-100Mr\) up to that first visit. All its sites now have g-levels in that closed band, and the restriction is still geodesic in the whole deletion. In particular we never assume that restricting a path to a band before minimizing gives shortestness in the deletion.

For each integer t strictly inside the band the last visit to g-level t has \(f=t\), since the next step increases g. If t is not exceptional, this site is within r of S. Retain from the last visit at the lowest such nonexceptional t to the last visit at the highest such t. These last visits are in increasing order. Denote the resulting path by W. Both ends have X distance at most r from S and their g-levels differ by at least \(l/2\), using \(e<l/10\) and large \(C_0\). Every subpath of W is still shortest in \(X-V(S)\).

## 3. Rungs and protected windows on W

Write \(W_t\) for the actual site at time t on W, starting at zero. Call t near when \(d_X(W_t,S)\le10r\). In particular both ends are near. From each near time we obtain a connector between \(W_{s_t}\) and \(P_{a_t}\), of price \(h_t\), satisfying
\[
        |s_t-t|\le10r,\qquad |a_t-g(W_t)|\le Mr,\qquad
                                  1\le h_t\le Mr .               \tag{3}
\]
Indeed take a shortest path from S to \(W_t\), and its first W hit from S. The suffix from that hit stays in the deletion, so shortestness of W bounds the change in time by \(10r\). Extend from its S end to P on one supporting window path, stopping at the first P hit. This only uses S and costs less than \((M-20)r\) extra steps. The connector is simple, its interior misses both W and P, and (3) follows also by the Lipschitz bound. In particular every part of a connector outside S is a single tail of at most \(10r\) steps from its W hit.

Place consecutive full r-edge windows on W leaving fewer than r remaining steps. Test those having no near site. Such a window is geodesic even in X, since a shorter connection would avoid S. In its intersection of open X balls of radius r with poles restored, every site and its two witnessing shortest paths to the poles avoid S. Thus disjointness on alternating windows follows from geodesicity in the deletion, including for windows separated by gaps. Every successful replacement misses the other W sites outside its own window, and different windows permit all simultaneous choices by the same geodesic test. Across different bad intervals the X domains are disjoint by the g-buffer of \(100Mr\). Let w denote the total length of failures on these tested W windows in this interval. The [aggregate estimate](aggregate_intervals.md#1-statement-with-a-reusable-input), or its stronger compressed form, gives
\[
                        \sum (p+e+w)\ll B(r)                    \tag{4}
\]
over the intervals in question. The P and W families are charged separately. No neighborhood disjointness of these two families is needed.

## 4. A long time away from the supports is impossible

Put \(R=r+p+w\). For two consecutive near times j,k the gap \(G=k-j\) satisfies
\[
                                G\ll R .                         \tag{5}
\]
Suppose G is larger than a sufficiently large fixed multiple of R. Use the two connectors from (3). Their W hits are distinct, and the W segment between those hits has price \(G+O(r)\). Let \(L=|a_j-a_k|\).

If \(L>2Mr\), the connectors are disjoint since their P contacts have that distance in X. Together with the indicated W segment and the P portion of length L they give a simple cycle. The P portion lies in the bad interval with margin at least \(99Mr\). Keep every complete successful P window in that portion at least \(3Mr\) from both P contacts there. Their total length is at least \(L-O(Mr)-p\). Their supporting paths in S avoid W. They also avoid both connectors, since their g-levels are strictly between their two poles and each connector stays within \(Mr\) of its contact.

If \(L\le2Mr\), the two connectors might meet. Use their union with the intervening P portion to obtain **one** simple path of length at most \(4Mr\) joining the W hits. Its interior misses W. Use this and the W segment to make a simple cycle, without any price change on the added path. In both cases the cycle is simple in the original graph, including when the two P contacts coincide.

Now keep on W every complete successful window between times \(j+40r\) and \(k-40r\). Apart from the endpoint margins and possible partial windows, all windows there were tested since j,k were consecutive near times. Their total length is at least \(G-O(r)-w\). The windows lie strictly inside the W segment used on the cycle by (3). Their open choices avoid S. If one met a connector outside S, its witness to a W window pole together with the connector tail would give a walk of length at most \(11r\) in the deletion between that pole and a W hit. Their times differ by at least \(30r\), a contradiction. This argument covers the shortened connector in the second case as well. Consequently **all** retained choices on P and W can be made independently on one simple cycle.

Write T for the total original lengths of the retained windows. We have \(T\ge G-O(r)-w\), and the remaining fixed portion of the cycle has length \(O_M(R)\). On every retained window, the integer prices contain
\([(1+\epsilon)r,(2+\mu)r]\). Their integer upper end minus twice their integer lower end is at least \(\mu r/2\) for sufficiently large r. Hence when G exceeds a sufficiently large multiple of R, the entire sum including fixed pieces has upper end greater than twice its lower end. It contains a power of two on the same physical cycle, impossible. This proves (5).

## 5. Large dyadic shifts of time

Interpolate \(F(t)=g(W_t)\) linearly. We claim for every power of two D and real \(x,x+D\) in the time interval of W that
\[
                         |F(x+D)-F(x)|\ll R .                    \tag{6}
\]
Use the interpolation from [the finite shift calculation](radial_fixed_stretch.md#2-a-finite-time-and-height-calculation), now with a uniform gap cost. By continuity take \(y\in[x,x+D]\) with
\[
                y-x+\tfrac32|F(y)-F(x)|=D .
\]
Let \(b'=|F(y)-F(x)|\). Take near j,k within \(O(R)\) of x,y respectively by (5). By (3),
\[
     L=|a_j-a_k|=b'+O(R),\qquad
     |s_j-s_k|=y-x+O(R),\qquad h_j+h_k=O(R).
\]
If \(b'\) exceeds a sufficiently large multiple of R, then \(L>2Mr\), and the W hits differ since \(y-x\ge b'\). The two connectors and the indicated W and P portions give a genuine simple cycle as in §4. Its price is
\[
                        L+|s_j-s_k|+h_j+h_k
                             =D-\tfrac12 L+O(R).
\]
It needs an increase between \(0.4L\) and \(0.6L\) to reach D. The available P windows alone have total length at least \(L-O(Mr)-p\ge0.9L\). Their independent increments contain the sum of the integer intervals from \(\lceil r/20\rceil\) through r. They avoid W since their whole support lies in S. This gives the exact forbidden power, a contradiction. Thus \(b'=O(R)\). Since \(x+D-y=1.5 b'\), Lipschitz continuity proves (6).

The integer length of W is less than n. Write it in binary and apply (6) along its successive dyadic steps. The displacement of the two ends is at least \(l/2\). Therefore \(l\ll h(r+p+w)\). By the lower assumption \(l\ge C_0rh\), with \(C_0\) sufficiently large, absorb the term in r. Formula (4) and the earlier payments for exceptional levels give (2). For a component of the deletion, its minimum-to-maximum interval of g-levels is bad if its length reaches this threshold. The singleton family in (2) proves (1).

## 6. Further tests and controls

For the version with actual banks of exterior labels, see [ordinary cuts in disjoint strips](expander_label_strips.md). [Finite checks](expander_route_checks.py) verify the small-list interpolation bound, the allocation of distinct two-price tests, the projected heights, 750 exact shift calculations and four physical cycles of length 4096, including a common P contact and intersecting approaches. [Receipt](expander_route_checks.txt). These synthetic graphs check the geometry and arithmetic of the operation. They are not examples satisfying the exclusion premise.
