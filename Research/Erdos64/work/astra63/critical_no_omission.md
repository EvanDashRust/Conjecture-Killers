# Strict matching comparison when no chart omits the short type

Use the square- and octagon-free physical disjoint interval \(X\)
of the [unprotected matching proof](unprotected_matching.md).
Thus \(a,b\) and \(c,d\) are the ports, \(ab,cd\) are absent,
the completion by them is 2-connected, and the only separators
of the two sides in size at most two are whole sides.
Every interior vertex retains its neighbors and has degree
at least three. Use the following estimates on nonempty
connected interior sets with the indicated exterior neighbors.

* With two contacts the maximum transit has length at least
  twice the minimum, and the spread is at least nine. Here
  transits have nonempty interior in the set. A direct edge
  is handled separately.
* With three contacts the sum of any two proper maxima is
  at least twice any proper minimum. See
  [three port sums](three_port_sums.md).

As before, proper crossings avoid the two unused ports.
Use \(A\) for the smaller matching sum of proper minima,
\(M\) for the unrestricted maximum, and \(\ell=L_{ac}\)
for the proper maximum of type \(ac\), with no comparison
to the other types required. Write \(R_a\) for the longest
crossing from \(a\) avoiding \(b\), and \(S_c\) for the
longest to \(c\) avoiding \(d\).

**Theorem.** Suppose no chart omits \(ac\), and
\[
                   A-\ell\ge3,\qquad R_a+S_c\le2A .
\]
Then \(M+\ell\ge2A+1\).

## The charts and the short block chain

Assume \(M+\ell\le2A\). Write
\[
 u=d_{ac},\quad p=d_{bc},\quad r=d_{ad},\quad q=d_{bd},
 \quad \delta=\ell-u,\quad \Delta=|u+q-p-r|,
\]
using proper minima. Interchange the sides so \(r\ge p\).
The [complementary charts](chart_ports.md) give traversals
\[
                         a,c,b,d\quad\text{and}\quad c,a,d,b.       \tag{1}
\]
Their excesses over \(u+p+q\) and \(u+r+q\) are at most
\(r-\ell-\Delta\) and \(p-\ell-\Delta\) respectively.
Thus
\[
           r\ge p\ge\ell+\Delta,\qquad q\ge r+\delta,
                   \qquad q\ge A-\ell\ge3 .                       \tag{2}
\]
For the middle inequality use
\(u+q\ge p+r-\Delta\).

Let \(T\) be the chain of blocks formed by all \(a,c\)
paths in \(X-\{b,d\}\), including bridges. Each component
off \(T\) in that graph attaches to \(T\) at most once.
Its exterior neighborhood has size at least two and consists
of \(b,d\) and possibly a site of \(T\), or just one of
\(b,d\) and such a site. Call a component with all three
contacts mixed. Call an edge from \(T\) to \(b\) or \(d\)
a direct contact. A direct contact at \(j\in T\) to \(d\)
forces \(r=\ell\). Indeed \(j\ne c\) and an \(a,c\)
path through \(j\) gives an \(a,j\) prefix of length
at most \(\ell-1\). Equality forces \(jc\) to be an edge.
Moreover \(j\ne a\) since \(r=1\) would contradict
\(A-\ell\ge3\) by (2) and \(A\le p+r\).
There is at most one such \(j\), by square exclusion.
The reflected observation for a contact to \(b\) forces
\(p=\ell\) and, at an internal contact, an edge to \(a\).

No leg at \(d\) in (1) uses a piece with just two contacts
\(z,d\), where \(z\in T\), other than a direct edge.
Indeed \(z\ne c\) since \(c\) is already used.
Its minimum \(k\) is at least \(r-\ell+1\), by prefixing
an \(a,z\) route in \(T\) avoiding \(c\) of length at
most \(\ell-1\). Using the maximum gains at least \(k\)
over the minimum, above either permitted excess. The whole
transit is private since its piece has only two contacts.
A component with contacts \(b,d\) alone similarly gains at
least \(q>r-\ell\). When \(p=r\), the same exclusion
holds at \(b\) as well.

