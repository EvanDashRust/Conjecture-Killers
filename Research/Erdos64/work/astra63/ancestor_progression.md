# A large inner ladder gives a progression on an earlier physical path

30 December 2026 UTC. Use the embedded comparison and
[raw-free extraction](t3_positive_matching.md). We separate
the cost of an actual endpoint arm from the **width** that it
can transmit to an earlier problem. The latter does not require
an upper bound on that arm.

## Nested data

Use a chain of one-apex problems at levels \(0,\ldots,i\).
At level j the ordinary graph is \(U_j\), its apex is \(v_j\),
and its chosen longest terminal path \(P_j\) has length \(m_j\)
and savings set \(K_j\), including zero. At the root \(v_0\)
is a single actual site. Keep the underlying physical labels at
every later step. Use the same large logarithm L and function
\(\Phi\) as in [one-apex counting](one_apex_count.md).

To pass from a level to the next take one extracted component
off its longest path, with its two through four fresh feet,
its edges to them, and the other encounters with the current
label set merged at the next apex. The next terminals are any
specified pair of opposite fresh feet. Mark **all** fresh feet
as exceptions at the next level, including those that are not
the specified pair. As in the extraction, no later selected
component contains any current exception. An apex incidence
at level i is an actual edge to \(v_0\) or to a site of some
\(P_j,\ j<i\), placed among the labels when passing from level j
to level \(j+1\). Use that deletion level j to index the edge.

In particular \(U_{j+1}\) meets \(P_j\) only among its fresh feet
and \(U_{j+2}\), if present, misses \(P_j\) altogether. Indeed
each fresh foot in \(P_{j+1}\) belongs to the initial exceptional
set on that path. A fresh foot outside \(P_{j+1}\) lies in a
component discarded for containing an exception. This also
runs through all further levels.

## Large-rung test

At the last level put \(m=m_i,\ K=K_i,\ d=d_i\) and suppose
\[
             |3K-K|+d < m/\Phi(m),\qquad D>m^{.998}
\]
for its extracted dyadic scale D. Fix a ladder with at least
\(D/L^{16}\) records as in the original argument, with the left
rail A oriented along P and the right rail B in reverse. Split it
at the at most four inherited feet of the preceding level in
either rail, dropping a record if its contact hull contains
such a site. Use one remaining list of \(n\ge D/L^{17}\)
records whose two rail intervals miss these feet. The split is
unnecessary at the root. As \(L\to\infty\) we have
\(L=D^{o(1)}\) since \(m>\Phi(m)\).

Assume one of the following for this list.

