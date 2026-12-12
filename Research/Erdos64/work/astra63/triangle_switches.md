# Switching on long cycles after contracting physical triangles

Partition a finite simple graph into singletons and disjoint actual
triangles. Require at most one edge between each two parts.
Call the simple quotient \(F\) and its vertices sites. The
socket of an edge at a site is its physical endpoint there.
Every turn between two exterior edges at a site costs zero
when the sockets agree. When they differ one may independently
use one or two physical edges of the triangle. In particular
a simple quotient cycle lifts to a simple physical cycle for
every choice of the turns.

Suppose \(F\) has girth at least an integer \(t\ge2^{104}\), and
\(1\le R\le t/256\). Use a nonempty family of disjoint cycles
in \(F\), called blocks, with lengths \(h\in[t,2t)\).
For each block let \(s\) count the sites whose two cyclic
edges have distinct sockets. Require all blocks to have one
of these three types in common.

* \(s>0\).
* \(s=0\) and \(h\) even.
* \(s=0\) and \(h\) odd.

**Theorem.** Use eligibility in the quotient as in
[long-cycle switching](large_switches.md). A site is eligible
if it starts a path of length one to \(2R\) reaching the
family again, possibly on the same block, by a first edge
off the block and with interior off the family. If every
block has at least \(0.46h\) eligible sites then the physical
graph has a simple dyadic cycle.

## Routing

