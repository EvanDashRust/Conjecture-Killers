# Pass 551 — Bounded power service at arbitrary actual labels; individual-window folding

30 December 2026 UTC. Written reduction. This strengthens the bounded-price part of [Pass 550](Pass-550.md) from private, unpriced missing-incidence routes to genuine power prices, under an explicit full-side and bounded-price condition. It uses neither one global successful label fold nor a polynomial saving in the number of labels. The general price-unbounded, nonexact and many-crossings cases are still open.

## 1. A two-image barrier for bounded power service, including paired conflicts

Let G be a finite simple physical dyadic-cycle-free host of order strictly below the one-defect minimum N. Use a family of disjoint actual unit-edge rails, each a simple path, with a total of n physical sites and r rails. Let Y be h actual labels of G, possibly on the rails. At k distinct rail sites outside Y there are actual paths of power-of-two price c_i between that site and its designated label y_i, with 1<=c_i<=Q. They meet the union of the rails and Y only at their designated endpoints (an on-rail label is allowed as the final endpoint).

Paths are grouped into singletons and pairs. The full used supports of distinct groups are private except at their labels. Paths within one pair may overlap. No condition on their two signed images is assumed. A chosen pair of actual starts cannot be serviced by two paths of its own group simultaneously unless independently justified; we will only use at most one path of each group in the final comparison.

For any sequence of such data with n→∞, if
\[
       Qr=o(n),\qquad Qh\log_2(2Q)=o(n),
\]
then
\[
                           k\le (2/3+o(1))n.                   \tag{1}
\]
In particular for fixed Q, sparse labels and few rails suffice. No polynomial saving in h is required. This differs from, and complements, the more general unbounded-price [single-power cap theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d5640d79df1295279da9019648bc0de0c967c4d/Research/Erdos64/work/astra63/single_power_cap.md). Bound (1) is for bounded-price station paths, not a cap-sum result.

### Counting actual images

Take q to be the smallest power of two strictly greater than 2Q, so 2Q<q<=4Q. Coordinates i are actual integer physical positions on the individual rails, not score. Drop all starts within physical rail distance q of any on-rail label; the loss is O(qh). All remaining rail intervals of length at most q between two starts on the same rail miss the entire set Y. This also drops any station whose arm is just its adjacent edge of the rail. Give each retained station the two images
\[
                         i+c_i,\qquad i-c_i+q.
\]
Each rail has at most its number of sites + q possible image positions (up to a harmless additive constant). The two images of one station are different since q>2c_i.

An important detail is that a group consisting of **two** stations contributes at least three different group-coordinate incidences. If the stations belong to different rails, this is tautological by taking the rail name as part of the coordinate. Otherwise write i<j and d=j-i>0. The same-sign equalities would require d=c_i-c_j for the positive images, or d=c_j-c_i for the negative images. At most one holds. A cross-sign equality can only be j+c_j=i-c_i+q: the other cross equality contradicts i<j and q>c_i+c_j. Thus the cross equality requires d=q-c_i-c_j. It cannot accompany either same-sign equality, since that would give q=2c_i or q=2c_j, both impossible. There is at most one coincidence inside the four images. This is why even the negative-image distinctness proviso of earlier paired service is unnecessary here.

Deduplicate all images within each group. A singleton supplies two and a pair at least three, giving at least 3k'/2 group-coordinate incidences for k' retained stations. Their possible positions total at most n+O(qr). At each coordinate match the **different incident groups** arbitrarily in pairs, leaving at most one unmatched. The resulting number of pair collisions is at least half the incidence surplus. If k>(2/3+δ)n for a fixed δ>0, then k'=k-o(n), and this gives Ω_δ(n) collisions. One group participates in at most four collisions across every coordinate it occupies. Greedily retain a constant fraction with all used groups different; choose the original station image witnessing each pair.

### Genuine powers between the actual labels

A same-sign collision at distinct starts i<j gives distance |c_i-c_j| and total physical path length from y_i to y_j through the intervening rail equal to 2 max(c_i,c_j). For a cross-sign collision the intervening rail length is q-c_i-c_j, so total length q. Every such rail interval has positive length at most q, and every resulting length is a dyadic of at least four (same sign forces unequal positive powers). These are actual paths, using one arm from each of two different groups, and no other Y site. If y_i=y_j, the construction gives a genuine simple dyadic cycle, already impossible.

Every rail endpoint used is distinct after thinning to distinct groups. Greedily choose a subfamily with disjoint closed rail intervals: a closed interval of length at most q intersects intervals of the same maximum length only if an endpoint is within q of one of its ends or lies in it. The distinct integer endpoints give at most O(q+1) such conflicts per interval. We retain Ω_δ(n/(Q+1)) actual links joining **different** labels, mutually private except at actual label ends. There is no requirement that a path could use two options from a paired group. This conclusion holds simultaneously across disjoint rails.

