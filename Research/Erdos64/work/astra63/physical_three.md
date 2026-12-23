# Bounded physical regions with at most three bivalents

A dyadic is a simple cycle of length \(2^j,\ j\ge2\). All graphs
are simple, paths and cycles simple, and lengths physical.

Call a nonempty finite dyadic-free graph J of minimum degree at
least two a witness for F in either of two cases.

* **Physical.** J has at most three bivalents and is a subgraph of F.
* **One defect.** J has at most one bivalent and becomes a subgraph
  of F on deleting at most one vertex. The deleted site and its
  incidences are arbitrary.

The vertices embedded in F are the support. Only the second
alternative automatically gives a [negative answer](terminal_comparison.md)
to Erdős 64. For instance a triangle is a physical witness.

**Written theorem.** There exist absolute K and C such that

1. If F admits a witness then it admits one of order at most K.
2. A finite dyadic-free graph X with b sites of degree below three
   has \(|X|\le C(b+r)\), where r is the maximum number of
   pairwise disjoint supports in X of such witnesses of order at
   most K.
3. One may replace r by the sum of the maximum number of disjoint
   **odd cycles of length at most K** and the maximum number of
   disjoint supports of the one-defect kind of order at most K.

The constants are unevaluated. In particular for the least
one-defect graph H of order N, if \(N>K\), there are linearly
many disjoint bounded odd cycles, with an additive allowance for
the possible defect. Parts 2 and 3 apply also to regions with
few damaged vertices. The conclusion complements
[bounded two-defect witnesses](bounded_witness.md). Here the
three-defect witnesses require **no added vertex**, and the
alternative with one added vertex is already a counterexample
in the one-defect class.

## The comparison to use

We show that for finite dyadic-free X with Z containing all
sites of degree less than three, if there is **no witness for**
\(X-Z\) **of order strictly below** \(|X|\), then
\[
                      |X|\le C_1(1+|Z|).                      \tag{1}
\]
We prove the same path bound \(m=O(h+|Z|)\) as in
[line closure](line_closure.md) for packings of h paths or a
longest path between fixed ends with \(h=1\). On a contrary
sequence \(m\to\infty\) and \(h+|Z|=o(m)\).
This proof invokes the earlier written arguments. Here are
all the changes to the [scope check](scope_review.md), including
where the former two-defect test after one deletion no longer
follows. No assumption about a sequence of different global
minima is made.

A set off Z with all its neighbors off Z and with at most two
neighbors outside it is impossible when the set and neighbors
have smaller total order. Retain all edges touching the set
and prune vertices of degree at most one. The surviving graph
is nonempty by the forest leaf count. Pruning never increases
the count of sites of degree below three. This gives a
physical witness. The same proof with a single outside
neighbor possibly in Z uses the one-defect test, deleting
that neighbor if it survives. It is unnecessary to claim
anything for two outside neighbors with one of them in Z.

### The fold at a leaf