* \(F=\Phi(6D)\le D/L^{30}\), and both oriented nonapex
  menus at every rung satisfy the inductive bound of
  [the small-scale step](t3_positive_matching.md#4-the-small-scale-signed-count).
* \(F>D/L^{30}\).

The first condition requires an actual bound on the indicated
descendants. For example it holds at a failing problem minimal in
order among the admissible descendants. It is not an assertion
that the root comparison alone implies the children's inequalities.

For every record in the latter half of the list, and every actual
apex incidence inside that record inherited from a \(P_j\), we have
the following consequence. There is an actual proper return to
\(P_j\) in \(U_j\), ending at the indicated physical label,
with a menu containing an arithmetic progression of step two
and width at least \(c nD\), for an absolute \(c>0\). In particular
\[
   |3K_j-K_j|\ge |K_j|\ge c nD/2,\qquad
      [-c nD,c nD]\cap 2\mathbb Z\ \subseteq K_j-K_j.         \tag{1}
\]
Moreover all but \(o(n)\) records in the full list have at least
one such ancestral incidence (allowing the level j to depend on
the record). At the root a list satisfying the pricing hypotheses
therefore cannot exist.

## Width before adding an arm

For any two record indices separated by \(\Omega(n)\), take the
path along A from the first left foot of the first record to the
first left foot of the second. Use **only** intermediate rungs for
the detours. There is a progression of attainable path lengths of
step two, in the parity of the original A segment, with lower
endpoint \(o(nD)\) and width \(\Omega(nD)\). All choices miss
the rest of A and avoid the two endpoint components. We recall
which inputs of the earlier proofs are needed here.

In the first price regime the child bounds give
\(|3R-R|\ge D/(2F)-4\) on both orientations. By
[the difference rule](t3_positive_matching.md#3-removing-the-extra-feet-from-a-congruence-test)
these menus have difference gcd one or two. The
[simple weave](apex_packet.md#a-simple-weave) uses pairs of
intermediate rungs in order, crossing from the first A contact
to the last B contact and conversely, so all additional fresh
feet are on omitted stretches. The consecutive sections have
even maximum gains in \([3D/4,26D]\), with \(\Omega(n)\) sections.
The integer packet at parameter \(2F\) needs only
\(O(F\log^2(2D))=o(n)\) sections to give width at least \(98D\)
in the original parity. The remaining sections extend this
progression by their full gains, proving both bounds.

In the second regime, \(k(6D)\le k(m)+1\) for the function of the
original argument, hence
\[
           |2K|\le |3K-K|< L^{330}m/D\le D^{.01}
\]
eventually. Apply the construction of
[sparse gains](sparse_apex_gains.md#a-large-list-of-distinct-gains)
to the intervening list, which still has \(D^{.98}\) records or
more. The proper gains in a constant-savings class are distinct
and differ evenly. Its two lists build an even progression with
lower price \(O(D^{1.95})\) and width at least \(30D\) before
the remaining \(\Omega(n)\) pairs. Its residue completion uses
only the difference gcd just proved. The remaining paired gains
extend the even width by \(\Omega(nD)\). The arm terms in that
earlier proof are used only after this numerical construction,
not to produce the progression or its parity.

These uses of the weave include arbitrarily long gaps between
consecutive hulls inside the given rails. Only the rail lengths
and the separation and orientation of the actual contacts matter.

## Connecting at the earlier level

Use the first record of the list as the left endpoint and the
specified later record as the right endpoint. In that last
component join its first left foot to the specified apex incidence
by any fixed path inside its connected interior E, and append
the actual final edge to the earlier label \(a\in P_j\).
This last arm touches \(P_i\) only at its start, and its open
interior misses all the intermediate records. Prepend the prefix
of \(P_i\) from its initial terminal to the first endpoint. This
meets the variable section only there. The B rail is later on
\(P_i\) than the whole A rail. Each used component avoids
\(P_i\) except at its fresh feet, with the endpoint arm using
just one, so the concatenation is simple.

For each level from \(i-1\) down through \(j+1\) extend backwards
as follows. The current initial terminal is one fresh foot on
the earlier path. The existing passage up to, but not including,
the final label meets that earlier path only at fresh feet.
Start it at the **last** such foot encountered in the direction
toward a, discarding an initial fixed part, and prepend the
earlier path's prefix up to that foot. The trimmed foot is fixed
for all progression choices. At the first step this follows from
the split of the two rails and the fact that every selected
component misses the old exceptions. Subsequently the variable
part misses the older path by the two-level disjointness above.
The final arm inside E also misses these older feet. The final
label itself is absent from every intermediate ordinary graph.

At \(P_j\) trim at the last fresh foot once more without
prepending its prefix. The final label a is distinct from that
foot because it was put among the deleted labels at this level.
We have a proper passage in \(U_j\) between two prescribed sites
of \(P_j\) avoiding all other \(P_j\) vertices. It uses just one
new label edge, which is a physical edge of \(U_j\). Substituting
for the intervening \(P_j\) interval gives the claimed progression
in savings, at a fixed translation and reflection. Its unknown arm
price cancels on subtracting the progression from itself.

## When all labels of a record are the single root apex

Here the relevant label edges are the ones in E going to \(v_i\),
not the additional incidences to \(P_i\) that may be folded at
the next step. There is at least one by the extraction. If every
one goes to the real \(v_0\), the return core on **all** its
\(P_i\) feet, before any new fold, cannot have a component
hanging from a joint. Such a component would have only that
joint and \(v_0\) as possible exterior neighbors, contrary to T3.
Thus a direct \(v_0\) mark in the return core gives an end arm of
price at most \(2m+1\) by
[the access estimate](t3_positive_matching.md#5-what-is-actually-bounded-at-an-end).

If a fixed positive fraction of records were of this kind, take
three spaced by \(\Omega(n)\) in index order. Two have equal
parity of A position plus their chosen fixed arm price. Use the
progression between them, then both arms to the same actual
vertex \(v_0\). Its lower endpoint after translation is
\(o(nD)+O(m)=o(nD)\), while its upper endpoint is \(\Omega(nD)\)
and all even values between occur. This gives a genuine dyadic.
Thus the exceptional fraction tends to zero. Equivalently one
can exclude any prescribed fixed positive lower bound for all
sufficiently large L.

## Limitation

Relation (1) is a charge at the actual ancestor that supplied a
label. It can also be read inside a local savings set for an
interval of \(P_j\) containing both end sites, provided that
interval is allowed the whole supporting component. It does not
say that those two sites belong to the same earlier bisection
node. Several occurrences using a common label need not give
simultaneous proper substitutions. The small-scale disjoint-node
estimate cannot simply sum their widths without that geometry.
