# The matching alternative without 3-connectivity of the cap

Use a disjoint interior interval \(X\) of the [least narrow
graph](core_detour.md). The hypotheses used here are as follows.

* The physical graph \(X\) has four distinct ports \(a,b\)
  and \(c,d\), with \(ab,cd\) absent. Its completion \(J\)
  by these edges is 2-connected. The only separators of the
  sides in size at most two are the sides themselves. Deletion
  of ports counts.
* Each nonport retains all its neighbors in the ambient
  2-connected graph and has degree at least three. We use
  minimality through two consequences for a nonempty connected
  set of nonports with exactly two or three exterior neighbors.
  For two, the maximum length through the set is at least
  twice the minimum minus one. For three, any two proper
  maxima sum to at least twice any one proper minimum, using
  only paths with nonempty interior in the set. See the
  [three-contact proof](three_port_sums.md) for both. A single
  physical edge also satisfies the two-contact estimate.

Write \(d_{ij},L_{ij}\) for minimum and maximum lengths
of proper crossings (no internal port), and \(M\) for the
maximum length of any simple crossing. Use \(A\) for the
smaller matching sum of proper minima, \(B\) for the larger
matching sum of proper maxima, and \(\ell=\min L_{ij}\).
All four types exist by deleting the unused ports. Under these hypotheses the
[matching alternative](transition.md) is
\[
                    \max(M+\ell,B)\ge2A.
\]

## The short type and its attachments

Suppose both estimates fail. Choose names with
\[
 \ell=L_{ac},\quad u=d_{ac},\quad p=d_{bc},\quad
 r=d_{ad},\quad q=d_{bd},\quad \delta=\ell-u .
\]
Interchange the sides if necessary to have \(r\ge p\).
No [chart](chart_ports.md) omits \(ac\). Otherwise its
traversal costs at least \(p+r+q\ge2A-u\). By complementary
charts there are therefore simple traversals in the orders
\[
                    a,c,b,d\qquad\text{and}\qquad c,a,d,b .
                                                               \tag{1}
\]
As \(2A=u+p+r+q-|u+q-p-r|\), these give
\[
       p,r>\ell+|u+q-p-r|,\qquad q\ge\max(p,r)+\delta+1 .
                                                               \tag{2}
\]

Let \(T\) be the union of all \(a,c\) paths in
\(X-\{b,d\}\), a chain of blocks from \(a\) to \(c\).
It includes every edge between its vertices. Every site of \(T\) is on
an \(a,c\) path, and each component outside the chain in
\(X-\{b,d\}\) has at most one attachment to the chain.
These facts follow from the block decomposition, with bridges
included as blocks. Neither \(b\) nor \(d\) sees \(T\)
directly. At an internal neighbor use a proper \(a,c\) path
through it to contradict \(p,r>\ell\), and at an end use
the absent edges or the same bounds.

Every component outside \(T\) just described has at least two
exterior neighbors by 2-connectivity of \(J\), all among
\(b,d\) and its possible attachment \(v\in T\). Thus the
possible neighborhoods are
\[
             \{v,b\},\quad \{v,d\},\quad
             \{v,b,d\},\quad \{b,d\}.
\]
Call the third kind mixed. A route in a component between two
contacts uses only its interior vertices internally.

In either traversal (1), no leg at \(d\) can pass through a
component with contacts \(v,d\) alone. Its attachment cannot
be \(c\), already used in the initial channel. A path in
\(T\) from \(a\) to \(v\) avoiding \(c\) can cost at most
\(\ell-1\) by truncation. Thus the minimum of this contact
is at least \(r-\ell+1\). Taking its maximum gains at least
\(r-\ell\) over the minimum. The substitution is private
because the component has only two contacts. Either traversal
then gives
\[
       M+\ell\ge u+q+\min(p,r)+r\ge2A.
\]
A component with contacts \(b,d\) alone likewise gains at
least \(q-1\ge r-\ell\) if used there.

