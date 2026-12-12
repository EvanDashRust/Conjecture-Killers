# Actual pentagons in the high-girth quotient

Let a finite simple graph consist of disjoint singletons,
triangles and pentagons, called sites, joined by at most
one edge between each two sites. The sockets of a joining
edge are its actual endpoints. Several edges may have the
same socket. Use the simple quotient \(F\) on the \(u>0\)
sites. Write \(d\) for the present degree at a site and
\(m\) for the number of distinct sockets used there by
edges of \(F\). Define
\[
 \phi(v)=
 \begin{cases}
   (3-d)_+ &\text{at singletons and triangles},\\
   (4-\max(2,m))_+ &\text{at pentagons}.
 \end{cases}
\]

**Theorem.** For any power of two \(T\ge 2^{104}\), suppose
\[
     \operatorname{girth}(F)\ge T,\qquad
     \Delta(F)\le 2^{T/4096},\qquad
     \Phi(F)=\sum_v\phi(v)\le0.05u.
\]
Then there is a simple physical cycle of length a power of
two at least four. No assumption on the order relative to
any least counterexample is needed.

In particular start with minimum physical degree at least
three and remove at most \(u/40\) joining edges. If the
remaining quotient meets the girth and maximum degree bounds,
the surviving physical graph has a dyadic cycle. Indeed the
original potential vanishes and each incidence lost increases
it by at most one. With \(b\) physical vertices initially below
degree three and \(r\) removed joining edges, the sufficient
condition becomes \(3b+2r\le0.05u\). At an occupied pentagon
socket there is already a third edge, while any originally
unoccupied socket is deficient. Consequently in a dyadic-free
host of minimum degree three and quotient degree bounded as
above, any maximal edge-disjoint packing of quotient cycles
shorter than \(T\) has more than \(u/(40T)\) members.

The earlier [bounded-region argument](../shore_push/ContractedPhysicalRegions.md)
allows general bounded sites but gives a qualitative threshold
and an alternative obstruction inside a region. Here the
bound is explicit and the proof uses only quotient cycle
deletion and physical switching. In particular the pentagon
turns need no further hypothesis. Adjacent sockets give
lengths \(1,4\), whose difference is three. Nonadjacent
distinct sockets give \(2,3\), with ratio less than two.
Thus neither turn has both properties assumed in
[the general menu lemma](menu_switches.md).

## Weights for switching

Work on the current quotient of girth at least \(t\ge T\)
in a band \([t,2t)\). Set \(R=t/256\). Use disjoint
active quotient cycles called blocks. Each has one of the
usual three types. Either some cyclic turn has different
sockets, or all have equal sockets and the quotient length
\(h\) is odd or even, respectively. Use only one type at
a time. For a cyclic site \(v\) write \(a_v,b_v\) for the
minimum and maximum of the two cyclic turn lengths, using
\(0,0\) when the sockets agree.

