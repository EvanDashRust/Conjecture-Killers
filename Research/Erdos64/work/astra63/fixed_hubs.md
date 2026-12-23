# A fixed number of exceptional degrees

**Theorem.** Fix integers \(k\ge0\) and \(\Delta\ge3\). Let H be a
finite simple 3-connected graph and let Y consist of at most k
vertices. Suppose \(H-Y\) is 2-connected and has maximum degree at
most Δ. If H is sufficiently large depending only on k and Δ, H
has a simple cycle of length \(2^j\) for some \(j\ge2\).

In particular there is **no restriction on one vertex degree** in
the large bounded-degree three-connected result. Removing any one
vertex from a 3-connected graph leaves a 2-connected graph. More
generally one can allow k unbounded degrees in \((k+2)\)-connected
graphs (with connectivity at least three). For k≥2 the connectivity
of the deletion in the theorem is a real assumption.

Here is the more general path assertion used below. In a sequence of
finite simple graphs H with sets Y as above, let J be a dyadic-free
subgraph of H. Put \(F=J-Y\). Let P be a globally longest simple
path in F, of length \(m\to\infty\). Suppose only \(o(m)\) sites
of F lose any H incidence in J, including incidences to Y. Then
no such sequence exists. In the graph application take J=H under
a contrary hypothesis. Then \(m\to\infty\) by connectedness and
bounded degree off Y. The path assertion also allows exceptional
sites and missing vertices. All lengths count actual edges.

This is a written proof with substantial prior inputs, including
[linear loss](linear_loss.md). There is no explicit order threshold
and no formal proof. It does not resolve the finite cases or
unrestricted #64.

## What the marks mean

A mark in F is a neighbor in J of a site in Y. Damage initially
includes every site of F missing an H incidence in J. Thus in
any undamaged region, all F degrees are at least two and every
bivalent is marked. A nonempty undamaged set U off \(A=V(P)\)
has at least two outside neighbors by 2-connectivity of \(H-Y\).
If it has just two, it contains a mark by 3-connectivity of H.
Here and throughout, a distant site of P survives deleting the
neighbors. Use the same reasoning on any nonempty undamaged set
whose complement in F has at least three sites.

A technical point when \(k>1\) is that all marks cannot simply
be joined to one apex in a finite graph. For each fixed dyadic D
consider a family of vertex-disjoint paths of length \(D-2\)
between distinct marks in F. Completing the ends by any chosen
Y incidences gives D-edge paths between distinct vertices of Y,
since a common endpoint already makes a dyadic. Two equal unordered
Y pairs give a simple \(2D\)-cycle, so there are at most
\(\binom{k}{2}\) paths. The union of a maximal family hits all such
paths at a cost of \(O_k(D)\) sites. Include the entire distance-six
neighborhood in F of these hitting sites for \(D=4,8\) in the
initial damage, of size \(o(m)\) in total. In particular no mark
outside the damage can be an end of a two- or six-edge path to
another mark. In a uniform-root limit on areas of size tending to
infinity in F, the same hitting argument applies separately for
every fixed D in every fixed ball, including rooting on P, by
bounded residual degree. Hence in each limit the actual marks
**can** be joined to a common apex without a dyadic. This is only
a local-limit license. All uses of an apex on cycles of unbounded
lengths in finite graphs below use a single actual vertex of Y.

## Two-exit regions

A slot is a maximal nonempty subset W of \(F-A\) having no damage
and exactly two distinct outside neighbors x,y. Maximality is
by inclusion. These slots are disjoint and nonadjacent. For
intersecting sets this follows by submodularity of the outside
boundary size and the lower bound two on both the intersection
and union. For disjoint adjacent sets the union has at most two
outside neighbors as each contributes at most one.

There may be several components of W, each with boundary
\(\{x,y\}\). We include them all in the slot. The slot graph
on \(W\cup\{x,y\}\) has all edges at W and omits xy. Adding xy
makes it 2-connected. A component after one deletion missing the
surviving poles would be a nonempty subset of W behind at most one
site, impossible. Each component in W sees both poles and has
a mark. Every interior site belongs to a simple x,y passage
through W, by two independent arms to the poles. These arguments
apply to every nonempty undamaged subset of W with two outside
neighbors, even without maximality.

