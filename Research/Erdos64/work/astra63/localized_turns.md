# Prescribing local turns in the two power alphabets

Use the [path series theorem](path_series.md). All graphs below are finite and simple. Here is a way to remove entire classes of possible turns in a cubic graph while forcing the exact turn at a specified site. The claims are parities of **simple path** partitions. A cancellation of nonsimple trails after fixing a turn locally would need separate proof and is unnecessary here.

## Two simultaneous prescriptions

Let G be cubic and dyadic-cycle-free. Use normal partitions of its whole edge set with one path endpoint at every site.

* **Power lengths.** For any edge e there is an odd number of partitions into paths of lengths \(1,2,4,8,\ldots\) having e **itself as a singleton path**. Thus no other odd lengths are needed, and the two incident turns at the ends of e can be prescribed by specifying e.
* **One above a power.** Use path lengths \(1,2,3,5,9,17,\ldots\), with no even lengths except two. For any specified two-edge path \(a,v,b\), an odd number of partitions have this entire path as a member. More strongly, an odd number have that path **and** the remaining edge at v as a singleton. Thus any prescribed cubic vertex can be kept entirely off every long path, with an arbitrary selection of the paired edges there.

In particular take **any edge e and any forbidden length \(l\ge3\)**. There exists a normal partition containing e as a singleton and omitting that length everywhere. For odd l take the first prescription. For even l apply the second prescription at either end of e, choosing e as the singleton. The two prescriptions use different alphabets. The second prescribes every transition at **one** specified star.

For the first choose \(f=T=z+z^2+z^4+\cdots\). Its cycle selector is T and its root path selector is \(h=1+T/z\), the positive lengths one below powers. Deleting e exposes two degree-two roots. Every such root path of length at least three closes a dyadic with e, and length one would duplicate e. Thus the normal count on \(G-e\), with roots internally used, is one. Adding e as its own path is a bijection to the desired partitions.

For the second choose
\[
           f=z(1+T)=T(1+T^2),\qquad
           h=1+z^{-1}+1/f=z^2+z^6+z^{14}+\cdots .
\]
The cycles are still selected by T because \(f/T\) is an even series. Delete the two edges av,vb. The remaining vertex v is a leaf, so any path between the roots a,b avoids v. A root path of length two below a power closes through v. Thus the remaining count is again one. If the singleton is also prescribed, delete all three edges at v. Then the three roots are its neighbors, no pair permits a selected root path and v is isolated. The same calculation gives the stronger assertion, with the two prescribed paths accounting for each of the four affected endpoints exactly once. In fact in this last test the remaining count without any avoidance hypothesis equals the original dyadic packing parity. A packing through v uses exactly one of the three turns there, giving one root path in the remaining graph, and any other cycles stay disjoint from that path.

These local tests work more generally in an all-odd graph at a cubic star, since its center becomes a leaf or isolate. In the subcubic graph with an actual bivalent q, the second alphabet prescribes the two-edge path through q as a whole member by deleting that path first. The two remaining roots are the original neighbors of q. No member with an endpoint at q itself is asserted.

### The star can have more than three edges

In a dyadic-free graph in which every vertex other than v has odd degree, the second alphabet realizes **any** grouping of the incidences at v into pairs, leaving one specified singleton if and only if v has odd degree. Use each pair as a two-edge path through v. After deleting all these edges only the former neighbors of v can be nonisolated even sites. The two-below-a-power return test is unavailable between any pair of them by actual closure through v. Thus the completion parity is one. All neighbors have lost just one incident edge, and the added paths consume exactly one end there. The chosen two-edge paths may share v internally, as permitted in arbitrary degree. At an all-odd graph the first alphabet likewise prescribes any single edge as a singleton path.

### If the sole even site is an actual defect

