# A two-thirds price gap at logarithmic bisection cost

2 January 2027 UTC. The [cyclic hub construction](shared_power_obstruction.md) can be strengthened by putting **a sequence of alternating fans on each side of a hub**. The successive discharge of occupied fan centers either deletes a long run of old edges or sends an incident edge to the next level. Both costs occur before any particular choice of orientation of the new path is needed.

There are simple 2-connected dyadic-free graphs of order \(\Theta(m)\) with diameter \(O(\ln m)\) and a specified ordinary pair of vertices for which m is their maximum simple path price and
\[
              \boxed{\quad m-\text{next smaller price}
                                      =\Theta(m^{2/3}).\quad}      \tag{1}
\]
The same holds for cycles through one prescribed edge or paths avoiding that edge between its ends. In particular **ambient bisection alone cannot give a smaller exponent** with a fixed logarithmic or bisection-power loss. These examples have linearly many bivalent sites. They do not refute a stronger result using the actual low count or a full-star assumption. No counterexample to the conjecture is proposed.

## 1. The old path

Take a positive odd integer r and put
\[
             k=3^r,\qquad q=k+1,\qquad G=kq,\qquad
                          \pi(i)=4i+1\bmod k .
\]
Use hubs \(h_0,\ldots,h_{k-1}\) in this order on a path P from \(x=h_0\) to \(y=h_{k-1}\). The auxiliary description is first on **marks**, the vertices of this path before subdivision. Between successive hubs \(h_i,h_{i+1}\) put one interface \(u_i\). Use one ladder from \(h_i\) to \(u_i\), owned by i, and a separate ladder from \(h_{i+1}\) to the same interface, owned by \(i+1\). The latter is traversed in reverse. A ladder has no other sites in common with any other ladder.

In a ladder put \(v_0=h_i\) for its owner i and \(v_1\) its interface. Use new pivots \(v_2,\ldots,v_q\). Starting from its owner's hub the old order is
\[
            v_0,v_2,v_4,\ldots,v_q,\ v_{q-1},v_{q-3},\ldots,v_1 .
\]
For each \(0\le j\le q-2\) the old portion between \(v_j,v_{j+2}\) has length \(2q\) in steps, the **fan interval** of index j. The central portion between \(v_q,v_{q-1}\) has G steps. All step interiors between pivots are filled with new marks. Thus every ladder has
\[
                  2q(q-1)+G=3kq
\]
old steps and P has \(M=6(k-1)kq=6k(k^2-1)\).

Use just these additional edges, called chords.

* Every internal mark of the fan interval of index j has a chord pointing to \(v_{j+1}\). These are the **fan chords**.
* Every midpoint mark of a fan interval, and every internal mark of a central portion, has a chord pointing to \(h_{\pi(i)}\). These are the **hub chords**. Here i always denotes the owner of that ladder.

The direction is for counting. Since \(\pi(i)\ne i\), hub chords leave the entire ladder. No fan chord ends at a hub and none of the pivots or hubs is the source of a chord. In particular all chords are different, and a nonmidpoint internal mark of a fan interval has just one chord.

Replace every old step by a private path of length six, every chord by a private path of length three, and add a private return of length six from y to x. This finishes the simple graph X. The actual price of P is \(m=6M\). There are \(3kq-1\) chords per ladder, so the order is \(\Theta(m)\). The old path and return make a cycle. Adding the subdivided chords preserves 2-connectivity. Every cycle uses whole subdivided edges, so has length divisible by three.

## 2. Distances

The map \(\pi\) is a single permutation cycle. For instance
\(\pi^j(0)=(4^j-1)/3\bmod k\). At a positive j prime to three, \(4^j-1\) is divisible by three exactly once, by reduction modulo nine. Cubing a power of four increases the exponent of three in that difference by exactly one. Indeed \(a^2+a+1\equiv3\bmod9\) for \(a\equiv1\bmod3\). Hence the first return time is \(3^r\).

Every mark of any ladder is within a fixed distance of \(h_{\pi(i)}\). In particular each \(v_j\), \(1\le j\le q-1\), has a connection by a fan chord from its corresponding midpoint, followed by that midpoint's hub chord. Any internal fan mark can reach its own pivot. The two remaining extremes \(v_0,v_q\) have an old neighbor with such access. Thus \(h_i\) and \(h_{\pi(i)}\) are at bounded distance, as are consecutive hubs \(h_i,h_{i+1}\) by the shared interface. Starting at \(h_0\) one can reach any \(h_j\) in \(O(\ln k)\) steps by building j in base four. For each prefix t, move to \(h_{4t+1}\), then at most two index steps for the next digit. There is no wrap since \(k\equiv3\bmod4\) and \(4t<k\). All subdividing vertices are within a constant of a mark, proving the diameter bound. The same bound suffices for the bisection property.

## 3. A detour with fewer than G missing steps reaches every hub

Take any simple x,y path other than P and the return. It cannot use even part of the return. Compress at the marks, and let s be the number of omitted old P steps and c the number of used chords. It visits at most \(M+1\) marks. Hence
\[
                c\le s,\qquad c>0,\qquad
             m-\text{actual price}=6s-3c\ge3s.                \tag{2}
\]

