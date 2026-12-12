# No cycle block outside the two rails

Use the setting of [tree bodies](two_mark_trees.md).
For a minimum linkage, no nonbridge block of any off-rail
component \(B\) is a cycle. In particular, together with the
tree result there must be a minimum linkage having a block
off its rails with at least two different cycles.

**Branches at a single site.** If \(z\in B\) and \(A\)
is a component of \(B-z\), it has a neighbor on each rail.
Indeed if it has contacts to only one rail, say \(P\), at
least two labels on \(P\) are necessary by 3-connectivity.
Apply the [single opposite contact argument](two_mark_contacts.md)
to \(A\) with \(z\) in place of \(q\). The only uses of
\(q\) in that contradiction are as a single possible exterior
neighbor, distinct from the labelled rail and the body,
and for physical cycle tests on its incidences. All linkage
substitutions there stay on the \(P\) side and avoid \(q\).
This proves the assertion.

**Projections.** Suppose a block is a cycle \(D\) of length
\(n\). At each position record all rail labels reachable
directly or through a branch attached to \(D\) there.
Each branch has a unique attachment by block maximality.
Every position has a label, by degree, and the preceding
observation shows that any with an attached branch has
labels on both rails.

Put \(h=(n-1)/2\) for odd \(n\), and \(h=n/2-1\)
otherwise. At positions of cyclic separation \(h\), any
two labels from the same rail must be identical. Otherwise
the two arcs, with disjoint approaches from their distinct
labels, give a step. If a position has two distinct labels
on the same rail, say \(P\), then it has a branch and
also has a \(Q\) label. The two positions at separation
\(h\) from it can only have that same \(Q\) label.
Consequently neither has an attached branch, so both
contacts to the common label must be direct. Their cyclic
distance is one or two, forbidden. Thus each position
has at most one label per rail.

Every attached branch therefore has just three feet, its
attachment and two fixed rail sites, so is a singleton by
the [three-neighbor reduction](two_mark_boundaries.md).
Call the attachment decorated. Its only branch is a paired
leaf, since two with the same labels give a square.
A direct incidence at that position would have to repeat
one of these labels and would make a triangle. All
undecorated positions have direct contacts.

**Neighbors of a decoration.** Suppose \(z\) is decorated
with paired leaf \(x=(0,0)\). If a cycle neighbor \(v\)
has a direct contact, say \(P_1\) after reflection by the
[distance-two rule](two_mark_trees.md#rules-used-below),
there is a change three. The other cycle neighbor \(w\)
cannot have a direct \(P\) contact, since it would need
index gap one to both zero and one. A direct \(Q\) contact
would have index \(\pm1\), giving an octagon via paired
\(x\) and \(v,z,w\), with total crossing length six and
both rail gaps one. Therefore \(w\) is decorated. But its
paired leaf has distance three from both \(x\) and \(v\)
along these paths, so its \(P\) index has absolute
differences in \(\{0,2,5\}\) from both zero and one by
the known change three. This too is impossible.

It follows that either there is no decoration, contrary
to the [short-runs lemma](two_mark_runs.md), or all sites
are decorated. In the latter case two positions of separation
\(h\) have identical pairs of labels. Their leaves give a
physical square via the common rail sites. This proves the
claim.

## At most one nonbridge block

In fact every off-rail component \(B\) contains at most
one nonbridge block. We first strengthen the single-site
branch observation. Let \(X\) be a nonbridge block of \(B\) with a site
\(t\) having a nonempty exterior branch there. The component
\(A\) of \(B-t\) containing \(X-t\) sees at least two distinct
labels on each rail. This does not require a cycle inside
\(A\).

Suppose to the contrary that \(A\) has only the label
\(q\) on \(Q\).
Count as labels at each site of \(X\) all \(P\) contacts
projected onto that site from \(B\), exactly as above.
At every site other than \(t\) any attached branch is
inside \(A\), sees both rails, and sees only \(q\) on
\(Q\). Thus away from \(t\) all hypotheses for the
[rim test](two_mark_contacts.md#a-rim-with-repeated-labels)
hold. Bivalents without a label have direct contacts to
\(q\), and a site with one label has an approach of length
one or two. An indirect one uses a singleton neighbor
seeing \(q\), unique for its label.

Even after ignoring the labels at \(t\), there must be
at least two distinct labels and at least two labelled
sites. Indeed, if at most one label \(j\) remains, take
the connected \(X-t\) together with all branches attached
at its remaining sites. It has exterior neighbors only
among \(t,q,P_j\), impossible by the three-neighbor
reduction since \(X\) has order at least five. If just
one site \(s\) remains labelled, every site of
\(X-\{s,t\}\) has no attached branch and no contact to
\(P\). Each component there has neighbors only among
\(s,t,q\), so is a singleton seeing all three. Two would
give a square but at least three vertices remain.

If \(t\) has degree at least three in \(X\), ignore all
its labels. The [nonbridge-block proof](two_mark_contacts.md#obtaining-the-rim)
applies unchanged. Indeed its projection hypotheses are
the two distinct sites and labels, the description of
singleton approaches, and the blank bivalents just checked.
Original vertices without labels are allowed.

If \(t\) is bivalent, take it as the initial labelled
bivalent in that proof. It has a label by the single-site
branch observation applied toward that exterior branch. Its chosen approach
to that label may be long. But the designated virtual
strand contains \(t\) in its interior, so \(t\) is
exterior to every rim tested in the argument, including
any pair of parallel nonvirtual strands. The length
restriction for a singleton label is used only at actual
sites of the tested rims. For clarity, the exterior
label of \(t\) first excludes all different labels on a
tested rim by the midpoint comparison. For a parallel pair,
a site with a different label is then also outside the
rim, and in the final 3-connected piece it is outside
the whole expanded piece by peripheral coverage. Repeating
the test with this label excludes even the first one there.
The final disjoint links and the two fixed approaches
compare paths differing only in the two arcs of the
last peripheral cycle, irrespective of either approach
length. Thus the same contradiction holds. This proves
the strengthened observation.

Now if there were two nonbridge blocks, take one of them
\(X\) and its attachment \(t\) toward the other. The
branch projects at least two labels of each rail to \(t\).
Indeed use the strengthened observation on the other block
\(Y\) with its own attachment \(t_Y\) toward \(X\).
The component of \(B-t_Y\) containing \(Y-t_Y\) lies in
the branch at \(t\) toward \(Y\), also when \(t=t_Y\). Mark all sites of \(X\)
with any projected contact on either rail. This includes
its bivalents. There is another marked site since \(t\)
alone cannot separate \(X-t\) from the rails in a
3-connected host. By the [movable marked step](movable_marks.md)
there are two paths in \(X\) of length difference one
or two from \(t\) to some other marked site. This uses
only the no-isolated-mark conclusion, also valid on an
exceptional cycle. Take any projected label at this other
site, and a different one of the same rail at \(t\).
The two private approaches extend both paths to give a
linkage step, a contradiction.
