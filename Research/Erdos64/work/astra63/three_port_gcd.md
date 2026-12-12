# A direct difference-gcd test for three bivalent ports

Let \(X\) be finite, simple and 2-connected. Give two distinct
vertices \(s,t\) as terminals and assume all other degrees are
at least three except possibly one bivalent. Then the gcd
of differences of simple terminal path lengths divides four.
In particular it is **one** when \(X\) is nonbipartite.
This elementary argument suffices in the three-port case of
[menu switching](menu_switches.md). The stronger step result
in [the terminal comparison](terminal_comparison.md) is not needed.

If \(X\) has exactly three bivalent ports, all other degrees
at least three, no dyadic cycle and order below the
[one-defect minimum](detour_margin.md), it is nonbipartite.
Otherwise join two same-color ports. This creates only odd
cycles and leaves just one bivalent, impossible. Thus every
port pair has gcd one. Combined with the [cubic estimate](cubic_three_margin.md)
in the cubic case, the full path menus satisfy (1) of menu
switching with \(W=|V(X)|-1\). The same implication holds
whenever the [one-spare estimate](spare_detour.md) applies.

## A crossing edge in a simple 3-connected graph

In a simple 3-connected graph \(R\) with a distinguished edge
\(uv\), there are two internally disjoint \(u,v\) paths
avoiding \(uv\), with an edge joining their interiors.
Indeed choose two such paths \(P,Q\) by Menger and minimize
the distance between their interiors in the connected graph
\(R-\{u,v\}\). Write \(D\) for a shortest joining path with
ends \(x\) on \(P\), \(y\) on \(Q\), and no other vertices
on the two paths.

If \(D\) has an internal vertex, connectivity after deleting
\(x,y\) gives a path from some internal \(z\) of \(D\)
to \(a\in V(P\cup Q)-\{x,y\}\) with interior missing all
three paths. For \(a\) on \(P\), replace the subpath between
\(x,a\) by \(D[x,z]\) and this new path. This still gives two
internally disjoint paths avoiding \(uv\), even if \(a\)
is a root. Now \(z\) is internal to the new \(P\), closer
to \(y\). For \(a\) on \(Q\) exchange the roles. This
contradicts the minimum. Thus \(D\) is one edge.

## Passing to an innermost piece

Let \(g\) be any common divisor of the terminal length
differences. Suppress the possible nonterminal bivalent,
retaining a length-two edge, all other edges having length
one. If this creates a parallel pair the original graph
has two terminal paths differing by one. Indeed the
length-one member lies on a simple terminal path by
2-connectivity and two disjoint links from the terminals
to its ends. Such a path avoids the bivalent, since a
visit to it would use both those ends consecutively with
it between, and one can insert the bivalent instead of the
edge. This includes the triangle.

Otherwise the suppressed graph is simple and 2-connected
by projection after one deletion. All nonroots have degree
at least three. Regard a root edge as virtual, adding it if
absent. All simple root paths avoiding it have congruent
lengths modulo \(g\), using the inherited lengths.
Whenever a pair \(x,y\) separates the current graph,
choose a component of its deletion missing the roots.
It exists because the surviving roots, if any, are together.
Keep that component with its incidences to \(x,y\) and
replace the rest by a virtual edge \(xy\) with new roots
\(x,y\). The graph remains simple and 2-connected since
after one deletion every surviving component must reach a
surviving root. All nonroot degrees are retained.

The congruence passes to this smaller graph. There are two
disjoint links from the previous roots to \(x,y\) by
2-connectivity, allowing trivial links at common sites.
They cannot visit the chosen component, since the first
contact with \(x,y\) ends a link, and cannot use the
previous virtual edge since both old roots are occupied.
They extend all new root paths avoiding the new virtual
edge with the same additive cost. Each reduction strictly
decreases order and retains at least one nonroot, hence
at least four vertices by its degree. The procedure ends
with a simple 3-connected \(R\).

Use the crossing edge just proved, of length \(l\in\{1,2\}\).
The two original tracks and the two paths that cross between
them using this edge in opposite directions are simple and
avoid the virtual edge. The crossed total minus the original
total is \(2l\). Thus \(g\mid 2l\), giving the stated bound
and ruling out a constant path length. Finally an odd cycle
in a 2-connected graph gives both parities of terminal paths
by joining the terminals disjointly to distinct cycle vertices
and taking the two arcs. This proves the gcd-one assertion.
