# Even polygon factors via two classes of blocked exits

30 December 2026 UTC. Finite argument with a checkable distance table. This is a companion to the [odd-factor argument](uniform_odd_factors.md). It uses no order-minimum comparison.

## Statement

Take disjoint physical k-cycles, called polygons, together with a matching of their vertices between different polygons. Assume every vertex is matched, at most one such edge goes between any given pair of polygons, and the collection is finite and nonempty. Then there is a simple dyadic physical cycle for each of the following even k.

* Every power of two of size at least four.
* Every k in the [distance table](even_center_distances.txt).

The first case is immediate. In particular the table proves the result at 42, 44, 46, 48, 56, 58 and throughout the even lengths from 60 through 468, with the powers taken separately. [Long even polygons](long_even_factors.md) handles every even k starting at 470. The graph itself need not be cubic, since unused edges can be ignored. A given factor with repeated partners or varying lengths would require additional work.

## 1. Prices and paths

Put \(k=2m\), \(a=m+1\). A passage through a polygon at shorter circular distance d between the incident matching edges, including one outgoing edge, has prices
\[
                   d+1,\quad k-d+1,\qquad
                   \text{equivalently}\quad a\pm g,\quad g=m-d .
\]
The two choices coincide at antipodal contacts. In a simple circuit of the quotient on polygons all choices are simultaneously realizable, since different turns are in disjoint polygons. Their total parity is fixed.

Choose an alphabet D of b distinct allowed distances in \([1,m-1]\) and \(2\le r\le b\). Grow a simple path in the quotient, starting with an arbitrary edge. Impose the following conditions on the internal turns.

1. Every at most r consecutive distances are distinct elements of D.
2. In any r consecutive turns at least one g is odd.

At the path terminal all d missing from the last \(r-1\) distances are permitted unless the new r-tuple would have all even gains. If this exception applies then every d with odd gain is available. Thus there are at least
\[
       2t,\qquad t=\min\big(b-r+1,\ |\{d\in D:m-d\text{ odd}\}|\big)
\]
candidate exits. Each d provides two sockets and all lead to different neighbors other than the predecessor by simplicity of the quotient.

## 2. A symmetric interval

A list of gains totaling w gives all prices
\[
                      qa-w+2S
\]
for q turns, where S denotes the subset sums of the gains. If S contains every integer of \([A,w-A]\), the actual lengths therefore contain all integers of the fixed parity in the symmetric interval of **radius** \(w-2A\) around \(qa\). Calling this number a width in subset-sum units gives the same value. Once the radius is at least \(m-2\), appending any single turn, including one outside D, increases the guaranteed radius by its g. Indeed the two copies of the interval shifted by opposite g touch or overlap on their parity lattice since \(g\le m-1\).

Require the following finite hypothesis on \(D,r,U\) with \(U\ge m-2\).

* For each r-subset of allowed gains with at least one odd member, its subset sums contain such an interval with \(w-2A\ge U\).

Write \(v_1<\cdots<v_r\) for the r smallest allowed gains and put
\[
       V=\sum_{i=1}^r v_i,\qquad
       b_0=\sum_{i=1}^r\max(0,a-3v_i),\qquad 3V>ra .
\]
Consider q consecutive assigned turns plus c arbitrary corner turns. One may choose a block of r at an end of the assigned run. For \(q=r+hr+s,\ 0\le s<r\), the radius of the total price interval about \((q+c)a\) is at least
\[
                              U_q=U+hV+\sum_{i=1}^s v_i .          \tag{1}
\]
This uses only the assigned turns. The c further gains cannot spoil the interval.

Call q a possible exception for c corners if \(q<r\) or the distance of \((q+c)a\) from the nearest dyadic exceeds \(U_q\). This is only needed for \(c=1,q\ge2\) and \(c=3,q\ge0\). Every **even** circuit of this form with no dyadic realization must have an exceptional q, since an even dyadic in the guaranteed interval belongs to the fixed parity lattice. Stop the exception test once
\[
                              3U_q\ge (q+c)a+b_0 .                 \tag{2}
\]
Indeed any larger assigned run has a suffix of q turns. On the remaining run the total of \(3g-a\) is at least \(-b_0\) by splitting it into disjoint r-tuples and one possible shorter part. Thus three times the attainable radius remains at least the center. The upper endpoint is at least twice the lower, with the lower positive, so an even circuit must realize a power. This also applies at the stopping value itself. The stop exists by \(3V>ra\).

## 3. Two classes at a blocked terminal

Suppose all the candidate exits are blocked by earlier polygons on the path. Index a blocker by the number H of old path vertices strictly between its earlier endpoint and the terminal. Thus \(H\ge1\), and all indices are different. Each closing edge gives a suffix circuit. There are \(H+1\) assigned turns on it including the prescribed terminal exit, and one arbitrary pivot turn at the earlier site. Assign the blocker the parity of that entire physical circuit.

For two blockers of the same parity, the middle circuit between their pivots, closed by the two edges through the terminal, is even. To see this, label the contacts on each even polygon alternately by zero and one. Give each quotient edge the parity one plus both its contact bits. The sum on every circuit equals the physical length parity because either arc through a polygon has the sum of its endpoint bits as parity. The two suffix circuits have symmetric difference the middle circuit. If the two indices differ by d, this circuit has \(d-1\) consecutive assigned turns and three arbitrary corners, the pivots and the terminal. Each circuit is tested separately. No two overlapping choices are required together.

Use the following finite sets from §2.
\[
  E=\{q-1:q\ge2\text{ exceptional for one corner}\},\qquad
  \Delta=\{q+1:q\ge0\text{ exceptional for three corners}\}.
\]
Every even blocker index belongs to E. Within either parity class all positive differences belong to \(\Delta\). Thus the odd indices, after translating their minimum to zero when nonempty, belong to \(\{0\}\cup\Delta\).

For any finite integer set J write \(\alpha(J)\) for the largest cardinality of a subset with all positive differences in \(\Delta\). We require
\[
                          \alpha(E)+\alpha(\{0\}\cup\Delta)<2t .    \tag{3}
\]
This contradicts the number of candidate exits. The path could therefore always be extended in a finite graph, proving the desired conclusion.

## 4. Reproduction

Each input row has k, r, b, U and then the b integers in D. The [C checker](even_center.c) certifies the interval hypothesis by enumerating r-subsets. A partial set with known radius at least \(m-2\) suffices for all completions as soon as this radius plus the least total gain of the remaining choices reaches U. Compute that least possible sum by including or omitting each letter in the given table order. For a subset-sum mask, by symmetry A is zero or one past the highest missing bit through \(\lfloor w/2\rfloor\). This is a positive test on all admissible completions, with no random selection in verification.

The [integer checker](check_even_center.py) verifies the input restrictions, computes the sets through (2), and checks (3). To compute \(\alpha(J)\) either omit the least element or count it and keep only the subsequent elements whose difference from it belongs to \(\Delta\). These two branches exhaust the options. The [receipt](check_even_center.txt) includes the subset recursion count from the C executable. Run with assertions enabled.

~~~sh
cc -std=c11 -O3 -UNDEBUG even_center.c -o even_center
python -B check_even_center.py --exe ./even_center
~~~

The proofs of the path argument, parity and physical realization are written. The finite checks concern arithmetic and subsets, without a graph enumeration or proof-assistant replay.
