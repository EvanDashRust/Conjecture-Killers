# Reducing free labels to matched accessible pairs

Use parity_hulls.md. Write \(L_0=[0,l), M_0=[l,r], R_0=(r,m]\)
with \(l\le r\), and let \(K\) denote the prescribed-parity menu
size, \(L=1+\lceil\log_2(m+1)\rceil\). Assume a site set C is
already marked, and each remaining full W with free labels has
all its free labels in \(L_0\) or all in \(R_0\), and has a label
in \(M_0\). A label is free when outside C. For the steps below
it suffices that these assumptions hold whenever there are at
least two free labels. Deal with either outer group separately,
reflecting if necessary. Enlarging C preserves the assumptions.

The only additional input to the final step is the matching bound
for the following **accessible pairs**. Each W offers two free
sites x,y with a proper passage Q and a path to \(z\in M_0\)
from an internal gate u of Q, meeting Q only at u and meeting P
only at z. The exit price is within six of zero or of a power,
and is \(O(m)\). We allow the price two with no parity prescribed.
The W are distinct, the endpoint pairs are mutually site-disjoint,
and the z labels may repeat. Write B for an upper bound for such
a matching, including either exact or nonexact Q. The construction
below even gives \(|x-y|\) at least one third of the diameter
of the free set of W. If the bound uses a nonexact passage
through the gate, its application must allow the **chosen** Q
to be exact even if some other x,y passage is nonexact.

## First greedy matching

Use a balanced bisection of the P sites. Over **all** nodes take
a maximal simultaneous collection of records, each using a
distinct W and three free labels, two in one child and one in
the other. Require the two in the same child to have some
proper passage with price different from their separation.
Require all the displayed triples to be pairwise site-disjoint.
Other labels of those W can be anywhere, even outside the node.

This collection has size \(M\le L^{O(1/e^2)}K^{(1+e)^2}\) by
the triple argument (A) of parity_growth.md without the degree
factor. Here are the localization details. At one node J use
only the chosen triples assigned there and their selected three
pairwise passages, one of which witnesses nonneutrality. An
additional unused contact of W cannot interfere with a proper
passage. Let \(K_J\) be the size of the local even menu including
zero. At a common depth the intervals are disjoint and the W
private, so \(\sum (K_J-1)\le K-1\). Also the number of nonempty
nodes is \(O(K)\) since each offers a nonzero signed substitution.
Pair odd substitutions of the same sign if necessary, using
maximality to preclude a negative even saving. No assumption on
the price of any additional passage of W is needed.

Within J write \(x<y<z\) with x in the first child and y,z in the
second, reflecting if necessary. Thin by the three colors. Use
growth on x,y and then on x,z in any nested sublist. In a doubly
nested list y,z decrease together and every y,z passage chosen
is nonneutral. Bisect the second child, assigning each of these
pairs to its first separating node. In one such node the ordinary
two-ear reversal with the first record of the increasing list
gives distinct even savings against the others. At each depth
the sum of local menu sizes over nonempty nodes is \(O(K_J)\)
by the same independent nonzero-substitution argument. Thus
the double list has size \(O(LK_J)\). Applying the strictly
nested-list weight of (4) twice and summing the \(K_J\) gives
the stated M bound.

