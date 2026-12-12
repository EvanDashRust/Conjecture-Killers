# Lifting long cycles through actual two-terminal length sets

Let a finite simple graph be partitioned into connected parts,
called sites. There is at most one edge between two different
sites. Its physical endpoints are called sockets. Several
incidences can have the same socket. Let \(W\ge1\) be an integer.

For **every** distinct pair of sockets at one site, suppose
the internal simple path lengths include a set \(L\) with
\[
   1\le a=\min L\le W,\quad 2a\le\max L\le 2W,\quad
                  \gcd\{\ell-a:\ell\in L\}=1 .            \tag{1}
\]
We need no condition on unused lengths. When the sockets
coincide use just the trivial path, setting \(a=0\).
The choices for **one** turn at each visited site concatenate
independently on a simple quotient cycle.

**Theorem.** Let the simple quotient have girth at least the
integer \(t\ge2^{60} W^3\). Use a nonempty family of disjoint
quotient cycles of lengths \(h\in[t,2t)\). Put \(s=\sum a\)
on the cyclic turns of each such block. Require the family to
have a single type among the following three.

* \(s>0\).
* \(s=0\) and \(h\) odd.
* \(s=0\) and \(h\) even.

Let \(1\le R\le t/(128W)\). If every block has at least
\(0.46h\) sites starting a simple quotient path of length
one through \(2R\) to the family, leaving the block by a
nonblock edge and with interior outside the family, then
the physical graph has a simple cycle of length a power
of two at least four.

For instance a windmill of triangles with a common vertex
and otherwise disjoint has \(W=2\). Distinct corners in
one triangle give lengths one and two. Corners off the
center in different triangles give two, three and four.
More generally in a connected graph made of triangle
blocks the transit along the block tree through \(a\)
triangles supplies every length from \(a\) to \(2a\).

## An interval from independently varied turns

Suppose \(A_1,\ldots,A_k\subseteq[0,B]\cap\mathbb Z\)
each contain zero and have gcd one, and \(k\ge2B^2\).
Their sum contains an integer interval of width at least
\(\sum_i\max A_i-2B^3\).

Indeed some positive value \(p\) appears in \(B\) of
the first \(B^2\) sets. Reserve these sets and choose \(p-1\)
other ones. The latter realize every residue modulo \(p\).
At each addition a nonempty proper set of residues must
grow, since otherwise it is invariant under generators
of the whole cyclic group. The representative sums are
between zero and \((p-1)B\). Using the reserved copies of
\(p\) therefore fills \([(p-1)B,pB]\). This includes
\(p=1\). Each further set extends the interval by its
maximum since the width is at least \(B\). The reserved
and residue sets together cost at most \(2B^2\) in
possible width, sufficient also for the stated weaker bound.

## Choosing exits

