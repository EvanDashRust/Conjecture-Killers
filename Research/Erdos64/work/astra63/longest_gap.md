# A longest terminal path of linear size has no linear gap below it

**Written comparison theorem.** Let \(H\) be a
[least obstruction](terminal_comparison.md#exact-reduction)
to Erdős 64 in the enlarged one-defect class. Suppose its maximum
degree is three. Allow deletion of a bounded number of sites and
edges, and call the resulting graph \(G\). In particular this
includes the terminal graph after deleting the specified vertex.
Let \(P\) be any longest simple path between its two distinct
endpoints in \(G\), of length \(m\ge\delta |H|\) for fixed
\(\delta>0\). For every fixed \(0<\epsilon<1\), if \(m\) is
sufficiently large there is another path with the same endpoints
of length in
\[
                         [m-\epsilon m,m).
\]
All lengths are original edge counts. In particular the longest
cycle through a fixed edge, if of linear size, has a shorter cycle
through that edge within this error, by deleting the edge first.

The order threshold is uniform and qualitative. To avoid reliance
on varying the order of an absolute minimum, here are the **actual
local hypotheses** sufficient for this theorem in an arbitrary
sequence of finite simple graphs \(G\) of maximum degree three.

1. The graphs are dyadic-cycle-free, with \(|G|=O(m)\). All but
   \(o(m)\) sites have degree three.
2. Each component \(W\) off the chosen path with only cubic sites
   and all its neighbors on the path internal to that path has
   at least two distinct neighbors on it. Also, for every site
   \(z\in W\), every component of \(W-z\) still has an edge to
   the path.
3. For each such \(W\) in which no site has two neighbors on
   the path, adjoining to \(W\) one new vertex adjacent to every
   site in \(W\) with a neighbor on the path gives a graph with
   a dyadic cycle.

These conditions hold in the stated minimum. For condition 2 a
component having only one foot would give a cut vertex of \(H\),
since none of its cubic sites lost any edges. The same cut-vertex
argument applies to deletion of a site inside the component. For condition 3 the
new graph is smaller than \(H\). All old sites are cubic and the
new site has degree at least two. Use minimality in the enlarged
class. No assertion is made that every minimum has maximum degree
three, or that an arbitrary long path is longest between its ends.

## Geometry and the supply of dyadic lengths

Suppose the result fails along a sequence with \(m\to\infty\).
Use the \(K=\lceil4/\epsilon\rceil\) consecutive bins of
[the chord argument](chord_gap.md). Call the neighbors of \(W\)
on \(P\) its feet. An ear joins distinct feet through \(W\) with
all its interior there. A chord is considered separately as a
one-edge connection. Two facts follow.

* Every ear within a bin has length exactly the distance between
  its feet along \(P\). A longer one extends the longest path, a
  shorter one gives a forbidden saving. In particular there are
  at most two feet per bin for each component. Otherwise join three
  feet as leaves of a tree with interior in \(W\). Distances in
  this tree cannot be the three distances on a line, since the
  middle leaf has positive distance from the other two leaves'
  connecting path. There are no chords within a bin.
* For two internally disjoint connections between the same two
  bins, with four distinct ends and with respective lengths
  \(p,q\), suppose both coordinates **increase** in the original
  path order. Then the two coordinate differences have sum
  \(p+q\). Indeed the reversal in the chord argument is simple
  also with these connections. Its saving is the sum of the two
  differences minus \(p+q\). A positive saving is too small and
  a negative one contradicts longestness.

Set aside the \(o(m)\) noncubic path sites and path endpoints.
Discard components containing sites of degree below three or
incident to path endpoints, and chords at path endpoints. This
loses \(o(m)\) path sites by the foot bound and maximum degree.
At every remaining internal cubic site the third incidence is
unique. Thus feet are private, with a single incidence each.
Every remaining component offers an ear of **power-of-two**
length, allowing two. If two feet share a neighbor, take that
two-edge ear. Otherwise condition 3 gives a dyadic cycle using
the new vertex, which opens to the required ear at distinct feet.
Its ends must lie in different bins, since equal length along
the path would close a cycle of twice that power. Count chords
as offering length one.

## Three paths with longer arms

We use the variant of the [three-rail lemma](chord_gap.md#a-variant-of-the-three-rail-lemma)
in which the contacts on both outside paths are strictly ordered.
Replace the two types of edges by fixed positive length arms
\(r,s\), where \(r\) is a power of two, including one. All arms
have disjoint interiors outside the three paths. The same
impossibility for linearly many columns holds. This is a special
case of [ArbitraryReturnSpectrum](../shore_push/ArbitraryReturnSpectrum.md).
Here are direct details to handle residues.

Of the two arm lengths take one with lower 2-adic valuation
as the excursion length \(\lambda\), using the other
\(\mu\) to close. In a tie take the power of two as
\(\lambda\). The paired change in the unit proof now gives
\(2\lambda\). Retain marks whose baseline coordinates \(F\)
agree modulo \(2\lambda\). The entire progression
\[
        F_j-F_i+2\mu+2\lambda u,\qquad 0\le u\le j-i
\]
consists of simple cycle lengths. There are arbitrarily large
dyadics congruent to \(2\mu\) modulo \(2\lambda\), with bounded
gaps **in their exponents**. If \(\lambda\) is the given power
of two it divides \(\mu\). Otherwise \(2\mu\) itself is a power
of two divisible by the full two-part of \(2\lambda\), so multiply
it by successive powers of two with exponents divisible by the
order of two modulo the odd part. For odd part one use order one.
The same limiting proof applies, taking the largest eligible
dyadic below the column count and then descending a fixed number
of periods. The normalized available upper gain is now
\(2\lambda l\ge2l\), and the target residue is correct.

## Components meeting three or more bins are sparse

If linearly many components meet three or more bins, linearly
many of these have bounded size by \(|G|=O(m)\). Fix three bins
\(A,B,C\), a power-of-two ear from \(A\) to \(B\) of common
length \(r\), and a second ear from that same foot in \(A\) to
\(C\) of common length \(s\), still on linearly many components.
The choices exist by connectedness and the finite number of
bounded lengths. These two ears need not be compatible.

Order by the foot on \(A\). Thin to spacing greater than
\(2\max(r,s)\), keeping a positive fraction. The second geometric
fact forces both other coordinates to occur in strictly reverse
order, since feet in different components are distinct. Group
the thinned components into successive pairs. Take only the
first component's \(r\)-ear and the second's \(s\)-ear. These
are private disjoint arms, and the three bins give the forbidden
three paths of total length linear in the number of columns.
Thus these components together account for \(o(m)\) feet.

## Two bins, with two feet in one

Only two-bin components remain. Suppose that two feet
\(a,a'\) lie in the first of the two bins under consideration
(either order of bins is allowed). There are at most two edges
from \(W\) to the other bin. We show that \(W\) must be just
an edge, and the two feet in each bin must be three apart.

Here is a useful counting argument. Take an \(a,a'\)-ear through
\(W\) with \(k\) internal sites. Every such ear has the same
length and \(k\ge2\), since length two would close a square.
There are no chords of the ear inside \(W\). Each of the \(k\)
sites has a third incidence. We claim that they cost at least
\(k\) outgoing edges to the other bin.

More generally consider a connected cubic interior with two
distinguished boundary edges at distinct external sites. All other
edges leaving this interior count as exits. Assume all paths
between the two boundary sites through the interior have the same
length, at least three, using these edges. Assume also that a
subcomponent cut off by a single edge inside the interior must
have a way out if neither distinguished edge reaches it. This holds
here by 2-connectivity of \(H\). It also follows from local condition 2 by deleting the attachment
site.
Induct on the order of the interior. Along such a path the third
edges either are exits or go into components off the path. A
component sees at most two path sites by the tree argument, since
every replacement must preserve length. A component seeing only
one costs an exit. A component seeing two costs at least two
exits by induction. Indeed all its passages between those sites
have the prescribed length, at least three by simplicity and
square exclusion. Every edge to another part of the interior is
already accounted for by those two contacts, and the no-pendant
condition persists. This proves the claim.

Thus \(k=2\) and there are two other feet, say \(b,b'\).
The argument on that side gives length three for every
\(b,b'\)-ear too. At the two internal sites \(u,v\) of
\(a,u,v,a'\), no off-path component can join both sites because
they are adjacent. Each third incidence therefore leads separately
to a different one of \(b,b'\). The resulting route between
\(b,b'\) through \(uv\) has length three only if both incidences
are direct. Cubicity and connectedness give \(W=uv\).

Write the feet in increasing index order as \(a,a+3\) and
\(b,b+3\), with \(a<b\). The two length-two passages via
\(u,v\) must be reversed. If increasing, the second geometric
fact would require \(6=4\). Hence the passages from \(a\) to
\(b\) and from \(a+3\) to \(b+3\) have length three.

No other private connection from \(a+1\) to **any** site in the
second bin is possible. For a target \(b+j\) with \(0<j<3\)
and connection length \(p\), the second fact applied separately
to the two length-three passages gives
\[
                    3+p=1+j=6-1-j,
\]
impossible. For a target strictly above \(b+3\), use both
passages from \(a\). The required length sums differ by three
in their coordinates but by only one in the ear costs. Below
\(b\) use both passages from \(a+3\). The two feet themselves
are occupied.

If linearly many of these two-site components existed, look at
their distinct sites \(a+1\), dropping those outside the bin or
among already discarded sites. The loss is \(o(m)\). Each site
left has a connection to a third bin. It is a chord or belongs
to a two-bin component. Use the power-of-two ear of a two-foot
component, or the length-two passage from that site in another
two-site component. Keep linearly many of bounded lengths with
the same three bins, by the order bound and at most four feet
per remaining component. Retain disjoint pairs of supporting
components and disjoint socket intervals by greedy thinning,
since each component and each site occurs in boundedly many of
these choices. Space the columns as before. The length-two
passage from \(a\) and the connection from \(a+1\) now give
the forbidden three paths. It follows that two-site components
too account for only \(o(m)\) sites.

## The remaining matching

There are \(m-o(m)\) sites left in chords or components with
one foot in each of two bins. Keep a single power-of-two passage
for each, calling the resulting connections rungs. The lengths
are either one or at least four. Indeed a two-edge passage would
require a common neighbor of the only two feet. Its third edge
would lead to a pendant part, impossible by the no-pendant
condition. The sum of lengths is \(O(m)\) by disjoint interiors.

Within a fixed bin pair the rungs are in **exact reverse order**.
For two chords this was proved in the chord argument. Every
two-foot component has two different passage lengths by the
[arbitrary-terminal theorem](general_steps.md#arbitrary-terminal-degrees).
Indeed the component with its feet and attachment edges is
2-connected upon adding the foot edge. Deleting an internal
site cannot leave a piece without either foot, by 2-connectivity
of \(H\) or directly by local condition 2. All nonfeet are cubic and no square occurs before
adding that edge. Thus an increasing pair involving such a
component would force the same coordinate sum to equal two
different costs.

Label each occupied site with its partner bin. Only \(o(m)\)
adjacent occupied pairs within bins have different labels.
Otherwise fix three bins and linearly many such pairs with both
rung lengths bounded, then fixed, by the total length bound.
Keep disjoint pairs. Their rungs give the forbidden three paths
using the exact reverse order on each partner bin. Hence there
are only \(o(m)\) constant-label runs on all bins, counting every
break at a discarded site.

List the rungs for each unordered bin pair in the reverse matching
order. Split whenever **either** coordinate fails to advance by
one in its oriented bin. Each such break ends a constant-label
run on at least one side. This leaves \(o(m)\) full strips with
\((m-o(m))/2\) positions altogether. Their rung interiors are
disjoint even across strips. By the
[integer placement bound](reversed_rungs.md) their mean length
must diverge, a contradiction.

## Limit of the conclusion

The result forces small **relative** gaps at the longest length.
It gives neither the exact saving needed to reach a power of two
nor a comparable bound at every intermediate length. Large
components still matter when \(|G|/m\) is unbounded.