Mark the three displayed labels of each record, and remove its
W from further treatment. If all feet of the removed W need
to be marked, use the grouped bound on the union of their feet
from parity_growth.md. With \(M\) removed components that bound
costs \(L^{O(1/e'^2)}(K+M)^{1+e'}\), with \(e'\) free to choose.
Alternatively simply count them among discarded components for
the final grouped estimate.

Now at the first separating node of the **remaining free set**
of any other W, all pairs in one child are exact, by maximality
of the matching. Each child has at most two such sites: three
pairwise exact labels cannot occur as pendant leaves of a tree
in W with one edge appended for each, since the middle label
would have to lie on the other two's path. Thus every remaining
W has at most four free labels.

## A round with at most four free labels

Take a maximal collection of different remaining W with at least
two free labels, demanding that their **entire current free sets**
be pairwise disjoint. Freeze C for this round. This stronger
matching condition is important for the projection.

For a selected W fold all its C labels to one vertex, retaining
every free label as a separate vertex, using exactly the edges
incident with W. A duplicate gives a two-edge passage between
distinct C sites. Otherwise a dyadic in the fold must use the
merged vertex and opens to a power-priced passage between two
different C sites, since the cycle would already be physical
if the preimages agreed. It may visit several free labels. It
uses at most four, so splitting there gives at most five proper
ears through full W. The price is \(O(m)\) by large_odd_ear.md.

At each fixed power project one such passage per selected W onto
C. Their interiors are disjoint off C, including *all* visits
to free labels. Parallel edges would produce a physical dyadic,
and any dyadic in the simple projection lifts to a physical one.
The comparison at N therefore bounds this class by \(O(|C|)\)
edges, by 2-degeneracy after deleting one vertex if necessary.
Summing gives \(O(L|C|)\) exceptional selected W in the round.
This projection already covers any duplicate or dyadic arising
*inside a pendant test* below. It does not require disjointness of
the C endpoints.

## A gate for the other selected components

The whole fold is now simple dyadic-free. Attach a separate leaf
for every incidence of a free label to W. Take the expanded block
hull of all those leaves as in parity_hulls.md: the minimal subtree
of the block-vertex incidence tree joining them, including every
vertex and edge of each represented block. Ignore the new leaves
when referring to hull vertices in W. Every such vertex lies on
a simple path between two attached leaves, possibly bearing the
same label. Indeed each represented block is traversed between
two distinct sites, and one can prescribe a visit to any vertex
of that block between the two sites by 2-connectivity, or directly
for a bridge. Every component off the expanded hull in W has only
one attachment to it and sees no free labels.

Choose one incidence of a label \(z\in M_0\). If its W neighbor
u is on the hull, take that incidence as the exit. Otherwise its
component off the hull attaches at a single hull site u. All
exterior contacts of this component are u and sites of C. Folding
the latter, while keeping u separate and only the component's
incident edges, gives a subgraph of the simple dyadic-free fold
already checked. The order of this pendant test is below N,
as it uses a subset of W and one further vertex. Its folded
apex has degree at most two by N, removing u if it is a leaf.
The one-free-label proof of parity_hulls.md with root u gives
an exit to the **specified** incidence of z within six of zero
or a power. In the special case that u is a leaf at the very
neighbor of the requested incidence, take their two-edge path
directly, with parity unspecified. Otherwise choose the desired
neighbor as the terminal after deleting the apex. If the other
apex neighbor coincides with the inward neighbor of a leaf u,
the extra pruning in that proof reaches the desired neighbor.
This accounts for all incidences, including repeated labels.

Partition the distinct free sites at their largest consecutive
gap, at least one third of their diameter. The hull gate u is
on a path between two free leaves. If these are in the same
part, approach that path from a leaf of the opposite part,
through W until first contact, then keep the continuation
containing u. The approach can be taken within the hull.
Thus there is a proper cross-pair passage Q through u with
the stated separation. Its only P visits are its two ends.
The chosen exit is off Q except at u, and has price \(O(m)\)
by adjoining a portion of Q and using large_odd_ear.md.
This proves accessibility with no requirement that the other
free incidences be absent.

## Completing the reduction

The number of selected W this round is at most
\(B+O(L|C|)\). Mark their entire free sets, at cost at most
four times that bound. Every unselected W with at least two
free sites loses at least one free site by maximality, while
the selected ones lose all. Three rounds suffice for the maximum
to drop from four to one. C grows by at most a fixed polynomial
in L times its initial size plus the bounds for the triple and
accessible matchings. All remaining single-free labels are
then covered by (1) of parity_hulls.md.