In the cubic-except-q case take a cubic v neither equal nor adjacent to q. For every grouping of its star into a two-edge path and one singleton, the completion parity in the second alphabet equals
\[
           1+\#\{\text{simple }q,v\text{ paths of lengths }2^j-1\}
                                  \pmod2 .
\]
Indeed the only extra possible root after deleting the star is q itself. Any nonempty contributing root path must join q to one of the neighbors of v, since two such neighbors cannot be paired. Appending the last edge to v gives exactly the displayed test. Thus a site missed by [terminal coverage](terminal_coverage.md) admits every grouping with odd completion count. The converse would require a count rather than mere reachability.

### A restriction on any proposed mandatory length

For every fixed \(l\ge3\) one of the two prescriptions excludes that length globally, since the two lists intersect only at 1,2. For several proposed lengths at once, the exact test for eliminating them **by the series alone** is linear. Write \(f=T\sum_{i\ge0}x_i z^{2i}\) with \(x_0=1\). Each forbidden odd \(2j+1\) requires \(x_j=0\); each forbidden even \(2j\) requires
\[
                    \sum_{2^a\le j} x_{j-2^a}=0 .
\]
Any consistent finite list admits a binary solution by elimination. A dyadic-free cubic graph then has an odd number of partitions omitting the entire list, by the series identity. The common initial obstruction is \(f_3+f_4=1\); no such series can eliminate both lengths simultaneously.

For an individual prescribed path of length l one might try to force the root selector to test precisely its complementary prices \([l+d\text{ a power}]\) at all positive d. Among the invariant series this works only at \(l=1,2\). Indeed put \(K=1/\sum_i x_i z^{2i}\), an even series with constant one. The root selector is \(1+z^{-1}+(1+T)K/z\). Its positive even part is \(K-1\), and its odd part is \(((1+T^2)K+1)/z\). For odd l the even part must vanish, forcing the first selector; for even l the odd part must vanish, forcing the second. Distinct shifts differ already on sufficiently large powers. This is a limitation of the universal complementary-price prescription, not of graph-specific tests.

## Longer prescribed paths

For an arbitrary specified simple path P with positive length l and ends x,y in G, let \(n_d\) be the parity of the x,y paths of length d in \(G-E(P)\). They avoid the internal vertices of P, which are now leaves. The normal count of completions of P, weighting every **other** path by f from the invariant class, is
\[
                          1+\sum_{d\ge1} n_d h_d .                 \tag{1}
\]
Indeed the other paths constitute a normal partition on the remaining graph, with exactly x,y as degree-two sites. Conversely those conditions give a normal partition on restoring P, regardless of l. If P must also have its own f weight, multiply (1) by \(f_l\).

In particular **every path saturated at one end** has odd completion count in the second alphabet, with P's own length unrestricted. Here saturation means that all neighbors of the end are already on P. The only possible remaining x,y path is a direct edge, of weight zero under the second root selector. This includes every longest path. If the ends are also nonadjacent both alphabets work. No length restriction on the exceptional P is inferred from maximality.

There is a graph-specific obstruction to odd completion over *every* series. Put \(K=\sum_{j\ge0}k_j z^{2j}\), \(k_0=1\). The positive even coefficients of h are \(h_{2j}=k_j\), and the odd ones are
\[
               h_{2j-1}=k_j+\sum_{2^a\le j}k_{j-2^a}\quad(j\ge1).
\]
Thus (1) vanishes identically if and only if both
\[
      \sum_{a\ge0} n_{2^{a+1}-1}=1,\qquad
      n_{2j}+n_{2j-1}+\sum_{a\ge0} n_{2(j+2^a)-1}=0\quad(j\ge1). \tag{2}
\]
The sums are finite by graph order. The variables \(k_j\) are free, since each even unit series has an inverse. Outside (2) one can choose a binary series giving odd completion with P excepted. The **weighted** response including \(f_l\) is also a nonzero polynomial in the series coefficients outside (2), as each individual \(f_l\) is nonzero formally. Two conditions which are separately achievable at binary evaluations need not be achievable at the same binary evaluation.

## A simultaneous obstruction at every longer prescribed length

There are sharp controls to the attempt to continue the first two prescriptions indefinitely by choosing different even series. For **every** integer \(l\ge3\) there is a finite simple dyadic-free graph of degrees one and three with a prescribed simple l-edge path whose completion parity in (1) is zero for every invariant series. Even its designation as an exceptional path with no weight of its own does not give oddness. Leaves can be made arbitrarily remote from the prescribed path. This is not a cubic counterexample.

