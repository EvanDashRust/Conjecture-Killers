# A critical arm at a vanishing disjoint first interval

Use the hypotheses, notation and physical setting of the
[weighted first interval](weighted_first.md) in the 2-connected
branch of the [least narrow graph](core_detour.md). In
particular the arms are actual private pieces, including
the single edge when bare. The side tested here is the left
side. A bare arm has minimum one and surplus zero.

**Theorem.** If every nonbare arm on this side has
\(\sigma_i\ge1\), then
\[
           U_x+U_w\ge 2Z+2,\qquad
           \max U+\min F\ge2Z+1,\qquad O\ge1 .
\]
Consequently a vanishing outgoing bound at such a first
interval requires an actual nonbare arm of maximum
\(2a_i-1\). By the [arm estimate](core_detour.md#core-and-arms)
this piece has two leaf ends. No condition of uniform degree
on the whole graph is imposed.

We use two physical tests on any two distinct marks. If
both arms are bare then their sites have no two-edge route
in the core, since that would give a square through the
terminal \(s\). Also, two nonbare arms of the same minimum
\(m\), both of surplus one, cannot have a two-edge route
between their sites in the core. Here is the second test.

Both maxima equal \(2m\), so \(m\ge3\) by the
[six-edge bound](unprotected_plus_two.md#six-edges-inside-a-two-contact-piece)
on any nonempty component of the arm interior. Such a
component sees both contacts by 2-connectivity of the
original graph. Each arm supplies a dyadic length
and one less or two less than a dyadic by the fusion and
shifted comparisons in [that proof](core_detour.md#two-arms-on-the-same-side).
The comparisons require nonadjacent ends with no common
neighbor and an order increase of at most three over an arm.
These conditions hold since the minimum is at least three
and the other arm alone has a path of at least six edges.
All sums below close by the
exterior two edges. If \(m\) is dyadic, the shifted
comparisons give lengths \(2m-1\) or \(2m-2\). Use one
\(2m-2\) with the other maximum, or use two lengths
\(2m-1\). Otherwise let \(D>m\) be the next dyadic.
For \(m=D-1\) use both minima. For \(m\le D-2\),
the unshifted comparison supplies \(D\) in each arm and
the shifted one supplies \(D-1\) or \(D-2\), since
\(2m+2<2D\). Use one \(D-2\) with the other \(D\),
or use two lengths \(D-1\). These cycles are simple
because the arms share only the source, and the exterior
route avoids the arm interiors and the source.

## Two unrestricted lengths

Assume henceforth that every nonbare arm has positive surplus.
Take the two charts in the [weighted proof](weighted_first.md#the-two-unrestricted-paths),
with orders \(x,d,w,c\) and \(w,c,x,d\). Retain its
notation \(z_i=f_x-a_i\) and \(p_i=f_w-a_i\). In the sum
of the traversals with the long arms attached, reserve one
copy each of \(xd,wc\), and charge the other four channels
their lower bounds. Thus
\[
      U_x+U_w\ge2Z-2+\sigma_c+\sigma_d
                        +\ell_{xd}+\ell_{wc}+e ,
\]
where \(\ell\) denotes the actual reserved lengths, and
\(e\ge0\) the excess of the other four channels over
their bounds. A sum of at most \(2Z+1\), with either
arm nonbare, would require both reserved lengths one and
\(e=0\). Then \(z_d,p_c\le1\) and
\(z_c+p_d=z_d+p_c\le2\). All four tight channels are
positive, forcing four edges and a square.

For two bare arms put \(z=z_c=z_d\), \(p=p_c=p_d\).
Both are positive. Each exit has three channels incident
to it counting both traversals, including both mark types.
The sum above is at least \(2Z+z+p-2\). Whenever
\(z=1\), the three channels at \(x\) incur at least one
additional unit since the two marks cannot both see \(x\).
The same holds for \(p=1\) at \(w\). Including these
extra units gives \(U_x+U_w\ge2Z+2\) in every case.

## Bounds when the clean sum is small

Name the exits so that \(F_x=\min F\). Suppose
\(\max U+F_x\le2Z\). Write
\[
       B=F_x-f_x+1,\qquad r_i=B-a_i .
\]
Every clean \(x,i\) length lies in
\([z_i,z_i+r_i-\sigma_i]\), so \(r_i\ge\sigma_i\).
Let \(S_i\) be the maximum of these lengths. For a simple
traversal \(x,d,w,c\) let \(e\) be its total channel
excess over \(z_d,p_d,p_c\). Direct comparison of the
traversal with a longest arm at \(c\) against \(F_x\),
then using \(F_x\ge2a_d-1+\sigma_d+S_d\), gives
\[
 \begin{aligned}
       2r_d-r_c+e+\sigma_c&\le2,\\
       S_d&\le z_c+2-\sigma_c-\sigma_d-e .
 \end{aligned}                                                   \tag{1}
\]
Likewise any \(w,c,x,d\) traversal with total excess
\(e'\) over \(p_c,z_c,z_d\) gives
\[
                 S_c\le p_d+2-\sigma_c-\sigma_d-e'.             \tag{2}
\]
These formulas permit other marks inside the channels.

Use the trimmed graph \(H\) of \(E-w\) with its contact
sites, as in [the branch construction](weighted_first.md#branches-after-removing-the-other-exit).
A contact to \(w\) has shortest and longest lengths \(k,T\)
with \(T\ge2k-1\), and every nonedge contact has
\(T-k\ge3\). For the latter the
[six-edge argument](unprotected_plus_two.md#six-edges-inside-a-two-contact-piece)
suffices. The same argument applies to any connected ordinary
interior with just two contacts, using 2-connectivity of
\(E+xw\) and full interior degrees. A leaf interior below
means the block minus its junction towards the other blocks.

## Two leaf interiors away from \(x\)

Let \(C,D\) be two such leaves with junctions \(v,u\).
Both interiors contain marks and contacts. For every choice
of marks \(c,d\) in these interiors both traversal orders
\(x,d,w,c\) and \(x,c,w,d\) are available, as in
[the two-leaf proof](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit).
In particular any contact in either interior can be used,
and the final leg from \(w\) may follow any path in that
leaf interior after the contact.

The values \(r_c,r_d\) must agree. Indeed \(r_d>r_c\)
would give \(r_c=0,\sigma_c=0\) by (1). Then \(c\)
is bare, \(B=1\) and \(a_d\le0\), impossible. Reverse
the labels for the other direction. Write \(r\) for
their common value, the same for every mark in both
interiors. All these marks have the same minimum and
\[
                \sigma_i\le r,\qquad r+\sigma_i\le2 .
\]
Every contact in the two interiors is an edge, since varying
a nonedge alone would give \(e\ge3\) in (1).

If any arm here is nonbare, it has \(r=\sigma_i=1\).
Its minimum exceeds one by the six-edge bound, so all
these arms are nonbare and all have surplus one. The clean
lengths from \(x\) to their marks are rigid and the same.
A leaf therefore cannot contain two marks, since a two-fan
would let a route from the junction pass one to reach
the other. In a nonbridge leaf, all internal bivalents
off the junction and mark see \(w\) by degree and the
contact conclusion. The [rigid-block lemma](apex_width_one.md#rigid-parts)
then contradicts rigidity. Both leaves are bridges, so
both marks see \(w\), excluded by the surplus-one test.

Thus all these arms are bare. Write \(z=f_x-1\),
\(p=f_w-1\), their common channel bounds. The clean
lengths from \(x\) to these marks range from \(z\) to
at most \(z+r\), with \(r\in\{0,1,2\}\).

### Number of marks in a leaf

Each leaf interior contains just one mark. For \(r=0\)
this follows by rigidity. For \(r=2\), (1) makes every
traversal tight. In particular every path from \(w\) to
a mark staying in the leaf interior after its contact has
length \(p\). Two marks there would be adjacent, since
a route from \(x\) through one to the other leaves at
most two edges between them and two are forbidden. From
\(w\) reach the first of these marks and then use the edge
to the other. The two lengths cannot agree.

Suppose \(r=1\) and two marks \(c,c'\) occur in \(C-v\).
They are adjacent by the same fan argument. There cannot
be three such marks, since three pairwise adjacent bare
marks make a square with \(s\). Delete the edge \(cc'\)
from \(C\). What remains is a chain of blocks between
\(c,c'\). No route from \(v\) to one mark can meet
the other there. The part between marks would have at
least two edges, exceeding the clean spread after a prefix
from \(x\). Thus every route from \(v\) to either mark in
the chain can be extended by \(cc'\). With a fixed prefix
from \(x\), all these routes are rigid and their lengths
agree. Therefore \(v\) must be a junction. Otherwise it is
internal to a nonbridge block of the chain with distinct
chain ends \(j,k\). The routes in that block from \(v\)
to \(j\), and those from \(v\) to \(k\), are separately
rigid by appending fixed tails to the corresponding marks.
Two-fans give paths in orders \(v,j,k\) and \(v,k,j\),
so each rigid length would exceed the other. All internal bivalents of
nonbridge blocks along the halves see \(w\), so by the
rigid-block lemma both halves are paths. If longer than
one, their first sites see both \(v,w\), a square.
Hence \(C\) is a triangle with both marks and at least
one of them, say \(c\), sees \(w\). Then \(p=1\)
and \(d\) cannot see \(w\). In \(x,d,w,c'\) use
\(w,c,c'\) last. The last two channels each have excess
at least one, violating (1) at \(r=1\).

### Shape of the leaves

For \(r\le1\), any nonbridge leaf is a triangle by
[width one](apex_width_one.md), since all internal bivalents
off its mark and junction see \(w\). For \(r=2\), if
either mark sees \(w\), tightness forces both to see it,
a square. So both leaves are nonbridges. We show they
are triangles as well.

In the graph on \(C-v\) with \(w\) and all its contact
edges, every \(w,c\) path has length \(p\). Keep the
chain of blocks formed by their union. Any component off
this chain attaches at a single site \(j\ne w\), since
each neighbor of \(w\) lies on such a path by connectivity
of \(C-v\). It must see \(v\) by 2-connectivity of
\(C\). All its sites are ordinary with degrees retained,
since the only possible contacts there to \(w\) are
edges and the sole mark is \(c\). Thus its two-contact
lengths between \(v,j\) vary by at least three. These
can precede a fixed \(j,c\) tail of the chain avoiding
\(w\), and follow a fixed \(x,v\) prefix. This violates
the clean spread. Hence there is no such component.
The rigid chain between \(w,c\) has every internal
bivalent of any nonbridge block seeing \(v\), so it
is a path. All its internal sites see \(v\), and \(c\)
does too by degree in the nonbridge \(C\). Three
consecutive neighbors of \(v\) are impossible by square
exclusion. Thus the path is \(w,h,c\), and \(C\)
is a triangle. Apply the same reasoning at \(D\).

Two bridges give two marks seeing \(w\). Two triangles
\(c,h,v\) and \(d,j,u\) give edges \(hw,jw\) by
degree, hence a square for \(u=v\) and the octagon
\(s,c,v,h,w,j,u,d,s\) otherwise. This leaves only
\(r=1\) with a triangle \(c,h,v\) and bridge \(d,u\).
Here \(dw,hw\) are present, so \(p=1\).
Every \(x,v\) route has length \(z-1\) by varying
the last part in the triangle. In \(x,d,w,c\) use
the last channel \(w,h,c\), exhausting the allowed unit
of excess. This forces every \(x,u\) route to have
length \(z-1\). If \(v=u\) there is a square.
Otherwise an \(x,u\) path cannot use \(v\), by the
equal lengths. Now finish with \(u,d,w,h,v,c\) to
exceed the allowed excess, a contradiction.

## The exit in one leaf

If there are multiple blocks but no two leaf interiors
away from \(x\), there are just two leaves \(C,D\),
with junctions \(v,u\) and \(x\in D-u\). Use a mark
\(d\in D-u\) and a mark \(c\in C-v\) permitting a
traversal \(x,d,w,c\). This choice exists by
[the exit-leaf argument](weighted_first.md#the-chosen-exit-inside-a-leaf).
A contact in \(C-v\) at \(h\) has lengths \(k,T\).
Let \(t\ge2\) be the longest \(x,v\) length. As in
that argument, use the two orders \(v,h,c\) and
\(h,c,v\), allowing \(h=c\). Preceding the first
with a longest route from \(x\) and using the second
in a traversal \(w,c,x,d\) gives
\[
        t+1+p_c-k\le S_c\le p_d+2-\sigma_c-\sigma_d-e',
                    \qquad e'\ge T-k .
\]
Thus
\[
 r_d-r_c=p_d-p_c\ge t-2+\sigma_c+\sigma_d .
\]
A positive difference is impossible by (1) as in the
two-leaf case. Hence \(t=2\), both marks are bare,
and every inequality in this comparison is tight.
The block \(D\) is a triangle \(x,d,u\) with \(u=v\).
Indeed a nonbridge between \(x,u\) has maximum at
least two and can have maximum two only in a triangle
by square exclusion. In the traversal through \(x\)
the \(c,x\) and \(x,d\) channels must both attain their
bounds since \(e'=T-k\). The latter is the edge \(xd\)
after entering from \(u\), whereas the former passes
through \(u\). Their lower bounds agree since both
arms are bare, a contradiction.

## One block

If \(H\) is 2-connected return to the originally chosen
chart marks \(c,d\). A path from \(x\) through \(c\)
to \(d\) exists by a two-fan. The portion between the
marks has length at most \(2-\sigma_c-\sigma_d\)
by (1). Length two would require both arms bare and
is then forbidden. Thus all such paths use the edge
\(cd\). Remove that edge. The two charts survive,
since their channels have no other selected port
internally. The resulting chain from \(c\) to \(d\)
has multiple blocks, and \(x\) cannot lie in the
interior of the end block at \(c\), by precisely the
same path-through-\(c\) argument.

The order \(w,c,x,d\) supplies a contact in that
leaf interior. If \(x\) lies inside the leaf at \(d\),
use the preceding exit-leaf proof with the selected
traversal \(x,d,w,c\). Otherwise the same traversal
supplies a contact in the other leaf interior, and the
two-leaf proof applies. Only an edge between marked
sites was removed, so all degrees used at ordinary
sites are retained. Every path or cycle used is still
physical in the original graph. This finishes the proof.
