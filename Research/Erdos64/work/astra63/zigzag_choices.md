# Independent choices with growing traversal costs

This gives a sufficient test for a route starting deep in
nested parallel alternatives and progressing outwards.
It permits the passages giving the changes to be much
longer than the short ways out.

**Lemma.** Fix a positive integer \(C\). Suppose a simple
path is formed by independent consecutive passages, with
the following options at position \(i=1,\ldots,k\).

* A short passage of length \(s_i\le C\).
* Two passages of lengths \(a_i,a_i+h_i\), where
  \(a_i\le Ci\) and \(1\le h_i\le C\).
* A passage of length \(b_i\le a_i+C\) carrying an arm
  to a common apex off the path, of power cost \(c_i\le C\)
  with \(2^{\nu_2(h_i)}\mid 2c_i\).

Every passage has positive length. Replace \(s_i\) by the
shortest of the listed options if needed. All choices
can be concatenated, and the arms at distinct positions
are disjoint except at the apex when their bases are
distinct and separated by an intervening passage. It
suffices that each arm misses the concatenated path except
at its base, including when other options are chosen
elsewhere. For all sufficiently large \(k\), these data
force a physical dyadic cycle. In particular neither
the mean cost of the change-bearing passages nor their
maximum need be uniformly bounded.

## A reference path and the bounded-mean case

Fix the options in advance. For each type \((h,c)\)
separately, use the arm passage on its odd occurrences
and the \(a_i\) passage on its even occurrences. Call
these respectively anchors and switches. Write \(r_i\)
for this chosen reference length. The coordinate of
an anchor is the position of its arm base on the
reference path starting at zero. Color it by its type
and its coordinate modulo \(h\). There are at most
\(C^3\) colors.

