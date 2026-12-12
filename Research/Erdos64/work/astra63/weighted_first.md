# A disjoint first interval with weighted terminal arms

Work in the disjoint-mark case of the [terminal core](core_detour.md).
For a first interior pair \(X=\{x,w\}\) disjoint from the
left marks \(L\), take the components of \(K-X\) containing
left marks, with the exits \(X\) and all their incidences into
these components. Call this graph \(E\). Omit \(xw\).
Select in \(E\), retaining all left marks. In particular if
\(|L|=2\) one can retain the edge on the left pair and the
extra components attached to that pair on this side. No
restriction to the vertices on *proper* crossings is needed.

Here are the precise hypotheses used.

* \(E\) is connected, simple, square- and octagon-free.
  Every component after one vertex deletion meets both surviving
  sides \(L,X\), and only a whole side can meet all crossings in
  size at most two. We have \(|L|\ge2\). In the core these
  conditions follow as in the [interval argument](disjoint_core.md#the-intervals)
  for a disjoint first step. Indeed every component after one
  deletion sees a surviving exit by 2-connectivity of \(K\).
  If a component misses the surviving left marks, it contains
  only one exit and deleting the other exit as well gives a
  forbidden separator. A deletion of one exit alone leaves a
  connected graph.
* Off \(L\cup X\) all degrees are at least three. The
  left arms are private, with minimum \(a_i\) and maximum
  \(2a_i-1+\sigma_i\), \(\sigma_i\ge0\), at each
  \(i\in L\). We use leastness only for the discarded
  unmarked branches described below, and the [sibling
  exclusion](core_detour.md#two-arms-on-the-same-side) at the end.
  In particular an unmarked branch has no terminal arms of
  either type. In the core the opposite marks outside \(X\)
  lie on the far side of the separator.

For \(j\in X\) let \(f_j,F_j\) be minimum and maximum
lengths from the terminal to \(j\) avoiding the other exit,
including a left arm. Let \(U_j\) be the unrestricted maximum.
Unselected marks can be internal on these paths. Write
\[
 Z=f_x+f_w,\qquad O=\min(\max U+\min F,\ U_x+U_w-1)-2Z .
\]

**Claim.** We have \(O\ge0\). More precisely, a negative
value forces two left marks of equal minimum with both surpluses
zero joined by a two-edge path, excluded in the core.

## The two unrestricted paths

Use [fixed selection](fixed_chart.md) and
[complementary charts](chart_ports.md) in \(E\). Name the
exits so \(F_x=\min F\), and the two selected marks \(c,d\)
so the two simple traversals have orders
\[
                  x,d,w,c\qquad\text{and}\qquad w,c,x,d .
\]
Write \(z_i=f_x-a_i,\ p_i=f_w-a_i\). Every clean channel
to the corresponding exit has length at least \(z_i,p_i\),
respectively. In the two traversals all four types occur,
with \(xd,wc\) each repeated. Add the two long initial
arms, using each traversal in reverse. The four types cost
at least \(2Z-2a_c-2a_d\), and the repetitions cost at
least two more. Hence \(U_x+U_w\ge2Z\). Equality would
require all channels tight, with \(z_d=p_c=1\).
Then \(z_c+p_d=z_d+p_c=2\) gives two further unit
channels, a square. This proves \(U_x+U_w\ge2Z+1\).

## The clean maximum and the opposite traversals

Suppose \(\max U+F_x\le2Z-1\).
Set \(B=F_x-f_x+1\) and \(r_i=B-a_i\). Every clean
\(x,i\) length in \(E\) lies in
\[
                    [z_i,z_i+r_i-\sigma_i].                 \tag{1}
\]
Such paths exist by connectivity after deleting \(w\).
In particular \(r_i\ge\sigma_i\ge0\).
Denote their maximum by \(S_i\).

For **any** simple path in the order \(x,d,w,c\) with
distinct left marks \(c,d\), write \(s\) for the sum
of the three excesses of channel lengths over \(z_d,p_d,p_c\).
These excesses are nonnegative. Comparing with \(U_x\)
after adding the long arm at \(c\) gives
\[
                2r_d-r_c+s+\sigma_c\le1.                  \tag{2}
\]
Using instead the actual long arm at \(d\) in the bound
for \(F_x\) gives
\[
                          S_d\le z_c+1 .                   \tag{3}
\]
Likewise any path in order \(w,c,x,d\) whose first
channel costs at least \(p_c+e\) gives
\[
                          S_c\le p_d+1-e                  \tag{4}
\]
by comparing \(U_w\) with the clean route through \(c\).
These comparisons allow further marks anywhere inside the channels.

## Branches after removing the other exit

In \(E-w\) retain the minimal connected subtree of its
block-cut tree supporting \(x\) and all marks, keeping
the corresponding blocks with all their edges. Equivalently
repeatedly trim a leaf block away from its junction if its
interior contains neither \(x\) nor a mark. Call the
remaining connected graph \(H\). Each component discarded
from \(E-w\) meets \(H\) at a unique attachment \(h\)
in the sense that \(h\) is its sole neighbor there. It also
sees \(w\), since otherwise deleting \(h\) would strand
a component without an exit in \(E\).

A **contact** from \(h\) to \(w\) may be an edge or a
transit through such a discarded component. Write \(k,T\)
for its minimum and maximum. We use
\[
 T\ge 2k-1,\qquad T-k\ge6\quad\text{for a nonedge contact}.
\]
The first bound includes the edge. For a discarded component
keep just it and its incidences to \(h,w\). All its vertices
retain degree at least three. Adding \(hw\) makes the piece
2-connected by the one-deletion test in \(E+xw\), itself
2-connected by the first hypothesis. Thus the second estimate
is [nested spread](nested_spread.md), and the first is the
same leaf-stripping leastness comparison as for a terminal
arm in [the core](core_detour.md). This piece is proper since
it omits the terminals. This is where the local proof uses
the minimum narrow setting beyond the two prescribed arm menus.

A path through an erased component has to use its contact,
as long as both endpoints lie outside it. In particular the
\(x\)-to-mark clean paths lie in \(H\), and legs at \(w\)
may use a contact. At a leaf block \(C\) of \(H\) with
junction \(v\), call \(C-v\) its interior. If \(x\) is
outside the interior then there is a mark in it by trimming,
and a contact there by the deletion test at \(v\). If
\(x\) is inside then there is also a mark there, since
otherwise \(\{v,w\}\) meets all crossings.

## Two leaf blocks away from the chosen exit

Suppose \(C,D\) are two leaf blocks whose interiors both
miss \(x\), with junctions \(v,u\), respectively. Choose
any marks \(c,d\) in their respective interiors. We get
both \(x,d,w,c\) and \(x,c,w,d\). For example go from
\(x\) to \(u\), then in \(D\) through \(d\) to a
contact site \(h\) in its interior. This uses a two-fan
at \(d\) if \(h\ne d\), and is immediate for a bridge.
Use the contact and then any \(w,c\) path via a contact
into \(C-v\) staying there. The two interiors are disjoint,
and the prefix to \(u\) need not enter either. This works
also at coincident junctions. Each contact in a leaf interior
can be used in this construction. Apply (2) in both orders.
The integral values \(r_c,r_d\) are equal to a common
\(r\in\{0,1\}\). This holds for all marks in these
interiors. All their surpluses vanish by (1) for \(r=0\),
or by (2) for \(r=1\). In either case no contact in these
interiors can use a discarded component, since varying
that transit would give \(s\ge6\) in (2).

Each leaf interior has just one mark. Indeed if two were
present, a path from its junction through one to the other
would give a clean path from \(x\) doing the same, by a
two-fan. Because the two marks have equal \(z\), (1) forces
\(r=1\) and adjacency. But for \(r=1\) all the channels
in the preceding traversals are tight by (2), including
**every** path from \(w\) to a mark staying in the leaf
interior after its contact. Reach the first of these two
marks on such a path and then append the edge to the other.
The two lengths cannot both equal their common \(p\).

Hence the internal bivalents of \(C\) off \(v,c\) all
see \(w\) by degree, and similarly in \(D\). Variation
between \(v,c\) is at most \(r\) by (1) using a fixed
prefix. The [width-one lemma](apex_width_one.md) makes each
leaf a bridge or a triangle, the latter possible only for
\(r=1\). If \(r=0\), both marks therefore see \(w\).
For \(r=1\), if one sees \(w\), both do by tightness
of the outer channels and equality of the two \(p\)'s.
Either event gives the asserted equal-minimum two-edge pair.

Otherwise both leaves are triangles, say \(c,h,v\) and
\(d,j,u\), with \(hw,jw\) present. If \(u=v\) there is
a square. If distinct, take a path from \(x\) to the first
of the two junctions, say \(v\), avoiding \(u\). The tight
traversal continuing by \(v,c,h,w,j,d\) can be lengthened
by replacing \(j,d\) with \(j,u,d\), contradicting (2).

## The chosen exit inside a leaf

Otherwise, if there are multiple blocks, there are exactly
two leaves. Keep \(C,D\) and their junctions as above, now
with \(x\in D-u\). Take a mark \(d\in D-u\). This block
is a nonbridge since \(x,d\) are distinct. Let \(t\) be
the maximum length from \(x\) to \(v\) in \(H\). Then
\(t\ge2\) by the nonbridge at \(x\).

For any mark \(c\in C-v\), use a contact in \(C-v\) at
\(h\), of minimum \(k\), maximum \(T\). A path from
\(w\) via the long contact and then \(h,c,v\) in that
order in \(C\) can continue to \(u\), then through
\(x\) to \(d\) in \(D\). Use two-fans, permitting
\(h=c\) and \(v=u\). In (4) this gives \(e=T-k\).
On the other hand, after a longest \(x,v\) path use a
\(v,c\) path through \(h\) in \(C\). It costs at least
\(1+p_c-k\) since the part from \(h\) to \(c\) could
follow the short contact. Therefore
\[
          t+1+p_c-k\le S_c\le p_d+1-(T-k),\qquad
          r_d-r_c=p_d-p_c\ge t+T-2k\ge1 .               \tag{5}
\]
This contradicts (2) as soon as a traversal \(x,d,w,c\)
is available for some such marks.

If a contact exists outside \(C-v\) at a site other than
\(x\), reach that contact through \(d\). For a site in \(D-u\),
use a two-fan in \(D\) or stop at \(d\). For any other contact site
outside \(C-v\), go through \(d\) to \(u\) and then on to
the contact. From \(w\) use a contact into \(C-v\) and
reach \(c\) there. Otherwise take the selected traversal
\(x,d',w,c'\). Neither contact at \(w\) can be at \(x\)
since the first part has a mark before \(w\) and the path
is simple. Thus both contacts are in \(C-v\). Its first
part uses \(u\) and \(v\), so \(c'\in C-v\). Replace
the prefix up to \(u\) by one in \(D\) through \(d\).
This is the required traversal with \(c=c'\).

## A single block

Finally suppose \(H\) is 2-connected. Return to the selected
\(c,d\) in the two original charts. A simple \(x,d\) path
through \(c\) in \(H\) exists by a two-fan. By (3) every
such path must use the edge \(cd\) as its last step. Remove
just this edge. Both charts survive. The remaining graph
is a chain of blocks from \(c\) to \(d\), since adding
\(cd\) restores 2-connectivity. There is more than one
block by the same fan argument. Write \(C,D\) for the end
blocks at \(c,d\) with junctions \(v,u\). The site \(x\)
cannot belong to \(C-v\), since a route from \(x\) through
\(c\) to \(v\) could then continue to \(d\), again
violating (3). The chart \(w,c,x,d\) gives a contact in
\(C-v\), because its \(c,x\) channel uses \(v\).

If \(x\in D-u\), use (5) and the original traversal
\(x,d,w,c\) directly. Otherwise that traversal provides
a contact in \(D-u\) since the \(x,d\) channel uses
\(u\). The two-leaf argument applies in the graph with
\(cd\) removed. Indeed the marks and contacts in both
leaf interiors have just been exhibited, off-mark degrees
are unchanged, and every path used still exists in the
original graph. This proves the claim.

## Equality in the weighted model

Strict positivity fails even with two unequal left weights.
Use edges
\[
                 xa,aw,xy,yz,zw,yb,bz
\]
with marks \(a,b\) of weights \(m+1,m\) respectively
and zero surpluses, for any positive integer \(m\).
This is a pentagon with a triangle on \(yz\). It is
2-connected, and deleting one port from each side leaves
a crossing. Deleting both nonports preserves the crossing
through \(a\), and deleting one nonport and one port
cannot kill both choices. By symmetry the lengths at
either exit are
\[
                f=m+2,\qquad F=2m+2,\qquad U=2m+6 .
\]
For example the clean longest routes to \(x\) have legs
\(a,x\) and \(b,z,y,x\). The unrestricted route
\(a,w,z,b,y,x\) uses all six sites. Thus \(O=0\).
This example specifies numerical arm bounds only and makes
no claim that a least narrow graph realizes those arms.
