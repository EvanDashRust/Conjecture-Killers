# Bounded blocks after a label deletion give bounded local reductions

31 December 2026 UTC. Written proof. The inputs on exact cells
are the elementary finite parts of [constant turns](exact_line.md)
and [variable turns](variable_core.md). The proof supplies the
specific local comparisons they use, either as actual dyadics in
test graphs or as bounded reductions. It does not assume any
statement of Erdős–Gyárfás at smaller orders.

## 1. A linear charge with an explicit bound on the witness order

Fix \(B\ge3\) and put
\[
                          K=20(B+1)^2.
\]
In a finite simple 3-connected dyadic-free graph \(H\) delete any
nonempty set \(Y\), obtaining \(F=H-Y\). Suppose every nonbridge
block of F has order at most B. Disconnected F is allowed, as are
cut vertices, isolated sites and arbitrary degrees.

Use the following operations on **connected** physical subgraphs
of F of order at most K.

1. Join any selection of sites having a neighbor in Y to one
   common site, either fresh or already present. The selection
   may be empty.
2. For a connected set \(W\) with at most one outside neighbor
   in F, keep all edges of H meeting W and identify all exterior
   sites to one fresh vertex. The footprint is W alone.

Require simplicity, retaining each requested incidence without
duplicates. Count an operation as successful if its graph has
minimum degree at least two, at most one bivalent, and no dyadic
cycle. A success gives a literal minimum-degree-three example
on at most \(2(K+1)\) sites by identifying the sole bivalent in
two copies when necessary. All cycles of that identification
lie in a single copy. Count by s the maximum number of successful
operations on disjoint footprints, with no prohibition on
repeated exterior labels.

Then
\[
                             |H|\le C_B(|Y|+s).                \tag{1}
\]
The main gain over a general bounded-witness compactness
alternative is the **quadratic bound on the physical footprint**
with label choices confined as above, also when many vertices
lie on internal nonbridge blocks of the deletion. Compare
[vertex rank](vertex_rank.md). The constants in (1) itself
are unevaluated. The proof gives a finite terminating search
for the strip cutoff. This result and the separate
[three-pole reduction](two_hub_trees.md) have different
conclusions. A one-bivalent output is not claimed 3-connected.

## 2. Fixed-length cleaning and anchors

