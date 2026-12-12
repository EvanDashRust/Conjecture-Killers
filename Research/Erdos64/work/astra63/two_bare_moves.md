# Two bare moves after a terminal triangle

Consider the physical prefix consisting of a triangle \(s,u,v\),
the edges \(ua,vb\), and a disjoint interval \(X\) with inputs
\(a,b\) and outputs \(x,w\). Only the inputs are shared with
the earlier piece. The same statement holds if we use two
clean approaches of lengths two and three to each input,
and exterior \(a,b\) paths of lengths three and four. Here
the approaches avoid the other input, and all exterior paths
have interiors outside \(X\). Assume the hypotheses on \(X\)
of [the one-move case](unprotected_triangle.md).

* The physical graph is simple with no square or octagon.
  The edges \(ab,xw\) are omitted from \(X\). The cap
  \(J=X+ab+xw\) is 2-connected. Only a whole side can
  meet every input-output path in at most two vertices,
  counting deletions of ports.
* All nonports in \(X\) have degree at least three.
  For any connected nonempty set of nonports with exactly
  two exterior neighbors, the paths between those neighbors
  with nonempty interior entirely in the set have length
  spread at least three. This follows in the least narrow
  core by the [two-contact estimate](unprotected_plus_two.md#six-edges-inside-a-two-contact-piece)
  when all interior incidences are retained.

As usual \(f_j,F_j\) denote shortest and longest paths from
\(s\) to \(j\) avoiding the other exit, and \(U_j\) the
unrestricted maximum. Write \(Z=f_x+f_w\).

**Claim.** At both exits \(j\),
\[
                 c_j=U_j+F_j-2Z\ge1 .
\]
Consequently \(\max U+\min F\ge2Z+1\) by choosing the
minimizer of \(F\). Also \(U_j\ge Z+1\) by integrality
and \(U_j\ge F_j\). Thus
\[
           O=\min(\max U+\min F,U_x+U_w-1)-2Z\ge1 .
\]

## The two small spreads

Fix the exit \(x\). Let \(d,L\) be the shortest and longest
lengths from either input to \(x\) in \(X-w\), allowing
the other input internally, and \(M\) the longest in \(X\).
Let \(\rho\) be the shortest from either input to \(w\)
in \(X-x\). Then
\[
 f_x\le2+d,\qquad F_x\ge3+L,\qquad
 f_w\le2+\rho,\qquad U_x\ge3+M .
\]
No \(a,b\) path in \(X\) can have length four or five,
by the exterior paths. Set
\[
            S=L-d,\qquad T=M-d-2\rho .
\]
By [complementary charts](chart_ports.md) a traversal
\(x,j,w,i\) exists, where \(i,j\) are the two inputs
in some order. Every such simple traversal has channel
lengths at least \(d,\rho,\rho\), respectively. Hence
\(T\ge0\), and \(c_x\ge S+T-2\). Suppose
\(S+T\le2\). No channel of any such traversal can be
varied by three with the others fixed. Nor can a portion
of any input-to-\(x\) path in \(X-w\) be varied by three.

Keep the union \(H\) of the \(a,b\) paths in \(X-w\).
It is a chain of blocks between the inputs and contains
\(x\). Indeed the chart doubling \(x\) gives an \(a,b\)
path through \(x\), so \(X-w\) is connected by connectivity
of \(J-w\). The block tree now gives the assertion.
Every component outside \(H\) in \(X-w\) has a single
attachment \(h\) in \(H\), and sees \(w\) by 2-connectivity
of \(J\). Call the edge \(hw\) or a transit from \(h\)
to \(w\) through such a component a contact. Every
nonedge contact varies by at least three. In particular
every contact at \(a\) or \(b\) is an edge, since it can
replace the corresponding channel at \(w\) in a traversal
\(x,j,w,i\). Its interior cannot occur elsewhere in
that traversal. Each input has degree at least two in
\(X\) by a chart doubling it.

## When neither input can precede the other

Suppose no simple path from either input to \(x\) in \(H\)
visits the other input. There are at least two blocks.
For each input \(i\) let \(K_i\) be its end block and
\(r_i\) the junction with the rest of the chain. Then
\(x\notin K_i-r_i\). Otherwise a two-fan at \(i\) to
\(x,r_i\) gives the forbidden order, as does a two-fan
to \(x\) and the other input in a single nonbridge block.
A bridge cannot accommodate three distinct sites.

Each \(K_i-r_i\) has a contact. For a bridge use degree
at \(i\). Otherwise, in the absence of contacts, any
component of \(K_i-\{i,r_i\}\) has just \(i,r_i\)
as exterior neighbors in \(X\), by 2-connectivity of
the block. Its transit can vary by three before continuing
from \(r_i\) to \(x\), impossible.

In fact **all contacts off \(x\) are edges**. Given a
contact at \(h\ne x\), link \(x,h\) by disjoint paths in
\(H\) to distinct inputs \(j,i\), respectively. Such paths
exist by Menger since after one deletion every component of
the chain contains a surviving input. If \(h\) is itself
an input use a trivial path there. The path from \(x\) to
\(j\) uses \(r_j\), so the \(h,i\) path misses \(K_j-r_j\).
Replace the final part from \(r_j\) by a path in \(K_j\)
through \(j\) to a contact site in \(K_j-r_j\). Use a
two-fan at \(j\), or end at \(j\) for a contact there.
Use that contact to \(w\), the specified contact back to
\(h\), and the \(h,i\) path. This is a traversal \(x,j,w,i\).
Thus the specified contact cannot vary by three.

In particular every bivalent of \(H\) off \(a,b,x\)
sees \(w\) directly, and so does either input if it has
degree one in \(H\). This recovers all requirements of
[the small-spread argument](triangle_exit.md#the-spread-s-is-at-least-two)
with \(H\) in place of the untrimmed graph. We give the details.

### Excluding \(S\le1\)

If \(x\) is a junction, each side from its input to \(x\)
consists of bridges with at most one triangle. Indeed spreads
add along the chain, and by the [width-one lemma](apex_width_one.md)
a nonbridge block with spread at most one is a triangle.
A triangle can occur only first, since otherwise its third
site and the site immediately before its entrance see \(w\),
giving a square. There is at most one bridge after a triangle,
by the same square at its far junction. A string of bridges
alone has length at most two, since three successive neighbors
of \(w\) give a square. Both sides thus have minima one or
two. If neither side has a triangle, or both minima are one,
the two sides supply distinct neighbors of \(x\) seeing \(w\).
Otherwise the minima total three or four and a triangle is
available, giving a forbidden four-edge \(a,b\) path.

Otherwise \(x\) is internal to a nonbridge block \(B\)
with chain ends \(p,q\). In \(B\) both spreads from
\(p,q\) to \(x\) are at most one by fixing the respective
approaches. On a cycle through \(p,q\), a first access
from \(x\) to a third site (possibly \(x\) itself) forces
both \(p,q\) within half an edge of the antipodal point,
by comparing the two arcs. Hence \(pq\) is an edge.
If all first accesses are at \(p,q\), both occur by
2-connectivity. Comparing each access with the other plus
the same arc would force either arc to have length at most
one, impossible.

Take paths from \(p,q\) to \(x\) avoiding the other site,
respectively. Prepending \(pq\) to either and comparing
with the other forces their lengths to agree, say at \(m\).
Both spreads are exactly one. In \(B-pq\) a path via
the other site would cost at least \(m+2\), so all lengths
from both sites to \(x\) there are fixed. This graph is a
block chain from \(p\) to \(q\), and \(x\) must be a
junction. Indeed a block with three distinct attachments
for \(p,q,x\) cannot have both lengths fixed, by the
same cycle comparison with zero spread. Every block on
the two arms is rigid, hence a bridge by the width-one
lemma with apex \(w\).

The two approach chains up to \(p,q\) are rigid as well,
since \(B\) already uses the full spread on each side.
Each is a nonempty string of at most two bridges. Using
\(pq\) and excluding lengths four and five forces both
strings to have length one. If \(m=1\), the route through
\(x\) now has length four. If \(m>1\), the first site after
\(p\) toward \(x\) and the input just before \(p\) both
see \(w\), a square. Thus \(S\ge2\).

### Excluding a tight traversal

We have \(S=2,T=0\), so every traversal \(x,j,w,i\)
is tight in all three channels. Its \(a,b\) part through
\(w\) has length \(2\rho\), giving \(\rho\ne2\).
If \(\rho=1\) both inputs see \(w\). Prepend the
other input and \(w\) to a longest clean input-to-\(x\)
route to obtain \(M\ge L+2>d+2\rho\).

Suppose \(\rho\ge3\). For either \(i\), every \(i,w\)
path inside \(K_i-r_i\) with its edges to \(w\) has length
\(\rho\), since it can serve as the last channel in the
construction above with the other end block. Use the
[tight first channel argument](unprotected_triangle.md#the-tight-first-channel).
Explicitly take the union of all these \(i,w\) paths.
A component left over in \(K_i-r_i\) attaches at one
site \(h\) of this union different from \(w\), since
\(K_i-r_i\) is connected. It also sees \(r_i\) by
2-connectivity of \(K_i\) (a bridge has no such
component). These are its only exterior neighbors in
\(X\) since all contacts there are direct. Reach \(h\)
from \(i\) in the union avoiding \(w\), vary the transit
through the component to \(r_i\) by three, then continue
to \(x\). This contradicts \(S=2\).

Thus the graph on \(K_i-r_i\) with \(w\) and these links
is a rigid block chain. Its internal bivalents see \(r_i\)
by degree, so it is a path by the width-one lemma.
Its initial site \(i\) also sees \(r_i\) by degree.
At length at least three its first and third sites give
a square through \(r_i\). This finishes the case.

## When a path visits both inputs

Suppose some \(a,x\) path in \(H\) visits \(b\), renaming
if necessary. Since \(ab\) is absent, \(S\ge2\), hence
\(S=2,T=0\). Every such path begins \(a,z,b\) with
fixed \(z\), by square exclusion, and likewise in reverse
if a path uses the reverse order. Again \(\rho\ne2\) by
the tight traversal, and \(\rho=1\) gives a square on
\(a,z,b,w\). Thus \(\rho\ge3\).

There is no contact at \(a\), since it would be an edge.
The first block at \(a\) is therefore a nonbridge. If
\(H\) has more blocks, its junction is strictly before \(b\)
on the path through \(b\). Replacing the part up to this
junction by a route of length at least two would make the
part up to \(b\) too long. The suffix cannot reenter the
first block without revisiting the junction. Thus \(H\)
is 2-connected.

In \(H-z\) every path from either input to \(x\) avoids
the other input and has length exactly \(d\), since
prepending the other input and \(z\) adds two. By the
block tree there is a meeting site \(r\), possibly \(x\),
separating the two input branches from one another, with
both routes to \(x\) passing through \(r\). Indeed a meeting
block with three distinct attachment sites is impossible by
the zero-spread cycle comparison above, and neither input
can be the meeting site. Write \(A,B\) for the components
of \(H-\{z,r\}\) containing \(a,b\), respectively.
The lengths from \(a,b\) to \(r\) in \(H-z\) are fixed
and equal by using a common continuation to \(x\). They
are at least two since a second common neighbor besides
\(z\) gives a square.

Only \(a\) in \(A\) sees \(z\). Otherwise go from \(a\)
in \(A\) to another neighbor of \(z\), then through \(z,b\)
and along a \(b,x\) path in \(H-z\) avoiding \(A\).
This makes the portion up to \(b\) too long. Likewise
only \(b\) in \(B\) sees \(z\).

Each of \(A,B\) has a contact. Otherwise, say \(A\)
has none. A component of \(A-a\) exists and sees only
\(a,r\) in \(X\), both by 2-connectivity of \(H\)
and the description of the neighbors of \(z\). Its transit
could vary by three on an \(a,x\) path, impossible.

**Every contact in \(A,B\) is direct.** If \(z\) has a
neighbor in \(H\) besides \(a,b\), there is an \(x,z\)
path avoiding both branches. Indeed the extra neighbor
is outside \(A,B\), and in the connected graph \(H-z\)
all sites outside \(A,B\) can reach \(r\) avoiding those
branches. Continue from \(z\) to \(b\), then in \(B\)
to any contact there, go to \(w\), return by any specified
contact into \(A\) and go to \(a\) inside \(A\).
This is a traversal \(x,b,w,a\). If \(z\) has only
\(a,b\) as neighbors in \(H\), then \(z\) has a contact
by degree. Go from \(x\) to \(r\) outside \(A,B\),
then through \(B\) to \(b\), then to \(z\), via its
contact to \(w\), and again by the specified contact
into \(A\) and on to \(a\). In either case any nonedge
contact in \(A\) contradicts tightness. Reflect for \(B\).

Finally \(H[A\cup\{r\}]\) is a block chain between \(a,r\)
since only these ends have exits in the 2-connected graph
\(H\). Its internal bivalents all see \(w\) directly.
It is rigid and thus a path by the width-one lemma.
Its first internal site sees \(w\), contradicting
\(\rho\ge3\). This proves the claim in both cases.
