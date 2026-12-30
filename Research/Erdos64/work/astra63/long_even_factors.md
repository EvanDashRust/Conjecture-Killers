# All sufficiently long even polygons with an explicit threshold

30 December 2026 UTC. This extends [the path strategy for odd polygons](uniform_odd_factors.md) to every even \(k\ge470\). The proof for \(k\ge1922\) uses inequalities alone. Below that cutoff a short list of integer inequalities is checked by [the script](check_long_even.py). No upper bound on order, girth assumption or comparison at a minimum is needed.

## 1. Result and parity at a blocked terminal

Take any nonempty finite family of disjoint simple k-cycles with all their vertices matched by seams between different cycles, at most one seam between any given two cycles. Then there is a simple cycle of physical length a power of two if k is even and at least 470. Work in this subgraph only. The quotient with one site per polygon is a simple k-regular graph.

Put \(k=2m\) and choose r as follows.
\[
 r=\begin{cases}
     67 &235\le m\le238,\\
     69 &239\le m\le247,\\
     \lfloor(m-1)/3\rfloor &m\ge248 .
   \end{cases}
\]
Thus \(r\ge67\) and \(3r+1\le m\le3.6r\). A passage between two sockets at shorter cyclic distance d has prices, including one outgoing seam,
\[
                m+1\pm g,\qquad g=m-d .
\]
The two options have the same parity even at \(g=0\). Call g the normalized gain. Along a simple path in the quotient use distances from 1 through \(2r\), subject to two rules.

1. Every subword of at most r successive distances has all letters distinct.
2. Every subword of length r has an odd normalized gain.

From the last arrival, at least r distances are eligible as a next turn. At most \(r-1\) were just used, and only when those \(r-1\) normalized gains were all even do we need to forbid the one remaining even choice. Each allowed d offers two different exits to different polygons, none to the predecessor. We show the path can always grow, which is impossible.

If all these exits are blocked, each closes a suffix of the quotient path by an edge to a different earlier site, called its pivot. Let H be the number of old internal turns strictly between this pivot and the terminal. The H values are distinct positive integers. We prove below that a circuit of even physical parity works if it contains r consecutive allowed turns satisfying the two rules, any further allowed turns and at most three arbitrary turns.

For \(H\ge r-1\), the new closing distance together with the preceding turns gives such a word. Only the pivot is arbitrary. Thus all these circuits are odd in the absence of a solution. Two such exits with \(H>I\) give a circuit consisting of the portion between the pivots and the two edges to the terminal. It has even physical parity. Indeed give socket positions on each polygon alternate bits. The parity contribution of a turn is one plus the sum of its two bits, so the circuit parity is the sum of fixed edge bits on its seams (one plus their socket bits). The two suffixes cancel on their common edges. The new circuit contains \(H-I-1\) old turns and just three possibly arbitrary ones. It follows that \(H-I\le r\). Thus only \(r+1\) exits with \(H\ge r-1\) are possible, and only \(r-2\) earlier values of H remain. This is fewer than \(2r\), as required. Start from any single edge to finish.

## 2. The sufficient width

For the r different normalized gains put W equal to their sum. It suffices that the subset sums contain \([A,W-A]\) with
\[
            C=W-2A\ge m-2,\qquad
                   3C\ge(r+3)(m+1)-2.                       \tag{1}
\]
Indeed the resulting physical prices contain all values of the correct parity from \(r(m+1)-C\) to \(r(m+1)+C\). Each further turn adds its normalized gain to the radius by overlap on the step-two grid, since its gain is at most \(m-1\). At an allowed turn \(3g\ge3(m-2r)\ge m+1\), and each arbitrary turn can cost at most \(m+1\) in the second inequality.
At the final even parity the upper price is at least twice the lower minus two. This interval on the even integers contains a dyadic, since the lower endpoint is even and at least four. We prove (1) in two cases.

## 3. Two neighboring gains are present

