# Linear cost for an arbitrary number of hubs

**Theorem.** Fix an integer Δ≥3. Let J be any finite simple graph
with no simple cycle of length \(2^j\) for any integer \(j\ge2\).
Write \(F=J-Y\) where Y is any vertex set. Only F has a degree
bound, namely maximum degree ≤Δ. Mark the set B of vertices of F
with at least one neighbor in Y. Let \(Z\subseteq V(F)\) satisfy
the following for **every** nonempty \(U\subseteq V(F)-Z\), writing
\(\partial U=N_F(U)-U\).
\[
       |\partial U|\ge2,\qquad
       |\partial U|\ge3\text{ if }U\cap B=\varnothing.           \tag{T}
\]
Then for a constant depending only on Δ,
\[
                       |F|\le C_\Delta(1+|Y|+|Z|).             \tag{1}
\]
Hubs in Y may have arbitrary degrees. Actual Y incidences may
overlap, and B may have positive density. There is no connectivity
assumption apart from (T). The proof is written and asymptotic,
with no explicit value of \(C_\Delta\) or Lean certification.

This extends [the fixed-hub result](fixed_hubs.md). We compare
total orders of path packings in place of one longest path.
Two routes to different hubs need not close a cycle. We count
disjoint routes of one power length between the hubs.

## Packing at the scale of the exceptions

Suppose \(n=|F|\to\infty\) and \(h=1+|Y|+|Z|=o(n)\). Choose at
most h vertex-disjoint simple paths in F maximizing the total
number m of their vertices, with trivial paths allowed. Let A
be their union. Then
\[
                               h=o(m).                         \tag{2}
\]
Every component of F meets Z. For any fixed l, greedily deleting
paths of order l would, if stopped before h choices, leave
\(O_{\Delta,l}(h)\) components with no such path and hence
bounded diameter and order. This would give \(n=O_{\Delta,l}(h)\).
Thus \(m\ge hl\) eventually for every l, proving (2).

Orient and concatenate the selected paths in any order. This list
P is a path after adding one formal edge per join. Every simple
path in that augmented graph has order at most m, since breaking
at each formal edge used gives at most h physical paths on all
its sites. Formal edges may be separately labeled copies of real
edges. They will only be used for this order comparison. All
ears, bin turns in cycle constructions, and paths between hubs
are in the original graph.

### Many physical witnesses at a single length

