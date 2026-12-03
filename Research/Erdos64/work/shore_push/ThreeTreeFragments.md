# Rooting physical fragments in a width-three completion

For a simple connected graph with minimum degree at least two and at most
two degree-two vertices, its completion adds the edge between its two
degree-two vertices if they exist and are nonadjacent. In all other cases
take the original graph as its completion. Suppose some such graph avoids
all cycles of lengths $4,8,16$ and its completion has treewidth at most three.
Minimize (order, number of edges) in this restricted class. The resulting
graph $H$ has precisely two nonadjacent degree-two sites $s,t$, and
$F=H+st$ is 3-connected.

## Why the separator reductions preserve the width hypothesis

In the zero-defect case delete any edge. Reinstating that edge, if needed
for the new completion, preserves the original width. With one defect,
delete its degree-two vertex. A new completion between its two neighbors
is supported by the removed two-edge path, hence is a minor of the old
completion. With two adjacent defects, delete both. Their deleted
connected set touches all new deficient sites, hence supports any needed
completing edge after pruning. An actual leaf can be pruned by absorbing
it into that connected set.

For a separator $W$, retain a nonempty union $U$ of unmarked components
but omit at least one component $Q$. Assume every component of $F-W$
has a neighbor at each $w\in W$. In the shell of
`UnrestrictedPoleCuts.md`, retain the vertices of $U$ and all
two- or higher-contact sites of $W$. Omit physical $W$–$W$ edges at
this stage. One may also retain endpoints of selected physical edges
inside $W$ and restore all their contacts for the matching test there.
The vertex set $Q$ together with every discarded $W$ site is connected
in $F$. This exterior connected set touches every deficient site:
a retained $w$ touches $Q$, and a newly deficient site in $U$ touches
an omitted $w$. When a deficient leaf is deleted, absorb it into the
exterior; any newly deficient neighbor now touches the enlarged exterior.
Consequently any two remaining distinct deficient sites $p,q$ can be
joined externally, and the comparison component completed by $pq$ has
treewidth at most three as a minor of $F$. Only the physical uncompleted
comparison graph needs to be dyadic-free.

For the first separation of size at most two, choose $W$ of least size.
Every component then contacts every $w$: otherwise its actual set of
neighbors in $W$ is a smaller separator. Thus the deficiency proof gives
3-connectivity by the preceding minor argument. For a three-cut the
all-contact property follows in turn from 3-connectivity. The two-contact
bound, the singleton exception, and the physical $W$–$W$ matching test
therefore apply under the restricted minimum as well.

## The elimination vertex

Complete $F$ on the same vertex set to a 3-tree. Use its smooth clique
tree: bags of size four, with adjacent bags sharing three vertices.
Root it at a bag containing the physical completion edge $st$. A
rooted-tree branch attaches along a three-vertex face. For any connected
vertex set $C$ of $F$, the union $U(C)$ of the bag subtrees of its
vertices is connected. Adjacent vertices have a common edge bag, and
connectedness of $C$ propagates this observation along its paths.

Consider an actual component $C$ below a triple $S=\{a,b,c\}$, with
some omitted vertex on the parent side and a parent bag containing $S$.
Its whole external neighborhood is $S$ by 3-connectivity. The highest
bag $B$ meeting $C$ introduces exactly one vertex $x$ of $C$, since
the parent does not meet $C$. Every $w\in S$ occurs both in the ancestor
separator bag and in a bag containing a physical edge from $w$ to $C$.
Consequently running intersection puts $w$ in $B$. Thus $B=S\cup\{x\}$.
If multiple consecutive bags share the same face, there is no need
to use the very first bag below the original separator.

For each component $Z$ of $C-x$, the subtree $U(Z)$ lies entirely in
one child branch below $B$. It misses $B$, which contained only $x$
from $C$. Every neighbor of $Z$ in $B$ belongs to the three-site
adhesion on that branch. Connectedness of $C$ gives an actual edge
from $Z$ to $x$. All other neighbors of $Z$ outside $Z$ are in $S$.
At least one member of $B$ is outside the adhesion, so the neighborhood
separates $Z$ from a surviving outside vertex. By 3-connectivity it
has three elements, hence consists of $x$ and exactly two of $S$.

Distinct components with the same child face are actual components
after deleting that face in $F$. Their union is a proper unmarked
piece since the fourth vertex of $B$ remains outside. The separator
contact bound applies to this entire union. At most two child components
can occupy that face and, when there are two, each face vertex has
exactly one edge into each component.

At the top, remove the four-vertex root bag. Each nonempty component
then lies in one branch, has its actual neighborhood in that adhesion,
and contacts all three of the adhesion vertices. Each root fragment is
unmarked. Root edges in $H$ are independent physical choices among
the pairs of root vertices, subject to degrees and avoidance; $st$ is
present only in the completion. A fragment grammar must permit empty
faces and multiple actual components on a single face.

The restricted minimization is what permits a class-wide conclusion
from a complete elimination of these fragments. Starting only with a
globally least unrestricted pole of completion width three would give
a statement about that minimizer, without excluding larger width-three
graphs.

## Independent physical check at lengths 4, 8 and 16

The standalone verifier in `work/reviewer/width3_physical_audit.py`
materializes every tested graph from adjacency bitsets. Its signatures
record physical degree at each anchor and simple path lengths up to 16
between the other two anchors, distinguished by use of the given anchor.
To see why one representative per signature suffices, break a nonlocal
simple circuit or a path between bag vertices into maximal consecutive
passages in each child. Two genuinely separate passages in a child
would require four distinct boundary contacts. Consecutive passages
meeting at a third anchor can be regarded as one passage through
that anchor. Equivalently, for a circuit choose a start between
different pieces and view the passages cyclically. The child has only
three anchors. Thus a selected child passage can be replaced by a
same-length path with the same occupancy of the third anchor, preserving
simplicity in both directions. Positive edge lengths make truncation
at 16 exact for the three forbidden lengths.

For each face the verifier independently generates empty bundles, one
oriented child, and unordered pairs of children each with one contact at
every face vertex. It glues their actual graphs on the face and traverses
physical simple paths. Any newly assembled forbidden cycle must contain a
bag vertex because every child already passed this test. The successive
numbers of signatures are $1,2,5,9,13,17,18,18$. The final contact-type
counts for $111,112,122,222$ are $5,6,5,2$. After pruning children that
already contain a forbidden cycle, all 465 root degree completions fail.
Consequently every graph in the stated class has a physical cycle of
length $4,8$ or $16$.
