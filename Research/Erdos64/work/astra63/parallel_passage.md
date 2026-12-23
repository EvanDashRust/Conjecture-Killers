# Using several three-contact pieces in one simple passage

All graphs here are finite simple dyadic-free and have order below
the [one-defect minimum](terminal_comparison.md) N, with infinity
allowed. All paths are simple and lengths count physical edges.

## Two or three pieces at the same labels

Let J be 2-connected. Fix a set Z consisting of distinct s,t and
at most one further site. All sites outside Z have degree at
least three. Suppose there are at least three records as in
[the pair projection](parallel_labels.md), with the **same**
unordered pair of labels \(y,z\), supports \(U_i\cup\{x_i\}\)
off Z and pairwise disjoint, missing both labels. Thus the
contacts from \(U_i\) are \(x_i,y,z\), with one or two edges to
\(x_i\) and one each to y,z. We use no fold assumption here.
A record offers either a passage from \(x_i\) to one label
internally in \(U_i\), or one from y to z within the support,
allowed to use \(x_i\). These passages exist by connectivity.
Only one per record will be used.

There is a simple s,t path using **at least two** of these
records, on which their passages can be chosen independently
with fixed contact pairs. The first and last edges of the
whole path can remain fixed when such changes use the indicated
label edges. One record uses the y,z turn and at least one uses
an x-to-label turn. We prove the claim including when a root is
a label.

Delete all the \(U_i\), leaving their \(x_i\) and the labels.
There are two disjoint paths from s,t to different sites of
\[
                         T=\{x_i:i\}\cup\{y,z\},
\]
stopped at first hits. Indeed use Menger in J, allowing trivial
paths, and trim. Entering any deleted interior requires hitting T
first. Also there is **one** path from s or t with first hit
in \(\{x_i\}\). To see this, suppose no \(x_i\) is reachable
from a surviving root in \(J-\{y,z\}\). Take the union of the
components containing the \(x_i\), with y,z and all incident
edges from that union. This retains the whole of each \(U_i\),
and y,z each have degree at least three. No root lies in the
union. The two labels are high enough even if they are roots.
Only the possible third site of Z can be bivalent, contradicting
N. Any approach avoiding y,z to a first \(x_i\) therefore
supplies the desired one path.

We can keep this \(x_i\) as a hit in a two-path choice.
Split vertices with capacity one, join a source to the two
roots, make the members of T sinks with only a capacity-one
exit each to a common destination, and use unit capacities
on traversal arcs. Augment the given path to value two,
possible by the first linkage. The augmenting path stops on
first reaching the destination, so the used final arc into
it is never cancelled. An integral decomposition after erasing
circulations retains both final arcs.

If the other hit is a label, extend the first hit through
its record to the opposite label. If both hits are x sites,
extend one to y and the other to z through their respective
records. In either case join y to z through any unused
record. The two links have no internal T visits, so even
use of the last record's x is safe. The result is one path,
with all new interiors disjoint. If a root is a label, the
incidence there is the unique edge to the middle record.
Otherwise its first edge is on a fixed link. The same holds
at the other end.

There is a useful strengthening if Z contains only s,t.
Then neither root is a label, since both roots must be bivalent
by N. One can take both hits to be x sites. Otherwise a set
of at most one site v separates the roots from all x sites in
\(J-\{y,z\}\), allowing removal of roots and targets. Take
all components after also deleting v which miss the surviving
roots. Restore the labels and v with all available edges on
this set and the restored vertices. This keeps every record
intact. Indeed any component of a record after the deletions
has no route to a root except possibly through a surviving
x, whose component misses both surviving roots by the cut.
This also covers v in a record or v equal to x. Thus y,z
still have degree at least three and only v can be low.
Omit v if isolated, prune it if a leaf. This gives a prohibited
one-defect graph. Hence even three records give three
simultaneous passages in this case.

## Recursion and exact independent changes

Fix w. Impose the further hypothesis that no connected set
off Z with exactly two outside neighbors has an internal path
longer than w. Then for each fixed \(h\ge1\) and all sufficiently
large J, the s,t lengths contain a run of \(2^h+1\)
**consecutive integers** with first and last edges fixed.
In fact a single route carries \(2^h\) independently selectable
unit changes in separate interior pieces. They are obtained
by binary branching, with no compatibility assumption about
paths selected separately.

Use induction on h, starting at zero with [one spare unit](spare_unit.md)
and no fixed-incidence requirement at zero. Choose W large
enough in [the density theorem for pairs](parallel_labels.md)
that every eligible record has a central block K large enough
for the preceding induction step, and require at least three
records per pair. This is possible by the [central block
construction](low_density.md#the-central-block-of-a-weak-record).
The packing term P in the density theorem vanishes. With
\(|Z|\le3\), a sufficiently large J therefore has the required
pair and records.

Use the passage just proved, and keep two traversed records.
For each of them use its central K with the three sockets as
its new flagged set. The chosen turn prescribes two sockets,
and its price is the price between these sockets plus fixed
spokes and any leads. This includes the y,z turn even when
the x site of that record lies on the passage. The third socket
may be visited. K is 2-connected, and all sites off its flags
keep all J incidences and are outside Z. The two-contact
exclusion is inherited, since every set avoiding those flags
has exactly the same outside neighbors in K and J. Apply the
induction hypothesis to the two separate K's. The contacts of
the two parent passages are fixed and they are independent by
the link construction. All lower-level choices therefore lift
simultaneously. At positive height the end edges are fixed
by the outer links or the unique label edges. This proves
the assertion. Fixing all but any requested number of these
changes also gives shorter runs.

## From a central block to arbitrary terminals in a larger graph

Let X be dyadic-free of order at most N, let \(|X|\to\infty\),
and mark \(o(|X|)\) sites including all low sites. Suppose
two-contact interiors off the marks satisfy the same fixed
path bound w. For arbitrary fixed h the density theorem gives
linearly many disjoint record supports, each with a central
block K large enough for the preceding result. Here K really
is of order **below** N since at least two labels were omitted.
All three pairs of sockets in every such K carry the independent
changes, though they need not fit on the same route. One may
retain a positive fraction with support orders bounded by a
fixed constant, by disjointness.

Allow an ambient 2-connected graph obtained by adding edges
between marked vertices of X, or by giving such new edges
private paths and positive integer costs. Any two fixed
distinct marked sites s,t have a path with \(2^h\) independent
unit changes. To see this work before expanding the new edges.
Take one record. A simple s,t path can be made to cross its
boundary exactly twice and to use just one incidence at x.
Give the graph a bipolar orientation from s to t as in
[the single-branch lift](low_density.md#a-physical-lift-along-blue-branches).
At x use one in-edge and one out-edge on opposite sides
of the boundary. They exist by the nonempty inside and
outside classes, since x has degree at least three and
at most two inside edges. Complete to a directed s,t path.
The endpoints are outside U, and there is only one boundary
edge at each label. Thus the crossing count is positive,
even and at most three. Replace this x-to-label passage
via the central block. Its interior is in U, untouched by
the rest of the path. The terminal incidences stay fixed,
including at a label. The exterior route and expansions of
new edges stay fixed as well. If the new edges are abstract
lengths this conclusion concerns expanded sums and requires
a separate realization to yield physical paths.

These conclusions give no upper bound on the initial price
of the run relative to its width. The hypotheses in this
last application concern X before adding edges. In particular,
no comparison is made on a weighted cycle.
