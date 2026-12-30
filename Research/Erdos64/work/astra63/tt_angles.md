# Adjacent triangles together with X, R4, R5 and R6

30 December 2026 UTC. This extends [the triangle and R6 comparison](triangle_r6.md)
by X, using a different treatment of doubles. There is no restriction on
triangle adjacency, on where triangle sockets land, or on the connectivity
of the quotient. The cost argument combines compatible simultaneous
passages with a separate physical cycle test for the sparse exceptions.

## Statement

Use a nonempty assembly of the following vertex-disjoint pieces, in
the numbering of [Vivian 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ea25a71/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md).
Join ports of different pieces by unit seams, at most one per port.
Ignore all other edges. Let \(b\le2\) be the number of unused ports.

| Piece | Edges | Ports |
|---|---|---|
| T | 01 12 20 | 012 |
| X | 01 12 23 34 40 25 56 60 | 13456 |
| R4 | 01 12 20 13 34 45 50 46 63 | 256 |
| R5 | 01 12 20 13 34 45 50 26 64 | 356 |
| R6 | 01 12 20 13 34 45 50 56 67 73 | 2467 |

**Theorem.** If the assembly is simple and dyadic-free, there is a
strictly smaller nonempty simple dyadic-free graph of minimum degree
at least two with at most b bivalents. For zero holes this is minimum
degree at least three. Thus the assembly is excluded at the respective
minimum orders for zero, one and two holes, as in [six types](six_types.md).
The argument permits degree four in the smaller graph. It leaves out
the P and R2 pieces.

## 1. Doubles and replacements

An augmented price counts the internal path plus one outgoing seam.
Call a turn A if it is X 34 or 56, or R6 67. Each A offers \(2,5,6\)
and R6 67 also offers seven. Call D the pairs X 36 or 45, or R6 24.

Two parallel seams require A on one side and D on the other, since
every other pair of menus sums to a set containing four, eight or
sixteen. No three seams can be parallel since there is no triangle
of eligible port pairs in any piece. No piece is in two doubles.
Indeed in a central X the two pairs would both be A or both D.
For two A pairs use disjoint paths \(3,2,5\) and \(4,0,6\), total
four. Each D partner offers augmented five, hence internal four.
These choices yield \(4+4+4+4=16\), including four seams. For two D
pairs use the edges 34 and 56 and internal length five at each A
partner, giving \(2+5+5+4=16\). For a central R6 use the disjoint
paths \(2,0,5,6\) and \(4,3,7\), total five, with internal four and
three at the A and D partners respectively. The two partners are
distinct, and the two central paths each link one double to the
other. Thus the selected edges make one cycle.

Build a smaller graph J. T becomes a singleton. R4 and R5 become
triangles with one port at each vertex. The usual X and R6
replacements are triangles with the following corner groups:
\[
                      X:\quad 1\mid34\mid56,\qquad
                  R6:\quad 2\mid4\mid67 .
\]
All original single seams are retained, with ends at their specified
groups. Make the following modifications for each double.

* With D at X keep just one of the two seams, arbitrarily. Both
  ends of the omitted seam are in groups of two. No other double
  touches these pieces, so this does not create any additional
  deficit beyond the original holes.
* With D at R6 call this piece U and its A partner V. Replace U
  by a triangle with **separate** corners 6 and 7 for the remaining
  ports. Its third corner is joined to the A corner of V by one
  new edge, called the link. This replaces both seams of the double.
  The A corner of V now has one external incidence. This applies
  both to an X partner and to another R6.

J is simple, with neither loops nor parallel edges. Between any
two distinct original pieces at most one connection remains.
At full occupancy every corner has degree at least three, as
does every T singleton. The total deficit below three is at most b.

## 2. Turn options including simultaneous visits

Consider a simple dyadic cycle of J. It uses an interpiece connection,
since the only internal cycles are triangles. Count augmented
logical prices q and physical prices p. When a piece is visited twice
we count both passages together and retain **the same pairing** of
the four used seams. When the new link occurs we count the whole
U,V pair together. The deviation is \(p-2q\).

For a single ordinary passage at two different triangle corners
the logical price is two or three. At coincident corners it is
one. The following table gives the complete physical menus for
one visit when no new link is used.

| Pair | Augmented physical prices |
|---|---|
| T | 2,3 |
| X 34,56 | 2,5,6 |
| X 13,14,15,16 | 3,4,6,7 |
| X 35,46 | 3,5,6 |
| X 36,45 | 4,5,7 |
| R4 25,56 | 3 through 7 |
| R4 26 | 4 through 7 |
| R5 all | 3 through 7 |
| R6 24 | 4,5,7,8 |
| R6 26,27 | 4 through 8 |
| R6 46,47 | 3,4,6,7,8 |
| R6 67, including U | 2,5,6,7 |

Use four categories.

* **Rigid.** Any single A of logical price one gives deviation
  zero. We need no other choice at this stage.
* **Ordinary.** A menu containing zero and at least one of
  \(-1,1\).
* **Exceptional.** X 35 or 46 at \(q=2\), or any D at \(q=3\).
  These contain \(-1,1\) and at least one of \(-2,2\).
