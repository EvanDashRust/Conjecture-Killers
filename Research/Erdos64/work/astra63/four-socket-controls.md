# Four sockets and two-edge savings

Written checks, 2026-12-11. The context is [the single-defect comparison](../shore_push/SingleDefectReroot.md)
at commit becce34c9485c3251fa008afb5a635cc0b16041d. A dyadic is an
integer \(2^k\), \(k\ge2\).

## Exact construction test

Take a finite simple graph \(Q\) with distinct sockets \(a,b,c,d\) of
degree at least two, all other degrees at least three. Add new vertices
\(p,x,q\), the path \(p,x,q\), and links from \(p\) to \(a,b\) and
from \(q\) to \(c,d\). This graph has no simple dyadic cycle exactly
when all the following tests pass.

* \(Q\) has no such cycle.
* Each simple \(ab\) or \(cd\) path misses every length \(D-2\) for
  dyadic \(D\).
* Each simple path across the split \(ab\mid cd\) misses every length
  \(D-4\).
* Each **vertex-disjoint** pair of simple paths across that split with
  distinct ends has total length different from every \(D-4\).

Indeed a cycle using \(x\) needs one cross path. A cycle using one
new vertex needs a same-side path, and one using both \(p,q\) but
avoiding \(x\) needs the disjoint pair. Each construction reverses.
Two disjoint copies of a passing graph joined at their copies of \(x\)
by a bridge would be a full counterexample. This criterion makes no
minimality or cubic assumption.

## All four cross pairs can resist every two-edge saving

Use vertices \(0,\ldots,11\). The left half is the pentagon
\(0,1,4,5,2,0\) with a triangle \(1,3,4,1\). The right half is the
pentagon \(6,8,10,11,9,6\) with a triangle \(10,7,11,10\).
Add edges \(2\!-\!6\) and \(5\!-\!7\). The only degree-two sites are
the sockets \(0,3\mid8,9\), and every other site is cubic.

Both halves have cycle lengths \(3,5,6\). A crossing cycle uses both
joins. The in-half path menus for \(2,5\) and \(6,7\) are respectively
\(\{1,4,5\}\) and \(\{3,4\}\), so its length belongs to
\(\{6,7,9,10,11\}\). Thus \(Q\) is dyadic-free.

For a cross path exactly one join is used. The two in-half routes from
each terminal to the join endpoints have the following length sets,
obtained by following the pentagon in either direction with an optional
triangle detour. For a terminal at the extra triangle tip one first
chooses one of its two incident edges.

| Terminal | To \(2\) or \(6\) on its side | To \(5\) or \(7\) on its side |
|---|---|---|
| \(0\) | \(1,4,5\) | \(2,3,4\) |
| \(3\) | \(3,4\) | \(2,3,4,5\) |
| \(8\) or \(9\) | \(1,4,5\) | \(2,3,4,5\) |

Summing like columns across the split and adding one, every cross pair
has length six available and none has length four. No larger \(D-4\)
is possible on twelve vertices. Disjoint cross paths have total length
at least six and at most ten, so the fourth test passes as well.
In particular all four pairs meet the \(D-2\) matching condition with
the same \(D=8\), yet no single pair admits a shortening by two and no
two length-six paths are disjoint.

The second test fails on both sides, already via \(0,1,3\) and
\(8,6,9\). This example rules out a shortcut deduction using only the
three passing tests, the degrees and the synchronized matching. Any
such deduction for a genuine one-defect core must use more information.

## Compatible unit savings do not detect every available shortening

On the path \(1,3,6,7,5,2,4\) add chords \(3\!-\!7,6\!-\!4\) and
the path \(1,0,2\). The four sockets \(0,1,4,5\) have degree two,
all other degrees are three. The graph is a subdivision of the complete
graph on \(2,3,6,7\) with lengths \(3,2,2,1,1,1\) on edges
\(23,26,27,36,37,67\) respectively. Its four triangles and three
quadrilaterals lift to lengths \(3,5,6,6,6,7,7\), ruling out dyadics.
The three listed additions are all ears with interiors off the path.
Their individual savings are \(1,3,3\). No ear saves two and no two
compatible ears each save one. Yet \(1,3,7,6,4\) saves two by using the
two crossing chords and traversing the middle edge backwards.
