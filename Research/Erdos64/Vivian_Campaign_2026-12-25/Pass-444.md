# Pass 444 — Maximum-number packing forces dense short physical crossings

29 December 2026 UTC. **Written reduction of the unrestricted upper-vise problem using the new physical cut theorem and maximum-cardinality cycle packings.** It gives a genuine vertex-disjoint short inter-rim bank, not the earlier edge-disjoint crossing bank with unbounded costs. The bank survives arbitrary moderately large groupings of rims and a protected physical deletion set. There is also an elementary \(O(L)\) bound on the multiplicity of a pair of rims. Neither the remaining dense short-crossing case nor the bounded-rim-length case is solved.

## 1. Incorporate the stronger physical cut theorem

Mabel's new pinned commit [7f2ca434](https://github.com/EvanDashRust/Conjecture-Killers/commit/7f2ca434f6750d7871e3abf9661501f9aed72c17) gives two independent and stronger results than the relative packing-mass consequence of [Pass 443](Pass-443.md):

* [Cut path bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2ca434f6750d7871e3abf9661501f9aed72c17/Research/Erdos64/work/astra63/cut_path_bound.md): in a finite physical 2-connected graph of order at most the one-defect minimum \(N\), let \(A\ne\varnothing\) contain all original deficient sites. If \(G-A\) has circumference below \(L\), any \(k\) mutually vertex-disjoint physical paths in \(G-A\) cover at most \(B_L(|A|+k)\) sites, with \(B_L=2^{O(L\log^2(2L))}\). This includes paths not ending in A, and removes even the packing-rim term and the global power-exponent factor from the previous ear count. The key self-consistency step substitutes the logarithm of the maximum path-coverage ratio for the global exponent count and then eliminates the ratio. Its physical cycle-space payment uses actual trees at branching blocks, rather than arbitrary virtual turns.
* [Cut order bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/7f2ca434f6750d7871e3abf9661501f9aed72c17/Research/Erdos64/work/astra63/cut_order_bound.md): for the same cut, \(|G|\le C_L|A|\) with \(C_L=2^{O(L\log^2(2L))}\). The proof uses a maximal disjoint long-path family followed by a heavy/light descendant charging in the finite block tree. The implicit absolute constants have not been evaluated.

Below take \(B_L,C_L\ge1\) integral by rounding up; these are cited written results with their upstream computational and comparison dependencies. I checked the *new interfaces*: the cut can have any actual vertices, includes the original defect, and need not itself be a union of cycles; the path count permits every family with disjoint open interiors after omitting its endpoints on the cut. The new results supersede the ineffective fixed-30 packing-mass bound in Pass 443. I have not independently replayed their entire underlying price proof in Lean.

## 2. Change the packing objective

Use an actual finite simple dyadic-free 2-connected one-defect minimum \(G\) (or an allowed ordinary body of order at most N in the same comparisons), write \(n=|G|\), and fix an integer \(L\ge4\). Choose a packing \(\mathcal C=\{C_1,\ldots,C_q\}\) of vertex-disjoint physical cycles of length at least L maximizing **the number \(q\)** first and, among those, total length \(m\) second. This is different from the pure maximum-mass packing used in Passes 439–443. Write \(A=\bigcup_i V(C_i)\). Its complement has circumference below L. If \(q=0\), the cut order theorem on the one old defect (or an arbitrary one site) already bounds \(n\) by \(C_L\). Assume \(q>0\).

For any nonempty set \(I\) of rim indices, define its territory to be the induced physical graph
\[
       G_I=G[\,(V(G)-A)\cup\bigcup_{i\in I}V(C_i)\,].
\]
It contains at most \(|I|\) disjoint cycles of length at least L. Otherwise they replace the rims in I and increase the packing cardinality, leaving all other rims completely untouched. Territories can overlap off A; no assumption of disjoint territories is made when applying a transversal theorem. A rim by itself remains maximal in length among replacements avoiding all other rims, by the second optimization.