This is the principal change. In [the joint estimate](r1.md),
put Z into the initial cut. Choose private components and take
their last blocks W, with entrance u as in that proof.
Equally, these may be the last blocks in the
[return core argument](r2.md#the-return-core-and-a-separator-lemma).
Only the final disjoint-link bound is needed. Discard the
cases of two different cut neighbors at one private site at
cost \(O(|C|)\) by price two, where C is the current cut of
order \(o(m)\). A last bridge is now impossible. The sites
of \(W-u\) have all incidences in W or to C. The **entire**
W avoids Z, including u, and intersects the path sites in at
most its entrance.

There must be **at least three different sites** of \(W-u\)
incident to C. Otherwise W itself has minimum degree two
or more and at most three bivalents, namely u and those sites.
Its order is smaller. Now fold all the C contacts of \(W-u\)
to one fresh apex. This is simple after the discards, and
the apex has degree at least three. Only u could be bivalent.
Deleting the apex leaves W. Even with the apex its order is
strictly smaller since the other path sites are absent.
Consequently the fold has a dyadic, necessarily using the apex.
Its opening joins **distinct actual sites** of C since coincidence
would give a physical dyadic. In particular we never need to
assume distinct cut neighbors in advance.

This supplies exactly the power label in the joint estimate.
Use hereditary linear sparsity at every equal price, including
prices with tips in Z. The preliminary absolute boundary
estimate can be omitted. The long prescribed-contact menus
are verified below. All reversal, bin and switch estimates,
including repeated targets on the path, now use only the
physical paths in X, with their original lengths. In the
two-exit part of the rank reductions both poles are in the
return core, hence outside Z. A slot missing C and having no
private joint would yield the first forbidden physical set
above. This supplies the third outlet used there.

In [fragmentation](fragment_m.md#bounding-nonprivate-corners)
the same leaf argument applies after restricting W to bounded
order. The entrance u and all sites of the block are in the
undamaged interior. Outside incidences go to S since previous
cut endpoints in the private component were discarded. Thus
again three contact sites are compulsory, the apex has degree
at least three, and the bounded opening has distinct actual S
ends. This verifies that step without changing its absolute
coefficient or any subsequent splitting or routing.

### Local tests and uniform-root laws

All the following residual limit graphs pass both witness tests
at every finite order. Indeed each fixed support lies within
a finite ball in the visible connected component, even when
disconnected. The vertices of the ball themselves survive off
Z. The original comparisons apply eventually to that order.
Keep the common-apex and direct-mark tests of
[uniform rooting](apex_limit.md) and [line rooting](line_tight.md).
These use physical equal-price counting. In the arbitrary-target
argument on W use the old and new contact calculation of
[the menu proof](r1.md#why-an-arbitrary-target-has-a-bounded-menu)
including the discard of fixed-price openings.

* No finite nonempty set is behind at most one site. If there
  are at least three marks **in the set**, adjoin a common
  apex just at those marks. Its degree is at least three
  and only the optional outside neighbor may have degree below
  three. Prune a possible leaf. This gives a one-defect witness.
  If there are at most two marks, **omit** the apex and retain
  the set with its optional outside neighbor. At most three
  sites have degree below three. Prune a possible leaf and
  again if necessary. The original sites have at least two
  neighbors counting the optional outside site and ignoring
  the apex, so the graph is not a forest. This gives a
  physical witness. The argument includes a whole finite
  component, with no outside site.
* An unmarked finite nonempty set cannot lie behind at most
  two sites by the physical comparison and forest argument
  above. In particular this assertion only uses that the set
  itself is unmarked.

Thus [the marked uniform-root proof](one_hub.md#marked-components)
leaves a one-ended 2-connected component with all bivalents
directly marked. In the [unmarked case](one_hub.md#unmarked-components)
the split on sites far from marks needs just one ambient
comparison. An undamaged branch at a nonprivate corner has
all incidences except through that single corner. Both branch
and corner avoid Z, with other sites of the block omitted,
giving a smaller physical witness. In the menu proof inside W
one may use its 2-connectivity directly. Thus the unmarked
component too is one-ended and 2-connected, using the same
two-track and three-track exclusions with no nonbare finite
sides. In either case the [direct-mark gcd argument](one_end_marks.md#when-the-gcd-is-small)
applies, vacuously as to bivalents in the unmarked case.

These checks supply the uniform-root hypotheses of
[bounded menus](patch_menus.md#a-fixed-list-from-one-ended-graphs)
for every V in the order-of-thresholds proof of localization.
The old three-ray assertion with marks would require more
than the tests above. Use the fixed-list version there instead,
including its turn bound. For the prescribed-contact step in W,
a bounded all-pairs region somewhere in W suffices by two
disjoint first-hit links. If its required diameter were
unbounded, the uniform-root argument just given and finite
transfer would give such a bounded region along a subsequence.
This is exactly the contradiction in the arbitrary-target proof.

### The two line arguments

We now have the [localization conclusion](path_localization.md)
with the changes just detailed, also in the
[bounded-weight variant](external_path.md). Use
[line tightness](line_tight.md), fragmentation as modified
above and the two finite tests. At most two ends occur.
From [the common end argument](line_closure.md#a-common-limit-argument)
onwards use the version there with no nonempty finite unmarked
side behind two vertices and no finite side behind one. The
direct marks disappear, the two-ended case is impossible and
the one-ended graph is 3-connected. No comparisons on new
nonphysical two-defect graphs are used there. In particular
the half-speed bound uses [the three-neighbor detour](marked_detour.md)
and the proper-ear argument uses localization in finite
subgraphs of this unmarked limit. Every such subgraph passes
**both** of the new witness tests at all finite orders, so
the same localization and line transfer apply a second time.
The [whole-ear finish](line_closure.md#shorter-finish-using-only-whole-ears)
rules out this first law. This proves the claimed path bound.
The [passage to total order](bounded_witness.md#from-paths-to-total-order)
uses only infinitude of the uniform rooted component, already
checked. This proves (1).

## Minimum and odd cycles

Given any witness for F, minimize its order. Take X to be this
J and let Z consist of its bivalents and the optional missing
vertex. In either case \(|Z|\le3\). Since \(X-Z\) embeds in F,
a smaller witness for \(X-Z\) would be one for F, always using
only the deletion allowed for **that** witness. By (1) take
\(K=\lceil4C_1\rceil\). This proves assertion 1.

Take a maximum collection with disjoint supports at that cutoff.
Remove its supports together with the b sites of low degree
into Z. Assertion 1 implies that \(X-Z\) has no witness, so
(1) gives \(|X|\le C_1(1+b+Kr)\). If X is nonempty and b
vanishes then X itself is a witness, so \(r\ge1\), proving 2.

Finally a physical bipartite witness of order at most K yields
a one-defect witness of order at most K on a subset of its
support. If it already has at most one bivalent there is
nothing to do. If two bivalents are in the same part, add an
edge between them. Every new cycle is odd, and at most one
bivalent remains. Delete an endpoint to recover the embedding.
Otherwise there are exactly two bivalents, in opposite parts.
Identify them, removing a possible loop. They have no common
neighbor, so the graph stays simple. The merger has degree
four or two. A simple cycle using incidences of both old
sites opens to an odd path, hence cannot be dyadic. Delete
the merger for the embedding. Thus every remaining physical
witness supplies an actual odd cycle of length at most K,
and disjoint supports preserve disjointness. This proves 3.

As another formulation, bipartite dyadic-free X has order
linear in the number of vertices below degree three unless
it supports some bounded one-defect witness. In particular
this exception entails an actual counterexample on at most
\(2K-1\) sites, by gluing two copies at their common defect
if necessary. The bound gives neither such a graph nor a
verification of all orders up to K.
