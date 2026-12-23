# Singleton on one side of a parity split

This repairs the multiple-attachment case in parity_hulls.md. A
single actual label may have several incidences entering different
parts of the opposite hull. Reidentifying all its copies does not
justify a unique gate for their union.

Let G be finite simple dyadic-free of order at most N, the one-defect
minimum. Let P be a longest simple path between distinct specified
terminals of its attainable length parity, of length m. Write K for
the number of distinct lengths of that parity and
\(L=1+\lceil\log_2(m+1)\rceil\). Let A,B be consecutive intervals
of P sites, in that order. Every proper ear between sites of A has
even saving. Here a proper ear has distinct ends on P and no other
P site. A component W off P is full if all its vertices have degree
at least three in G. We consider full W with at least two different
labels in A and just one actual label y in B, and no other feet.
The reflected statement holds too.

Use the common-color estimates of parity_growth.md, the one-free
estimate of parity_hulls.md and the free-label reduction in
parity_reduce.md. We state explicitly which accessible matching input
from parity_virtual.md is needed below. Suppose \(K\le m^{1-\eta}\)
for some fixed \(\eta>0\). Call a count small if it is \(O(m^{1-\delta})\)
for some fixed \(\delta>0\), which may decrease a fixed number of
times during the proof. Polylogarithmic factors do not affect this
convention. Whenever q is small so is
\(\Phi_e(q)=L^{C/e^2}q^{1+e}\) for sufficiently small fixed e.
All applications involve only a bounded number of these losses.

## Separate the actual branches

Form H inside W as the expanded hull of all the A incidences,
attaching separate leaves before taking the block-vertex tree
and then omitting the leaves, as in parity_hulls.md. Thus H is
connected and bipartite, with the A labels restored at their P
colors. Every component U of \(W-V(H)\) has just one neighbor u
in H, by expansion of whole blocks. It has no A contact, so must
see y by the one-neighbor prohibition. The edges touching U give
an ordinary nonbare two-terminal piece between u and y. Take
**any** incidence from y into any such U as an eligible incidence.
Other y incidences, including direct edges into H, are unrestricted.

First retain the W with no such U. Their entire union with P
contacts has order \(O(m)\). Indeed take the graph of those W with
all their P incidences, without P edges. Every W equals its bipartite
H, including all W edges since a missing edge inside a connected
expanded hull would belong to a represented block. Thus every odd
cycle meets P. This remains true across different W, even if many
of them see the same y. The number of disjoint odd cycles is at
most \(m+1\), and the only possibly low vertices are on P. Apply
part 3 of physical_three.md. The fixed-order one-defect tests are
automatic once m exceeds their order. This argument does not split
or copy any physical y.

We will show that the union of feet of the other W is small. These
W can be discarded regardless of their order or multiplicities.

## A matching with another paid A label

Let C be any set of paid P labels. Suppose different W each supply
a free \(x_i\in A\), a free \(y_i\in B\) and another \(c_i\in A\cap C\).
The \(x_i\)'s are distinct and the \(y_i\)'s are distinct. The
\(c_i\)'s may repeat. Then their number is at most
\[
                 O\big(\Phi_e(O(K+|C|))\big).                  \tag{1}
\]
No access condition on the third label is needed.

For each W take any proper \(x_i,y_i\) ear of price \(p_i\).
Separate into its two saving colors. For each color use the
distinct-tips version of the growth lemma on A,B. Its even
middle-retaining menu has size at most K. We bound the length of
a strictly nested sublist by \(O(K+|C|)\). Reindex this sublist
so \(x_i\) increase and \(y_i\) decrease.

Take the closed A intervals \(I_i\) between \(x_i,c_i\), in either
order. Choose an inclusion-minimal subfamily covering their union.
No point lies in three selected intervals. Otherwise either one
is contained in another, or in increasing order of left ends the
right ends also increase and the middle interval lies in the union
of the other two. Thus the selected intervals split into two classes
of pairwise disjoint closed intervals, by greedy coloring in order
of left ends. Keep one class covering at least half the \(x_i\)'s.
It contains at most \(|C|\) intervals by disjointness at the paid
ends.

For each retained interval substitute any proper \(x_i,c_i\)
passage through its own W. These choices are simultaneous, even
in saving and disjoint. The open interiors of the intervals on P
are now unused. In each such interior group the \(x_j\)'s in
consecutive triples, leaving at most two over. The components for
the triples are different from the selected substitutions because
no retained base endpoint is in an open interior. For any pair
\(j<k\) in one triple one can replace the B section between
\(y_k<y_j\) by the two corresponding ears and the skipped A
section between \(x_j<x_k\). The price change is
\[
      D(j,k)=p_j+p_k+(x_k-x_j)-(y_j-y_k).
\]
It is even by the common color. In a triple \(j<k<l\),
\[
      D(j,l)=D(j,k)+D(k,l)-2p_k ,
\]
so at least one of the three changes is nonzero. Choose one per
triple. These are independent optional changes since the B
intervals are disjoint by nesting, the A segments are disjoint
inside skipped sections, and all exterior components are private.
Thus the integer sumset inequality gives at least one plus the
number of triples distinct physical terminal lengths of the
required parity. Signs of the changes need not agree. Counting
the unused endpoints and leftovers costs at most \(3|C|\) more
sites, since paid endpoints are not x's. This bounds the nested
list and proves (1).