Use one consecutive pair to obtain differences zero and one, by taking exactly one gain there. Build more disjoint pairs as in [the odd case, §3](uniform_odd_factors.md#3-an-integer-argument-for-kge241). After i pairs let w be the guaranteed width of subset sums of their positive differences, starting at \(i=w=1\). For \(v\le w+1,\ 1\le u\le v\), a pair with difference between u and v exists if
\[
        r-2i>u\lfloor 2r/(u+v)\rfloor+\min(u,2r\bmod(u+v)).
                                                                  \tag{2}
\]
Indeed in each interval of \(u+v\) integers the occupied positions modulo \(u+v\) would otherwise be disjoint from their sum with \([u,v]\), forcing at most u positions by consecutive translations. The remaining partial interval satisfies both that bound and its size bound. Increase w by u. Stop when \(w\ge r+2i\), writing \(a=r-2i\). If y is the actual summed difference of the pairs, choosing one member per pair now gives every integer from some P through \(P+y\), with \(y\ge w\).

The a remaining gains have neighboring gaps at most \(2r-a+1\le w+1\). Let \(\sigma_j,\tau_j\) be the sums of the j smallest and largest remaining gains. Choosing j of them together with the pairs gives the full integer interval \([P+\sigma_j,P+y+\tau_j]\), by increasing one selected index by one at a time. For some h with \(0\le 2h\le a\), require
\[
                     m-a+h(h+1-a)\le w+1 .                    \tag{3}
\]

The left side bounds \(\sigma_{h+1}-\tau_h\) above by using the upper list \(m-a,\ldots,m-1\). The list exceeds the actual sorted gains by a nonincreasing sequence of nonnegative numbers. Also \(\sigma_{j+1}-\tau_j\) is convex in j and symmetric about \((a-1)/2\), by differencing and complementing. Thus the indicated intervals join for \(h\le j\le a-h\). They cover a symmetric central interval of width at least
\[
                   w+(a-2h)(m-2r)+a(a-1)/2-h(h-1) .          \tag{4}
\]
Indeed the paired choices are symmetric in their full sum and contribute y. Use the lower list \(m-2r,\ldots,m-2r+a-1\) for the rest, since the gains exceed that list by a nondecreasing nonnegative sequence.

For \(235\le m\le960\) the [integer calculation](check_long_even.py) takes \(v=\min(w+1,2r-1)\) and the largest permitted u at each step, and checks that (3) and (1) hold using (4) for some h. For \(m\ge961\), \(r\ge320\). Until stopping or reaching \(\lfloor r/10\rfloor\) pairs, take \(v=w+1\), \(u=\lceil v/4\rceil\). Thus \(2\le v\le1.2r\). The right side of (2) is at most \((2r+v)u/(u+v)\), since the extra from the remainder is at most \(uv/(u+v)\). For \(v<16\) this is at most \((2r+15)/3\). For \(v\ge16\) it is at most \(3.2r(5/21)\). Both are below \(0.8r\).

Each step multiplies \(w+1\) by at least \(5/4\), and
\(2(5/4)^{\lfloor r/10\rfloor-1}>1.2r+1\)
starting at \(320\le r\le329\) and persisting in steps of ten. Thus stopping occurs with \(a\ge0.8r\). Taking \(h=4\), the left side of (3) is at most \(23-r\), and (4) is greater than \(1.08r^2\). This gives (1).

## 4. No two neighboring gains

The r gains in a range of \(2r\) integers are then one or two arithmetic progressions of step two. Indeed after the \(r-1\) gaps of at least two there is just one unit of possible additional span. Remove one odd gain e, from the end of its progression. A surviving progression has length \(a\ge(r-1)/2\). Use a longest one.

The subset sums of the progression at any fixed even cardinality j give every even value between \(\sigma_j,\tau_j\) by index moves, now for this progression alone. For even j from 8 to \(a-8\) these ranges join on the even lattice. In fact
\[
         \sigma_{10}-\tau_8\le 2(m-10a+82)
                         \le 2(3.6r-5(r-1)+82)<0 .
\]
The first bound uses the upper progression starting at \(m-2a+1\) and ending at \(m-1\). As in §3, \(\sigma_{j+2}-\tau_j\) is convex and symmetric about \((a-2)/2\), proving the claim.

Write V for the sum of this progression and l for its smallest member. We have every even value from \(\sigma_9=9l+72\) through \(V-\sigma_9\), since the final even cardinality omits at most nine entries. Adding e optionally therefore gives every integer in \([\sigma_9+e,V-\sigma_9]\), with losses at most \(10m\) at each end relative to the new total. Its width is
\[
          (a-18)l+a(a-1)-144-e\ge m-2
\]
since \(a\ge33,\ l\ge m-2r\ge m/3,\ e<m\). Thus all other gains extend it by their whole amounts. Finally \(W\ge r(m-r-1)\) by the two-unit gaps, and
\[
                    3(W-20m)\ge (r+3)(m+1)-2.
\]
The last inequality follows already at \(m=3r+1\), since \(3r^2-2r\ge63(3r+1)+1\) for \(r\ge67\), and the difference increases with m. This proves (1) and the theorem.

[The receipt](check_long_even.txt) accompanies the finite inequalities and small independent subset and parity checks. Only the actual simple quotient cycles with their true alternating arcs lift in the argument.
