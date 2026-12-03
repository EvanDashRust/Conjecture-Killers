# A physical step of two from a peripheral cycle off the rails

Let B be an exact hard (3,3) shore as in `OffRailResidues.md`. Choose
a two-mate rim R visiting at least one spare site, and call its disjoint
crossing rails P,Q. For any component C of B−V(R), take a nonempty
connected vertex set U in C containing every site adjacent to R and
every spare in C. If C−U contains a cycle, the genuine two-mate
spectrum has two lengths differing by **exactly two in one shore**.

Among simple cycles in C−U take Z maximizing the order of the
component K of C−V(Z) containing U. At least one site x on Z has a
neighbor in K, since C is connected. Any other component W of C−Z
has no neighbor on R because all interface sites belong to U. All its
exterior edges therefore go to Z, and there are at least two since B
is bridgeless. Their Z feet are distinct and different from x by
subcubicity. Connect two of them through W and complete the cycle by
the Z arc avoiding x. This cycle avoids U, and its main component
contains all of K as well as x, a contradiction. Thus C−Z is connected.
Any chord of Z likewise has distinct ends different from x. Keeping
the chord and just the arc that avoids x contradicts maximality again.
Every Z vertex is an ordinary cubic site and is outside the interface,
so each has an exterior neighbor in the one connected graph C−Z.

Take five disjoint Z-to-R links as in `NineDetourIdentity.md`. Their
interiors lie in C−Z; at least three reach the same rail, say P. Each
single Z site can reach P in this way, since C−Z is connected and
contains all the relevant interface sites. Consider linkable subsets
of Z, requiring distinct P feet and avoidance of the two rims inside
the links. These are the independent sets of a matroid: in the unit
vertex-capacity network orient edges away from Z at their starts and
into P at their ends. Given linkable I,J with |I|<|J|, augment the flow
starting from I with available starts I union J. A simple augment
cannot return to the supersource, so it retains I and adds a start of
J outside I. This proves exchange; heredity is immediate. Its rank
is at least three, and there are no loops.

Write |Z|=2m. On its cyclically numbered vertices form the pairs at
distance m−1. The graph of these pairs has gcd(2m,m−1)<=2 connected
components. If every pair were dependent, all sites in each component
would be parallel nonloops in the matroid, giving rank at most two.
Thus some such pair has disjoint links into P. Replace the P interval
between their feet by the two links and either of the two Z arcs. These
arcs have lengths m−1 and m+1. Both systems retain the same Q and the
same mate edges, giving two physical simple cycles differing by two.

**A size bound.** Suppose the exact step is absent and let L=|R|.
Then for EVERY choice of such connected sets U_C, their union with R
is a connected feedback vertex set in the physical shore B+both mates.
All vertices outside the set are cubic. For a connected set K containing
R and all spares, if the remaining forest has f sites in c components,
its cut has size f+2c. From K the cut size is at most |K|−2 since K
contains the cycle R, all degrees are at most three and both spares are
in K. In particular |B|<=2|K| whenever the rest is a forest.

One can choose the connected sets small. Put D0=diam(B+both mates).
In each C use every interface site and every spare there as a center.
Every site is within D0 of a center in C: follow a shortest physical
path to R and stop before the first hit. A multi-source search gives
connected cells of radius D0. Pick a tree on the cell adjacency graph
and join the centers of its adjacent cells by paths of at most 2D0+1
edges within them. These paths together with the centers have at most
1+(2D0+1)(b−1) sites for b centers. Over all components there are at
most (L−s)+(2−s)<=L centers, since R visits s>=1 spares. It follows
that absence of a physical step two requires

    |B| <= 2(2D0+2)L.

Taking the short R of `ShortMarkedDiameter.md`, and noting that D0 is
at most diam(T)+4 when the two spare sites are inserted, gives an
O((1+diam(T))^4) order bound. In particular if diam(T)=o(|B|^(1/4))
along an unbounded sequence of hard six-port shores, every sufficiently
large member realizes an exact two-edge increment. This statement gives
two neighboring attainable even lengths; their absolute positions
relative to powers of two are a separate issue.

`PeripheralMateStep.lean`, theorem `Erdos64.Peripheral.two_physical_cycles`,
kernel-checks the physical last step. Given a Mathlib simple rim of length
2m, a site on it at distance m−1 along the rim, and a simple return
path intersecting the rim only at its endpoints, it produces two Mathlib
simple cycles differing in length by two and containing every return-path
edge. In the routing above, the return path consists of the two links and
the complement of the replaced rail interval on the original two-mate rim.
The proof does not assume that either concatenation is a cycle. Pinned
build from `work/mathlib4`: `lake env lean ../shore_push/PeripheralMateStep.lean`.
Reported axioms: `propext`, `Classical.choice`, `Quot.sound`. The separator,
peripheral-rim, and link-existence arguments are written proofs, independently
reviewed in `OneCopyPeripheralAudit.md` (also gives a one-exception version).