Use [eligibility and usability](triangle_switches.md#routing)
in the quotient. An eligible site has a simple path of one
to \(2R\) edges reaching the active family again, leaving
by a noncyclic edge with interior off the family. During
chain growth a usable site is different from the entry,
and requires such a path to a fresh block avoiding the
chain after departure. In each of the two tests, call the
available sites good and the others bad for that test.
At a good pentagon with an adjacent cyclic turn, call the
turn restricted if **every** available path in that test
leaves from one of the two cyclic sockets.

Give each good site weight \(G_v\), each bad site a charge
\(L_v\), as follows.

| Site | \(G_v\) if good | \(L_v\) if bad |
|---|---:|---:|
| Singleton or triangle | 1 | \(1/2\) |
| Pentagon with equal cyclic sockets | 1 | \(1/2\) |
| Pentagon with adjacent cyclic sockets | \(1/2\) if restricted, 2 otherwise | 1 |
| Pentagon with nonadjacent distinct cyclic sockets | 2 | 1 |

Let \(G,L\) sum the respective entries on a block and use
\(G-L\) as its score. A restricted good site counts only
half a unit because it may fail to break a congruence modulo
three. Its low deletion cost will be proved separately.

## The switching claim

If a nonempty active family has eligibility score at least
\(0.19h\) on each block, there is a dyadic physical cycle.

Grow the chain with the [triangle switching parameters](triangle_switches.md#routing)
\[
 n=\lceil\log_2t\rceil,\quad m_0=2^{19}(n+2),\quad
 m_*=2m_0,\quad P=128m_*,\quad D_0=13(7P+1).
\]
Extend while the usability score is at least \(0.18h\).
The exit rules below depend only on the present chain and
the current witnesses. When the chain stops, the score loss
exceeds \(0.01h\), at most three per site. Except for the
entry, every site losing score has an eligible witness that
fails to be usable. This includes a formerly unrestricted
adjacent turn becoming restricted, for which one takes a
witness at a noncyclic socket.

Thus more than \(h/300-1\) distinct sites have such witnesses.
Truncate them at their first returns as in the
[sector argument](large_switches.md#routing-and-returns).
With at most five self-returns per sector and at most seven
per earlier bucket within one sector, the same argument
provides thirteen disjoint returns from one sector to
buckets spaced at least \(7P+1\) apart. In fact
\(42D_0<t/300\) since \(D_0<2^{34}(n+2)\) and \(n\ge104\).

### Filler turns

Designate the first \(m_*\) traversals of each period of
\(P\) as a seed. On other traversals consider the first usable
exit in each direction from the entry. There are at least
\(0.09h\) usable sites by score. If the two candidate arcs have
lengths \(l_1,l_2\) and interior site sets \(I_1,I_2\), then
\[
             l_1+l_2\le \#\{\text{bad sites}\}+1.
\]
The interiors are disjoint and consist of bad sites, and
the entry is also bad. Choose the candidate minimizing
\[
                  3l+\sum_{v\in I}(2a_v+b_v).
\]
Fix its exit and connector. The chosen arc with minimum
turns costs \(A'\le l+\sum_I a_v+4\). The complementary
arc with maximum interior turns costs at least
\(B'\ge h-l+\sum_v b_v-\sum_I b_v-8\). Thus
\[
 \begin{aligned}
 B'-2A' &\ge
 h+\sum_v b_v-\tfrac32(\#\{\text{bad sites}\}+1)
      -\tfrac12\sum_{v\text{ bad}}(2a_v+b_v)-16\\
 &\ge G-L-17.5\ge0.17t .
 \end{aligned}
\]
Indeed \(1+b_v\ge G_v\) at good sites and
\(-1/2+b_v/2-a_v\ge-L_v\) at bad sites. In particular
the loss of one unit at a bad diagonal pentagon is included.

### Breaking the congruence modulo three

Call a cyclic turn positive if its sockets differ.
At **any** traversed block having usability score at least
\(0.18h\), an exit and a fixed connector can be chosen with
two traversal lengths differing modulo three.

If there are at least three cyclic turns admitting a
difference of one, any usable exit leaves at least one such
site internal to one of the arcs. These turns are exactly
positive triangle turns and diagonal pentagon turns.
Also, if any usable adjacent pentagon turn is unrestricted,
take a usable connector starting at a socket other than
its two cyclic sockets. At least one of them is nonadjacent
to this third socket, since adjacent pentagon vertices have
no common neighbor on the pentagon. Approach the exit along
that arc and vary its last turn.

In the remaining case let \(p\) be the number of adjacent
pentagon turns and \(f\) the number of usable sites. There
are at most two other positive turns. The minimum physical
cycle length \(H\) on the block obeys \(H\le h+p+4\).
The score satisfies
\[
                0.18h\le G-L\le1.5 f-0.5h-0.5p+2 .
\]
Indeed each of the \(p\) sites contributes half a unit less
than the ordinary good or bad amount. Hence \(f>H/3+1\).

Choose pivots on this minimum physical cycle as in
[the menu proof](menu_switches.md#seeds). For the fixed entry
socket and one witness connector at each usable site take
an approach inside that site to a cyclic socket and truncate
at its first contact with the physical cycle. The entry pivot
is fixed, and the exit pivots are distinct. Both cyclic arcs
between pivots are available with the same approaches, since
the approach interiors miss the cycle and the sites are
different. At directed pivot distance \(j\) the two lengths
differ by \(H-2j\) up to sign. At most \(H/3+1\) positions
give a multiple of three. This proves the claim.

### Seeds

A completed seed will give a progression of step four and
width \(8t-4\). Split its traversals according to whether
\(s=\sum_v a_v\) is at least \(h/8192\) or smaller. Apply
each rule to its own subsequence as the chain is grown,
with the other choices fixed independently.

When \(s\ge h/8192\), use the first two such traversals for
the preceding modulo-three claim. Their individual lengths
are less than \(10t\) since a traversal uses at most \(h-1\)
edges and \(h\) turns of at most four edges each. Their two
independent increments, measured from their smaller choices,
have subset sums covering all residues modulo three with
representatives in \([0,20t]\).

For every further traversal of this kind choose any usable
exit and an arc with more internal positive turns. It has
at least \((s/2-2)/2>t/40000\) such turns. Each contributes
an independent increment of one or three. If at least \(m_0\)
traversals of this kind occur, then the increments on the
traversals after the first two supply every multiple of three
from zero to at least \(40t\), by grouping unit increments
in triples. Indeed \((m_0-2)t/40000-2>40t\).
The two reserved traversals now give every integer increment
in \([20t,40t]\), more than sufficient.

When \(s<h/8192\), the usability score is at most
\(1.5f-0.5h+s\) since any good weight above one requires a
positive turn. Thus \(f>0.45h\). Use the same pivot construction
on the minimum physical cycle of length
\(H=h+s\le(1+1/8192)h\). The positive differences have
parity \(H\bmod2\), at most \(H/2\) distinct values and
at least \(0.225h-1\) since each difference occurs at most
twice among pivots and only an antipode gives zero.
The [signed-shift argument](triangle_switches.md#seeds-with-minimum-physical-turns)
therefore supplies the desired progression in \(m_0\)
such traversals. At least one subsequence reaches \(m_0\).
Use the least realization of a selected progression for the
reference and fix any unfinished seed arbitrarily.

### Closing and lifting

For a family with positive turns on all blocks, each of three
reserved fillers admits an odd difference. Put a positive
turn on one arc internally if possible. If the turn is at
the entry or exit, use the arc whose cyclic socket there
differs from the connector socket. Both pentagon turn types
and positive triangle turns have odd gains. When the blocks
have no positive turns and odd \(h\), the two filler arcs
already give an odd difference. Thus three reserved fillers
can make the reference divisible by four in either case.

In the last type, no positive turns and even \(h\), apply
[the return argument](triangle_switches.md#returns-and-physical-residues)
to the thirteen retained returns. It uses only the existence
of both parities at any two distinct sockets when making
the two separate orientations of a landing agree in total
parity. The old turn is kept when the return socket equals
one of its ends, and equal choices can be used when the two
old sockets coincide. The terminal arcs have their quotient
lengths since both sockets at each cyclic turn coincide.
The argument gives one or two disjoint segments and a
closure of reference length divisible by four. In every
case the quotient cycle is simple and each visited site
supplies just one physical turn.

With \(d'=1\) or \(2\) segments there are \(q\ge7Pd'\)
full internal traversals and at most
\(c\le m_*(q/P+d')\le q/112\) internal seed turns.
Use six complete seeds, giving all multiples of four from
zero to \(48t-24\) as increments. Group the remaining
unreserved filler gains into zero-sum groups modulo four
of size at most four, leaving at most three unused. Every
four gains have such a nonempty subgroup by comparing five
partial sums. Each group has gain below \(40t\), so adding
it extends the progression without gaps.

Consequently all multiples of four from some \(A\) to \(B\)
are realized. Connector and return interiors use minimum
turns, costing at most \(6R\) per connector or return.
Allow \(t/32\) each to include any turns needed at cuts
or departures, \(10t\) per endpoint or fixed block, and
\(20t\) altogether for terminal arcs. The same count as in
[triangle switching](triangle_switches.md#reaching-the-dyadic)
gives
\[
 \frac{B-2A}{t}\ge
   0.17(q-c-6)-10(c+6+2d')-(q+4d')/32-20
                 \ge0.04q-123>0 .
\]
The first power of two at least \(A\ge t\) is realized.
This proves the switching claim.

## Charging deletion in the quotient

Use the [scale deletion proof](explicit_girth.md#deleting-cycles-by-scale)
on \(F\), with cost measured by \(\Phi-0.06|V(F)|\)
using the displayed potentials on the current sites.
Deleting one incident edge at a site increases its potential
by at most one. Trimming any degree-zero or degree-one site
saves at least \(0.94\), since its potential was at least
two. Finish trimming before working on any active family.

Starting at \(t=T\) and doubling, delete cycles in \([t,2t)\)
by the three types above. In a round take a maximal disjoint
family of the current type. Recompute eligibility after each
deletion and trimming, keeping the remaining family active.
As long as a cycle is active, if the physical graph has no
dyadic cycle some active cycle has score below \(0.19h\).
We delete its cycle edges and possibly some incident trees.
The following costs refer to the eligibility test.

### The trees

At a bad site use all branches through noncycle edges.
At a restricted good site with an adjacent pentagon turn
we may also use branches from sockets other than the two
cyclic sockets. **Each such branch separately** has no path
starting that way and reaching another active site in at most
\(2R\) edges with interior outside the family. Otherwise
this would be an eligible path from that socket. In both
situations take the branches out to depth \(R\).
By girth they are trees and disjoint apart from common
roots. They miss the active sites internally and are disjoint
across the round as well. An intersection would give a path
of length at most \(2R\) to another active site at the earlier
choice, truncating at its first such site. A return to the
same root is prevented by girth.

When the parent edge at a nonroot vertex is lost, let \(c\)
denote the minimum local cost with the option of deleting
further parts of its subtree, stopping and keeping vertices
at depth \(R\). Thus \(c\le1\), and for \(j\ge1\) children
at smaller depth
\[
        c\le0.06-\mathbf1_{j=1}+\sum_{\rm children}c_w .
\]
Indeed the old degree is \(j+1\) and at degree two every
site has potential at least one. As in
[the tree calculation](explicit_girth.md#charging-the-off-cycle-trees),
if the initial child has \(c>-0.98\), then the branch
has more than \(2^{R/2}\) vertices at depth \(R\).
Explicitly the mass \((1+c)_+\) starts above \(0.02\),
is at most two per site and grows by a factor at least
\(1.47\) on the children at every positive-mass site
before the frontier. This follows from the displayed
recursion since their total mass is at least the parent's
plus \(0.94\).

### Allowances

* At ordinary good sites allow \(1.06 G_v\). For singletons
  and triangles this uses the [trimming credit](explicit_girth.md#charging-the-off-cycle-trees)
  when an original degree-three good site becomes a leaf.
  At pentagons with coinciding cyclic sockets, at most one
  socket is lost. At other good pentagons except restricted
  ones, at most two are lost and the weight is two.
* At a bad site allow \(-1.84L_v\). At degree two deleting
  the resulting isolate costs at most \(-0.94\) for ordinary
  sites and \(-1.94\) for pentagons. If all initial children
  have \(c\le-0.98\), delete the root plus the indicated
  branches. At degree three the cost is at most
  \(0.06-0.98=-0.92\), improved to \(-1.92\) for pentagons
  since at most three sockets were occupied. At higher degree
  there are at least two branches and the cost is at most
  \(0.06-1.96=-1.90\).
* At a restricted good pentagon allow **\(0.04\)**. Some
  cyclic socket stays occupied after removing the two cycle
  edges, since an eligible path leaves there by a different
  edge. Thus at most one socket is lost. If initially \(m=2\)
  the potential was already two, and at \(m=5\) at least four
  sockets stay occupied. Both cases cost at most zero.
  For \(m=3,4\) delete also the branches from the \(m-2\)
  other sockets if all their initial children have
  \(c\le-0.98\). There are at least \(m-2\) such branches.
  The possible increase at the site itself is at most \(m-2\)
  by the cap at two. Consequently the net cost is at most
  \(0.02(m-2)\le0.04\).

If a bad site or restricted good site needs an expensive
branch in these tests, leave its branches alone and charge
the excess to that branch. Cycle-edge deletion alone costs
at most two, so this excess is less than four per site.
The tree choices at different sites are compatible and the
subsequent trimming preserves every still-active cycle.

Let \(x\) count restricted good sites. The sum of allowances
is at most
\[
                 1.06G-0.49x-1.84L .
\]
The number of good sites is at most \(G+x/2\), so
\(2L\ge h-G-x/2\). Since \(G-L<0.19h\),
this gives \(3L>0.81h-x/2\), and the allowance sum is less
than
\[
       1.06(0.19h)-0.78(0.27h-x/6)-0.49x<0 .
\]

### Total cost

By disjointness the total increase per round is at most
\(4u\,2^{-t/512}\). As in the scale deletion proof there
are at most \(2\Delta(F)t+1\) rounds per type, since a
cycle surviving a round meets a chosen cycle and loses at
least two in its degree sum. Its type is unchanged while
it survives. The total increase over all rounds is at most
\[
     u\sum_{t=T,2T,\ldots}12(2\Delta(F)t+1)2^{-t/512}
                   <0.001u ,
\]
since every summand is below \(2^{-t/1024}\) under the degree
bound. The initial cost is at most \(-0.01u\), and the final
empty graph has cost zero. This contradiction proves the
theorem.
