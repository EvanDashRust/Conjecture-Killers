# Suspended notes on exact matchings

Work stopped at the user's request. The completed preceding notes are
in normal_trees.md. Its varying matching obstruction still leaves
exact slots and, for varying one-flag slots, concentrated pole fans.

The unfinished argument below concerns only a stationary system
of lines with a perfect matching of a common exact slot length l,
under the additional assumption that the quotient on the lines
is a forest. Gap lengths on the lines are positive integers with
finite mean. The cubic tree with these weighted edges has
interjoint length gcd g, dividing l.

The proposed mixing argument takes the stationary nonbacktracking
walk after unit subdivision, with directed unit edge law obtained
by summing the three outward chains at the unimodular root and
normalizing by mean total length. For the Markov operator P, any
weak subsequential limit of P^(n+s) f, simultaneously over fixed
integer s, is deterministic across possible transitions. The
squared norm loss is the conditional variance and tends to zero.
Hence all outgoing values H_s(x) agree at each cubic joint, and
H_(s+a)(x) = H_s(y) across an edge of length a. Reversing gives
period 2g by propagation. On multiples of 2g the candidate weak
limit is projection onto Fix(P^(2g)), positive wherever the
nonnegative input is positive, up to null sets.

Use arm lengths C(x) offered by the incident exact slot from
pole x avoiding its opposite pole. For an arm a at x send the
walk out along a line. For arm b at y require its next step to
enter its matching slot, forcing arrival along a line. An
overlap at time D-a-b for arbitrarily large powers D is forbidden.
The candidate projection limit would therefore imply that
a+b+d(x,y) modulo 2g cannot contain arbitrarily large powers.
Equivalently A formed from d(o,x)+a modulo 2g has A+A avoiding
these powers. Each internal power arm c at position i from a
reference pole gives c+i and c-i in A, using the two poles.
Thus c <= Q/4 for Q the two-part of 2g. Matched path counting
as in normal_trees.md suggests l < 2Q-3, hence l is Q/2, Q or
3Q/2. For 2g=Q one has |A| <= Q/2-1, suggesting exclusion of
l=Q and 3Q/2 by counting the two separate sign images in integer
intervals of size l+Q/4-2. For 2g=3Q one has l=3Q/2 and the
candidate bound |A| <= 3Q/2 from opposite fibers modulo Q.
The two sign ranges overlap modulo 2l in at most 2(Q/4-2)
positions, again suggesting exclusion.

The outstanding case is l=g=Q/2 with a possible alternating
orientation of arm menus modulo 2l. The period argument gives
2g, not g. No general contradiction is claimed, no proof
of the quotient forest assumption for exact slots was obtained,
and these unfinished notes have not been audited.
