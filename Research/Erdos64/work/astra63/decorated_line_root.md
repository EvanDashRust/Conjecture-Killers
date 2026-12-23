# Private marked pieces with only line-site transport

This version of [the decorated mark exclusion](decorated_lines.md)
uses **one-defect** tests. It needs at most two ends but no
unimodular probability measure on all vertices and no degree or
volume moment. The zero-change case below has a direct proof.

Consider a random connected locally finite infinite simple graph F
with at most two ends, carrying a nonempty system of disjoint oriented
double rays called lines. Root on the lines and assume mass transport
between their sites with the entire graph as decoration. Mark some
vertices. Assume the following.

1. Joining the marked sites to one new vertex z gives no dyadic
   simple cycle, and every physical site has degree at least three
   counting one for a mark. The degree of z is unrestricted.
2. No finite nonempty dyadic-free simple graph with minimum degree
   at least two and at most one bivalent embeds after deleting at
   most one vertex in F. It suffices to impose the direct comparisons
   of [the finite group and parallel-part proofs](decorated_lines.md#physical-comparisons-and-power-arms).
   They add selected mark edges to a single new or existing vertex.

**Conclusion.** Almost surely there are no marks anywhere.
In particular there is no nonempty finite set behind one vertex.
One may start with finite connected decorations attached privately
at each bare site, taking F to include them all. There is no
assumption that any of the lines is longest.

## Pruning and stationarity

Use [the pruning argument](decorated_lines.md#pruning-and-transfer-of-the-law).
The induced graph B on sites belonging to some double ray is
connected. Every component outside it is finite with just one
attachment, since otherwise a ray or two disjoint escapes from
two attachments put an outside site on a double ray. The finite
pieces at one site form its group. No deletion of one vertex of
B leaves a nonempty finite component. All lines survive and
the law remains stationary along the oriented line of the root.
Groups with private vertices each have one or two private marks
by the one-defect comparison. Each group containing a mark gives
a private arm to z at a cost c that is a power of two, allowing
one and two. This includes the group at every bivalent of B.

If B has just one end, it is 2-connected. With two ends all
designated lines are longitudinal, by the stationary ordering of
[guards](line_root_two_ends.md#what-is-integrable). In the
presence of cutvertices the same conclusion follows since the
cutvertices separate the two ends and run in both directions
without a first or last cutvertex. The latter follows by
transport, since an invariant finite nonempty set is impossible
even off the lines. Distinct tails to the same end would have
to use a common cutvertex. Thus with cutvertices B is a double
chain of bridges and finite 2-connected blocks with consecutive
cutvertices as poles. No branch can stay in an open gap by the
one-neighbor property. Without cutvertices every edge of B lies
on a longitudinal double ray by the [two-guard argument](two_ended_marks.md#ends-and-guards).
The block-chain statement gives the same assertion when there are
cutvertices.

Consider changes h, positive differences between lengths of finite
alternative sections of double rays with fixed exterior tails,
longitudinal in the two-ended case. A power c is available if an
arm to z of that cost starts on such a ray and misses it thereafter.
A mark anywhere supplies at least one available c. Work on this
invariant event.

## When some change exists

For two ends, almost surely each change h and each available c
satisfy \(4c\mid h\). This is the [stationary strip proof](two_ended_marks.md#stationary-repetition-of-witnesses)
with the [line version of the first-hit bound](marked_hier.md#longitudinal-changes).
Use a fixed bounded strip enclosing the separate change and arm
witnesses, bounding also its degree sum in B and its first-to-last
visits on the distinguished line. Such bounds may be chosen on
a positive-probability subevent of any contrary event. Use
disjoint selected strips and connectors along the line, joining
within the facing guards. These joins and the actual arm or
change options have total length \(O(k)\) over k strips, since
the successor gap of first hits on the line has finite mean.
Private groups used by distinct witnesses have different bases.
There is no estimate on the total order of the gaps or groups.
Alternate changes and arms and keep a frequent residue of the
base coordinates modulo h. The lengths between ranks \(i<j\)
include
\[
             F_j-F_i+2c+hu,\qquad 0\le u\le j-i.
\]
When \(4c\nmid h\), the two-part of h divides \(2c\), so
arbitrarily large dyadics are congruent to \(2c\) modulo h by
periodicity on its odd factor. The [integer selection lemma](discrete_scales.md#integer-selection-lemma)
gives a contradiction. Countably many fixed choices suffice.

If B is 2-connected with two ends, the deterministic
[bounded-link reduction and cap proof](two_ended_marks.md#reduction-to-bounded-exact-links)
now apply. Its bounded guard degree sums are available by the
same selection, taking one sufficiently large fixed bound on a
positive-probability event. If there are cutvertices, a nonconstant
chain passage has a nonconstant block turn. Take \(g=4L\) for
the largest available power L, bounded by any one h. Between
its two poles the block has all lengths congruent modulo g by
substitution, and every power arm off a through passage in that
block and its groups costs at most \(g/4\). This is impossible
by [the variable-turn proof](variable_core.md#reducing-one-block).
For clarity, its deterministic part uses just the cost bound
and congruence. Unequal parallels are excluded by the cyclic
placement count, then the cycle of the reduced block is excluded
by the same count or the small-cost matching. The two live
corners here are precisely the two poles. All passages extend
to longitudinal rays and the relevant group arms remain off
them. Variations of a finite section in the chain can always
be enclosed between two cutvertices, so do require a nonconstant
turn somewhere.

For one end let g be the positive gcd of the changes. The
[one-ended arm theorem](one_end_marks.md#other-possible-costs)
is deterministic at this step. It gives an available c for
which the two-part of g divides \(2c\). Thus there is an h
with \(4c\nmid h\). Install the two witnesses on the root line,
separately, by [finite puncture and a collar](decorated_lines.md#a-line-in-a-one-ended-block).
Other lines may be used. The installation, repetition and
integer selection proof there uses only stationarity on this
line and local finiteness. For example, use countable exhaustion
to bound the support and doubled ball order on a set of positive
frequency and thin for disjointness. It gives the same impossible
lengths as above.

## No changes, including the one-ended case

Write \(L_i\) for the oriented root line with \(L_0=o\).
Every finite substitution on this line has exactly the old
length if it misses the rest of L, since the tails remain
unchanged. Thus every proper ear between \(L_i,L_j\) costs
\(|i-j|\). There is no chord.

Each component W of \(B-L\) has at most two feet on L.
Otherwise attach one edge to each of three distinct feet,
as leaves of a finite tree in W with those three leaves added.
All three pair distances are the corresponding index differences.
This would put the middle leaf on the path joining the other
two, impossible. Each W is finite. An infinite W behind at most
two feet would yield an extra end separated from all the line
tails. The one-ended hypothesis or longitudinality rules this
out. Thus each W has exactly two feet, by absence of finite
one-neighbor sets. Its foot interval has length at least three
by simplicity and square exclusion.

No two foot intervals strictly interlace. Indeed with tips
\(a<b<c<d\) and pairs \(ac,bd\), use the ear from a to c,
the reversed line to b and the other ear to d. The gain is
\(2(c-b)>0\). Hence for any foot interval \([a,b]\) the
finite subgraph of B consisting of that line section and all
components with both feet in it has **full stars** away from
the ends. It contains two internally disjoint a,b passages,
and is 2-connected. For the latter assertion the line section
and the spanning ear give a cycle including the poles. Any
component cut off after deleting a site and missing the surviving
cycle would be a finite component in B after that deletion,
since there is no other exit. Every a,b path in the subgraph
is an admissible substitution of the same length.

Apply [the exact parallel-part argument](exact_line.md#parallel-parts-and-the-unused-branch)
to this finite cell, retaining its physical groups. In detail,
the interiors of two disjoint equal-length passages cannot be
connected off the poles, since crossing along a connecting
path in the two ways would give a larger total. Thus the cell
splits in parallel, each branch a chain of bridges and smaller
constant-length 2-connected cells. Each route in a branch has
at least two interior bivalents by descent, or because a bare
route has length at least three. These bivalents have private
groups with marks. Including all internal groups and z therefore
leaves only the two poles possibly bivalent. If either pole
had higher degree, the one-defect test would be violated.
Hence both have degree two in the cell, with just two branches.
In particular each index starts at most one foot interval and
ends at most one. For starts use the larger of two purported
intervals with the same start, and for ends reflect. The unused
branch of the spanning ear supplies a power arm to z at the
left pole **avoiding the right pole**, by the second parallel
comparison. Its interior before z lies in W and the groups
there, so it misses the entire line and all arms from other
components. No groups at the poles are needed for this arm.

At every start use that arm, and at each bivalent on L use
its group arm. Choose ties by independent labels. The arms
are private apart from z, even at nested intervals. Let b be
the probability of a bivalent on L and s the probability
of a start. End probability equals s by stationarity, counting
each finite span separately. Every nonbivalent on L has an
incident W, hence
\[
                         1-b\le2s.
\]
Also \(b>0\). If there is any component, choose an interval
of minimum span. Its interior sites have no outward contacts
by noninterlacing and minimality, and are bivalent in B.
If there is no component all sites are bivalent. Existence
anywhere on the line implies positive root probability by
stationarity. The starts are not bivalent. Consequently the
armed fraction \(p=s+b\) satisfies \(2p\ge1+b>1\).

On the other hand restrict to arms of costs at most a fixed
power C. If a marked position i has retained cost \(c_i\),
all values \(i+c_i\) and \(i-c_i+4C\) are distinct across
both lists. A collision of like signs gives a cycle of twice
the larger cost, necessarily at least four. Opposite signs
give a positive line gap \(4C-c_i-c_j\) and a cycle of
length \(4C\). Both are forbidden by the actual disjointness
of arms. Counting on N consecutive sites and taking expectations
gives \(2Np_C\le N+4C\) for the truncated armed probability.
Send N to infinity then C to infinity. This contradicts
\(2p>1\) and completes the proof.

The zero-change proof uses no mean radius of cells about the
line. It works also without assuming a mark exists at the
outset. The result does not on its own supply a two-ended
bound or a locally finite path-root law for finite graphs
under only one-defect comparisons.
