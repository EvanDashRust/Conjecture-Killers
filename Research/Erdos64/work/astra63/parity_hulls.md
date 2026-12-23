# The last free label and the strict two-side case

Use the hypotheses and fixed-price growth estimate of parity_growth.md,
with no bound on degrees. Assume \(m\ge4,\ |G|\le N\).
Constants in physical_three.md have their written, non-effective scope.
Write \(K\) for the chosen-parity terminal menu size, \(L=1+\lceil
\log_2(m+1)\rceil\), and \(\Phi_e(q)=L^{C/e^2}q^{1+e}\).

## One free label

Let C be a set of path sites. Suppose each full component W under
consideration has exactly one foot \(x\notin C\). Then their union
of feet has size
\[
                    O_e(L|C|+L^2\Phi_e(2K)).                  \tag{1}
\]
Keep one W per distinct x, thus retaining all sites that matter.
W has at least one more foot by the single-neighbor test at N.

Fold the C feet of W to a, retaining x and all edges incident with W,
but no edges inside P. A duplicate edge gives a price-two passage
between distinct C labels. Failing this, a dyadic in the fold must
use a and opens to a power-priced C-to-C passage with different
ends, possibly using x internally. The endpoints must be distinct
since otherwise the cycle is physical. Every such price is \(O(m)\)
by large_odd_ear.md, splitting into at most two proper ears. At a
fixed power the projection to C is simple, since duplicate passages
would give a dyadic. It is dyadic-free because projected dyadics
lift to physical dyadics. Indeed x sites are distinct and outside C,
and the other interiors belong to different W. Thus there are
\(O(|C|)\) passages by N and degeneracy, deleting one vertex first
if the order equals N. Over all powers this costs \(O(L|C|)\).

Otherwise the fold is simple and dyadic-free. It has order below N
since it uses W and two further vertices. The degree of a is one
or two. Otherwise only x could be low, impossible by N after deleting
x if it is a leaf. We claim that for a **single actual label**
\(y\in C\) both parities occur on proper x,y ears with prices within
six of zero or of a power. This is stronger than choosing the parity
before the label is known.

Write p, and possibly q, for the distinct W neighbors of a. If x is
not a leaf, use the fold minus a with terminals x,p and at worst the
one spare q. The parity comparison of terminal_comparison.md gives
both parities within two of zero or a power. Append the edge from p
to its actual C label. If x is a leaf with neighbor t distinct from
the a neighbors, remove x also and use roots t,p, restoring both
end edges. In both cases roots have degree at least two and all
other vertices have degree at least three except the allowed spare.

Finally let x be a leaf with neighbor \(t=p\), naming the neighbors
accordingly. There must be a second neighbor q of a. Otherwise W
has only one possible low vertex p, of degree at least one, contrary
to N after pruning p if a leaf. If p has degree at least two in W
use roots p,q there and restore the edges at x and at the actual
C label of q. If p is a leaf in W, write u for its W neighbor.
Then \(u\ne q\), since otherwise \(W-p\) has only one possible
low vertex q of degree at least one, again impossible. Apply the
comparison on \(W-p\) with roots u,q. Restore the two-edge prefix
and one-edge suffix. This proves the claim in every case.

Choose the required parity for the actual y so the saving is even.
The price is at most m by maximality, hence in a list of \(O(L)\)
values. At fixed price p, neutral records have \(x=y\pm p\),
at most \(2|C|\) choices. For the others use binary bisection of P
and reflect as necessary to have the distinct x's first. At one
depth the nonempty nodes use disjoint intervals and private W,
each has a positive even single saving, and the sum of local even
menu sizes is at most \(2K\). The span count and the middle-retaining
menu count in each node are each at most its menu size. Apply the
fixed-price growth estimate, sum over nodes, depths and prices,
absorbing absolute factors in the constants. This yields (1).

## A strict two-side partition

Suppose the P sites are partitioned into two consecutive intervals
A,B such that **every proper ear joining two sites in one interval
has even saving**. In particular if odd ears exist let l be their
least right end and r their greatest left end. When \(l>r\), take
\(A=[0,r], B=[r+1,m]\). This includes the possible odd ear with
ends r,l. No parity restriction is imposed across the partition.
If there are no odd ears, put all labels in A.

Retain all chords. Choose at most \(m+1\) full components W by
selecting one for each P site incident with at least one full
component. Each chosen W has a representative site x among the
sites selecting it, with distinct representatives. All statements
about volume below concern only these chosen W.

**Hulls.** At every W incidence of a label append a separate leaf
carrying that label. Use the block-vertex incidence tree of W with
these leaves, counting bridges as blocks. The hull of a side with
at least two different labels is the minimal subtree joining its
leaves, expanded by retaining whole blocks. All incident edges
to those labels are included. The part in W is connected, even
if only one neighbor site occurs.

