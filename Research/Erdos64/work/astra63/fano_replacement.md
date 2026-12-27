# A limit on replacing the seven matching configurations

**Finite negative result.** Consider any of the [seven configurations](fano_obstructions.md#the-exact-local-test) with precisely its listed incidences and the edge uv. There are five unfilled sockets at distinct vertices after reserving the deficits at s,t. Regard each as having one old edge into an unknown exterior. In the normalization with the cut-three exclusion there are no other internal edges besides the ones indicated, since inside B only uv remains after omitting st.

There is no smaller simple subcubic replacement of the following kind, even if a disconnected replacement is allowed.

1. Select k of the five socket identities to retain. Each keeps its old outside edge. All other outside edges from the configuration are removed and each such removal is charged one unit of degree deficit in the exterior. No other exterior change is made.
2. After counting the retained outside edges the new piece has all degrees two or three, with at most two units of total deficit including those outside losses. It has no internal simple dyadic cycle.
3. Every simple path in the new piece between two retained ports has a simple path of the same length in the original piece between those specific ports. Prices exclude the two exterior edges. This is the individual path containment test for a replacement independent of outside path lengths.

Indeed \(3\le k\le5\). Different retained sockets must have distinct new sites. Otherwise a pair would have a zero turn, absent from the original. Write r for the new order and d for the number of its bivalents after counting the retained edges. Then
\[
                   k\le r<2|A|+3,\qquad 0\le d\le k-3,\qquad
                   3r-k-d=2|E_{\rm new}|.
\]
The largest r is ten, so only internal lengths four and eight need testing. Give indices zero through \(k-1\) to the retained positions, in the order of their old names. The order of unused interior vertices is arbitrary. Choose every possible bivalent subset among named sites and the number of bivalents among unnamed sites. Give the latter the lowest unused indices. This exhausts the degrees up to relabeling.

The [enumerator](check_fano_replacements.py) computes the old menus by literal simple paths. For the first site with unfilled internal degree, join all required further neighbors from later sites with unfilled degree. Each step fills that site's degree exactly. An edge closing a path of three or seven is rejected. So is any new port path outside its old list. Both failures persist under further additions. Unused nonport vertices of equal residual degree and no assigned edges are interchangeable. The check may thus choose earlier ones first, but never compares with the vertex currently being filled. I also repeated the search without this last symmetry rule. Neither search reaches a complete replacement. The [receipt](check_fano_replacements.txt) gives the number of degree and port choices and four counts for each pattern, in order of visited nodes, short-cycle rejections, path rejections and nodes with too few remaining neighbors.

This does **not** say that the configuration cannot be reduced. A proof may exploit the actual exterior, allow path prices outside the old menus when they cannot close a power, reroute the external edges, or replace a larger region. In particular, even a positive individual containment test would still need simultaneous disjoint paths for a cycle passing twice through the new piece. The search finds an obstruction before needing that stronger requirement.