For any mixed component \(W\) at \(v\in T\) let \(P,Q\)
be the proper maxima in it from \(v\) to \(b,d\)
respectively. Let \(s_v,t_v\) be the longest lengths in
\(T\) from \(a,c\) to \(v\), with length zero at a
coincident endpoint. Then
\[
 P+Q\ge2q,\qquad R_a\ge s_v+Q,\qquad S_c\ge t_v+P,
                   \qquad s_v+t_v\le2u .                           \tag{3}
\]
For the last inequality use \(A\le u+q\). If \(T\) is
a single nonbridge block, every internal \(v\) would have
\(s_v,t_v\ge u+1\) by the two orders through the opposite
end, impossible. Thus in a single block the only possible
mixed attachments are the two ends.

## A rigid channel inside a mixed component

Here is a local observation for a mixed component \(W\)
at \(a\). Suppose all proper \(b,d\) routes in it have
length \(q\). Then
\[
                              P\ge q+r-2 .                         \tag{4}
\]
Indeed keep the union of proper \(a,b\) routes through
\(W\), in the graph on \(W,a,b\) with edges incident
to \(W\). Every neighbor of \(a,b\) in \(W\) lies
on this block chain by connectivity of \(W\). A component
outside the chain has a unique interior attachment and
must see \(d\) by 2-connectivity of the cap. Its lengths
from the attachment to \(d\) could be varied after a
fixed prefix from \(b\) avoiding \(a\), contradicting
rigidity. Thus a neighbor of \(d\) in \(W\) lies on
an \(a,b\) path of this chain. Its two portions cost at
least \(r-1\) and \(q-1\) by using the link to \(d\)
separately, proving (4).

