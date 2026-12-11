# A triangle-free radius-four bound of 5m

**Written theorem.** Let \(J\) be a finite simple triangle-free graph
with no square or octagon, and take a root of degree \(m\). Require
degree at least three at distances one through three from the root,
except for at most \(p\) vertices of degree two at distance three.
Then
\[
                      |B_J(r,4)|-1\ \ge\ 5m-p .
\]
In particular this gives \(5d\) in the unmarked minimum-degree-three
case. Deleting a prescribed incident edge \(rw\) in a triangle-free
graph of minimum degree three gives \(m=d-1\), \(p\le 1\), since
\(w\) is then at distance at least three. Thus \(n-1<5d-6\)
guarantees a square or octagon avoiding the prescribed edge. This
improves the slope in [the earlier matching proof](../shore_push/MarkedRootInactiveMatching.md)
using an additional layer. For small degrees see the separate
[computer-assisted result](marked.md).

## Choosing the representatives

Call the neighbors of the root labels. Every distance-two host has
just one label, and each label has at least two hosts. Among hosts
with the same label, if at least two have host neighbors, those host
neighbors have a common label and all the involved edges are isolated
edges in the full host graph. This is the active-host rule from
[the incidence proof](incidence.md), obtained from the two chosen
edges, the common label and the return via the other labels and the
root. It works with arbitrary multiplicities. The labels with repeated
active hosts therefore come in pairs, joined by a matching of their
active hosts.

Choose two hosts per label, forming \(A\). For a paired set of labels
choose both ends of two of their matching edges. At all other labels
include the unique active host if one exists. No chosen host now
touches an unchosen host. Write \(B\) for the sites in the closed
radius-four ball outside the root, labels and \(A\). Let \(B^+\)
be those with a neighbor in \(A\), and \(Z=B\setminus B^+\).
Every site of \(B^+\) is at distance three, so all its neighbors are
visible and none is a label. The hosts of a common chosen label
are called twins. The ends of a simple four-edge path in \(A\cup B\)
that belong to \(A\) must be twins.

Let \(I,L,R\) count the vertices of degree zero, one, and at least
two respectively in \(J[A]\). We call the latter cores. A core's
twin is inactive (degree zero), by the repeated-active rule. Thus
\(I+L+R=2m\).

## A count in the incidence forest

Form the incidence graph \(D\) between \(A\) and \(B^+\). The
[forest argument](incidence.md) applies unchanged to the chosen
representatives. An alternating six-cycle contradicts the two- and
four-edge tests, and an alternating six-edge path from a host closes
its first and last two-edge segments via the two repeated labels to
an octagon. Squares are excluded. Each tree has at most one active
host. At tree distance two, the host neighbors of two active sites
would be twins and the active-host rule would make the two sites
themselves twins, a square. At tree distance four the two sites are
twins, and their host neighbors give a second four-edge route through
a common label, disjoint inside from the first (its middle host is
inactive). This gives an octagon.

For a tree meeting \(B^+\), let \(i,a,l,b\) be its respective counts
of inactive hosts, active hosts, leaves of \(J[A]\) and sites in
\(B^+\). Its surplus is
\[
 b-i-l=1-a+\sum_{v\ \mathrm{inactive}}(\deg_D(v)-2)
          +\sum_{v\ \mathrm{active}}\deg_D(v)-l\ge 0.
\]
Indeed \(a\le1\), and every inactive host needs two incidences and
each leaf needs one. Summing gives
\[
               |B^+|=I+L+E=2m-R+E
\]
for total surplus \(E\). Charge one unit of surplus to each core
having a contact in \(D\), using the active sum.

Call a site of \(B^+\) a singleton if it has exactly one neighbor
in \(A\). Count it in \(U\) if its host's twin has **no** singleton.
We claim \(U+E\ge R\).

Take a core with no incidence. Its inactive twin gives a singleton
counted in \(U\) if it has any singleton. The only remaining case
is an inactive twin with at least two nonsingleton neighbors.
These two sites each see exactly one other host, and the two other
hosts are twins by the four-edge path between them. Indeed any choices
of the additional hosts have equal labels and cannot coincide by
square exclusion. No third nonsingleton is possible at the middle
host (there are only two representatives of any label). None is
possible at an end host by the alternating six-edge path ban or a
cycle in the forest. Thus this is the only middle host in its tree.

With no active end, the term \(1-a\) provides the unit. With an active
end of incidence degree at least two, a unit remains even after paying
for that end if it is a core, or subtracting \(l\) if it is a leaf.
If the active end has incidence degree one, its only incidence is
shared. The opposite inactive end therefore supplies a singleton
counted in \(U\). This payment was not already used for a core with
no incidence, since the opposite end's twin is the active end with
an incidence. These charges are distinct, proving the claim.

## The fourth layer pays the rest

Any two \(B^+\)-neighbors of a site in \(B\) must be singletons whose
hosts are twins. Coinciding hosts would give a square. Every choice
of different hosts forces twins by the four-edge rule. In particular
there are at most two such neighbors.

A singleton counted in \(U\) cannot have a simple two-edge path from
it in \(J[B^+]\). If it has at most one neighbor there, it needs
a neighbor in \(Z\) unless it is an exception. This neighbor cannot
serve any other member of \(B^+\). Otherwise the singleton is the
center of a three-vertex path component there. Both ends are
singletons with twin hosts, neither counted in \(U\), and each
needs an incidence to \(Z\) unless exceptional. Charge half a unit
per such incidence, since a site of \(Z\) can supply at most two.
The three-vertex components are disjoint. Total losses from exceptions
are at most \(p\). Hence \(|Z|\ge U-p\) and
\[
                   |B^+|+|Z|\ge 2m-p .
\]
Adding the \(m\) labels and \(2m\) representatives proves the theorem.
