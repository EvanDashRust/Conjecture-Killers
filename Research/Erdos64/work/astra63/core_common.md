# Exactly one common site in the projected core

Use the [core reduction](core_detour.md) of a connected
dyadic-free narrow two-terminal graph chosen first of least
order and then with fewest edges, in its 2-connected case.
This note excludes the configuration
\[
                            L\cap R=\{x\}.
\]
Here are the inputs used from that reduction.

* The connected physical core \(K\) has no square or octagon,
  and all sites off \(L\cup R\) have degree at least three
  in \(K\). Each side has at least two sites. After deletion
  of one vertex each component meets both surviving sides.
  Further two-site separators are allowed.
* Inequality (1) there gives, for each simple crossing of
  length \(h\) from \(i\in L\) to \(j\in R\),
  \[
  z_{ij}\le h\le 2z_{ij}+2-\sigma_i-\tau_j,\qquad
  z_{ij}=d-a_i-b_j.
  \]
  The surpluses are nonnegative integers, and the crossing
  can contain other marked sites internally.
* If either side has at least three sites then the common
  site is a leaf, by the minimality argument there.
  We use impossibility 2 there for the final triangle.

Put \(\epsilon=-z_{xx}\). The trivial crossing of length
zero gives \(\epsilon\in\{0,1\}\) and
\(\sigma_x+\tau_x\le2-2\epsilon\).
For \(i\in L-\{x\}\) and \(j\in R-\{x\}\) write
\[
         p=z_{ix},\qquad q=z_{xj},\qquad
         z_{ij}=p+q+\epsilon .
\]
In particular \(p,q\ge0\) since the routes to \(x\)
have positive length.

## A forbidden entry to a block

In \(K-x\) consider a nonbridge block \(B\) containing
such an \(i,j\). No path from \(x\) can have its first
contact with \(B\) at \(v\ne i,j\).

In fact, such an approach followed by a path in \(B\)
from \(v\) through \(i\) to \(j\) gives a simple
\(x,j\) crossing. The latter path exists by a two-fan
from \(i\) to \(v,j\). Likewise one can pass through
\(j\) on the way to \(i\). The two comparisons on
separate paths give
\[
  2q+2\ge 2+p+q+\epsilon,\qquad
  2p+2\ge 2+p+q+\epsilon.
\]
The first two units come from going at least one edge to
\(v\) and at least one more to the first of \(i,j\).
Thus \(\epsilon=0\), \(p=q\), and the edges
\(xv,vi,vj\) all exist.

Now take a simple \(i,j\) path in \(B-v\), of length
\(k\), available by 2-connectivity. Its length is at least
\(2p\), and prepending \(x,v,i\) gives \(2+k\le2p+2\).
So \(k=2p>0\). The two-edge route \(i,v,j\) gives
\(2p\le2\), whence \(k=2\), a square with this route.

## The leaf case

Suppose \(x\) has just one neighbor \(w\).
The connected graph \(K-x\) has at least two sites since
the other two sides are disjoint and nonempty. Take a leaf
block away from \(w\) and let \(v\) be its junction
towards \(w\). If there is only one block use it and
\(v=w\). In either case the rest of this block is a
component of \(K-v\) disjoint from \(x\), so contains
an \(i\) and a \(j\) as above. They are distinct, ruling
out a bridge. A path from \(x\) first meets this block
at \(v\), contradicting the forbidden entry. This proves
the assertion whenever either side has at least three sites.

## Two sites on each side

It remains to consider \(L=\{x,i\}\), \(R=\{x,j\}\).
The graph \(K-x\) is connected since each component
would have to contain both \(i,j\). When there is a cut separating
them there, use the next section. Otherwise they belong
to one block \(B\), possibly the bridge \(ij\).

The only first contacts from \(x\) to this block are
\(i,j\), by the forbidden entry. Both contacts occur.
Indeed deleting \(j\) requires the component at \(i\)
to contain \(x\), and the reverse argument works too.
Take any two such approaches with lengths \(\alpha,\beta\)
to \(i,j\) respectively. For any simple \(i,j\) path
in \(B\) of length \(k\), concatenating separately gives
\[
  \alpha+k\le2q+2,\qquad \beta+k\le2p+2,\qquad
  k\ge p+q+\epsilon.
\]
Consequently \(\alpha+\beta\le4-2\epsilon\). The two
approaches give an \(i,j\) walk of length
\(\alpha+\beta\), so \(p+q+\epsilon\le\alpha+\beta\)
by erasing loops. It follows that
\[
          k\le p+q+2-(\alpha+\beta)/2\le4 .
\]

Every component off \(B\) in \(K-x\) attaches to
\(B\) at a single site and sees \(x\). Otherwise removing
its attachment would strand a component meeting neither side.
Thus all these attachments are at \(i,j\), and no site of
\(B-\{i,j\}\) sees \(x\). All internal sites retain
degree at least three in \(B\). If \(B\) is a nonbridge,
the [nested spread estimate](nested_spread.md) gives two
simple \(i,j\) paths in \(B-ij\) differing by at least
six, impossible. Therefore \(B\) is the single edge \(ij\).

