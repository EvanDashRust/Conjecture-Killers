# Cycles outside a physical two-mate routing

Assume the exact hard (3,3) shore of `SixPortNonrigidity.md`. Also assume
every two-mate simple cycle has the same length modulo four. Let R be any
one such cycle in the physical shore; deleting its mates gives disjoint
rails P and Q. Write s for the number of spare sites visited by R.

**Separation lemma.** If a simple cycle Z in B−V(R) has length 2 modulo
four, some connected induced U containing Z, disjoint from R, contains
both spare sites and has precisely four edges leaving U in B. Its six
deficiencies are distinct, three of each color. In particular when s>0
every simple cycle outside R has length divisible by four.

Indeed five edge-disjoint Z-to-R links in B could be trimmed at both
ends to links whose interiors avoid Z and R. They have distinct feet
on Z and on R because the two rims use two incidences at each rim site
(count the mates in the physical graph). Distinct links cannot share an
interior site by subcubicity. Three must end on one rail. For any two of
these three, replace the rail interval by the links and either arc of Z,
keeping the other rail. Both resulting systems are vertex-simple and
disjoint. Equal residues require twice either arc length to equal |Z|
modulo four. All three pairs of Z feet would have odd separation on
the even rim, which is impossible. By edge Menger there is a cut of at
most four in B separating all of Z from all of R. Contracting the two
sets for this application is only a device to find the cut. Take the
component of Z on its side. Its physical cubic deficiency is at most
4+2, since only the two spare sites can occur off R. `CyclicCuts.md`
forces equality and its stated six-distinct-deficiencies conclusion.

**Long two-mate cycle under residue rigidity.** By `CyclablePorts.md`
there exists a two-mate R visiting both spare sites. Every such R of
length L, if nonspanning, satisfies |B| <= L + 4(L−4). For a spanning
R one has |B|=L directly. More precisely every nonempty component C
of B−V(R) has |C| <= 4(d(C)−2), with d(C) its total cubic deficiency.
Summing uses d(C) equal to its count of attachments (both spares are on
R); in total there are at most L−2 such edges, since each nonspare rim
site has one further incidence and each spare has none. If there are c
components, the stronger bound is |B| <= L+4(L−2−2c).

Here is the general size estimate used above. Let C be any connected
simple subcubic graph in which every simple cycle has length divisible
by four and there is no C4 or C8. Split it at all bridges. A remaining
piece is either a singleton or a 2-connected block (a cut vertex in a
nontrivial bridgeless piece would need four incidences). Every cycle is
chordless: its two arcs cut by a chord each have length 3 modulo four,
contrary to their sum. In a noncycle 2-connected chordless block the
degree-three sites induce a forest, by Plummer's minimally 2-connected
graph theorem. With t cubic and z degree-two sites this gives at least
t+2 incidences from cubic sites to low sites and hence t<=2z−2. The
block contains a theta: start with a cycle and take an ear in the
2-connected noncycle graph. Summing the lengths of its three cycles,
each at least twelve, gives at least eighteen edges in the theta, hence
at least seventeen sites. Consequently z>=7. Its order is at most
3z−2 <= 4(z−2). A cycle block has order z>=12 and obeys the same bound.
A singleton has deficiency three and order one. If there are b bridges,
the deficiencies of the b+1 pieces sum to d(C)+2b, proving the estimate.
[Plummer's theorem, statement and proof](https://arxiv.org/pdf/1309.1841#page=9).

This restriction uses actual incidence of both mates on the same simple
cycle. It leaves open whether the long cycles obtained this way fill the
length gaps up to a dyadic. The length estimate uses the written
`CyclablePorts.md` and `CyclicCuts.md` inputs.