In particular the \(a,d\) leg in the second traversal
leaves \(T\) at some \(v\ne c\) through a mixed component
\(W\). The \(c,b\) leg in the first leaves at \(w\ne a\)
through a component \(W'\), possibly the same component.
Once either leg leaves \(T\) it stays in the indicated
component until reaching its port, by the unique attachment.

## When the two approaches are disjoint

First suppose \(T\) has more than one block. The approach
from \(a\) to \(v\) in (1) stays in the first block
off its junction, because the preceding \(c,a\) route
used every junction. Likewise \(w\) and the approach from
\(c\) lie in the last block off its junction. In particular
these two approaches are disjoint. The same disjointness
holds for a single block if \(v=a\) or \(w=c\).

In any of these cases \(W,W'\) are distinct. A further
component meeting \(b,d\) would give a chart omitting
\(ac\), by using the indicated approaches with their legs
and the independent \(b,d\) route. Also \(W'\) must be
mixed. Otherwise the last \(d,b\) leg of the second
traversal must use \(W\), by the preceding exclusions,
and cannot return to \(T\) since \(v\) has been used.
That traversal from \(a\) through \(d\) to \(b\) could
then continue by reversing the first traversal's \(c,b\)
leg, again omitting \(ac\).

For any mixed component at \(v\) with an independent
\(b,d\) route in another component, write \(P,Q\) for its
proper \(v,b\) and \(v,d\) maxima. We have \(P+Q\ge2q\).
Write \(s_v,t_v\) for unrestricted maxima in \(T\) from
\(a,c\) to \(v\) respectively, allowing length zero
at a coincident endpoint. Then
\[
 M\ge q+\max(s_v+P,t_v+Q),\qquad
 2M\ge4q+s_v+t_v,\qquad s_v+t_v\le 2u-2\delta-2 .       \tag{3}
\]
The last inequality uses \(M+\ell\le2(u+q)-1\).
Also \(s_v+t_v\ge u\) by splitting a path through \(v\).

If \(v\ne a\), let \(h\) be the length of the approach
from \(a\) to \(v\) in the second traversal. We have
\(t_v\ge u+h\), hence \(Q\le q-h-\delta-1\) by (3)
and \(P\ge q+h+\delta+1\). A path from \(c\) to \(v\)
avoiding \(a\) costs at least \(u-h\) by concatenation
and loop erasure. Thus \(L_{bc}\ge u+q+\delta+1>A\).
If \(w\ne c\), the reflected argument gives
\(L_{ad}>A\). When both apply this contradicts \(B<2A\).

It remains here to treat an attachment at an end, say
\(v=a\), by reflection if necessary. Every component with
contacts \(z,b\) alone must have \(z=a\), since otherwise
use \(c\) to \(z\) avoiding \(a\), then to \(b\),
the independent \(b,d\) route in \(W'\), and \(d\) to
\(a\) through \(W\), omitting \(ac\).
If \(w=c\), the reflected restriction holds for all
components with contacts \(z,d\) alone. Then all internal
sites of \(T\) retain their degrees and \(\ell\ge2u-1\).
Indeed take a shortest \(a,c\) route, using the two-contact
comparison on its internal component after removing the ends
or using the direct edge. This contradicts (3) and
\(s_v+t_v\ge u\).

If \(w\) is internal and \(T\) is one block, two-fans
give \(s_w,t_w\ge u+1\), impossible by (3). Otherwise
let \(C\) be the last block at \(c\) with junction \(j\).
Every component with contacts \(z,d\) alone has
\(z\in C-j\). Otherwise take \(a\) to \(z\) outside
\(C-j\) and then to \(d\), with \(c\) to \(w\)
inside \(C-j\) and then to \(b\), and use \(W\)
between \(b,d\), omitting \(ac\). Consequently the
initial chain from \(a\) to \(j\) has full internal
degrees. If its distance is \(l\), its maximum is at
least \(2l-1\) as above, so \(\delta\ge l-1\).
In \(C\), take paths from \(j\) through \(c\) to
\(w\), and from \(c\) through \(j\) to \(w\).
This gives \(s_w+t_w\ge u+1+(u-l)+1\), contradicting
(3). This finishes the disjoint-approach cases.

## The single block and one mixed component

Now \(T\) is 2-connected and \(v\) is internal.
By the same two-fan use of (3), no independent component
meeting \(b,d\) exists. In particular \(W\) is the only
mixed component. Every component with contacts \(z,d\)
alone must have \(z=c\). Otherwise a path in \(T\) from
\(c\) through \(a\) to \(z\), then the contact to
\(d\), followed by a \(d,b\) route in \(W\), would give
the forbidden two-contact substitution in (1).
Thus the second traversal in (1) includes a simple
\(v,d,b\) route internally in \(W\) apart from the three
named sites. Indeed the last leg cannot return via \(v\).

Call a site \(z\in T\) marked if a component has contacts
\(z,b\) alone. A key restriction is
\[
 \text{There are no disjoint paths in }T
 \text{ from }a\text{ to }v\text{ and from }c
 \text{ to a marked site}.                              \tag{4}
\]
Otherwise concatenate the first path, the \(v,d,b\) route,
the contact from \(b\) and the reversed second path to
omit \(ac\). This includes the case of a trivial second
path, so \(c\) is unmarked. Only marked sites can lose
degree in \(T\) off \(a,c,v\).

Write \(X_0,Y_0\) for the maximum lengths of the \(a,v\)
and \(c,v\) paths in \(T\) avoiding the other end.
Again let \(P,Q\) be the proper maxima from \(v\) to
\(b,d\) within \(W\). The three-contact estimate still gives
\(P+Q\ge2q\), independently of (3).
If \(X_0+Y_0\ge2u\), the two sums with these maxima give
\[
       B\ge L_{ad}+L_{bc}\ge X_0+Y_0+P+Q\ge2u+2q .
\]
We will either prove this or find long unrestricted crossings.

## A comparison when a marked part attaches at one site

Here is the configuration needed below. A connected part
\(D\) off the ports has contacts \(a,h,b\), where
\(h\in T-\{a,c\}\) and possibly \(h=v\). It consists
of vertices of \(T\) together with their two-contact pieces
to \(b\), and has no other contacts. Outside it there is a
\(c,v\) path in \(T-a\) through \(h\). In addition there
is an \(a,c\) bypass in \(T\) of length at least \(2u-1\) whose
interior misses \(D\) and that \(c,v\) path. All these
parts avoid \(W\).

Let \(L,m\) denote the proper \(a,h\) and \(b,h\)
minima in \(D\), and \(I,J_0\) its \(a,b\) and \(a,h\)
proper maxima. Then \(I+J_0\ge2m\).
Write \(t,s\) for the lengths on the given \(c,v\)
path up to and after \(h\). Let \(n\) be the proper
\(v,d\) minimum through \(W\). We have
\[
          p\le m+t,\qquad r\le L+s+n,\qquad
          \ell\ge L+t .
\]
Use the following two unrestricted paths separately.

* Start from \(a\) via the long \(a,b\) path in \(D\),
  take the reversed \(v,d,b\) route through \(W\) and
  then go from \(v\) to \(c\) on the given path.
* Start from \(c\) via the bypass to \(a\), go through
  \(D\) to \(h\) on the long \(a,h\) path, then from
  \(h\) to \(v\) and through \(W\) to \(d\) and \(b\).

Each uses at least \(n+q\) edges in \(W\). Consequently
\[
 \begin{aligned}
 2M&\ge 2m+2s+2u-1+2(n+q)\\
    &\ge 2(p+r+u+q)-2\ell-1 .
 \end{aligned}
\]
Integrality gives \(M+\ell\ge2A\), as required.

## A component meeting all three sites of the short block

Suppose some component \(C\) of \(T-\{a,c,v\}\)
sees all three sites. Use just this component and its links
to the three sites. In it, let \(S\) be the union of the
\(c,v\) paths avoiding \(a\). All neighbors of \(c,v\)
in \(C\) lie on \(S\) by connectivity of \(C\).
Each component off \(S\) in \(C\) attaches at one
\(h\in S-\{c,v\}\) and must see \(a\) since \(T\)
is 2-connected. Thus an approach from \(a\) to \(S\)
can use a direct edge to such an \(h\) or a route through
one of those components. Call an approach clean if direct
or if its component has no marked vertex.

### A clean approach

We show \(X_0+Y_0\ge2u\). This adapts the
[three-contact argument](three_port_sums.md#the-inequality-between-the-other-two-maxima)
to allow missing degrees. Fix a clean approach to \(h\)
of minimum \(k\) and maximum \(K_0\ge2k-1\).
Take a \(c,v\) path in \(S\) through \(h\), and
let \(y\) be the first site after \(c\).
Let \(N\) be the union of the \(h,v\) paths of \(S-c\).

If \(y\in N\), put \(l=\operatorname{dist}_{S-v}(c,h)\).
An \(h,v\) path through \(y\) in \(N\) costs at least
\(l\) since the initial part reversed can follow \(cy\),
and at least one edge follows \(y\). Hence
\[
          X_0\ge K_0+l,\qquad Y_0\ge l+1,\qquad u\le l+k ,
\]
as desired.

Otherwise the component \(R\) at \(y\) of \((S-c)-V(N)\)
has a single attachment \(j\in N\). The chosen path
enters \(N\) at \(j\) on its way to \(h\), so
\(j\ne v\). Enlarge \(R\) by the components off \(S\)
in \(C\) attached in \(R\), obtaining \(R^*\). There
is **no** marked vertex in \(R^*\), by (4). Indeed it
would be reachable from \(c\) via \(cy\) inside \(R^*\),
disjoint from the chosen approach followed by an \(h,v\)
route in \(N\). Thus \(R^*\) has full degrees and
only possible exterior neighbors \(c,j,a\), the first
two present.

If \(a\) occurs, the three-contact estimate gives proper
maxima to \(j\) from \(a,c\) totaling at least \(2u\).
Extend each separately to \(v\) inside \(N\).
Otherwise use a \(c,j\) maximum of at least \(2l-1\)
for the minimum \(l\) through \(R^*\).
Let \(t=\operatorname{dist}_{N-v}(j,h)\). The original
\(j,v\) segment through \(h\) costs at least \(t+1\),
and an \(h,v\) path in \(N\) through \(j\) does too.
Thus
\[
 Y_0\ge 2l-1+t+1,\qquad X_0\ge 2k-1+t+1,\qquad
 u\le l+t+k.
\]
The last bound uses the short \(c,j\) route, the
\(j,h\) path and the short approach, whose interiors
are disjoint. This proves the assertion.

### Every approach has a marked component

There can be only one approach site \(h\). For if there
are two, link \(c,v\) to the two sites in some order by
two disjoint paths inside \(S\). This is Menger's theorem,
since every component after one deletion in \(S\) reaches
a surviving endpoint, and a surviving approach site exists.
Extend the path from \(v\) through its approach component
to \(a\), and the other through its own component to a
marked site, contradicting (4).

There is no \(a,v\) path outside \(C\) avoiding \(c\).
It would miss a route from \(c\) along \(S\) to \(h\)
and on to a marked vertex in an approach component, again
contradicting (4). Inside \(C\), all access from \(a\)
to \(S\) goes through \(h\). A path from \(a\) to \(c\)
in \(T-h\) exists by 2-connectivity. It must be the edge
\(ac\) or have interior in a component of
\(T-\{a,c,v\}\) meeting only \(a,c\). Indeed it
cannot first reach \(v\), and could not get through \(C\)
without using \(h\). This bypass has no internal marks in
its component, by (4) using an \(a,v\) path through \(C\).
Thus it can be chosen of length at least \(2u-1\).
Take for \(D\) one approach component at \(h\) enlarged
by all pieces from its marks to \(b\). It has precisely
the contacts \(a,h,b\). A \(c,v\) path through \(h\)
in \(S\) completes the preceding bypass comparison.

## No component meeting all three

By 2-connectivity, each component off \(a,c,v\) in \(T\)
sees exactly two of them. All three pairs have direct edges
or routes through such components, by deleting the third site.
There are no marked vertices in components for \(a,c\)
or \(c,v\), by (4) using an independent \(a,v\) route.
In particular a bypass between \(a,c\) avoiding \(v\)
has available length at least \(2u-1\). If a component
for \(a,v\) has a mark, enlarge it by its pieces to \(b\)
and use the bypass comparison with \(h=v\).

We may therefore assume that all sites of \(T\) outside
\(a,c,v\) retain full degree. Write \(x,y\) for the
minimum lengths from \(a,c\) to \(v\) avoiding the other
end. We have \(X_0\ge2x-1,\ Y_0\ge2y-1\). If
\(x+y\ge u+1\), this suffices. Otherwise
\[
                    x+y=u\ge2,\qquad \ell\ge2u-1 .
\]

Use the region \(N\) on \(v,b,d\) formed by \(W\)
and its incident edges together with any components having
contacts \(v,b\) alone and their incident edges. It has
both traversals \(v,d,b\) and \(v,b,d\) from (1).
Indeed in the first chart the \(c,b\) channel must
leave at \(v\) since \(c\) is unmarked and cannot
return through \(a\). The \(b,d\) leg cannot revisit
\(v\) or \(c\). Use \(m,n\) for proper minima from
\(v\) to \(b,d\) inside \(N\), so \(p\le y+m\)
and \(r\le x+n\). Use \(P',Q'\) for the corresponding
proper maxima.

Keep the union of \(v,b\) paths in \(N-d\).
In the traversal \(v,d,b\) the two contacts at \(d\)
come from distinct sites of this union, directly or through
components attached to the union at a single site. To see
this, \(N-d\) is connected and the path before \(d\)
starts on the union, while the path after \(d\) ends
there. Take the last and first hits respectively. Neither
contact site is \(b\), since no off-route component
attaches at \(b\) and \(bd\) is absent. Indeed every
neighbor of \(b\) lies on a \(v,b\) path by connectivity
of its component with both \(v,b\) as contacts.
Let \(k_1,k_2\) be the two contact minima. Their interiors
are disjoint and the traversal uses no other part of either
component, by the unique attachments. Each can be varied
to a maximum of at least twice its minimum minus one.

Precede this traversal by the long bypass \(c,a\) and
a proper \(a,v\) route. With short contacts the two
remaining channels from \(a\) through \(d\) to \(b\)
cost at least \(r+q\). With the long contacts we obtain
\[
 M\ge 2u-1+r+q+k_1+k_2-2,\qquad
 k_1+k_2\le p-\ell-u+2 .
\]
The second bound uses \(M+\ell\le2A-1\).
Choose the smaller \(k\) and take a simple \(v,b\)
path of the union through its contact site. Its two parts
cost at least \(n-k\) and \(q-k\), respectively, by
attaching the short contact separately. Thus
\[
               P'\ge n+q-p+\ell+u-2.
\]
Similarly precede \(v,b,d\) by the long bypass from
\(a\) to \(c\) and a proper \(c,v\) route. Both types of
prefix are simple since the bypass and these proper routes
lie in separate two-contact parts or single edges. Repeating
the estimate at \(b\) gives \(Q'\ge m+q-r+\ell+u-2\). Here the extra
\(v,b\) components can give contacts at \(v\) in the
union of \(v,d\) paths of \(N-b\), which is harmless.
No contact is at \(d\), since every neighbor of \(d\)
inside \(N\) is on such a path.

Consequently
\[
 \begin{aligned}
 B&\ge X_0+Y_0+P'+Q'\\
  &\ge x+y+(p-y)+(r-x)+2q-p-r+2\ell+2u-4\\
  &\ge 2q+2u ,
 \end{aligned}
\]
since \(\ell\ge3\). This finishes the matching alternative.

## Consequence

The [two prefix comparisons](transition.md#the-quantity-to-carry)
now give \(\Phi'\ge\Phi\) for these intervals. Combining
with the [prescribed-input gain](unprotected_input.md)
gives \(O'\ge I\) for all prefixes, with [the usual notation](full_transport.md).