Likewise a nonempty component off \(B\) attached at \(i\)
would give two approaches to \(i\) differing by at least six.
To apply the same estimate, keep this component, its links to
\(i,x\) and the two sites \(i,x\). Its internal degrees
are retained. Completing by \(ix\) gives a 2-connected
graph. After deleting one contact the component reaches the
other, and after any internal deletion a stranded part would
also be stranded in \(K\) with neither color. This contradicts
\(\alpha\le3\). The case at \(j\) is identical.
Both approaches are therefore edges and \(K\) is exactly
the triangle \(x,i,j\).

## More than one block between the other marks

Here suppose \(K-x\) has a separating vertex between \(i,j\).
This section does **not** assume the absence of interior
separators. The blocks traversed from \(i\) to \(j\) form a
chain of \(k\ge2\) blocks \(B_1,\ldots,B_k\), with bridges
included. Use the two chain contacts as the ends of each
block. Write \(D_r,B_r^*\) for the shortest and longest
lengths through it, \(g_r=B_r^*-D_r\), and \(D=\sum D_r\).
Thus \(D\ge p+q+\epsilon\).

Every component hanging off this chain in \(K-x\) has just
one attachment \(u\) in the chain and also sees \(x\),
by the one-deletion hypothesis in \(K\). Its interior
vertices have full degree. With contacts \(x,u\) it gives
an approach from \(x\) to \(u\) of length at least eleven
by [nested spread](nested_spread.md). The required completion
is 2-connected since a part stranded away from the contacts
by deleting one vertex would miss both colors in \(K\).

Let \(v\) be the junction of \(B_1\) towards \(j\).
There is an approach from \(x\) to some \(y\in B_1-v\)
avoiding the chain until \(y\). Indeed after deleting \(v\),
the component at \(i\) must see the right mark \(x\), since
\(j\) cannot be reached without passing \(x\). Take the
first contact of such a path with the chain. For **any** such
approach of length \(\alpha\), we can reach \(v\) inside
\(B_1\) through \(i\) at additional cost at least \(D_1\).
This uses a two-fan if \(y\ne i\), in which case we gain at
least one further edge. Continue by longest transits in the
other blocks. This gives
\[
             2q+2\ge\alpha+D+\sum_{r>1}g_r .
\]
In reverse obtain \(2p+2\ge\beta+D+\sum_{r<k}g_r\).
In particular \(\alpha+\beta\le4\), excluding all hanging
components at nonjunction sites of either end block.
For a bridge this forces \(xi\), respectively \(xj\).

For a nonbridge end block every bivalent interior site must
therefore see \(x\) directly. The [width-one lemma](apex_width_one.md)
gives \(g_r\ge1\), with equality only for a triangle.
Moreover its approach estimate gains at least one extra unit
even when the contact is \(i\) or \(j\), since we can use
the longest transit in that block. In sum each nonbridge
end costs at least two units over the bound \(2D+2\)
on the two approaches together. Since
\(2p+2q+4\le2D+4\), at most one end is a nonbridge.

If exactly one is a nonbridge, say the first, it is a triangle
and equality is necessary. Both comparisons have lower bound
\(D+2\), so \(p=q\) and \(D=2p\). But \(xj\) gives
\(q\le1\). There are just two blocks, a triangle and a
bridge. The third vertex of the triangle sees \(x\), giving
a square with \(x,j,v\).

If both ends are bridges, \(p,q\le1\). Hence \(D+1\le4\).
For two blocks there is a square through \(x\) and the
junction. For three, \(4\ge 1+D+g_2\)
forces \(D=3\) and \(g_2=0\). The middle block has
a direct edge and no longer alternative, so all are bridges. Each junction must see
\(x\) directly since no hanging component can exist when
every \(x,i\) path costs at most four (append the chain
segment to \(i\)). Again there is a square. This proves the
exclusion in the remaining case.

## The two physical offsets

The edge \(ij\) gives \(p+q+\epsilon\le1\).
The length-two routes between \(i,x\) and \(x,j\) give
\[
               \sigma_i+\tau_x\le2p,\qquad
               \sigma_x+\tau_j\le2q .
\]
Also \(a_x-a_i=p+\epsilon\) and
\(b_x-b_j=q+\epsilon\).

If \(\epsilon=0\), at least one of \(p,q\) vanishes.
By reflection take \(p=0\). The two left arms have equal
minima, with \(\sigma_i=0\) and \(\sigma_x\le2\).
Use this pair if \(\sigma_x\le1\). Otherwise
\(\sigma_x=2\), so \(q=1\) and \(\tau_x=\tau_j=0\).
Now use the right arms, whose minima differ by one.
If \(\epsilon=1\), both \(p,q\) vanish, all four
surpluses vanish and the minima on each side differ by one.
In every case the corresponding same-side sites have routes
of lengths one and two in the triangle. Each route is physical
and misses the two arm interiors, and the two routes are
used separately. These are precisely the alternatives ruled
out by impossibility 2 of the [core reduction](core_detour.md).
