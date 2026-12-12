# The smallest critical graph cannot have only rungs

Use the disjoint-mark case of the
[smallest critical graph](smallest_critical.md), with terminal
minimum \(d\) and maximum \(b=2d+1\). Fix a maximal chain
and use the [ordered steps](core_budget.md#the-steps-and-the-numbers).

**Theorem.** There is at least one region. That is, an end
with more than two marks, a disjoint interval or an active
overlap must occur. In conjunction with the
[central exclusion](critical_center.md#consequence-for-all-regions)
this leaves one or two regions.

Suppose there is none. Both ends have two marks. The
first and last steps are rungs at those marks, and they
are distinct by disjointness. Write \(k\ge2\) for the
number of rungs. The gaps between them are nonempty private
rail runs. In each gap take the two entire rails of the
[rail proof](paid_rails.md), allowing one stationary site.
Every moving rail or terminal arm has minimum \(m\) and
maximum \(2m-1+\sigma\). It is either a bare edge with
\(\sigma=0\), or nonbare with \(\sigma\ge1\) and spread at
least nine by the [private piece comparison](smallest_critical.md#the-underlying-graph).
Rungs use the longest available pair resource, of length one
or at least eleven.

## The budget and the rungs

Let \(\Sigma\) sum the surpluses of all four terminal arms
and all moving rails. Write \(h_1,h_k\) for the extreme
rung lengths. The [two-ended budget](core_budget.md#adding-the-estimates)
applies with the upper bound \(2(b-2d)=2\). Thus
\[
                    h_1+h_k-4+\Sigma\le2 .
\]
Both extreme rungs are unit edges, and \(\Sigma\le4\).
Every nonbare moving rail or arm has \(m\ge10-\sigma\ge6\)
by the spread. Every estimate \(O\) after a rung or \(I\)
after a gap is between minus one and three. Indeed each end
starts at least at minus one and these bounds propagate to
the point of joining with the other estimate. In particular
the clean sum \(H_0=F_1+F_2-2Z\) after any gap is at most
two by \(I\ge H_0+1\).

Call a gap bare if every moving rail is bare. Between unit
rungs a bare gap moves just one rail, since two moving edges
would give a square. It makes a triangle with the rungs.
Two consecutive such gaps among unit rungs are impossible,
since two triangles sharing the middle rung give a square.
The two opposite corners are distinct by freshness of sites
in the chain.

If there is any long rung, approach the first such rung from
one end and the last from the other. One approach has at most
two nonbare gaps, since the gap lists are disjoint and
\(\Sigma\le4\). On this approach there are at most three bare
gaps between unit rungs and at most one further bare gap to
the long rung. The initial \(H_0\) is at least minus two.
By the [clean sum bounds](critical_center.md#clean-sums-at-a-gap)
a single moving rail loses at most \(1-\sigma\) and two
moving rails give \(H'_0\ge\Psi-2\ge-2\) since
\(\Psi\ge O+1\ge0\). Rungs leave the clean sum unchanged.
Thus \(H_0\ge-6\) at the long rung, which yields
\(O\ge-6+11>3\). All rungs are therefore unit edges.

## Balance at either end

At a unit rung suppose the clean minima at sites \(i,j\)
are at most \(x,y\), respectively, and the clean maxima
at least \(2x-1,2y-1\), with \(x-y\ge5\). There can be
no further gap. For a gap let \(D_i,D_j\) be the moving
minima, zero for a stationary site, and \(B_i,B_j\) the
corresponding maxima, again zero when stationary.

If \(i\) moves, the new clean maxima are at least
\(2x-1+B_i,2x+B_j\). For the second use the path to
\(i\) and the rung before taking the rail at \(j\).
This is clean because the successor of \(i\) is fresh.
The new short sum is at most \(x+y+D_i+D_j\).
Thus \(H'_0\ge2(x-y)-3>2\). If only \(j\) moves, the
new clean minimum at \(i\) is at most \(y+1\) via the rung.
Extending the original long choices separately gives
\[
 H'_0\ge (2x-1)+(2y-1)+B_j-2(2y+1+D_j)
       \ge 2(x-y)-5>2 .
\]
These both violate the budget.

It follows that at either end both arms are bare or both
are nonbare. A mixed pair would have \(x\ge6,\ y=1\)
at its extreme rung. Call the former choice a bare end.
At least one end is bare. Otherwise all four surpluses are
used at the ends. Only one bare gap could occur, but then
both rails must move by disjointness of the marks, giving
a square.

At a bare end the first gap is nonbare, since its extreme
rung is already on the terminal triangle. If \(k\ge3\),
both rails in this gap must be nonbare. Otherwise let \(i\)
be the nonbare one of minimum \(m\). At the second rung
take \(x=m+1\) and \(y=1\) or \(2\) according as the
other rail stays or moves. The long clean choices give at
least \(2m+1\) at \(i\), and at least \(2y-1\) at \(j\).
For \(y=2\) use both the first rung and the moving edge on
the latter route. This violates the preceding balance test.

## A closing observation

Suppose the first gap at a bare end has two nonbare rails
of the same minimum \(m\). We obtain a contradiction in
either of these situations.

* Each rail has surplus one.
* Both have surplus at most two and the other end of the
  gap is also a bare terminal triangle.

The physical closing offsets for the two rails together
are two and three, and also four in the second situation.
Use the two unit rungs and optionally the two-edge route
through each available terminal. The rail interiors are
private and all four ends distinct.

Let \(D\) be the first dyadic strictly above \(m\).
At \(m=D-1\) use both minima and offset two. Otherwise
the [shifted comparison](core_detour.md#two-arms-on-the-same-side)
on each rail supplies \(D-1\) or \(D-2\). Indeed its
shifted lengths are at least \(m+1>D/2\) and at most
\(2m+3<2D\). The comparisons with the globally least
narrow graph are legitimate since each rail has all
interior degrees and the other alone supplies more than
the three omitted sites needed. In the second situation,
pair the two shifted choices and close with offset two,
three or four to \(2D\). In the first situation this also
works unless both choices are \(D-2\). Each rail then
also supplies \(D\), by its maximum \(2m\) if \(m\)
is dyadic and otherwise by the fusion comparison since
\(D/2<m\le2m<2D\). Use \(D,D-2\) and offset two.

## Finishing the short lists

First let \(k=2\). Name the two rails \(i,j\), with
minima \(m_i,m_j\). Both move. Write \(l_j,r_j\) for
the arm minima on rail \(j\) and \(\lambda_j,\rho_j\)
for their surpluses. Use both arms on \(j\) but switch
to \(i\) and back with the rungs. Maxima on this route
and minima on the straight route give
\[
 2(l_j+m_i+r_j)-1+\lambda_j+\sigma_i+\rho_j
                 \le 2d+1\le 2(l_j+m_j+r_j)+1 .
\]
If \(m_i>m_j\), then \(\sigma_i\ge1\), impossible.
Thus the minima agree. Both rails must be nonbare by
square exclusion. Their surpluses are at most two, and
at most one if the opposite end is nonbare. The closing
observation applies.

Now \(k\ge3\). At each bare end the adjacent gap uses two
nonbare rails. Each nonbare end uses two nonbare arms.
These pieces are distinct, so all four have surplus one
and all remaining gaps are bare. At a bare end combine
the terminal triangle and its double nonbare gap into
approaches to the next pair. At each site these give a
clean length \(L=m+1\) and another of length \(2L\),
using the corresponding rail of minimum \(m\) and the
extreme rung for the long choice. At a nonbare end the
two arms themselves give such lengths \(L,2L\) at their
respective sites.

Between the two resulting pairs there is at most one gap,
since two consecutive bare gaps are impossible. If there
is one, name the pairs \(a,w\) and \(z,w\), with unit
edges \(aw,az,zw\). Use \(L_i,2L_i\) from the left
and \(R_j,2R_j\) from the right. Then
\[
 2d\le L_a+1+R_z+L_w+R_w .
\]
But the two long routes using \(a,z,w\) and \(w,a,z\)
respectively have even lengths, each at most \(2d\).
Hence
\[
            2(L_a+R_w+L_w+R_z)+4\le4d ,
\]
a contradiction. These are separate simple paths using
clean approaches and distinct sites in each triangle route.

With no remaining gap, both ends are bare since \(k\ge3\).
At the common pair the unit rung gives, for either order
\(i,j\),
\[
             2L_i+1+2R_j\le2d+1\le2L_j+2R_j+1 .
\]
Thus \(L_i=L_j\), so the two first rails have equal
minima and surplus one. The closing observation again
applies, completing the proof.
