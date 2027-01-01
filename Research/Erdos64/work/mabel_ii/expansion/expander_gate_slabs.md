# Short disjoint paths after a cut paid in disjoint long paths

1 January 2027 UTC. The result here has no dyadic assumption. Given a bound on **disjoint** long paths it gives a small explicit deletion after which all feasible constant-rank disjoint path demands are short. There are no prescribed pairings. A second feature is that the paths paying for a deletion are entirely absent from the retained graph, even if they touch the deleted set. This will allow the cut to be used under [successive comparison prunings](expander_promote.md).

## 1. The cut alternative

Let H be a graph of order at most u and \(L=\lceil\log_2(2u)\rceil\). Fix positive integers r and b. We allow an ordinary subgraph J of H under the following condition. There is a set Z of at most b **vertices of H** such that \(J-Z\) is a union of connected components of \(H-Z\), with every edge of those components present. This allows a bounded number of individual vertex or edge losses and the suppression of subgraphs attached at a bounded number of contacts.

In J prescribe two terminal sets and an integer \(1\le p\le b\), asking for p vertex-disjoint paths from the first set to the second. Ends count in disjointness and in path order. Common terminals allow one-site paths. Suppose a linkage exists but **every** such linkage uses more than
\[
                         C_b r L                                \tag{1}
\]
sites. There is a nonempty set D of sites of H, with \(1\le|D|\le C'_b P_r(H)\) where \(P_r(H)\) is the maximum number of disjoint paths of order at least r. Whatever one connected component K of \(H-D\) is retained, one can find at least \(|D|/C'_b\) such **disjoint** paths in \(H-V(K)\). This includes the case of keeping nothing. The proof uses constants independent of the number of possible choices of J or of the terminal lists.

## 2. The gates on three consecutive slabs

Use the ordinary undirected graph J, with one cost-one unit gate for every vertex, the accessible starts and ends joined to an external source and sink respectively. By [the marginal flow certificate](expander_short_fans.md#2-a-length-certificate), with p in place of three, for a minimum linkage of order M there are nonnegative integral durations \(1+y_v\), an integer h and potential values such that
\[
                        0<h\le M,\qquad ph-\sum_v y_v=M.
\]
Delays are zero off the chosen p paths. With entrance and finish times \(a_v,b_v=a_v+1+y_v\) given by shortest duration from the source, along each chosen path they tile \([0,h]\) by consecutive intervals. Indeed each path has duration at least h and their sum is \(M+\sum y_v=ph\), so all its prefixes are shortest. All vertices in a component not reachable from the source can be given arbitrary common entrance time above h. For each ordinary edge \(uv\) we have \(a_v\le b_u\), \(a_u\le b_v\). The external source and sink are not ordinary vertices.

Take \(m=8L+4\) consecutive time slabs \([s_i,t_i]\), with \(t_i=s_{i+1}\), so that each contains at least \(8p(r+1)\) finishes **on the p chosen paths** in its half-open interval \((s_i,t_i]\). Start at zero and use minimal final times. At most p such finishes occur at a single integer time. Thus this is possible given (1), for example at \(C_b=1000b\). In particular the duration \(d_i=t_i-s_i\ge8(r+1)\). On at least one chosen path there is a consecutive part with at least r vertices whose entire duration intervals lie in \([s_i,t_i]\). This follows by using a path with at least \(8(r+1)\) finishes in the slab, dropping its first such finish if necessary.

Use as a source set in J the sites with \(b_v\le s_i\), and as targets the sites with \(a_v\ge t_i\). Let \(c_i\) be the minimum vertex cut between them, allowing the deletion of ends. It equals the maximum number of vertex-disjoint paths. We record the following lower bound on disjoint long paths **lying wholly in the slab**, meaning all their vertices have
\[
                         s_i\le a_v<b_v\le t_i .
\]
Their number is at least
\[
                   \max(1,c_i-4p)\ \ge\ (c_i+1)/(4p+2).         \tag{2}
\]
The first witness above accounts for the one. For the remaining assertion, take \(c_i\) disjoint source-to-target paths. On each, trim to the open segment after its last source visit and before the next first target visit. These open vertices satisfy \(b_v>s_i,\ a_v<t_i\); their clipped time intervals cover the slab since adjacent time intervals touch or overlap. A direct jump from source to target is impossible. At most \(2p\) paths use a vertex straddling either boundary strictly, since a straddling integer interval has a positive delay and each chosen flow path has only one interval across that level. After discarding those paths the remaining open segments lie entirely in the slab. If such a segment has fewer than r vertices, at least \(d_i-r\ge d_i/2\) of its covered duration has to come from positive delays. All positive-delay gates within this slab have total delay at most \(p d_i\) by disjointness of the scheduled intervals on each chosen flow path. Thus at most another \(2p\) segments are short. This proves (2), without charging a separate path to every element of a wide disconnected layer.

## 3. The middle cut

Among indices \(2\le i\le m-1\) there is one with
\[
                    c_i+1\le2\min(c_{i-1}+1,c_{i+1}+1).
\]
Otherwise start at a middle index and repeatedly step to a neighbor with value less than half the present \(c_i+1\). The steps cannot turn back and cannot reach a boundary before L strict halvings, incompatible with \(1\le c_i+1\le u+1\).

Take a minimum separating set for this i and add Z to obtain D. Its order is at most \(c_i+b\), and \(c_i\ge1\) since the scheduled paths meet both ordinary terminal sets for an interior slab. Every retained connected component of \(H-D\) either misses J entirely or is contained in \(J-D\). It cannot meet both the sites with \(b_v\le s_i\) and the sites with \(a_v\ge t_i\). All witnesses of (2) for the earlier slab \(i-1\) consist of sites of the former type. All witnesses for the later slab \(i+1\) use the latter type. Thus an entire such family is outside the retained component, **including** any of its vertices in D. Its cardinality is at least \((c_i+1)/(8p+4)\). For example \(C'_b=20(b+1)^2\) suffices. No position of a flow path has been counted twice in this family.

## 4. A cleaned graph

In a connected working graph repeatedly apply §1 to any failing J and terminal sets and delete the returned D. Retain just a single connected induced subgraph of what remains, as in cumulative expansion pruning. For each such step the long paths paying for D are wholly absent thereafter. Hence the sum of the explicit deletion sizes is at most \(C'_b P_r(H)\) on the starting graph. The same assertion holds with arbitrary further vertex deletions interspersed, provided retained graphs are nested and connected. When the procedure stops, every admissible feasible demand at rank at most b has a realization of total order at most \(C_b r L\).

We may require in addition that no private link opening or hanging group at an anchor in the current two-round skeleton contain a simple path of order r. Whenever such a path is present delete the at most two attachment anchors. If the retained graph has more sites than this private region, the whole path is lost and pays the constant-size deletion. Any true simple transit through a surviving link now has length at most \(r+1\). A power arm using an open region and one last exterior label has length \(O(r)\). This requirement again costs only \(O_b(P_r(H))\) in total. No induced path assumption is used in the packing count.
