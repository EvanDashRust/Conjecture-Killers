# Large three-contact pieces with repeated outside labels

Let X be finite simple and dyadic-free. Assume the conditions
(T3) off Z and (T1) of [one-defect localization](t3_localization.md).
In particular these hold for X of order at most the one-defect
minimum N, inside a 3-connected host with every site of X losing
any incidence marked in Z. Fix integers w,D≥1.

Count the following **systems of actual subgraphs** of X.

* A record consists of a nonempty connected vertex set U and
  a vertex u, disjoint from each other and from Z. The only
  outside neighbors of U are u,y,z, three distinct vertices.
  There are one or two edges to u, and exactly one each to
  y,z at distinct U sites. Call y,z the labels.
* X[U] has a simple path of more than w edges. Take X[U] with
  all the indicated incidences out of U, but no other edges.
  Identify y,z into one fresh vertex. Require that the result
  be dyadic-free. In particular there is no passage between
  the labels at a power price using only these retained incidences
  and the edges of X[U].
* The supports \(U\cup\{u\}\) in one system are pairwise
  disjoint and avoid all its labels. Every label used in the
  system is used at least D times. Different labels are
  different physical vertices. They may belong to Z.

Let r be the maximum number of records in such a system, zero
allowed. In particular the graph on labels with one edge for
each record may have parallel edges.

**Theorem.** There exists \(C=C(w,D)\) such that
\[
               |V(X)|\le C(1+|Z|+r).                         \tag{1}
\]
Also, for **every** packing of at most h vertex-disjoint paths
of total order m,
\[
                      m\le C(h+|Z|+r).                      \tag{2}
\]
No degree bound is needed. For fixed w,D, if \(|Z|=o(|X|)\)
and orders tend to infinity, there must be linearly many records
in one system. At least half these records have bounded order
depending on w,D, by disjointness and (1). This last subfamily
need not still have minimum label multiplicity D.

This is a written deduction using the cited structural results.
Constants have not been evaluated. The assertion concerns graphs
passing the tests, not a construction or existence result. It
does not exclude a finite minimum for Erdős #64.

## Paying only for repeated labels

Use the localization proof with r in place of its less restrictive
q throughout. Here are all changes.

1. In [the patch argument](patch_t3.md), a positive-probability
   long finite pendant would give linearly many disjoint supports
   in the physical V after the doubled-ball thinning. Both labels
   of each lie in the removed set Y, of size \(o(|V|)\), disjoint
   from all supports. Delete all records using any label of
   current multiplicity less than D and repeat. This deletes at
   most \((D-1)|Y|\), by charging to that label at its removal.
   The remainder contributes to r, impossible when \(r=o(|V|)\).
   Hence the same group bound and patch supply follow.
2. In the private-component argument, all chosen supports in a
   linkage are disjoint, including the entrances and the fixed
   approaches, and miss \(C\supseteq Z\). The weak folds have
   both labels in C. Their number is at most
   \(r+(D-1)|C|=o(m)\) by the same peeling when \(r=o(m)\).
   In both uses of the patch supply, the order of V divided by
   m tends to infinity and its boundary is \(O(m)\).
   No other step uses q.

Thus (L) of [the localization proof](t3_localization.md) holds
whenever \(h+|Z|+r=o(m)\) and A is optimal there. This includes
the bounded-weight fixed-end variant.

## First path law

Suppose (2) fails along a sequence. Maximize the order m of a
packing of h or fewer paths, so \(h+|Z|+r=o(m)\). Apply (L)
and [the line transfer at T1](fragment_n.md), including Z in
the common deleted set. All vertices off Z have degree at least
three by (T3) on singletons. We get an unmarked locally finite
law rooted on the designated lines, with at most two ends and
the flag bounds there. There is no finite nonempty set behind
at most two vertices. Every finite violation would transfer
with all incidences at the set to X, contradicting (T3).
In particular all degrees are at least three. Every finite T1
comparison holds in the law, since the support is contained
in a finite ball even if disconnected. Local longestness of
the lines follows as in [line tightness](line_tight.md), testing
a finite substitution only when disjoint from the remaining
line sites.

In this limit there is **no finite nonempty system** from the
statement, with Z empty. Indeed such a system is a finite
test, including the entire stars of all U vertices. The
empty-mark conclusion guarantees transfer of their full X
incidences, and every site of a finite test survives outside Z.
On a positive event, bound both the radius R witnessing it
and the order of the doubled ball, retaining positive probability.
In the finite graphs greedy selection of disjoint R-balls
at good surviving line roots gives \(\Omega(m)\) disjoint
copies, now disjoint even on their labels. Their union is one
system satisfying the multiplicities, contradicting \(r=o(m)\).
This argument does not claim a uniform bound on the total
number of vertices in all fixed-radius balls.

