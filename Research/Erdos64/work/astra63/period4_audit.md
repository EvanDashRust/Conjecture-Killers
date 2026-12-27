# Independent review of the four-phase overlap proof

**Verdict.** The revised periodic_overlap.md with conclusion
\(|V(F)|\le 40B\) passes the review for finite simple triangle-free
subcubic graphs covered by pentagons and avoiding dyadic cycles. The
initial T-square wording is corrected in the reviewed version. The bound
also yields \(n\le40B+121z\) with \(z\) uncovered vertices. The positive
fraction statement about qualifying cores must retain dyadic avoidance.

The revised draft was checked at SHA-256
~~~text
45a19927cc44d0bb3170e8a6170d2a382bb643cc8fd6dc3398b1a1c6f5f36656
~~~
The [published note](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ae5e9255dde510128f5c8c0ee7d71638e019e51/Research/Erdos64/work/astra63/periodic_overlap.md) adds the Lean verification paragraph and command at the end. Its SHA-256 is 45a19927cc44d0bb3170e8a6170d2a382bb643cc8fd6dc3398b1a1c6f5f36656. Removing those two additions reproduces the draft digest above.

The standalone controls in check_period4_audit.py use the same physical
numbering but a different arithmetic reduction.

## Geometric exceptions at X

After the specified fusions the quotient is simple. Every b uses socket 1.
In particular T and F circuits at X share the particular seam \(XA\)
using 1.

* Two different T circuits \(X,A,B,X\) and \(X,A,D,X\) leave the
  square \(X,B,A,D,X\). It still contains X, and both B and D retain
  diagonal turns. The one-X, three-P price test excludes the square.
* An S circuit uses one of two c pairs. For a fixed pair, the two
  neighbors of X are fixed. Two different intermediate P sites would
  make a pure P square.
* Each F circuit \(X,A,B,C,D,X\) is induced. A chord \(AD\) makes a
  pure P square. The chords \(AC,BD,XC\) each make a square through X
  turning b, and no such square misses. The chord \(XB\) gives a
  triangle with the consecutive turn at A, impossible.
* Therefore two distinct F circuits based at the same X have the form
  \(X,A,B,C,D,X\) and \(X,A,B',C',D',X\), with common P vertices
  only in equal positions. For example \(B=C'\) would add the chord
  \(AC'\), while an equality between the terminal D and an earlier
  position on the other path would be a chord from X there. Common
  C and distinct B sites force a pure square. A common D and one
  other difference also give a square. If D is common with both B
  and C different, the resulting pure six-cycle has two bad turns
  because the two original turns at each end were good relative to
  the same socket. It hits 16. If D differs, close the two divergent
  tails through X. The initial divergence gives a diagonal, all
  other P turns are consecutive, and there are 3, 5 or 7 P turns.
  Every X menu works in these three cases.
* T and F cannot coexist at X. If the third vertex of T belonged
  to F it would give a chord of F or conflicting prescribed turns.
  Otherwise the two remaining paths between A and X form a cycle
  with five P turns. The P turn from T is diagonal and only A can
  add another diagonal. Both one and two diagonals work for every
  possible X turn.

Thus at most one b pair at each X needs removal in all phases. If
X is instead the arbitrary pivot, T would need two successive prescribed
diagonal P turns and F would need four successive prescribed consecutive
P turns, both impossible. In S the c turn forces X to be the pivot.
The three other turns run through phases 0,1,2. The first and last
depend on two independent signs. The reverse traversal gives the
same two requirements. The charge at its middle phase-1 turn therefore
costs \(1/4\) in expectation, hence at most \(X_0/2\) for all S.

## Projected P fives and Y

Retain the original P pentagon inside each Y and the ordinary P sites.
All charged fives project injectively to genuine five-cycles in this
pentagon graph. The exceptional Y menu uses two consecutive sockets
of that constituent. The graph of the projected pentagons remains
simple, with no squares or eight-cycles. A pair of five-cycles good
at one common site must use the same socket pair there. Indeed a
meeting at just that good site gives 32 by the two disjoint crossing
arcs. Two or more common sites force a common two-edge path by square
and eight-cycle exclusion. The outer six-cycle has at most four bad
turns, hence all good, so the two fives spend their bad turns at
opposite ends. The only common good site is the middle of the path.
This shows at most one of the two Y pairs can require deletion.
The spare neighbor of socket 13 can swap with it in the permutation
test, and the remaining four vertices form a clique.

An all-good P triangle and a projected five cannot share an edge. Their
outer six would have one through three bad turns. At a shared endpoint
good in both, the two other seams are diagonal to one another. A meeting
at the unique bad vertex of a five already gives 16 with two crossing
unit arcs. If two distinct all-good triangles meet the same five, each
meets it at a single good vertex. The triangles are disjoint. Splicing
both to the five gives one simple physical cycle. The 11 seams, two
crossing costs of three each, a diagonal path of length three and six
other good turns of total length 12 give 32.

The good sites occupied by the \(v\) projected fives therefore number
at least \(3v\), of which at most \(v\) lie on the designated all-good
triangles. Thus \(2v+3u\le P_0+Y_0\). Each triangle vertex needs its
phase-1 turn removed with probability \(3/4\), the union of two
independent possible predecessor-sign requirements. The expected P
cost from triangles and fives is at most
\(9u/4+v\le3(P_0+Y_0)/4\). Both kinds of suppression matter on a Y
five. Blocking its Y pair handles a prescribed Y turn, while the
phase-3 diagonal ban at P handles a Y pivot.

## Independent arithmetic and count

Let \(r,j,k,e\) be the four counters of the main proof. Instead of
computing the phase recurrence, the independent checker uses the
following necessary inequalities.
\[
 r+e-k-4\le4j\le r+k+6-3e,\qquad 3j\le r+4-2e.
\]
The first bounds follow by summing the phase changes on \(r-1+e\)
prescribed P turns and \(k\) prescribed non-P turns. The final and
initial phases differ by at most three. For the last bound there must
be at least two prescribed P turns, at phases 0 and 2, strictly between
successive prescribed diagonals. Non-P switches can never perform
those two changes. Thus \(r-1+e\ge3(j-1+e)-2\), giving the claim.

For \(j\ge5\) the unit increments fill and the main slack bound works.
For \(j\le4,\ k\ge10\) the independent sumset check reproduces the
41 minimal ten-term sets. Each contains an interval of width at least
five and slack at least eight. The remaining P and pivot turns cost
at most nine units of slack. In the finite remainder
\(k\le9,\ r\le29,\ j\le4\), the independent inequalities above yield
462498 retained price tests and exactly the same six exceptional
profiles. This calculation is on turn menus, with no graph-order cutoff.

The transition reversal sends phase \(i\) to \(3-i\). At P it exchanges
the directed successor and predecessor rules while preserving the other
two classes. At all other sites the permitted swaps are symmetric.
Therefore the later of each state and its reverse in a topological
ordering gives independent sets in the local conflict graphs. Missing
sockets induce subgraphs and do not invalidate the full-socket bounds.
The checker verifies the permutations and independence numbers after
each possible single X and Y deletion. The five upper costs before P
charges are \(9,9,10,10,13\). Subtracting the expected P charges gives
\[
 2B\ge P_0/4+X_0/2+5Y_0/4+2Z_0+W_0 .
\]
Multiplication by 20 dominates all five physical orders and gives
the claimed 40. No unresolved local exception was found.

Run the controls with assertions enabled.
~~~text
python -B check_period4_audit.py
~~~
The expected transcript is check_period4_audit.txt.
