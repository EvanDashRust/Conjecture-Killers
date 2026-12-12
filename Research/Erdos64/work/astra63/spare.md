# Short paths at three possible bivalents

**Computer-assisted theorem.** Let \(H\) be finite and simple,
with no square or octagon. Let \(s,t\) be distinct vertices
of degree at least two. Require the completion \(H+st\)
to be 2-connected, allowing the edge already to exist.
Every other vertex has degree at least three except possibly
one further vertex of degree two. If the longest simple
\(s,t\) path in \(H\) has at most **thirteen edges**, then
\(s,t\) and the exception are three actual bivalents, and
up to isomorphism \(H\) is one of the following five graphs.

| Order | Edge mask | Distances between the three bivalents, sorted | Largest degree |
|---|---|---|---|
| 3 | 7 | 1, 1, 1 | 2 |
| 7 | 380208 | 2, 2, 2 | 3 |
| 7 | 439472 | 2, 2, 3 | 3 |
| 8 | 48641120 | 2, 2, 2 | 4 |
| 8 | 91311172 | 2, 3, 3 | 4 |

The mask bits from least to most significant correspond to
the pairs \(0\le i<j<n\) in lexicographic order. Minimize
the integer over numberings in nondecreasing degree.
For **every** pair of bivalents, every length from their
distance through \(n-1\) occurs on a simple path. A path may
pass through the third site. In particular the two eight-site
graphs would be lost under a cubicity assumption.

## Replay and independent checks

Run from this directory with g++ supporting C++20 and Python 3,
assertions enabled.

~~~sh
bash spare_replay.sh > /tmp/short64.log && diff -u spare_replay.txt /tmp/short64.log
~~~

The [log](spare_replay.txt) includes the full node counts.
The [script](spare_replay.sh) extracts the existing graph
and ear routines from [the earlier checker](short_independent.cpp)
at SHA-256 `d1cb847d56f970750751442019fbcf6d61ccff01f386799e304081f9ba24340c`.

First, the ordinary rows exclude a terminal maximum \(b\le13\)
in a graph without the extra exception when completion is
3-connected and the terminal edge absent. These use the
[original proof](short_paths.md), with minimum length at least
two for every row. For a two-contact piece having a nonempty
interior, all interior degrees at least three and 2-connected
completion by its contact edge, the [nested argument](nested_spread.md)
therefore gives a path of length at least **fourteen** between
contacts, even with leaves at the contacts. The induction only
uses that the bound in the base case can be carried to the parent
by a disjoint pair of outside links. The exceptional vertex is
not allowed in the interior of this piece.

For the [new rows](spare.cpp), start with a longest path
\(0,\ldots,b\), for \(2\le b\le13\). A path of length
at least two exists since the completed graph has the
end edge on a cycle. Include \(0b\) initially just when
present, omitting the two cases that immediately form
a square or octagon. The partial graph with the end edge
restored remains 2-connected. Each added ear has distinct
old feet and only new interior vertices. This also works
for a tripod, which can be added as two ears. Any physical
ear between old sites has length at most \(b\) by two
disjoint links from the terminals to its feet in the partial
completion. The links cannot use the end edge, and may
be trivial if sites coincide.

The search can designate one spare nonterminal of required
degree two. Before designation the requirement is three at
every nonterminal. Choose a site below its required degree.
If this is the actual extra bivalent, the search can
designate it now and continue. Otherwise there is a missing
incidence in the target. It gives a chord to another old
vertex or enters a component outside the current vertex set.
This component has at least two distinct old feet by
2-connectivity of the completed target.

* With at least three feet, take a tree in the component
  joining the inside ends of the chosen incidence and two
  other attachments to distinct feet. Trim with the three
  attachments included to get a tripod with positive arm
  lengths, allowing coincident inside ends. Include it
  without designating a spare. The designation of a new
  bivalent may be deferred.
* With just two feet, the component restored with both feet
  and its incident edges is 2-connected after adding the
  foot edge. Otherwise deleting one site would strand a
  component without a surviving foot in the completed target.
  Thus it **must contain the extra bivalent**. Otherwise
  it supplies a fourteen-edge path, contradicting the ear
  bound. In particular the spare is still unassigned. There
  is a path between the feet through that bivalent, by a
  fan in the two-contact completion. Its interior is in
  the component. Try all such ear lengths and all interior
  positions for the designation. The ear can use a different
  incidence at the chosen foot than the initial missing one.

The number of ordinary extensions (chords and tripods) only
guides the choice of site. When this number is zero the spare
options still run. Once all degrees suffice, report the graph
and keep extending. A complete node with no spare assigned
would abort the calculation and none occurred. Otherwise a
proper target extension still supplies a chord or a tripod,
as a two-foot component is impossible with the spare already
inside. At such nodes use the least foot first to avoid
repeating the same ordinary extension. A target without any
exception can follow the branches that never designate a
spare. A target with an exception can maintain the invariant
that the spare if designated is that exception. Every step
adds edges or makes the one designation.

The old code tests a proposed ear against every complementary
old path giving a square or octagon, and enumerates the
terminal paths using it by a compulsory jump between the
feet in either direction. Every new cycle or terminal path
in a tripod extension uses exactly one foot pair through the
center. All three pair lengths are tested. The inherited
code also forbids inserting a physical end edge, as its
presence is fixed at the start. Every mask for a length
uses index at most \(2b\), and vertex storage overflow
raises an error. No timeout, depth, order or state cutoff
contributes to the proof.

The ordinary rows and the new rows through ten include
a second check of every queried pair using physical insertion
and independent path and cycle traversals for every length.
To extend this check to all rows use `bash spare_replay.sh 13`.
This full comparison also matched the log on December 12.
The [separate labeled search](check_spare.py) fixes the
possible bivalents at 0, 1 and 2 and tries every set of
later neighbors at each vertex through order eight, subject
to minimum degrees and rejection of every square. It checks
2-connectivity of the completion and octagons directly.
This covers every qualifying graph of these orders since
the maximum is automatically at most seven. It compares
the isomorphism types against the 28 completed search nodes
and checks all three spectra by simple path enumeration.
The 28 nodes count construction histories, with no claim of
a unique history per graph.

## Consequences

In the [minimum without a defect](serial_reassembly.md)
delete any vertex. Its three neighbors are the bivalents of
a 2-connected graph. The triangle has a two-edge path and
each other listed graph has a six-edge path between any
two bivalents. Either path closes to a forbidden dyadic.
Thus **every prescribed turn at every vertex** is on a
simple cycle of length at least seventeen, since the path
has length at least fourteen and a sixteen-cycle is forbidden.
No assertion that the cycle hits a power is made.