## The second scale

We detail the application of [line closure](line_closure.md).
The mark exclusion in that note assumed a two-defect comparison.
Here it has already been supplied by the T1 transfer. After that
step the exclusion of two ends there uses no finite pieces behind
pairs, which holds here. The one-ended law is 3-connected since
there are no finite sides behind a pair. The [single-line
argument](line_unmarked.md) applies with the flags just obtained.
It gives one oriented line L, positive metric speed \(v\le1/2\),
finite components off L, and crossing components W with extreme
feet a≤0≤b and \(n=b-a\to\infty\), with \(o(n)\) distinct
feet. The [tiling conclusion](ambient_tiles.md) gives the
substitutions on L with one W avoided and the parity options
as in line closure. Up to this point the same non-strict
conclusions, including the finite interpolation on a designated
path of one parity, apply to any localized sequence with the
same transfer hypotheses and local longestness. No second
localization was used in deriving them.

Enlarge W by the line interval from a to b and include all chords
there and all finite exterior components whose feet all lie in
the interval. Use this finite physical graph X' in the realization.
By [the exterior calculation](line_closure.md#longest-excursions-and-their-tails)
the sites losing incidences form a set \(Z'=o(n)\) in cardinality
and every a,b path has length ≤n. In particular a longest proper
ear through W between a,b has length p with
\(vn-o(n)\le p\le n\). The graph X' passes (T3) off Z' and
all (T1) tests. **It has r=0** with this damage. A system off
Z' would have unchanged U stars in the realization and would
also be a finite system there. Keeping a label in Z' is harmless.

Consequently any \(\Omega(n)\)-length subpath of a proper ear
has localization in X', by [the fixed-end weight argument](external_path.md).
For example reward its edges by a sufficiently large fixed
bonus, optimize from a to b, and compare to the ear with its
two flanks on L. The approximation error can be made arbitrarily
small as a fraction of the subpath because of the upper bound n.
Restricting the localizing region to W costs only its feet as
additional outside vertices. In W with its feet, damage and
forbid the feet. All other incidences are physical, (T3)
holds off the damage and (T1) holds. The same first law and
non-strict interpolation therefore apply to a longest proper
ear between any prescribed feet, whenever its length is
\(\Omega(n)\). They apply also to each longest tail of the
[mesh comparisons](exterior_mesh.md) of that length, since
there the complementary arm to another foot extends the tail
to a proper ear, and forbidding the joint and protecting the
two end edges gives local longestness in the required branch.
All these are separate path laws, with the roles and avoidance
checked in line closure. Localizations on X' used just the
finite-graph result (L).

The remaining contradiction is now exactly
[the mesh and strict inequality](line_closure.md#excluding-equality).
Briefly, at \(v=1/2\) the second interpolation gives maximum
tail at least twice minimum minus \(o(n)\) uniformly, using
the trivial bound for sublinear maxima. With coordinates half
the line indices, (T3) in the realization and the mesh lemma
give all successive foot gaps \(o(n)\). A spanning tree with
one leaf per foot, colored by depth plus line index modulo two,
then yields a proper ear of length l whose tips of span S
have \(l+S\) even and \(l+3S/4=D'+o(n)\) for a dyadic
\(D'\), \(S=\Omega(n)\). Close by the substitution of length
\(D'-l\) on L missing W. If \(v<1/2\), combine interpolation
on the longest proper ear between a,b with the substitutions
on L avoiding W. For every sufficiently small fixed ε this gives
all even cycles in
\[
              [p/2+vn+3\epsilon n,\ p+n-3\epsilon n].
\]
Use the ear parity on both paths, possible on L also when the
graph is bipartite since then \(p\equiv n\pmod 2\).
The two interiors are disjoint. For \(9\epsilon<1-2v\) and
\(10\epsilon<v\) this interval covers a dyadic. Both cases
contradict dyadic exclusion. This proves (2).

## From paths to order

Take \(h=1+|Z|+r\) and an optimal packing. The union A has
order \(O(h)\) by (2). If any vertex remains outside A then
h paths were used, and every path disjoint from A has order
bounded by the mean order of those h, by replacing a shortest
member. Thus the components outside \(A\cup Z\) have bounded
longest path, and each touches the boundary \(A\cup Z\).
Otherwise a component of full degree missing A violates (T1).
Apply [bounded radius](radius_N.md) with that boundary,
using the fixed tests for large enough \(|X|\) and increasing
the constant for smaller orders. This proves (1).