If all interior degrees are two, the components with the poles are
parallel paths, with all internal sites marked. Two paths would
give two marks sharing a common pole as neighbor, contrary to
the damage rule for \(D=4\). Three successive marked sites are
also impossible. Thus in this case it is a single path of at
most three edges. Write \(b_W\) for the maximum passage length
through W. Each site is at distance at most \(b_W\) from each
pole in the slot graph.

### Uniform small changes inside every slot other than a path

Every slot which is not a path supplies passage lengths \(p+T\),
where T contains zero, consists of nonnegative integers, has gcd
one or two, and belongs to a **fixed finite list**. The translation
p is unrestricted and may be far below \(b_W\).

This uses [the patch and slot argument](marked_hier.md#5-bounded-translated-menus-in-an-individual-clean-two-pole).
We spell out the multiple-hub version. Choose inside W an
inclusion-minimal nonempty set U with two outside neighbors whose
slot graph is not a path. Every proper nonempty subset of U
with at most two outside neighbors has two, and gives a path
with at most two internal sites. In the slot graph on U flag the
two poles and one interior site as additional damage. Every set
off this damage behind at most two sites consists of at most two
bivalents. All incidences at interior sites were retained.

If these minimal slot graphs have bounded order, use
[clean strands](clean_strands.md) with no exceptions on them.
No original interior mark is an endpoint of a two- or six-edge
path to another mark, even through a pole. Thus all the lengths
normalized by their minimum give a bounded T of the required gcd.
If the graphs grow in order, use [marked patch supply](marked_hier.md)
with the three damaged sites above. The fixed-length hitting
argument applies to these growing graphs. That is all that the
limit step needs of apex exclusion beyond the physical and
clean-bivalent conditions. We get a bounded patch with a step-two
passage between every two boundary sites on a subsequence, disjoint
from the poles. By 2-connectivity of the cap take two disjoint
paths from the poles to the patch with different final sites. They
cannot use the added edge since each pole is used as a start. Stop
at first contact. Joining the inside passages gives a step-two
pair. By contradiction along a sequence where the least width
diverges, these two cases give a uniform bound on the width of T.

Choose a site in U and an x,y passage through it. It must enter and
leave by the two distinct boundary sites of U, including possible
coincidence with x or y. Replacing precisely that part lifts the
menu to the entire slot.

## If many ears go far

An A-ear has distinct ends on A, is simple, and has interior
off A. Write \(p_R\) for the maximum number of vertex-disjoint
such ears reaching F-distance at least R from A. Assume for a
contradiction that on a subsequence there are at least \(\rho m\)
disjoint ears each reaching distance \(r\to\infty\) for some
fixed \(\rho>0\). Choose \(h\to\infty\) slowly enough that
\(\Delta^{4h}=o(r)\). All comparisons to distance from A are
in F before any deletions.

We use twice the [finite separator argument](patch_fans.md#the-finite-separator-calculation).
In the current graph let X be d sites jointly linkable by
vertex-disjoint paths to A, with distinct ends there. A start
on A uses a trivial path. For U disjoint from A write
\[
 f(U)=|N[U]\cup X|-|U|=|\partial U|+|X-N[U]|.
\]
The minimum of this submodular function is d, by Menger.
Starts on A must themselves be counted in any separator. For
\(i=0,1\) let \(R_i\) be the union of sets of cost at most
\(d+i\). If \(d=o(m)\), damage has size \(o(m)\), and every
nonempty undamaged set off A has at least two outside neighbors,
then
\[
                        |\partial R_1|=o(m).
\]
Indeed \(f(R_0)=d\). Partition any eligible U into parts by
allowing steps of distance at most two. Their closed neighborhoods
are disjoint so \(f(U)-d\) is the sum of the nonnegative
\(f(D)-d\) over the parts D. At excess at most one, every part
contains damage or meets X in its closed neighborhood. Hence any
eligible set escaping \(R_0\) contains an outside site within two
steps of \(R_0\), X or damage. Only \(o(m)\) such sites exist.
For each, union all eligible sets containing it, at cost at most
\(d+1\) by submodularity since intersections containing that site
cost at least \(d+1\). Adding each union raises cost by at most
one, proving the bound.

### First cut, two simultaneous links

Consider slots W other than paths satisfying at least one test
\[
          b_W\ge h,\qquad {\rm dist}_F(W,A)\ge h.
\]
Choose a maximal family of such slots with disjoint pole pairs
jointly linkable to A. In any linkage, no path visits any of the
selected interiors. Such a visit would need both poles, but both
are already distinct starts and no end can be internal to a slot.
Trim at first hits of A.

The number selected is \(o(m)\). For each slot take its two links,
of total length l, and put \(b=l+b_W\). Thus \(b\ge h\) for
large h, including the distance test since each pole is at distance
at least \(h-1\) then. This support provides the passage of price
b and the translated menu through W. Choose an internal mark and
a passage through it. One link followed by the initial part of
that passage and one more edge gives access of length at most
\(b+1\) to an actual hub in Y, missing all other P sites. Work
separately for each of the finitely many hub choices. Different
supports are disjoint except at the hub. Apply
[the common-hub estimate](one_hub_fans.md#positive-criterion-at-a-common-hub)
with \(\delta=1\) and \(C=2\). Global maximality of P bounds all
mark-to-mark paths as required. The estimate is \(O(m/\log h)\).
With Y empty there are no slots to consider.

Take X to be all selected poles. Each tested slot has a pole
in \(X\cup N[R_1]\). Otherwise both poles could be added unless
the linkage number for X and this pole pair is at most \(d+1\).
The latter follows from maximality by integral flow augmentation
retaining the starts in X, as in [the fan proof](patch_fans.md).
A minimizing U for the enlarged start set has
\(f(U)+|\{x,y\}-(X\cup N[U])|\le d+1\), proving the claim.

Delete \(R_1\) and the interiors of **all** tested slots and
keep the component of A, called \(F_1\). The new incidence losses
and the number of original disjoint ears lost are both \(o(m)\).
Here is the counting detail. Deleting \(R_1\) costs only its outside
boundary. Slots incident to \(X\cup\partial R_1\) number \(o(m)\)
by bounded degree. In a remaining tested slot one pole lies inside
\(R_1\). If the other survives outside, a passage between them hits
\(\partial R_1\) in its interior or at that other pole, so there
are only \(o(m)\) such slots by disjointness and bounded degree.
Deleting each costs at most two surviving pole sites and one ear.
With both poles in \(R_1\) there is no further cost. No deleted
interior contains an A site. Retain all original damage still
present and flag the new incidence losses.

Any nonempty undamaged set off A in \(F_1\) with two or fewer
outside neighbors has two, and was already contained in some
slot in F. If that slot was a path, the set has at most two
bivalent sites. Otherwise it failed both tests, so every site
of the slot is at F-distance at most \(3h\) from A. Indeed one
is nearer than h, and all are within \(b_W<h\) of the same pole.
Call the latter neighborhood of A the near region. It has
\(O_\Delta(m\Delta^{3h})=o(mr)\) sites.

### Second cut, three simultaneous links

Use candidate induced 2-connected patches of order from five
through K in \(F_1\), avoiding damage and the near region,
having passages of lengths p and p+2 for each two distinct
boundary sites. Take a maximal disjoint family admitting three
starts each, jointly linkable to A. We show that for suitable
fixed K there must be a family of linear size.

Otherwise diagonalize with \(K=j\to\infty\) and a maximum family
of size \(<m/j\) on chosen instances with \(r\ge j^2\).
For the set X of all chosen starts, \(d=o(m)\). Form \(R_0,R_1\)
anew in \(F_1\), obtaining \(|\partial R_1|=o(m)\).
For each site off A outside \(R_1\) within two steps of \(R_1\),
X or damage, take the union of all sets U containing it with
\(f(U)\le d+2\). There are \(o(m)\) such sites. Each nonempty
union still has cost at most \(d+2\) since any intersection
containing the site costs at least \(d+2\). Adjoin all those
unions to \(R_1\) and call the result R. Submodularity bounds
the increase by two per union. Thus \(|\partial R|=o(m)\).

We purposely do **not** include all excess-two sets in R.
For \(f(U)\le d+2\), if U is not contained in R, partition it
as before into parts at steps of distance at most two. A part
D reaching outside \(R_1\) cannot meet \(R_1\), contain damage
or have X in its closed neighborhood, since U contains no site
indexing the extra unions. Thus D has boundary at least two,
and contributes at least two to the excess. It is the only such
part and has boundary exactly two. The rest of U is inside
\(R_1\). In particular either D is in the near region or
\(|N[D]|\le4\).

Every further candidate W disjoint from the selected family meets
\(N[R]\cup X\). Indeed the augmentation argument now gives U with
\[
                  f(U)+|W-(N[U]\cup X)|\le d+2.
\]
If \(U\subseteq R\) then at most two W sites are outside
\(N[R]\cup X\). In the other case \(f(U)=d+2\), so if W avoided
\(N[R]\cup X\) it would be contained in \(N[D]\). This is
impossible by the minimum size five or because W misses D
and only two sites of \(N[D]\) are outside D.

Delete R, keeping the A component \(F_2\). Its order is
\(\Omega(mr)\) because still \(\rho m-o(m)\) disjoint ears
survive, each with at least \(2r-1\) interior sites. Additional
losses lie in \(\partial R\). Also flag A and the retained near
region. The resulting damage is \(o(|F_2|)\). Every undamaged
nonempty set behind at most two sites consists of at most two
bivalents, since every incidence at the set was retained. Use
[marked patch supply](marked_hier.md#3-patch-supply-with-bounded-finite-traps)
at a uniform vertex. As before, joining the marks to one apex
is legitimate in the limit by the fixed-length hitting sets.
With positive probability a bounded neighborhood supplies a
patch with at least five sites. Avoid also neighborhoods of
all earlier selected patches, \(X\) and \(\partial R\), since
they occupy \(o(|F_2|)\) sites for each fixed neighborhood radius.
The resulting patch has the same boundary in \(F_1\), order at
most j eventually and misses \(N[R]\cup X\) as well as all
earlier selections. This contradiction proves linear supply.

Trim links in a linear family at first hits of A and last exits
from their own patch. The [conflict thinning](patch_fans.md#private-links-and-parity)
retains linearly many with supports disjoint including tips.
Every link has length at least h. For any pair the two links
plus the two passages give adjustable A-ears. In each triple
the largest shorter price is bounded by the sum of the other two
plus K. Apply [the unequal-price bound](fan_scales.md), since P
is globally longest, to obtain only \(o(m)\) such triples. This
final contradiction proves
\[
                  \lim_{R\to\infty}\limsup p_R/m=0.          \tag{E}
\]

## Conclusion

Use [the marked line argument](marked_hier.md#4-after-the-escape-estimate)
with (E). Its finite fragmentation uses the physical dyadic
exclusion, the two- and six-edge tests for clean bivalents and
the absence of undamaged finite sides behind one site. These
hold as established above. Its marked exclusions take place in
the line-rooted limit, so use the fixed-length hitting argument
for the common apex there. Consequently a uniform P site sees
no mark within any fixed distance in the limit.

For small fixed \(\eta>0\), the Thomas–Yoo cut and one-neighbor
cleaning in that argument retain P in an area of F within some
fixed distance \(R(\eta)\) of A, with \(O_\Delta(\eta m)+o(m)\)
incidence losses in F. The number of actual marks there is
\(o(m)\) by bounded residual degree. Thus, relative to H itself,
losses in that area are at most \(O_\Delta(\eta m)+o(m)\),
including the original damage and missing Y incidences. Linear
loss bounds its order by \(C_\Delta(1+O_\Delta(\eta m)+o(m))\),
impossible for small enough fixed η since it contains P. This
proves the path assertion and hence the graph theorem.

See also the [independent common-hub audit](one_hub_audit.md).
A longest path only for a prescribed pair in F is not sufficient
for the common-hub count. All choices within one slot, or within
one patch, are alternatives. Distinct supports are simultaneous
only under the disjointness conditions proved above.

[Separator and deduction review](fixed_review.md) and
[marked limit review](marked_hier_review.md) record independent
checks and the remaining dependence on prior written results.
In particular Section 1 of the marked lemma uses only physical
dyadic exclusion and the two clean-bivalent tests. Its Sections 3
and 4 use full common-apex dyadic exclusion on passing to the
limit. This distinction is needed even for two exceptional vertices.
