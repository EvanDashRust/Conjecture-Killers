# Linearly many exterior returns with distinct starting tips

**Written result.** In a finite simple dyadic-free graph G let P
be a simple path between fixed ends, longest among paths of its
own parity between these ends. Write m for its number of vertices
and e for the number of its sites with a neighbor outside P.
Assume G lies in a 2-connected host H of minimum degree at least
three, with z sites of G missing an incidence of H. The degrees in
both graphs can be arbitrarily large, independently of m.

An exterior return has two different tips on P, at least one
internal site, and its interior misses P. Write r for the maximum
size of an oriented family of returns with

* pairwise vertex-disjoint interiors,
* distinct starting tips, and
* the set of starting tips disjoint from the set of arrival tips.

**Arrival tips may repeat**, including at vertices of P of high
degree. All lengths count edges. For each \(\rho>0\) there are
absolute \(c>0\) and K depending on \(\rho\) such that, if
\(m\ge K,\ e\ge\rho m,\ z\le cm\), then
\[
                       r\ge cm                              \tag{1}
\]
under the following bounded test.

> There is no dyadic-free simple nonempty graph on at most K sites
> with minimum degree at least two and at most one bivalent that
> embeds as a subgraph of G after deleting at most one of its sites.

The embedding only concerns the graph left **after** the deletions.
No induced-subgraph requirement is imposed. A failure of the test
would itself yield a negative answer to #64 by the
[one-defect construction](terminal_comparison.md). The test holds
automatically when K is strictly below the one-defect minimum N.
No effective K or unconditional exclusion through K is known here.

This strengthens the [bounded transversal result](longest_path_return_multiplicity.md).
It applies also to the graph obtained by deleting the chosen root
in the original minimum reduction, as specified below. No relation
between m and the order of G is assumed.

## A two-stage cut

We first find a set X outside P of at most \(3r\) sites and a set T
on P of at most \(3r\) sites with the following property.

> Every component of \(G-(P\cup X)\) adjacent to a site of
> \(P-T\) sees just that one site on all of P.

For the first cut delete all edges within P and use the ordinary
A-path theorem with \(A=V(P)\), or [Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2)
with the visit set equal to the complement of A (a visit to
**some** site of that set). Every packing of vertex-disjoint such
paths can be oriented arbitrarily and has size at most r. We get
\(X_0\) off P and \(T_0\) on P of total size at most \(2r\)
meeting all returns. In particular every return avoiding \(X_0\)
has at least one end in \(T_0\).

For the second cut use \(G-X_0\) without internal P edges. Delete
\(T_0\), replacing each incidence from outside P by a private leaf
at the exterior site, recording its old tip. By Menger take a
minimum separator, counting ends, from \(P-T_0\) to these leaves.
In a packing first trim to the last visit to \(P-T_0\), then
restore the old leaf tips. This gives returns counted by r, so
the cut has size at most r. Replace each leaf in the cut by its
exterior neighbor. Adjoin all the new exterior sites to \(X_0\)
to give X, and the new P sites to \(T_0\) to give T. A return
missing X with one tip outside T would have its other tip in
\(T_0\) by the first cut and could not meet the second cut.
This proves the property. No path for the second cut is required
to be disjoint from paths in the first packing.

## The surviving groups

Negate the assertion with \(c\to0,\ K\to\infty\), so
\(m\to\infty\) and \(z+r=o(m)\), with the bounded test available
at every fixed order eventually. Use the two cuts. At each site
outside T counted by e, retain one edge into X if available.
Otherwise retain a single component W as above at that site x,
with all edges from W to x and to X. These W are disjoint and
different x's choose different components. Discard those containing
a lost site, at cost at most z.

Apply [the private arm proof](private_arms.md) with \(S=X\),
zero-length links, and joints x. For the second hypothesis there,
an offending nonempty subset of W would have at most one outside
neighbor in H by full incidences and absence of edges to X.
Other P sites survive, contradicting 2-connectivity of H. Thus
the estimate applies. All but \(o(m)\) represented tips have
simple dyadic-free folded groups with the X ends identified,
and the group orders are tight at uniform P sites. In the
depth-first comparison for tightness, root the tree at the folded
vertex and declare it and x exceptional even when their degrees
are large. Any tested child subtree is physical. The only possible
nonphysical addition is the single replacement vertex for an
ancestor stack. Thus the bounded test with just **one** allowed
deletion suffices, even with no restriction on total group orders.

Erase the folded vertex again and record its actual incidences
as marks. A direct edge from a P site into X gives a direct mark
instead. Nontrivial groups attach only at their own sites in the
retained graph and have a mark, by the second hypothesis of
the arm proof. We have retained groups or direct marks at
\(e-o(m)\) sites.