Suppose \(s<G\). First there must be a hub chord in use. Otherwise all chords available are noninterleaving in P order. For a check, read the even pivots and the odd pivots each in increasing index order, on opposite rails. Each fan interval points to the intermediate pivot of the other rail. The interior tips of a fan therefore lie strictly between the corresponding tips of the preceding and following fans on that rail, while on the other rail its pivot separates their open intervals. Thus the order in the two coordinates is nondecreasing, allowing ties in one fan. Distinct ladder interiors are disjoint in P order as well.

A used fan chord has the whole central portion of its ladder between its tips. No open site of its span can have an edge to a site strictly outside the closed span, by noninterleaving and the absence of hub uses. A simple x,y path traversing the chord cannot also visit such an open site. Indeed a trip through open sites would have to enter and leave by the two chord ends, already joined by the chord. Neither global terminal is an open site. This would omit at least G old steps.

Now suppose a hub receives a used hub chord, counting it regardless of traversal direction. Its degree on the new path forces omission of at least one incident old step, including at a terminal. In the corresponding owned ladder at least one old step is retained, since that ladder has more than G. Some hub chord must go **from** the ladder in the new path. Otherwise, with the step from its owner omitted, its sites off the owner and interface can connect to the rest only at the interface. They include neither terminal, so a simple x,y path cannot visit them at all. Here it matters that the owner's own hub is not a fan target.

Consequently a used hub chord into \(h_i\) forces one into \(h_{\pi(i)}\). All k hubs receive a used chord, and at least k old incidences at hubs are omitted.

## 4. Paying for the missed incidences

Give all hubs rank zero and the pivots \(v_j\) rank j. An interface shared by two ladders has rank one just once. At any visited pivot of rank at most \(q-2\), including a hub, the number of missing incident old steps equals the number of used chords into that pivot. This follows from path degree, counting one at a terminal and two elsewhere. At an unvisited pivot both old incidences are absent. We call each missing old incidence at these ranks a discharge.

Classify a discharge by the length of the **maximal consecutive run** of omitted old steps containing its missing step.

* A long run of length \(a\ge q\) contains at most \(1+a/(2q)\) pivots including hubs, by their spacing on P. At most two discharges occur at each. Hence at most \(3a/q\) discharges belong to this run. Across all long runs their count is at most \(3s/q\).
* For a short run of fewer than q steps, follow the run in the direction of the specified missing step to its endpoint w. That endpoint is at a positive distance less than q. Since the initial rank is at most \(q-2\), w is an internal mark of a fan interval and is not its midpoint. This holds also at a shared interface, where the two neighboring intervals both have index one. The endpoint has one retained old step. Its other incident path edge must be its unique fan chord, pointing to a pivot of rank differing by exactly one from the initial rank. Distinct short discharges require different such chords: a short run contains at most one pivot, its two directions have different ends, and each endpoint w has just one incident omitted old step.

For \(0\le j\le q-2\) count discharges at ranks at most j. There are at least k plus the number of short discharges in these ranks whose chords end in the same ranks. Indeed those discharges produce distinct used fan chords into this set and the k incoming hub chords are additional. After cancellation, at least \(k-3s/q\) short discharges must leave the rank set. Each such discharge starts at rank j and sends its chord to rank \(j+1\). These used chords are distinct **over all j**. In particular,
\[
                             s\ge c\ge (q-1)(k-3s/q).
\]
This already gives \(s\ge kq/6\) for \(q\ge4\). The same weaker inequality holds when \(s\ge G\), and the short return also loses more than \(G/2\) in actual price.

It follows that P is longest and the preceding price is at least \(G/2\) below it. Conversely use the fan chord from the last internal mark before \(v_q\) in its final even fan to \(v_{q-1}\). It skips \(G+1\) old steps, giving a simple path at price loss \(6G+3\). Thus the gap is \(\Theta(k^2)=\Theta(m^{2/3})\). Every cycle using any one specified edge of the private return uses that entire return and an x,y path otherwise avoiding it, so the same bounds hold after adding six. Removing the specified edge instead gives the corresponding price test with its endpoints fixed.

[Finite checks](expander_ladder_obstruction_check.py) and [receipt](expander_ladder_obstruction_check.txt) cover the layout, noninterleaving, hub distances, short discharges, powers of three, and explicit shorter paths. The all-orders conclusion uses the counting proof above.

An optional exact check with python-sat runs via `python -B expander_ladder_obstruction_check.py --exact`. On the \(k=3,\ m=864\) instance it gives [second-best gap 36](expander_ladder_obstruction_exact.txt), checking all smaller losses from the encoded degree conditions with detached cycles excluded. The integer objective \(2s-c\) is s plus the number of omitted marks by those degree equations. The regular receipt above uses only the Python standard library and includes the \(k=27\) instance. The even-exponent case \(k=9\) in those geometry tests is for the fan and incidence calculations only.
