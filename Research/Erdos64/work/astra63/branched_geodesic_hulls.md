# Private components with one or two branching vertices

Use the geodesic and chain selection of [the physical interval cover](geodesic_interval_cover.md).
The spine sites each have at most one selected exterior incidence. In
particular different selected components have distinct tips and a tip
has a compulsory single joining edge. A component skeleton is a tree
with its leaves at the tips, and either one or two nonleaf vertices of
degree at least three (the hubs). Each skeleton edge represents either
a physical edge or a private connected two-pole, with all internal
degrees at least three and no other exits. Distinct pieces have
disjoint interiors and meet only at the indicated skeleton vertices.
Two-tip ordinary pieces are allowed as in the interval cover. All
graphs under discussion are dyadic-free, and the ordinary pieces and
their proper subpieces satisfy the one-defect comparisons used there.
There is no order or maximum degree bound on the private pieces apart
from these comparison hypotheses.

**Written result.** If \(P\) is an \(s,t\) geodesic of length \(d\)
and \(U\) is the real union of the footprint intervals of these
components, there is a simple \(s,t\) path of length
\[
                             \ge d+|U\cap\mathbb Z|.
\]
In particular full coverage of the integer sites gives a strict detour
of length at least \(2d+1\). This is a physical length result. It does
not interpolate every intermediate terminal length.

For each ordinary nonbare piece with minimum \(a\) and maximum \(B\),
\(B\ge2a+1\). An ordinary nonbare piece has a nonbridge block in its
terminal block chain. Branches hanging off that chain would give a
smaller one-defect graph. Every nonbridge contributes at least three
to its maximum minus twice its minimum by [full_third](full_third.md),
and there are at most one more bridge than nonbridge blocks. A bare
edge has \(a=B=1\). In particular a nonbare **tip** arm has \(B\ge6\):
there is at least one compulsory join in addition to one nonbridge
block whose own maximum is at least five. The route in each chosen
piece can be chosen independently of the routes in all other pieces
on a simple skeleton path.

## A single footprint

Index its two extremes as \(0,S\) in their own coordinate system.
For a single hub or when both extremes belong to the same hub in a
two-hub skeleton, the two arm minima sum to at least \(S\) by
geodesicity. If both arms are nonbare, their extreme passage has
length at least \(2S+2\). They cannot both be bare, since at least
three feet give \(S\ge2\), and geodesicity would force \(S=2\) and
an actual square. If one is bare, say at zero, the other has maximum
at least \(2S-1\). The extreme passage then has length at least
\(2S\). In an isolated hull take any interior foot \(j\): first follow
the spine to \(j\), then connect it to the common hub along its unique
skeleton route and use the long arm to \(S\). This gives at least
\(j+1+(2S-1)\ge2S+1\).

For two different hubs, label those at zero and \(S\) by \(u,v\).
The extreme skeleton route consists of two arms and the \(uv\)
connector. If at least two of these three pieces are nonbare their
maximum sum is at least \(2S+1\). If just one is nonbare the direct
extreme sum is at least \(2S-1\).

* If only the connector is nonbare on this route, its maximum is
  at least \(2S-3\). Each hub has another foot. Take one such
  interior foot at each; their separation is at most \(S-2\). The
  transit between them has length at least \(2S-1\), so it gains
  at least \(S+1\) over its span in an isolated hull.
* If only the extreme arm at zero is nonbare, its maximum \(B_0\)
  is at least \(2S-3\). An extra \(v\)-foot \(j\) gives gain
  \(B_0+1+B_j-j\). Failure of a gain greater than \(S\) would imply
  \(j\ge S-2+B_j\), forcing \(j=S-1\) and that arm bare. Each extra
  \(u\)-foot \(i\) likewise gives \(i\ge S-3+B_i\). Now \(i\le S-2\),
  forcing \(i=S-2\) and that arm bare. The four physical vertices
  \(u,v,S-1,S-2\) form a square. The reflected case is identical.

If all three extreme pieces are bare then \(S\le3\). At least two
feet at each hub force \(S=3\) and the two additional feet are
\(1,2\), at different hubs. They cannot both have bare arms. Indeed
if \(u\) sees 2 then \(u,0,1,2\) is a square; if \(u\) sees 1 then
\(u,1,2,v\) is a square. At an interior foot \(r\) with a nonbare arm,
there is a private passage of length at least seven to **either**
extreme foot, by the \(B\ge6\) bound and at least one further edge.
In isolation this gives a gain at least five on a span of at most two.

## Combining the footprints

Consider one connected component of the real interval union, of length
\(L\), and take an inclusion-minimal chain covering it. Its \(q\)
intervals have strictly increasing starts and strictly increasing
ends. Nonconsecutive intervals are strictly disjoint. Consecutive
intervals overlap in at least one full spine edge, because the tips
belong to distinct components. With \(s_i\) the interval lengths and
\(o\) the sum of neighboring overlap lengths, \(\sum s_i=L+o\).

For \(q=1\) use the isolated constructions, or the ordinary two-foot
bound. For \(q\ge2\) take the direct extreme route of length at least
\(2s_i-1\) in every component except the \(S=3\) all-bare-extremes
case. In that exceptional interval use the costly interior foot \(r\)
and one extreme instead. Replace its left endpoint by \(r\) when
\(r\) lies strictly before the next original left endpoint. Otherwise
replace its right endpoint by \(r\). Take a missing preceding endpoint
as minus infinity and a missing next endpoint as plus infinity.
The latter replacement lies strictly after the original previous
right endpoint, by disjointness of nonconsecutive intervals.
All endpoint changes can be made simultaneously: the new starts and
ends still increase strictly. Nonconsecutive intervals remain
disjoint. Write \(s'_i=s_i-t_i\), so every changed interval loses
at most two edges, and the new overlap sum \(o'\ge o-\sum t_i\).

Follow each selected passage left to right. Join successive passages
backward along their overlap, or forward along the intervening spine
gap if they have become disjoint. Attach the exterior prefix and
suffix of the original hull. Disjoint nonconsecutive supports and
strictly increasing starts and ends ensure that the spine connector
segments do not meet one another or any nonincident selected tip.
All off-spine interiors used are private. For the resulting simple
path the gain over the original hull is exactly
\(\sum(\ell'_i-s'_i)+2o'\), where \(\ell'_i\) are the lengths of the
selected passages. Each unchanged interval has
\(\ell'_i-s_i-t_i\ge s_i-1\). A changed one has \(s_i=3,t_i\le2\),
\(\ell'_i\ge7\), giving the same inequality. The gain is therefore
at least
\[
          \sum(s_i-1)+2o=L+3o-q\ \ge L+1,
\]
since \(o\ge q-1\) and \(q\ge2\). Join the resulting paths in all
the distinct real hulls by the intervening ordinary spine edges.
Each contributes its \(L+1\) integer sites to the gain claimed.

The many-hub tree case and components with an unsplit multi-terminal
2-connected block are outside this theorem. Its arithmetic and
disjointness are written arguments; no new Lean verification is
claimed.