This expanded hull is bipartite, with each leaf colored by the
parity of its P index. Indeed all paths through W between leaves
of different labels have this parity rule by hypothesis. For
leaves of the same label approach such a path from a leaf with a
different label up to first contact and use its two continuations.
Every nonbridge block in the hull lies between two leaves with
distinct entry and exit sites of the block. An odd cycle in the block
would admit disjoint links from these two sites by 2-connectivity,
allowing both parities between the leaves, impossible. Thus the
whole hull is bipartite with the indicated colors, and identifying
the repeated leaves with their actual labels preserves that coloring.

All of W is in the expanded subtree joining all incidence leaves,
by the single-neighbor prohibition from N. This follows directly
by removing branches in the incidence tree outside this subtree,
with all vertices of a retained block included. If all feet belong
to one side, W is therefore covered by that side's hull. If the
two expanded hulls touch, their union covers W. To see the last
statement in terms of the tree, include all vertex nodes of every
expanded block in each subtree, making intersection equivalent to
physical contact. Their connected union contains every leaf.
The intersection of the expanded hulls is connected because it
consists of the common tree portion with common blocks expanded.
Consequently their colorings agree after at most one global flip
on the B side.

When one side has just one label and the other at least two,
set W aside for [the separate singleton proof](parity_singleton.md).
In particular do not infer a single gate when several occurrences
of one label meet the opposite hull. When both sides have just
one label each, use the actual labels as the two gates of trivial
hulls. The whole component with its contact edges is the intervening
piece.

When both sides have at least two labels and the hulls are disjoint,
the intervening graph is a connected two-terminal piece between
the gates u,v in the respective hulls. Each gate is the unique
attaching vertex toward the other side. Indeed take the joining
path of the two subtrees in the incidence tree and expand its
blocks. Every branch away from the two sides would contradict
the single-neighbor prohibition. Thus the intervening graph meets
each hull only at its gate and has the original degrees at all
internal sites. If there are no internal vertices it is a
single edge.

**Volume.** Retain entirely the single-side, touching-hull and
single-edge-middle components. They have total order \(O(m)\).
In fact take their graphs with actual P incidences but no P edges,
partitioning components into the two possibilities for the flip
on B. Each class gives a single bipartite graph with all original
degrees on W, and at most \(m+1\) possible low sites on P. Apply
physical_three.md part 3, as in large_odd_ear.md. Single-side
components can take either available flip. In the single-edge case
the edge fixes the relative flip. No bound on multiplicities of
physical labels was used.

For the remaining components, the sum of the orders of their
nontrivial hulls **inside W** is also \(O(m)\). Apply the same
bipartite estimate to the collected A hulls and separately to the
B hulls with all their actual label incidences. The only additional
possible low sites are the gates, at most one per side per chosen W.
Here selecting just one W per P site is useful.

**Counting exposed middles.** Fix \(T\ge1\). At most \(O(m/T)\)
chosen W have combined hull order in W exceeding T. Otherwise take
the representative x and any label y on the opposite side. Connect
their labels to the two gates inside the respective hulls with
total price at most T, using zero on a trivial side. A simple such
access exists without other labels because each hull inside W is
connected and all leaves are private before reidentification.

A nonbare intervening piece supplies both parities at prices within
five of zero or of a power by the ordinary two-pole comparison.
For clarity, if a gate has degree one remove its edge and move it
inward. The two moved roots are distinct: if two leaf gates have a
common neighbor w then the rest reaches only w, impossible by N,
and w alone cannot have degree three. A leaf gate adjacent directly to
the other gate likewise leaves the nonempty interior behind one vertex.
Distinct roots have degree
at least two and all others at least three, so the comparison in
terminal_comparison.md and the at most two restored edges suffice.
The piece has order below N since at most two actual P labels occur.
Choose the parity making the full x,y saving even. This gives a
proper passage, hence price at most m, in a list of \(O((T+1)L)\)
values. At each fixed price use the common-color growth lemma on
the single split A,B, reflecting if the representative belongs to
B. All representatives are distinct. Neutral answers are harmless
here because there is only one split. The two terms of the weight
are each at most K. Thus the number of chosen W still to be
discarded for nonbare middles is at most
\[
                  O_e(m/T+(T+1)L\Phi_e(2K)).                \tag{2}
\]

In particular if \(K\le m^{1-\eta}\), \(0<\eta<1\), take
\(T=m^{\eta/3},e=\eta/12\). The discarded count is polynomially
sublinear. So is the total count after including nonfull components
if \(z\le m^{1-\delta}\) for fixed positive \(\delta\). By the
grouped assignment lemma of parity_growth.md their union of feet
is \(o(m)\). The retained graph includes P, all chords, and the
retained full W of total order \(O(m)\). Every site in a retained
W still has all incidences. Each interior P site originally of
degree at least three either retains a chord, keeps an assigned
W, or lies among the discarded feet. Hence only \(o(m)\) low sites
remain. Apply the chosen-parity version of local_exact_chain.md
directly with the entire retained graph witnessing (L), or use
the block summation in parity_growth.md. In both cases maximality
of the given parity persists under deletion. The resulting linear
number of lengths of that parity contradicts \(K\le m^{1-\eta}\).
