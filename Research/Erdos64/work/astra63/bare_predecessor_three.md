# The three-edge last leg with one predecessor prohibited

Take the local hypotheses of [the bare disjoint interval](fork_disjoint.md).
For the two clean and two unrestricted prefix families \(L\)
use
\[
 \widehat L=\max L+\mathbf1_{\max L-1\in L}.
\]
This is the half adjustment for one missing predecessor.
It is monotone under inclusion.

**Claim.** Suppose \(\widehat\Phi\le2\), with \(x\)
an exit minimizing the adjusted clean maximum and \(w\)
the other exit. Then there is a clean route
from \(x\) through both input marks whose last
leg between the marks has **four** edges.
The latter case is not excluded in this note.

Here a clean route in the interval avoids \(w\).
As usual the length families at \(x,w\) include
one bare edge at \(s\). We use ordinary maxima \(F_i,U_i\)
and clean minima \(f_i\). Define
\[
 f=f_x,\quad p=f_w,\quad j=F_x-f,\quad
 g=\widehat F_x-f,\quad W=\max(\widehat U_x,\widehat U_w).
\]
The [chart estimates and short-prefix table](bare_one_four.md#the-short-prefixes)
give
\[
  W\ge14,\qquad W\le f+2p+2-g,\qquad f\le p+4-g,
                    \qquad g\le4 .
\]
Indeed every short row has the immediate predecessor in
each family, so each adjustment is one. Substitution
in the table gives \(\widehat\Phi>2\) in each row.

Suppose there is no four-edge last leg in either
input order. Name the marks \(c,d\).
Call either order \(x,d,w,c\) or \(x,c,w,d\) a traversal.
At least one exists. The excess over \(f+2p-3\) is
at most \(4-g\), so it vanishes when \(g=4\).
When \(g\ge3\), all traversals have the same length.
Indeed then excesses are zero or one, and two
successive lengths would force
\(W\ge f+2p-2+1+1\) by the adjustment.

Use the [trimmed graph and contacts](fork_disjoint.md#contacts-and-exact-traversals)
\(H\) in the interval minus \(w\). Every traversal's
two contacts at \(w\) are direct by spread nine.
Suppose two leaf interiors miss \(x\).
For \(j=0\) or \(g\ge3\) the
[two-leaf argument](fork_disjoint.md#two-leaves-away-from-x)
applies directly, using rigidity or else clean spread
at most four and fixed traversal length.
The remaining clean sets are \(\{f,f+1\}\)
and \(\{f,f+2\}\), both with \(g=2\) and
\(p\ge4\). Use the
[small leaf cases](bare_one_four.md#leaves-and-three-edge-legs).
In the former case only bridges and triangles
are possible, giving \(p\le3\). In the latter
only bridges are possible, giving a square.

Thus there is a clean route through both marks,
by the [leaf geometry](fork_disjoint.md#paths-through-both-marks).
Neither \(cd\) nor a two-edge route is possible by
absence of an input rung and square exclusion with \(s\).
Any last leg costs at most \(j\), by taking the prefix
and the whole route and appending one arm. Thus every
such leg costs three. In particular \(3\le j\le4\)
and \(3\le g\le4\), whence \(p\ge5\) by the displayed
estimates, and \(p\ge6\) for \(g=4\).

If \(x\) is in one leaf interior,
it shares it with one mark. In the far leaf the
mark-to-junction paths must have constant length at
most two by fixing the approach through the near mark.
Thus it is a bridge. As in the
[far-leaf proof](fork_disjoint.md#a-three-edge-leg-when-j4)
the far mark then sees \(w\) directly, impossible.
Hence \(H\) is a single nonbridge block.

## Ordinary clean spread three

For \(j=3\) the [three-leg proof](bare_one_four.md#leaves-and-three-edge-legs)
already excludes all proper subsets of \([f,f+3]\).
After the numerical part it uses only \(p\ge5\), fixed
traversal length, direct contacts along traversals
and the indicated clean sets. Thus assume all four
lengths occur, so \(g=4\) and \(p\ge6\).

Use a fan in \(H\) to get
\[
                 x,\ldots,c,y,z,d ,
\]
and write \(P\) for the prefix through \(c\), of
length \(f-1\). The [rerouting argument](bare_one_four.md#leaves-and-three-edge-legs)
shows that both \(y,z\) have extra incidences in \(H\).
To recall the argument, fix a traversal of order
\(x,d,w,c\) if available, with first leg \(R\).
It misses \(y\), since otherwise using \(yc\)
and reversing the last two legs shortens a traversal.
Any contact in the component at \(c\) in \(H-R\)
must be direct: approach \(c\) and at first meeting
with the two remaining legs, replace the portion
of that leg to \(w\) by the approach and the chosen
contact. A nonedge contact would vary the traversal.
Thus \(y\) cannot be bivalent by \(p\ge6\).
A bivalent \(z\) could not be on \(R\) either,
and the same argument applies via \(z,y,c\).
For a traversal starting via \(c\), interchange
the marks and \(y,z\).

Follow an extra incidence at \(y\) or \(z\) to
first return on the displayed path, possible by
2-connectivity of \(H\). Return inside the last
leg is impossible. A replacement of a one- or
two-edge segment would have to be of the same
length, contradicting simplicity or square exclusion.
Thus each return gives a link to the strict prefix of
\(P\).

There is also a path from \(x\) to \(d\) avoiding
\(c,y,z\), as in the [reverse approach](bare_one_four.md#an-octagon-from-the-two-directions).
Indeed follow a further edge of \(H\) at \(d\) to
first return, necessarily on \(P\). If it reaches
\(c\) we have a second internally disjoint last leg
of length three, to which the same extra-incidence
argument applies. The new links to the strict prefix
avoid the internals of the first leg, since a path
joining the two leg interiors off both legs and the
prefix would give a longer last leg by taking the
longer cross order.

Write \(P'\) for this new approach, also of length
\(f-1\) since it extends by \(d,z,y,c\). In particular
the site immediately before \(c\) on \(P\) cannot
lie on \(P'\). An earlier occurrence than penultimate
would shorten the clean distance, and a penultimate
occurrence would give a two-edge route between the marks.
That site **cannot see \(y\)** since otherwise \(P'\)
would extend via \(d,z,y\), this site and \(c\),
giving a forbidden four-edge leg.

### Different feet

A return link to a site \(i\) edges before \(c\)
has length \(a=i+\epsilon\) where
\(\epsilon\in\{-1,0,1\}\). Indeed its two continuations
to the marks give clean lengths \(f-i+a+1\) and
\(f-i+a+2\). The signs need not agree.

Suppose we have links from \(y,z\) to different
feet, at \(i>k\) edges before \(c\). The two link
interiors are disjoint, as a common interior could
replace \(yz\) by a longer path. From the earlier
foot go through both links and \(yz\) to the later
foot, then follow the rest of \(P\). The length
increase is
\[
            2k+1+\epsilon_i+\epsilon_k\le3.
\]
Thus either \(k=2\) with later link length one,
or \(k=1\) with later link length one or two.
At \(k=2\) the link cannot be to \(y\) by square
exclusion. At \(k=1\), an edge to \(z\) gives a
square, and an edge to \(y\) was excluded using
\(P'\). A length-two link to \(y\) here also gives
a square. Consequently in every remaining case we have
a route
\[
                          c,a,u,z
\]
with \(a\) immediately before \(c\) on \(P\),
avoiding \(y,d\). Its site \(u\) may be on a link.

### Coincident feet

Suppose instead all returns go to the same site
\(v\) on \(P\). For an available traversal of order
\(x,d,w,c\) consider a link at \(y\). If using the other
order consider a link at \(z\). Call the chosen starting
site \(r\in\{y,z\}\).
If the chosen link is an edge, it reaches the first
or second site before \(c\), so the same short tests
above exclude it except for a link from \(z\) to the
second site, giving the desired route \(c,a,u,z\).

For a link of length at least two, its internal
component off the displayed path has just \(v,r\)
as contacts on that path, by the same argument as
in the [coincident-feet proof](bare_one_four.md#coincident-feet-cannot-be-the-only-choice).
Let \(J\) consist of this component with \(v,r\)
and the incident links, omitting any edge \(vr\).
It has 2-connected completion by \(vr\). All its
\(v,r\) lengths are in \([i-1,i+1]\) where \(v\)
is \(i\) sites before \(c\). The first traversal leg
\(R\) misses \(r\), so cannot visit the component.
Every site of its interior therefore has a path off
\(R\) via \(r\) to the final mark of the traversal.
By the rerouting observation all contacts to \(w\)
there are direct. An interior bivalent of \(J\)
must consequently see \(w\).

Measure distance from \(r\) in \(J\). No interior
site within two edges can see \(w\), since the bare
edge, one edge to \(r\), at most two more edges and
the contact would give \(p\le5\). The chain of blocks
from \(r\) to \(v\) cannot start with two bridges,
since their common site would be bivalent. Every
nonbridge block has spread at most two by independent
path choice, and its bivalents off its ends directly
see \(w\). By the [width-three table](apex_width_three.md)
the possibilities are a triangle or type A or C.
Each has a neighbor of \(w\) within distance two
of either end. Thus the first block is a bridge,
and the next must be type C entered at vertex 5:
all other choices have a neighbor of \(w\) within
one edge of the entry. In particular the next block
has the full spread two, so any remaining blocks are
bridges, by that same classification.

### Exclusion of this last type C

Use the vertex names of the width-three table.
There is a pentagon \(0,1,2,3,4,0\), with 5
joined to \(0,1\) and 6 joined to \(1,2\).
Vertex 5 sees \(r\) by the initial bridge and
the far end is 3. The only contacts to \(w\)
in this block are at 4 and 6.
No interior site of the component defining \(J\)
lies on \(R\). In particular the traversal can
use the displayed block internally only on the
two remaining legs via \(w\).

Treat \(3,5,w\) as the three boundary sites of this
small subgraph. Its interior vertices have no other
neighbors. A passage between 3 and 5 can be varied
avoiding \(w\), for example by \(3,4,0,5\) and
\(3,2,1,0,5\). Passages from 5 to \(w\) avoiding
3 can use \(5,1,6,w\) or \(5,0,1,6,w\).
From 3 to \(w\) avoiding 5 use \(3,4,w\) or
\(3,2,6,w\). If both legs at \(w\) use the
subgraph, we can use \(3,4,w\) simultaneously
with **either** indicated route from 5.

Thus a traversal visiting the interior would vary
in length. Indeed a single passage may be replaced
using its two boundary sites and avoiding the third.
There are only three boundary sites and the
traversal is simple. Two passages are consecutive
at a shared boundary site. At 3 or 5 combine them
as a single passage between the two outer sites,
as neither 3 nor 5 is a prescribed interior stop
of either leg beyond \(R\). At \(w\) use the
simultaneous alternatives above. No change to \(R\) is needed.
If the traversal misses the interior, reach the
last mark from 5 via \(r\) off \(R\).
At first meeting with either leg beyond \(R\),
replace its portion towards \(w\) by this approach
back to 5 and either route \(5,\ldots,w\) avoiding
3. Again the length varies. This final contradiction
proves the required route \(c,a,u,z\).

### Finishing at spread three

Apply the same argument with the reversed ordinary
approach \(P'\) to get \(d,b,v,y\) avoiding \(c,z\),
where \(b\) is immediately before \(d\) on \(P'\).
We have \(a\ne b\) by square exclusion with \(s\),
and \(u\ne v\) by the square \(c,a,u,y,c\)
that equality would give. If \(u=b\) or \(v=a\)
then \(a,b\) are adjacent. Follow \(P\) to \(a\)
and then \(b,d,z,y,c\). This is simple since \(b\)
is outside \(P\), by the penultimate-site argument.
It gives clean length \(f+4\), impossible.
Thus \(c,a,u,z,d,b,v,y,c\) is a physical octagon,
also impossible.

## Ordinary clean spread four

At \(j=4\) necessarily \(g=4\), and the clean
offsets from \(f\) are \(0,1,4\) with 2 optional.
Indeed 3 is absent, since its presence would give
\(g=5\). A three-edge last leg therefore starts from
offset one. We adapt the [component argument](fork_disjoint.md#the-component-at-the-last-mark).
The extra possible offset two requires one additional
use of the chart.

Choose a traversal \(x,d,w,c\), with three legs
\(P,Q,R\) of lengths \(f-1,p-1,p-1\). In \(H\)
take a path \(x,\ldots,c,y,z,d\) by a fan there.
Its prefix to \(c\) has length \(f\). As in the
linked proof, \(P\) ends via \(z\), avoiding \(y\).
Otherwise it either reaches \(c\) too soon or
can be extended through \(d,z,y,c\), giving the
forbidden clean length \(f+3\).
The leg \(Q\) avoids \(y\) since the last part from
\(y\) would need at least \(p-2\) edges and \(dy\)
would give a square with \(s,c\). Thus \(R\)
contains \(y\) immediately before \(c\). Indeed
if it missed \(y\), replacing the last edge of
\(P\) by \(z,y,c\) and reversing \(R,Q\)
would lengthen the traversal. The position follows
by shortest length.

Number \(P\) from \(u_0=x\) to \(u_{f-2}=z\)
and \(u_{f-1}=d\). Let \(A\) be the component at
\(c\) after deleting \(P,y,w\) from the interval.
At least one \(u_i\) with \(i<f-2\) sees \(A\)
by last intersection of the fan prefix with \(P\).
Every path \(u_i\) to \(c\) via \(A\) has length
\(f-i\), since the path via the initial part of
\(P\) can extend by three to \(d\). Also \(d\)
does not see \(A\), since a traversal of \(P\)
followed by an approach through \(A\) to \(c\)
would be a clean path through both marks with
a shortest first leg. No three-edge last leg
can follow a shortest prefix here.

In particular \(Q\) misses \(A\), since it cannot
use the rest of \(P\) or \(y\). The site \(w\)
does not see \(A\) either, since reaching \(c\)
through \(A\) instead of \(R\) gives a traversal
whose last two legs miss \(y\), already excluded.
Hence **\(R\) misses \(A\) except at \(c\)**.
It cannot enter \(A\) from \(P\), and its visit
to \(y\) is immediately before \(c\).

If \(z\) sees \(A\), the length of a \(z,c\)
path via \(A\) must be one, two, three or five
using \(P\) up to \(z\). One gives a square
with \(d,s\), two a square through \(y\).
In a tree through \(A\) link \(u_i,z\) to
\(c\) with common final section of length \(r\).
Write \(k\in\{3,5\}\) for the length from \(z\).
Follow \(P\) to \(u_i\), use the tree to reach
\(z\), and finish at \(d\). The clean length
with the bare edge included is \(f+k+2-2r\).
Thus it must equal \(f+1\), so \(r>0\) and
the new approach misses \(c\). It can therefore
continue from \(d\) through the same \(Q,R\)
to give a strictly longer traversal. This is
impossible.

Two earlier sites \(u_i,u_j\) with \(i<j<f-2\)
seeing \(A\) would likewise give, using their
tree paths sharing a final segment of length \(r\),
a new approach to \(d\) of clean length
\(f+2(f-j-r)\). Here \(r<f-j\), so the
length exceeds \(f\). If \(r=0\), it is at
least \(f+6\), impossible. Otherwise it again
extends along \(Q,R\), a contradiction.

Thus the only contacts of \(A\) are among
\(u_i,y\), and the \(u_i,c\) chain has rigid
length \(f-i\ge3\). The [rigid chain proof](fork_disjoint.md#a-rigid-chain)
applies unchanged. A component hanging off the chain
would give clean spread at least nine via \(y,z,d\).
Every internal bivalent off the ends of each chain
block must therefore see \(y\) directly, impossible
in a rigid nonbridge by [the common-neighbor lemma](rigid_routes.md).
The last internal site of the remaining path must
also see \(y\), giving clean length \(f+3\) by
finishing via \(y,z,d\). This is the last contradiction.
