# Independent finite check of the two-terminal series-parallel classification

29 December 2026 UTC. Consider a simple two-terminal network formed from single edges by series and parallel composition, with otherwise disjoint operands. Add one arm to the same external apex at every internal bivalent. A slot or arm is bare of price one or offers the full positive integer interval \([l,2l+1]\). Require every simple cycle of this augmented graph to avoid all dyadics for every independent choice of prices. The cycles through the apex are exactly the inter-arm tests. The two poles have no arm requirement.

Write \(E\) for an edge, \(T\) for the triangle with a direct pole edge, and \(X\) for the parallel join of \(EE\) and \(ETE\). Thus \(X\) has routes \(x,u,y\) and \(x,a,b,y\) with an extra triangle \(a,w,b\) at \(ab\).

The possible topologies are exactly
\[
 E,\ EE,\ EEE,\qquad E^i B E^j
 \quad (i,j\in\{0,1\},\ B\in\{T,X,TET\}).
\]
In \(X\) and \(TET\) all slots including the internal arms are bare. In a standalone \(T\) the triangle is bare, and its single arm can be arbitrary because it lies on no cycle of that network.

## Arithmetic behind the test

For a logical cycle of \(k\) slots let \(A\) be its exact set of active slots, with \(a=|A|\), and let \(S=\sum_{e\in A}(l_e-1)\). The independent interval is
\[
                [k+S,\ k+2S+2a].
\]
Avoidance requires a power of two \(P\ge2\) such that
\[
             S+\lfloor k/2\rfloor+1+a\le P\le S+k-1.
\]
In particular \(k-2a\ge3\), all triangles are bare and squares are impossible. At fixed active support the same \(S\) must work on every cycle with that support. If the integer ranges for \(P-S\) intersect, the checker allows the group. Otherwise two powers differ. Their difference is at most the maximum logical length in the group. It is at least the smaller power, so \(S\) is at most that same maximum. All such nonnegative integers are checked, including \(S=0\) for active \([1,3]\). Different active supports need not be made consistent in this relaxation. Hence every exclusion holds for arbitrary integer lows.

## Induction

In any legal composition each operand remains legal, since no internal vertex of an operand gains any further incidence. At a series cut the shared vertex becomes a pole of each operand and its arm, if any, can be discarded. Conversely, in flattening a series expression into factors one installs the arm at each bivalent join.

The [standalone check](check_sp_armed.py) constructs all 15 indicated words. All are feasible topologically with all slots bare. For every word it tests each new letter \(E,T,X\) appended in series whenever the result is outside the list. All 33 such first departures are impossible. A longer forbidden word would have a forbidden first departure as a prefix, which remains legal if the full network is legal. Every pair of legal words is also tested in parallel, including matching operand types. Of the 120 unordered pairs only \(E+EE=T\) and \(EE+ETE=X\) survive. The parallel join identifies only the corresponding endpoints and rejects duplicate edges. Thus induction on the expression tree proves the classification. The additional bare assertions follow from the active-support enumeration.

Run `python -B check_sp_armed.py` and compare with [the receipt](check_sp_armed.txt). This is a finite graph and arithmetic verification. No statement about arbitrary networks of larger width, larger pole sets or a physically merged apex follows from this check.
