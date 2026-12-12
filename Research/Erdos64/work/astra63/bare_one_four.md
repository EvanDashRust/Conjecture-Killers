# A bare first interval with deficits one and four prohibited

Use the [local setting of the bare disjoint interval](fork_disjoint.md).
In particular \(c,d\) are the input marks, joined by bare edges
to \(s\), and there is no input rung. Denote the two exits
by \(x,w\). For a nonempty finite length family \(L\), use
\[
 h(L)=\min\{a\in\mathbb Z:a\ge\max L,\ (a-L)\cap\{1,4\}=\varnothing\},\qquad
 \widehat L=(\max L+h(L))/2 .
\]
The adjustment is monotone under inclusion and commutes with
translation, as in [gap transport](gap_transport.md).

**Claim.** With these adjustments on the unrestricted and
clean path families at the exits,
\[
   \widehat\Phi>2,\qquad\widehat\Psi>3,\qquad\widehat O>2 .
\]
No assumption about the opposite interval is required.
An unrestricted route may visit the other exit, a clean route
avoids it. Write \(U_i,F_i,f_i\) for the actual unrestricted
maximum, clean maximum and clean minimum. A hat uses the
adjustment instead of a maximum. Set
\(Z=f_x+f_w\), \(W=\max(\widehat U_x,\widehat U_w)\).
Thus \(\widehat\Phi=W+\min(\widehat F_x,\widehat F_w)-2Z\),
\(\widehat\Psi=\widehat U_x+\widehat U_w-2Z\), and
\(\widehat O=\min(\widehat\Phi,\widehat\Psi-1)\).

## The short prefixes

The [charts](chart_ports.md) in the interval \(E\) give
the traversal orders \(x,d,w,c\) and \(w,c,x,d\) in
one naming of the marks. Write \(f=f_x,p=f_w\).
Appending one arm gives
\[
                   U_x\ge f+2p-2,\qquad U_w\ge2f+p-2.
\]
In particular \(\widehat\Psi\le3\) would imply
\(Z\le7\) and \(U_x+U_w\le17\).

Whenever \(\min(U_x,U_w)\le13\), use the
[three-terminal classification](spare.md). The interval
with its bare arms is 2-connected by the one-deletion
property. Both exits have degree at least two by the
charts, and only \(s,x,w\) can be bivalent. The
triangle is too small. Here are the remaining possibilities,
using the masks there. Only choices of \(s\) with its two
neighbors nonadjacent are relevant. Columns may be exchanged.
The clean length intervals in the table include all integers.

| Mask | \(s\) | First clean set | Second clean set | \(U_x=U_w\) |
|---|---|---|---|---|
| 380208 | 0, 1, 2 | \([2,4]\) | \([2,4]\) | 6 |
| 439472 | 0 | \([2,5]\) | \([2,5]\) | 6 |
| 48641120 | 0, 1 | \([2,6]\) | \([2,6]\) | 7 |
| 91311172 | 1, 2 | \([3,5]\) | \([2,6]\) | 7 |

One direct way to reproduce the clean columns is to delete
the other bivalent and start at \(s\). At a site \(v\)
with visited set \(S\) containing \(v\), return \(\{0\}\)
if at the destination, otherwise take the union over
\(u\in N(v)\setminus S\) of one plus the recursively
obtained set at \(u,S\cup\{u\}\). Use the vertices
numbered from zero and the masks of the classification.
The columns were checked by enumerating those simple paths.
Each clean and unrestricted family contains its maximum
minus one and two. This forces \(h-\max=5\), since the
only candidate increments below five not already excluded
by the maximum are two and three. Both inequalities therefore
hold in every row. This proves the unrestricted claim and
allows us to take \(U_x,U_w\ge14\) in the rest.

## The small clean range

Suppose \(\widehat\Phi\le2\). Choose \(x\) minimizing
the adjusted clean maximum and put
\(j=F_x-f,\ g=\widehat F_x-f\). We have
\[
       W\le f+2p+2-g,\qquad f\le p+4-g,\qquad
       14\le W\le 3p+6-2g,\qquad g\le4.                \tag{1}
\]
A deficit four from the clean maximum would require a
positive increment, so \(j\le3\). The table gives
all possibilities.

| \(j\) | Clean set at \(x\), translated by \(-f\) | \(g\) |
|---|---|---|
| 0 | \(\{0\}\) | 0 |
| 1 | \(\{0,1\}\) | 2 |
| 2 | \(\{0,2\}\) | 2 |
| 3 | \(\{0,3\}\) or \(\{0,1,3\}\) | 3 |
| 3 | \(\{0,2,3\}\) | 4 |

