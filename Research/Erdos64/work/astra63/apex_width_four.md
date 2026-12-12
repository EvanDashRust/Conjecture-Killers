# Four units of spread with at most two links to an apex

**Computer-assisted lemma.** Let \(D\) be a finite simple
2-connected graph, with nonadjacent \(s,x\) and \(\deg_D(s)\ge3\).
At most two vertices other than \(s,x\) have degree two.
Call these vertices exceptional. Suppose \(D\), with a fresh
vertex \(w\) joined to the exceptional vertices, contains
neither a square nor an octagon. Then the simple \(s,x\)
path lengths in \(D\) have spread at least five.

Spread at most three is already impossible by the
[width-three classification](apex_width_three.md), since
both ends there have degree two. Assume spread four.
Take a longest path \(P=0,\ldots,m\), with \(s=0,\ x=m\).
Thus \(m\ge6\). The following two checks have no assumed
order cutoff.

Run from this directory with Python 3 and g++ supporting
C++20, using assertions.

~~~sh
bash high_spine_replay.sh > /tmp/spine.log && diff -u high_spine.txt /tmp/spine.log
~~~

The [replay log](high_spine.txt) records the tests below.
The [script](high_spine_replay.sh) uses the same physical
graph data and ear comparison routines as the
[spare theorem](spare.md#replay-and-independent-checks).

## Components away from a longest path

A chord has span two, four or five. Every component \(V\)
of \(D-P\) has at least two distinct contacts on \(P\) by
2-connectivity. Any path between contacts internally in
\(V\), for gap \(g\), has length in \([g-4,g]\)
by substitution. Hence contacts are spaced at least three
apart, since gap two would give a square.

There are at most four contacts. Take a path \(Q\)
between the extreme contacts through \(V\), then extend
it to a tree touching every other contact by exactly one
edge at that contact. All added interior sites are in
\(V\). This is possible by connectivity of \(V\),
starting with the nonempty interior of \(Q\).
Use the minimal such subtree, so every edge separates
contacts. In the sum of tree distances between consecutive
contacts, edges of \(Q\) occur at least once, and every
other edge occurs at least twice, since the extremes are
on the same side of such an edge. The sum is bounded by
the total gap \(g\). Since \(|Q|\ge g-4\), at most two
edges can have been added.

Call a component ordinary when it contains no exceptional
vertex. Two contacts alone are impossible for an ordinary
component. Its completion by the contact edge is 2-connected
by the single-deletion test in \(D\), and its transit
spread is at least [nine](disjoint_core.md#a-strict-spread-threshold),
contradicting the interval of width four. Only the square-
and octagon-free version of that bound is needed here.

Retain an ordinary component with its extreme contacts
and the links to them, omitting all other path sites.
For four contacts every \(Q\) has length \(g-4\),
and each neighbor in \(V\) of an intermediate contact
is compulsory on every \(Q\). Indeed the tree can start
by approaching \(Q\) through any chosen neighbor, so
its two new edges have to be direct links to \(Q\).
They occur in contact order, with distances between
successive contacts in the tree exactly the three
gaps, by equality in the sum. In particular the first
and last internal vertices of \(Q\) cannot see either
intermediate contact, since the gaps are at least three.

The retained graph in this case is a chain of blocks
between the extremes. A component hanging at a single
chain vertex would need to reach an intermediate contact
to avoid disconnection in \(D\), impossible by the
compulsory-neighbor condition. The mandatory sites are
junctions, so every nonbridge block would have rigid
lengths between its chain ends and degrees at least
three off these ends, impossible by spread nine.
Thus the chain is a path, making the first internal
vertex exceptional. This excludes four contacts.

With three contacts call the middle one \(j\).
The tree argument gives \(|Q|\in[g-4,g-2]\), and
**every** approach to an internal site of \(Q\) from
\(j\) internally in \(V-Q\) has length at most two.
Again there is no component hanging off the chain of
blocks between the extremes. Its attachment is internal
since \(V\) is connected even after omitting the extremes.
The component must also reach \(j\). Take \(Q\) through
the attachment. The hanging component with its two
contacts has spread at least nine, contradicting the
bound of two on approaches.

All bivalents off the chain ends must see \(j\).
Spreads add along the chain, so each nonbridge is one
of T,A,C of the [width-three list](apex_width_three.md)
with \(j\) as apex. There are at most three successive
bridges, since otherwise three consecutive internal sites
see \(j\) and form a square with it.

## Checking the spine

The [Python check](high_spine.py) uses the width-three
chain generator for this two-unit spread. It tries each
chain and every possible extreme gap, from the longest
transit plus two to the shortest plus four. An edge
between extremes cannot belong to the retained graph.
Try all positions of \(j\) leaving gaps at least three,
joining \(j\) to the required internal bivalents or,
if none are required, any one internal vertex. It is
enough to test this subgraph. Keep the underlying path
segment throughout, reject squares and octagons and check
all paths across the segment against the segment length
and that length minus four, since the remainder of \(P\)
can be retained. Exactly three placements survive. The
chain is a three-edge path whose two internal sites see
\(j\), with gap pair \((3,3),(3,4)\) or \((4,3)\).
No other internal sites are available for further links.

Call these placements and the span-four and span-five
chords long pieces. Each shortens its interval of \(P\)
by at least three in one substitution. Hence any two
long pieces overlap in at least one path edge, since
otherwise both substitutions together would shorten by
at least six. Their intervals share a common edge and
cover at most fourteen path sites as their spans are at
most seven. Identical placements are impossible even
for two components, because they would give a square
through the two contacts at the first gap.
The span-two chords cannot have consecutive starts,
by squares. Hence their intervals are edge-disjoint
and there are at most four, covering at most eight sites.

All remaining path sites must either be exceptional or
contact a component containing an exceptional vertex.
Indeed every internal nonexceptional site needs another
incidence, and the path endpoints do too. These remaining
sites can be partitioned into at most two groups, each
of at most four sites, by assigning each to an exceptional
point or component witnessing this. Thus
\(m+1\le14+8+8=30\).

For \(11\le m\le29\) enumerate all long placements in
increasing order of first contact, breaking ties by type,
testing their common overlap and physical constraints.
The first start can temporarily be normalized to zero.
Add the span-two chords overlapping the first long interval
in an edge, allowing one additional path edge before or
after the interval. This gives 60 local configurations.
Try every translation on the path. Outside that first
interval at most one further span-two chord is possible,
and only for first span four or six, since the other
long types shorten by four already. The case without
long pieces uses all placements of up to four span-two
chords. All tests on partial intervals are necessary by
extension along \(P\).

Partition the remaining sites as above, allowing the
empty set. Two sites of a group must be spaced by at
least three, so three sites in any three successive
positions are impossible. For each group of two, add
an ear connecting those two contacts. For a group of
three or four add a tree to the first three, ignoring
the fourth. Such a tree exists in the component with
one link to each selected contact and three positive
arm lengths. Enumerate the three pair sums with the
gap and cycle tests, determining the arms uniquely.
The two groups use disjoint new vertices. Check all
paths across the full spine and all squares and octagons.
No test is imposed on groups of size one. No placement
survives. This is a necessary-condition test and need not
recover all edges of the putative graph.

## Checking the shorter paths

For \(6\le m\le10\) the [ear replay](high_spine.cpp)
starts with the entire path, using no other structure
from the preceding enumeration. Keep a partial graph on
these sites and possibly additional sites, with up to
two designated exceptional vertices. Require degree at
least three except at \(x\) and those designated, where
two suffice. If two exceptions are designated, forbid
paths of length two or six between them, since they
both see \(w\). At any deficient site one of the
following branches preserves a realization of the target.

* If the site is itself exceptional, designate it.
* Otherwise use a missing incidence. It may be a chord
  or enter a component outside the partial graph.
  There are at least two old contacts by 2-connectivity.
  With at least three use a tripod to any three including
  the site, as above.
* With just two contacts, the component must contain an
  exceptional site. Otherwise its two-contact spread is at
  least nine. Every transit can be inserted in the same
  \(s,x\) path context, contradicting spread four. For
  this assertion, the partial graph completed by \(sx\)
  stays 2-connected under chords and ears, including
  tripods as two ears. A cycle containing \(sx\) and
  an edge of an added ear must use that whole ear.
  The component itself with its contact edge restored
  is 2-connected by the same deletion test in \(D\),
  so some transit passes through an exceptional site.
  Add that ear and designate the new exceptional site.

Use the [physical ear constraints](short_independent.cpp)
on each ear, and all three pair sums for tripods. These
are necessary even when the other arms are ignored.
They require the \(s,x\) lengths to stay in
\([m-4,m]\), and exclude squares and octagons.
All lengths fit in the enumerated range since each
ear lies on an \(s,x\) path in the enlarged physical
graph. The script checks the optimized ear masks against
explicit physical insertions through \(m=8\) by default.
A different audit ceiling is the optional script argument.

The deficient site is chosen by minimizing a count
of chord and tripod options, independent of the other
two branches. Truncation in this count only occurs at a
tie with an earlier choice, so a truncated list never
supplies the branches. Each extension increases either
edge count or designated sites. A degree-complete state
or storage overflow would abort. All rows close without
either event, with largest visited order 33. This proves
the lemma.