At a fixed resulting power price t, two links between the same unordered labels would form a physical cycle of length 2t, forbidden. Regard the remaining links of this one price as a simple graph on the actual labels. A simple cycle of dyadic edge count in this graph would lift to a genuine physical cycle with length t times that count, dyadic. All slots/supports along the lifted cycle are private and no other label is visited. The graph on labels cannot contain a minimum-degree-three subgraph, since it has fewer than N vertices and even a strict minimum-degree-three counterexample would contradict the one-defect minimum. Thus it is 2-degenerate, has at most 2h edges, and no loops have survived. Only O(log(2Q)) power prices occur, bounding all retained links by O(h log(2Q)). This contradicts the Ω_δ(n/(Q+1)) lower bound under the stated hypotheses, proving (1). The counting constants need not be uniform as δ tends to zero.

For varying Q the displayed Qh log(2Q) condition is used at the actual n and controls the loss near labels as well as the final count. It is not sufficient merely to assume h=o(n) when Q is unbounded at an uncontrolled rate. On the other hand **tight** power prices by count suffice: for fixed δ, choose a fixed Q retaining more than (2/3+δ)n stations, and then apply the same argument. The result tolerates paired overlaps without demanding a particular signed image choice.

## 2. Full exact windows with differing, even multiple, label contacts

Here is how to get the power service in a new local setting. Let J be an intact exact bare window of the maximum-score rim from Pass 550, of length L edges. Its full rooted hull H (using the residual graph after the chosen cut) is unit-edge, 2-connected on adding its root edge, and **every** actual terminal path has length L. No artificial edge is available in a physical path.

Assume that at every internal degree-two vertex v of H we can choose a complete exterior decoration with these precise properties:

* It has v as its sole H contact and a nonempty set of final actual labels in Y outside H. It contains all its own internal incidences, together with all its edges to v and to those labels, or at least three physical incidences at every interior vertex. It may be a direct slot or a connected body. It avoids all the remaining rail sites and labels internally. There may be **more than one different actual label** in its contact set.
* The decoration interiors, including its slot parts, are private between different degree-two sites and between different windows, except at actual final labels. All chosen supports are genuine subgraphs of the physical host below N.
* Every proper passage through that decoration between two distinct members of its contact set (including v) has actual physical price at most H_0, not just the price of a selected short approach. Fix this bound or explicitly account for its growth. No bound on the number of contacts or the total order of an individual decoration is needed.

These assumptions hold for a selected complete one-gate exterior component in the Mader-separated regime of Pass 550 if it meets only that gate and cut labels, has full degrees internally, and has the stated bounded proper-passage prices. They do not follow from a mere private exit path. In particular we are not replacing a long body by a nominal edge of low minimum price.

### The cost of testing an individual fold

First any actual simple path inside H has length at most 4(L+1)^2. To see this, in H+ab any cycle containing the artificial root edge has size L+1. On another cycle use disjoint approaches from a,b to distinct cycle vertices, taking its longer arc. These approaches avoid the artificial root edge (they cannot pass through the other source), and give an actual a-b path of length at least half the cycle length. Thus the circumference of the completed block is at most max(2L,L+1). In any 2-connected graph of circumference c, a shortest connection of the ends of a prescribed simple path has length at most c, by a cycle containing both ends. Consecutive visits of that connection to the prescribed path are separated in its indices by at most c, since the intervening path segment and the connecting piece form a simple cycle (or the same edge). The sum of the absolute index gaps bounds the original path length by c^2. This gives the deliberately loose stated bound, including all actual paths of H. It is independent of its order.

Retain H and all chosen decorations, and identify **only for this window's test** all of its actual labels to a single new vertex z. Do not identify rail sites. If the fold is simple and dyadic-free, it is a legitimate clean decorated exact network of precisely the type in ASTRA [large-gcd service, exact case](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d5640d79df1295279da9019648bc0de0c967c4d/Research/Erdos64/work/astra63/large_gcd_service.md). At every internal H bivalent there is one complete private physical arm/body to z, at least one incidence at each end, degree at least three at interior sites. The order is strictly smaller than N, and the through lengths in H are exact. That theorem uses a genuine piece of H and one real restoration in each power offer, works at every internal position on the chosen rail, and allows pair conflicts only for two poles using the same unused parallel alternative. Lift the offer back to the original graph by using its actual final edge's label. Since the folded path visits z only at its end, it does not visit any other label; different prices for a station need not be offered. Different groups retain privacy off the actual labels. Each offered path has length at most
\[
                   P_0=4(L+1)^2+2H_0,
\]
as its portion in H is a simple path and it uses one decoration. The extra H_0 is harmless room for the failed-fold case below. Thus every internal rail site receives a true bounded power to a designated actual member of Y when its **individual** window fold succeeds. There is no simultaneous identification of labels from different windows.

### Failed folds are paid by actual bounded powers *between* labels

If folding is nonsimple due to two edges acquiring the same endpoints, the two original different labels have a common neighbor. They give a real length-two path between them; there are no actual inter-label edges in the chosen decoration union, and hence no loops generated by merging an original such edge. If the simple folded graph has a dyadic cycle, it must meet z (otherwise it was an actual original cycle), and the two incidences on the cycle at z must lift to **different** actual labels, since a common actual label would also give an actual forbidden dyadic. Thus it opens out as a genuine power path between distinct labels. It uses H and at most two decoration pieces, since a chosen decoration has only one H contact and its only folded label is z. A path within one decoration between two label sites may pass through its base v; split there into at most two proper contact passages if necessary. The same path-cost bound P_0 therefore applies. The resulting label-link interior avoids all actual labels. In particular the new links do not come from comparing numeric folded path lengths with no legitimate realization.