## The stationary contradiction

Use the [bare limit and stationary implication](longest_path_return_multiplicity.md#bare-limit-with-all-chord-incidences)
on the path with all its actual chords and the retained private
groups. We recall the precise transfers, because the number of
arrival tips and the size of X need not be bounded.

* The bare graph on P has an absolute linear edge bound. Delete
  \(o(m)\) bare sites Y above a slowly increasing degree threshold
  on a degree-frequency subsequence, obtaining uniformly integrable
  bare degrees as in [the threshold construction](apex_limit.md).
  Discard decorations at Y and allow direct marks from actual
  neighbors of Y in the bare graph. Coincident direct marks
  attributable to different hubs in \(X\cup Y\) affect only
  \(O(|X|+|Y|)\) bases by two-edge charging. The original T sites
  are still on the bare path unless in Y. Their possible lack of
  service costs only \(o(m)\) sites.
* At a uniformly sampled surviving bare vertex all these exceptional
  sites, the lost sites and the path breaks disappear in each
  fixed neighborhood. Tightness at a uniform tip extends to the
  labels throughout each such neighborhood by uniform integrability
  of **bare** degrees. The limit carries a spanning invariant
  collection of oriented double rays and finite complete groups.
  All degrees are at least three after joining the marked sites
  to one apex. A bivalent bare vertex needed either a retained
  exterior incidence or a chord to Y. The probability of a
  decorated or directly marked root is at least \(\rho\).
* A dyadic after the apex addition in a fixed finite pattern would
  give a physical dyadic or a path at the same power price between
  actual hubs. Positive probability at the root gives linearly
  many disjoint supports of bounded size by restricting to bounded
  doubled bare balls and thinning. Private groups are disjoint
  away from their own bases and hubs. This is impossible by the
  equal-price bound \(O(|X|+|Y|)=o(m)\). Thus common-apex
  exclusion holds in the limit.
* All finite one-defect comparisons used in the stationary implication
  are available. They use a finite physical subgraph alone or add
  edges from selected marks to a single fresh or existing site,
  [including the parallel parts](two_ended_marks.md#reduction-to-bounded-exact-links).
  Deleting that site leaves a subgraph of G by finite transfer.
  Its order, for each particular test, is fixed. There is no need
  to realize all comparisons simultaneously.

The stationary implication excludes a root carrying any marked
group or direct mark, contradicting the positive lower bound. This
proves (1). The argument uses the inherited marked-block theorems,
including their finite comparisons. It is a written proof with no
Lean certification.

## Consequence at the deleted root

Let H be the [least one-defect graph](terminal_comparison.md)
of order N if it exists, minimizing edge count second. Delete its bivalent q if present, and
otherwise any q, giving \(G=H-q\). Use any two distinct neighbors
s,t of q with an even s,t path in G. Choose P longest among such
even paths. Its length \(m-1\) is even. There is an absolute
threshold beyond which
\[
                          r\ge c_0 m                           \tag{2}
\]
for an absolute \(c_0>0\). In particular these are linearly many
physically independent interiors even if the exterior vertices
have unbounded degrees and the total order is much larger than m.

Here is the check. H is 2-connected but can itself be bivalent at
q. To apply the host hypothesis, when necessary add a new edge at
q to a nonneighbor other than q in H. This preserves 2-connectivity
and raises the minimum degree to three. Such a nonneighbor exists
at large order. All losses in G are at the at most three neighbors
of q in the enlarged graph. No excluded cycle is inferred from the
added edge. Equivalently use just 2-connectivity and the degrees
at the undamaged sites in the proof.

In G no s,t length \(D-2\) with dyadic D is possible. If along
growing m we had \(e=o(m)\), all but \(o(m)\) path sites would
have a chord. By [open-path interpolation](even_perimeter.md) the
path sites then realize every even length between
\((1/2-\gamma)(m-1)\) and \((1-\epsilon)(m-1)\) for small fixed
\(\epsilon<2\gamma\). Take the largest dyadic
\(D\le(1-\epsilon)(m-1)+2\). For large m this gives \(D-2\) in
the interval, closing through q, a contradiction. Thus the
absence of such a length implies \(e\ge\rho m\) at large order
for some absolute \(\rho>0\), by the same sequence argument
independently of N. Apply (1) at this \(\rho\). The bounded
comparison hypothesis holds because \(N>m\) exceeds the fixed
test bound for sufficiently large m.

The conclusion is a structural requirement at a hypothetical
large minimum. It does not posit a sequence of distinct global
minima. It does not cover a bounded m, force an even path for
a preassigned pair, bound the degree of an arrival tip, put
the returns in a compatible order, or force their lengths into
the desired sum. Erdős #64 remains open here.