Use a two-terminal triangle as \(W_1\) with terminal price set \(L_1=\{1,2\}\). Recursively for \(p=2,4\) put a simple p-edge path between two new terminals in parallel with a copy of \(W_{p/2}\) having two external leads of length \(p/2\) each to these new terminals. This gives
\[
                  L_2=\{2,3,4\},\qquad L_4=\{4,6,7,8\}.
\]
Cycles internal to these pieces are not dyadic. At each recursive step the new cycles have lengths \(2p+L_{p/2}\), strictly between \(2p\) and \(4p\). Each piece has bivalent terminals, with degrees two or three internally.

Add the prescribed l-edge path P, private off the two terminals. Use the following choice of p.

* If \(l+1\) and \(l+2\) are both nondyadic, use \(p=1\).
* For \(l=D-1\), D dyadic, use \(p=2\). The new lengths are from \(D+1\) through \(D+3\), below \(2D\).
* For \(l=D-2\), D dyadic and \(l\ge3\), use \(p=4\). Now \(D\ge8\), and the new lengths are between \(D+2\) and \(D+6\).

Attach one pendant edge at every bivalent remaining in this union, or attach a full binary tree of arbitrary depth by one edge at each. These trees do not change the simple circuits or the paths between the original terminals. All nonisolates now have odd degree. After removing the edges of P there are exactly two roots, its endpoints. The formerly internal sites of P have now become leaves. The other leaves and branches do not join the two roots. Thus formula (1) applies directly by [the path series theorem](path_series.md). For each of the three displayed sets \(L_p\), (2) holds. Explicitly the odd part of the array of \(n_d\)'s has just \(n_{2p-1}=1\), while the even entries equal one precisely at \(2p\) and at \(2p-2^{a+1}>0\). Consequently
\[
                            \sum_{d\in L_p} h_d=1
\]
for every choice of the even unit series. No comparison at a larger scale or with only one preselected J is being used. The obstruction is to the universal **odd-count** step. An even count alone need not exclude the existence of a compatible partition.

## Per-incidence parity

For a more local calculation use \(c_j(e)\) for the parity of the simple j-cycles through an oriented edge \(e=vu\), ignoring orientation on the cycle. Fix a length l. The weighted count in which v is the endpoint of a path of length l starting on e is
\[
        f_l\left([l=1]+c_l(e)+\sum_{d\ge1}h_d c_{l+d}(e)\right).
                                                                    \tag{3}
\]
To see this, sum (1) over all such initial paths P. At \(l>1\) the number of simple l-edge paths starting on e has parity \(c_l(e)\). Extend every such prefix of length \(l-1\) in either of the two nonbacktracking ways. The extensions revisiting a site other than v pair by reversing the newly closed cycle, leaving the starting edge intact. The extensions returning to v give just the l-cycles through e, one per cycle. Each pair of P and a return from (1) gives one simple cycle through e, and conversely fixing its initial l edges gives exactly one pair for the given length, proving (3).

The same formula holds at the opposite end of e. Summing at a site over the three choices of e therefore leaves simply \([l=1]\), since each cycle through v uses two incidences. Summing (3) instead over l for one fixed e gives
\[
                        1+\sum_j f_{j+1}c_j(e),                   \tag{4}
\]
because \(f(1+h)=1+f/z\). For the second alphabet (4) equals one at **every** incidence by dyadic avoidance. For the power alphabet the prescribed singleton already gives parity one, but non-singleton uses of the incidence can change the full answer in (4).

These are exact local and global restrictions at the finite minimum. Oddness is an existence guarantee for the indicated unweighted choices, and does not resolve the simultaneous alignment of several distant prescriptions. The [two-singleton control](singleton_pair.md) concerns a different choice of lengths and explains one such distinction.

Run `python -B check_localized_turns.py` for the [finite tests](check_localized_turns.py) and [receipt](check_localized_turns.txt).
