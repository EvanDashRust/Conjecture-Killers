# Approaches through an apex at a rigid two-terminal block

Let \(X\) be finite, simple and 2-connected with distinct
terminals \(s,t\). At each nonterminal bivalent \(v\) of \(X\)
attach a connected stub \(Y_v\) between \(v\) and a common
exterior vertex \(w\). Its interior misses \(X\), the interiors
of different stubs are disjoint, and every interior vertex has
degree at least three in the stub. Allow a single edge and
allow degree one at **either** end of a nontrivial stub.
Assume the whole decorated graph is simple, dyadic-free
and has order less than the [one-defect minimum](terminal_comparison.md)
\(N\), allowing \(N=\infty\).

Suppose the simple \(s,t\) lengths **in \(X\)** agree modulo
four. Then the following hold.

1. The decorated graph has only \(s,t\) bivalent. Some
   nonterminal bivalent \(v\) of \(X\) has no edge to \(w\).
   The lengths of \(v,w\) paths in its own stub include a
   power of two at least two and at least three distinct
   residues modulo four.
2. The lengths of \(s,w\) paths obtained by following a fixed
   \(s,t\) route up to such a \(v\), then taking its stub,
   contain at least three residues modulo four. The same
   holds from \(t\) on the other portion of that route.
   In particular in **two separate copies**, the sum of one
   approach from each end can realize every residue modulo
   four. This works also with different cells having these
   hypotheses and an arbitrary fixed intervening length.
3. Suppose the \(s,t\) lengths in \(X\) agree modulo \(g\),
   a power of two at least four. Then either they are all
   equal as integers, or there is an \(s,t\) route \(P\)
   with an arm to \(w\) from an internal vertex \(x\) of
   \(P\), meeting \(P\) only there, of power length
   \(q\ge g/2\). Consequently one may enter a copy from
   \(w\) to \(x\) and follow \(P\) out to \(t\), and in
   another copy follow \(P\) from \(s\) to \(x\) and use
   the arm to \(w\). The sum is
   \[
                            |P|+2q\equiv |P|\pmod g .
   \]
   The correction \(2q\) itself is a power of two. In
   particular, if another modulus has the form \(gm\) with
   \(m\) odd, \(2q\) is congruent modulo \(gm\) to arbitrarily
   large powers of two. Multiply by powers of two whose
   exponent is a multiple of the multiplicative order of two
   modulo \(m\), treating \(m=1\) separately.

The conclusions concern opportunities for turns. They do not
assert that a target length in the correct residue is attained
along any specified intervening route.

## The stubs

There are at least three nonterminal bivalents of \(X\) by the
[fixed-pair small-step theorem](fixed_two_spare_step.md).
Hence the apex has degree at least three. Both terminals must
have degree two by the order bound. By [rigidity](rigid_routes.md)
some pair of nonterminal bivalents has a common neighbor in
\(X\). Both cannot have direct edges to \(w\), as that would
make a square.

Every stub supplies a power path to \(w\), allowing one or
two. Take an edge or a two-edge path if available. Otherwise
identify its ends. This is simple with degree at least two
at the merger and degree at least three elsewhere, so a
dyadic must open at the merger to the desired path. The
stub with no direct edge thus gives the stated power \(q\)
for \(g=4\). Every internal vertex \(v\) of \(X\) lies on
a simple \(s,t\) path by 2-connectivity.

Here is a further useful fact about any nontrivial stub.
Remove its end leaves, if present. Their neighbors cannot be
the same vertex. Otherwise deleting the two leaves leaves a
nonempty connected graph with only this common neighbor
possibly below degree three. If necessary prune it when a
leaf, contradicting minimality. The common neighbor had degree
at least three originally. Nor can a removed leaf have had
the opposite end as its neighbor. In that case deleting
the leaf leaves a connected nontrivial graph with only that
opposite end possibly below degree three, giving the same
contradiction. The trimmed graph \(B\) has distinct ends
\(a,b\), the old ends or the neighbors of removed leaves.
Every other vertex has degree at least three. Each new end
has degree at least two, so both must have degree exactly two
by minimality. Its terminal path lengths translate by the
number of removed leaves to give the original stub lengths.