## Matching the free sets

Use the first greedy matching of parity_reduce.md over all the
components still under consideration, initially with all labels
free. The argument is just the site-disjoint tripod estimate and
does not use a third-group hypothesis. It discards a small number
of W, whose combined feet are small by the grouped estimate, and
marks their displayed labels. Every surviving W has at most four
free labels by the exact-pair test at the first split. We may
alternatively start with an already small C.

In a round choose a maximal collection of different surviving W
with at least two free labels whose entire free sets are disjoint,
keeping C fixed. We bound the number selected. If y is free and
there is a paid A label, use (1) since at least one A label is
free. In all other cases at least two A labels are free. Write X
for the set of free A labels in each such W.

The only additional matching input needed is that the following
system has small size.

* In different W take pairwise site-disjoint pairs of free A sites
  \(x,x'\) and a simple proper passage Q between them, with an
  internal site v. From v there is an exit to the sole B site y
  inside W, disjoint from Q except for v and meeting P only at y.
  Its price is within six of zero or a power and is \(O(m)\).
  Its parity may be prescribed to make the two continuations from
  \(x,x'\) to y both even in saving. The y sites may repeat.
  We can require \(|x-x'|\ge\operatorname{diam}(X)/3\).
  No nonneutrality of Q is assumed.

This is parity_virtual.md with I=A, J=B. Indeed Q has even
saving by the A-side hypothesis. The exit has price in a common
list of size O(L), and the continuation of even saving needs no
odd anchor. The bound is \(O_\eta(m^{1-\eta/2})\). Here is how
to supply those records.

If y is free and there is no paid A label, then X contains all
the A labels. Take an eligible incidence and its component U
outside H, with gate v. The ordinary nonbare v,y piece supplies
both parities at the stated short-list prices by the two-pole
argument of parity_hulls.md, trimming any leaf ends. There is
no need to stay with a particular last incidence when choosing
the parity.

If y is paid, fold all the C labels present in W, keeping the
free sites separate and just the edges incident with W. As in
parity_reduce.md, a duplicate edge or a dyadic in this fold
gives a power passage between distinct C sites. It may use any
of the at most four free labels. The price is \(O(m)\) by
large_odd_ear.md after splitting at these visits, and each
fixed-price projection on C is simple dyadic-free by disjointness
of the entire free sets. This costs \(O(L|C|)\) selected W.
Use only the remaining simple dyadic-free folds.

Take the expanded X hull \(H'\subset H\). The W neighbor p of
the chosen eligible y incidence lies outside H, hence outside
\(H'\). Its component V off \(H'\) attaches at a single site v
of \(H'\). It has no free contacts. Its edges with v and its paid
contacts folded to an apex form a simple dyadic-free subgraph of
the tested fold. This graph is strictly smaller than N since only
one additional site beyond W is needed. The apex has at most two
neighbors, by retaining v and pruning it if it is a leaf.
Use the specified-incidence argument of parity_reduce.md for p.
It gives **both** parities within six of zero or a power, except
possibly when v is a leaf at p in this pendant test. Indeed after
deleting the apex the parity comparison applies with p a root
and the other apex neighbor at worst a spare. If v was a leaf
at a different site, trim v first, and apply the extra pruning
of parity_hulls.md when that site was the other apex neighbor.

In the exceptional case V sees no A label. Otherwise a path
from a free A leaf through \(H'\) to v, through vp, and within V
to such a paid A incidence puts p on an A-to-A leaf path in the
full H, a contradiction. Thus V has y as its only other exterior
label. It is itself an ordinary nonbare v,y piece, so use both
parities from that comparison, allowing a different last edge.
This is where the eligibility of an incidence outside the **full**
A hull, rather than just the current free hull, matters.

In either case partition X at its largest consecutive gap. A
proper passage Q between the two parts through v exists by the
expanded-hull argument of parity_reduce.md. In detail v lies on
a passage between two incidence leaves, possibly of one label.
If these are in the same part, approach from an opposite leaf to
first contact inside the hull and continue in the direction through
v. Removing the leaf copies gives a physical proper passage of
the asserted separation. The chosen exit misses Q off v. Since
Q has even saving by the side hypothesis, the exit parity making
one continuation even makes the other even too. They are proper,
so both prices are at most m and the exit has the required size.
This verifies the matching input at the graph level.

It follows that the selected W are small in number. Mark their
entire free sets. Each unselected W with at least two free labels
loses at least one by maximality. Three rounds reduce the maximum
from four to one. The one-free-label argument of parity_hulls.md
then pays the remaining labels, and the grouped bound pays the
initial discarded components. This proves the required small
union of feet. No bound on the total number of gates was used.