Grow a chain and take returns entirely in \(F\), as in
[the routing proof](large_switches.md#routing-and-returns).
Use
\[
 n=\lceil\log_2 t\rceil,\qquad m_0=2^{19}(n+2),\qquad
 m=2m_0,\quad P=128m,\quad D_0=13(5P+1).
\]
A usable exit differs from the entry site and has an eligible
connector to a fresh block avoiding the chain after departure.
Extend while at least \(0.45h\) exits are usable. Between
blocks the connector interiors avoid all blocks and each
other. The initial entry and its socket can be arbitrary.
When growth stops, using six sectors per block, at most five
self-returns per sector and at most seven returns from it to
each earlier bucket gives one sector with disjoint returns to
\(D_0\) different old buckets. An old bucket consists of a
block and the interior of its outgoing connector. Indeed
\(D_0<2^{34}(n+2)\) and \(42D_0<0.01t\) since \(n\ge104\),
so the same counting applies. Retain thirteen returns with
bucket indices differing by at least \(5P+1\).

We count physical edges. Give a block traversal the two turns
at its entry and exit, and a connector or return only its
internal turns. A full traversal costs less than \(6t\) since
it uses at most \(h-1\) quotient edges and \(h\) turns. A
connector or return costs at most \(6R\), and we can fix all
internal turns at their minimum until cutting a connector at
a landing. The chain remains independent of internal choices.

## Filler turns

Designate the first \(m\) traversals in each period of \(P\)
as a seed. On every other traversal take the first usable
exit in each of the two directions from the entry. For
each candidate arc write \(l\) for its quotient length and
\(p\) for its number of internal sites counted in \(s\).
The two lengths sum to at most \(0.55h+1\), since the
interiors have no usable exits. Their two values of \(p\)
sum to at most \(s\). Choose the candidate minimizing
\(3l+4p\). Thus
\[
                  3l+4p\le0.825h+1.5+2s .
\]
Fix this exit and connector. On the chosen arc take minimum
turns for the reference length \(a\le l+p+2\). On the other
arc maximize internal turns and minimize the endpoint turns.
The resulting length \(b\) is at least
\(h-l+2(s-p-2)\). Consequently
\[
                            b-2a\ge0.17t .                 \tag{1}
\]
These alternatives are compatible with every choice at the
two adjacent blocks.

## Seeds with minimum physical turns

A completed seed will give every length in a progression
of step four and width \(8t-4\). The least choice will be
the reference. An incomplete final seed can be fixed arbitrarily.

At each seed traversal with \(s\ge h/8192\), take any usable
exit, fix its connector and use the arc with more internal
sites counted in \(s\). There are at least \((s-2)/2>t/20000\)
of them. The independent triangle choices give all increments
from zero through that number. Thus \(m_0\) such traversals
already give more than the required width.

On the remaining seed traversals use the following rule,
ignoring any interspersed traversals of the preceding kind.
The physical cycle using minimum turns has length
\(H=h+s\le(1+1/8192)h\). At each entry or candidate exit
project the connector socket to a pivot on this physical cycle.
Use one fixed entry pivot and one witness connector per exit.
If already on the cycle use that socket, and otherwise join it by one
physical edge to a chosen vertex of this site's portion of
the cycle. This leg is available with either arc between the
pivots. Its outside end is off the cycle. Distinct sites
give distinct pivots. Thus the two physical lengths differ by
the difference of the two physical arc lengths.

Write \(S\) for the positive gains available at this traversal.
Only the antipodal pivot can give zero and each gain occurs
at most twice. Thus
\[
     0.225h-1\le |S|\le H/2,\qquad S\subseteq[1,H-2],
                 \qquad d\equiv H\pmod 2\quad(d\in S).
\]
In particular \(|S|\ge0.2249H-1\). Within this subsequence
use the [signed-shift proof](large_switches.md#selecting-switches-online)
on \(W=\{0,\ldots,8t-1\}\). Here are the estimates with
the new physical lengths.

Maintain a set \(U\subset W\) of realizable offsets above
a common base, initially \(\{0\}\). Either signed shift
\(U\gets(U\cup(U\pm d))\cap W\) is available by fixing the
corresponding exit and using the shorter or longer alternative
for the new base. With
\[
 C_j=\sum_{0\le x<x+j<8t}|{\bf1}_U(x)-{\bf1}_U(x+j)|,
                     \qquad E=\sum_{d\in S}C_d ,
\]
some shift adds at least \(E/H\) points. For
\(1\le u\le\lceil t/16\rceil\) the pairwise intersection
sizes among \(S,S+2u,S+4u\) sum to at least
\[
                 3|S|-H/2-2u\ge3H/64 .
\]
This uses their common parity within this one traversal.
Thus for \(\delta=2u\) or \(4u\) at least \(H/64\) pairs
\(d,d+\delta\) occur in \(S\).
The detours from \(x\) to \(x+\delta\) via \(x-d\) if
nonnegative, otherwise via \(x+d+\delta\), stay in \(W\)
since \(d+\delta<H<4t\). Hence
\(C_\delta\le2(C_d+C_{d+\delta})\), giving \(C_\delta\le256E/H\)
after summation. Consequently
\[
        C_{4u}\le512E/H,\qquad
        C_{4j}\le16384E/H\quad(1\le j<2t)
\]
by subadditivity with at most 32 summands.

If \(a_i,b_i\) are the numbers of occupied and unoccupied
positions in class \(i\bmod4\), and \(r_i=\min(a_i,b_i)\),
then
\[
        t\sum r_i\le\sum a_i b_i
                =\sum_{j=1}^{2t-1}C_{4j}\le32768t E/H.
\]
Until a class fills, some shift thus increases a class by
at least \(r_i/32768\) with positive gain. The same logarithmic
potential as in the signed-shift proof, now
\[
    \sum_{i=0}^3
        \left(\log_2(a_i+1)+\log_2\frac{2t+1}{b_i+1}\right),
\]
increases by at least \(1/65536\) and is at most \(8(n+2)\).
In fact either the smaller positive count or its complementary
empty count gives a factor at least \(1+1/65536\) for the
corresponding logarithm, and \(\log_2(1+x)\ge x\) for
\(0\le x\le1\). Thus \(m_0\) such traversals suffice.
Within one complete seed at least one of the two rules has
\(m_0\) traversals. Choices under the other rule can be fixed
independently. This proves the seed claim.

## Returns and physical residues

A pair of retained returns gives a segment along the chain
between their landings and a closure along the terminal block.
At either end choose the partial traversal through the landing,
or cut the connector if the landing is in its interior. External
turns at a landing are made just once, between the return
and the edge actually used on the chain. In the following two
cases any pair of returns suffices. Reserve three internal
fillers of the segment for residue correction.

* If \(s>0\) on every block, each reserved traversal admits
  two consecutive lengths. A site with differing sockets can
  be made internal to one of the arcs if it differs from entry
  and exit. If it is at an endpoint, choose the incident
  cyclic edge with socket differing from the connector socket.
  Vary the turn at that site.
* If \(s=0\) and \(h\) odd on every block, the two filler
  alternatives have odd gain. Indeed the costs at the
  endpoints are independent of the direction and there are
  no internal costs.

Thus in either case the three reserved choices together
can bring the reference to a multiple of four.

Suppose finally that \(s=0\) and \(h\) even on every block.
At every departure on the terminal block there is a unique
cyclic socket. Include the cost of reaching the return edge
there, zero or one, in the return length \(r_i\). Let \(u_i\)
be the coordinate along the common terminal sector.

At a landing in bucket \(i\) define \(L_i\) as the length of
a reference prefix along the chain up to the landing, including
the turn to the return socket but no edge of the return.
Define \(R_i\) similarly as the suffix from that socket,
beginning with the turn to the used forward chain edge.
Use the unchanged reference outside that bucket. These are
separate lengths, using only one turn at the landing on
any actual cycle. We can arrange
\[
           L_i+R_i\equiv H_0\pmod2 ,
\]
where \(H_0\) is the total physical length of the reference
chain up to the entry socket at the terminal block. Indeed
a landing on a block can be put on its traversal by changing
arcs, at even change in length. At a connector landing the
traversal is already fixed. At the landing itself the old
turn between sockets \(a,b\) can be replaced in this parity
calculation by two separate turns to and from the return
socket \(c\). If \(a=b\) take equal lengths. If \(a\ne b\)
and \(c\) equals one of them, use the old length on the other
turn. If all are distinct, lengths one or two can give either
parity of the sum. This also covers a landing on the entry
or exit site of an old block.

For \(i<j\) the physical segment length including its two
landing turns is \(R_i+L_j-H_0\). The suffix and prefix
overlap by precisely the segment relative to the reference,
with only the respective landing buckets changed. Equivalently
one can subtract from \(R_i\) the unmodified part starting
at bucket \(j\), and append the final part of \(L_j\) in
bucket \(j\). In particular its parity is \(L_i+L_j\).
Color the thirteen retained returns by
\(u_i\bmod 2,\ (L_i+r_i)\bmod 2\). Four have the same color.
Every pair among these four gives an even closure using the
sector arc.

The [four-return argument](large_switches.md#joining-distant-returns)
now applies. If some closure is zero modulo four, use it.
If all are two modulo four and the terminal circumference is
two modulo four, complement the sector arc of one. Otherwise
use two disjoint segments joining the first pair and the last
pair in bucket order. Of the two ways to match consecutive
departures in cyclic order on the terminal block, take one
differing from the segment matching. This gives one cycle
with two disjoint terminal arcs. Their total is congruent
modulo four to the sum for the two separate sector closures,
since the circumference is zero modulo four and all four
coordinates become even after subtracting their common
parity. Thus the new cycle has length zero modulo four.

All the described cycles are simple already on the quotient,
and each landing or departure uses only the turn actually
selected, so their physical lifts are simple as well.
More explicitly, the retained returns have mutually disjoint
quotient interiors off the whole chain, and each touches
the two used pieces only at its ends. At a connector landing
only one of the two cut portions is used. At a block landing
the partial traversal meets its incident connector only at
the corresponding entry or exit site. When that very site
is the landing, the zero-edge portion of the arc can be
omitted and the connector meets the return by a single turn.
Elsewhere each connector meets the used block arcs only at
the prescribed ends. Distinct retained segment endpoints
are in distinct buckets, while the terminal arcs are disjoint
from those buckets and from one another. Thus no two separate
turns ever need to use the same triangle.

## Reaching the dyadic

Let \(d\in\{1,2\}\) count the segments and \(q\) the total
number of full internal traversals strictly between their
landing buckets. There are at least \(5P\) per segment,
hence at least four complete seeds. At most
\(c\le m(q/P+d)\le q/100\) internal traversals are seed turns.

Use four complete seeds to provide every multiple of four
from zero to \(32t-16\) as an increment. Group the gains of
all remaining unreserved fillers in sets of at most four
with gain sum zero modulo four, leaving at most three
unused. This is possible by taking a nonempty group among
any four by their five partial sums. Each group has positive
gain less than \(24t\), so its two choices extend the existing
progression without gaps. This gives every multiple of four
from a reference length \(A\) to a length \(B\).

For \(B-2A\), the grouped fillers pay at least \(0.17t\)
each by (1). At worst the \(c\) seed turns, the at most six
reserved or unused fillers and \(2d\) endpoint blocks cost
\(6t\) each. Allow \(t/32\) for each of at most \(q+2d\)
full or partial connectors and \(2d\) returns, including
any turns at connector landings or departures. This suffices
since \(6R+4\le t/32\). At a connector landing in a bucket
with an entire block used, count that block among the
endpoint blocks. Allow \(12t\) altogether for the terminal
arcs. Hence
\[
 \frac{B-2A}{t}\ge
    0.17(q-c-6)-6(c+6+2d)-(q+4d)/32-12
           \ge 0.07q-76>0.
\]
Since \(A\ge t\) by quotient girth, the first power of two
at least \(A\) is in the progression. This proves the theorem.