If the windows and decorations are mutually private off Y, select one such link per failed fold. At each fixed power <=P_0 these links form a simple graph on Y (no parallel pair of the same price because it would yield a dyadic cycle in the original graph). Every dyadic cycle in that equal-price graph lifts. The graph is again 2-degenerate by the strict comparison, so there are at most 2h links per price. This proves the quantitative failure bound
\[
        \#\{\text{failed local folds}\} \le 2h(1+\lfloor\log_2 P_0\rfloor).       \tag{2}
\]
This counts even failures creating an actual label-to-label power, instead of silently assuming a successful common fold. It also admits the multi-label decorations described above. A high-price failure not under the bound H_0 is not charged by a fictitious bounded link.

## 3. Consequence for long runs of exact neighborhoods

Use disjoint actual bare rails in the original maximum-score C, total n=Ω(M) physical sites, with number of runs r=o(n). Suppose they can be cut into disjoint fixed-size bins of s>=8 consecutive sites (lose at most O(sr) sites at the ends), such that all but o(n) positions belong to bins satisfying the exact-window and full-decoration hypotheses of §2. Assume their hulls and chosen decoration supports are private between bins off the sparse common label set Y, h=o(n), and H_0 is a fixed bound on the proper contact prices. The cross-bin separator assumption of Pass 550 §3 is one explicit way to obtain such supports; it does not force the decoration price bound or their other full-degree hypotheses. Inter-bin rail edges need only remain bare. In particular we do not require the entire long run to be an exact terminal graph.

Each bin has L=s-1; P_0=4s^2+2H_0 is fixed. By (2), only o(n) bins can fail their individual fold (and hence the total positions lost is o(n)). The exact service theorem now covers every interior site of every good bin with a true power of price <=P_0. This gives
\[
                         k\ge (1-2/s)n-o(n)> 2n/3+\delta n
\]
for some fixed δ>0, with full path privacy between groups. Count the images along the entire bare **run**, including across individual bin ends; their stations and physical paths do not require the larger run to be exact. This is essential because P_0 might exceed a single bin size. Collisions use the real rail between starts and at most one arm per group; crossing a bin boundary does not change that. Section 1 applies and contradicts the assumed sequence.

Accordingly there can be no such long runs of exact local neighborhoods with uniformly bounded, full-star exterior decorations, even when the labels differ from site to site and even when the attempted individual folds need not succeed. Only a sparse number of those folds can fail for bounded path prices. The conclusion does not require the label count to satisfy a fixed polynomial saving.

A sufficient geometry for the runs is a collection of radius-R rigid neighborhoods with exact local menus at a positive density of origins, R→∞, after the common-cut argument of Pass 549 with genuinely exact short slices as in Pass 550. Take the union of their covered bare **edges**, making contiguous runs. Each connected run contains a full such neighborhood of length Ω(R), so their number is O(M/R), and their total physical length is Ω(M). Fixed small bins inside these runs are contained in at least one of the large exact neighborhoods except O(s/R) relative boundary losses when a bin crosses a join; one may choose/discard such bins by using a minimal interval cover of the union (bounded overlap, with at most O(M/R) members when all radii are equal). With the separate Mader cut if its marked cross packing is sparse, the bins surviving that cut can provide the required full private supports. Full stars and bounded **all proper contact prices** of the chosen decorations must still be verified; the preceding geometry does not assume them for free.

The quantitative statements permit a simultaneous slow diagonal when s,H_0 grow and (for n sites on r runs) the actual bound P_0 satisfies P_0 r=o(n), P_0 h log(2P_0)=o(n), and s h log(2P_0)=o(n), with the bin-restoration and loss conditions as before. This is not a universal claim that divergent maxima can always be capped this way.

## 4. Controls and remaining gap

The companion deterministic JS exercises 10,000 random bounded-power station lists with 662,424 singleton/pair groups. It checks the at-most-one within-pair duplicate, the 3k/2 incidence count, collision power identity, bounded interval length, collision matching and disjoint interval selection; 7,552 within-group duplicates, 238,658 cross-sign and 389,927 same-sign collisions, 247,798 different-group retained pairs and 101,824 retained disjoint-interval pairs. These are arithmetic/geometric controls; they are not a check of the referenced finite power-service proof or existence of the hypothesized graphs.

The current obstruction is now more specific: in the large-modulus/exact route branch, compact/private full restoration with bounded proper path prices cannot survive at near-total density, even with distinct actual labels and failed individual folds. One must force such bounded restorations, price the genuinely high or many-label escape bodies, or use the cross-bin packing when the sparse cut fails. The general occupied-arm branch and unrestricted absolute ceiling remain open. No end-to-end Lean proof claimed.