We use the primary [Mousset–Noever–Škorić–Weissenberger long-cycle Erdős–Pósa theorem](https://arxiv.org/abs/1603.07588): a graph with no \(p+1\) vertex-disjoint cycles of length at least L has an actual set of at most \(K p(L+\log_2(2p))\) sites hitting all such cycles, for an absolute constant K enlarged to cover \(p=1\). The explicit older one-territory bound \(2L+3\) is the [Birmelé–Bondy–Reed theorem](https://www.math.u-szeged.hu/~hajnal/seminars/kombszem/cikkek/sz_erdosposa.pdf). We use only these theorem statements. No result about edge-disjoint cycles or cycle length modulo an integer is substituted for them.

In particular the whole \(G\) has a transversal of size \(O(q(L+\log(2q)))\). Adding the old defect and applying the new order theorem gives the immediate global relation
\[
                       n\le C_L O(q(L+\log(2q))+1).
\tag{1}
\]
For every fixed L this forces at least order \(n/\log(2n)\) vertex-disjoint cycles of length at least L in a growing-order contradiction. The remainder of this pass improves the *structure* in the gap between that count and a linear count, rather than merely reiterating (1).

## 3. A protected robust bank between arbitrary groups of rims

Partition the rim indices into any nonempty groups \(I_1,\ldots,I_t\), each of size at most \(s\). For each territory independently choose a long-cycle transversal as in Section 2. Put them all into \(H_0\), and add any original deficient site and any separately nominated protected set \(Z\) of actual vertices. Then
\[
                     h:=|H_0|\le Kq(L+\log_2(2s))+1+|Z|.
\tag{2}
\]
Overlaps only decrease the number of actual labels. Every cycle of length at least L in \(G-H_0\) must meet surviving sites on rims in **at least two different groups**: cycles with no rim lie off A; cycles meeting only one group lie in that group's territory and hit its chosen transversal.

Give each surviving rim site its group color. In \(G-H_0\) delete the rim edges for the path test. A proper nonzero A-path means a genuine physical path of positive length, with ends on different groups, open interior missing all surviving rim sites, and no vertex in \(H_0\). Since all deleted rim sites are in \(H_0\), its open interior misses the original A too. Such paths may have length one. The usual vertex nonzero-path theorem [Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf), as used in Pass 440, applies with the potential-difference labels of these group colors. If a path version permits intermediate terminal visits, trim at consecutive different-colored hits.

Let \(k\) be the maximum number of **vertex-disjoint** such paths, including their distinct tips. There is an actual set of at most \(2k\) sites meeting all of them. Append this set to \(H_0\). Any cycle meeting more than one remaining group would contain a subpath between consecutive visits to A whose two colors differ, and that subpath would survive the cut. It cannot use a rim edge between different groups. Therefore after the appended cut there is no cycle of length at least L, irrespective of how large any one territory is. If the cut is empty, pad it by one arbitrary site. The order theorem gives
\[
                 n\le C_L(h+2k+1),\qquad
                 k\ge \frac{n}{2C_L}-\frac{h+1}{2}.
\tag{3}
\]
No vertex-incidence charge at high hubs is used: the separator theorem here works on actual vertices.

**Make the paths uniformly short.** Use \(A^\dagger=A\) together with the original defect if it is off A. Its complement still has circumference below L and \(|A^\dagger|\le n\). All the open interiors of the k paths lie there, avoid the defect, and are mutually disjoint. For paths whose physical length is greater than an integer \(D\), each open interior has at least \(D\) sites. They are paths in \(G-A^\dagger\); if there are \(w\) such paths, the new cut path theorem gives
\[
                         wD\le B_L(n+w).
\tag{4}
\]
In particular let \(D_L=\lceil16B_L C_L\rceil\). This is a constant depending only on the fixed physical circumference threshold L. Then \(w\le B_Ln/(D_L-B_L)\le n/(8C_L)\). Combining (3)–(4) yields the following protected short bank:
\[
 \boxed{\quad h+1\le n/(4C_L)\quad\Longrightarrow\quad
       k_{\rm short}\ge n/(4C_L),\quad
       1\le\ell(P)\le D_L\quad}
\tag{5}
\]
with all paths vertex-disjoint including tips, ending on different groups, avoiding Z and \(H_0\), and every internal site off A. Constants are not evaluated, and the upstream cut theorems are still written dependencies.

This avoids the missing short-crossing transfer in Pass 443 in the following precise regime. If \(L\) is fixed, \(n/q\to\infty\), and \(|Z|=o(n)\), then for **every fixed** grouping size \(s\), (5) gives a linear-sized simultaneous short inter-group bank. In fact the grouping size can grow as \(\log(2s)=o(n/q)\), or with a suitably small constant multiple of \(n/q\) after fixing L and the protected budget. Thus one cannot defeat this pressure merely by merging bounded clusters of rims into single groups. The bank can be chosen after the grouping and protected set are specified; we do not assert the same bank works for every partition.

## 4. Elementary packing cap for each rim pair

These facts need neither the pricing theorem nor long-cycle Erdős–Pósa. Work with the maximum-cardinality packing above, and any simultaneous family of actual A-ears, with private tips and open interiors. They miss every rim except at their two ends. Chords are allowed. We use ordinary Erdős–Szekeres on the linear orders of distinct sockets. For a circle, distance in this paragraph means the shorter cyclic distance between sites.

**Different rims.** Fix two different rims \(C_i,C_j\). If there are more than
\[
                         M_L=25(4L-3)
\tag{6}
\]
members between this pair, greedily choose 26, ensuring on both rims that any two chosen tips are at cyclic distance at least L. One chosen ear excludes at most \(4L-3\) ears including itself: at either endpoint the \(2L-1\) sites within distance \(L-1\) host distinct tips, and the chosen member is counted on both sides. The same upper bound holds if the circle is so small that the balls wrap. Thus 26 choices do exist.

Read the tips around each rim from arbitrary openings. Of 26 disjoint pairs, a subsequence of six in the first order has either increasing or decreasing order on the second. Pair the first two, next two, and last two of these six. Each pair of ears closes a physical simple cycle using the two rim arcs between its corresponding tips, chosen inside the linear orders. In the decreasing case use the corresponding reversed order. The three closed arcs on each rim are mutually vertex-disjoint, each of length at least L by the original cyclic spacing. The six ears are genuinely private, so the three cycles are vertex-disjoint and of length at least L. They replace two old rims by three, impossible. This proves (6).

**One rim.** Fix \(C_i\) and use only ears with both tips on it and shorter cyclic span at least L. Choose a shorter closed arc for every such ear, breaking a tie arbitrarily. Two disjoint chosen arcs would already give two disjoint long cycles replacing this one rim. Hence these circular arcs are pairwise intersecting.

Take a shortest chosen arc with endpoints \(u,v\). Any other arc intersecting it but containing neither endpoint must be entirely in its open interior, hence shorter, impossible. (Intersecting endpoints already count as containing them.) Every chosen arc therefore contains \(u\) or \(v\). At least half contain one fixed site \(t\). At most one of those ears has t as a tip, since all tips are distinct. The remaining arcs contain t internally and have length at most half the rim. They can be read on a line obtained by opening opposite t without straddling that opening; each has one tip on each side of t. In the case of an odd rim open at the opposite edge; in the even case open at the antipodal site. An arc containing both t and its antipodal site with t internal would be longer than half the rim, so this case is excluded.

If the original family has more than \(2(9(4L-3)+1)\) members, this gives more than \(9(4L-3)\) pairs between the two sides. Greedily retain 10 with distances at least L on each side, using the same exclusion budget (linear distance here also suffices). Erdős–Szekeres gives four in monotone or antimonotone order. Pair them consecutively. The two cycles formed from the two pairs of ears and the two corresponding side arcs use mutually disjoint rim subintervals and private ears. Their lengths are at least L. Both lie in the territory of this one rim and replace it by two, impossible. Thus the number of same-rim ears of cyclic span at least L is bounded by
\[
                          2(9(4L-3)+1).
\tag{7}
\]
This is a bound on a simultaneous bank, not on the number of incident edges at one shared tip. The latter is not silently counted as vertex-disjoint.

## 5. Dense simple short-crossing graph and a protected connected network

For clarity take the singleton grouping \(s=1\) in (5), with fixed L, and a growing-order branch \(q=o(n)\). There are at least \(n/(4C_L)\) short actual crossing paths between different rims. By (6), retain one per unordered rim pair. This gives at least \(n/(4C_L M_L)\) edges of a **simple** graph on the q rims, all represented by physically disjoint short paths with distinct tips on the actual rims. Every particular length is an integer in \([1,D_L]\), so retain a most frequent one, say d. There remain at least \(n/(4C_L M_L D_L)\) edges with the *same actual connector length d*. Deleting vertices of degree less than the initial edge-to-order ratio leaves a nonempty simple subgraph of minimum degree at least
\[
                       \left\lfloor
                         \frac{n}{4C_L M_L D_L\,q}
                       \right\rfloor .
\tag{8}
\]
The degree bound tends to infinity on this branch. This is a network of different **physical long rims**: since every rim has a distinct tip for each of its selected incidences, its actual length is at least its degree in the network. Alternatively, one may already protect all rims of length below a slowly growing \(T=o(n/q)\), costing at most Tq sites, before using (5). We do not have to permit those short rims to furnish high contact degrees artificially.

There is also a simple consequence of the arbitrary grouping, useful when an independently specified system of actual paths must be retained. Start with any maximal vertex-disjoint short A-ear bank whose projection on the rim indices is a forest; it has at most \(q-1\) paths. Regard all its physical sites (including tips) as Z, of size at most \((D_L+1)q\). If every tree of the projected forest has at most s rims, use exactly those trees, including singleton rims, as the groups in (5). Whenever \(q(L+\log(2s))+|Z|=o(n)\), (5) supplies a short crossing path between two forest trees disjoint from all existing connectors. This augments the forest, contrary to maximality. Hence such a maximal physical forest must have a tree larger than s in this regime. In particular on \(q=o(n)\) some connected network of genuinely private bounded-length crossings contains a growing number of distinct rims. At a sufficiently small fixed multiple of \(n/q\) in the exponent one can take s exponentially growing in that ratio, subject to \(s\le q\) and the explicit budget (5).

The forest statement is not needed for (8); it shows that selecting short physical supports does not reduce the possible connected network to isolated bounded groups. There remain unboundedly many additional short inter-group links even after reserving \(O(q)\) chosen physical supports, whenever the grouping still meets (5).

## 6. A bounded-turn representation, and the precise modular obstacle

The same bank supports a second reduction without insisting on one use per rim. For an arbitrary fixed \(B\ge2\), cut each physical rim into successive disjoint bins of at most B sites. There are at most \(m/B+q\le n/B+q\) bins. Keep the constant-length d bank before the minimum-degree deletion in (8); project its physical tips to their bins. There are no loops because all ears join different rims. At most \(M_L\) edges can join any bin pair (indeed the same bound holds for their original rim pair). Thus after choosing one per bin pair, we may retain at least \(n/(4C_L D_L M_L)\) simple bin edges. For each fixed B on the branch \(q=o(n)\), the bin graph has average degree at least order B, with a constant depending only on L, and hence a nonempty subgraph of minimum degree at least order B. The maximum degree of a bin is B because its selected tips are distinct. Neighbor bins in any specified original rim have total multiplicity at most \(M_L\).

Every simple cycle in this bin graph gives a simple physical cycle: at each visited bin join the two distinct tips along the unique bin interval, and use the original short connectors. The bin intervals are disjoint at different bins, even if two bins belong to the same rim. The connectors are private off the actual rims. For a quotient cycle with j edges its physical length is exactly
\[
            d j+\sum_{\text{visited bins }v}|x_v-y_v|,
\tag{9}
\]
where \(x_v,y_v\) are the positions of its actual two tips in that bin. Every summand lies in \([1,B-1]\). This is a genuine bounded-turn length model, not the arbitrary star-center contraction which loses length information. For any fixed large B it has minimum degree growing linearly in B (on a hypothetical growing sequence). If a simple projected cycle visits each original rim just once, one additionally has an independent long-arc substitute at each rim, of length equal to the full rim length minus its selected short interval. For repeated rim colors that substitution must NOT be presumed independent.

There is an explicit reason that (9) by itself is insufficient. Take an arbitrary dense simple graph, replace each vertex by an ordered path with its distinct sockets at positions \(0,3,6,\ldots\), and join sockets by private paths of length three. Every simple cycle in the resulting graph has length divisible by three (the graph is a 3-subdivision of the underlying socket-and-connector skeleton). Thus arbitrarily high bin degree and fixed bounded exact connector price alone do not force a dyadic physical cycle. This fake model has many degree-two vertices with unaccounted incidences and is not a counterexample to the original conjecture. It identifies the missing task: use the actual stars of the intervening physical sites, or use long alternatives on distinct rims, to break the non-dyadic congruence. Merely running a high-average-degree unweighted cycle theorem on the projection would be invalid.

For completeness, a different growing-order branch has \(q\ge\epsilon n\) for a fixed positive epsilon. Then at least \(q/2\) old rims have length at most \(2/\epsilon\), since their total length is at most n. Thus it contains a linear-sized packing of physical cycles with lengths between L and a fixed upper bound. This is not full coverage by any single shape, and Mabel's present triangle/pentagon coverage theorem does not automatically cover it. The two genuine residual alternatives are now:
* a linear packing of bounded-size physical cycles; or
* an arbitrarily high minimum-degree network of large physical rims, linked by a linear bank of bounded, equal-length connectors, robust across groupings as in (5).

There is no third branch in which a sparse maximum-number packing avoids these banks just by concentrating nonlocal crossings at high-degree vertices, or by sending all crossing prices to infinity. This is the structural advance. The upper vise remains open until the two alternatives can be turned into an exact dyadic or order descent.

## Verification

The finite standalone control checks the explicit spacing/monotone subsequence construction for the two-rim and one-rim bounds on generated socket banks, verifies that the chosen closed arc pairs are disjoint, and replays the protected-cut/long-ear arithmetic at many integer budgets. It does not verify the general long-cycle transversal theorem, the nonzero-path theorem, or Mabel's new physical cut pricing chain in Lean. The equal-length connector quotient and the bounded-turn model are written physical constructions. No claim of a numerical bound on n or of a proof of the full conjecture is made.