Suppose we have lists of unbounded length with no
dyadic cycle. In **any** contiguous intervals of
indices with lengths tending to infinity the mean of
the \(r_i\) must tend to infinity. Otherwise restrict
to intervals of bounded mean. At least half their
indices apart from an additive constant depending on
\(C\) are anchors. Take a color of positive density.
The retained coordinates, translated to start at
zero, have positive density in their integer span,
and consecutive retained anchors have a switch of
their type strictly between them. For retained
coordinates \(F_j<F_l\) the two arms close simple
cycles of every length
\[
                F_l-F_j+2c+hu,\qquad 0\le u\le l-j.
\]
Thus the [integer selection lemma](discrete_scales.md#integer-selection-lemma)
gives a contradiction. Indeed there are arbitrarily
large dyadics equal to \(2c\) modulo \(h\), since
\(2c\) is a power divisible by the two-part of \(h\).
Moreover all sufficiently large positive real intervals
\([x,\Lambda x]\) contain such a dyadic, with a common
constant \(\Lambda>1\) for our finite set of types,
by periodicity modulo the odd part of \(h\).

## Endpoints, a seed and large optional increments

Choose a fixed \(\delta>0\) small enough that in every
sufficiently large window \([m,2m)\) of indices some
color occurs at least \(2\delta m\) times. Such a
window has at least \(\delta m\) switches of this type,
by alternation. Fix \(0<\epsilon<1/(4\Lambda)\).
Choose an integer \(B>2\) so large that
\[
                         4C^2/B<\epsilon\delta/2.
\]
Take \(3C^3+1\) windows \([m,2m)\), starting at
\(m=\lfloor\sqrt{k}\rfloor\) and multiplying \(m\) by
\(B\) each time. They all fit for large \(k\).
Four windows have the same selected color. Write
\(m_1,\ldots,m_4\) for their starting indices in
increasing order and \(n=m_3\). All four starts are
bounded above and below by positive constant multiples
of \(n\), and \(m_2\le n/B\).

Take one anchor in the first and one in the fourth
of these windows, both of the selected color. Closing
the reference segment by their arms gives length
\(T\equiv 2c\bmod h\). Here \(T/n\to\infty\) by
the second window alone. Each individual reference
length between the anchors, including either anchor,
is \(O(n)\) since \(r_i\le Ci+C\). Hence the two
end contributions are \(O(n)\).

In the third window use the \(\lfloor\epsilon t\rfloor\)
cheapest of its \(t\ge\delta n\) switches of this type
as a seed. The total reference cost reserved is at
most \(\epsilon T\). They allow increases in steps of
\(h\) from zero to
\[
              W=h\lfloor\epsilon t\rfloor
                       \ \ge\ \epsilon\delta n/2 .
\]
At every other position strictly between the anchors
we can instead save \(r_i-s_i\ge0\). Group the
positions of the second window by this saving
modulo \(h\), taking batches of exactly \(h\) in
each class. Leave fewer than \(h^2\) positions
unbatched. Do the same separately with all the
other unreserved interior positions.

Each batch gives an optional saving divisible by
\(h\). In the second window it is at most
\(4C^2 m_2<W\), so it extends the covered progression
downwards by the whole saving. These batches save
a total \(\omega(n)\) because the mean in the
second window diverges, the short options cost
\(O(n)\) altogether and omissions cost \(O(n)\).
Now all other batch savings are \(O(n)\) each,
so each in turn extends the progression downwards
by its full amount. The resulting cycles attain
every integer of residue \(2c\bmod h\) from a
positive lower endpoint at most
\(\epsilon T+O(n)\) up to \(T+W\). This includes
a dyadic for sufficiently large \(n\), by applying
the \(\Lambda\) property starting at \(T/\Lambda\).
This proves the lemma.

## An application to nested parallel nodes

Here is a graph condition under which the test applies
even though the original terminal path cannot use two
parallel alternatives at once. Use the setting of
[large congruent pieces](large_congruent.md). Consider
a nested sequence of parallel nodes, read **from inside
out**. At each level call the alternative containing
the preceding node the central branch, the other
one the side branch. Suppose that at each step one
can connect the preceding two poles to the current
two poles by disjoint strands in the central branch,
off the preceding subpiece except at the two starts,
of uniformly bounded lengths. Require positive lengths
on the strands, as holds when the preceding poles are
strictly internal. At the innermost level start at an
arbitrary pole and ignore its central branch.

At each level \(j\) assume the side branch admits
a full passage through a minimal varying piece of
length at most \(C_0 j\) **for the entire passage**,
with \(C_0\) fixed. Then there are only boundedly
many levels, in terms of these bounds and the
decorated leaf bound. The minimal varying pieces
have bounded decorated order by the
[prefix argument](prefix_changes.md). Each has an
increment \(h\) and an arm cost \(c\) as in the lemma
by the [variable-slot argument](nonbare_path.md#what-a-varying-slot-must-offer).
The required internal bivalent exists there by
the [pole test](large_congruent.md#degrees-and-the-short-diameter-test).
Varying the one traversed leaf while keeping the rest
of the passage fixed changes total length by at most
a constant. The arm is still private, even if its
base is a leaf pole, since both leaf poles are
visited and the arm must avoid the rest of that passage.

Use consecutive pairs of levels. At the first level
arrive at the pole on the current rail. Either stay
on that rail and take just the outward strand, or
cross via the first side branch, use the opposite
outward strand, and cross back through the second
side branch. Both ways end at the same pole of the
second level. Use a fixed outward strand from there
to the next pair. The initial and final partial steps
can be omitted if necessary. These are independent
choices on a simple path, since the side branches
at separate levels have private interiors and
the strands join strictly nested pairs. The segments
through a minimal varying piece of the first crossing
supply the variable and arm options, keeping the
second crossing fixed. The short option costs only
a bounded amount, and the long options in pair \(i\)
cost \(O(i)\). The lemma applies.

For instance this excludes arbitrarily deep complete
binary compositions using unit strands on both sides
and uniformly bounded varying slots at **all** leaves,
even without agreements of the exact lengths between
siblings. Following a deepest leaf, at the \(j\)-th
level up the sibling can reach one of its own varying
leaves and traverse it using at most \(2j\) extra
edges from the strands. A minimal varying subpiece
inside the leaf can be prescribed. The same reasoning
works for unequal depths and uniformly bounded strand
lengths. This example requires genuine varying leaves.
A bare bypass or an arbitrarily long route to a first
usable change need not give the short and variable
options required in the lemma.

## An unbounded number of changes on a full terminal path

**Theorem.** In the setting of
[large congruent pieces](large_congruent.md), as the order of a
piece tends to infinity, the maximum number of distinct
minimal varying pieces traversed completely on **one simple
terminal path** tends to infinity. In particular, regardless of
the starting pole and with both poles prescribed, arbitrarily
many changes of a common bounded positive size are independently
available. This strengthens the
[prefix conclusion](prefix_changes.md). The apex cycles used
to prove the theorem need not follow such a terminal path.

Use all the bounds in the large-piece argument. In particular
there is a common bound on orders of exact pieces and on the
orders of minimal varying pieces including the internal groups.
The one-node bound with a single hole works also **with two
holes**. In a series node there are at most three intervening
runs of bounded children. In a rigid node each band loses at
most two internal links, so has at most three connected
components remaining and four additional exceptional
incidences. The nonbare path bound and size-from-path-length
test apply just as there. A hole in a seam affects at most
two adjacent bands, so an unbounded number of bands still
gives arbitrarily long runs free of holes and of the two
ends, contrary to the diameter bound.

### The branching nodes at a fixed count

Let \(m(X)\) be the maximum number in the statement. This
count is monotone under passage to ancestors, by extending
a terminal path via a skeleton circuit at each step.
If the claim fails take the least integer \(a\) for
which \(m\le a\) allows unbounded order. Then \(a\ge1\)
since every varying piece can use one of its minimal
varying descendants. There is a fixed bound \(H\) on
orders with \(m<a\) and on exact orders. In a tree rooted
at a piece with \(m\le a\), call pieces above order \(H\)
large. They form a rooted subtree, all varying with
count \(a\).

A node cannot have two large children on any one open
skeleton route. Otherwise one could take both maximizing
passages, giving count at least \(2a\). A series node
therefore has at most one large child. Parallel nodes
are binary. In a rigid node write \(e=xy\) for the
parent edge. With two large child links \(f,g\) we have
a three-edge cut \(\{e,f,g\}\). Indeed if the three
edges have no common vertex this is the
[three-edge criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports).
If all meet at a vertex it is an original pole of
degree exactly three in the capped skeleton, since
the degree after opening is at most two. Thus the
three edges isolate that vertex. There cannot be a
third large child link \(g'\), since the symmetric
difference of the two cut sets would be a two-edge
cut. This argument concerns the original skeleton,
before expansion.

Call nodes with two large children branching. Between
branching nodes there are boundedly many unary nodes
by the [run bound](large_congruent.md#runs-and-branching).
All these nodes have bounded size outside their at most
two large links by the one-node bound. The bottoms of
the large subtree have bounded expanded size. Hence
there must be root-to-bottom chains with arbitrarily
many branching nodes. Indeed bounded branching depth
would bound the size of the binary subtree and then
the expanded order.

Select such a chain maximizing the number of branching
nodes in its tree. Read it upwards and number the
branching nodes \(1,\ldots,l\). At each such node call
the large child on the chain the continuing link \(f\)
and the other child the sibling \(g\). Within the
sibling at level \(j\) there is a full passage of length
\(O(j)\) through a minimal varying piece. To see this,
follow any descending line of large children there to
a bottom. The number of further branching nodes is
at most \(j-1\) by maximality, and all intervening
runs have bounded length. In the bounded bottom use
a terminal path through a minimal varying descendant.
Extend upwards through a skeleton circuit containing
the parent edge and the chosen large child link. At
every step this circuit avoids any other large child
link, so expansion adds bounded length only. This
proves the cost estimate. The bounded increment and
arm options within the traversed minimal varying
piece increase the cost by at most a bounded amount.

### Two choices for changing sides

Here are details ensuring that the cost estimate
can be used on a single simple path. At a branching
node label the two ends \(p,q\) of the continuing
link as inputs, and the outer poles \(x,y\) as
outputs. There is a matching of inputs to outputs
with disjoint short strands outside the continuing
link and the sibling. A strand can be trivial. From
either input there is also a passage to the **other**
output, using the whole sibling and otherwise just
bounded length outside both links. Only one input
is used at a time.

* In a parallel node \(p=x,\ q=y\). The matching is
  trivial and the switch is exactly the sibling.
* In a proper three-edge cut there are two 2-connected
  shores, with distinct ends \(x,p,u\) in one and
  \(y,q,v\) in the other, where \(g=uv\).
  This follows by contracting the opposite shore
  and deleting the new vertex as in
  [the band proof](clean_strands.md#decomposition-and-clean-pieces).
  Use \(p\) to \(x\) and \(q\) to \(y\) on their
  own shores. To switch from \(p\), go to \(u\)
  avoiding \(x\), cross the sibling to \(v\), and
  go to \(y\) avoiding \(q\). The reverse choice
  of sides uses the symmetric prescription.
* If the cut isolates \(x=p\), the other shore is
  the 2-connected capped skeleton minus \(x\),
  with three distinct sites \(y,q,v\), where
  \(g=xv\). The short strands are trivial at \(x\)
  and from \(q\) to \(y\) inside this shore. From
  \(p=x\) switch via the sibling to \(v\), then
  to \(y\) avoiding \(q\). From \(q\) go to \(v\)
  avoiding \(y\), then cross to \(x\). Isolation
  of \(y\) is symmetric.

Every nontrivial shore path here uses only bounded
links in a bounded skeleton. At an intervening unary
node use just the short matching, given by deleting
the parent and continuing edges from a circuit through
both, and expanding the other links. Thus we can
propagate side labels upwards so short steps preserve
side, and each sibling traversal changes side.

For precision, the poles of two distinct branching
nodes on the same chain are disjoint. A persisting
pole has degree at least two at the inner nonseries
node and gains another incidence at the outer one,
contrary to the pole bound. Begin a step at an
output pole of the preceding branching node. Follow
one matching strand through the intervening unary
nodes to an input of the current branching node.
This approach avoids the opposite input and meets
the previous piece only at the chosen start, since
the two strands are disjoint and all intervening
pieces are nested with private interiors. If an
input coincides with an output of the current
branching node it cannot already have been visited
inside the preceding branching piece, by disjointness
of their pole pairs. Thus a switch may use the
opposite input when it is the target output of
the switch, including in the parallel case. If an
opposite input could already have been visited,
the shore prescriptions avoid it. No other sites
of the continuing link are used. The step has
positive length because the two branching pole
pairs are disjoint. These observations prove
simplicity inductively, including when the path
through a parallel node visits both its output
poles. The next step starts at the final one
and otherwise stays outside that whole piece.

### The contradiction

Start at an output pole of branching node one.
Pair the ensuing steps as \(2,3\), then \(4,5\),
and so on. In each pair stay on the same side
twice for the short choice, or change sides twice
for the other choices. This leaves both endpoints
of the pair unchanged. The short choice has bounded
length and the passage changing sides twice in
pair \(i\) costs \(O(i)\), using the sibling
estimates above. In the first sibling of each
pair use the bounded minimal varying piece for
its increment and arm options, exactly as in
the application to parallel nodes. Its private
arm avoids all the rest of the chosen path.
The pair choices are independent by the preceding
construction. The lemma therefore bounds \(l\),
the desired contradiction.