We will use an integer cutoff L depending only on B, large
enough to test every dyadic length that could occur in a
subgraph of order \(2K+2\). One further requirement on L
comes from §5. For each dyadic \(2\le D\le L\) take a maximal
collection of D-edge paths between distinct labels in Y with
pairwise disjoint interiors outside Y. The projection on Y is
simple by the \(2D\)-cycle test, and dyadic-free by lifting with
multiplier D. It has \(O(|Y|)\) edges by
[Liu and Montgomery](https://arxiv.org/abs/2010.15802).
Let S be the union of the interiors, of size \(O_L(|Y|)\).

Call each site of F adjacent to Y marked. Away from S no site
has more than one such adjacency. Any simple path of length
\(D-2\) between **distinct** marks avoiding S, \(4\le D\le L\)
dyadic, is impossible. Adding its actual incidences gives a
forbidden cycle or a missed member of the packing. Thus for
tests up to L we may join marks off S to one fresh apex. This
is a finite price restriction, not a simultaneous identification
in the original graph.

Anchor S and all vertices in the chosen s footprints. Denote
these original anchors by A. At most \(O_B(|Y|+s)\) vertices
are anchored once L has been fixed. No further success is
possible on a disjoint footprint. In particular every site
outside A has degree at least two in F, and every such bivalent
is marked.

Represent each nonbridge block by a center joined to its
physical vertices and leave bridges as ordinary edges. This
is the block incidence forest. A direction at a physical vertex
\(v\) is a component after deleting \(v\) in this forest. The
physical sites of a direction form a connected set in F with
only \(v\) as outside neighbor there. A direction with no
anchor and of physical order at most K supplies a power-cost
path from \(v\) to a label, with all interior sites inside the
direction. This includes the case \(v\in A\). Indeed try
operation 2. A duplicate must involve \(v\), giving a two-edge
path. In a simple identification all degrees are at least
three by the original degrees and 3-edge-connectivity.
A dyadic then opens to a path between \(v\) and a label,
since the two-label and internal tests already hold. The
interior avoids S. Its order bounds the cost by \(K+1\).

## 3. How much can hang off the connecting forest?

Root any component of the incidence forest at a physical site.
Whenever a child direction of a nonroot vertex \(v\) and \(v\)
itself avoid A, that direction has the following restricted
shape.

* It is an end block off \(v\), or a single bridge from \(v\)
  to the joint of an end block.
* Its open part, excluding \(v\), has exactly two marked sites.

Here is the induction. Any descendant direction has at least
two marked sites when it avoids A. Indeed after deleting its
joint there must be at least two additional distinct contacts
in Y by 3-connectivity, since the root survives beyond the
joint. Different such contacts cannot be at the same site by
the test at two. A direction of bounded order, with its joint
outside A, cannot have three marks. Retain it with its joint
and add the common apex at all its interior marks. The apex
has degree at least three, all interior stars are full, and
the joint alone may be deficient. If the joint is a leaf,
omit it, leaving at most one bivalent. This is a success
by operation 1 whenever the footprint has order at most K.

Assume the shapes proved farther down. At every physical child
site \(w\) in the first block, counting a bridge as a block,
there is at most one further child direction. Indeed two
would each have order at most B and carry two marks, so the
same test with their union and joint \(w\) gives a success.
This uses at most \(2B+1\) physical sites, with \(w\) of
degree at least two. Thus the whole proposed direction, now
including the parent joint, has order at most \(B(B+1)\).
The mark count must be exactly two in the open part. If
the first block is a bridge, its far site cannot be a leaf
of F because of the degree condition. It has one child
direction. Two successive bridges would give another mark
at the intervening bivalent, impossible. This proves the
bridge case. For a nonbridge first block, a further direction
at \(w\) would account for both marks. All other first-block
sites except \(v,w\) would therefore be unmarked, with no
other incidence off the block. Deleting \(v,w\) would trap a
nonempty set, impossible. This proves the induction, including
the terminal nonbridge base. The union argument also shows
that an unanchored physical vertex with a surviving root
outside it has at most one anchor-free child direction.

At the root itself any anchor-free child direction has
bounded order at most \(M=B(B+1)\) by this same count at
the next physical sites. If a component has no anchor, the
power paths for all root directions have distinct costs,
since equal costs close at twice that power by §2. Thus there
are at most \(M+1\) directions. To avoid an order \(M^2\)
charge in the witness size, observe instead that when there
are at least two such directions each has at least two marks,
by the presence of another physical site beyond the joint.
The union of two and their joint therefore gives a success
on at most \(2M+1\) sites. With at most one such direction the
whole component has order at most \(M+1\), and operation 2
on that component gives a success, using its actual boundary
to Y. A component of one vertex outside A is impossible by
the degree condition. Consequently every component has an
anchor.

In each component choose the root at an anchor and retain
the minimal subtree spanning all anchors. Its leaves and
branching vertices number \(O(|A|)\), counting also isolated
anchors. Only long unary runs need a bound. At an anchor all
discarded directions have physical order at most M. In the
proof of that bound at the next site, the original root can
serve as the surviving vertex beyond the joint, including
when that root was itself the anchor in question. For each
direction take its power path rooted at the anchor. At each
of the at most \(M+1\) prices all these paths together have
disjoint interiors outside \(A\cup Y\). Project on \(A\cup Y\)
as in §2 to charge \(O_B(|A|+|Y|)\) such directions in total.
This step does not bound the degree of an anchor. At all other
retained physical sites at most one discarded direction occurs
and is short. At each retained center all off-subtree corners
are unanchored. They have at most one further child direction,
of order at most B. Accordingly each retained center costs at
most \(B(B+1)\) additional physical sites.

## 4. Finite local data on an unanchored run

A long unary run between anchors or branching vertices, after
trimming the first and last few vertices, consists of bridges
and nonbridge blocks with two successive joints \(u,v\).
Each block and each attached finite group inside the run is
free of A. Keep every group at internal sites and at the
left joint of the step. A group at a site consists of the site
and its one possible discarded direction. This entire letter
has physical order at most \(M+1\). Record all direct marks.
The omitted right-joint group is supplied at the next letter.
Successive letters meet just at that joint.

Here are the local properties used on this finite alphabet.
Every nonterminal bivalent of a block has an arm of power
cost from its group to the apex. The same is true of a joint
between bridges. Use the direct edge when marked, otherwise
use the power path of §2. These are private outside their
bases and the common apex. The proof only tests arms inside
the recorded groups. Their prices are bounded in terms of B.

Also require both of the following comparisons on any exact
parallel part within a block, as defined in
[parallel parts](exact_line.md#parallel-parts-and-the-unused-branch).
It suffices to consider parts whose internal vertices have no
other incidences within the block and do not include a core
joint. Their alternatives have equal physical length, at
least three by simplicity and square exclusion. Each branch
has at least two internal bivalents of the block, by induction
through its smaller series and parallel operations.

* Keep the parallel part, all groups at its internal sites
  and a fresh apex joined at all their marks. Both poles have
  degree at least two. Every other site is full, including
  the apex because it receives at least four marks. If one
  pole has degree at least three, this is a forbidden further
  success of operation 1. Thus both pole degrees within the
  part are two, and each alternative starts and finishes with
  a single incidence there.
* An unused branch of such a part gives an arm at one pole
  avoiding the other. Delete the other pole and fuse the first
  with an apex carrying its internal groups' marks. If a
  duplicate occurs use the two-edge arm. Otherwise all sites
  are full apart from the neighbor of the deleted pole, which
  retains at least two incidences. The fused pole has degree
  at least three since there are at least two marks and one
  incidence into the branch. A dyadic must occur or operation 1
  gives a success. It opens between this incidence and a mark
  since a cycle using two mark edges already failed the
  short-apex test. This supplies the power arm in the unused
  alternative. It meets the other alternative only at the
  starting pole. The same reasoning works from either end.

All these footprints fit K. In the second comparison the
physical branch after the far leaf deletion is connected,
since its terminal degree was one. Direct edges to the
formal apex are only used in the finite prices of §2.

## 5. A finite cutoff for the runs

Consider all abstract finite words of the letters of §4,
imposing the listed local properties at every applicable
position, including at the two-letter junctions. The graphs
of the letters are the actual graphs on their recorded sites
before adding the apex, with the indicated group structure.
Use the full-star and direct-mark degree rules at all sites
other than the two extreme joints. Reject any word having a
dyadic even after adjoining a common apex to its marks.
All these checks for a fixed length are finite, including
the comparisons on all exact parallel pieces inside a letter.
The language is closed under taking contiguous subwords
with the indicated boundary convention.

There is an upper bound on word length. Otherwise diagonal
extraction gives a two-sided infinite word all of whose
finite sections pass the tests. Pass to a minimal nonempty
closed shift-invariant subsystem. Existence follows by
compactness, intersecting chains of nonempty closed invariant
sets. Every occurring word then recurs with bounded gaps,
since the shifts of its cylinder form an open cover. No
random-root assumption is required here.

Use shortest durations per letter and take the gcd \(g\) of
all simple through-length differences at one letter over
the occurring types. If \(g>0\), extend the shift by a residue
modulo \(g\), adding the shortest duration on a shift, and
again take a minimal subsystem. Its projection is the previous
minimal subsystem. For any witnessed path at one letter,
at two positions \(i,j\) in it allow arms of respective costs
\(c,d\) within that letter and its groups, touching the path
only at their bases. The same arm can be used twice at the
same position in this statement. Then
\[
                     c+d+j-i\pmod g
\]
cannot be represented by arbitrarily large dyadics. Indeed
use that letter again with the same accumulated residue.
The baseline from the first arm through the intervening
shortest turns to the second arm has the stated residue.
It tends to infinity with bounded successive gaps, using
bounded recurrence of the extended symbol. The intervening
turns supply all large multiples of \(g\) through a positive
linear threshold. Reserve disjoint bounded-gap occurrences
of each of finitely many increments with that gcd, or use
a positive linear pool of each in every long prefix. The
integer-semigroup argument is given in
[residue recurrence](apex_recurrence.md#repetition-and-independently-available-increments).
The last baseline below a target dyadic minus a fixed
conductor therefore suffices. The resulting paths concatenate
in separate letters, with the arms on two distant copies.

There is at least one arm, since each nonbridge step has
some internal site and cannot have all its internal sites
unmarked with no attached direction, by 3-connectivity.
Require this local condition in the finite test as well.
For such a site the group supplies its power arm and
2-connectivity places it on a through path. With only bridges
use their joints. Thus if \(q\) is the largest power of two
dividing \(g\), every recorded power arm on any through path
costs at most \(q/4\). A higher power cost \(c\) would have
\(2c\equiv 2^j\bmod g\) for arbitrarily large \(j\), by
periodicity on the odd part of \(g\). This excludes \(q<4\).
The finite nonconstant block argument of
[variable turns](variable_core.md#reducing-one-block)
now applies to a letter with a nonconstant menu, its two
joints as the live sites. For \(q=4\) all internal bivalents
are directly marked. For \(q\ge8\) the exact-link count uses
precisely the two local comparisons of §4 and the power arms
bounded by \(q/4\) above. All its ordinary cycles and all the
tests of its power arms occur in this letter with its actual
groups. This gives the same contradiction.

If \(g=0\), every nonbridge step is an exact cell. In a
half-open traversal of length d the count in
[constant turns](exact_line.md#counting-positions) gives at least
\((d+3)/2\) independent arms on distinct positions, using the
left pole of each traversed parallel part. The required powers
in unused alternatives were supplied in §4. Also use every
bridge start preceded by a bridge. On any stretch with \(c\)
nonbridge steps and \(a\) bridges of total combined physical
length \(m\), the total number \(p\) of selected arms satisfies
\[
        2p\ \ge\ m-a+3c+2\max(0,a-c-1)\ \ge\ m+a+c-2 .
\]
Take a fixed dyadic \(D\) larger than twice the largest arm
cost. On the chosen line the coordinates \(i\pm p_i\) for
arms of price \(p_i\) at positions \(i\) are each injective
for a fixed sign. Equality would close a segment to twice
the larger power cost. The plus coordinates and the minus
coordinates translated by D are disjoint, since equality
would join correctly ordered marks to cost D. Their total
number is at most \(m+O_B(1)\), contradicting the last
display on a long stretch.

Consequently exhaustive enumeration by increasing length
reaches a first length \(t(B)\) with no admissible word.
Choose \(L\ge (t(B)+2)(M+2)+2K+2\) at §2. Every actual run of
that many letters off the anchors would have passed, since
the whole copied physical test would use only dyadic lengths
up to L. Hence every unanchored unary run has bounded length.
The retained forest and the discarded directions counted in
§3 now give (1).

The order of choices matters. The single-cell tests and
footprint bound K are fixed before the word cutoff, which
in turn is fixed before the path packing at prices up to L.
No comparison at the much larger word order is used.
