# Pass 279 — Arbitrarily low-deficit bounded cores, compressed port hitting sets, and effective radius-two closure

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This pass audits and extends the new uniform core coverage theorem and gives finite upper-side reductions, not another lower-order search.

## 1. Audit and parameter extension of uniform coverage

At principal [9fb6e05](https://github.com/EvanDashRust/Conjecture-Killers/commit/9fb6e050d1f47d64442d5901f8771746c98841a6), [uniform_core_gap.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/9fb6e050d1f47d64442d5901f8771746c98841a6/Research/Erdos64/work/astra63/uniform_core_gap.md) gives a fixed relative deficit gap, bounded original logarithmic cores, and linear edge-disjoint coverage, conditional on the written stable routing inputs and the one-defect comparison through 2811. I directly checked its varying allowance, paid-vertex accounting, small/large exceptional-piece counts, excess inequality and matching supply. These deductions are sound at the stated scales: the logarithmic allowance is increasing, the linear tilt improves the expansion inequality, the number rather than volume of bad pieces pays for nongood links, and the two selected slots have private supports even at their anchors. The proof is not a global bound on host order and I do not claim an independent kernel audit of the underlying stable routing theorem.

The argument extends to a **fixed arbitrarily strict logarithmic threshold**. For an integer lambda>=100 set

    F_lambda(s)=s/(lambda log_2(2s)), B=lambda^2.

There is the following alternative:
* a one-defect dyadic-free witness of order at most B+3 exists (and hence an unrestricted one of order at most 2B+5), or
* there are absolute constants epsilon_lambda>0 and K_lambda (depending on the fixed lambda) such that every finite nonempty dyadic-free J of total truncated deficit b(J)<=epsilon_lambda |J| contains an inclusion-minimal F_lambda-qualifying subset of order <=K_lambda.

This licenses arbitrarily low relative deficit in bounded cores at actual order minima exceeding the relevant comparison threshold. It does **not** say that K_lambda is below the size where F_lambda reaches two. The constants are not effective. The larger comparison threshold is essential; we do not reuse the 2811 cutoff for every lambda.

### Details of the rescaling

Use the same stable modulus, skeleton, bounded-spoke and physical cycle-closure dependencies as [the alternative proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/9fb6e050d1f47d64442d5901f8771746c98841a6/Research/Erdos64/work/astra63/trunc_review.md). Exclude the small one-defect alternative. Negate the second conclusion by taking hosts of relative deficit at most theta=1/i and with no F_lambda-minimal core of size at most i. In each take an inclusion-minimal W satisfying b(W)<=F_lambda(n)+theta n, n=|W|. Then n tends to infinity: for bounded orders the positive distance of F_lambda(s) to the next strictly greater integer has a positive minimum. The ordinary and tilted qualification agree on integer deficits eventually at any fixed size. Work on J[W].

Deleting a leaf lowers b by at least one while changing the allowance by less than one, so W has minimum degree at least two. Put L=ceil(log_2(2n)), R=10 lambda (L+2). For S of size s<=n/2 with y exterior neighbors, the same truncated-degree sum on S+neighbors and W−S gives

    3y > F_lambda(s+y)+F_lambda(n−s)−F_lambda(n)+theta y.

When y<=s/2 the difference is at least s log_2(4/3)/(lambda L^2). Thus expansion >=R^-2 (the larger-y case is immediate). The stable theorem applies eventually, since lambda is fixed and n>=R^1000. It gives anchors and omitted Q of order q<=R^325, with private off-anchor pieces of order s<=20R^2. Let d count their actual inherited bivalents.

Set aside the pieces seeing two Q labels at a single site, at most 20R^2 binom(q,2) sites. Remaining pieces have a set Q_P of at most s labels. An induced union of pieces of total size t, together with their Q labels and paid outer anchors, has size between t and t+q+2j (j pieces) and deficit at most sum(d+2)+3q. With three identical Q_P sets the Q charge is zero.

* For B+1<=s<ceil(sqrt L), call a piece exceptional if d+2<=theta s+s/(lambda log_2(6s)). Three with the same size and Q label set contradict strict tilted minimality on their proper paid union. Exceptional volume is 2^{o(L)}.
* For s>=ceil(sqrt L), call it exceptional if d+2<=theta s+s/(1000 lambda log_2 L). If L^400 such pieces existed their union has order <=L^403 and the 3q charge is little-oh of t/log L. The total deficit is less than theta |U|+F_lambda(|U|) since 2/1000<1/404. Thus this exceptional volume is only polynomial in L.

All nonexceptional pieces of size <=B with d=0 are good. Every other nonexceptional piece has, for large i,

    d−theta s >= 1/2 + s/(2000 lambda log_2 L).

For the bounded sizes with d>=1 this is immediate. For B+1<=s<sqrt L use half of s/(lambda log_2(6s)) to pay 5/2, and the other half for the size term; at B=lambda^2 the half exceeds 5/2 because 2^(lambda/5)>6 lambda^2 for lambda>=100, and the ratio increases. For the largest pieces the unused half of s/(1000 lambda log L) exceeds 5/2 eventually. All exceptional sites together with Q occupy e=o(n/log L).

Let g be the volume of good pieces plus anchors, j the number of bad pieces. Summing gives

    j/2+(n−g−e)/(2000 lambda log_2 L) <= theta(g+e)+F_lambda(n).

This forces g=Omega_lambda(n/log L), then j=o(g). Each good piece gives a private power passage of length in [2,B+1] between actual labels among the anchors and Q. Indeed fold them to a fresh site if no internal site sees two; a folded dyadic must open into different actual labels, by dyadic exclusion in W. If the fold would have an isolated or leaf auxiliary site, discard it or prune it, giving the already excluded small witness. All these comparisons have at most B+3 sites. The stable modulus must have an odd factor; hence no power path connects two anchors and no link is bare. At each fixed power the projection on anchors and Q is square-free and simple. Thus the number of its links is at most |anchors|+2 binom(q,2). Summing over at most floor(log_2(B+1)) powers gives |anchors|=Omega_lambda(g). Consequently there are only o(|anchors|) nongood links.

A maximal matching of good skeleton links has size Omega(|anchors|/R^2), by expansion and the unmatched-neighbor argument. The failed second folds cost only O_lambda(q^2) in that matching. A surviving short slot has a through passage at most B+1, so H<=2(B+1). Apply the same bounded-spoke argument (comparison order B+3) at each retained slot, with actual label, pole potentials, route price, position and spoke price. There are O_lambda(q) possible records and superpolynomial supply in R. Two disjoint slots with equal records and the two-link reachability property give the genuine shared-label physical return with residue 2a mod H, a power spoke with sufficient two-adic valuation. The stable routing interval still contains an eligible dyadic since the modulus is bounded in terms of lambda, and both private interiors are of constant order. This closes exactly as in uniform_core_gap.md. No new assumption is made about the existence or order of an actual global minimum.

## 2. A compressed hitting set made of hubs and true low ports

Use either original lambda=100 or a fixed lambda from Section 1 at an edge-minimized actual one-defect or unrestricted minimum G of order n exceeding the comparison threshold and K_lambda. Let Y be all ambient vertices of degree at least four, k=|Y|, an independent set by edge minimality. Retain a maximal family of minimal F_lambda-qualifying cores W_i of order <=K_lambda, disjoint on ordinary vertices V−Y (the low sites). Let L be the union of low parts and ell=|L|. The finite packing implication in the principal theorem gives

    ell > (epsilon_lambda n−b(G))/(3+epsilon_lambda).

Since every core has internal minimum degree two and no high-high edges, count its high-to-low incidences to see

    sum_i |W_i| <= (5/2)ell.

Every core is connected: otherwise every nonempty component is a proper nonqualifying subset, and sum F_lambda(s_i)>=F_lambda(sum s_i), a contradiction. Let P_i contain exactly its low vertices bivalent inside W_i. Set P=union P_i. Then

    |P| <= sum_i b(W_i) <= 5ell/(2lambda).

Use sharper logarithmic denominators when appropriate. Put S=Y union P (and the possible original bivalent q if desired).

**Claim.** S hits every minimal F_lambda-core of order <=K_lambda, and every connected component of G−S intersecting W_i−S is contained in W_i−S.

Indeed every remaining low vertex of W_i is cubic in W_i and in G and hence has its entire physical star in W_i. A walk avoiding S cannot leave W_i. Any other qualifying minimal core avoiding S intersects a selected low part by maximality, and by connectedness is contained in W_i. Strict minimality of W_i forbids a proper qualifying subset, and equality is impossible because W_i has positive deficit (at least two by the N comparison) or meets a hub. Thus the compressed set of ports and hubs hits all small cores, not just the low packing union.

The exponential distance estimate of [uniform_core_review](https://github.com/EvanDashRust/Conjecture-Killers/blob/9fb6e050d1f47d64442d5901f8771746c98841a6/Research/Erdos64/work/astra63/uniform_core_review.md#fractional-coverage-by-vertex-neighborhoods-independent-of-maximum-degree) now applies to this far smaller S using epsilon_lambda. Thus the distance-to-core statement can be sharpened to distance to the **actual ordinary deficit ports or high labels**. The rate epsilon_lambda is still unknown and may depend badly on lambda.

## 3. Forest and treewidth-rich ordinary interiors

There is an elementary restriction on the above low parts. Suppose T is a collection of ordinary sites whose removal makes each low part W_i−Y a forest. Set Z=Y union P union T. Use the disjoint union of the remaining low forests, retaining all their original within-core physical incidences to Z. Each remaining low vertex has at least three incidences counting Z. At an actual minimum, any smaller dyadic-free graph on Z is 2-degenerate; otherwise its 3-core contradicts minimality. (If the remaining forest is empty the following inequality holds directly.)

Let a be the count of leaves and isolated sites in the remaining forest. Each has at least two distinct neighbors in Z, so choose one length-two path between those labels; the interiors are disjoint. No repeated pair or dyadic cycle in the projection can occur by physical lifting. Hence a<=2|Z|. Branching vertices number at most a, and the degree-two chains number at most 2a by suppressing those chains in each forest component. Take disjoint successive triples of their degree-two sites. Their endpoints need distinct external labels in Z, or else the two-edge tree path and the label edges close a square. Thus each triple supplies a physically private length-four path, at most 2|Z| in total. At most two unused degree-two sites per chain remain. Consequently there are at most 18|Z| forest vertices, giving the finite inequality

    ell <= 18k+19(|P|+|T|).

At lambda=100, every selected core at N>K has at least two deficits and order at least 2452, so F_100(s)/s<1/1200. Then |P|<=ell/480 and

    (1−19/480)ell <= 18k+19|T|.

In particular, in a sparse-hub large actual one-defect minimum, **every** such packing has linear ordinary feedback-vertex number. It cannot consist mostly of bounded tree-like cores linked only through shared high labels. If the ordinary parts are forests, the bound on ell yields an upper ceiling on n in terms of k (with epsilon and K fixed). The argument does not require the host to be 3-connected. It is not another order search.

More generally use the [external vertex theorem at treewidth three](https://github.com/EvanDashRust/Conjecture-Killers/blob/9fb6e050d1f47d64442d5901f8771746c98841a6/Research/Erdos64/work/astra63/external_vertices.md), with its earlier finite inputs and constant C. Take lambda>=5C. If T makes all residual ordinary pieces treewidth at most three, their disjoint union has treewidth at most three. Apply the theorem in the physical union of the selected cores; every low incidence missing from an ordinary residual site is in Z, and the residual sites themselves retain degree at least three counting Z. Therefore

    ell <= C k+(C+1)(|P|+|T|).

Since lambda can be enlarged further to make (C+1)5/(2lambda)<=1/2, it follows that ell/2<=Ck+(C+1)|T|. This shows the existence, at a sparse-hub actual minimum, of linearly many bounded **near-full-degree cores with genuine higher-width ordinary interiors**: any set reducing their ordinary parts to treewidth three has linear order. In particular the ordinary parts of a linear packing cannot all have width three. This is a bounded-core-localized restriction, stronger than merely requiring large width somewhere in the host. It neither evaluates K_lambda nor proves arbitrary treewidth external expansion.

## 4. Effective radius-two bound for cubic ordinary interiors

Here is a direct finite bound, avoiding the noneffective marked-limit dependencies of radius_N for radius two when the ordinary sites have degree exactly three.

Let G be a finite simple dyadic-free graph; U and S disjoint, each U-site cubic with all neighbors in U union S, and each within distance at most two of S there. At an actual N or unrestricted minimum with U nonempty, use the smaller projected graph comparison on S. Then

    |U| <= 638872 |S|.

For an arbitrary dyadic-free host the same proof gives a finite absolute coefficient using the hereditary linear edge bound in place of 2.

For each p in {2,4,8,16} choose a maximal family of p-edge paths between distinct S-labels, with disjoint interiors in U. Each fixed-price pair projection is simple and dyadic-free by physical lifting, hence contains at most 2|S| edges at the actual minimum. Let Z be the union of the interiors. Then |Z|<=2(1+3+7+15)|S|=52|S|. On U−Z mark a site if it has a neighbor in S. Each site has at most one such neighbor by the p=2 test. No simple path of length two, six or fourteen joins distinct marks in U−Z: the two ends either use one common S-label, closing the actual dyadic, or two different labels, contradicting maximality at p=4,8,16 respectively.

Suppose a site of U lies at distance greater than twelve from Z in G[U]. We derive a contradiction inside its clean neighborhood. All tested sites retain their full U-stars; each unmarked site has degree three and sees at least one mark by the radius-two assumption. It cannot see two marks, so every unmarked site has exactly one mark neighbor and exactly two unmarked neighbors. A marked site has physical U-degree two and cannot have both neighbors marked (length-two mark path), so an unmarked site v lies at distance at most one from the root.

**Every locally tested unmarked site belongs to an unmarked triangle.** Follow its two degree-two directions for four steps. If a direction closes early, the resulting cycle is a triangle or a forbidden square. Otherwise both length-four paths are simple. The marks at their far ends must equal the mark at the starting vertex (a length-six mark path would be forbidden otherwise). If the far ends are distinct, the single starting mark would have three different ordinary neighbors, impossible. If equal, the unmarked degree-two circuit has length dividing eight and at least five, hence eight, also forbidden. Thus only triangles survive. Their three attached marks are distinct: if two triangle sites share one mark, go around the two-edge triangle arc and close a square.

A mark cannot connect two unmarked triangles. Each triangle offers two other distinct marks; choose different endpoint marks and go via the edge between the endpoint's ordinary neighbor and the joining mark's ordinary neighbor in each triangle. This yields a physical six-edge path between distinct marks. Sharing two sites within the same triangle was already excluded by a square. Consequently the second ordinary neighbor of every mark must be another mark. This paired mark in turn has an unmarked neighbor by the length-two rule. The paired marks link different triangles (a loop at one triangle would give a square).

View these local seams as three sockets per triangle. If a triangle has two different neighboring triangles, use a path across the three triangles, with the long arc between appropriate ports in each. Each triangle passage between marks costs four, and each of the two paired-mark seams costs one. Their total 14 is a physical path between distinct marks, impossible. If all three seams go to the same triangle, two of them with short three-edge triangle passages close an eight-cycle, impossible. This exhausts the local cases.

Every required degree-two triangle test uses at most four unmarked steps and one extra mark step; the root-to-candidate distance is at most five. The resulting triangle and seam witnesses are in the radius-twelve neighborhood. No far vertex or missing incidence is used. Thus the initial clean root cannot exist. Every U-site is in the radius-twelve U-neighborhood of Z. A subcubic radius-twelve ball has at most 1+3(2^12−1)=12286 sites, so |U|<=12286*52|S| as claimed. This is independent of how large the degrees at S are.

The conclusion accommodates d exceptional vertices (including the original possible bivalent or sites failing the radius-two condition) by moving them into S, provided the rest is cubic and has full stars in the union.

## 5. A finite actual-order bound under a small-port radius condition

Combining Sections 1, 2 and 4 gives a direct upper-side implication. For a minimum exceeding the small comparison cutoff and K_lambda choose lambda large enough that 5(638872+1)/(2lambda)<=1/2. Use its maximal low-disjoint packing and compressed port set S, including q. If d vertices have distance greater than two from S, move them to the boundary. Every other site is cubic, within distance two, and has all incidences accounted for. The explicit radius-two theorem gives

    n <= (638872+1)(|S|+d)
      <= (638872+1)(k+1+d+5n/(2lambda)),

hence n<=2(638872+1)(k+1+d). In particular **a bounded number of high sites and bounded exceptional far sites give a genuine finite upper bound at the actual one-defect or unrestricted order minimum**, subject to the fixed parameter transfer and the radius-two premise. The same algebra with any fixed r and the written radius_N constant gives a non-effective variant (choose lambda after fixing r).

The exponential distance tail relative to S is from the uniform theorem with epsilon_lambda, whereas the radius constant may grow rapidly with r. There is no verified choice making C_r times that tail small enough universally. This is the specific remaining obstruction to converting the compressed-port formulation into a true global ceiling. The small one-defect and unrestricted alternatives in all statements are alternatives, not discovered examples.

## Verification

[Independent hosted control](Pass279Control.js) tests the unmarked-cycle exclusion at 195 lengths, 12,000 synthetic triangle port pairings (7,857 squares, 20 octagons, 4,123 physical fourteen-edge mark paths), the shared-mark six-edge witness, and 4,000 subcubic forest chain counts. See [receipt](Pass279Control.log). These are physical local controls, not exhaustive graph enumeration or candidate counterexamples. Exact forest counting, paid-set and radius-two deductions are written. The lambda-dependent transfer explicitly inherits the principal stable routing and bounded-spoke dependencies; no new Lean kernel proof of these deep inputs is claimed.

Principal [9fb6e05](https://github.com/EvanDashRust/Conjecture-Killers/commit/9fb6e050d1f47d64442d5901f8771746c98841a6) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) at start. No collaborator code executed, no lower-bound search.
