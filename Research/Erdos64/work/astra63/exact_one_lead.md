# Where a one-lead restoration is impossible in an exact passage

30 December 2026 UTC. The mixed case of the common-apex test
has a local restriction at a six-cycle. The proof is independent
of all decorating prices and of the number of possible powers.

## 1. Statement

Use the [exact passage setting](exact_decorations.md#1-result),
with through length t, a common vertex z and a complete restoration
at every internal bivalent of the bare through graph. Use the
following names.

* A direct edge is a unit.
* W is a nonunit arm realizable, after redistribution, with
  **at most one lead** around a pole of minimum degree two
  with all sites other than its two terminals full.
* T is any other nonunit arm. In particular no interval,
  minimum, or maximum is prescribed on a T.

For \(t\ge5\) every internal bare bivalent must have a unit or
a T. Thus **each** nonunit arm has one unit lead at each end
and only unit bridges between successive ordinary blocks.
This assertion concerns all the bivalents in the piece,
including bivalents on alternative through passages.

We use [redistribution](two_lead_spread.md#which-arms-require-the-charge)
in its order-preserving form. A chain of r ordinary blocks
with u unit leads and joins altogether, \(u\le r+1\), can
place \(\min(u,r-1)\) units between blocks, identifying the
other interfaces. The result has \(e=\max(0,u-r+1)\) leads
about one connected pole of order n with two bivalent ends
and all other sites full. When \(e\le1\) put the possible
lead at z, so the bare base has two inward incidences to
the pole. When \(e=2\) place one on each side. These
realizations have identical actual prices and order. Their
internal cycles are old, and every other cycle using such
an arm uses its full price. We may therefore use the
redistributed versions in the comparison. All retained arms
remain private away from their common terminal. For W with
one lead, the base can keep full degree with **just one**
remaining bare neighbor.

## 2. A mandatory station

Take a through piece with two poles in which all internal bare
stars and their decorations are complete. At an internal W
station a that separates the two poles, restrict to the side
from one pole to a. Keep its bare edges, all its interior
restorations and the W arm at a with both incidences at a.
The vertex a is full since there is at least one bare incidence
on that side. If z has three or more incidences the only
deficiency is at the near pole. Pruning it if a leaf leaves
at most one bivalent, contradicting the one-defect comparison.

Hence at most two incidences are supplied to z, at least one
from a itself. There is at most one other bare bivalent internal
to that side. The side cannot have a nonbridge block if all
its through lengths agree modulo \(g>2\), in particular if
exact. Indeed any such block needs at least three bivalents
off its two contacts, by the
[fixed two-spare test](fixed_two_spare_step.md) and substitution.
Those sites would be internal bare bivalents of the side.
Thus the side is a path of at most two edges. This works at
both poles. A mandatory W in a congruent piece forces that
piece to be a path of length at most four.

Now use the [exact decomposition](large_gcd_service.md#through-expansions-and-their-pole-incidences).
There is no rigid occurrence, and every parallel occurrence
has two alternatives, each with one incidence at both poles
and identical through length. If a W is not mandatory in the
full piece, take a deepest parallel occurrence carrying it
strictly inside one alternative. In that alternative the W
is mandatory. Indeed a bypass would lie in a still deeper
parallel occurrence about the site, by the series-parallel
description. Section 2 gives a literal path of length at most
four for the containing alternative. Equality of alternative
lengths excludes length one by simplicity, and two and four
by the resulting square and octagon. Each alternative of
length three is a literal path, since its end edges are
compulsory. This reduces the question to a six-cycle.

## 3. Local restrictions on the six-cycle

Write the six-cycle in order as
\[
                             u,A,B,v,C,D,u .
\]
The two poles are u,v and the four capital letters are restored
bare bivalents. Suppose A has W, using symmetry. We first show
it has exactly one lead and none of B,C,D has W.

Two adjacent W arms are impossible by
[the offset comparison](folded_spacers.md#four-exact-offsets):
their connector total including the bare edge is at most
three, so their poles in a ring with those connectors force
a dyadic on the actual pair. If A has zero leads and B has
two, the same test at total three applies. If B is a unit,
an A with zero leads is impossible by closing its pole with
a fresh two-edge path using one bivalent. Thus A has one
lead and B is either a unit or a T.

If C has W, take the bare path \(A,B,v,C\) and all three of
its arm restorations. Both ends retain two inward incidences
and one bare incidence each. The only bivalent is v, since
z has at least three incidences. This violates the one-defect
comparison. If D has W, do the same on \(A,B,v,C,D\).
Thus B,C,D are each units or T. All small comparisons are
within the available order. For the two-W test with lead
counts \(e_A,e_B\), the six-cycle and z give
\(7-(2-e_A)-(2-e_B)\) sites beyond the sum of their pole
orders, enough even for the longest connector. With a
zero-lead W and T it is at least five, and likewise with
a zero-lead W and a unit.

## 4. The two pairs of parallel branches

Make four centers \(r_0,r_1,s_0,s_1\), with single seams
\(r_0s_0,r_1s_1\). Put two independent branches named A,B
from \(r_0\) to \(r_1\), and two named C,D from \(s_0\)
to \(s_1\).

* Use A's pole with two connector edges, one per end.
* At B or C use its pole with one edge per end, or a
  direct edge if the actual arm is a unit.
* At D use its pole with three connector edges split one
  and two, or a bare path of length two for an actual unit.

The graph is simple even in the last two unit cases, because
a possible C edge parallels a path of length two. Every
center and pole terminal has degree at least three, and just
one new site in D is bivalent. Its order is the sum of all
included pole orders plus five, compared with that sum plus
six in the actual decorated six-cycle with z. Indeed A shares
one pole site with the bare system and each nonunit among B,C,D
has both leads. Thus a dyadic is forced.

The forced cycle cannot lie within a single pole. In the
four-center graph it uses both A,B or both C,D without a
seam, or both seams with exactly one branch in each pair.
In particular there is **no four-branch circuit**. Relative
to the actual full arm prices, the surcharges of the four
branches are \(1,0,0,1\) respectively, whether or not any
unit cases occur. The following table gives the total
surcharge with the seams and its actual bare replacement.

| Pair | Extra price | Bare path |
|---|---:|---|
| AB | 1 | \(A,B\) |
| AC | 3 | \(A,B,v,C\) |
| AD | 4 | \(A,B,v,C,D\) |
| BC | 2 | \(B,v,C\) |
| BD | 3 | \(B,v,C,D\) |
| CD | 1 | \(C,D\) |

Each choice uses the two original arms with just that bare
path, giving a physical simple dyadic. Interior sites of the
bare path may themselves have arms but do not use them.
This contradiction excludes the six-cycle configuration.
Together with §2 it proves the assertion.

More generally, in a through piece congruent modulo any
\(g>2\), an internal W site must be in a bare path of length
at most four whose parent decision is parallel or rigid, unless
the whole piece has that small length. Take the deepest
nonseries decision enclosing the site strictly inside a
selected child and apply §2 to this child. In a parallel
decision the other branch must have **different** length
available, by the same six-cycle exclusion. If \(g>8\) the
short path cannot be a maximum choice in that parallel
decision. In a rigid decision with \(g>8\), it cannot be a
link internal to a band, because \(g\mid2w\) for every such
link of weight w. This last observation does not claim W is
absent from arbitrary seams of a variable piece.

The [four-center checks](check_exact_one_lead.py) with
[receipt](check_exact_one_lead.txt) cover all eight choices
of remaining unit types and the projected simple circuits.
The physical lift and the minimum-order tests above are
written arguments.