For each fixed dyadic D take vertex-disjoint paths of length D−2
between distinct marks in F. Extend using Y incidences at both
ends. A closed witness gives a forbidden cycle. Two equal unordered
endpoint pairs give a simple \(2D\)-cycle. The resulting simple
graph on Y has no dyadic since a simple dyadic there would lift
through the private interiors to one of D times its length. By
[the linear bound from Liu and Montgomery](apex_limit.md#choosing-the-thresholds)
there are \(O(|Y|)\) paths, with an absolute constant.

Take the sites in maximal such families and the F-neighborhoods
of radius D of those sites for all dyadic D up to a slowly
increasing threshold. Their union together with Z still has
size \(o(m)\) by (2) and bounded degree in F. Flag them as
damage. No mark off this damage can be an end of a simple path
of any of the tested lengths to another mark. In particular the
clean two- and six-edge tests hold. Even in a growing subgraph
much smaller than Y but entirely away from the damage except
for its poles, every fixed length test holds locally at a uniform
root. In all limits below this licenses adjoining a common apex
at the marks. The same transfer holds if there is additional
damage of vanishing root density in each fixed ball.

## Extending the two cuts

Let \(p_R\) be the maximum number of vertex-disjoint simple paths
with distinct ends on A, interior off A and a visit to F-distance
at least R from A. We claim
\[
                \lim_{R\to\infty}\limsup p_R/m=0.             \tag{E}
\]
Assume instead that \(\rho m\) disjoint paths reach distance
\(r\to\infty\) with some fixed \(\rho>0\). Choose \(b\to\infty\)
so slowly that \(\Delta^{4b}=o(r)\).
We give all changes to the [two cuts](fixed_hubs.md#if-many-ears-go-far)
using b in place of their distance parameter h.

* In [two-exit regions](fixed_hubs.md#two-exit-regions) use the
  maximal undamaged sets off A with two outside neighbors.
  The degree and boundary tests follow from (T). Each such
  slot contains a mark. Every slot other than a path supplies a
  translate of a menu from a fixed finite list, with difference
  gcd one or two. The minimal interior used in that proof
  avoids all the damage above. In the growing alternative, the
  fixed-length tests thus transfer independently of the order of
  this interior relative to h. The proof of bounded width by
  [marked patch supply](marked_hier.md#3-patch-supply-with-bounded-finite-traps)
  is unchanged. For bounded interiors use the clean-bivalent
  tests in the same proof.
* First take disjoint pole pairs jointly linkable to A, for
  nonpath slots at distance ≥b or of maximum passage length ≥b.
  For a selected slot with longest price a and two links of total
  length l, we have a long ear of price \(a+l\ge b\), a translated
  menu with largest price at most \(a+l\), and access from one
  tip to a vertex in Y of cost ≤\(a+l+1\). Distinct supports
  are disjoint off Y. Apply the [many-hub estimate](many_hub_fans.md)
  with \(\delta=1,C=2\). This counts all selected slots in
  \(o(m)\) without a factor \(|Y|\). With Y empty there are no
  such slots.
* The excess-one cut uses only the two-neighbor test off A,
  \(o(m)\) starts, bounded degree and \(o(m)\) damage. Delete
  its union and all tested slot interiors as in the first cut.
  Retain **all** components meeting A. The new damage and
  disjoint ears lost are still \(o(m)\), by the pole and boundary
  counts there. Undamaged remaining sets off A behind two sites
  are contained in paths with at most two internal bivalents,
  or lie within F-distance \(3b\) of A.
* For the excess-two cut use patches of order at least five
  outside that near region. The near-minimizer union includes
  only the sets with the stated anchors. Without an anchor the
  exceptional component of cost two has closed neighborhood of
  size at most four or has only two neighbors outside the near
  region. This cannot obstruct a further candidate of size five.
  The diagonal contradiction therefore goes through, again
  retaining every component meeting A. Their total order after
  the cut is \(\Omega(mr)\), while \(O_\Delta(m\Delta^{3b})\)
  near sites and \(o(m)\) other losses are negligible there.
  Thus marked patch supply applies. In particular no connectedness
  of A enters either the flow maximization or this limit step.

These steps yield \(\Omega(m)\) adjustable tripods, with distinct
tips on A and disjoint supports, shorter prices ≥b and the same
triangle comparison of prices as in the single-path proof.

### Tripods with breaks in the path order

We detail why the [unequal-price proof](fan_scales.md) applies.
Every ear price is at most its span by maximality in the formal
order. There is no need for an exceptional central site. Furthermore
each ear of price p has \(p-1\) internal vertices forming a physical
path disjoint from A. So \(p\le1+m/h\), by comparing with the
shortest selected path (if a path slot was unused one could
add the interior itself). The dyadic floors S,B in that proof
are therefore at most \(1+m/h\), with no cap needed.

Take nested dyadic bins separately on each physical path. At any
used scale D their number is \(O(m/D+h)=O(m/D)\). The physical
projection theorem for the light pairs uses only these bins and
the given ears. Every order comparison for the heavy pairs
is a lengthening of the formal path, which is impossible. The
orientation of the heavy graphs, reassignment to the smallest
available label and interval overlay use only the total order and
nested bins. In particular they make no cycle across a formal join.
This gives \(O(m b^{-2/9}\log^{14/3}(2b))=o(m)\) tripods, the
required contradiction proving (E).

## The final contradiction

Use [the argument after (E)](marked_hier.md#4-after-the-escape-estimate).
Here are the hypothesis checks for this version.

* The two ambient graphs needed there exist without any additional
  assumption. Pad Z up to size three. Adjoin three new vertices
  forming a clique and adjacent to every member of Z, giving a
  2-connected host for F. Indeed every component after deleting
  one vertex of F contains a surviving Z site by (T). Repeat with
  \(Z\cup B\) instead, giving a **3-connected** host by the same
  argument after two deletions. These hosts need not be dyadic-free.
  F itself is. For the fragmentation argument, all undamaged
  bivalents are clean by the fixed-length tests. As in the
  multiple-hub case of [the earlier proof](fixed_hubs.md#conclusion),
  the common apex is used only in the limit, where we proved
  transfer above.
* A has at most h path components. The stated minimum length
  tending to infinity there can be replaced here by the fact that
  there are \(o(m)\) endpoints including any singleton paths.
  Every fixed-radius ball at a uniform A site therefore misses
  all endpoints with probability tending to one. All the oriented
  lines survive in the limit and line-site transport is the same
  double count. In the finite Thomas–Yoo cut retain A in its
  entirety, including singleton sites with no restored path edge.
  They cannot support an excursion after that restoration. The
  cleaning and fragmentation are additive over components.
* Consequently a fixed-radius ball at a uniform A site sees
  no mark in the limit. Choose small fixed \(\eta>0\) and take
  the portion from the transversal for (E). It retains all m
  sites of A and has \(O_\Delta(\eta m)+o(m)\) additional lost
  sites. All its sites lie within fixed distance \(R(\eta)\)
  of A, so it contains only \(o(m)\) actual marks by the degree
  bound. It thus has \(O_\Delta(\eta m)+o(m)\) losses relative
  to the 3-connected host above, with coefficient independent
  of the distance cutoff. Apply [linear loss](linear_loss.md)
  with η sufficiently small. Its order would be strictly less
  than m, impossible.

This proves (1). The [independent review of the many-hub count](many_hub_review.md)
checks the physical witnesses in each stage, including directions
crossing a break in the ordered list.

## Consequences

Let H be 3-connected with \(H-Y\) 2-connected of maximum degree ≤Δ.
For any edge set X meeting every dyadic in H, use \(J=H-X\).
Take Z in \(H-Y\) to include surviving endpoints of X and three
arbitrary sites. Then (T) holds by the two connectivities since
any set missing Z leaves at least three other sites. Thus
\[
                  |H|\le |Y|+C_\Delta(4+|Y|+2|X|).
\]
In particular for some \(\epsilon_\Delta>0\), if \(|Y|\le
\epsilon_\Delta |H|\) in such a large graph, every edge set
meeting all dyadics has linear size. The same applies for a set
X of **vertices off Y** meeting all dyadics. Use \(J=H-X\) and
mark as damage the surviving F sites adjacent to X (at most
\(\Delta |X|\)) and three further sites when possible. Tiny
remaining orders are immediate. When X can include hubs this
argument does not bound their loss cost.

There is no universal assumption that \(H-Y\) stays 2-connected.
The useful general test is (T). In particular, if one has to add
linearly many sites to Z to hit regions with one outside neighbor,
(1) by itself gives no contradiction. Neither the order threshold
nor the exceptional fraction is effective. The unrestricted
problem remains open here.
