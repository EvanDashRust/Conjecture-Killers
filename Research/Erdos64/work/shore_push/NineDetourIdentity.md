# An integral two-unit identity for the actual mate path totals

Fix a genuine (3,3) hard shore and any physical two-mate cycle R that
visits at least one spare site, with disjoint crossing rails P,Q. The
following is unconditional on the residues of its alternatives.

**Rim identity.** For every simple cycle Z disjoint from R, there are
three ordered pairs (u_i,v_i) of physically attainable two-mate rail
totals such that sum_i(v_i−u_i)=|Z|. Each pair comes from changing
only one rail of the original R, with the other rail left intact in
both alternatives. The same rail can be kept for all three pairs.

Every edge cut separating Z from R in B has size at least five: the
component on the Z side containing Z has at most one old spare site,
no mate ends, and deficiency at least six by `CyclicCuts.md`. Take
five disjoint links by Menger, trimmed exactly as in `OffRailResidues.md`.
Three go to the same rail, with three different feet on Z. For each
of the three consecutive arcs of Z between those feet, use its end
links to replace the interval on that rail. The other choice is the
complementary Z arc. If the first arc length is a_i then v_i−u_i is
|Z|−2a_i, a signed difference. As the three a_i sum to |Z| this
proves the identity. Distinct detours here need not be disjoint from
one another; each is disjoint from its retained opposite rail.

**Chord identity.** If any simple cycle outside R has a physical edge
as a chord, apply the rim identity to its two chord cycles and to the
original cycle, reversing the pairs for the original. The resulting
nine real pairs satisfy

    sum_{i=1}^9 (v_i−u_i) = 2.

The reason is that the two chord cycles together count the original
perimeter once and the unit chord twice. Consequently the gcd of all
two-mate total differences is exactly two. In nine independent copies
one can select one through system from each copy with aggregate length
sum u_i, or with length sum u_i+2. Only the validity of *each* path
pair is asserted inside the original shore. The two different pairings
of the four terminals both work with the physical end mates.

**When the identity is forced.** Write L=|R|=|V(R)|. If |B|>5L,
the off-rim graph must contain such a chord. Indeed consider any
connected chordless simple subcubic graph C of girth at least six,
allowing forests. Split at bridges as in `OffRailResidues.md`. In a
noncycle 2-connected block the t cubic sites induce a forest with at
least two components by Plummer's theorem, hence t<=2z−4 where z is
its number of degree-two sites. The block contains a theta, whose three
cycles of length at least six give at least nine edges and eight sites.
Thus z>=4, and t+z<=3z−4<=4(z−2). The same last bound holds for a
cycle block and for a singleton with deficiency three. Summation over
bridges gives |C|<=4(d(C)−2). Off R the total deficiency is at most
(L−s)+(2−s)<=L where s>=1 is the number of visited spares. Hence if
there were no physical chord we would have |B|<=5L (strict when any
vertices are off R). This argument does not assume all cycles outside
R have the same length residue. [Statement of the forest theorem](https://arxiv.org/pdf/1309.1841#page=9).

Combining with `ShortMarkedDiameter.md`, the explicit cubic polynomial
upper bound there applies even if the gcd of total differences is any
integer greater than two. Outside that diameter range one has a bounded
signed representation of two by nine differences, independent of all
graph parameters. For an actual series of nine disjoint copies, join
successive exits bijectively to the next entries, and put a mate across
the two starts and another across the two final ends. Both selections
then give single real cycles, differing by two, including exactly the
same number of join edges. This conditional composition requires actual
disjoint copies and does not impose an absolute dyadic length.

## Four pairs suffice

Write the chord as uv and the other two u–v arms of the theta as A,B'.
Take five disjoint links from the WHOLE theta to R (the same cut proof
applies). Neither u nor v has an external incidence, so all five feet
are strictly inside the two long arms. There are only four choices of
arm and target rail. Two links therefore join the same arm, say A, to
the same rail. In the order from u to v on A call their feet a,b.
Use the tails from a to u and from v to b, and join them by either uv
or B'. In both cases this is a simple physical a–b path, disjoint
from the two trimmed links and the opposite rail. The two alternatives
realize a difference |B'|−1 in attainable total lengths. Apply the
three-pair rim identity to the cycle B' plus the chord, of length
|B'|+1. Subtracting the previous difference supplies an explicit
four-pair signed representation of two. Thus four independent copies
already permit the aggregate step two.

If instead two disjoint links join different arm interiors to one
rail, only two pairs suffice. Split A into lengths a,b at one foot,
and B' into c,d at the other, in both cases ordered from u to v.
The four internal choices have lengths a+c, b+d, a+1+d, b+1+c.
Each is simple and the rest of the rail total is identical. The sum
of the last two exceeds the sum of the first two by two. This
additional location condition is not required for the four-pair bound.

The number four is sharp for the local attachment data alone. In
`chord_exchange.py` take three links from each long arm to its own rail,
and one further rail-to-rail rung. Both sets of three contacts can have
six orders, and the rung can have four positions on each rail. Of the
576 templates, only four lack a formal two-copy chord-only step. These
have the rung before all contacts on both rails or after all on both,
and both arm orders aligned increasingly or both aligned decreasingly.
`chord_exchange_audit.py` uses a separate cycle-space enumeration for
the increasing, initial-rung example. There are 270 simple cycles,
46 carrying both mates. Its explicitly lengthened bipartite crossing
graph has no physical dyadic at all, and the least k for which k-fold
sums of the 46 two-mate totals differ by two is exactly four. The
lengths are encoded by the edge list and formula in the script; the
realization has many degree-two sites and degree one at mate ends
before adding the mates. It fails the six-deficiency and minimum-degree
hypotheses. It isolates the need for additional incidences to reduce
four to one in an actual shore. Run both scripts directly with Python.
