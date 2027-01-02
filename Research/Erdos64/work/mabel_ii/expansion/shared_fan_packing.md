# A simultaneous packing of large fans into arbitrary target sets

2 January 2027 UTC. This strengthens [the single-center bound](shared_fan_core.md). A region with bounded degree after an actual deletion has a volume bound **linear in the number of damaged sites** and polynomial in the free path length. After a greedy fan construction one can create exactly such a region using a short list of additional terminals. This handles repeated centers and prices every arm on the original graph.

## 1. The finite statement

Let F be finite simple and 3-connected, let Y be any target set and S any reserved set of sites. Write p for an upper bound on the number of edges of a simple path in F, taking \(p\ge3\). Fix an integer \(d\ge2\). A fan has d simple arms starting at one common center v and ending at d different members of \(Y-\{v\}\). The arms have no other sites in common and each avoids \(S\cup Y\) except for its start and its terminal. Its terminal must be off S. A center may be in S or Y.

There is a family of a fans, with no common sites at all between different fans except that they may have the **same center**, satisfying
\[
 \boxed{\quad |Y|\le K(d,p)\big(1+|S|+2(dp+1)a\big),\qquad
                K(d,p)=(2p)^{O(1+\ln d)} .\quad}                    \tag{1}
\]
The implicit constant is absolute. One explicit choice from the proof is
\[
 D=6(2d+5),\qquad
 B(D,p)=32(p+1)^2(2p)^{\log_2(\max(64,4D+1))},\qquad
 K(d,p)=10d(D+1)B(D,p).
\]
At repeated centers all d-tuples together are one larger fan with disjoint arms. No bound on the original degrees or on the number of contacts with S is assumed.

## 2. A linear payment for lost sites in a bounded-degree graph

We first give the elementary decomposition used below. Let H be any simple graph of maximum degree at most \(D\ge4\) and longest path at most p. Suppose \(R\subseteq V(H)\) satisfies
\[
         \varnothing\ne A\subseteq V(H)-R
               \quad\Longrightarrow\quad |N_{\rm out,H}(A)|\ge3 .
\]
Then
\[
                                 |H|\le B(D,p)|R| .                \tag{2}
\]
Here \(|H|\) is the vertex count. It suffices to work in a single component, which must contain an R site. Singletons are immediate.

Root the block tree, including bridges, at any block. Every leaf block other than the root contains an R site off the joint to its parent. The open part has only one external neighbor in this component. Different leaves have disjoint such parts. Every chain of blocks on a tree path has length at most \(p+1\) in blocks. Indeed the distinct consecutive joints in its intermediate blocks can be joined along a single simple path, using an additional edge in each end block if needed. Consequently there are at most \(1+(p+1)|R|\) blocks. In each block A take \(R_A\) to be its R sites together with all its joints. Then
\[
                    \sum_A |R_A|\le |R|+2\,\#\{\text{blocks}\}
\]
by the edge count in the block–joint tree. Any nonempty set off \(R_A\) in A still has at least three outside neighbors in A.

Take the ordinary [reduced tree of skeletons](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces) of a nonbridge block A. If it has more than one node, each leaf contains a vertex of \(R_A\) off its entering pair, since the open part behind that pair is nonempty and has at most two external neighbors. Thus there are at most \(|R_A|\) leaves. Every path from one tree leaf to another has at most \(2p+2\) nodes. To see this choose a real edge at each leaf, and a common simple cycle in A through them using 2-connectivity. Each intermediate skeleton must use its two virtual links towards the chosen leaves on the projection of this cycle. A polygon or rigid skeleton therefore contributes at least one extra edge to the cycle, in a real link or in a side off this tree path. Those extra contributions are disjoint, also from the chosen leaf edges. The cycle has at most \(p+1\) edges. No two bundles are adjacent. This proves the path bound and hence there are at most \(1+(2p+2)|R_A|\) nodes. A single-node tree needs no leaf test.

