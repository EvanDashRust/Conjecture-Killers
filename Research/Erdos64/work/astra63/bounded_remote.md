# An arbitrary bounded price at the other incidence

We remove the restriction to powers of two in [the remote-edge test](remote_unit.md) in the three-socket setting. This is relevant to rigid access paths with branching somewhere other than the two tips. A uniform price p need not be coprime to the spacing of the tips. Multiple-of-three subdivisions really can forbid dyadics, so a conclusion about the short paths alone would fail. The extra resource used here is the large passage associated with each source.

Use all the hypotheses of [physical intervals, three sockets](physical_intervals.md#three-sockets) on the packing and long arms. At dyadic scale D write \(L=\log_2(2D)\). Each short connection goes from b within \(L^K\) of its long source a on the same packing path to w on the packing, through a private path of **any** price at most a fixed P. It meets A only at the tips. The tips form a matching. The short paths are disjoint off A from all long supports. The following relaxation is allowed: a short path may meet **its own** long support off A. Assume that w misses both the original source bin U and long target bin V. Then for every fixed positive integer J the number of records is
\[
                             <m/L^J
\]
eventually. As in [the distance version](remote_unit.md#extra-distance-flexibility) one can use instead distance at least \(D/L^j\) from both a and the long target for any fixed j. This is a written result under the cited inputs and the growing-order one-defect test. All simple cycle prices in the final steps are physical.

## Red intervals and blue bins

Suppose otherwise. Thin to a fixed price p. Use the [partner proof](physical_intervals.md#bringing-the-circumference-down-to-the-arm-scale), costing \(o(m/L^J)\), to get ordinary gaps smaller than \(D/L^c\) for every fixed c, including the first price. At each long arm fix **\(2p\) consecutive prices**, available by [the fixed-run theorem](consecutive.md). Use the [65-position convention](off_packing_fold.md#an-unlocated-run-with-a-variable-connector) with these runs instead of four. It works unchanged for any grid step dividing \(2p\), since the run fills all gaps up to \(2p\).

Use the coloring, partitions and notation of [remote edges](remote_unit.md), with
\[
           r=20(J+K+20),\qquad M=100(4r+J+20),\qquad
           R=\lceil L^r\rceil,\qquad t=\lfloor D/L^M\rfloor.
\]
Thus the original source bin is red, long target bin white, short destination bin blue. Subdivide original bins into t-site intervals then into tiny bins of at most R sites, short last parts allowed at each level. Discard records where a,b are in different tiny bins. This costs \(O(mL^K/R)=o(m/L^J)\). The surviving number is \(\gtrsim m/L^J\).

**Heavy pairs.** A red t-interval and a blue tiny bin receiving at least five of these short paths from it are heavy. If they account for \(\gtrsim m/L^J\) records, use the heavy case of [two-edge paths](off_packing_fold.md#distant-rigid-two-edge-paths). Here each triple gives the three alternative savings
\[
                x_j-x_i-2p-|y_j-y_i|,\qquad i<j,
\]
with monotone y's. The signed combination is \(2p\), so the savings gcd divides this fixed integer. The cost cap per detour is now \(R+2p\), with no other change in the bounds. Keep \(\lfloor D/(R L^{J+4})\rfloor\) triples in the intervening t-intervals as there. Group for a common gcd and apply the same packet bounds. The grid has width \(D/L^{O(1)}\) or larger and misses the straight cost s by at most \(o(s)\) in distance to its hull. The 65-position rule applies. In case a short path can meet its own arm, none used here belongs to either end record, since the two end t-intervals are discarded. Thus we get the same contradiction.

## Sparse pairs and the test for a dense subgraph

Otherwise take \(\gtrsim m/L^J\) records with at most four short paths per red t-interval and blue tiny bin. Make a simple bipartite graph Z on the tiny bins, keeping one per pair and losing a factor of at most four. Each blue vertex has at most four neighbors in any one red t-interval. For each nonisolated red bin set aside one incident edge as its **designated record**, deleting that edge from Z. This loses only \(O(m/R)\) edges. Its long arm starts in the red bin, so can be attached later. The special long supports miss all remaining short paths off A, even under the allowed relaxation. The red source bins are distinct for designated records.

Write \(k=\lfloor\sqrt R\rfloor\). While a nonempty remaining graph has at least \(2k\) times its order in edges, choose a least-order induced subgraph F on \(n\ge\lfloor k/2\rfloor\) vertices such that
\[
     e(F)\ge k(2(n-\tau)-n/\log_2(2n)),\qquad
                          \tau=\lfloor k/10\rfloor .            \tag{1}
\]
The full remaining graph qualifies. As in [unit bin cores](unit_bin_core.md#choosing-f), the minimum size allowed fails by simplicity, \(\delta(F)>k\) by deletion, F is at least \(\tau\)-connected, and its vertex expansion is \(\gtrsim1/\log^2(2n)\). Indeed for smaller side size x and boundary size \(y\le x/2\) the same two-set calculation gives
\[
                       2k(y-\tau)> c k x/\log^2(2n).
\]
The size checks use minimum degree and \(n>k\).

### Moderate order F

If \(n<D^{3000}\), remove all red bins of one chosen red bin X's t-interval, including X. Every survivor loses at most four neighbors. Even after an additional \(k/30\) arbitrary deletions the remainder is connected of diameter \(O(L^3)\). For detail, take any nonempty S of order x at most half the remainder with surviving boundary size \(y\le x/2\). Use F on S together with its boundary and the additional deleted set, and F off S. The first has order greater than \(k-4\) by minimum degree. If the first has order n, then \(x+y+k/30\ge n\), impossible for \(x\le n/2,\ n>k\). The second has order at least \(n/2\). At most \(4x\) edges from S were missed. Hence
\[
        2k(y+k/30-\tau)+4x> c k x/\log^2(2n).
\]
Since \(k\gg L^2\), this gives vertex expansion \(\gtrsim L^{-2}\), including the easy case \(y>x/2\), as claimed.

Use X and its two incident edges to distinct surviving blue bins A,B from [the four-route construction](remote_unit.md#at-most-four-entries-per-pair), taking edges of F before the red deletion. Find the interior edge uv, flanks and eight distinct free ends as there in the remainder. Connect the four required pairs **greedily** after forbidding \(A,B,u,v\), all other ends and earlier paths. Each connection has length \(O(L^3)\), so the total forbidden order fits \(k/30\). No prescribed-linkage theorem is needed in this version. Lift with the short paths at cost p, and the actual tiny-bin turns. The last two route prices sum to the first two plus \(2p\). Thus the savings menu on X, including the straight segment, has gcd dividing \(2p\). The entire support uses \(O(L^3)\) tiny bins including X, with all alternatives of cost \(O(RL^3)\), and no other bin in X's t-interval or any white bin. Record X and its designated record. Delete just the bins of this support from the available graph Z, costing \(O(RL^3)\) edges, and continue. No logical edge of a discarded support is needed for any later construction.

### Very large F

Suppose \(n\ge D^{3000}\). We will account for the cost of deleting **all** its bins. Put \(R_*=\max(D,\lceil\log_2(2n)\rceil)\), so \(n\ge R_*^{2000}\) for large D. These parameters are much larger than the tiny bin bound R. Run the [protected-bin construction](unit_bin_core.md#reserves-in-a-putative-large-f) with \(R_*\) as its budget parameter and actual link costs p. The logical degree is at most \(R\le R_*\), F has connectivity greater than three and expansion \(\gtrsim R_*^{-2}\). Lifting a step costs \(O(R_*)\) physically. For the exceptional sites and tails use the [subdivision checks](off_packing_fold.md#distant-rigid-two-edge-paths) for price two. For fixed p the same bounds hold since the interior of a single disabled link costs at most \(p-1\) sites and one deleted interior site disables only its own logical edge. Protect all incident bins when shortening a residual path, and in a rank test delete only one end per spoiled link, respecting the tail containing that link when applicable.

In particular we may prepare \(R_*^{100}\) private systems. Each physical theta has a branch of cost p, so nine systems with the same price-difference array give a group of gain **\(2p\)**. As before, at least \(R_*^{40}\) systems have the same array. These systems use \(O(R_*^{115})\) nonreserve bins altogether. Delete all of them and all reserves and prune once more. In the resulting E there are at most \(O(R_*^{321})\) bins of F that are missing or unprotected.

**Two protected red bins cannot have the same designated white bin V.** Suppose they do. Join their designated a sites using both long arms and the actual V turn. The price can take \(2p\) consecutive values by fixing one arm and varying the other. The maximum is \(O(D)\). All these routes are disjoint from the physical expansion of F except at those two a sites. In particular the short edge of each designated record is absent. Use two disjoint stems from those sites to fresh reserves. To check rank choose two disjoint tails from fresh reserves to different protected bins outside the two sources. After any one deletion at least one source bin and one tail to a protected bin are intact, so they are joined. The residual shortcut gives cost \(O(R_*^{15})\) well within the earlier bound. Work on E with the two tails for this test, adding the designated long routes only after the stem choice.

Set \(M_*=R_*^{20}\). Build a single chain of \(100M_*\) ordinary groups using different reserves, and the special route with its stems. Use the minimum special choice. Join successive pieces as in [the unit-edge assembly](unit_bin_core.md#from-unit-length-to-a-dyadic), spending \(O(M_* R_*^{15})\) edges so far. Start and finish at separate fresh reserves, leaving closure for the last step. Choose a power \(P_*\in[2M_*^3,4M_*^3]\). More explicitly, from the open end of the chain grow through fresh padding reserves until reaching cost \(P_*-30M_*\), then connect back to its starting reserve and join at both ends by the corresponding tree turns. This adds \(O(R_*^4)=o(M_*)\) per step, at least one edge for each new connection. The terminal reserve at the start need be visited only on departure and final re-entry, with one tree turn. The budget checks are identical, including forbidding all previously allocated nonreserve bins. White V and the designated arms off the bins are outside that routing graph. The resulting simple cycle has deficit in \([28M_*,30M_*]\) for large D. Use the special run to reduce the deficit by its residue modulo \(2p\). Pay the remaining nonnegative multiple by the groups. This contradiction proves the assertion. In particular no assumption that a multiple of \(2p\) itself is dyadic has been made.

Delete F and continue. Keep its protected red bins with their long arms for the following count. There are at least \(kn/(4R)\) such bins in F, by the edge lower bound, the degree cap and the negligible number unprotected. The deleted edge bill in Z is at most Rn. No system or reserve must be kept in the physical graph for the counting argument that follows.

## Paying for all very large deletions at once

Let N' denote the total number of tiny bins in the deleted very large F's. On a spanning tree of each F take disjoint connected clusters of order between \(R^5\) and \(1+R^6\), with one leftover of order less than \(R^5\). For example repeatedly take the deepest rooted subtree of order at least \(R^5\), using the degree bound. Count the leftover as a cluster too if needed. There are \(O(N'/R^5)\) clusters. Retain a tree of actual bin paths and short connections in each, giving internal connector prices \(O(R^7)=o(D)\).

Make a bipartite graph with parts the clusters and the original white bins. For every protected red bin in one of these clusters take the edge of its designated long arm to the containing white bin. It is a **simple** graph by the assertion in the preceding section, since each cluster lies in a single F. It has \(\gtrsim kN'/R\) edges. In every simple logical cycle choose the connector in each visited cluster tree and the turn on each visited white bin. There is only one turn per node. The long arms are independent, miss every other support and connector except for their assigned ends, and have minima \(o(D)\) and maxima in \([D,2D)\). A white turn costs at most \(D/128\). By [the three-socket amplification](physical_intervals.md#three-sockets), such a cycle must have \(O(L)\) edges, or there is a physical dyadic. Thus
\[
                  kN'/R\lesssim L(N'/R^5+m/D).
\]
Absorb the first term and multiply by R to obtain a total deleted-edge bill \(O(m L R^2/(kD))=o(m/L^J)\). When using the distance version, the count of white bins is \(O(mL^j/D)\), changing this by a harmless \(L^j\) factor. The count does not require a cluster to be short in the original order on A.

## Closing with the moderate systems

The graph left at termination has \(O(km/R)=o(m/L^J)\) edges. Hence the moderate steps give \(\gtrsim m/(R L^{J+3})\) records on pairwise disjoint supports of tiny bins. Group by the designated source t-interval, white target bin and floor E as in [the choice of positions](off_packing_fold.md#an-unlocated-run-with-a-variable-connector). The number of groups is \(O(mL^2/t)\), so some group has size \(\gtrsim t/(R L^{J+5})\). Take two ends by the 65-position convention. Thus the span s is at least a constant times the same lower bound. The intervening representative bins lie entirely between them since the bins are disjoint and the sources lie in their own bins.

Use \(\lfloor t/(R L^{J+7})\rfloor\) intervening menus at a common gcd dividing \(2p\), possible since p is fixed. Each route costs \(O(R L^3)\), the aggregate price on the red interval stays at most \(t+o(t)\), and the choices are independent because every extra bin is outside this red interval and off the white turn. For the translated, normalized menus, [uneven sums](uneven_sumsets.md) lose \(O_p(R^2 L^6)\) at each end in actual units, since total width divided by excess cardinality is at most maximum width. The entire savings hull includes zero. This gives a connector grid with width at least \(D/L^c\) for some fixed c, and hull within \(o(s)\) of the straight price s. The [unlocated run rule](off_packing_fold.md#an-unlocated-run-with-a-variable-connector) gives the exact dyadic. This finishes the proof.

For the distance version, do the first partner argument at the original bins, then subdivide those bins to length \(\lfloor D/(256 L^j)\rfloor\) before coloring. Use \(J+\lceil2j\rceil+6\) for J in the parameter choices and lower bounds after the initial assumed violation. This absorbs the extra \(O(L^{2j})\) in the ordered pairs. It also absorbs the extra factor in the number of white bins. The resulting bounds remain uniform at every fixed j.

This conclusion still needs a fixed bound P, the matching and support conditions and the indicated long arms. See [local tests](check_bounded_returns.py) and [receipt](check_bounded_returns.txt). No new Lean verification of the graph argument is claimed.
