# Many bounded detours or high volume at a long isometric cycle

**Written result, 11 December 2026.** On a globally isometric cycle
a path off the cycle cannot shorten its nearer arc. Here we force
many independently usable **strict increases** unless many vertices
lie off the cycle. All graphs are finite and simple, and all path
and cycle lengths count actual edges.

## The volume inequality

Let \(H\) be 2-connected and square-free, of minimum degree at
least three except possibly at a single bivalent vertex \(q\).
Let \(F\) be a cycle isometric in \(H\) of length greater than
\(6t\), where \(t\ge2\) is an integer. Thus distances in \(H\)
between sites of \(F\) agree with the shorter cyclic distances.
Take any set \(S\) of sites of \(F\) at distance greater than
\(t\) from \(q\) if it exists. Let \(Y\) contain all sites off
\(F\) within distance \(t\) of \(S\).

A detour is a path with distinct ends on \(F\), interior off
\(F\) in \(Y\), of length at most \(2t\), strictly longer
than its shorter arc on \(F\). We can find \(m\) detours such
that the shorter arcs are vertex-disjoint, the interiors of the
detours are vertex-disjoint, and
\[
                  |S|\le 10t m+2|Y|/t .
\]
One may restrict all shorter arcs to the union of the closed
cyclic \(2t\)-neighborhoods of sites of \(S\). Thus when all
these neighborhoods are inside a specified segment of the cycle,
every replacement lies on that segment. All choices of replacements
are compatible.

**Three contacts.** Suppose a tree with interior off \(F\)
has three distinct cycle sites added as leaves, with pair distances
in the tree at most \(2t\). Isometry puts these sites on an arc
of length at most \(2t\). Indeed one of the three gaps exceeds
\(2t\) since the circumference exceeds \(6t\), so its complement
has length at most \(2t\). If the three tree distances equaled
the corresponding arc distances, the distances to the middle leaf
from the other two would sum to their mutual distance. In a tree
this is impossible since the middle site is a leaf. Isometry
therefore gives a strict increase at some pair. Its shorter arc
is contained in the arc just found.

**Selecting the detours.** Take any maximal compatible family
under the stated arc restriction. Discard from \(S\) the sites
within cyclic distance \(4t\) of any selected shorter arc.
Each arc uses at most \(2t\) sites since its length is strictly
less than \(2t\), so at most \(10tm\) sites are discarded.
Write \(S_0\) for the survivors. There can be no further detour
whose shorter arc is contained in a closed cyclic
\(2t\)-neighborhood of a single site \(v\in S_0\).
Such an arc misses the previous arcs. If its detour interior
met that of a selected detour, the meeting site would be at
distance at most \(t\) along each detour from a nearer end.
By isometry the two ends so chosen are at cyclic distance at
most \(2t\), putting \(v\) within \(4t\) of a selected arc.

For each \(v\in S_0\) choose one neighbor \(w_v\) off \(F\).
It exists by degree since \(F\) is induced. Let \(A_v\) be
the component of \(H-V(F)\) containing it. This component must
have at least two distinct contacts on \(F\) by 2-connectivity.
If \(|A_v|<t\), all its sites lie in \(Y\) and none is \(q\).
With three or more contacts, choose three including \(v\) and
join their links by a tree in \(A_v\). Every leaf pair has distance
at most \(|A_v|+1\le t\). Three contacts give a forbidden further
detour.

With exactly two contacts, take just \(A_v\) and its edges to
the two contacts, omitting any edge between the contacts.
Completing at the contacts yields a 2-connected graph, since
after any one vertex deletion an excursion through the rest of
\(H\) can be replaced by the completion edge. If one contact was
deleted there is no such excursion in a simple path. All interior
degrees are at least three. By the
[arbitrary-terminal corollary](general_steps.md#arbitrary-terminal-degrees)
the two contacts have paths through \(A_v\) differing in length
by two. Each has length at most \(|A_v|+1\le t\), and the
longer one strictly exceeds the short arc by isometry. This is
again a forbidden further detour. Hence \(|A_v|\ge t\).

Inside \(A_v\) the ball of radius \(t-1\) about \(w_v\) lies
in \(Y\) and contains at least \(t\) sites, by connectivity.
No site belongs to three of these balls. Otherwise join the
three selected neighbors to that site in the common component
by paths of length at most \(t-1\). In their union take a shortest
path tree rooted there and add the three incident links to the
cycle as pendant edges, trimming unnecessary branches. All tree
sites off the cycle lie in \(Y\), and pair distances between
the three contacts are at most \(2t\). Three contacts again
give a forbidden further detour. Counting membership proves
\(t|S_0|\le2|Y|\), giving the inequality.

## Application at an exterior component

Use the [short-return setting](short_return_core.md) and its
constants \(D,d,C,b,k,r,P,Q\). Take the globally isometric
cycle at a foot of \(W\) proved there, consisting of a path
of length \(l\ge d\) with interior in \(W\), and a return in
\(T\) of length at most \(b\). For
\[
                 2\le t\le k-C+1,\qquad 6t<l,
\]
take \(S\) to be the interior sites at distance along the path
greater than \(b+2t\) from both ends, excluding those within
distance \(t\) in \(H\) of the possible defect. At most
\(2t+1\) sites are excluded by the defect, as their pairwise
cyclic distances are at most \(2t\) and they fit on one arc of
that length. For this last assertion take one such site as
origin and use the extreme offsets within \([-2t,2t]\). Their
separation is at most \(4t\), and the complementary arc exceeds
\(2t\), so their separation is at most \(2t\).
Thus \(|S|\ge l-2b-6t-2\).

Each selected site on the path has distance greater than \(b+2t\)
in \(H\) from its first foot by isometry. As \(T\) has diameter
at most \(b\), all off-cycle sites required in \(Y\) are in
\(W\). We can therefore take \(Y=W\setminus V(F)\). All selected
shorter arcs lie strictly inside the path. Replacing any subset of
them gives another ear between the same feet.

Fix disjoint tails in \(T\) from the feet to \(x,y\) of total
length \(z\le b\) as in the short-return proof. Set
\[
      A=P-r+C+z+l,\qquad B=Q-r-C+z+l .
\]
The [chain interval](chain_returns.md) supplies each cycle length
from \(A\) to \(B\). Every selected detour costs between one
and \(2t-1\) extra edges, at most \(2k-2C+1\le B-A+1\).
Activating them successively yields intervals overlapping or
abutting. In particular every integer through \(B+m\) starting
from \(A\) is realized. All cycles use one actual ear, the two
fixed tails, and one complete chain path.

Let \(L\) be the smallest dyadic at least \(A\). Then
\(m\le L-B-1\), and the volume inequality gives
\[
 |W|\ge l-1+
 \frac t2\bigl(l-2b-6t-2-10t(L-B-1)\bigr).
\]
The additive \(l-1\) counts the vertices of the original ear
inside \(W\). This is strongest when the next forbidden length
is near the end of the chain interval. It need not give a useful
improvement when that distance is large. The degree condition
alone has not eliminated the large-volume alternative.