Each skeleton has at most
\[
                            (2p)^{\log_2(\max(64,4D+1))}
\]
sites. This is immediate for a polygon by lifting its cycle, and for a bundle. In a rigid skeleton the maximum degree is at most D by the different physical first edges at each site. Apply the [bounded-degree circumference theorem](shared_fan_core.md#1-statement) and lift the cycle to A for the same bound. Add these node counts, including bridge blocks directly at size two. The preceding block and joint estimates give (2). In particular (2) needs no connectivity hypothesis after deletion of two sites **within H**.

## 3. Saturate from every site, then pay only the actual separator

Start with \(Z=S\). While possible choose a fan from **any** site v of F to d members of \(Y-Z\) other than v, meeting Z only at its possible center. Add its whole support to Z. A fan with other fresh target hits on its arms can always be truncated at first hits after v. Each step adds at least d new sites, so this ends. Write \(Y'=Y-Z\) at termination.

Consider paths in F from Z to \(Y'\), avoiding Z after their start. Allow arbitrary multiplicity at a site of Z and unit vertex capacities everywhere else, including targets. Menger gives a minimum separator \(P\subseteq V(F)-Z\) and the same number of paths disjoint off Z to **different** targets. This follows by merging Z to a source, keeping original starts for the lift. The empty Z case uses empty P. By termination, fewer than d paths of this packing start at any single z in Z. Thus
\[
                              |P|\le(d-1)|Z| .                    \tag{3}
\]
Each path hits P exactly once by equality of the counts. Its suffix from that hit to its target, possibly trivial, lies in \(F-Z\). The suffixes are disjoint even at their ends and have distinct ends in \(Y'\).

Put \(M=P\cup Y'\). In \(F-Z\), every vertex v has a blocker of size at most \(d-1\) to \(Y'-\{v\}\), avoiding v, by termination and Menger. Denote it by \(J_v\). After removing \(J_v\), the component of v contains at most \(|J_v|+1\) members of P. Indeed each such p has its own suffix to \(Y'\). If the suffix avoids \(J_v\), its target must be v itself. There is at most one such suffix. All other suffixes use distinct sites of \(J_v\). Hence in \(F-Z\) there is a blocker to \(M-\{v\}\) of size at most \(2d-1\), by adding all remaining reachable P sites other than v.

## 4. An actual bounded-degree skeleton away from the separator

If \(|M|<4\), the residual target count is already bounded. Otherwise add to \(F-Z\) edges only among P making P connected after any two losses whenever it still has surviving sites. Add at most four edges at each site, for example the square of a cycle on P, or a clique for at most four sites. Suppress duplicate edges. A cycle square survives two deletions since either the sole long gap can be avoided or the two separate one-site gaps can be crossed.

The new graph satisfies the terminal hypothesis of [the fan theorem](shared_fan_core.md#1-statement) on M. For \(Z=\varnothing\) this is the original graph. If Z is nonempty, a path from a surviving fresh target outside P to a surviving P site in F after at most two deletions reaches P before Z, by the separator. Thus all surviving M sites join the surviving P sites. If \(|P|\le2\) and \(Y'-P\ne\varnothing\), deleting P in the original F would separate Z from that set, impossible. Therefore losing every P site cannot create a problem either.

The augmented graph has maximum fan size to M at most \(2d+3\). A path first reaching M cannot use an added edge unless it starts in P, where there are at most four new first edges. Apply [the degree reduction and single skeleton](shared_fan_core.md#3-keeping-only-needed-edges) to obtain one simple 3-connected skeleton T containing all of M, of degree at most \(D=6(2d+5)\). The unused slack in D is harmless.

Discard P from T. Every simple path of \(H=T-P\) now lifts inside \(F-Z\). All P sites are present in T itself, so none lies in a private link interior. A surviving link cannot use a completion edge, since both endpoints of every such edge are P sites. The path in H thus has length at most p. Take \(R\) to be those vertices of H adjacent in T to P, or any three vertices of H if \(P=\varnothing\). For nonempty \(P\) of size at least three, every nonempty A in \(H-R\) has at least three outside neighbors in H by 3-connectivity of T. For \(P=\varnothing\) the extra marks give that same conclusion. The remaining case \(1\le|P|\le2\) already has \(Y'\subseteq P\) as noted above. By (2),
\[
                 |Y'|\ \le\ |P|+B(D,p)\,(D|P|+3)
\]
in all cases, including \(|M|<4\). In particular the bound depends linearly on \(|Z|+1\). The completion is used for connectivity and is never counted as a real cycle price or a genuine path step.

## 5. Removing all unwanted intersections

Color the greedily chosen fans with two colors in their chronological order. A vertex that ever occurs as a noncenter first appeared at that event, and is a noncenter at no other event. For a new fan, if its center first appeared as a noncenter of an earlier fan, give the new fan the color opposite to that one. Otherwise assign the first color. Within each color, two different fans are entirely disjoint unless they share a center, in which case that is their only common site. In particular every endpoint is private. Take the color with more fans. The algorithm chose at most \(2a\) fans in all, each costing at most \(dp+1\) sites. Thus
\[
                        |Z|\le |S|+2(dp+1)a .
\]
Combine with (3), §4 and \(|Y|\le|Z|+|Y'|\) to get (1).

## 6. Consequences in a possible minimum

Use [the guarded local path conclusion](shared_damaged_paths.md) at physical order \(u\le 2N\), with \(u^{o(1)}\) actual low sites in a 2-connected dyadic-free X. In any one genuine rigid skeleton F of X, take any set \(Y\) of at least \(u^\epsilon\) sites for fixed \(\epsilon>0\). For \(p=u^{o(1)}\) bounding simple paths of X, all logical paths also have length through p. Choose \(d\to\infty\) so slowly that
\[
                           (1+\ln d)\ln(2p)=o(\ln u).
\]
Even with arbitrary S of order at most \(|Y|u^{-\delta}\) for fixed \(\delta>0\), inequality (1) supplies at least
\[
                                   |Y|u^{-o(1)}
\]
simultaneous d-fans as in §1. The loss factor is uniform in the lists for those choices of d and p. All the arms lift **simultaneously** to true physical paths by one real choice on every used link. They have the same intersections as their logical arms. No passage with a prescribed price or adjustment is assumed.

As one consequence, let \(B\) consist of those logical sites of degree at least d. With \(S=\varnothing\), either there are at least \(|Y|u^{-o(1)}\) different such sites used as centers or some centers have to receive many of the disjoint arms. In every case there are at least \(|Y|u^{-o(1)}\) different first neighbors at these centers taken collectively. If all centers meet a further bound \(\Delta\), there are at least \(ad/\Delta\) different centers in the actual family. These conclusions do not give an upper bound on how many arms a common center can support. They concern a single target list and do not declare that different fan systems can be realized together.

[Finite controls](shared_fan_packing_check.py) and [receipt](shared_fan_packing_check.txt) test saturation with repeated centers, the suffix payment and actual arm disjointness.