* **Special.** U using 67 with \(q=2\) offers \(-2,1,2,3\).
  At \(q=3\) this turn is ordinary.

All remaining single visits are ordinary by the table. If the
new link is unused, the two original pieces on that link can be
used independently as usual.

Here are all multiple visits away from a link traversal. On
removing the seams from a simple cycle, a triangle used twice
requires a trivial visit at a paired corner. In X two trivial
visits 34 and 56 can use the two separate physical edges, giving
zero total deviation. Count this combination as rigid. Otherwise
one trivial visit leaves one edge between the other two logical
corners. In X the remaining turn is between port 1 and one of
the opposite pair. Together with the trivial visit at the other
pair the two prices permit deviations \(-1,0\) by disjoint
physical paths. In R6 the two visits must be 67 and 24 and allow
deviations \(0,1\). These combinations are ordinary. There are
at most two visits since there are at most five external seams.

**A used link.** The U passage uses one of 6,7 and the link.
The V passage continues from the link to any unused exterior
port of V. Their combined q is four, five or six. One can
replace these passages together using the original double
support, achieving deviations \(-1,0,1\). There can also be
a second V visit when V is X. Name the double sockets 34 there
by reflection. The second visit uses 56 on the same corner, so
the first use connects the link to 1 by a single logical edge.
The combined q including this further trivial visit is five
or six. The same three deviations are available with the two
physical passages vertex-disjoint. Count the whole combination
as a single ordinary entry with both signs.

For detail, [the local checker](check_tt_angles.py) enumerates
simple paths in the union of U with V by adding the two actual
seams in both orders. The new link has no independent physical
price. Its cost in the logical sum is included once among the
outgoing connections. In the physical sum a path across the
union counts all actual internal edges including the used seam
of the double, plus one outgoing seam. The second path when
needed contributes its own outgoing seam. All 60 single and
eight repeated crossing tests have all three deviations. These
finite tests and the table above only use the displayed edges.

## 3. Cancellation and the remaining circuit

Every exception or special entry together will be called a miss.
Two misses cancel: two special entries take opposite twos, and
any other pair can take opposite ones. Three misses cancel as
well. If one is special take minus two there and one at each
other. With three exceptional entries take either available
signed two at one and opposite ones at the other two. Every
number at least two is a sum of twos and threes. All other
entries can take zero. These choices preserve a single lifted
cycle because both passages at any repeated piece were priced
together, with the same pairing.

A single exceptional entry cancels against any ordinary entry.
A single special entry cancels against an ordinary entry offering
minus one, or against two ordinary entries offering one. In
particular a traversal of a new link always suffices for a lone
miss. Thus in the remaining cases the cycle uses **no new link**.
It has either one exceptional entry and otherwise rigid entries,
or one special entry and at most one ordinary entry, with all
others rigid.

Trace the resulting circular list of original visits using
the retained physical seams. The original pieces might repeat,
but the list is a closed trail on a simple graph since no new
link is used and each double left at most one actual seam.
Every visit is A with at most one exception. Indeed the special
visit itself is 67, and any ordinary double visit has one A.
If the exceptional visit in this description is T, the list
also contains a 67 on U.

If the list has repetitions, choose a shortest nonempty closed
segment with a single original piece as both ends, avoiding the
possible non-A visit in its interior. To see existence, cut the
circular list at that visit, or anywhere when there is none.
Choose a repeated pair at minimum positive separation in this
linear list. It yields a simple circuit of length at least three.
With any proper repetition this can be done at a repeating
piece, necessarily not T since a T singleton cannot repeat.
The turn at that pivot may have changed. If there are no
repetitions, use the list itself, with the possible non-A as
pivot. We now have a simple **physical-piece** circuit with
\(r\ge2\) A turns and one arbitrary pivot. A T pivot is possible
only on the original unrepeated list with a U turn among the A's.

These circuits all force a power. Using only \(2,5,6\) per A,
the r-fold sum contains \([2r+6,6r]\), since the extra cost
from i nonminimal choices fills \([3i,4i]\) and these intervals
join for \(2\le i\le r\). For \(r\ge6\) adding the pivot with
minimum l and maximum h fills \([2r+6+l,6r+h]\) by the gap bound
three. Its upper end is at least twice the lower minus two by
the displayed pivot table. Hence it contains a dyadic. For
\(2\le r\le5\) direct addition gives a power except at T with
two ordinary A's. In that last case take \(3+6+7=16\) using
the indicated U. Every turn on this short circuit is chosen
independently in a different original piece. This final step
does not require the total to equal twice the original logical
dyadic.

Thus J is dyadic-free and strictly smaller. With at most two
units of deficit it has no isolate. If it has a leaf, removing
that leaf leaves a nonempty graph of minimum degree at least two
with at most one bivalent. This proves the theorem in all three
comparison classes.

[Finite receipt](check_tt_angles.txt). The computations check
local menus, disjoint path pairs, doubles, the deviation packets
and the short pivot arithmetic. They are separate from the
order comparison and are not a formal verification.
