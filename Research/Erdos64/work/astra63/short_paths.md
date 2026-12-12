# Nine edges with unrestricted terminal degrees

Let \(H\) be simple and finite, without a square or octagon.
Let \(s,t\) be nonadjacent with \(H+st\) 3-connected.
Then a simple \(s,t\) path of at least **nine edges** exists in
\(H\). This computer-assisted argument does not assume the
terminals have degree two.

Let \(b\) be the maximum length of such a path. The graph
\(H\) is connected since the added edge is not a bridge.
Start with this path, labeled \(0,\ldots,b\). Throughout, keep
a physical subgraph on some of the vertices, together with the
knowledge that restoring \(st\) would make the subgraph
2-connected. This is true initially and preserved by adding
chords or open ears with distinct old ends. Indeed after any
one deletion the surviving new vertices remain connected to
the surviving old graph.

Every path in the completion with two distinct old ends and with
all interior vertices new has length at most \(b\), provided
the path is physical. In the old graph with \(st\) restored,
link the pair \(s,t\) to the two ends by two vertex-disjoint
paths, in either order. This is Menger's theorem, since one
deletion leaves a connected graph with both sets represented.
Use trivial paths at common sites. Neither link can use \(st\)
since they have distinct starts. Concatenation with the new
path gives one simple physical terminal path.

Pick a deficient old vertex \(u\), requiring two neighbors at
the terminals and three elsewhere. Some incident edge in
\(H\) is missing. It goes either to another old vertex (try
every missing physical chord except \(st\)) or to an exterior
component. That component has at least three distinct old
neighbors in \(H\), since deleting at most two sites cannot
disconnect \(H+st\), and there are at least three old sites.
Choose two other contacts \(v,w\) in increasing label order.
Attach \(u,v,w\) as leaves by one edge each to a tree in the
component and trim to the minimal subtree connecting the three.
It is a tripod with branch site \(z\) in the component, even
if two or three attachments use the same exterior neighbor.

Thus it suffices to add a path of length 2 through \(b\)
from \(u\) to \(v\), select any interior vertex \(z\),
and add a path of length 1 through \(b-1\) from \(z\)
to \(w\), all other new sites fresh. The latter bound uses the
path from \(u\) to \(w\) through the tripod. Label new sites
in order along the paths, without constraints on their later
neighbors. Extra incidences in the full graph can be introduced
later, including reuse of any previous new site.

After each ear (including a chord) test every simple path
between its ends in the previous graph for a complementary
length to 4 or 8. Each hit gives a simple cycle because the
ear is new. Also enumerate simple terminal paths in the enlarged
graph, rejecting length 1 or any length above \(b\). All these
obstructions persist under further additions. A target graph
would therefore supply a surviving continuation at every
deficient state, and each continuation adds edges. A state
without deficits is reported as a failure of the proof even if
it would fail another necessary test.

[The replay](short_paths.py) has no size or depth cutoff,
memoization or identification of states. Each path traversal
stops upon reaching the target and forbids all visited sites.
Run `python3 short_paths.py` with Python 3. All states die.
The counts by number of chord or tripod additions, including
the initial path at depth zero, are

~~~
 b   total    counts
 2       1    1
 3       2    1 1
 4       3    1 2
 5       4    1 2 1
 6      10    1 5 4
 7      40    1 11 24 4
 8     141    1 22 71 43 4
~~~

## Independent check and stronger conclusion

[The C++20 implementation](short_independent.cpp) tried each
pair of old feet against all possible ear lengths. It then
combined admissible lengths for the three pairs on a tripod
and chose a deficient site with the fewest possible continuations.
It does not cap the number of children of that site. A new
simple cycle or simple terminal path using any arm uses exactly
two arms, because the center may occur only once and all
intermediate sites are bivalent. Thus all three pair tests are
sufficient. The list of old paths using a jump between feet is
computed by forcing the jump the first time either foot is reached
and then forbidding revisits. For a new cycle only the old paths
of length through seven need checking.

The [receipt](short_independent.txt) gives commands and the exact
counts. For \(2\le b\le10\) direct physical insertion and
path/cycle enumeration also checked each queried mask. The main
run excluded these lengths and each \(11\le b\le18\) under
\(d\ge\lceil b/2\rceil\). Recompiling with
`-O2 -fsanitize=undefined -fno-sanitize-recover=all` in place
of `-O3` reproduced both outputs. The storage guard was not hit.
Thus under the same assumptions **\(b\ge11\)**, and if
\(b\le2d\) then **\(b\ge19\) and \(d\ge10\)**.