Use the [quotient routing argument](large_switches.md#routing-and-returns)
with
\[
 n=\lceil\log_2t\rceil,\quad m_0=2^{19}(n+2),\quad m=2m_0,
 \quad P=256Wm,\quad D_0=13((5W+1)P+1).
\]
Grow the same chain while \(0.45h\) exits are usable.
At a stop one sector of the last block has disjoint returns
to \(D_0\) different earlier buckets. In fact
\(D_0<2^{35} W^2(n+2)\) and \(42D_0<0.01t\), using
that \(t/(\log_2 t+3)\) increases and
\(63+3\log_2 W\le 63 W\). Retain thirteen with indices
spaced at least \((5W+1)P+1\) apart.

As in [triangle switching](triangle_switches.md), count
turns at both endpoints in a full block traversal, at
cost less than \(6Wt\) including its edges. A connector
or return uses the selected minimum at its internal turns,
so costs at most \(2R(1+W)\), excluding endpoint turns.

The first \(m\) blocks per period \(P\) form a seed.
For each other block consider the first usable exit in
each direction. For each corresponding arc let \(l\)
be its quotient edge count, \(p\) its summed internal
turn minima. The two values of \(l\) sum to at most
\(0.55h+1\), and the two \(p\)'s sum to at most \(s\).
Use the exit minimizing \(3l+4p\) among these two
possibilities. Then \(3l+4p\le0.825h+1.5+2s\).
With its connector fixed, the reference physical cost
\(a'\) using this arc and minimum turns is at most
\(l+p+2W\). The complementary arc with long internal
turns costs \(b'\ge h-l+2(s-p-2W)\) by (1). Hence
\[
                   b'-2a'\ge0.175h-1.5-8W\ge0.17t .
\]
These estimates do not require a prescribed division of
the total cost between the two directions.

## Seeds

Within a seed use separate procedures on the traversals
with \(s\ge h/8192\) and on all others. On a traversal
of the former kind choose any usable exit and take the
arc with larger summed internal turn minima. The sum is
at least \((s-2W)/2>t/20000\), so there are at least
\(t/(20000W)>8W^2\) nontrivial internal turns. Use the
interval argument above on their increments relative to
the minima, with \(B=2W\). Their maxima sum to at least
the sum of the minima. Thus an interval of width at least
\(t/20000-16W^3>t/30000\) occurs.

For \(s<h/8192\), fix a physical cycle in the block with
the chosen minimum turns. Its length \(H=h+s\) is as
in the [sparse case](triangle_switches.md#seeds-with-minimum-physical-turns).
For the entry and each usable exit choose a path in the
site from its connector socket to a cyclic socket of length
at most \(W\) (trivial if appropriate). Truncate at the
first vertex of the physical cycle. This gives a pivot
with an approach usable with either cyclic arc. The
approaches are disjoint, and pivots at distinct sites
are distinct. The possible positive differences therefore
have the same parity, at most \(H/2\) choices and at
least \(0.225h-1\) choices. Both realizations cost less
than \(6Wt\), since their lengths are at most \(H+2W\).
The signed-shift proof in the cited sparse case applies
unchanged. It uses these bounds and \(H<4t\) in an
offset window of length \(8t\).

At least one procedure has \(m_0\) turns in every complete
seed. The first supplies more than \(8t\) consecutive
increments, the second a progression of step four and
width \(8t-4\). In either case retain the latter amount
with a fixed least realization serving as the reference,
and fix all other turns of the seed. The choices use
only one path per site in each realization.

## Residues and closure

Use the [return construction](triangle_switches.md) with
the following details. For \(s>0\) reserve three interior
nonseed traversals on the chain between any two chosen
landings. On each, a site with positive cyclic turn can
be on the interior of one arc, or is the entry or exit.
In the latter case at least one of its two cyclic sockets
differs from the connector socket. Choose the corresponding
arc. In either case (1) supplies an odd difference at
that site. For \(s=0\) and odd \(h\) the two arc
alternatives have an odd difference. Three odd differences
allow any adjustment modulo four by subset sums.

For \(s=0\) and even \(h\), use the same two parity colors
and, if necessary, the two disjoint segments and four returns
as there. At each departure in the common sector the two
cyclic edges have the same socket. Include the turn to the
return socket, at cost at most \(W\), in \(r_i\). The other
property to recheck is parity at a landing.
With old turn sockets \(a,b\) and return socket \(c\), the
sum of separately used turns \(a,c\) and \(c,b\) can match
the parity of the old turn. If \(a=b\) choose equal lengths.
If \(a\ne b\) and \(c\) is one of them, use the original
length on the nontrivial turn. If all three differ then
each nontrivial turn admits both parities by (1). These two
turns at the landing are for the two orientations separately,
only one being used in any assembled cycle. All changes
of cyclic arcs to put the landing on the traversal preserve
parity since \(s=0\) and \(h\) is even. Thus the reference
closure can indeed be made divisible by four.

Let \(d=1,2\) be the number of chain segments used, \(q\)
their total number of full interior traversals, and \(c\)
the number of interior seed turns. Then
\[
 q\ge(5W+1)Pd,\qquad c\le m(q/P+d)\le q/(200W).
\]
There are at least \(5W\) complete seeds, giving every
multiple-of-four increment from zero through
\(5W(8t-4)\). Group the other unreserved nonseed gains
in zero-sum groups modulo four of at most four terms,
leaving at most three unused, by the partial-sum argument
of [long-cycle switching](large_switches.md#reaching-a-power-of-two).
Each group has sum below \(24Wt\), so adds to this
progression without a gap. In particular all multiples of
four between the reference \(A\) and some \(B\) occur.

Each grouped turn earns at least \(0.17t\) in \(B-2A\).
The \(c\) seed turns, at most six reserved or unused
turns and \(2d\) endpoint blocks cost at most \(6Wt\)
each. Give each of at most \(q+2d\) connectors and
\(2d\) returns \(t/24\), enough even for partial
connectors and additional landing or departure turns,
since \(2R(1+W)+4W\le t/24\). Allow \(12Wt\)
for the terminal arcs. Consequently
\[
 (B-2A)/t
 \ge0.17(q-c-6)-6W(c+6+2d)-(q+4d)/24-12W
 \ge0.09q-75W>0 .
\]
As \(A\ge t\), the first dyadic at least \(A\) is in
the progression. The constructed cycles are simple in
the quotient and every turn chosen above is a physical
simple path inside its one site. This proves the theorem.

## A sufficient degree condition

In particular take any nonempty quotient as above with girth
at least an integer \(T\ge2^{60}W^3\), order \(u\), maximum
degree \(D\le2^{T/(1024W)}\) and
\[
               \sum_v (3-\deg(v))_+\le0.054u .
\]
Then the physical graph contains a dyadic cycle. This statement
has no order restriction. Each of at most \(0.027u\) link
deletions from an initial minimum degree of three can be
absorbed in the deficit.

Indeed repeat [quotient cycle deletion](triangle_girth.md#deleting-the-quotient-cycles)
on the same three types, defined here by \(s\) and parity.
For each band starting at \(t=T,2T,\ldots\), put
\(R=\lfloor t/(128W)\rfloor\ge t/(256W)\).
These are quotient operations. The turns available on a
surviving cycle stay unchanged. Under dyadic exclusion the
theorem supplies a cycle with bad fraction above \(0.54\)
in every nonempty active family. The identical tree charges
with depth \(R\) bound the total cost increase by
\[
        u\sum_{t=T,2T,\ldots}9(2Dt+1)2^{-t/(512W)}
                   <0.001u .
\]
Indeed each summand is at most \(2^{-t/(2048W)}\),
using \(\log_2(27t)\le t/(2048W)\) in this range.
This cannot pay for reaching cost zero from initial cost
at most \(-0.006u\).

For instance one may use singleton sites and connected
dyadic-free sites of order below the [one-defect minimum](terminal_comparison.md#exact-reduction)
with two sockets of internal degree at least two and all
other degrees at least three. Assume the longest simple
internal socket path has length at most \(2W\). Both sockets
must be bivalent by the order restriction. The [three-edge
margin](full_third.md) and the [gcd lemma](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths)
verify (1). Repeated incidences at the same socket are
allowed. This application uses the computer-assisted margin,
while the switching argument itself does not.