A fresh two-edge \(a,b\) path forces a length \(D-2\) in \(B\).
There is ample order since the original block apart from
the base of the stub was omitted. If \(ab\) is missing, add
it to force a length \(D'-1\). Otherwise there is length one.
Finally identify \(a,b\), suppressing a loop or a duplicate
edge if necessary. There is at most one common neighbor by
square exclusion. An adjacent pair with a common neighbor
is impossible, since removing the pair and pruning that
neighbor if a leaf gives a smaller one-defect comparison.
In the adjacent case the merger therefore has degree two.
In the nonadjacent case its degree is at least three, and
only a common neighbor may have fallen to degree two.
A forced dyadic cycle must open to a physical \(a,b\) path
of dyadic length. Indeed a same-side lift would already be
a cycle in \(B\), even if one incident edge at the merger
had two possible preimages. This gives residues \(2,0\)
and either \(1\) or \(3\) in \(B\), proving the claim after
translation. Two subsets of \(\mathbb Z/4\mathbb Z\) of
size at least three sum to the whole group, proving item 2.

## Larger powers of two

For \(g\ge8\), put \(L=g/4\ge2\). Suppose there is no arm
of the kind in item 3 with \(q\ge g/2\). Apply the
[slot proof](armed_slots.md) with its reduced SPQR tree,
marking internal bivalents by their stubs. Here are the
details of three relaxations of its hypotheses.

* Only powers on arms off an actual terminal route need to
  be bounded. For the bivalents this is immediate from
  2-connectivity. Other arms used in the proof come from
  an unused alternative at a parallel node. The alternative
  retained for the route meets the unused one only at the
  poles, and the spare arm avoids the opposite pole. A
  route using the retained alternative extends to a whole
  \(s,t\) route, using the substitution property of the
  rooted SPQR tree. In particular each chosen power is at
  most \(L\) by our supposition.
* A nontrivial stub may have just one incidence at \(w\).
  The proof that a nonpath subnetwork has at least three
  internal bivalents uses no stub assumption. Consequently
  its decorated apex still has degree at least three, and
  the proof bounding the degrees of its two poles by two
  is unchanged. The spare-arm construction is needed only
  for **unused parallel alternatives**. Before invoking it,
  the parallel calculation proves both children have the
  same actual length at least three. Such a child has at
  least two internal bivalents if a path, at least three
  otherwise. Thus its apex has degree at least two. Each
  pole has degree one within this child. Identifying the
  selected pole with \(w\) and removing the opposite pole
  therefore gives the required comparison, exactly as in
  the spare-arm construction. A common neighbor directly
  gives length two. This avoids applying that construction
  to an isolated two-edge link with a single apex incidence.
* The argument also works at \(g=8\). For the count of
  internal bivalents an internal link in a rigid band has
  length divisible by four, impossible for a path of length
  at most three. At the exclusion of a rigid node every
  such link has even length at least four, hence excess at
  least two. The placement inequalities still apply since
  the cross collision has arc length between \(1\) and
  \(4L-1\), and same-side collisions for powers \(1,2\)
  close a square. The parallel calculation uses only
  divisibility of \(g\) by four and the placement bounds.
  In the series calculation one parallel child and more
  than \(g/2\) bare links give excess at least three even
  at \(g=8\). The other counts are unchanged.

For clarity, in the rigid-node argument arms supplied by
links off the tested cycle are still off some terminal
route. Each is either at an internal bivalent or comes
from a parallel alternative at a junction as above. The
cycle itself need not be part of a terminal route. The
length cutoff is checked separately at each chosen arm.

Thus the slot proof forces all lengths equal, proving item 3.
If desired the equality case has the further description in
that proof by using a larger power \(g\) than four times the
decorated order. The rooted decomposition has no rigid node.
Its root is parallel since \(X\) is 2-connected and cannot
itself be a series concatenation. It has precisely two
alternatives of the same length at least three with both
pole degrees one in either alternative.
