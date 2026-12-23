# The missing site can be a terminal

The following sharpens [the physical-region argument](physical_three.md).
Call a finite nonempty dyadic-free graph J with minimum degree
at least two a restricted witness for F if it satisfies one of
these tests.

* **One defect.** At most one bivalent, and J embeds into F
  after deleting at most one arbitrary vertex.
* **Two defects.** At most two bivalents, and J embeds into F
  with no deletion or after deleting one **bivalent**.

Embeddings are as subgraphs, and the embedded vertices are
the support. The distinction about which site may be deleted
is essential. A triangle alone no longer qualifies.

**Theorem.** The first two conclusions of the
[physical-region theorem](physical_three.md) hold for restricted
witnesses, with absolute unevaluated constants. One may further
require that every witness in the second alternative used for
the packing either is replaced by one of the first kind or has
the following description.

The support is an actual 2-connected graph W with exactly three
bivalents \(u,v,w\), every other degree at least three. Adjoining
one fresh site at all three makes a 3-connected graph. There is
**no** simple v,w path of length \(D-2\) for any dyadic
\(D=4,8,16,\ldots\). The graph W is nonbipartite. No proper
subgraph of W has minimum degree at least two with at most two
bivalents, and W itself has none such either. W is bounded in
order. The added site joined only to v,w is the deleted terminal
of J. The 3-connected graph with all three edges present need
not be dyadic-free.

## Proof

Repeat the proof of (1) in the physical-region theorem under
absence of a smaller **restricted** witness. A physical subgraph
with at most two bivalents remains forbidden. Here is the full
list of changes.

1. At the last block W, at least two contacts in \(W-u\) are
   necessary, since with at most one the block alone has at most
   two bivalents. After the double-incidence discard, with two
   contacts the folded apex has degree two. Its deletion is
   allowed in the second alternative, and only u could be
   another bivalent. With three or more contacts the apex
   has degree at least three, so deletion is allowed in the
   first alternative. Hence the fold always forces the actual
   power opening. This covers both the unbounded joint test
   and the bounded fragmentation test.
2. In a residual limit, a finite nonempty side behind at most
   one site with at most one mark gives a physical witness
   with at most two bivalents by the same pruning. With two
   or more marks add the common apex at just the marks of the
   side. For two marks it is a bivalent. If the outside
   neighbor is a leaf, pruning it affects only an interior
   site. Thus the apex stays bivalent in this case, unless
   further pruning is needed. In fact its neighbor affected
   by that leaf removal had degree at least three, so no
   further pruning is needed. With three or more marks there
   is at most one bivalent after pruning. The common-apex
   test forbids a dyadic in this graph. This proves the
   required contradiction in every case. An unmarked side
   behind two still uses just a physical graph with at most
   two bivalents.

The arbitrary-target and [patch proof](patch_menus.md) use
just these residual tests. In particular no comparison after
splitting the apex, or after adding another vertex to the
augmented graph, is required. All remaining comparisons are
unchanged, also in the second line argument. This proves
the linear bound (1) with the restricted tests. The minimum
and disjoint-support arguments then apply verbatim, putting
all bivalents and the optional missing site in Z.

For the refinement, within each support choose a restricted
witness of minimum order, breaking ties by edge count. If the
first alternative occurs, use it. Otherwise J has exactly
two bivalents s,u. Every subgraph of J of minimum degree at
least two and at most two bivalents remains eligible. Indeed
if the omitted bivalent survives, its degree is still two.
Consequently the subgraph argument of
[the least two-pole](../shore_push/UnrestrictedPoleCuts.md)
applies, giving nonadjacent s,u and 3-connectivity of J+su.
Take s to be the omitted vertex, deleting either bivalent
from the support if neither was omitted.

Write v,w for the two neighbors of s in J. Then \(W=J-s\)
is 2-connected by deleting s from the completion. It has at
most three bivalents, and fewer are impossible by minimality,
so these sites are precisely u,v,w. Likewise there is no
two-defect subgraph at all in W. The claimed v,w lengths
are excluded by restoring s. If W were bipartite, adding
an edge between two bivalents in the same part gives a
smaller one-defect witness, deleting an endpoint for its
embedding. This proves the refinement.

In particular the [five small three-poles](spare.md)
cannot occur as W. Each pair in each of them realizes two
or six, so the longest v,w path of W has at least fourteen
edges. This last observation alone uses the short finite
replay. The structural implication above does not use that
classification.

## Consequence for a limit at the one-defect minimum

Take a sequence as in [one-defect transfer](fragment_n.md),
including localization, and assume just the stated one-defect
tests eventually at each bounded order. In almost every limit
component **some W as above occurs**. Thus the component is
nonbipartite. Here is a useful way to see the transfer despite
unbounded degrees and the lack of a mean size of decorations.

The joint flags at levels \(\alpha\downarrow0\) have intensity
at most \(c\alpha\) with c absolute. This follows by the
truncated assignment calculation in [line intensity](line_intensity.md)
from their finite counts. On any invariant event E of positive
probability restrict intensity to that event without normalizing.
If W were absent and E were this event, take the finite
components R of the clear graph meeting a surviving line
site, at some fixed level. Include all their neighbors S
(their actual flags) in the finite test graph. Every vertex of
R has degree at least three there. Different components might
charge the same flag arbitrarily often. We therefore **do not
sum those individual bounds**.

Instead choose a second level \(\beta\) and each finite
\(\beta\)-clear component B meeting lines. Use all
\(\alpha\)-clear components meeting lines which, **together
with their whole outside neighborhood**, are contained in B.
Let U be their union. In the finite graph on U and its
neighbors every U vertex has all incidences. By the choice
of E and the one-defect tests on the limit, the restricted
packing theorem gives
\[
           |U|\le C\,|\partial U|
                   \le C\,|B\cap\{\alpha\text{ flags}\}|.
\]
Here a one-defect witness for any finite subgraph would
also be a witness for the limit. The sets B are disjoint.
Distribute both sides equally among their line sites and
apply mass transport on E. The unconditional probability
of E and root coverage by U is at most \(Cc\alpha\).
For fixed \(\alpha\), as \(\beta\) decreases every clear
root is covered with probability tending to one conditional
on E and on being \(\alpha\)-clear. Its entire finite
\(\alpha\)-component and outside neighborhood are at finite
radius by local finiteness, and every fixed ball misses
\(\beta\)-flags with probability tending to one. Let
\(\alpha\) decrease next. This contradicts positive
probability of E. The argument works on any stationary
line component with these flags, finite comparisons and
minimum degree three.

This result does not force a negative answer in the
three-bivalent case. The missing edge from the new vertex
to u can introduce a dyadic. In particular the two
other terminal pairs have different status from v,w.