If in addition \(Q\le r+2\), then \(W\) with \(b,d\)
and the edges incident to \(W\) other than links to \(a\)
is just a path, all of whose internal sites see \(a\).
In fact keep the chain of \(b,d\) routes instead.
Any component off this chain sees \(a\) and would
supply proper \(a,d\) variations of at least nine in
\([r,Q]\), impossible. Thus every internal bivalent
of a nonbridge block of the chain sees \(a\), and rigidity
excludes such a block by the [rigid-block lemma](apex_width_one.md#rigid-parts).
All that remains is the path, proving also \(r\le2\).
The reflected statements hold at \(c\), interchanging
\(a,c\) and \(b,d\).

## A direct contact at the more distant port

Suppose \(T\) is a single nonbridge and there is a direct
contact \(jd\). Then \(p=r=\ell\), \(A=2\ell\)
and \(\ell\ge3\). There must be a mixed component.
Otherwise in the second traversal at \(d\) each side
would have to use the unique edge \(jd\), by the
exclusions above. By (3) every mixed component attaches
at \(a\) or \(c\). For every one of them all proper
\(b,d\) routes have length \(q\). To see this, use
a path in \(T\) from \(c\) through \(a\) to \(j\),
available by a two-fan, then \(jd\) and any such
\(d,b\) route. This is a traversal of the second order
in (1), whose permitted excess is zero.

By reflection assume a mixed component is at \(a\).
Now (3) gives \(\ell+P+Q\le4\ell\). By (4) and
\(q\ge\ell\) this forces \(Q\le\ell+2=r+2\).
The rigid-channel observation gives \(r\le2\), a
contradiction. This eliminates this case.

## Two disjoint approaches

In all remaining cases, the \(a,d\) leg of the second
traversal in (1) leaves \(T\) through a mixed component
\(W\) at \(v\ne c\). Indeed a direct contact \(jd\)
used there would supply two internally disjoint \(a,c\)
paths in \(T\), the first channel and the \(a,j\)
portion followed by \(jc\). Thus \(T\) would be a
single nonbridge, already treated. The other two-contact
options were excluded above.

Let \(w\ne a\) be where the \(c,b\) leg of the first
traversal leaves \(T\). Its continuation may for now be
a direct edge or use a component \(W'\). The approaches
in \(T\) from \(a\) to \(v\) and from \(c\) to \(w\)
are disjoint. In a chain of multiple blocks the first
stays in the first block off its far junction, since the
preceding channel used every junction. The other stays
in the last block off its junction. In a single block
\(v=a\) by (3) and \(v\ne c\), which suffices. In particular the two
continuations off \(T\) are disjoint too.

There can be no additional component meeting \(b,d\)
besides \(W\) and the possible \(W'\). Such a route
between \(b,d\) together with the two chosen approaches
and their continuations would give a chart omitting \(ac\).

In fact the other approach uses a mixed \(W'\).
If \(r=p\), no two-contact component can be used at
\(b\). A direct edge from \(w\) to \(b\) here would
require \(p=r=\ell\ge3\), so \(w\) is internal.
The first traversal and \(aw\) give two internally
disjoint \(a,c\) paths in \(T\), making \(T\) one
nonbridge. If this direct contact occurs, and there is
no mixed \(W'\), there cannot be a direct contact at
\(d\) by the previous case. When \(r>p\) there is
likewise no direct contact at \(d\) by (2).
Thus in any surviving case without a mixed \(W'\),
the final \(d,b\) leg of the second traversal can
only go through \(W\). It cannot return to \(T\) since
\(v\) has already been used. Reverse the \(c,b\) leg
of the first traversal after this \(a,d,b\) passage.
Their disjoint approaches give a chart omitting \(ac\),
a contradiction.

## Independent long passages

Now use the independent \(b,d\) route in \(W'\) after
an approach to \(v\) through \(T\) and a passage in
\(W\), or vice versa. For \(v\) we obtain
\[
 M\ge q+\max(s_v+P,t_v+Q),\qquad
                 s_v+t_v\le 2u-2\delta .                         \tag{5}
\]
Indeed sum the two comparisons, use \(P+Q\ge2q\)
and \(M\le2(u+q)-\ell\). The same bound holds at
\(w\).

If \(v\ne a\), let \(h\) be the length of the approach
to \(v\) in the second traversal. Then \(t_v\ge u+h\),
so \(Q\le q-h-\delta\) and \(P\ge q+h+\delta\).
In particular
\[
                  S_c\ge t_v+P\ge u+q+2h+\delta>A .
\]
Here the approach from \(c\) can pass through \(a\)
internally. If \(w\ne c\) the reflected argument yields
\(R_a>A\). Both at once contradict \(R_a+S_c\le2A\).

Assume therefore \(v=a\), by reflection. A contact
from any \(z\in T-\{a\}\) to \(b\), direct or through
a component with those two contacts alone, is impossible.
Use \(c\) to \(z\) avoiding \(a\), then to \(b\),
the independent \(b,d\) route in \(W'\) and \(d\)
to \(a\) through \(W\). This would omit \(ac\).

If \(w\ne c\), the single-block case is impossible
by (3). Let \(C\) be the last block at \(c\) with
junction \(j\). Every direct or two-contact link to
\(d\) from \(T\) has its site in \(C-j\).
Otherwise approach this link from \(a\) outside \(C-j\),
use the \(c,w\) approach inside \(C-j\) and its link
to \(b\), and use \(W\) between \(b,d\). This would
omit \(ac\). Thus the initial chain from \(a\) to
\(j\) has full internal degrees. If its distance is
\(l\), its maximum is at least \(2l-1\), by the
two-contact bound on the interior component of a shortest
path, or the edge case. Hence \(\delta\ge l-1\).
Two-fans in \(C\) give orders \(j,c,w\) and \(c,j,w\),
forcing
\[
                  s_w+t_w\ge u+1+(u-l)+1>2u-2\delta,
\]
contradicting (5).

Thus \(v=a,w=c\). By reflection the only direct or
two-contact links to \(d\) from \(T\) are at \(c\).
All internal sites of \(T\) have full degree. If
\(u\ge2\) then \(\ell\ge2u\) by the two-contact
bound, impossible by (5). If \(u=1\), (5) gives
\(\ell\le2-2(\ell-1)\), so \(\ell=1\).
The chain \(T\) is the single edge \(ac\).

## The edge between two mixed components

Write \(P',Q'\) for the proper maxima from \(c\) to
\(b,d\) inside \(W'\). Inequality (5) gives
\(Q\le q\), \(P'\le q\), and hence
\(P,Q'\ge q\). But
\[
                2A\ge R_a+S_c\ge2+Q'+P\ge2+2q .
\]
Since \(A\le1+q\), all are equalities. Thus
\(P=Q=P'=Q'=q\) and \(A=q+1\). Every proper
\(b,d\) route in either component has length \(q\).
Indeed the comparisons for \(M\) with prefixes of
length \(1+Q\) or \(1+P'\) cannot exceed \(2q+1\).

By (4) and its reflection, \(r,p\le2\). Thus
\(q+1=A\le p+r\le4\), so \(q=3\) and \(p=r=2\).
The rigid-channel observation now applies at both ends.
Each mixed component is the interior of a three-edge
\(b,d\) path, and both internal sites see its attachment
at \(a\) or \(c\). The paths have disjoint interiors.
In each replace the middle edge by the two edges through
its attachment. The resulting two four-edge paths give
a physical octagon, the last contradiction.
