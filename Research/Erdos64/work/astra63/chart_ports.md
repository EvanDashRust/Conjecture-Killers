# Three paths at four ports

**Lemma.** Let \(H\) be a finite simple undirected graph with
disjoint two-element sets \(L=\{u,v\}\) and \(R=\{x,y\}\).
A separator is a vertex set meeting every \(L\)-to-\(R\) path,
and is allowed to include ports. Suppose the only separators of
size at most two are \(L\) and \(R\) themselves.

A **chart** consists of three simple paths from \(L\) to \(R\)
of three distinct endpoint types in \(L\times R\), with disjoint
interiors and no port internal to any path. A direct edge is a
path. There exist two charts whose omitted types form a perfect
matching between \(L\) and \(R\). The paths of one chart are
simultaneously available with one another. No disjointness
between the two charts is asserted.

No degree bound, triangle exclusion or connectivity of a
completion is needed. The rerouting argument adapts
[Three long channels](../shore_push/ThreeLongChannels.md)
to ports of arbitrary degree.

## Doubling a prescribed port

We show that there is a chart with two paths starting at \(u\).
It is harmless to delete edges within \(L\) and within \(R\).
Indeed every \(L\)-to-\(R\) path has a subpath from its last
left port before its first right port to that right port,
containing no internal port. This observation also holds after
arbitrary vertex deletions.

For a preliminary integral flow, orient edges incident with
ports outward from \(L\) and inward to \(R\), keeping both
directions of each edge between nonports. Use capacity three
on these arcs, including the direct arcs from \(L\) to \(R\).
Give each nonport capacity one by vertex splitting. From a new
source supply capacities two at \(u\) and one at \(v\). Give
\(x,y\) capacity two each to a new sink.

A cut of capacity below three uses only vertex-capacity arcs,
including the source and sink arcs for the ports. Their vertices
would form a separator of cardinality at most two, by the path
truncation above. They cannot include all of \(L\) or all of
\(R\), whose respective capacities are three and four. Hence
the maximum flow has value three.

Decompose an integral flow into three paths, discarding any
circulations. No port is internal and no nonport occurs on two
paths. Exactly two start at \(u\), the other starts at \(v\).
If the two from \(u\) end at different ports these paths already
give a chart. Otherwise relabel the ends to obtain two routes
\(P_1,P_2\) from \(u\) to \(x\) and a route \(Q\) from \(v\)
to \(y\). Both routes from \(u\) can be copies of a direct edge
in this preliminary flow. We shall keep just one of them.

## Rerouting at the other end

For \(i=1,2\) let
\[
              H_i=H-(V(P_i)\setminus\{u\}).
\]
In particular \(x\) is absent. If in \(H_i\) there are two
paths from \(y\) to distinct members of \(L\), disjoint except
at \(y\), then neither has an internal port. Reverse them and
take them together with \(P_i\). This gives the chart with
two paths starting at \(u\).

Suppose both fan attempts fail. By the vertex version of
Menger's theorem there is a vertex \(p_i\ne y\) in \(H_i\)
whose deletion separates \(y\) from \(L\). Here a target
itself may be deleted. Equivalently adjoin a new vertex with
neighbors \(u,v\), and apply Menger between \(y\) and that
new vertex. The reversed route \(Q\) survives in \(H_i\),
so \(p_i\) exists on \(Q-\{y\}\), possibly at \(v\).
In particular, if \(P_i\) is a direct edge then \(H_i=H-x\)
and already \(\{x,p_i\}\) is a forbidden separator. This
handles any duplication of a direct edge without ever using
two copies in a chart.

Interchange the two routes if necessary so that \(p_1\) occurs
weakly before \(p_2\) on \(Q\) read from \(y\) toward \(v\).
Take any path from \(y\) to \(L\) in \(H-x\), stopping at the
first member of \(L\).

* If its first contact with \(P_1\cup P_2\) is on \(P_2\),
  including the case of contact at \(u\), follow that prefix
  and then \(P_2\) to \(u\). The result lies in \(H_1\), so
  it hits \(p_1\). This hit is on the prefix because \(P_2\)
  misses \(Q\).
* If first contact is on \(P_1-\{u,x\}\), the symmetric argument
  shows that the prefix before contact hits \(p_2\). Take its
  portion through \(p_2\), then follow \(Q\) to \(v\). This is
  a walk in \(H_1\), so it hits \(p_1\). If \(p_1=p_2\) the
  original path already hits it. Otherwise the appended tail
  of \(Q\) misses \(p_1\), by the chosen order.
* Without either contact the path ends at \(v\) and lies in
  \(H_1\), so it hits \(p_1\).

Consequently \(\{x,p_1\}\) separates \(L\) from \(R\).
It is neither \(L\) nor \(R\), the desired contradiction.
The argument allowed arbitrary further edges at \(x\), since
the fan tests and the final separation both remove \(x\).

## Complementary omissions

By symmetry each port can be doubled in some chart. Collect
the omitted types of all charts. For each port at least one
collected type avoids that port, since a chart doubling it uses
both types incident with it. A nonempty family of edges in
\(K_{2,2}\) without a disjoint pair has a common endpoint.
Indeed two different intersecting edges form a star and any
edge meeting both must also use its center. Thus two collected
types form a perfect matching, as claimed.

Conversely, the two complementary charts force the separator
condition. A separator avoiding all four ports must meet the
three disjoint interiors in either chart, or is impossible when
a path is direct. A separator containing \(u\) but not \(v\)
has to meet the two paths from \(v\) in the chart doubling
\(v\). These avoid \(u\) and share only \(v\), so it needs at
least two more sites. The other ports are symmetric.