Indeed an immediate predecessor without the second
predecessor costs one unit at half weight. Both together
would give \(g\ge2+5/2\).

Use the same [trimmed graph and contacts](fork_disjoint.md#contacts-and-exact-traversals)
\(H\) in \(E-w\) as in the bare interval proof.
Write a traversal for either order \(x,d,w,c\)
or \(x,c,w,d\). Each has excess at most \(4-g\) over
\(f+2p-3\), so all contacts on such traversals are
direct by the nine-unit spread. When \(j=3\), (1) gives
\(p\ge5\) and every traversal has the same excess.
Indeed the excess is zero or one and two lengths differing
by one would force \(W\ge f+2p-2+1+1\) by monotonicity.

## Leaves and three-edge legs

As in the [two-leaf argument](fork_disjoint.md#two-leaves-away-from-x),
if \(H\) has two leaf interiors away from \(x\),
each contains one mark and each contact there is direct.
At \(j=0\) rigidity forces both leaves to be bridges,
giving a square through \(s\). At \(j=3\) equality
of traversal lengths gives exactly the same contradiction
as in the linked proof. At \(j=1,2\) the leaf lengths
from junction to mark have spread at most two.
The [width-three classification](apex_width_three.md)
applies to a nonbridge leaf, since every bivalent off
its junction and mark sees \(w\) directly. At \(j=2\)
no consecutive lengths are possible. Thus only bridges
are available, again impossible. At \(j=1\) a nonbridge
must be a triangle with its third site seeing \(w\).
Either type of leaf gives \(p\le3\), contrary to (1).

Otherwise a path in \(H\) from \(x\) through one mark
to the other exists. Its leg between the two marks
costs at least three, since \(cd\) is absent and
length two closes a square with \(s\). The prefix
and the entire path give clean lengths after adding
one edge. Hence \(j=3\), and on **every** such
path the leg costs exactly three and the prefix
before the leg costs \(f-1\).

If \(H\) has more than one block left to consider,
\(x\) and one mark are in the same leaf interior,
with the other mark in the opposite leaf. A leaf
containing \(x\) off its junction must contain a
mark there, since otherwise its junction and \(w\)
would separate both sides. The far leaf has rigid
mark-to-junction paths of length at most two, by
fixing a path through the near mark to its junction.
Thus the far leaf is a bridge by square exclusion.
Its mark must see \(w\) directly, as in the
[far-leaf argument](fork_disjoint.md#a-three-edge-leg-when-j4),
since any contact there can be used in a traversal.
This contradicts \(p\ge5\).

Now \(H\) is 2-connected. Take a fan giving
\[
                       x,\ldots,c,y,z,d .
\]
Write \(P\) for the prefix through \(c\). A contact
from a site of \(H\) to \(w\) can use discarded
vertices, with spread at least nine for a nonedge.
We use the following rerouting observation repeatedly.
Fix an available traversal, say \(x,d,w,c\), and
write \(R\) for its first leg to \(d\). If a contact
site \(v\) has a path in \(H-R\) to \(c\), then
each of its contacts is direct. Follow that path
from \(v\) to first contact with the two remaining
legs. Use the initial part and the selected contact
to replace the rest of that leg towards \(w\).
If a private contact is already used on the traversal
it can itself be varied, otherwise its interior is
disjoint from the traversal. This constructs a traversal
using the selected contact, proving the observation.

The first leg \(R\) cannot pass through \(y\).
Otherwise follow \(R\) to \(y\), then go to \(c\),
and take the two later legs in reverse order.
This shortens a traversal since \(dy\) would give
a square with \(c,s\). It follows \(y\) cannot be
bivalent in \(H\), since its necessary contact would
be direct by the edge \(yc\), contradicting \(p\ge5\).
If \(z\) were bivalent it could not lie on \(R\):
the only way to reach it before \(d\) would be
through \(y\). Then the same observation using
\(z,y,c\) again gives a contradiction. If the available
traversal starts via \(c\) instead, the roles reverse.
In particular **both \(y,z\) have extra incidences
in \(H\)**.

## Where the extra incidences return

Follow an extra edge from \(y\) or \(z\) to first
return on the displayed path. This is possible by
2-connectivity. A return within the three-edge leg
is impossible: a replacement of a one- or two-edge
segment would have to have equal length, contrary
to simplicity or square exclusion. So the return
site is on \(P\), strictly before \(c\).
If that site is \(i\) edges before \(c\) and the
new link has length \(a\), following \(P\) up to
the site and taking the link gives clean lengths
\(f-i+a+1,f-i+a+2\), by the two directions to
the marks. Consequently the clean set \(\{f,f+3\}\)
is impossible, and
\[
      a=i+\epsilon,\qquad
      \epsilon=-1\text{ for }\{f,f+1,f+3\},\quad
      \epsilon=1\text{ for }\{f,f+2,f+3\}.                \tag{2}
\]

Take one such link from each of \(y,z\). Their
interiors must be disjoint, since a common interior
would supply a longer replacement of \(yz\) off the
chosen path. Suppose their feet on \(P\) are different.
Write \(i>k\) for their two distances before \(c\).
From the earlier foot follow the new links and \(yz\)
to the later foot, then resume \(P\) to \(c\).
The increase over the original prefix is
\[
                  (i+\epsilon)+1+(k+\epsilon)-(i-k)
                       =2(k+\epsilon)+1 .
\]
This is at most three. Thus \(k+\epsilon=1\),
forcing \(\epsilon=-1,\ k=2\).
The later foot must see \(z\), since seeing \(y\)
would give a square with the last two edges into \(c\).

## Coincident feet cannot be the only choice

Suppose no two links have distinct feet, so all
return at a single \(u\), at distance \(i\)
before \(c\). Each link length \(i+\epsilon\)
is at least four. Indeed the link at \(y\), the
last \(i\) edges to \(c\) and \(cy\) form a cycle
of length \(2i+\epsilon+1\). Using instead the
link at \(z\) and the return \(c,s,d,z\)
gives \(2i+\epsilon+3\). For \(\epsilon=-1\)
positivity requires \(i\ge2\), and \(i=2,3,4\)
give a square or octagon. For \(\epsilon=1\)
the values \(i=1,2\) do likewise.

In the notation of the rerouting observation, if the
available traversal starts \(x,d,w,c\), take a link
at \(y\), which \(R\) misses. For the other order
take the link at \(z\) instead. We give the first
case. The component of \(H\) off the displayed
\(x,\ldots,c,y,z,d\) path containing the inside of
this link meets only \(u,y\) on that path. Indeed any
other contact would give a different foot or a forbidden
replacement within the leg. Take the component together
with these two sites and the incident links. This graph
has 2-connected completion by \(uy\), by 2-connectivity
of \(H\). Its \(u,y\) lengths are rigid at
\(i+\epsilon\) by (2).

The interior avoids \(R\) since the only ways in and out
are \(u,y\) and \(R\) misses \(y\). Every interior site
can reach \(y\) in the component with \(y\) added, so
can reach \(c\) off \(R\). Therefore every contact to
\(w\) there is direct. All bivalents off chain ends in
each nonbridge block must consequently see \(w\) by
degree. But the paths in each block are rigid, impossible
by [the common-neighbor lemma](rigid_routes.md). This
leaves a path of length at least four. Its first three
internal sites all see \(w\), giving a square.
The same argument when the first leg ends at \(c\)
uses the link at \(z\) and reaches \(d\) off that leg.
This excludes the coincident-feet case.

## An octagon from the two directions

We have proved that on \(P\) the site \(u\) two
edges before \(c\) sees \(z\). We also need a path
in the other direction with **this same last leg**.
There is an extra edge at \(d\) in \(H\). Follow
it to first return to the chosen path. It cannot
return at \(y,z\) by the one- and two-edge replacement
test. A return strictly before \(c\) gives an
\(x,d\) path avoiding \(c,y,z\), as desired.

If it returns at \(c\), we have a second three-edge
leg \(c,y',z',d\) internally disjoint from the first.
Apply the extra-incidence argument to this leg to get
a link from \(z'\) to a strict prefix site. This
link cannot meet \(y\) or \(z\). A path off the
two legs and prefix joining their internal sites
would give a longer \(c,d\) leg by taking the longer
choice of the two cross orders. Indeed the old parts
of those two orders have lengths summing to six, so
one has length at least three before even adding the
link. Thus we can again reach \(d\) avoiding \(c,y,z\).

The resulting \(x,d\) path extends by \(d,z,y,c\)
so has length \(f-1\). The proof just given applies
in this reversed order, showing that its site \(v\)
two edges before \(d\) sees \(y\).
Write the two final pairs of edges as \(u,a,c\)
and \(v,b,d\). These segments avoid the opposite
mark and both internal sites of the three-edge leg.
We have \(a\ne b\) by square exclusion through
\(s\), and \(u\ne v\) since otherwise \(u,a,c,y,u\)
is a square. Neither \(u=b\) nor \(v=a\) is possible
since it would shorten the clean distance to \(x\)
via the other mark. Thus
\[
                   u,a,c,y,v,b,d,z,u
\]
is a physical octagon. This contradiction proves the claim.
